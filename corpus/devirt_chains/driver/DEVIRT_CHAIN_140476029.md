# Devirtualized pseudocode — chain driver_140476029

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140476029` |
| seed | `0xc14854f2a09d3fa1` |
| insns_emulated | `3438` |
| expected_insns | `737` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc23adf5e49778a48` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 742 |
| raw mem_writes | 6172 |
| stmts after lifting | 1774 |
| constant-only writes before fold | 996 |
| constant-only writes after fold  | 996 |
| byte-stores coalesced | 89 |
| stmts killed by DCE | 476 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x157bc917de89a709
   rdx = 0xc23adf5e497775e0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc23adf5e49778a4a
```

## CSE common sub-expressions

```
    t1 = (v2861 + v2857)
    t2 = -(v2877)
    t3 = (v2879 + v2795)
    t4 = (v2887 + 0xffffffffffffff48)
    t5 = (v2903 + v2895)
    t6 = (v2857 - v2917)
    t7 = (v2919 + v2861)
    t8 = (v2935 + v2927)
    t9 = (v3896 ^ v3892)
   t10 = (v3898 * v3892)
   t11 = (v3909 >> 0x3c)
   t12 = (v3918 >> 0x20)
   t13 = (v3920 >> (zext<64>(extract<7:0>(v3911)) & 0x3f))
   t14 = (v3927 ^ v3905)
   t15 = (v3948 * v3892)
   t16 = (v3961 ^ v3959)
   t17 = (v3963 * v3959)
   t18 = (v3974 >> 0x3c)
   t19 = (v3983 >> 0x20)
   t20 = (v3985 >> (zext<64>(extract<7:0>(v3976)) & 0x3f))
   t21 = (v3992 ^ v3970)
   t22 = (v3999 * v3959)
   t23 = (v4006 ^ v3955)
   t24 = (v3894 ^ v4017)
   t25 = (v4021 * v4017)
   t26 = (v4032 >> 0x3c)
   t27 = (v4041 >> 0x20)
   t28 = (v4043 >> (zext<64>(extract<7:0>(v4034)) & 0x3f))
   t29 = (v4057 + v4010)
   t30 = (v4050 ^ v4028)
   t31 = (v4067 * v4017)
   t32 = (v4074 ^ v3955)
   t33 = (v4087 ^ v4085)
   t34 = (v4089 * v4085)
   t35 = (v4100 >> 0x3c)
   t36 = (v4109 >> 0x20)
   t37 = (v4111 >> (zext<64>(extract<7:0>(v4102)) & 0x3f))
   t38 = (v4125 ^ v4078)
   t39 = (v4118 ^ v4096)
   t40 = (v4134 * v4085)
   t41 = (v4141 ^ v3955)
   t42 = (v4152 ^ v4145)
   t43 = (v4154 | v4127)
   t44 = concat(0x0, ((v4177 == 1) ? 0x1 : 0x0))
   t45 = (v4183 ^ v4181)
   t46 = (v4185 * v4181)
   t47 = (v4196 >> 0x3c)
   t48 = (v4205 >> 0x20)
   t49 = (v4207 >> (zext<64>(extract<7:0>(v4198)) & 0x3f))
   t50 = (v4214 ^ v4192)
   t51 = (v4221 * v4181)
   t52 = (v4228 ^ v3955)
   t53 = concat(0x0, ((v4254 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4258)
   t55 = (v4259 * v4059)
   t56 = (v4540 - v4266)
   t57 = (v4542 + 0x4123e)
   t58 = (v4571 + v4266)
   t59 = (v4658 - v4665)
   t60 = (v4681 + v4673)
   t61 = (v4916 - v4695)
   t62 = (v5098 - v4695)
   t63 = (v5121 + v5113)
   t64 = (v5135 ^ v5131)
   t65 = (v5137 * v5131)
   t66 = (v5148 >> 0x3c)
   t67 = (v5157 >> 0x20)
   t68 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t69 = (v5175 ^ v5173)
   t70 = (v5177 * v5173)
   t71 = (v5188 >> 0x3c)
   t72 = (v5197 >> 0x20)
   t73 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
   t74 = (v5166 ^ v5144)
   t75 = (v5213 * v5131)
   t76 = (v5206 ^ v5184)
   t77 = (v5224 * v5173)
   t78 = (v5231 ^ v5220)
   t79 = (v5242 ^ v5235)
   t80 = (v5253 ^ v5251)
   t81 = (v5255 * v5251)
   t82 = (v5266 >> 0x3c)
   t83 = (v5275 >> 0x20)
   t84 = (v5277 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
   t85 = (v5284 ^ v5262)
   t86 = (v5291 * v5251)
   t87 = (v5298 ^ v5220)
   t88 = (v5309 ^ v5302)
   t89 = (v5320 ^ v5318)
   t90 = (v5322 * v5318)
   t91 = (v5333 >> 0x3c)
   t92 = (v5342 >> 0x20)
   t93 = (v5344 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
   t94 = (v5311 | v5244)
   t95 = (v5351 ^ v5329)
   t96 = (v5365 * v5318)
   t97 = (v5372 ^ v5220)
   t98 = (v5383 ^ v5376)
   t99 = (v5417 - v5409)
  t100 = (v5385 | v5358)
  t101 = concat(0x0, ((v5445 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v5449)
  t103 = (v5472 - v5464)
  t104 = (v4695 + v3209)
  t105 = (v5514 + v5506)
  t106 = -(v3222)
  t107 = (v5597 & v5595)
  t108 = (v5599 + v5599)
  t109 = (v5595 + v5133)
  t110 = (v5614 - v5606)
  t111 = (v5634 & v5632)
  t112 = (v5622 & v5632)
  t113 = (v5624 & v5632)
  t114 = (v5657 >> 0x24)
  t115 = (v5133 >> 0x23)
  t116 = zext<?>(v5673)
  t117 = concat(0x0, (((~(v5690) & ~(v5694)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v5698)
  t119 = zext<?>(v5714)
  t120 = zext<?>(v5723)
  t121 = zext<?>(v5732)
  t122 = (v5733 << 0x24)
  t123 = (v5741 | v5650)
  t124 = (v5802 - v5748)
  t125 = (v5812 + v5748)
  t126 = (v5748 - v5824)
  t127 = (v5826 - v5591)
  t128 = (v5824 + v5846)
  t129 = -(v5846)
  t130 = (v5908 - v5759)
  t131 = (v5918 + v5910)
  t132 = (v5930 + v5938)
  t133 = (v5963 - v5961)
  t134 = (v5965 - v5768)
  t135 = (v5983 + v5981)
  t136 = (v6003 + v6011)
  t137 = (v5800 - v6071)
  t138 = (v6071 + v6081)
  t139 = (v6115 - v6096)
  t140 = -(v6096)
  t141 = (v6242 - v6244)
  t142 = (v6254 + v6244)
  t143 = -(v6312)
  t144 = (v6426 + v5528)
  t145 = (v6442 + v6434)
  t146 = (v6594 * v6592)
  t147 = (v6600 >> 0x20)
  t148 = (v6609 >> 0x3c)
  t149 = (v6602 >> (zext<64>(extract<7:0>(v6611)) & 0x3f))
  t150 = (v6618 ^ v6596)
  t151 = (v6625 * v6592)
  t152 = (v6632 ^ v6590)
  t153 = concat(extract<63:8>(v6530), 0x0)
  t154 = (v6647 * v6636)
  t155 = (v6653 ^ v6590)
  t156 = (v6655 ^ v6649)
  t157 = (v6669 * v6636)
  t158 = (v6675 - v6671)
  t159 = extract<63:56>(v2048)
  t160 = extract<55:48>(v2048)
  t161 = extract<47:40>(v2048)
  t162 = extract<39:32>(v2048)
  t163 = extract<31:24>(v2048)
  t164 = extract<23:16>(v2048)
  t165 = extract<15:8>(v2048)
  t166 = extract<63:56>(v2050)
  t167 = extract<55:48>(v2050)
  t168 = extract<47:40>(v2050)
  t169 = extract<39:32>(v2050)
  t170 = extract<31:24>(v2050)
  t171 = extract<23:16>(v2050)
  t172 = extract<15:8>(v2050)
  t173 = extract<63:56>(v2054)
  t174 = extract<55:48>(v2054)
  t175 = extract<47:40>(v2054)
  t176 = extract<39:32>(v2054)
  t177 = extract<31:24>(v2054)
  t178 = extract<23:16>(v2054)
  t179 = extract<15:8>(v2054)
  t180 = extract<63:56>(v2058)
  t181 = extract<55:48>(v2058)
  t182 = extract<47:40>(v2058)
  t183 = extract<39:32>(v2058)
  t184 = extract<31:24>(v2058)
  t185 = extract<23:16>(v2058)
  t186 = extract<15:8>(v2058)
  t187 = extract<63:56>(v2056)
  t188 = extract<55:48>(v2056)
  t189 = extract<47:40>(v2056)
  t190 = extract<39:32>(v2056)
  t191 = extract<31:24>(v2056)
  t192 = extract<23:16>(v2056)
  t193 = extract<15:8>(v2056)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2053)
  t202 = extract<55:48>(v2053)
  t203 = extract<47:40>(v2053)
  t204 = extract<39:32>(v2053)
  t205 = extract<31:24>(v2053)
  t206 = extract<23:16>(v2053)
  t207 = extract<15:8>(v2053)
  t208 = extract<63:56>(v2055)
  t209 = extract<55:48>(v2055)
  t210 = extract<47:40>(v2055)
  t211 = extract<39:32>(v2055)
  t212 = extract<31:24>(v2055)
  t213 = extract<23:16>(v2055)
  t214 = extract<15:8>(v2055)
  t215 = extract<63:56>(v2057)
  t216 = extract<55:48>(v2057)
  t217 = extract<47:40>(v2057)
  t218 = extract<39:32>(v2057)
  t219 = extract<31:24>(v2057)
  t220 = extract<23:16>(v2057)
  t221 = extract<15:8>(v2057)
  t222 = extract<63:56>(v2403)
  t223 = extract<55:48>(v2403)
  t224 = extract<47:40>(v2403)
  t225 = extract<39:32>(v2403)
  t226 = extract<31:24>(v2403)
  t227 = extract<23:16>(v2403)
  t228 = extract<15:8>(v2403)
  t229 = extract<63:56>(v2059)
  t230 = extract<55:48>(v2059)
  t231 = extract<47:40>(v2059)
  t232 = extract<39:32>(v2059)
  t233 = extract<31:24>(v2059)
  t234 = extract<23:16>(v2059)
  t235 = extract<15:8>(v2059)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v3222)
  t244 = extract<55:48>(v3222)
  t245 = extract<47:40>(v3222)
  t246 = extract<39:32>(v3222)
  t247 = extract<31:24>(v3222)
  t248 = extract<23:16>(v3222)
  t249 = extract<15:8>(v3222)
  t250 = extract<63:56>(v3235)
  t251 = extract<55:48>(v3235)
  t252 = extract<47:40>(v3235)
  t253 = extract<39:32>(v3235)
  t254 = extract<31:24>(v3235)
  t255 = extract<23:16>(v3235)
  t256 = extract<15:8>(v3235)
  t257 = extract<63:56>(v3265)
  t258 = extract<55:48>(v3265)
  t259 = extract<47:40>(v3265)
  t260 = extract<39:32>(v3265)
  t261 = extract<31:24>(v3265)
  t262 = extract<23:16>(v3265)
  t263 = extract<15:8>(v3265)
  t264 = extract<63:56>(v3291)
  t265 = extract<55:48>(v3291)
  t266 = extract<47:40>(v3291)
  t267 = extract<39:32>(v3291)
  t268 = extract<31:24>(v3291)
  t269 = extract<23:16>(v3291)
  t270 = extract<15:8>(v3291)
  t271 = extract<63:56>(v3304)
  t272 = extract<55:48>(v3304)
  t273 = extract<47:40>(v3304)
  t274 = extract<39:32>(v3304)
  t275 = extract<31:24>(v3304)
  t276 = extract<23:16>(v3304)
  t277 = extract<15:8>(v3304)
  t278 = extract<63:56>(v3317)
  t279 = extract<55:48>(v3317)
  t280 = extract<47:40>(v3317)
  t281 = extract<39:32>(v3317)
  t282 = extract<31:24>(v3317)
  t283 = extract<23:16>(v3317)
  t284 = extract<15:8>(v3317)
  t285 = extract<63:56>(v3330)
  t286 = extract<55:48>(v3330)
  t287 = extract<47:40>(v3330)
  t288 = extract<39:32>(v3330)
  t289 = extract<31:24>(v3330)
  t290 = extract<23:16>(v3330)
  t291 = extract<15:8>(v3330)
  t292 = extract<63:56>(v3250)
  t293 = extract<55:48>(v3250)
  t294 = extract<47:40>(v3250)
  t295 = extract<39:32>(v3250)
  t296 = extract<31:24>(v3250)
  t297 = extract<23:16>(v3250)
  t298 = extract<15:8>(v3250)
  t299 = (v4232 - v4239)
  t300 = (extract<31:0>(v4256) & extract<31:0>(v4179))
  t301 = extract<31:0>(v5447)
  t302 = extract<63:56>(v5528)
  t303 = extract<55:48>(v5528)
  t304 = extract<47:40>(v5528)
  t305 = extract<39:32>(v5528)
  t306 = extract<31:24>(v5528)
  t307 = extract<23:16>(v5528)
  t308 = extract<15:8>(v5528)
  t309 = (extract<31:0>(v5666) & 0xdd1511c)
  t310 = (v5650 - v5643)
  t311 = (extract<31:0>(v5696) | v5673)
  t312 = (v5643 - v5636)
  t313 = (extract<31:0>(v5659) + zext<?>(v5708))
  t314 = (v5714 - v5698)
  t315 = (v5723 + 0x6e8a88e)
  t316 = extract<63:56>(v5884)
  t317 = extract<55:48>(v5884)
  t318 = extract<47:40>(v5884)
  t319 = extract<39:32>(v5884)
  t320 = extract<31:24>(v5884)
  t321 = extract<23:16>(v5884)
  t322 = extract<15:8>(v5884)
  t323 = extract<63:56>(v5874)
  t324 = extract<55:48>(v5874)
  t325 = extract<47:40>(v5874)
  t326 = extract<39:32>(v5874)
  t327 = extract<31:24>(v5874)
  t328 = extract<23:16>(v5874)
  t329 = extract<15:8>(v5874)
  t330 = extract<63:56>(v5942)
  t331 = extract<55:48>(v5942)
  t332 = extract<47:40>(v5942)
  t333 = extract<39:32>(v5942)
  t334 = extract<31:24>(v5942)
  t335 = extract<23:16>(v5942)
  t336 = extract<15:8>(v5942)
  t337 = extract<63:56>(v6015)
  t338 = extract<55:48>(v6015)
  t339 = extract<47:40>(v6015)
  t340 = extract<39:32>(v6015)
  t341 = extract<31:24>(v6015)
  t342 = extract<23:16>(v6015)
  t343 = extract<15:8>(v6015)
  t344 = extract<63:56>(v6081)
  t345 = extract<55:48>(v6081)
  t346 = extract<47:40>(v6081)
  t347 = extract<39:32>(v6081)
  t348 = extract<31:24>(v6081)
  t349 = extract<23:16>(v6081)
  t350 = extract<15:8>(v6081)
  t351 = extract<63:56>(v6258)
  t352 = extract<55:48>(v6258)
  t353 = extract<47:40>(v6258)
  t354 = extract<39:32>(v6258)
  t355 = extract<31:24>(v6258)
  t356 = extract<23:16>(v6258)
  t357 = extract<15:8>(v6258)
  t358 = extract<63:56>(v5816)
  t359 = extract<55:48>(v5816)
  t360 = extract<47:40>(v5816)
  t361 = extract<39:32>(v5816)
  t362 = extract<31:24>(v5816)
  t363 = extract<23:16>(v5816)
  t364 = extract<15:8>(v5816)
  t365 = extract<63:56>(v6332)
  t366 = extract<55:48>(v6332)
  t367 = extract<47:40>(v6332)
  t368 = extract<39:32>(v6332)
  t369 = extract<31:24>(v6332)
  t370 = extract<23:16>(v6332)
  t371 = extract<15:8>(v6332)
  t372 = extract<63:56>(v6500)
  t373 = extract<55:48>(v6500)
  t374 = extract<47:40>(v6500)
  t375 = extract<39:32>(v6500)
  t376 = extract<31:24>(v6500)
  t377 = extract<23:16>(v6500)
  t378 = extract<15:8>(v6500)
  t379 = extract<63:56>(v6530)
  t380 = extract<55:48>(v6530)
  t381 = extract<47:40>(v6530)
  t382 = extract<39:32>(v6530)
  t383 = extract<31:24>(v6530)
  t384 = extract<23:16>(v6530)
  t385 = extract<15:8>(v6530)
  t386 = extract<7:0>(v6671)
  t387 = (0x2 * extract<7:0>(v6671))
  t388 = (0x3 * extract<7:0>(v6671))
  t389 = (0x4 * extract<7:0>(v6671))
  t390 = (0x5 * extract<7:0>(v6671))
  t391 = (0x6 * extract<7:0>(v6671))
  t392 = (0x7 * extract<7:0>(v6671))
  t393 = (0x8 * extract<7:0>(v6671))
  t394 = (0x9 * extract<7:0>(v6671))
  t395 = (0xa * extract<7:0>(v6671))
  t396 = (0xb * extract<7:0>(v6671))
  t397 = (0xc * extract<7:0>(v6671))
  t398 = (0xd * extract<7:0>(v6671))
  t399 = (0xe * extract<7:0>(v6671))
  t400 = (0xf * extract<7:0>(v6671))
  t401 = (0x10 * extract<7:0>(v6671))
  t402 = (0x11 * extract<7:0>(v6671))
  t403 = (0x12 * extract<7:0>(v6671))
  t404 = (0x13 * extract<7:0>(v6671))
  t405 = (0x14 * extract<7:0>(v6671))
  t406 = (0x15 * extract<7:0>(v6671))
  t407 = (0x16 * extract<7:0>(v6671))
  t408 = (0x17 * extract<7:0>(v6671))
  t409 = (0x18 * extract<7:0>(v6671))
  t410 = (0x19 * extract<7:0>(v6671))
  t411 = (0x1a * extract<7:0>(v6671))
  t412 = (0x1b * extract<7:0>(v6671))
  t413 = (0x1c * extract<7:0>(v6671))
  t414 = (0x1d * extract<7:0>(v6671))
  t415 = (0x1e * extract<7:0>(v6671))
  t416 = (0x1f * extract<7:0>(v6671))
  t417 = (0x20 * extract<7:0>(v6671))
  t418 = (0x21 * extract<7:0>(v6671))
  t419 = (0x22 * extract<7:0>(v6671))
  t420 = (0x23 * extract<7:0>(v6671))
  t421 = (0x24 * extract<7:0>(v6671))
  t422 = (0x25 * extract<7:0>(v6671))
  t423 = (0x26 * extract<7:0>(v6671))
  t424 = (0x27 * extract<7:0>(v6671))
  t425 = (0x28 * extract<7:0>(v6671))
  t426 = (0x29 * extract<7:0>(v6671))
  t427 = (0x2a * extract<7:0>(v6671))
  t428 = (0x2b * extract<7:0>(v6671))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f1082: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410ce49e: mov rbp, rsp
    rbp = v2783;

    // 0x1410ce4a8: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1410ce4b0: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1410ce4bf: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1410ce4ea: mov r13, rcx
    r13 = v2853;

    // 0x1410ce4ed: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1410ce509: lea rdx, [rcx + rax]
    rdx = t1;

    // 0x1410ce50d: neg rdx
    rdx = t2;

    // 0x1410ce510: add rdx, rbp
    rdx = t3;

    // 0x1410ce513: add rdx, -0xb8
    rdx = t4;

    // 0x1410ce524: add rsi, rdx
    rsi = t5;

    // 0x1410ce532: sub rax, rbx
    rax = t6;

    // 0x1410ce535: add rax, rcx
    rax = t7;

    // 0x1410ce542: add rdx, rax
    rdx = t8;

    // 0x1410ce545: add rdx, rsi
    rdx = v2937;

    // 0x1410ce55e: mov r8, rcx
    r8 = v2974;

    // 0x1410ce565: mov rax, rdi
    rax = v2805;

    // 0x1410ce568: mov r9, rdi
    r9 = v2805;

    // 0x1410ce592: imul rsi, r8
    rsi = v3031;

    // 0x1410ce5a9: mov r14, rdi
    r14 = v3060;

    // 0x1410ce5e7: mov r9, rcx
    r9 = v3121;

    // 0x1410ce601: add r8, r11
    r8 = v3153;

    // 0x1410ce60f: add r9, rdi
    r9 = v3177;

    // 0x1410ce612: sub r8, rdi
    r8 = v3169;

    // 0x1410ce622: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1410ce62a: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1410ce633: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1410ce641: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1410ce646: mov r8, r12
    r8 = v2673;

    // 0x1410ce64d: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x1410ce659: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2390;

    // 0x1410ce665: mov r14, qword ptr [r8 + 0xe8]
    r14 = v2051;

    // 0x1410ce670: mov r14, qword ptr [r8 + 0x100]
    r14 = v2055;

    // 0x1410ce67e: mov r14, qword ptr [r8 + 0x158]
    r14 = v2059;

    // 0x1410ce689: mov r14, qword ptr [r8 + 0x170]
    r14 = v2049;

    // 0x1410ce697: mov r14, qword ptr [r8 + 0x198]
    r14 = v2729;

    // 0x1410ce6c9: mov rdx, rcx
    rdx = v3121;

    // 0x1410ce6ed: add r9, rdx
    r9 = v3417;

    // 0x1410ce708: mov rdi, rcx
    rdi = v3121;

    // 0x1410ce72f: add rdi, r9
    rdi = v3499;

    // 0x1410ce74b: mov rdi, rcx
    rdi = v3121;

    // 0x1410ce776: add rdi, r9
    rdi = v3584;

    // 0x1410ce79e: imul rdx, qword ptr [rbp - 0x18]
    rdx = v3649;

    // 0x1410ce7e7: add rsi, r9
    rsi = v3723;

    // 0x1410ce7f0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3060;

    // 0x1410ce7f8: add rbx, rdi
    rbx = v3743;

    // 0x1410ce7fb: sub rsi, rdi
    rsi = v3751;

    // 0x1410ce849: sub rcx, rsi
    rcx = v3840;

    // 0x1410ce85c: add rax, rsi
    rax = v3866;

    // 0x1410ce876: mov rax, qword ptr [rbp - 0x28]
    rax = v3317;

    // 0x1410ce87a: mov rdi, rax
    rdi = v3894;

    // 0x1410ce87d: xor rdi, rsi
    rdi = t9;

    // 0x1410ce880: imul rdi, rsi
    rdi = t10;

    // 0x1410ce884: mov rcx, rdi
    rcx = v3905;

    // 0x1410ce887: shr rcx, 0x3c
    rcx = t11;

    // 0x1410ce88b: mov r8, rdi
    r8 = v3905;

    // 0x1410ce88e: shr r8, 0x20
    r8 = t12;

    // 0x1410ce892: shr r8, cl
    r8 = t13;

    // 0x1410ce895: mov r12, qword ptr [rbp - 0x10]
    r12 = v2855;

    // 0x1410ce89d: add r14, rdx
    r14 = v3884;

    // 0x1410ce8a0: xor r8, rdi
    r8 = t14;

    // 0x1410ce8a3: imul r8, rsi
    r8 = t15;

    // 0x1410ce8b1: mov rdi, rax
    rdi = v3894;

    // 0x1410ce8b4: xor rdi, rdx
    rdi = t16;

    // 0x1410ce8b7: imul rdi, rdx
    rdi = t17;

    // 0x1410ce8bb: mov rcx, rdi
    rcx = v3970;

    // 0x1410ce8be: shr rcx, 0x3c
    rcx = t18;

    // 0x1410ce8c2: mov rsi, rdi
    rsi = v3970;

    // 0x1410ce8c5: shr rsi, 0x20
    rsi = t19;

    // 0x1410ce8c9: shr rsi, cl
    rsi = t20;

    // 0x1410ce8cc: xor rsi, rdi
    rsi = t21;

    // 0x1410ce8cf: imul rsi, rdx
    rsi = t22;

    // 0x1410ce8d3: xor rsi, r8
    rsi = t23;

    // 0x1410ce8e0: mov r10, rax
    r10 = v3894;

    // 0x1410ce8e3: xor rax, rdi
    rax = t24;

    // 0x1410ce8e6: imul rax, rdi
    rax = t25;

    // 0x1410ce8ea: mov rcx, rax
    rcx = v4028;

    // 0x1410ce8ed: shr rcx, 0x3c
    rcx = t26;

    // 0x1410ce8f1: mov rdx, rax
    rdx = v4028;

    // 0x1410ce8f4: shr rdx, 0x20
    rdx = t27;

    // 0x1410ce8f8: shr rdx, cl
    rdx = t28;

    // 0x1410ce905: add r9, rsi
    r9 = t29;

    // 0x1410ce908: xor rdx, rax
    rdx = t30;

    // 0x1410ce90b: imul rdx, rdi
    rdx = t31;

    // 0x1410ce90f: xor rdx, r8
    rdx = t32;

    // 0x1410ce91c: mov rsi, r10
    rsi = v4019;

    // 0x1410ce91f: xor rsi, rax
    rsi = t33;

    // 0x1410ce922: imul rsi, rax
    rsi = t34;

    // 0x1410ce926: mov rcx, rsi
    rcx = v4096;

    // 0x1410ce929: shr rcx, 0x3c
    rcx = t35;

    // 0x1410ce92d: mov rdi, rsi
    rdi = v4096;

    // 0x1410ce930: shr rdi, 0x20
    rdi = t36;

    // 0x1410ce934: shr rdi, cl
    rdi = t37;

    // 0x1410ce941: xor rcx, rdx
    rcx = t38;

    // 0x1410ce944: xor rdi, rsi
    rdi = t39;

    // 0x1410ce947: imul rdi, rax
    rdi = t40;

    // 0x1410ce94b: xor rdi, r8
    rdi = t41;

    // 0x1410ce958: xor rax, rdi
    rax = t42;

    // 0x1410ce961: or rax, rcx
    rax = t43;

    // 0x1410ce964: sete dl
    rdx = t44;

    // 0x1410ce971: mov rdi, r10
    rdi = v4019;

    // 0x1410ce974: xor rdi, rax
    rdi = t45;

    // 0x1410ce977: imul rdi, rax
    rdi = t46;

    // 0x1410ce97b: mov rcx, rdi
    rcx = v4192;

    // 0x1410ce97e: shr rcx, 0x3c
    rcx = t47;

    // 0x1410ce982: mov rsi, rdi
    rsi = v4192;

    // 0x1410ce985: shr rsi, 0x20
    rsi = t48;

    // 0x1410ce989: shr rsi, cl
    rsi = t49;

    // 0x1410ce98c: xor rsi, rdi
    rsi = t50;

    // 0x1410ce98f: imul rsi, rax
    rsi = t51;

    // 0x1410ce993: xor rsi, r8
    rsi = t52;

    // 0x1410ce9a5: sete dil
    rdi = t53;

    // 0x1410ce9a9: and edi, edx
    rdi = t54;

    // 0x1410ce9ab: imul rdi, r9
    rdi = t55;

    // 0x1410ce9b9: mov rdx, r11
    rdx = v3248;

    // 0x1410ce9c3: mov rcx, rdx
    rcx = v4281;

    // 0x1410ce9ca: mov rsi, rdx
    rsi = v4281;

    // 0x1410ce9de: mov r10, r11
    r10 = v3248;

    // 0x1410ce9e8: mov rcx, r10
    rcx = v4321;

    // 0x1410ce9ef: mov r9, r10
    r9 = v4321;

    // 0x1410cea21: mov r8, r11
    r8 = v3248;

    // 0x1410cea2b: mov rcx, r8
    rcx = v4399;

    // 0x1410cea32: mov r9, r8
    r9 = v4399;

    // 0x1410cea5d: mov r9, r11
    r9 = v3248;

    // 0x1410cea67: mov rcx, r9
    rcx = v4466;

    // 0x1410cea6e: mov r10, r9
    r10 = v4466;

    // 0x1410cea92: mov r9, qword ptr [rbp - 0x18]
    r9 = v2974;

    // 0x1410ceaa6: sub rax, rdi
    rax = t56;

    // 0x1410ceaa9: add rax, 0x4123e
    rax = t57;

    // 0x1410ceab7: imul rax, r8
    rax = v4550;

    // 0x1410cead6: mov rcx, r11
    rcx = v4600;

    // 0x1410ceadd: mov r8, r11
    r8 = v4600;

    // 0x1410ceaf9: add rax, rdi
    rax = t58;

    // 0x1410ceafc: sub r8, rax
    r8 = t59;

    // 0x1410ceb09: add r10, r8
    r10 = t60;

    // 0x1410ceb10: add r10, rax
    r10 = v4665;

    // 0x1410ceb1d: mov r9, qword ptr [rbp - 0x30]
    r9 = v3373;

    // 0x1410ceb21: mov rsi, r9
    rsi = v4705;

    // 0x1410ceb24: xor rsi, rdx
    rsi = v4703;

    // 0x1410ceb2b: mov rcx, rsi
    rcx = v4716;

    // 0x1410ceb32: mov rax, rsi
    rax = v4716;

    // 0x1410ceb49: mov r8, r9
    r8 = v4705;

    // 0x1410ceb4c: mov r11, r9
    r11 = v4705;

    // 0x1410ceb4f: xor r8, rdi
    r8 = v4752;

    // 0x1410ceb56: mov rcx, r8
    rcx = v4765;

    // 0x1410ceb5d: mov rsi, r8
    rsi = v4765;

    // 0x1410ceb7f: mov rdi, r9
    rdi = v4705;

    // 0x1410ceb82: xor rdi, rdx
    rdi = v4816;

    // 0x1410ceb89: mov rcx, rdi
    rcx = v4827;

    // 0x1410ceb90: mov r8, rdi
    r8 = v4827;

    // 0x1410cebbe: mov r9, r15
    r9 = v2820;

    // 0x1410cebc8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3060;

    // 0x1410cebd9: sub r15, r10
    r15 = t61;

    // 0x1410cebfa: mov rsi, r11
    rsi = v4756;

    // 0x1410cebfd: mov r8, r11
    r8 = v4756;

    // 0x1410cec00: xor r8, rdi
    r8 = v4959;

    // 0x1410cec07: mov rcx, r8
    rcx = v4972;

    // 0x1410cec0e: mov r11, r8
    r11 = v4972;

    // 0x1410cec3f: mov r11, rsi
    r11 = v4961;

    // 0x1410cec42: xor r11, r8
    r11 = v5038;

    // 0x1410cec49: mov rcx, r11
    rcx = v5049;

    // 0x1410cec50: mov rbx, r11
    rbx = v5049;

    // 0x1410cec69: sub rbx, r10
    rbx = t62;

    // 0x1410cec6c: sub rbx, r15
    rbx = v5105;

    // 0x1410cec79: add rax, rbx
    rax = t63;

    // 0x1410cec86: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3265;

    // 0x1410cec8a: mov r8, rsi
    r8 = v5133;

    // 0x1410cec8d: xor r8, rdx
    r8 = t64;

    // 0x1410cec90: imul r8, rdx
    r8 = t65;

    // 0x1410cec94: mov rcx, r8
    rcx = v5144;

    // 0x1410cec97: shr rcx, 0x3c
    rcx = t66;

    // 0x1410cec9b: mov r11, r8
    r11 = v5144;

    // 0x1410cec9e: shr r11, 0x20
    r11 = t67;

    // 0x1410ceca2: shr r11, cl
    r11 = t68;

    // 0x1410cecaf: mov r14, rsi
    r14 = v5133;

    // 0x1410cecb2: xor r14, rbx
    r14 = t69;

    // 0x1410cecb5: imul r14, rbx
    r14 = t70;

    // 0x1410cecb9: mov rcx, r14
    rcx = v5184;

    // 0x1410cecbc: shr rcx, 0x3c
    rcx = t71;

    // 0x1410cecc0: mov r13, r14
    r13 = v5184;

    // 0x1410cecc3: shr r13, 0x20
    r13 = t72;

    // 0x1410cecc7: shr r13, cl
    r13 = t73;

    // 0x1410cecca: xor r11, r8
    r11 = t74;

    // 0x1410ceccd: imul r11, rdx
    r11 = t75;

    // 0x1410cecd1: xor r13, r14
    r13 = t76;

    // 0x1410cecd4: imul r13, rbx
    r13 = t77;

    // 0x1410cecd8: xor r13, r11
    r13 = t78;

    // 0x1410cece5: xor rdx, r13
    rdx = t79;

    // 0x1410cecf2: mov rbx, rsi
    rbx = v5133;

    // 0x1410cecf5: xor rbx, r8
    rbx = t80;

    // 0x1410cecf8: imul rbx, r8
    rbx = t81;

    // 0x1410cecfc: mov rcx, rbx
    rcx = v5262;

    // 0x1410cecff: shr rcx, 0x3c
    rcx = t82;

    // 0x1410ced03: mov r14, rbx
    r14 = v5262;

    // 0x1410ced06: shr r14, 0x20
    r14 = t83;

    // 0x1410ced0a: shr r14, cl
    r14 = t84;

    // 0x1410ced0d: xor r14, rbx
    r14 = t85;

    // 0x1410ced10: imul r14, r8
    r14 = t86;

    // 0x1410ced14: xor r14, r11
    r14 = t87;

    // 0x1410ced21: xor rbx, r14
    rbx = t88;

    // 0x1410ced2e: mov r14, rsi
    r14 = v5133;

    // 0x1410ced31: xor r14, r8
    r14 = t89;

    // 0x1410ced34: imul r14, r8
    r14 = t90;

    // 0x1410ced38: mov rcx, r14
    rcx = v5329;

    // 0x1410ced3b: shr rcx, 0x3c
    rcx = t91;

    // 0x1410ced3f: mov r13, r14
    r13 = v5329;

    // 0x1410ced42: shr r13, 0x20
    r13 = t92;

    // 0x1410ced46: shr r13, cl
    r13 = t93;

    // 0x1410ced49: or rbx, rdx
    rbx = t94;

    // 0x1410ced4c: xor r13, r14
    r13 = t95;

    // 0x1410ced4f: imul r13, r8
    r13 = t96;

    // 0x1410ced53: xor r13, r11
    r13 = t97;

    // 0x1410ced60: xor r8, r13
    r8 = t98;

    // 0x1410ced67: mov r13, qword ptr [rbp - 0x10]
    r13 = v2855;

    // 0x1410ced71: lea r14, [r10 + r15]
    r14 = v4695;

    // 0x1410ced75: add r14, rax
    r14 = v5407;

    // 0x1410ced82: sub rdx, r14
    rdx = t99;

    // 0x1410ced90: or r8, rbx
    r8 = t100;

    // 0x1410ced93: sete r9b
    r9 = t101;

    // 0x1410ced97: or r9d, dword ptr [rbp - 0x60]
    r9 = t102;

    // 0x1410ced9e: add r14, rdx
    r14 = v5409;

    // 0x1410cedab: sub r8, r14
    r8 = t103;

    // 0x1410cedae: add r10, qword ptr [rbp - 0x48]
    r10 = t104;

    // 0x1410cedb2: add r10, r15
    r10 = v5482;

    // 0x1410cedb5: add r10, rax
    r10 = v5490;

    // 0x1410cedb8: add r10, rdx
    r10 = v5498;

    // 0x1410cedc5: add rax, r10
    rax = t105;

    // 0x1410cedcc: add rax, r8
    rax = v5516;

    // 0x1410cedd3: or r12, qword ptr [rbp - 0x58]
    r12 = v4558;

    // 0x1410cedd7: mov rax, qword ptr [rbp - 0x30]
    rax = v3373;

    // 0x1410ceddb: sub rax, qword ptr [rbp - 0x40]
    rax = t106;

    // 0x1410ceddf: mov r10, r12
    r10 = v5547;

    // 0x1410cede2: or r10, qword ptr [rbp - 0x18]
    r10 = v5564;

    // 0x1410cedea: or r10, rdi
    r10 = v5566;

    // 0x1410ceded: imul r10, rax
    r10 = v5556;

    // 0x1410cedfb: mov rbx, rsi
    rbx = v5133;

    // 0x1410cedfe: and rbx, r8
    rbx = t107;

    // 0x1410cee01: add rbx, rbx
    rbx = t108;

    // 0x1410cee04: add r8, rsi
    r8 = t109;

    // 0x1410cee07: mov rcx, r8
    rcx = v5614;

    // 0x1410cee0a: sub r8, rbx
    r8 = t110;

    // 0x1410cee17: mov r14, rsi
    r14 = v5133;

    // 0x1410cee1a: and r14, rbx
    r14 = t111;

    // 0x1410cee1d: and rcx, rbx
    rcx = t112;

    // 0x1410cee20: and r8, rbx
    r8 = t113;

    // 0x1410cee23: mov rbx, rsi
    rbx = v5133;

    // 0x1410cee26: shr rbx, 0x24
    rbx = t114;

    // 0x1410cee2a: shr rsi, 0x23
    rsi = t115;

    // 0x1410cee2e: and esi, 0xdd1511c
    rsi = t116;

    // 0x1410cee39: seta al
    rax = t117;

    // 0x1410cee3c: or eax, esi
    rax = t118;

    // 0x1410cee41: adc ebx, 0
    rbx = t119;

    // 0x1410cee44: sub ebx, eax
    rbx = t120;

    // 0x1410cee46: add ebx, 0x6e8a88e
    rbx = t121;

    // 0x1410cee4c: shl rbx, 0x24
    rbx = t122;

    // 0x1410cee50: or rbx, r8
    rbx = t123;

    // 0x1410cee5d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2820;

    // 0x1410cee7e: or r15, r9
    r15 = v5786;

    // 0x1410cee81: mov r13, qword ptr [rbp - 0x28]
    r13 = v3317;

    // 0x1410cee85: mov r14, r13
    r14 = v5800;

    // 0x1410cee88: sub r14, rbx
    r14 = t124;

    // 0x1410cee8b: imul r14, r15
    r14 = v5804;

    // 0x1410cee8f: add r14, rbx
    r14 = t125;

    // 0x1410cee92: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3222;

    // 0x1410cee96: sub rbx, rcx
    rbx = t126;

    // 0x1410cee99: sub rbx, r10
    rbx = t127;

    // 0x1410ceea0: add rbx, r10
    rbx = v5591;

    // 0x1410ceea3: add rcx, rbx
    rcx = t128;

    // 0x1410ceea6: neg rbx
    rbx = t129;

    // 0x1410ceead: add rbx, rcx
    rbx = v5854;

    // 0x1410ceeb0: mov r10, qword ptr [rbp - 0x70]
    r10 = v2673;

    // 0x1410ceeb4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5528;

    // 0x1410ceebf: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3235;

    // 0x1410ceec3: sub rsi, rdx
    rsi = t130;

    // 0x1410ceed0: add rcx, rsi
    rcx = t131;

    // 0x1410ceee0: imul rcx, r15
    rcx = v5920;

    // 0x1410ceee4: add r8, rcx
    r8 = t132;

    // 0x1410ceeeb: mov r8, qword ptr [rbp - 0x90]
    r8 = v2805;

    // 0x1410ceef2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3291;

    // 0x1410ceef6: sub rcx, r8
    rcx = t133;

    // 0x1410ceef9: sub rcx, rax
    rcx = t134;

    // 0x1410ceefc: mov rsi, rcx
    rsi = v5973;

    // 0x1410cef09: add rcx, rsi
    rcx = t135;

    // 0x1410cef1c: imul rcx, r15
    rcx = v5985;

    // 0x1410cef20: add r8, rcx
    r8 = t136;

    // 0x1410cef2a: mov rax, qword ptr [rbp - 0xb0]
    rax = v2807;

    // 0x1410cef31: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3373;

    // 0x1410cef35: sub rax, rcx
    rax = v6034;

    // 0x1410cef3c: add rax, rcx
    rax = v6036;

    // 0x1410cef46: mov r8, r10
    r8 = v5882;

    // 0x1410cef49: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3330;

    // 0x1410cef50: sub r13, rdx
    r13 = t137;

    // 0x1410cef53: imul r13, r12
    r13 = v6073;

    // 0x1410cef5b: add rdx, r13
    rdx = t138;

    // 0x1410cef5e: mov rax, rdi
    rax = v5080;

    // 0x1410cef61: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4926;

    // 0x1410cef65: or rax, rsi
    rax = v6106;

    // 0x1410cef68: mov r13, qword ptr [rbp - 0x38]
    r13 = v3265;

    // 0x1410cef6c: sub r13, rdx
    r13 = t139;

    // 0x1410cef7d: imul rax, r12
    rax = v6129;

    // 0x1410cef8b: imul r12, rcx
    r12 = v6135;

    // 0x1410cefa0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3356;

    // 0x1410cefa7: sub rsi, rdx
    rsi = t140;

    // 0x1410cefaa: sub rsi, r13
    rsi = v6157;

    // 0x1410cefb1: sub r12, r10
    r12 = v6137;

    // 0x1410cefc5: sub r12, rbx
    r12 = v6177;

    // 0x1410cefd9: or r11, r9
    r11 = v5457;

    // 0x1410cefdc: or r11, qword ptr [rbp - 0x20]
    r11 = v5566;

    // 0x1410cefe0: or r11, rdi
    r11 = v6228;

    // 0x1410cefe3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3304;

    // 0x1410cefea: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3343;

    // 0x1410ceff1: sub rdi, rcx
    rdi = t141;

    // 0x1410ceff4: imul r11, rdi
    r11 = v6246;

    // 0x1410ceff8: add r11, rcx
    r11 = t142;

    // 0x1410cf009: add rdx, r13
    rdx = v6096;

    // 0x1410cf00c: add r13, qword ptr [rbp - 0x28]
    r13 = v6081;

    // 0x1410cf010: add rdx, rsi
    rdx = v6288;

    // 0x1410cf013: add r13, rsi
    r13 = v6296;

    // 0x1410cf016: neg r13
    r13 = t143;

    // 0x1410cf01d: add r13, rdx
    r13 = v6304;

    // 0x1410cf03c: sub r12, r15
    r12 = v6199;

    // 0x1410cf054: add rax, r10
    rax = v6394;

    // 0x1410cf057: add rax, rbx
    rax = v6402;

    // 0x1410cf05a: add rax, r15
    rax = v6410;

    // 0x1410cf05d: add rax, rcx
    rax = v6418;

    // 0x1410cf060: add rax, qword ptr [rbp - 0x10]
    rax = t144;

    // 0x1410cf06e: add rcx, rax
    rcx = t145;

    // 0x1410cf071: mov r12, r8
    r12 = v6069;

    // 0x1410cf07b: pop rbp
    rbp = v2057;

    // 0x14043a428: mov rsp, r12
    rsp = v6452;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5874;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5942;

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
    r9 = v6015;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6050;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6258;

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
    rdi = v5816;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6332;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6480;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6480;

    // 0x140016112: imul r9, r8
    r9 = t146;

    // 0x140016116: mov r10, r9
    r10 = v6596;

    // 0x140016119: shr r10, 0x20
    r10 = t147;

    // 0x14001611d: mov rcx, r9
    rcx = v6596;

    // 0x140016120: shr rcx, 0x3c
    rcx = t148;

    // 0x140016124: shr r10, cl
    r10 = t149;

    // 0x140016127: xor r10, r9
    r10 = t150;

    // 0x14001612a: imul r10, r8
    r10 = t151;

    // 0x14001612e: xor r10, rax
    r10 = t152;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t153;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t154;

    // 0x140016155: xor rcx, rax
    rcx = t155;

    // 0x140016158: xor rcx, rdx
    rcx = t156;

    // 0x140016165: imul rax, r10
    rax = t157;

    // 0x140016170: sub rdx, rax
    rdx = t158;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t159;
    *(uint8_t*)0x7fff001fee4e = t160;
    *(uint8_t*)0x7fff001fee4d = t161;
    *(uint8_t*)0x7fff001fee4c = t162;
    *(uint8_t*)0x7fff001fee4b = t163;
    *(uint8_t*)0x7fff001fee4a = t164;
    *(uint8_t*)0x7fff001fee49 = t165;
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
    *(uint8_t*)0x7fff001fee77 = t166;
    *(uint8_t*)0x7fff001fee76 = t167;
    *(uint8_t*)0x7fff001fee75 = t168;
    *(uint8_t*)0x7fff001fee74 = t169;
    *(uint8_t*)0x7fff001fee73 = t170;
    *(uint8_t*)0x7fff001fee72 = t171;
    *(uint8_t*)0x7fff001fee71 = t172;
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
    *(uint8_t*)0x7fff001fee97 = t173;
    *(uint8_t*)0x7fff001fee96 = t174;
    *(uint8_t*)0x7fff001fee95 = t175;
    *(uint8_t*)0x7fff001fee94 = t176;
    *(uint8_t*)0x7fff001fee93 = t177;
    *(uint8_t*)0x7fff001fee92 = t178;
    *(uint8_t*)0x7fff001fee91 = t179;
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
    *(uint8_t*)0x7fff001feecf = t180;
    *(uint8_t*)0x7fff001feece = t181;
    *(uint8_t*)0x7fff001feecd = t182;
    *(uint8_t*)0x7fff001feecc = t183;
    *(uint8_t*)0x7fff001feecb = t184;
    *(uint8_t*)0x7fff001feeca = t185;
    *(uint8_t*)0x7fff001feec9 = t186;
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
    *(uint8_t*)0x7fff001fee27 = t187;
    *(uint8_t*)0x7fff001fee26 = t188;
    *(uint8_t*)0x7fff001fee25 = t189;
    *(uint8_t*)0x7fff001fee24 = t190;
    *(uint8_t*)0x7fff001fee23 = t191;
    *(uint8_t*)0x7fff001fee22 = t192;
    *(uint8_t*)0x7fff001fee21 = t193;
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
    *(uint8_t*)0x7fff001fef2f = t194;
    *(uint8_t*)0x7fff001fef2e = t195;
    *(uint8_t*)0x7fff001fef2d = t196;
    *(uint8_t*)0x7fff001fef2c = t197;
    *(uint8_t*)0x7fff001fef2b = t198;
    *(uint8_t*)0x7fff001fef2a = t199;
    *(uint8_t*)0x7fff001fef29 = t200;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t201;
    *(uint8_t*)0x7fff001fef3e = t202;
    *(uint8_t*)0x7fff001fef3d = t203;
    *(uint8_t*)0x7fff001fef3c = t204;
    *(uint8_t*)0x7fff001fef3b = t205;
    *(uint8_t*)0x7fff001fef3a = t206;
    *(uint8_t*)0x7fff001fef39 = t207;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t208;
    *(uint8_t*)0x7fff001fef46 = t209;
    *(uint8_t*)0x7fff001fef45 = t210;
    *(uint8_t*)0x7fff001fef44 = t211;
    *(uint8_t*)0x7fff001fef43 = t212;
    *(uint8_t*)0x7fff001fef42 = t213;
    *(uint8_t*)0x7fff001fef41 = t214;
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
    *(uint8_t*)0x7fff001fef67 = t215;
    *(uint8_t*)0x7fff001fef66 = t216;
    *(uint8_t*)0x7fff001fef65 = t217;
    *(uint8_t*)0x7fff001fef64 = t218;
    *(uint8_t*)0x7fff001fef63 = t219;
    *(uint8_t*)0x7fff001fef62 = t220;
    *(uint8_t*)0x7fff001fef61 = t221;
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
    *(uint8_t*)0x7fff001fef97 = t222;
    *(uint8_t*)0x7fff001fef96 = t223;
    *(uint8_t*)0x7fff001fef95 = t224;
    *(uint8_t*)0x7fff001fef94 = t225;
    *(uint8_t*)0x7fff001fef93 = t226;
    *(uint8_t*)0x7fff001fef92 = t227;
    *(uint8_t*)0x7fff001fef91 = t228;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t229;
    *(uint8_t*)0x7fff001fef9e = t230;
    *(uint8_t*)0x7fff001fef9d = t231;
    *(uint8_t*)0x7fff001fef9c = t232;
    *(uint8_t*)0x7fff001fef9b = t233;
    *(uint8_t*)0x7fff001fef9a = t234;
    *(uint8_t*)0x7fff001fef99 = t235;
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
    *(uint8_t*)0x7fff001fefb7 = t236;
    *(uint8_t*)0x7fff001fefb6 = t237;
    *(uint8_t*)0x7fff001fefb5 = t238;
    *(uint8_t*)0x7fff001fefb4 = t239;
    *(uint8_t*)0x7fff001fefb3 = t240;
    *(uint8_t*)0x7fff001fefb2 = t241;
    *(uint8_t*)0x7fff001fefb1 = t242;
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

    // 0x140476040: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f1093: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f10a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400f10b6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa7;
    *(uint8_t*)0x7fff001fefe6 = 0x66;
    *(uint8_t*)0x7fff001fefe5 = 0x3a;
    *(uint8_t*)0x7fff001fefe4 = 0x44;
    *(uint8_t*)0x7fff001fefe3 = 0xde;
    *(uint8_t*)0x7fff001fefe2 = 0x37;
    *(uint8_t*)0x7fff001fefe1 = 0xe5;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1410ce49d: push rbp
    *(uint8_t*)0x7fff001fee37 = t215;
    *(uint8_t*)0x7fff001fee36 = t216;
    *(uint8_t*)0x7fff001fee35 = t217;
    *(uint8_t*)0x7fff001fee34 = t218;
    *(uint8_t*)0x7fff001fee33 = t219;
    *(uint8_t*)0x7fff001fee32 = t220;
    *(uint8_t*)0x7fff001fee31 = t221;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410ce4b8: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x1410ce4d1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb50723c36597755b;

    // 0x1410ce4d4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1410ce4e4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb50723c36597755c;

    // 0x1410ce558: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6dd0e32767a021e;

    // 0x1410ce561: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2974;

    // 0x1410ce56b: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1410ce5a2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf0c9ab200edf4ed8;

    // 0x1410ce5ac: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3060;

    // 0x1410ce626: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xa1;
    *(uint8_t*)0x7fff001fedee = 0x4a;
    *(uint8_t*)0x7fff001feded = 0x72;
    *(uint8_t*)0x7fff001fedec = 0xef;
    *(uint8_t*)0x7fff001fedeb = 0xd1;
    *(uint8_t*)0x7fff001fedea = 0xbd;
    *(uint8_t*)0x7fff001fede9 = 0xf7;
    *(uint64_t*)0x7fff001fede8 = v3209;

    // 0x1410ce62f: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t243;
    *(uint8_t*)0x7fff001fedf6 = t244;
    *(uint8_t*)0x7fff001fedf5 = t245;
    *(uint8_t*)0x7fff001fedf4 = t246;
    *(uint8_t*)0x7fff001fedf3 = t247;
    *(uint8_t*)0x7fff001fedf2 = t248;
    *(uint8_t*)0x7fff001fedf1 = t249;
    *(uint64_t*)0x7fff001fedf0 = v3222;

    // 0x1410ce638: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t250;
    *(uint8_t*)0x7fff001fedbe = t251;
    *(uint8_t*)0x7fff001fedbd = t252;
    *(uint8_t*)0x7fff001fedbc = t253;
    *(uint8_t*)0x7fff001fedbb = t254;
    *(uint8_t*)0x7fff001fedba = t255;
    *(uint8_t*)0x7fff001fedb9 = t256;
    *(uint64_t*)0x7fff001fedb8 = v3235;

    // 0x1410ce649: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1410ce655: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t257;
    *(uint8_t*)0x7fff001fedfe = t258;
    *(uint8_t*)0x7fff001fedfd = t259;
    *(uint8_t*)0x7fff001fedfc = t260;
    *(uint8_t*)0x7fff001fedfb = t261;
    *(uint8_t*)0x7fff001fedfa = t262;
    *(uint8_t*)0x7fff001fedf9 = t263;
    *(uint64_t*)0x7fff001fedf8 = v3265;

    // 0x1410ce661: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3278;

    // 0x1410ce66c: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t264;
    *(uint8_t*)0x7fff001fedb6 = t265;
    *(uint8_t*)0x7fff001fedb5 = t266;
    *(uint8_t*)0x7fff001fedb4 = t267;
    *(uint8_t*)0x7fff001fedb3 = t268;
    *(uint8_t*)0x7fff001fedb2 = t269;
    *(uint8_t*)0x7fff001fedb1 = t270;
    *(uint64_t*)0x7fff001fedb0 = v3291;

    // 0x1410ce677: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t271;
    *(uint8_t*)0x7fff001fed8e = t272;
    *(uint8_t*)0x7fff001fed8d = t273;
    *(uint8_t*)0x7fff001fed8c = t274;
    *(uint8_t*)0x7fff001fed8b = t275;
    *(uint8_t*)0x7fff001fed8a = t276;
    *(uint8_t*)0x7fff001fed89 = t277;
    *(uint64_t*)0x7fff001fed88 = v3304;

    // 0x1410ce685: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t278;
    *(uint8_t*)0x7fff001fee0e = t279;
    *(uint8_t*)0x7fff001fee0d = t280;
    *(uint8_t*)0x7fff001fee0c = t281;
    *(uint8_t*)0x7fff001fee0b = t282;
    *(uint8_t*)0x7fff001fee0a = t283;
    *(uint8_t*)0x7fff001fee09 = t284;
    *(uint64_t*)0x7fff001fee08 = v3317;

    // 0x1410ce690: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t285;
    *(uint8_t*)0x7fff001fedae = t286;
    *(uint8_t*)0x7fff001fedad = t287;
    *(uint8_t*)0x7fff001fedac = t288;
    *(uint8_t*)0x7fff001fedab = t289;
    *(uint8_t*)0x7fff001fedaa = t290;
    *(uint8_t*)0x7fff001feda9 = t291;
    *(uint64_t*)0x7fff001feda8 = v3330;

    // 0x1410ce69e: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xb8;
    *(uint8_t*)0x7fff001fed96 = 0xc7;
    *(uint8_t*)0x7fff001fed95 = 0x1c;
    *(uint8_t*)0x7fff001fed94 = 0xf5;
    *(uint8_t*)0x7fff001fed93 = 0xdb;
    *(uint8_t*)0x7fff001fed92 = 0x1d;
    *(uint8_t*)0x7fff001fed91 = 0x73;
    *(uint64_t*)0x7fff001fed90 = v3343;

    // 0x1410ce6a9: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3356;

    // 0x1410ce6b8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3373;

    // 0x1410ce6f7: mov qword ptr [r9 + rbx], rsi
    *(uint8_t*)0x7fff001fed77 = t292;
    *(uint8_t*)0x7fff001fed76 = t293;
    *(uint8_t*)0x7fff001fed75 = t294;
    *(uint8_t*)0x7fff001fed74 = t295;
    *(uint8_t*)0x7fff001fed73 = t296;
    *(uint8_t*)0x7fff001fed72 = t297;
    *(uint8_t*)0x7fff001fed71 = t298;
    *(uint64_t*)0x7fff001fed70 = v3250;

    // 0x1410ce736: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2855;

    // 0x1410ce73a: mov qword ptr [rdi + rbx], r8
    *(uint64_t*)0x7fff001fed70 = v3373;

    // 0x1410ce772: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2870;

    // 0x1410ce77d: mov qword ptr [rdi + rbx], rdx
    *(uint8_t*)0x7fff001fed77 = 0x2f;
    *(uint8_t*)0x7fff001fed76 = 0x65;
    *(uint8_t*)0x7fff001fed75 = 0xbe;
    *(uint8_t*)0x7fff001fed74 = 0x83;
    *(uint8_t*)0x7fff001fed73 = 0x61;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0x46;
    *(uint64_t*)0x7fff001fed70 = v3417;

    // 0x1410ce9a2: cmp rsi, rax
    *(bytes<0>*)<sym> = t299;

    // 0x1410ce9a9: and edi, edx
    *(bytes<0>*)<sym> = t300;

    // 0x1410ceab3: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4558;

    // 0x1410ceae7: mov qword ptr [r13 + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3940;

    // 0x1410cebc1: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0xa7;
    *(uint8_t*)0x7fff001fede6 = 0x66;
    *(uint8_t*)0x7fff001fede5 = 0x3a;
    *(uint8_t*)0x7fff001fede4 = 0x44;
    *(uint8_t*)0x7fff001fede3 = 0xde;
    *(uint8_t*)0x7fff001fede2 = 0x37;
    *(uint8_t*)0x7fff001fede1 = 0xe5;
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x1410cebdf: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4926;

    // 0x1410cec2e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc6ebe46a11d96e43;

    // 0x1410ced97: or r9d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t301;

    // 0x1410cedcf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
    *(uint64_t*)0x7fff001fee20 = v5528;

    // 0x1410cede6: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5566;

    // 0x1410cee2e: and esi, 0xdd1511c
    *(bytes<0>*)<sym> = t309;

    // 0x1410cee36: cmp r8, rcx
    *(bytes<0>*)<sym> = t310;

    // 0x1410cee3c: or eax, esi
    *(bytes<0>*)<sym> = t311;

    // 0x1410cee3e: cmp rcx, r14
    *(bytes<0>*)<sym> = t312;

    // 0x1410cee41: adc ebx, 0
    *(bytes<0>*)<sym> = t313;

    // 0x1410cee44: sub ebx, eax
    *(bytes<0>*)<sym> = t314;

    // 0x1410cee46: add ebx, 0x6e8a88e
    *(bytes<0>*)<sym> = t315;

    // 0x1410ceeb8: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t316;
    *(uint8_t*)0x7fff001fee46 = t317;
    *(uint8_t*)0x7fff001fee45 = t318;
    *(uint8_t*)0x7fff001fee44 = t319;
    *(uint8_t*)0x7fff001fee43 = t320;
    *(uint8_t*)0x7fff001fee42 = t321;
    *(uint8_t*)0x7fff001fee41 = t322;
    *(uint64_t*)0x7fff001fee40 = v5884;

    // 0x1410ceebb: mov qword ptr [r10 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
    *(uint64_t*)0x7fff001fee48 = v5874;

    // 0x1410ceee7: mov qword ptr [r10 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
    *(uint64_t*)0x7fff001fee70 = v5942;

    // 0x1410cef23: mov qword ptr [r10 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t337;
    *(uint8_t*)0x7fff001fef2e = t338;
    *(uint8_t*)0x7fff001fef2d = t339;
    *(uint8_t*)0x7fff001fef2c = t340;
    *(uint8_t*)0x7fff001fef2b = t341;
    *(uint8_t*)0x7fff001fef2a = t342;
    *(uint8_t*)0x7fff001fef29 = t343;
    *(uint64_t*)0x7fff001fef28 = v6015;

    // 0x1410cef3f: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6050;

    // 0x1410cef57: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t344;
    *(uint8_t*)0x7fff001fee0e = t345;
    *(uint8_t*)0x7fff001fee0d = t346;
    *(uint8_t*)0x7fff001fee0c = t347;
    *(uint8_t*)0x7fff001fee0b = t348;
    *(uint8_t*)0x7fff001fee0a = t349;
    *(uint8_t*)0x7fff001fee09 = t350;
    *(uint64_t*)0x7fff001fee08 = v6081;

    // 0x1410ceffb: mov qword ptr [r8 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t351;
    *(uint8_t*)0x7fff001fef46 = t352;
    *(uint8_t*)0x7fff001fef45 = t353;
    *(uint8_t*)0x7fff001fef44 = t354;
    *(uint8_t*)0x7fff001fef43 = t355;
    *(uint8_t*)0x7fff001fef42 = t356;
    *(uint8_t*)0x7fff001fef41 = t357;
    *(uint64_t*)0x7fff001fef40 = v6258;

    // 0x1410cf002: mov qword ptr [r8 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t358;
    *(uint8_t*)0x7fff001fef9e = t359;
    *(uint8_t*)0x7fff001fef9d = t360;
    *(uint8_t*)0x7fff001fef9c = t361;
    *(uint8_t*)0x7fff001fef9b = t362;
    *(uint8_t*)0x7fff001fef9a = t363;
    *(uint8_t*)0x7fff001fef99 = t364;
    *(uint64_t*)0x7fff001fef98 = v5816;

    // 0x1410cf020: mov qword ptr [r8 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t365;
    *(uint8_t*)0x7fff001fefb6 = t366;
    *(uint8_t*)0x7fff001fefb5 = t367;
    *(uint8_t*)0x7fff001fefb4 = t368;
    *(uint8_t*)0x7fff001fefb3 = t369;
    *(uint8_t*)0x7fff001fefb2 = t370;
    *(uint8_t*)0x7fff001fefb1 = t371;
    *(uint64_t*)0x7fff001fefb0 = v6332;

    // 0x1410cf035: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x51;
    *(uint8_t*)0x7fff001fefde = 0xdb;
    *(uint8_t*)0x7fff001fefdd = 0xb1;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x9b;
    *(uint8_t*)0x7fff001fefda = 0xd9;
    *(uint8_t*)0x7fff001fefd9 = 0xe6;
    *(uint64_t*)0x7fff001fefd8 = v6353;

    // 0x14043a42b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xa4;
    *(uint64_t*)0x7fff001fee38 = 0x14043a430;

    // 0x14043a438: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xa4;
    *(uint64_t*)0x7fff001feff8 = 0x14043a43c;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t372;
    *(uint8_t*)0x7fff001feff6 = t373;
    *(uint8_t*)0x7fff001feff5 = t374;
    *(uint8_t*)0x7fff001feff4 = t375;
    *(uint8_t*)0x7fff001feff3 = t376;
    *(uint8_t*)0x7fff001feff2 = t377;
    *(uint8_t*)0x7fff001feff1 = t378;
    *(uint64_t*)0x7fff001feff0 = v6500;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t379;
    *(uint8_t*)0x7fff001fefee = t380;
    *(uint8_t*)0x7fff001fefed = t381;
    *(uint8_t*)0x7fff001fefec = t382;
    *(uint8_t*)0x7fff001fefeb = t383;
    *(uint8_t*)0x7fff001fefea = t384;
    *(uint8_t*)0x7fff001fefe9 = t385;
    *(uint64_t*)0x7fff001fefe8 = v6530;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xc23adf5e497775e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xc23adf5e497775e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xc23adf5e497775e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xc23adf5e497775e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xc23adf5e497775e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xc23adf5e497775ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xc23adf5e497775ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xc23adf5e497775ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xc23adf5e497775f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xc23adf5e497775f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xc23adf5e497775f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xc23adf5e497775f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xc23adf5e497775f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0xc23adf5e497775fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0xc23adf5e497775fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0xc23adf5e497775fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0xc23adf5e49777600: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0xc23adf5e49777602: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0xc23adf5e49777604: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0xc23adf5e49777606: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0xc23adf5e49777608: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0xc23adf5e4977760a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0xc23adf5e4977760c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0xc23adf5e4977760e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0xc23adf5e49777610: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xc23adf5e49777612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0xc23adf5e49777614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0xc23adf5e49777616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0xc23adf5e49777618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xc23adf5e4977761a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xc23adf5e4977761c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0xc23adf5e4977761e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0xc23adf5e49777620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xc23adf5e49777622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xc23adf5e49777624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xc23adf5e49777626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xc23adf5e49777628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xc23adf5e4977762a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xc23adf5e4977762c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0xc23adf5e4977762e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0xc23adf5e49777630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0xc23adf5e49777632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xc23adf5e49777634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;
```
