# Devirtualized pseudocode — chain driver_140449633

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140449633` |
| seed | `0x3fe49927819e5420` |
| insns_emulated | `3492` |
| expected_insns | `828` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95376691a760ee34` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 791 |
| raw mem_writes | 6209 |
| stmts after lifting | 1880 |
| constant-only writes before fold | 1092 |
| constant-only writes after fold  | 1092 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 557 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x95376691a760d9e0
   rcx = 0x140329ec4
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x95376691a760ee36
```

## CSE common sub-expressions

```
    t1 = (v3239 + v3027)
    t2 = (v3027 + v2051)
    t3 = (v4121 ^ v4119)
    t4 = (v4123 * v4119)
    t5 = (v4134 >> 0x3c)
    t6 = (v4143 >> 0x20)
    t7 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
    t8 = (v4152 ^ v4130)
    t9 = (v4186 * v4119)
   t10 = (v4199 ^ v4197)
   t11 = (v4201 * v4197)
   t12 = (v4212 >> 0x3c)
   t13 = (v4221 >> 0x20)
   t14 = (v4223 >> (zext<64>(extract<7:0>(v4214)) & 0x3f))
   t15 = (v4230 ^ v4208)
   t16 = (v4237 * v4197)
   t17 = (v4244 ^ v4193)
   t18 = (v4257 ^ v4255)
   t19 = (v4259 * v4255)
   t20 = (v4270 >> 0x3c)
   t21 = (v4279 >> 0x20)
   t22 = (v4281 >> (zext<64>(extract<7:0>(v4272)) & 0x3f))
   t23 = (v4295 + v4248)
   t24 = (v4288 ^ v4266)
   t25 = (v4305 * v4255)
   t26 = (v4312 ^ v4193)
   t27 = (v4325 ^ v4323)
   t28 = (v4327 * v4323)
   t29 = (v4338 >> 0x3c)
   t30 = (v4347 >> 0x20)
   t31 = (v4349 >> (zext<64>(extract<7:0>(v4340)) & 0x3f))
   t32 = (v4363 ^ v4316)
   t33 = (v4356 ^ v4334)
   t34 = (v4372 * v4323)
   t35 = (v4379 ^ v4193)
   t36 = (v4390 ^ v4383)
   t37 = (v4392 | v4365)
   t38 = concat(0x0, ((v4428 == 1) ? 0x1 : 0x0))
   t39 = (v3647 ^ v4432)
   t40 = (v4434 * v4432)
   t41 = (v4445 >> 0x3c)
   t42 = (v4454 >> 0x20)
   t43 = (v4456 >> (zext<64>(extract<7:0>(v4447)) & 0x3f))
   t44 = (v4463 ^ v4441)
   t45 = (v4470 * v4432)
   t46 = (v4477 ^ v4193)
   t47 = concat(0x0, ((v4496 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4502)
   t49 = (v4297 * v4503)
   t50 = (v4730 - v4706)
   t51 = (v4920 - v4938)
   t52 = (v4954 + v4946)
   t53 = (v5172 - v5008)
   t54 = (v5377 - v5008)
   t55 = (v5395 + v5387)
   t56 = (v5409 ^ v5405)
   t57 = (v5411 * v5405)
   t58 = (v5422 >> 0x3c)
   t59 = (v5431 >> 0x20)
   t60 = (v5433 >> (zext<64>(extract<7:0>(v5424)) & 0x3f))
   t61 = (v5440 ^ v5418)
   t62 = (v5456 ^ v5454)
   t63 = (v5458 * v5454)
   t64 = (v5469 >> 0x3c)
   t65 = (v5478 >> 0x20)
   t66 = (v5480 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
   t67 = (v5447 * v5405)
   t68 = (v5487 ^ v5465)
   t69 = (v5498 * v5454)
   t70 = (v5494 ^ v5505)
   t71 = (v5518 ^ v5516)
   t72 = (v5520 * v5516)
   t73 = (v5531 >> 0x3c)
   t74 = (v5540 >> 0x20)
   t75 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
   t76 = (v5556 ^ v5509)
   t77 = (v5549 ^ v5527)
   t78 = (v5565 * v5516)
   t79 = (v5572 ^ v5505)
   t80 = (v5583 ^ v5576)
   t81 = (v5585 | v5558)
   t82 = (v5601 ^ v5599)
   t83 = (v5603 * v5599)
   t84 = (v5614 >> 0x3c)
   t85 = (v5623 >> 0x20)
   t86 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
   t87 = (v5632 ^ v5610)
   t88 = (v5639 * v5599)
   t89 = (v5646 ^ v5505)
   t90 = (v5657 ^ v5650)
   t91 = (v5659 | v5592)
   t92 = concat(0x0, ((v5728 == 1) ? 0x1 : 0x0))
   t93 = (v5741 ^ v5739)
   t94 = (v5743 * v5739)
   t95 = (v5754 >> 0x3c)
   t96 = (v5763 >> 0x20)
   t97 = (v5765 >> (zext<64>(extract<7:0>(v5756)) & 0x3f))
   t98 = (v5772 ^ v5750)
   t99 = (v5779 * v5739)
  t100 = (v5786 ^ v5505)
  t101 = (v5797 - v5008)
  t102 = (v5831 + v5823)
  t103 = (v5008 + v3593)
  t104 = (v5898 - v3632)
  t105 = (v5900 - v5891)
  t106 = (v5916 + v5908)
  t107 = (v5939 * v5918)
  t108 = (v5967 - v5941)
  t109 = (v5983 + v5975)
  t110 = (v5790 - v6022)
  t111 = (v6124 + v6116)
  t112 = (v6187 * v5937)
  t113 = (v5887 + v6193)
  t114 = (v6195 + 0x8799f)
  t115 = (v6229 + v6189)
  t116 = (v6256 + v6264)
  t117 = (v6193 + v6283)
  t118 = (v6303 + v6264)
  t119 = (v6378 - v6376)
  t120 = (v6388 + v6376)
  t121 = (v6426 + v6418)
  t122 = (v6490 + v6494)
  t123 = (v6515 + v6494)
  t124 = (v6556 * v4503)
  t125 = (v6562 - v6558)
  t126 = (v6548 - v6578)
  t127 = -(v6578)
  t128 = (v6578 + v6546)
  t129 = (v6594 - v6546)
  t130 = (v6718 * v6720)
  t131 = zext<?>(v6726)
  t132 = (v6729 - v6727)
  t133 = (v6720 * v6731)
  t134 = (v6743 - v6727)
  t135 = (v6745 - v6739)
  t136 = (v6727 + v6739)
  t137 = (v6731 - v6739)
  t138 = (v6722 + v3632)
  t139 = (v6913 + v6905)
  t140 = (v6915 + v6197)
  t141 = extract<63:56>(v2048)
  t142 = extract<55:48>(v2048)
  t143 = extract<47:40>(v2048)
  t144 = extract<39:32>(v2048)
  t145 = extract<31:24>(v2048)
  t146 = extract<23:16>(v2048)
  t147 = extract<15:8>(v2048)
  t148 = extract<63:56>(v2050)
  t149 = extract<55:48>(v2050)
  t150 = extract<47:40>(v2050)
  t151 = extract<39:32>(v2050)
  t152 = extract<31:24>(v2050)
  t153 = extract<23:16>(v2050)
  t154 = extract<15:8>(v2050)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2058)
  t163 = extract<55:48>(v2058)
  t164 = extract<47:40>(v2058)
  t165 = extract<39:32>(v2058)
  t166 = extract<31:24>(v2058)
  t167 = extract<23:16>(v2058)
  t168 = extract<15:8>(v2058)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2057)
  t198 = extract<55:48>(v2057)
  t199 = extract<47:40>(v2057)
  t200 = extract<39:32>(v2057)
  t201 = extract<31:24>(v2057)
  t202 = extract<23:16>(v2057)
  t203 = extract<15:8>(v2057)
  t204 = extract<63:56>(v2403)
  t205 = extract<55:48>(v2403)
  t206 = extract<47:40>(v2403)
  t207 = extract<39:32>(v2403)
  t208 = extract<31:24>(v2403)
  t209 = extract<23:16>(v2403)
  t210 = extract<15:8>(v2403)
  t211 = extract<63:56>(v2059)
  t212 = extract<55:48>(v2059)
  t213 = extract<47:40>(v2059)
  t214 = extract<39:32>(v2059)
  t215 = extract<31:24>(v2059)
  t216 = extract<23:16>(v2059)
  t217 = extract<15:8>(v2059)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<63:56>(v3241)
  t226 = extract<55:48>(v3241)
  t227 = extract<47:40>(v3241)
  t228 = extract<39:32>(v3241)
  t229 = extract<31:24>(v3241)
  t230 = extract<23:16>(v3241)
  t231 = extract<15:8>(v3241)
  t232 = extract<63:56>(v3260)
  t233 = extract<55:48>(v3260)
  t234 = extract<47:40>(v3260)
  t235 = extract<39:32>(v3260)
  t236 = extract<31:24>(v3260)
  t237 = extract<23:16>(v3260)
  t238 = extract<15:8>(v3260)
  t239 = extract<63:56>(v3606)
  t240 = extract<55:48>(v3606)
  t241 = extract<47:40>(v3606)
  t242 = extract<39:32>(v3606)
  t243 = extract<31:24>(v3606)
  t244 = extract<23:16>(v3606)
  t245 = extract<15:8>(v3606)
  t246 = extract<63:56>(v3619)
  t247 = extract<55:48>(v3619)
  t248 = extract<47:40>(v3619)
  t249 = extract<39:32>(v3619)
  t250 = extract<31:24>(v3619)
  t251 = extract<23:16>(v3619)
  t252 = extract<15:8>(v3619)
  t253 = extract<63:56>(v3634)
  t254 = extract<55:48>(v3634)
  t255 = extract<47:40>(v3634)
  t256 = extract<39:32>(v3634)
  t257 = extract<31:24>(v3634)
  t258 = extract<23:16>(v3634)
  t259 = extract<15:8>(v3634)
  t260 = extract<63:56>(v3649)
  t261 = extract<55:48>(v3649)
  t262 = extract<47:40>(v3649)
  t263 = extract<39:32>(v3649)
  t264 = extract<31:24>(v3649)
  t265 = extract<23:16>(v3649)
  t266 = extract<15:8>(v3649)
  t267 = (v4481 - v4488)
  t268 = (extract<31:0>(v4500) & extract<31:0>(v4430))
  t269 = extract<63:56>(v4503)
  t270 = extract<55:48>(v4503)
  t271 = extract<47:40>(v4503)
  t272 = extract<39:32>(v4503)
  t273 = extract<31:24>(v4502)
  t274 = extract<23:16>(v4502)
  t275 = extract<15:8>(v4502)
  t276 = extract<63:56>(v5918)
  t277 = extract<55:48>(v5918)
  t278 = extract<47:40>(v5918)
  t279 = extract<39:32>(v5918)
  t280 = extract<31:24>(v5918)
  t281 = extract<23:16>(v5918)
  t282 = extract<15:8>(v5918)
  t283 = extract<63:56>(v5941)
  t284 = extract<55:48>(v5941)
  t285 = extract<47:40>(v5941)
  t286 = extract<39:32>(v5941)
  t287 = extract<31:24>(v5941)
  t288 = extract<23:16>(v5941)
  t289 = extract<15:8>(v5941)
  t290 = extract<63:56>(v5985)
  t291 = extract<55:48>(v5985)
  t292 = extract<47:40>(v5985)
  t293 = extract<39:32>(v5985)
  t294 = extract<31:24>(v5985)
  t295 = extract<23:16>(v5985)
  t296 = extract<15:8>(v5985)
  t297 = extract<63:56>(v6197)
  t298 = extract<55:48>(v6197)
  t299 = extract<47:40>(v6197)
  t300 = extract<39:32>(v6197)
  t301 = extract<31:24>(v6197)
  t302 = extract<23:16>(v6197)
  t303 = extract<15:8>(v6197)
  t304 = extract<63:56>(v6457)
  t305 = extract<55:48>(v6457)
  t306 = extract<47:40>(v6457)
  t307 = extract<39:32>(v6457)
  t308 = extract<31:24>(v6457)
  t309 = extract<23:16>(v6457)
  t310 = extract<15:8>(v6457)
  t311 = extract<63:56>(v6447)
  t312 = extract<55:48>(v6447)
  t313 = extract<47:40>(v6447)
  t314 = extract<39:32>(v6447)
  t315 = extract<31:24>(v6447)
  t316 = extract<23:16>(v6447)
  t317 = extract<15:8>(v6447)
  t318 = extract<63:56>(v6496)
  t319 = extract<55:48>(v6496)
  t320 = extract<47:40>(v6496)
  t321 = extract<39:32>(v6496)
  t322 = extract<31:24>(v6496)
  t323 = extract<23:16>(v6496)
  t324 = extract<15:8>(v6496)
  t325 = extract<63:56>(v6519)
  t326 = extract<55:48>(v6519)
  t327 = extract<47:40>(v6519)
  t328 = extract<39:32>(v6519)
  t329 = extract<31:24>(v6519)
  t330 = extract<23:16>(v6519)
  t331 = extract<15:8>(v6519)
  t332 = extract<63:56>(v6666)
  t333 = extract<55:48>(v6666)
  t334 = extract<47:40>(v6666)
  t335 = extract<39:32>(v6666)
  t336 = extract<31:24>(v6666)
  t337 = extract<23:16>(v6666)
  t338 = extract<15:8>(v6666)
  t339 = extract<63:56>(v6703)
  t340 = extract<55:48>(v6703)
  t341 = extract<47:40>(v6703)
  t342 = extract<39:32>(v6703)
  t343 = extract<31:24>(v6703)
  t344 = extract<23:16>(v6703)
  t345 = extract<15:8>(v6703)
  t346 = extract<31:0>(v6701)
  t347 = extract<63:56>(v6801)
  t348 = extract<55:48>(v6801)
  t349 = extract<47:40>(v6801)
  t350 = extract<39:32>(v6801)
  t351 = extract<31:24>(v6801)
  t352 = extract<23:16>(v6801)
  t353 = extract<15:8>(v6801)
  t354 = extract<7:0>(v6989)
  t355 = (0x2 * extract<7:0>(v6989))
  t356 = (0x3 * extract<7:0>(v6989))
  t357 = (0x4 * extract<7:0>(v6989))
  t358 = (0x5 * extract<7:0>(v6989))
  t359 = (0x6 * extract<7:0>(v6989))
  t360 = (0x7 * extract<7:0>(v6989))
  t361 = (0x8 * extract<7:0>(v6989))
  t362 = (0x9 * extract<7:0>(v6989))
  t363 = (0xa * extract<7:0>(v6989))
  t364 = (0xb * extract<7:0>(v6989))
  t365 = (0xc * extract<7:0>(v6989))
  t366 = (0xd * extract<7:0>(v6989))
  t367 = (0xe * extract<7:0>(v6989))
  t368 = (0xf * extract<7:0>(v6989))
  t369 = (0x10 * extract<7:0>(v6989))
  t370 = (0x11 * extract<7:0>(v6989))
  t371 = (0x12 * extract<7:0>(v6989))
  t372 = (0x13 * extract<7:0>(v6989))
  t373 = (0x14 * extract<7:0>(v6989))
  t374 = (0x15 * extract<7:0>(v6989))
  t375 = (0x16 * extract<7:0>(v6989))
  t376 = (0x17 * extract<7:0>(v6989))
  t377 = (0x18 * extract<7:0>(v6989))
  t378 = (0x19 * extract<7:0>(v6989))
  t379 = (0x1a * extract<7:0>(v6989))
  t380 = (0x1b * extract<7:0>(v6989))
  t381 = (0x1c * extract<7:0>(v6989))
  t382 = (0x1d * extract<7:0>(v6989))
  t383 = (0x1e * extract<7:0>(v6989))
  t384 = (0x1f * extract<7:0>(v6989))
  t385 = (0x20 * extract<7:0>(v6989))
  t386 = (0x21 * extract<7:0>(v6989))
  t387 = (0x22 * extract<7:0>(v6989))
  t388 = (0x23 * extract<7:0>(v6989))
  t389 = (0x24 * extract<7:0>(v6989))
  t390 = (0x25 * extract<7:0>(v6989))
  t391 = (0x26 * extract<7:0>(v6989))
  t392 = (0x27 * extract<7:0>(v6989))
  t393 = (0x28 * extract<7:0>(v6989))
  t394 = (0x29 * extract<7:0>(v6989))
  t395 = (0x2a * extract<7:0>(v6989))
  t396 = (0x2b * extract<7:0>(v6989))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141554f86: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410aab85: mov rbp, rsp
    rbp = v2770;

    // 0x1410aab8f: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1410aab97: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1410aabd6: mov r8, rsi
    r8 = v2852;

    // 0x1410aabec: mov rbx, rsi
    rbx = v2873;

    // 0x1410aac0a: mov rdx, rsi
    rdx = v2905;

    // 0x1410aac0d: or rdx, r8
    rdx = v2918;

    // 0x1410aac10: mov r11, r8
    r11 = v2854;

    // 0x1410aac25: mov rsi, rax
    rsi = v2942;

    // 0x1410aac38: imul r10, rdx
    r10 = v2973;

    // 0x1410aaca9: sub rax, rdx
    rax = v3086;

    // 0x1410aacbc: add rsi, rdx
    rsi = v3112;

    // 0x1410aacbf: mov rbx, rsi
    rbx = v3120;

    // 0x1410aacc6: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1410aacce: mov rdi, r11
    rdi = v3134;

    // 0x1410aacdf: mov rax, rdi
    rax = v3138;

    // 0x1410aace5: mov rsi, rax
    rsi = v3149;

    // 0x1410aace8: add rbx, rcx
    rbx = v3128;

    // 0x1410aad20: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1410aad25: add rdi, r8
    rdi = t1;

    // 0x1410aad2f: add r8, qword ptr [r12 + 0xe8]
    r8 = t2;

    // 0x1410aad3e: add rax, rsi
    rax = v3154;

    // 0x1410aad6b: mov r14, rax
    r14 = v3279;

    // 0x1410aad72: mov rdi, rax
    rdi = v3279;

    // 0x1410aadbc: mov r15, rax
    r15 = v3279;

    // 0x1410aadf3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x1410aadfb: mov r11, qword ptr [rbp - 0x80]
    r11 = v2673;

    // 0x1410aadff: mov rdx, qword ptr [r11]
    rdx = v2710;

    // 0x1410aae09: mov rdx, qword ptr [r11 + 8]
    rdx = v2048;

    // 0x1410aae11: mov rdx, qword ptr [r11 + 0x88]
    rdx = v2058;

    // 0x1410aae1c: mov r13, qword ptr [r11 + 0xc0]
    r13 = v2390;

    // 0x1410aae23: mov rdx, qword ptr [r11 + 0x150]
    rdx = v2403;

    // 0x1410aae31: mov rdx, qword ptr [r11 + 0x158]
    rdx = v2059;

    // 0x1410aae38: mov r11, qword ptr [r11 + 0x170]
    r11 = v2049;

    // 0x1410aae46: mov r14, qword ptr [rbp - 0x70]
    r14 = v3006;

    // 0x1410aae86: mov r8, qword ptr [rbp - 0x78]
    r8 = v3134;

    // 0x1410aae9c: mov rdi, r8
    rdi = v3776;

    // 0x1410aae9f: mov r15, r8
    r15 = v3776;

    // 0x1410aaeac: add rsi, rax
    rsi = v3806;

    // 0x1410aaeb9: add rax, rsi
    rax = v3810;

    // 0x1410aaed0: add rcx, rax
    rcx = v3854;

    // 0x1410aaed3: mov rdi, rcx
    rdi = v3856;

    // 0x1410aaed6: sub rcx, rsi
    rcx = v3856;

    // 0x1410aaee3: mov r8, rax
    r8 = v3829;

    // 0x1410aaeec: mov r9, rax
    r9 = v3829;

    // 0x1410aaf1a: mov rsi, r9
    rsi = v3969;

    // 0x1410aaf27: mov rdi, qword ptr [rbp - 8]
    rdi = v2794;

    // 0x1410aaf62: add rsi, r11
    rsi = v3769;

    // 0x1410aaf65: mov r11, rsi
    r11 = v4062;

    // 0x1410aaf78: mov rsi, rdi
    rsi = v3980;

    // 0x1410aaf83: mov rax, qword ptr [rbp - 0x30]
    rax = v2822;

    // 0x1410aaf8d: imul rax, rcx
    rax = v4020;

    // 0x1410aaf9b: mov r9, rdx
    r9 = v3647;

    // 0x1410aaf9e: xor r9, r8
    r9 = t3;

    // 0x1410aafa1: imul r9, r8
    r9 = t4;

    // 0x1410aafa5: mov rcx, r9
    rcx = v4130;

    // 0x1410aafa8: shr rcx, 0x3c
    rcx = t5;

    // 0x1410aafac: mov rdi, r9
    rdi = v4130;

    // 0x1410aafaf: shr rdi, 0x20
    rdi = t6;

    // 0x1410aafb3: shr rdi, cl
    rdi = t7;

    // 0x1410aafc0: xor rdi, r9
    rdi = t8;

    // 0x1410aafc3: imul rdi, r8
    rdi = t9;

    // 0x1410aafd1: mov r8, rdx
    r8 = v3647;

    // 0x1410aafd4: xor r8, rax
    r8 = t10;

    // 0x1410aafd7: imul r8, rax
    r8 = t11;

    // 0x1410aafdb: mov rcx, r8
    rcx = v4208;

    // 0x1410aafde: shr rcx, 0x3c
    rcx = t12;

    // 0x1410aafe2: mov r9, r8
    r9 = v4208;

    // 0x1410aafe5: shr r9, 0x20
    r9 = t13;

    // 0x1410aafe9: shr r9, cl
    r9 = t14;

    // 0x1410aafec: xor r9, r8
    r9 = t15;

    // 0x1410aafef: imul r9, rax
    r9 = t16;

    // 0x1410aaff3: xor r9, rdi
    r9 = t17;

    // 0x1410ab000: mov r14, rdx
    r14 = v3647;

    // 0x1410ab003: xor r14, rbx
    r14 = t18;

    // 0x1410ab006: imul r14, rbx
    r14 = t19;

    // 0x1410ab00a: mov rcx, r14
    rcx = v4266;

    // 0x1410ab00d: shr rcx, 0x3c
    rcx = t20;

    // 0x1410ab011: mov r8, r14
    r8 = v4266;

    // 0x1410ab014: shr r8, 0x20
    r8 = t21;

    // 0x1410ab018: shr r8, cl
    r8 = t22;

    // 0x1410ab025: add r10, r9
    r10 = t23;

    // 0x1410ab028: xor r8, r14
    r8 = t24;

    // 0x1410ab02b: imul r8, rbx
    r8 = t25;

    // 0x1410ab02f: xor r8, rdi
    r8 = t26;

    // 0x1410ab03c: mov rbx, rdx
    rbx = v3647;

    // 0x1410ab03f: xor rbx, r9
    rbx = t27;

    // 0x1410ab042: imul rbx, r9
    rbx = t28;

    // 0x1410ab046: mov rcx, rbx
    rcx = v4334;

    // 0x1410ab049: shr rcx, 0x3c
    rcx = t29;

    // 0x1410ab04d: mov r14, rbx
    r14 = v4334;

    // 0x1410ab050: shr r14, 0x20
    r14 = t30;

    // 0x1410ab054: shr r14, cl
    r14 = t31;

    // 0x1410ab061: xor rcx, r8
    rcx = t32;

    // 0x1410ab064: xor r14, rbx
    r14 = t33;

    // 0x1410ab067: imul r14, r9
    r14 = t34;

    // 0x1410ab06b: xor r14, rdi
    r14 = t35;

    // 0x1410ab078: xor r8, r14
    r8 = t36;

    // 0x1410ab088: or r8, rcx
    r8 = t37;

    // 0x1410ab08b: sete bl
    rbx = t38;

    // 0x1410ab098: xor rdx, r8
    rdx = t39;

    // 0x1410ab09b: imul rdx, r8
    rdx = t40;

    // 0x1410ab09f: mov rcx, rdx
    rcx = v4441;

    // 0x1410ab0a2: shr rcx, 0x3c
    rcx = t41;

    // 0x1410ab0a6: mov r14, rdx
    r14 = v4441;

    // 0x1410ab0a9: shr r14, 0x20
    r14 = t42;

    // 0x1410ab0ad: shr r14, cl
    r14 = t43;

    // 0x1410ab0b0: xor r14, rdx
    r14 = t44;

    // 0x1410ab0b3: imul r14, r8
    r14 = t45;

    // 0x1410ab0b7: xor r14, rdi
    r14 = t46;

    // 0x1410ab0cc: sete al
    rax = t47;

    // 0x1410ab0cf: and eax, ebx
    rax = t48;

    // 0x1410ab0df: mov rbx, r15
    rbx = v3797;

    // 0x1410ab0e2: xor rbx, r8
    rbx = v4521;

    // 0x1410ab0e9: mov rcx, rbx
    rcx = v4532;

    // 0x1410ab0f0: mov rdi, rbx
    rdi = v4532;

    // 0x1410ab104: mov r12, r15
    r12 = v3797;

    // 0x1410ab107: xor r15, r14
    r15 = v4561;

    // 0x1410ab10e: mov rcx, r15
    rcx = v4572;

    // 0x1410ab115: mov rdx, r15
    rdx = v4572;

    // 0x1410ab147: mov rbx, r12
    rbx = v4563;

    // 0x1410ab14a: xor rbx, rdi
    rbx = v4639;

    // 0x1410ab151: mov rcx, rbx
    rcx = v4650;

    // 0x1410ab158: mov r14, rbx
    r14 = v4650;

    // 0x1410ab179: imul r10, rax
    r10 = t49;

    // 0x1410ab17d: mov rax, qword ptr [rbp - 0x10]
    rax = v2873;

    // 0x1410ab194: sub rbx, r10
    rbx = t50;

    // 0x1410ab1ac: mov r14, r12
    r14 = v4563;

    // 0x1410ab1af: xor r14, r8
    r14 = v4753;

    // 0x1410ab1b6: mov rcx, r14
    rcx = v4764;

    // 0x1410ab1bd: mov r15, r14
    r15 = v4764;

    // 0x1410ab1d1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3156;

    // 0x1410ab201: mov r8, rsi
    r8 = v4849;

    // 0x1410ab212: mov rdi, r12
    rdi = v4563;

    // 0x1410ab215: xor rdi, rsi
    rdi = v4869;

    // 0x1410ab21c: mov rcx, rdi
    rcx = v4880;

    // 0x1410ab223: mov rax, rdi
    rax = v4880;

    // 0x1410ab23b: add rbx, r10
    rbx = v4706;

    // 0x1410ab23e: sub rax, rbx
    rax = t51;

    // 0x1410ab24b: add r11, rax
    r11 = t52;

    // 0x1410ab258: mov rsi, r12
    rsi = v4563;

    // 0x1410ab25b: xor rsi, rdx
    rsi = v4964;

    // 0x1410ab262: mov rcx, rsi
    rcx = v4975;

    // 0x1410ab269: mov rax, rsi
    rax = v4975;

    // 0x1410ab277: add r11, rbx
    r11 = v4938;

    // 0x1410ab28b: mov rsi, r12
    rsi = v4563;

    // 0x1410ab28e: xor rsi, rdx
    rsi = v5027;

    // 0x1410ab295: mov rcx, rsi
    rcx = v5038;

    // 0x1410ab29c: mov r8, rsi
    r8 = v5038;

    // 0x1410ab2ba: mov rsi, r12
    rsi = v4563;

    // 0x1410ab2bd: xor rsi, rdx
    rsi = v5085;

    // 0x1410ab2c4: mov rcx, rsi
    rcx = v5096;

    // 0x1410ab2cb: mov rdi, rsi
    rdi = v5096;

    // 0x1410ab2f9: mov r14, qword ptr [rbp - 0x20]
    r14 = v2854;

    // 0x1410ab30d: sub rsi, r11
    rsi = t53;

    // 0x1410ab317: mov r13, rsi
    r13 = v5174;

    // 0x1410ab32e: mov rax, r12
    rax = v4563;

    // 0x1410ab331: mov rbx, r12
    rbx = v4563;

    // 0x1410ab334: xor rbx, rdi
    rbx = v5210;

    // 0x1410ab33b: mov rcx, rbx
    rcx = v5223;

    // 0x1410ab342: mov r12, rbx
    r12 = v5223;

    // 0x1410ab356: mov r10, qword ptr [rbp - 0x40]
    r10 = v4167;

    // 0x1410ab394: mov r9, rax
    r9 = v5212;

    // 0x1410ab397: xor r9, rdi
    r9 = v5319;

    // 0x1410ab39e: mov rcx, r9
    rcx = v5330;

    // 0x1410ab3a5: mov rdx, r9
    rdx = v5330;

    // 0x1410ab3b9: mov rcx, rdx
    rcx = v5370;

    // 0x1410ab3bc: sub rcx, r11
    rcx = t54;

    // 0x1410ab3bf: sub rcx, r13
    rcx = v5379;

    // 0x1410ab3cc: add r9, rcx
    r9 = t55;

    // 0x1410ab3d9: mov r14, qword ptr [rbp - 0x50]
    r14 = v3619;

    // 0x1410ab3dd: mov r8, r14
    r8 = v5407;

    // 0x1410ab3e0: xor r8, rdi
    r8 = t56;

    // 0x1410ab3e3: imul r8, rdi
    r8 = t57;

    // 0x1410ab3e7: mov rcx, r8
    rcx = v5418;

    // 0x1410ab3ea: shr rcx, 0x3c
    rcx = t58;

    // 0x1410ab3ee: mov r10, r8
    r10 = v5418;

    // 0x1410ab3f1: shr r10, 0x20
    r10 = t59;

    // 0x1410ab3f5: shr r10, cl
    r10 = t60;

    // 0x1410ab3f8: xor r10, r8
    r10 = t61;

    // 0x1410ab405: mov r12, r14
    r12 = v5407;

    // 0x1410ab408: xor r12, rbx
    r12 = t62;

    // 0x1410ab40b: imul r12, rbx
    r12 = t63;

    // 0x1410ab40f: mov rcx, r12
    rcx = v5465;

    // 0x1410ab412: shr rcx, 0x3c
    rcx = t64;

    // 0x1410ab416: mov r8, r12
    r8 = v5465;

    // 0x1410ab419: shr r8, 0x20
    r8 = t65;

    // 0x1410ab41d: shr r8, cl
    r8 = t66;

    // 0x1410ab420: imul r10, rdi
    r10 = t67;

    // 0x1410ab424: xor r8, r12
    r8 = t68;

    // 0x1410ab427: imul r8, rbx
    r8 = t69;

    // 0x1410ab42b: xor r10, r8
    r10 = t70;

    // 0x1410ab438: mov rbx, r14
    rbx = v5407;

    // 0x1410ab43b: xor rbx, rdi
    rbx = t71;

    // 0x1410ab43e: imul rbx, rdi
    rbx = t72;

    // 0x1410ab442: mov rcx, rbx
    rcx = v5527;

    // 0x1410ab445: shr rcx, 0x3c
    rcx = t73;

    // 0x1410ab449: mov r12, rbx
    r12 = v5527;

    // 0x1410ab44c: shr r12, 0x20
    r12 = t74;

    // 0x1410ab450: shr r12, cl
    r12 = t75;

    // 0x1410ab45d: xor rcx, r10
    rcx = t76;

    // 0x1410ab460: xor r12, rbx
    r12 = t77;

    // 0x1410ab463: imul r12, rdi
    r12 = t78;

    // 0x1410ab467: xor r12, r8
    r12 = t79;

    // 0x1410ab474: xor r10, r12
    r10 = t80;

    // 0x1410ab477: or r10, rcx
    r10 = t81;

    // 0x1410ab484: mov rbx, r14
    rbx = v5407;

    // 0x1410ab487: xor rbx, rdi
    rbx = t82;

    // 0x1410ab48a: imul rbx, rdi
    rbx = t83;

    // 0x1410ab48e: mov rcx, rbx
    rcx = v5610;

    // 0x1410ab491: shr rcx, 0x3c
    rcx = t84;

    // 0x1410ab495: mov r12, rbx
    r12 = v5610;

    // 0x1410ab498: shr r12, 0x20
    r12 = t85;

    // 0x1410ab49c: shr r12, cl
    r12 = t86;

    // 0x1410ab49f: xor r12, rbx
    r12 = t87;

    // 0x1410ab4a2: imul r12, rdi
    r12 = t88;

    // 0x1410ab4a6: xor r12, r8
    r12 = t89;

    // 0x1410ab4b3: xor rcx, r12
    rcx = t90;

    // 0x1410ab4bb: mov rax, qword ptr [rbp - 0x48]
    rax = v4091;

    // 0x1410ab4c1: mov r15, qword ptr [rbp - 8]
    r15 = v2794;

    // 0x1410ab4c8: sub rsi, r13
    rsi = v5174;

    // 0x1410ab4cb: sub rsi, r9
    rsi = v5683;

    // 0x1410ab4db: or rcx, r10
    rcx = t91;

    // 0x1410ab4de: sete dil
    rdi = t92;

    // 0x1410ab4ee: mov rbx, r14
    rbx = v5407;

    // 0x1410ab4f1: xor rbx, rdi
    rbx = t93;

    // 0x1410ab4f4: imul rbx, rdi
    rbx = t94;

    // 0x1410ab4f8: mov rcx, rbx
    rcx = v5750;

    // 0x1410ab4fb: shr rcx, 0x3c
    rcx = t95;

    // 0x1410ab4ff: mov r10, rbx
    r10 = v5750;

    // 0x1410ab502: shr r10, 0x20
    r10 = t96;

    // 0x1410ab506: shr r10, cl
    r10 = t97;

    // 0x1410ab509: xor r10, rbx
    r10 = t98;

    // 0x1410ab50c: imul r10, rdi
    r10 = t99;

    // 0x1410ab510: xor r10, r8
    r10 = t100;

    // 0x1410ab513: mov rcx, r10
    rcx = v5790;

    // 0x1410ab516: sub rcx, r11
    rcx = t101;

    // 0x1410ab519: sub rcx, r13
    rcx = v5799;

    // 0x1410ab51c: sub rcx, r9
    rcx = v5807;

    // 0x1410ab51f: sub rcx, rsi
    rcx = v5815;

    // 0x1410ab52c: add rdi, rcx
    rdi = t102;

    // 0x1410ab52f: add r11, qword ptr [rbp - 0x88]
    r11 = t103;

    // 0x1410ab536: add r11, r13
    r11 = v5841;

    // 0x1410ab539: add r11, r9
    r11 = v5849;

    // 0x1410ab53c: add r11, rsi
    r11 = v5857;

    // 0x1410ab543: mov rbx, rax
    rbx = v5732;

    // 0x1410ab546: add r11, rdi
    r11 = v5865;

    // 0x1410ab549: mov r8, r11
    r8 = v5879;

    // 0x1410ab559: mov rax, qword ptr [rbp - 0x58]
    rax = v3606;

    // 0x1410ab55d: sub rax, qword ptr [rbp - 0x18]
    rax = t104;

    // 0x1410ab561: sub rax, r12
    rax = t105;

    // 0x1410ab56e: add rdi, rax
    rdi = t106;

    // 0x1410ab578: mov r9, qword ptr [rbp - 0x68]
    r9 = v4503;

    // 0x1410ab57c: mov rcx, r9
    rcx = v5937;

    // 0x1410ab57f: imul rcx, rdi
    rcx = t107;

    // 0x1410ab594: mov rsi, r15
    rsi = v5674;

    // 0x1410ab59a: sub rax, rcx
    rax = t108;

    // 0x1410ab5a7: add rcx, rax
    rcx = t109;

    // 0x1410ab5b8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4920;

    // 0x1410ab5bf: mov rax, qword ptr [rbp - 0x28]
    rax = v5182;

    // 0x1410ab5c7: add rdi, rcx
    rdi = v6006;

    // 0x1410ab5da: mov r15, qword ptr [rbp - 0x20]
    r15 = v5301;

    // 0x1410ab5f3: sub rdx, r11
    rdx = v6067;

    // 0x1410ab5f6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5699;

    // 0x1410ab602: sub r10, rdi
    r10 = t110;

    // 0x1410ab605: sub r10, r11
    r10 = v6100;

    // 0x1410ab608: sub r10, rdx
    r10 = v6108;

    // 0x1410ab615: add r11, r10
    r11 = t111;

    // 0x1410ab618: mov rdx, rbx
    rdx = v5877;

    // 0x1410ab626: or rdx, rcx
    rdx = v6083;

    // 0x1410ab633: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2905;

    // 0x1410ab637: or rbx, rsi
    rbx = v6171;

    // 0x1410ab63a: or rsi, qword ptr [rbp - 0x30]
    rsi = v2822;

    // 0x1410ab648: imul r10, r9
    r10 = t112;

    // 0x1410ab656: lea rcx, [r8 + r13]
    rcx = t113;

    // 0x1410ab65a: add rcx, 0x8799f
    rcx = t114;

    // 0x1410ab665: mov rcx, rax
    rcx = v6016;

    // 0x1410ab668: mov r11, rax
    r11 = v6016;

    // 0x1410ab66b: mov r9, qword ptr [rbp - 0x10]
    r9 = v4849;

    // 0x1410ab66f: or rcx, r9
    rcx = v6220;

    // 0x1410ab67c: add rax, r10
    rax = t115;

    // 0x1410ab67f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4712;

    // 0x1410ab68e: sub r10, rax
    r10 = v6189;

    // 0x1410ab69b: lea rax, [r10 + r14]
    rax = t116;

    // 0x1410ab6a7: sub r10, rax
    r10 = v6256;

    // 0x1410ab6aa: add r13, r10
    r13 = t117;

    // 0x1410ab6b1: sub r10, r13
    r10 = v6283;

    // 0x1410ab6b4: add r10, r14
    r10 = t118;

    // 0x1410ab6b7: or rbx, r11
    rbx = v6173;

    // 0x1410ab6ba: or rbx, r9
    rbx = v6319;

    // 0x1410ab6bd: or rbx, rdx
    rbx = v6326;

    // 0x1410ab6c0: mov r11, r15
    r11 = v6048;

    // 0x1410ab6c3: or r15, rdx
    r15 = v6151;

    // 0x1410ab6c6: or rsi, r11
    rsi = v6180;

    // 0x1410ab6c9: or rsi, rdx
    rsi = v6349;

    // 0x1410ab6d0: mov r9, rdx
    r9 = v6151;

    // 0x1410ab6d3: or r9, rcx
    r9 = v6222;

    // 0x1410ab6d6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5941;

    // 0x1410ab6da: mov rax, qword ptr [rbp - 0x90]
    rax = v5918;

    // 0x1410ab6e1: sub rax, rcx
    rax = t119;

    // 0x1410ab6e8: add r12, rcx
    r12 = t120;

    // 0x1410ab6eb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5985;

    // 0x1410ab6f3: sub rax, rcx
    rax = v6380;

    // 0x1410ab6f6: add r12, rcx
    r12 = v6396;

    // 0x1410ab703: add rcx, r12
    rcx = t121;

    // 0x1410ab706: or r9, r11
    r9 = v6340;

    // 0x1410ab70d: add rcx, rax
    rcx = v6428;

    // 0x1410ab710: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x1410ab714: mov rax, qword ptr [rbp - 8]
    rax = v6197;

    // 0x1410ab721: or rbx, r11
    rbx = v6333;

    // 0x1410ab724: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3241;

    // 0x1410ab72b: imul r14, rbx
    r14 = v6488;

    // 0x1410ab72f: mov rax, qword ptr [rbp - 0x70]
    rax = v3006;

    // 0x1410ab733: add r14, rax
    r14 = t122;

    // 0x1410ab73b: imul rbx, qword ptr [rbp - 0xd0]
    rbx = v3260;

    // 0x1410ab743: add rbx, rax
    rbx = t123;

    // 0x1410ab758: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3134;

    // 0x1410ab760: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3769;

    // 0x1410ab76a: mov r14, rbx
    r14 = v6548;

    // 0x1410ab76d: imul r14, qword ptr [rbp - 0x68]
    r14 = t124;

    // 0x1410ab772: mov rax, qword ptr [rbp - 0xb0]
    rax = v4039;

    // 0x1410ab779: sub rax, r14
    rax = t125;

    // 0x1410ab780: mov r11, r8
    r11 = v6239;

    // 0x1410ab783: add rax, r14
    rax = v6558;

    // 0x1410ab786: sub rbx, rax
    rbx = t126;

    // 0x1410ab789: sub rcx, rax
    rcx = t127;

    // 0x1410ab78c: lea r14, [rax + rdx]
    r14 = t128;

    // 0x1410ab790: sub rcx, rdx
    rcx = t129;

    // 0x1410ab793: mov rax, qword ptr [rbp - 0x10]
    rax = v4849;

    // 0x1410ab79b: sub rcx, rax
    rcx = v6604;

    // 0x1410ab7a3: add r14, rax
    r14 = v6602;

    // 0x1410ab7a6: sub rbx, rax
    rbx = v6586;

    // 0x1410ab7a9: add r14, rcx
    r14 = v6630;

    // 0x1410ab7ac: sub rbx, rcx
    rbx = v6638;

    // 0x1410ab7b3: add rbx, r14
    rbx = v6646;

    // 0x1410ab7c8: imul rcx, rsi
    rcx = v6685;

    // 0x1410ab7d9: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3634;

    // 0x1410ab7e0: imul rsi, r8
    rsi = v6701;

    // 0x1410ab7f6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4503;

    // 0x1410ab7fa: imul rcx, rsi
    rcx = t130;

    // 0x1410ab7fe: mov r8d, r8d
    r8 = t131;

    // 0x1410ab801: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3649;

    // 0x1410ab808: sub r14, r8
    r14 = t132;

    // 0x1410ab80b: imul rsi, r14
    rsi = t133;

    // 0x1410ab80f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3006;

    // 0x1410ab813: sub rbx, r8
    rbx = t134;

    // 0x1410ab816: sub rbx, rsi
    rbx = t135;

    // 0x1410ab81d: add r8, rsi
    r8 = t136;

    // 0x1410ab820: sub r14, rsi
    r14 = t137;

    // 0x1410ab823: add r8, rbx
    r8 = v6765;

    // 0x1410ab826: sub r14, rbx
    r14 = v6773;

    // 0x1410ab82d: add r14, r8
    r14 = v6781;

    // 0x1410ab83f: add rdi, qword ptr [rbp - 0x48]
    rdi = v6820;

    // 0x1410ab843: add rdi, qword ptr [rbp - 0x38]
    rdi = v6828;

    // 0x1410ab854: add rdx, qword ptr [rbp - 0x98]
    rdx = v6846;

    // 0x1410ab863: add rcx, qword ptr [rbp - 0x18]
    rcx = t138;

    // 0x1410ab867: add rcx, qword ptr [rbp - 0x30]
    rcx = v6873;

    // 0x1410ab86b: add rcx, qword ptr [rbp - 0x60]
    rcx = v6881;

    // 0x1410ab86f: add rcx, r13
    rcx = v6889;

    // 0x1410ab872: add rcx, r10
    rcx = v6897;

    // 0x1410ab87f: add rax, rcx
    rax = t139;

    // 0x1410ab882: add rax, qword ptr [rbp - 8]
    rax = t140;

    // 0x1410ab88d: pop rbp
    rbp = v2057;

    // 0x1404703cb: mov rsp, r12
    rsp = v6455;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6447;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6496;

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
    r9 = v6519;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6666;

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
    rbx = v6703;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6801;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404703db: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t141;
    *(uint8_t*)0x7fff001fee4e = t142;
    *(uint8_t*)0x7fff001fee4d = t143;
    *(uint8_t*)0x7fff001fee4c = t144;
    *(uint8_t*)0x7fff001fee4b = t145;
    *(uint8_t*)0x7fff001fee4a = t146;
    *(uint8_t*)0x7fff001fee49 = t147;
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
    *(uint8_t*)0x7fff001fee77 = t148;
    *(uint8_t*)0x7fff001fee76 = t149;
    *(uint8_t*)0x7fff001fee75 = t150;
    *(uint8_t*)0x7fff001fee74 = t151;
    *(uint8_t*)0x7fff001fee73 = t152;
    *(uint8_t*)0x7fff001fee72 = t153;
    *(uint8_t*)0x7fff001fee71 = t154;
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
    *(uint8_t*)0x7fff001fee97 = t155;
    *(uint8_t*)0x7fff001fee96 = t156;
    *(uint8_t*)0x7fff001fee95 = t157;
    *(uint8_t*)0x7fff001fee94 = t158;
    *(uint8_t*)0x7fff001fee93 = t159;
    *(uint8_t*)0x7fff001fee92 = t160;
    *(uint8_t*)0x7fff001fee91 = t161;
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
    *(uint8_t*)0x7fff001feecf = t162;
    *(uint8_t*)0x7fff001feece = t163;
    *(uint8_t*)0x7fff001feecd = t164;
    *(uint8_t*)0x7fff001feecc = t165;
    *(uint8_t*)0x7fff001feecb = t166;
    *(uint8_t*)0x7fff001feeca = t167;
    *(uint8_t*)0x7fff001feec9 = t168;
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
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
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
    *(uint8_t*)0x7fff001fef2f = t176;
    *(uint8_t*)0x7fff001fef2e = t177;
    *(uint8_t*)0x7fff001fef2d = t178;
    *(uint8_t*)0x7fff001fef2c = t179;
    *(uint8_t*)0x7fff001fef2b = t180;
    *(uint8_t*)0x7fff001fef2a = t181;
    *(uint8_t*)0x7fff001fef29 = t182;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t183;
    *(uint8_t*)0x7fff001fef3e = t184;
    *(uint8_t*)0x7fff001fef3d = t185;
    *(uint8_t*)0x7fff001fef3c = t186;
    *(uint8_t*)0x7fff001fef3b = t187;
    *(uint8_t*)0x7fff001fef3a = t188;
    *(uint8_t*)0x7fff001fef39 = t189;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t190;
    *(uint8_t*)0x7fff001fef46 = t191;
    *(uint8_t*)0x7fff001fef45 = t192;
    *(uint8_t*)0x7fff001fef44 = t193;
    *(uint8_t*)0x7fff001fef43 = t194;
    *(uint8_t*)0x7fff001fef42 = t195;
    *(uint8_t*)0x7fff001fef41 = t196;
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
    *(uint8_t*)0x7fff001fef67 = t197;
    *(uint8_t*)0x7fff001fef66 = t198;
    *(uint8_t*)0x7fff001fef65 = t199;
    *(uint8_t*)0x7fff001fef64 = t200;
    *(uint8_t*)0x7fff001fef63 = t201;
    *(uint8_t*)0x7fff001fef62 = t202;
    *(uint8_t*)0x7fff001fef61 = t203;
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
    *(uint8_t*)0x7fff001fef97 = t204;
    *(uint8_t*)0x7fff001fef96 = t205;
    *(uint8_t*)0x7fff001fef95 = t206;
    *(uint8_t*)0x7fff001fef94 = t207;
    *(uint8_t*)0x7fff001fef93 = t208;
    *(uint8_t*)0x7fff001fef92 = t209;
    *(uint8_t*)0x7fff001fef91 = t210;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t211;
    *(uint8_t*)0x7fff001fef9e = t212;
    *(uint8_t*)0x7fff001fef9d = t213;
    *(uint8_t*)0x7fff001fef9c = t214;
    *(uint8_t*)0x7fff001fef9b = t215;
    *(uint8_t*)0x7fff001fef9a = t216;
    *(uint8_t*)0x7fff001fef99 = t217;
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
    *(uint8_t*)0x7fff001fefb7 = t218;
    *(uint8_t*)0x7fff001fefb6 = t219;
    *(uint8_t*)0x7fff001fefb5 = t220;
    *(uint8_t*)0x7fff001fefb4 = t221;
    *(uint8_t*)0x7fff001fefb3 = t222;
    *(uint8_t*)0x7fff001fefb2 = t223;
    *(uint8_t*)0x7fff001fefb1 = t224;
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

    // 0x14044964a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141554f97: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141554fa8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410aab84: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410aabb8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x865e7ec9f3064853;

    // 0x1410aabbf: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x1410aabcf: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x865e7ec9f3064854;

    // 0x1410aabe5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf8b1126ef2b69500;

    // 0x1410aabef: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2873;

    // 0x1410aabff: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf8b1126ef2b694ff;

    // 0x1410aac06: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2905;

    // 0x1410aac13: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x1410aac21: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1410aac63: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xe4;
    *(uint8_t*)0x7fff001fedc6 = 0x9;
    *(uint8_t*)0x7fff001fedc5 = 0x13;
    *(uint8_t*)0x7fff001fedc4 = 0xab;
    *(uint8_t*)0x7fff001fedc3 = 0xd4;
    *(uint8_t*)0x7fff001fedc2 = 0x8a;
    *(uint8_t*)0x7fff001fedc1 = 0xb4;
    *(uint64_t*)0x7fff001fedc0 = v3006;

    // 0x1410aac7e: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x1410aaceb: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3156;

    // 0x1410aad01: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3134;

    // 0x1410aad28: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t225;
    *(uint8_t*)0x7fff001fed6e = t226;
    *(uint8_t*)0x7fff001fed6d = t227;
    *(uint8_t*)0x7fff001fed6c = t228;
    *(uint8_t*)0x7fff001fed6b = t229;
    *(uint8_t*)0x7fff001fed6a = t230;
    *(uint8_t*)0x7fff001fed69 = t231;
    *(uint64_t*)0x7fff001fed68 = v3241;

    // 0x1410aad37: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t232;
    *(uint8_t*)0x7fff001fed66 = t233;
    *(uint8_t*)0x7fff001fed65 = t234;
    *(uint8_t*)0x7fff001fed64 = t235;
    *(uint8_t*)0x7fff001fed63 = t236;
    *(uint8_t*)0x7fff001fed62 = t237;
    *(uint8_t*)0x7fff001fed61 = t238;
    *(uint64_t*)0x7fff001fed60 = v3260;

    // 0x1410aad7f: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1410aad86: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aad8f: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aadd1: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aade1: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aaded: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aae02: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xd6;
    *(uint8_t*)0x7fff001fedae = 0x67;
    *(uint8_t*)0x7fff001fedad = 0xf;
    *(uint8_t*)0x7fff001fedac = 0xa5;
    *(uint8_t*)0x7fff001fedab = 0xa8;
    *(uint8_t*)0x7fff001fedaa = 0xae;
    *(uint8_t*)0x7fff001feda9 = 0xe5;
    *(uint64_t*)0x7fff001feda8 = v3593;

    // 0x1410aae0d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t239;
    *(uint8_t*)0x7fff001fedde = t240;
    *(uint8_t*)0x7fff001feddd = t241;
    *(uint8_t*)0x7fff001feddc = t242;
    *(uint8_t*)0x7fff001feddb = t243;
    *(uint8_t*)0x7fff001fedda = t244;
    *(uint8_t*)0x7fff001fedd9 = t245;
    *(uint64_t*)0x7fff001fedd8 = v3606;

    // 0x1410aae18: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t246;
    *(uint8_t*)0x7fff001fede6 = t247;
    *(uint8_t*)0x7fff001fede5 = t248;
    *(uint8_t*)0x7fff001fede4 = t249;
    *(uint8_t*)0x7fff001fede3 = t250;
    *(uint8_t*)0x7fff001fede2 = t251;
    *(uint8_t*)0x7fff001fede1 = t252;
    *(uint64_t*)0x7fff001fede0 = v3619;

    // 0x1410aae2a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t253;
    *(uint8_t*)0x7fff001fed7e = t254;
    *(uint8_t*)0x7fff001fed7d = t255;
    *(uint8_t*)0x7fff001fed7c = t256;
    *(uint8_t*)0x7fff001fed7b = t257;
    *(uint8_t*)0x7fff001fed7a = t258;
    *(uint8_t*)0x7fff001fed79 = t259;
    *(uint64_t*)0x7fff001fed78 = v3634;

    // 0x1410aae3f: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t260;
    *(uint8_t*)0x7fff001fed76 = t261;
    *(uint8_t*)0x7fff001fed75 = t262;
    *(uint8_t*)0x7fff001fed74 = t263;
    *(uint8_t*)0x7fff001fed73 = t264;
    *(uint8_t*)0x7fff001fed72 = t265;
    *(uint8_t*)0x7fff001fed71 = t266;
    *(uint64_t*)0x7fff001fed70 = v3649;

    // 0x1410aae4a: mov qword ptr [r10 + rbx], r14
    *(uint8_t*)0x7fff001fed5f = 0xe4;
    *(uint8_t*)0x7fff001fed5e = 0x9;
    *(uint8_t*)0x7fff001fed5d = 0x13;
    *(uint8_t*)0x7fff001fed5c = 0xab;
    *(uint8_t*)0x7fff001fed5b = 0xd4;
    *(uint8_t*)0x7fff001fed5a = 0x8a;
    *(uint8_t*)0x7fff001fed59 = 0xb4;
    *(uint64_t*)0x7fff001fed58 = v3662;

    // 0x1410aae55: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aaefc: cmp rdi, r8
    *(bytes<0>*)<sym> = v3885;

    // 0x1410aaf06: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410aaf2e: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x3d;
    *(uint64_t*)0x7fff001fee18 = v3632;

    // 0x1410aaf4c: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x95;
    *(uint8_t*)0x7fff001fed8e = 0x37;
    *(uint8_t*)0x7fff001fed8d = 0x66;
    *(uint8_t*)0x7fff001fed8c = 0x91;
    *(uint8_t*)0x7fff001fed8b = 0xa7;
    *(uint8_t*)0x7fff001fed8a = 0x60;
    *(uint8_t*)0x7fff001fed89 = 0xd9;
    *(uint64_t*)0x7fff001fed88 = v3769;

    // 0x1410aaf56: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x7e;
    *(uint8_t*)0x7fff001fed86 = 0x9f;
    *(uint8_t*)0x7fff001fed85 = 0xee;
    *(uint8_t*)0x7fff001fed84 = 0x8c;
    *(uint8_t*)0x7fff001fed83 = 0x91;
    *(uint8_t*)0x7fff001fed82 = 0x71;
    *(uint8_t*)0x7fff001fed81 = 0x68;
    *(uint64_t*)0x7fff001fed80 = v4039;

    // 0x1410aaf75: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x751d816c1dffd0a8;

    // 0x1410aaf7f: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4091;

    // 0x1410aafbc: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4167;

    // 0x1410ab0c4: cmp r14, rcx
    *(bytes<0>*)<sym> = t267;

    // 0x1410ab0cf: and eax, ebx
    *(bytes<0>*)<sym> = t268;

    // 0x1410ab0d1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t269;
    *(uint8_t*)0x7fff001fedce = t270;
    *(uint8_t*)0x7fff001fedcd = t271;
    *(uint8_t*)0x7fff001fedcc = t272;
    *(uint8_t*)0x7fff001fedcb = t273;
    *(uint8_t*)0x7fff001fedca = t274;
    *(uint8_t*)0x7fff001fedc9 = t275;
    *(uint64_t*)0x7fff001fedc8 = v4503;

    // 0x1410ab183: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4712;

    // 0x1410ab1d5: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x95;
    *(uint8_t*)0x7fff001ff00e = 0x37;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0x91;
    *(uint8_t*)0x7fff001ff00b = 0xa7;
    *(uint8_t*)0x7fff001ff00a = 0x60;
    *(uint8_t*)0x7fff001ff009 = 0xd9;
    *(uint64_t*)0x7fff001ff008 = v4070;

    // 0x1410ab1f0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd6b6547b954822d7;

    // 0x1410ab204: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4849;

    // 0x1410ab237: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4920;

    // 0x1410ab313: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5182;

    // 0x1410ab375: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x687e9e5c6c1d4331;

    // 0x1410ab386: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5301;

    // 0x1410ab4d1: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5699;

    // 0x1410ab571: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t276;
    *(uint8_t*)0x7fff001feda6 = t277;
    *(uint8_t*)0x7fff001feda5 = t278;
    *(uint8_t*)0x7fff001feda4 = t279;
    *(uint8_t*)0x7fff001feda3 = t280;
    *(uint8_t*)0x7fff001feda2 = t281;
    *(uint8_t*)0x7fff001feda1 = t282;
    *(uint64_t*)0x7fff001feda0 = v5918;

    // 0x1410ab583: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t283;
    *(uint8_t*)0x7fff001fedde = t284;
    *(uint8_t*)0x7fff001feddd = t285;
    *(uint8_t*)0x7fff001feddc = t286;
    *(uint8_t*)0x7fff001feddb = t287;
    *(uint8_t*)0x7fff001fedda = t288;
    *(uint8_t*)0x7fff001fedd9 = t289;
    *(uint64_t*)0x7fff001fedd8 = v5941;

    // 0x1410ab5aa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t290;
    *(uint8_t*)0x7fff001fede6 = t291;
    *(uint8_t*)0x7fff001fede5 = t292;
    *(uint8_t*)0x7fff001fede4 = t293;
    *(uint8_t*)0x7fff001fede3 = t294;
    *(uint8_t*)0x7fff001fede2 = t295;
    *(uint8_t*)0x7fff001fede1 = t296;
    *(uint64_t*)0x7fff001fede0 = v5985;

    // 0x1410ab5e2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6050;

    // 0x1410ab5fe: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6085;

    // 0x1410ab61f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6136;

    // 0x1410ab661: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t297;
    *(uint8_t*)0x7fff001fee2e = t298;
    *(uint8_t*)0x7fff001fee2d = t299;
    *(uint8_t*)0x7fff001fee2c = t300;
    *(uint8_t*)0x7fff001fee2b = t301;
    *(uint8_t*)0x7fff001fee2a = t302;
    *(uint8_t*)0x7fff001fee29 = t303;
    *(uint64_t*)0x7fff001fee28 = v6197;

    // 0x1410ab68a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6241;

    // 0x1410ab6a3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6268;

    // 0x1410ab718: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t304;
    *(uint8_t*)0x7fff001fee46 = t305;
    *(uint8_t*)0x7fff001fee45 = t306;
    *(uint8_t*)0x7fff001fee44 = t307;
    *(uint8_t*)0x7fff001fee43 = t308;
    *(uint8_t*)0x7fff001fee42 = t309;
    *(uint8_t*)0x7fff001fee41 = t310;
    *(uint64_t*)0x7fff001fee40 = v6457;

    // 0x1410ab71c: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t311;
    *(uint8_t*)0x7fff001fee4e = t312;
    *(uint8_t*)0x7fff001fee4d = t313;
    *(uint8_t*)0x7fff001fee4c = t314;
    *(uint8_t*)0x7fff001fee4b = t315;
    *(uint8_t*)0x7fff001fee4a = t316;
    *(uint8_t*)0x7fff001fee49 = t317;
    *(uint64_t*)0x7fff001fee48 = v6447;

    // 0x1410ab736: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t318;
    *(uint8_t*)0x7fff001fee76 = t319;
    *(uint8_t*)0x7fff001fee75 = t320;
    *(uint8_t*)0x7fff001fee74 = t321;
    *(uint8_t*)0x7fff001fee73 = t322;
    *(uint8_t*)0x7fff001fee72 = t323;
    *(uint8_t*)0x7fff001fee71 = t324;
    *(uint64_t*)0x7fff001fee70 = v6496;

    // 0x1410ab746: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v6519;

    // 0x1410ab7b6: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t332;
    *(uint8_t*)0x7fff001fef36 = t333;
    *(uint8_t*)0x7fff001fef35 = t334;
    *(uint8_t*)0x7fff001fef34 = t335;
    *(uint8_t*)0x7fff001fef33 = t336;
    *(uint8_t*)0x7fff001fef32 = t337;
    *(uint8_t*)0x7fff001fef31 = t338;
    *(uint64_t*)0x7fff001fef30 = v6666;

    // 0x1410ab7e4: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t339;
    *(uint8_t*)0x7fff001fef96 = t340;
    *(uint8_t*)0x7fff001fef95 = t341;
    *(uint8_t*)0x7fff001fef94 = t342;
    *(uint8_t*)0x7fff001fef93 = t343;
    *(uint8_t*)0x7fff001fef92 = t344;
    *(uint8_t*)0x7fff001fef91 = t345;
    *(uint64_t*)0x7fff001fef90 = v6703;

    // 0x1410ab7fe: mov r8d, r8d
    *(bytes<0>*)<sym> = t346;

    // 0x1410ab830: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t347;
    *(uint8_t*)0x7fff001fefb6 = t348;
    *(uint8_t*)0x7fff001fefb5 = t349;
    *(uint8_t*)0x7fff001fefb4 = t350;
    *(uint8_t*)0x7fff001fefb3 = t351;
    *(uint8_t*)0x7fff001fefb2 = t352;
    *(uint8_t*)0x7fff001fefb1 = t353;
    *(uint64_t*)0x7fff001fefb0 = v6801;

    // 0x1410ab85b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xb9;
    *(uint8_t*)0x7fff001fefde = 0x4a;
    *(uint8_t*)0x7fff001fefdd = 0x10;
    *(uint8_t*)0x7fff001fefdc = 0x36;
    *(uint8_t*)0x7fff001fefdb = 0x84;
    *(uint8_t*)0x7fff001fefda = 0xda;
    *(uint8_t*)0x7fff001fefd9 = 0x85;
    *(uint64_t*)0x7fff001fefd8 = v6854;

    // 0x1404703ce: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x1404703d3;

    // 0x1404703db: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x3;
    *(uint64_t*)0x7fff001feff8 = 0x1404703df;

    // 0x95376691a760d9e0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t354;
    *(uint8_t*)0x95376691a760d9e0 = t354;

    // 0x95376691a760d9e2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t355;
    *(uint8_t*)0x95376691a760d9e0 = t355;

    // 0x95376691a760d9e4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t356;
    *(uint8_t*)0x95376691a760d9e0 = t356;

    // 0x95376691a760d9e6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t357;
    *(uint8_t*)0x95376691a760d9e0 = t357;

    // 0x95376691a760d9e8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t358;
    *(uint8_t*)0x95376691a760d9e0 = t358;

    // 0x95376691a760d9ea: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t359;
    *(uint8_t*)0x95376691a760d9e0 = t359;

    // 0x95376691a760d9ec: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t360;
    *(uint8_t*)0x95376691a760d9e0 = t360;

    // 0x95376691a760d9ee: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t361;
    *(uint8_t*)0x95376691a760d9e0 = t361;

    // 0x95376691a760d9f0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t362;
    *(uint8_t*)0x95376691a760d9e0 = t362;

    // 0x95376691a760d9f2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t363;
    *(uint8_t*)0x95376691a760d9e0 = t363;

    // 0x95376691a760d9f4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t364;
    *(uint8_t*)0x95376691a760d9e0 = t364;

    // 0x95376691a760d9f6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t365;
    *(uint8_t*)0x95376691a760d9e0 = t365;

    // 0x95376691a760d9f8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t366;
    *(uint8_t*)0x95376691a760d9e0 = t366;

    // 0x95376691a760d9fa: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t367;
    *(uint8_t*)0x95376691a760d9e0 = t367;

    // 0x95376691a760d9fc: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t368;
    *(uint8_t*)0x95376691a760d9e0 = t368;

    // 0x95376691a760d9fe: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t369;
    *(uint8_t*)0x95376691a760d9e0 = t369;

    // 0x95376691a760da00: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t370;
    *(uint8_t*)0x95376691a760d9e0 = t370;

    // 0x95376691a760da02: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t371;
    *(uint8_t*)0x95376691a760d9e0 = t371;

    // 0x95376691a760da04: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t372;
    *(uint8_t*)0x95376691a760d9e0 = t372;

    // 0x95376691a760da06: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t373;
    *(uint8_t*)0x95376691a760d9e0 = t373;

    // 0x95376691a760da08: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t374;
    *(uint8_t*)0x95376691a760d9e0 = t374;

    // 0x95376691a760da0a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t375;
    *(uint8_t*)0x95376691a760d9e0 = t375;

    // 0x95376691a760da0c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t376;
    *(uint8_t*)0x95376691a760d9e0 = t376;

    // 0x95376691a760da0e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t377;
    *(uint8_t*)0x95376691a760d9e0 = t377;

    // 0x95376691a760da10: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t378;
    *(uint8_t*)0x95376691a760d9e0 = t378;

    // 0x95376691a760da12: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t379;
    *(uint8_t*)0x95376691a760d9e0 = t379;

    // 0x95376691a760da14: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t380;
    *(uint8_t*)0x95376691a760d9e0 = t380;

    // 0x95376691a760da16: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t381;
    *(uint8_t*)0x95376691a760d9e0 = t381;

    // 0x95376691a760da18: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t382;
    *(uint8_t*)0x95376691a760d9e0 = t382;

    // 0x95376691a760da1a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t383;
    *(uint8_t*)0x95376691a760d9e0 = t383;

    // 0x95376691a760da1c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t384;
    *(uint8_t*)0x95376691a760d9e0 = t384;

    // 0x95376691a760da1e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t385;
    *(uint8_t*)0x95376691a760d9e0 = t385;

    // 0x95376691a760da20: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t386;
    *(uint8_t*)0x95376691a760d9e0 = t386;

    // 0x95376691a760da22: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t387;
    *(uint8_t*)0x95376691a760d9e0 = t387;

    // 0x95376691a760da24: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t388;
    *(uint8_t*)0x95376691a760d9e0 = t388;

    // 0x95376691a760da26: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t389;
    *(uint8_t*)0x95376691a760d9e0 = t389;

    // 0x95376691a760da28: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t390;
    *(uint8_t*)0x95376691a760d9e0 = t390;

    // 0x95376691a760da2a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t391;
    *(uint8_t*)0x95376691a760d9e0 = t391;

    // 0x95376691a760da2c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t392;
    *(uint8_t*)0x95376691a760d9e0 = t392;

    // 0x95376691a760da2e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t393;
    *(uint8_t*)0x95376691a760d9e0 = t393;

    // 0x95376691a760da30: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t394;
    *(uint8_t*)0x95376691a760d9e0 = t394;

    // 0x95376691a760da32: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t395;
    *(uint8_t*)0x95376691a760d9e0 = t395;

    // 0x95376691a760da34: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t396;
    *(uint8_t*)0x95376691a760d9e0 = t396;
```
