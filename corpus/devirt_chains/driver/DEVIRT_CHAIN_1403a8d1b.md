# Devirtualized pseudocode — chain driver_1403a8d1b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a8d1b` |
| seed | `0x4be6e2c7f7a00bbd` |
| insns_emulated | `3686` |
| expected_insns | `1141` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdf282a8b72270b4c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1101 |
| raw mem_writes | 6160 |
| stmts after lifting | 2433 |
| constant-only writes before fold | 1448 |
| constant-only writes after fold  | 1448 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 773 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xaff23f28a78a3c82
   rdx = 0xdf282a8b7226f81c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xdf282a8b72270b4e
```

## CSE common sub-expressions

```
    t1 = (v3165 - v2912)
    t2 = (v3167 + v3158)
    t3 = (v3183 + v3175)
    t4 = (v4360 ^ v4356)
    t5 = (v4362 * v4356)
    t6 = (v4373 >> 0x3c)
    t7 = (v4382 >> 0x20)
    t8 = (v4384 >> (zext<64>(extract<7:0>(v4375)) & 0x3f))
    t9 = (v4391 ^ v4369)
   t10 = (v4416 * v4356)
   t11 = (v4429 ^ v4427)
   t12 = (v4433 * v4427)
   t13 = (v4444 >> 0x3c)
   t14 = (v4453 >> 0x20)
   t15 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t16 = (v4462 ^ v4440)
   t17 = (v4469 * v4427)
   t18 = (v4476 ^ v4423)
   t19 = (v4525 ^ v4518)
   t20 = concat(0x0, ((v4539 == 1) ? 0x1 : 0x0))
   t21 = (v4556 ^ v4554)
   t22 = (v4558 * v4554)
   t23 = (v4569 >> 0x3c)
   t24 = (v4578 >> 0x20)
   t25 = (v4580 >> (zext<64>(extract<7:0>(v4571)) & 0x3f))
   t26 = (v4587 ^ v4565)
   t27 = (v4594 * v4554)
   t28 = (v4601 ^ v4423)
   t29 = (v4619 ^ v4612)
   t30 = concat(0x0, ((v4633 == 1) ? 0x1 : 0x0))
   t31 = (v4650 ^ v4648)
   t32 = (v4654 * v4648)
   t33 = (v4665 >> 0x3c)
   t34 = (v4674 >> 0x20)
   t35 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
   t36 = (v4683 ^ v4661)
   t37 = (v4690 * v4648)
   t38 = (v4697 ^ v4423)
   t39 = (v4708 ^ v4701)
   t40 = concat(0x0, ((v4715 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4732)
   t42 = (v4762 ^ v4760)
   t43 = (v4764 * v4760)
   t44 = (v4775 >> 0x3c)
   t45 = (v4784 >> 0x20)
   t46 = (v4786 >> (zext<64>(extract<7:0>(v4777)) & 0x3f))
   t47 = (v4793 ^ v4771)
   t48 = (v4800 * v4760)
   t49 = (v4807 ^ v4423)
   t50 = (v4834 + v4826)
   t51 = concat(extract<63:8>(v4652), 0x0)
   t52 = concat(extract<63:8>(v4701), 0x0)
   t53 = (v5838 - v5836)
   t54 = (v5878 - v5874)
   t55 = -(v5933)
   t56 = (v6147 - v5933)
   t57 = (v6267 + v6259)
   t58 = -(v6394)
   t59 = (v6336 - v6428)
   t60 = -(v6428)
   t61 = (v6548 - v6555)
   t62 = (v6565 + v6557)
   t63 = (v6575 | v4534)
   t64 = (v6577 | v4628)
   t65 = concat(extract<63:8>(v6283), ((v6589 == 0) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v6283), (((v6589 == 0) ? 0x1 : 0x0) | 0x1))
   t67 = zext<?>(v6655)
   t68 = (v6708 - v6685)
   t69 = (v6704 - v6685)
   t70 = (v6746 + v6738)
   t71 = (v6803 - v6790)
   t72 = (v6805 + v6813)
   t73 = (v6781 + v6823)
   t74 = (v6829 - v6833)
   t75 = (v6849 + v6841)
   t76 = -(v6865)
   t77 = (v6823 + v6790)
   t78 = (v6813 - v7103)
   t79 = (v7132 + v7136)
   t80 = (v7219 + v7136)
   t81 = (v7263 + v7255)
   t82 = (v7397 - v7390)
   t83 = (v7411 + v7390)
   t84 = (v7417 - v7411)
   t85 = (v7399 - v7437)
   t86 = -(v7437)
   t87 = (v7670 - v3054)
   t88 = (v7979 + v3106)
   t89 = (v7996 + v5878)
   t90 = (v8021 - v8019)
   t91 = (v8033 + v8041)
   t92 = (v8769 * v8767)
   t93 = (v8775 >> 0x20)
   t94 = (v8784 >> 0x3c)
   t95 = (v8777 >> (zext<64>(extract<7:0>(v8786)) & 0x3f))
   t96 = (v8793 ^ v8771)
   t97 = (v8800 * v8767)
   t98 = (v8807 ^ v8765)
   t99 = concat(extract<63:8>(v8705), 0x0)
  t100 = (v8822 * v8811)
  t101 = (v8828 ^ v8765)
  t102 = (v8830 ^ v8824)
  t103 = (v8844 * v8811)
  t104 = (v8850 - v8846)
  t105 = extract<63:56>(v2048)
  t106 = extract<55:48>(v2048)
  t107 = extract<47:40>(v2048)
  t108 = extract<39:32>(v2048)
  t109 = extract<31:24>(v2048)
  t110 = extract<23:16>(v2048)
  t111 = extract<15:8>(v2048)
  t112 = extract<63:56>(v2050)
  t113 = extract<55:48>(v2050)
  t114 = extract<47:40>(v2050)
  t115 = extract<39:32>(v2050)
  t116 = extract<31:24>(v2050)
  t117 = extract<23:16>(v2050)
  t118 = extract<15:8>(v2050)
  t119 = extract<63:56>(v2054)
  t120 = extract<55:48>(v2054)
  t121 = extract<47:40>(v2054)
  t122 = extract<39:32>(v2054)
  t123 = extract<31:24>(v2054)
  t124 = extract<23:16>(v2054)
  t125 = extract<15:8>(v2054)
  t126 = extract<63:56>(v2058)
  t127 = extract<55:48>(v2058)
  t128 = extract<47:40>(v2058)
  t129 = extract<39:32>(v2058)
  t130 = extract<31:24>(v2058)
  t131 = extract<23:16>(v2058)
  t132 = extract<15:8>(v2058)
  t133 = extract<63:56>(v2056)
  t134 = extract<55:48>(v2056)
  t135 = extract<47:40>(v2056)
  t136 = extract<39:32>(v2056)
  t137 = extract<31:24>(v2056)
  t138 = extract<23:16>(v2056)
  t139 = extract<15:8>(v2056)
  t140 = extract<63:56>(v2051)
  t141 = extract<55:48>(v2051)
  t142 = extract<47:40>(v2051)
  t143 = extract<39:32>(v2051)
  t144 = extract<31:24>(v2051)
  t145 = extract<23:16>(v2051)
  t146 = extract<15:8>(v2051)
  t147 = extract<63:56>(v2053)
  t148 = extract<55:48>(v2053)
  t149 = extract<47:40>(v2053)
  t150 = extract<39:32>(v2053)
  t151 = extract<31:24>(v2053)
  t152 = extract<23:16>(v2053)
  t153 = extract<15:8>(v2053)
  t154 = extract<63:56>(v2055)
  t155 = extract<55:48>(v2055)
  t156 = extract<47:40>(v2055)
  t157 = extract<39:32>(v2055)
  t158 = extract<31:24>(v2055)
  t159 = extract<23:16>(v2055)
  t160 = extract<15:8>(v2055)
  t161 = extract<63:56>(v2057)
  t162 = extract<55:48>(v2057)
  t163 = extract<47:40>(v2057)
  t164 = extract<39:32>(v2057)
  t165 = extract<31:24>(v2057)
  t166 = extract<23:16>(v2057)
  t167 = extract<15:8>(v2057)
  t168 = extract<63:56>(v2403)
  t169 = extract<55:48>(v2403)
  t170 = extract<47:40>(v2403)
  t171 = extract<39:32>(v2403)
  t172 = extract<31:24>(v2403)
  t173 = extract<23:16>(v2403)
  t174 = extract<15:8>(v2403)
  t175 = extract<63:56>(v2059)
  t176 = extract<55:48>(v2059)
  t177 = extract<47:40>(v2059)
  t178 = extract<39:32>(v2059)
  t179 = extract<31:24>(v2059)
  t180 = extract<23:16>(v2059)
  t181 = extract<15:8>(v2059)
  t182 = extract<63:56>(v2049)
  t183 = extract<55:48>(v2049)
  t184 = extract<47:40>(v2049)
  t185 = extract<39:32>(v2049)
  t186 = extract<31:24>(v2049)
  t187 = extract<23:16>(v2049)
  t188 = extract<15:8>(v2049)
  t189 = extract<63:56>(v2805)
  t190 = extract<55:48>(v2805)
  t191 = extract<47:40>(v2805)
  t192 = extract<39:32>(v2805)
  t193 = extract<31:24>(v2805)
  t194 = extract<23:16>(v2805)
  t195 = extract<15:8>(v2805)
  t196 = extract<63:56>(v2818)
  t197 = extract<55:48>(v2818)
  t198 = extract<47:40>(v2818)
  t199 = extract<39:32>(v2818)
  t200 = extract<31:24>(v2818)
  t201 = extract<23:16>(v2818)
  t202 = extract<15:8>(v2818)
  t203 = extract<63:56>(v3002)
  t204 = extract<55:48>(v3002)
  t205 = extract<47:40>(v3002)
  t206 = extract<39:32>(v3002)
  t207 = extract<31:24>(v3002)
  t208 = extract<23:16>(v3002)
  t209 = extract<15:8>(v3002)
  t210 = extract<63:56>(v3015)
  t211 = extract<55:48>(v3015)
  t212 = extract<47:40>(v3015)
  t213 = extract<39:32>(v3015)
  t214 = extract<31:24>(v3015)
  t215 = extract<23:16>(v3015)
  t216 = extract<15:8>(v3015)
  t217 = extract<63:56>(v3028)
  t218 = extract<55:48>(v3028)
  t219 = extract<47:40>(v3028)
  t220 = extract<39:32>(v3028)
  t221 = extract<31:24>(v3028)
  t222 = extract<23:16>(v3028)
  t223 = extract<15:8>(v3028)
  t224 = extract<63:56>(v3054)
  t225 = extract<55:48>(v3054)
  t226 = extract<47:40>(v3054)
  t227 = extract<39:32>(v3054)
  t228 = extract<31:24>(v3054)
  t229 = extract<23:16>(v3054)
  t230 = extract<15:8>(v3054)
  t231 = extract<63:56>(v3067)
  t232 = extract<55:48>(v3067)
  t233 = extract<47:40>(v3067)
  t234 = extract<39:32>(v3067)
  t235 = extract<31:24>(v3067)
  t236 = extract<23:16>(v3067)
  t237 = extract<15:8>(v3067)
  t238 = extract<63:56>(v3080)
  t239 = extract<55:48>(v3080)
  t240 = extract<47:40>(v3080)
  t241 = extract<39:32>(v3080)
  t242 = extract<31:24>(v3080)
  t243 = extract<23:16>(v3080)
  t244 = extract<15:8>(v3080)
  t245 = extract<63:56>(v3106)
  t246 = extract<55:48>(v3106)
  t247 = extract<47:40>(v3106)
  t248 = extract<39:32>(v3106)
  t249 = extract<31:24>(v3106)
  t250 = extract<23:16>(v3106)
  t251 = extract<15:8>(v3106)
  t252 = extract<63:56>(v3119)
  t253 = extract<55:48>(v3119)
  t254 = extract<47:40>(v3119)
  t255 = extract<39:32>(v3119)
  t256 = extract<31:24>(v3119)
  t257 = extract<23:16>(v3119)
  t258 = extract<15:8>(v3119)
  t259 = extract<63:56>(v4534)
  t260 = extract<55:48>(v4534)
  t261 = extract<47:40>(v4534)
  t262 = extract<39:32>(v4534)
  t263 = extract<31:24>(v4534)
  t264 = extract<23:16>(v4534)
  t265 = extract<15:8>(v4534)
  t266 = extract<63:56>(v4628)
  t267 = extract<55:48>(v4628)
  t268 = extract<47:40>(v4628)
  t269 = extract<39:32>(v4628)
  t270 = extract<31:24>(v4628)
  t271 = extract<23:16>(v4628)
  t272 = extract<15:8>(v4628)
  t273 = extract<63:56>(v4710)
  t274 = extract<55:48>(v4710)
  t275 = extract<47:40>(v4710)
  t276 = extract<39:32>(v4710)
  t277 = extract<31:24>(v4710)
  t278 = extract<23:16>(v4710)
  t279 = extract<15:8>(v4710)
  t280 = (extract<31:0>(v4730) & extract<31:0>(v4646))
  t281 = extract<63:56>(v6283)
  t282 = extract<55:48>(v6283)
  t283 = extract<47:40>(v6283)
  t284 = extract<39:32>(v6283)
  t285 = extract<31:24>(v6283)
  t286 = extract<23:16>(v6283)
  t287 = extract<15:8>(v6283)
  t288 = extract<63:56>(v6538)
  t289 = extract<55:48>(v6538)
  t290 = extract<47:40>(v6538)
  t291 = extract<39:32>(v6538)
  t292 = extract<31:24>(v6538)
  t293 = extract<23:16>(v6538)
  t294 = extract<15:8>(v6538)
  t295 = (((v6589 == 0) ? 0x1 : 0x0) | 0x1)
  t296 = zext<?>(v6654)
  t297 = extract<63:56>(v6760)
  t298 = extract<55:48>(v6760)
  t299 = extract<47:40>(v6760)
  t300 = extract<39:32>(v6760)
  t301 = extract<31:24>(v6760)
  t302 = extract<23:16>(v6760)
  t303 = extract<15:8>(v6760)
  t304 = extract<63:56>(v7277)
  t305 = extract<55:48>(v7277)
  t306 = extract<47:40>(v7277)
  t307 = extract<39:32>(v7277)
  t308 = extract<31:24>(v7277)
  t309 = extract<23:16>(v7277)
  t310 = extract<15:8>(v7277)
  t311 = extract<63:56>(v7527)
  t312 = extract<55:48>(v7527)
  t313 = extract<47:40>(v7527)
  t314 = extract<39:32>(v7527)
  t315 = extract<31:24>(v7527)
  t316 = extract<23:16>(v7527)
  t317 = extract<15:8>(v7527)
  t318 = extract<63:56>(v7805)
  t319 = extract<55:48>(v7805)
  t320 = extract<47:40>(v7805)
  t321 = extract<39:32>(v7805)
  t322 = extract<31:24>(v7805)
  t323 = extract<23:16>(v7805)
  t324 = extract<15:8>(v7805)
  t325 = extract<63:56>(v8000)
  t326 = extract<55:48>(v8000)
  t327 = extract<47:40>(v8000)
  t328 = extract<39:32>(v8000)
  t329 = extract<31:24>(v8000)
  t330 = extract<23:16>(v8000)
  t331 = extract<15:8>(v8000)
  t332 = extract<63:56>(v8228)
  t333 = extract<55:48>(v8228)
  t334 = extract<47:40>(v8228)
  t335 = extract<39:32>(v8228)
  t336 = extract<31:24>(v8228)
  t337 = extract<23:16>(v8228)
  t338 = extract<15:8>(v8228)
  t339 = extract<63:56>(v8675)
  t340 = extract<55:48>(v8675)
  t341 = extract<47:40>(v8675)
  t342 = extract<39:32>(v8675)
  t343 = extract<31:24>(v8675)
  t344 = extract<23:16>(v8675)
  t345 = extract<15:8>(v8675)
  t346 = extract<63:56>(v8705)
  t347 = extract<55:48>(v8705)
  t348 = extract<47:40>(v8705)
  t349 = extract<39:32>(v8705)
  t350 = extract<31:24>(v8705)
  t351 = extract<23:16>(v8705)
  t352 = extract<15:8>(v8705)
  t353 = extract<7:0>(v8846)
  t354 = (0x2 * extract<7:0>(v8846))
  t355 = (0x3 * extract<7:0>(v8846))
  t356 = (0x4 * extract<7:0>(v8846))
  t357 = (0x5 * extract<7:0>(v8846))
  t358 = (0x6 * extract<7:0>(v8846))
  t359 = (0x7 * extract<7:0>(v8846))
  t360 = (0x8 * extract<7:0>(v8846))
  t361 = (0x9 * extract<7:0>(v8846))
  t362 = (0xa * extract<7:0>(v8846))
  t363 = (0xb * extract<7:0>(v8846))
  t364 = (0xc * extract<7:0>(v8846))
  t365 = (0xd * extract<7:0>(v8846))
  t366 = (0xe * extract<7:0>(v8846))
  t367 = (0xf * extract<7:0>(v8846))
  t368 = (0x10 * extract<7:0>(v8846))
  t369 = (0x11 * extract<7:0>(v8846))
  t370 = (0x12 * extract<7:0>(v8846))
  t371 = (0x13 * extract<7:0>(v8846))
  t372 = (0x14 * extract<7:0>(v8846))
  t373 = (0x15 * extract<7:0>(v8846))
  t374 = (0x16 * extract<7:0>(v8846))
  t375 = (0x17 * extract<7:0>(v8846))
  t376 = (0x18 * extract<7:0>(v8846))
  t377 = (0x19 * extract<7:0>(v8846))
  t378 = (0x1a * extract<7:0>(v8846))
  t379 = (0x1b * extract<7:0>(v8846))
  t380 = (0x1c * extract<7:0>(v8846))
  t381 = (0x1d * extract<7:0>(v8846))
  t382 = (0x1e * extract<7:0>(v8846))
  t383 = (0x1f * extract<7:0>(v8846))
  t384 = (0x20 * extract<7:0>(v8846))
  t385 = (0x21 * extract<7:0>(v8846))
  t386 = (0x22 * extract<7:0>(v8846))
  t387 = (0x23 * extract<7:0>(v8846))
  t388 = (0x24 * extract<7:0>(v8846))
  t389 = (0x25 * extract<7:0>(v8846))
  t390 = (0x26 * extract<7:0>(v8846))
  t391 = (0x27 * extract<7:0>(v8846))
  t392 = (0x28 * extract<7:0>(v8846))
  t393 = (0x29 * extract<7:0>(v8846))
  t394 = (0x2a * extract<7:0>(v8846))
  t395 = (0x2b * extract<7:0>(v8846))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400b0726: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14242a20f: mov rbp, rsp
    rbp = v2770;

    // 0x14242a219: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14242a224: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14242a22d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14242a236: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14242a23e: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14242a24d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14242a28d: mov r10, rdx
    r10 = v2904;

    // 0x14242a297: mov rax, rdx
    rax = v2908;

    // 0x14242a29a: mov r9, rdx
    r9 = v2908;

    // 0x14242a2b4: mov r11, r10
    r11 = v2906;

    // 0x14242a2be: add rcx, rdx
    rcx = v2957;

    // 0x14242a2e3: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14242a2ef: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14242a2fe: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14242a30a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14242a319: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14242a328: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14242a337: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x14242a355: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14242a364: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14242a392: mov rdx, r10
    rdx = v3080;

    // 0x14242a395: sub rdx, r9
    rdx = t1;

    // 0x14242a398: add rdx, rcx
    rdx = t2;

    // 0x14242a3a5: add rcx, rdx
    rcx = t3;

    // 0x14242a3e9: mov r9, rcx
    r9 = v3247;

    // 0x14242a3ec: mov r11, rcx
    r11 = v3247;

    // 0x14242a3ef: xor r9, r8
    r9 = v3249;

    // 0x14242a3f6: mov rcx, r9
    rcx = v3262;

    // 0x14242a3fd: mov rax, r9
    rax = v3262;

    // 0x14242a414: mov r10, r11
    r10 = v3253;

    // 0x14242a417: mov rbx, r11
    rbx = v3253;

    // 0x14242a41a: xor r10, r9
    r10 = v3298;

    // 0x14242a421: mov rcx, r10
    rcx = v3311;

    // 0x14242a428: mov r11, r10
    r11 = v3311;

    // 0x14242a460: mov r10, rbx
    r10 = v3302;

    // 0x14242a463: xor r10, r9
    r10 = v3391;

    // 0x14242a46a: mov rcx, r10
    rcx = v3402;

    // 0x14242a471: mov r11, r10
    r11 = v3402;

    // 0x14242a485: mov r15, rax
    r15 = v3340;

    // 0x14242a4a3: mov r11, rbx
    r11 = v3302;

    // 0x14242a4a6: mov rax, rbx
    rax = v3302;

    // 0x14242a4a9: xor r11, r10
    r11 = v3471;

    // 0x14242a4b0: mov rcx, r11
    rcx = v3484;

    // 0x14242a4b7: mov rbx, r11
    rbx = v3484;

    // 0x14242a4e7: mov r15, rcx
    r15 = v3572;

    // 0x14242a4fb: mov rdx, rax
    rdx = v3475;

    // 0x14242a4fe: mov r10, rax
    r10 = v3475;

    // 0x14242a501: xor r10, r9
    r10 = v3587;

    // 0x14242a508: mov rcx, r10
    rcx = v3600;

    // 0x14242a50f: mov r8, r10
    r8 = v3600;

    // 0x14242a523: xor rax, r11
    rax = v3629;

    // 0x14242a52a: mov rcx, rax
    rcx = v3638;

    // 0x14242a531: mov rbx, rax
    rbx = v3638;

    // 0x14242a563: mov r10, rdx
    r10 = v3589;

    // 0x14242a566: mov rax, rdx
    rax = v3589;

    // 0x14242a56d: xor r10, r8
    r10 = v3705;

    // 0x14242a574: mov rcx, r10
    rcx = v3729;

    // 0x14242a57b: mov r11, r10
    r11 = v3729;

    // 0x14242a582: shr r11, cl
    r11 = v3744;

    // 0x14242a593: mov rdx, rbx
    rdx = v3685;

    // 0x14242a59a: mov rcx, rbx
    rcx = v3685;

    // 0x14242a5bf: mov r9, rax
    r9 = v3709;

    // 0x14242a5c2: xor r9, r8
    r9 = v3827;

    // 0x14242a5c9: mov rcx, r9
    rcx = v3838;

    // 0x14242a5d0: mov r10, r9
    r10 = v3838;

    // 0x14242a602: or r8, r15
    r8 = v3574;

    // 0x14242a605: imul r8, r13
    r8 = v3222;

    // 0x14242a620: mov r9, r14
    r9 = v3000;

    // 0x14242a62a: mov rcx, r9
    rcx = v3957;

    // 0x14242a631: mov rsi, r9
    rsi = v3957;

    // 0x14242a64b: mov rbx, rax
    rbx = v3996;

    // 0x14242a65f: mov rdi, r14
    rdi = v3000;

    // 0x14242a669: mov rcx, rdi
    rcx = v4028;

    // 0x14242a670: mov r8, rdi
    r8 = v4028;

    // 0x14242a68e: mov r10, r14
    r10 = v3000;

    // 0x14242a698: mov rcx, r10
    rcx = v4086;

    // 0x14242a69f: mov rdx, r10
    rdx = v4086;

    // 0x14242a6a6: shr rdx, cl
    rdx = v4101;

    // 0x14242a6ca: mov r9, r14
    r9 = v3000;

    // 0x14242a6d4: mov rcx, r9
    rcx = v4154;

    // 0x14242a6db: mov r10, r9
    r10 = v4154;

    // 0x14242a709: mov rax, qword ptr [rbp - 0x10]
    rax = v2906;

    // 0x14242a72a: mov r11, rax
    r11 = v4219;

    // 0x14242a746: mov rcx, r14
    rcx = v4288;

    // 0x14242a74d: mov r9, r14
    r9 = v4288;

    // 0x14242a773: mov r10, rcx
    r10 = v4352;

    // 0x14242a780: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3106;

    // 0x14242a787: mov r8, r9
    r8 = v4358;

    // 0x14242a78a: xor r8, rax
    r8 = t4;

    // 0x14242a78d: imul r8, rax
    r8 = t5;

    // 0x14242a791: mov rcx, r8
    rcx = v4369;

    // 0x14242a794: shr rcx, 0x3c
    rcx = t6;

    // 0x14242a798: mov rsi, r8
    rsi = v4369;

    // 0x14242a79b: shr rsi, 0x20
    rsi = t7;

    // 0x14242a79f: shr rsi, cl
    rsi = t8;

    // 0x14242a7ac: xor rsi, r8
    rsi = t9;

    // 0x14242a7af: imul rsi, rax
    rsi = t10;

    // 0x14242a7bd: mov rdx, r9
    rdx = v4358;

    // 0x14242a7c0: mov r8, r9
    r8 = v4358;

    // 0x14242a7c3: xor rdx, rax
    rdx = t11;

    // 0x14242a7c6: imul rdx, rax
    rdx = t12;

    // 0x14242a7ca: mov rcx, rdx
    rcx = v4440;

    // 0x14242a7cd: shr rcx, 0x3c
    rcx = t13;

    // 0x14242a7d1: mov r9, rdx
    r9 = v4440;

    // 0x14242a7d4: shr r9, 0x20
    r9 = t14;

    // 0x14242a7d8: shr r9, cl
    r9 = t15;

    // 0x14242a7db: xor r9, rdx
    r9 = t16;

    // 0x14242a7de: imul r9, rax
    r9 = t17;

    // 0x14242a7e6: mov rax, qword ptr [rbp - 0x20]
    rax = v2846;

    // 0x14242a7fb: sub r14, rdi
    r14 = v4504;

    // 0x14242a802: xor r9, rsi
    r9 = t18;

    // 0x14242a811: xor rcx, r9
    rcx = t19;

    // 0x14242a81b: sete al
    rax = t20;

    // 0x14242a828: mov r9, r8
    r9 = v4431;

    // 0x14242a82b: xor r9, rdx
    r9 = t21;

    // 0x14242a82e: imul r9, rdx
    r9 = t22;

    // 0x14242a832: mov rcx, r9
    rcx = v4565;

    // 0x14242a835: shr rcx, 0x3c
    rcx = t23;

    // 0x14242a839: mov r10, r9
    r10 = v4565;

    // 0x14242a83c: shr r10, 0x20
    r10 = t24;

    // 0x14242a840: shr r10, cl
    r10 = t25;

    // 0x14242a843: xor r10, r9
    r10 = t26;

    // 0x14242a846: imul r10, rdx
    r10 = t27;

    // 0x14242a84d: xor r10, rsi
    r10 = t28;

    // 0x14242a85c: xor rcx, r10
    rcx = t29;

    // 0x14242a866: sete dl
    rdx = t30;

    // 0x14242a873: mov r10, r8
    r10 = v4431;

    // 0x14242a876: mov rbx, r8
    rbx = v4431;

    // 0x14242a879: xor r10, r9
    r10 = t31;

    // 0x14242a87c: imul r10, r9
    r10 = t32;

    // 0x14242a880: mov rcx, r10
    rcx = v4661;

    // 0x14242a883: shr rcx, 0x3c
    rcx = t33;

    // 0x14242a887: mov r11, r10
    r11 = v4661;

    // 0x14242a88a: shr r11, 0x20
    r11 = t34;

    // 0x14242a88e: shr r11, cl
    r11 = t35;

    // 0x14242a891: xor r11, r10
    r11 = t36;

    // 0x14242a894: imul r11, r9
    r11 = t37;

    // 0x14242a898: xor r11, rsi
    r11 = t38;

    // 0x14242a8a5: xor rcx, r11
    rcx = t39;

    // 0x14242a8b4: sete cl
    rcx = t40;

    // 0x14242a8b7: and ecx, edx
    rcx = t41;

    // 0x14242a8bb: mov r8, rcx
    r8 = v4740;

    // 0x14242a8cf: mov rdx, rbx
    rdx = v4652;

    // 0x14242a8d2: xor rdx, rax
    rdx = t42;

    // 0x14242a8d5: imul rdx, rax
    rdx = t43;

    // 0x14242a8d9: mov rcx, rdx
    rcx = v4771;

    // 0x14242a8dc: shr rcx, 0x3c
    rcx = t44;

    // 0x14242a8e0: mov r9, rdx
    r9 = v4771;

    // 0x14242a8e3: shr r9, 0x20
    r9 = t45;

    // 0x14242a8e7: shr r9, cl
    r9 = t46;

    // 0x14242a8ea: xor r9, rdx
    r9 = t47;

    // 0x14242a8ed: imul r9, rax
    r9 = t48;

    // 0x14242a8f1: xor r9, rsi
    r9 = t49;

    // 0x14242a8f4: add r14, rdi
    r14 = v4480;

    // 0x14242a8f7: sub r9, r14
    r9 = v4811;

    // 0x14242a904: add r15, r9
    r15 = t50;

    // 0x14242a915: sub rcx, r14
    rcx = v4848;

    // 0x14242a918: sub rcx, r15
    rcx = v4850;

    // 0x14242a931: sub rax, rdx
    rax = v4890;

    // 0x14242a991: sete bl
    rbx = t51;

    // 0x14242a9a9: setb r11b
    r11 = t52;

    // 0x14242a9ad: or r11b, r13b
    r11 = t52;

    // 0x14242aa6b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2906;

    // 0x14242aa75: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4858;

    // 0x14242aa88: mov r10, qword ptr [rbp - 0x30]
    r10 = v3899;

    // 0x14242aa98: mov r11, qword ptr [rbp - 0x58]
    r11 = v3378;

    // 0x14242aa9f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3765;

    // 0x14242aab6: mov rdi, rsi
    rdi = v5511;

    // 0x14242aabd: mov rsi, rcx
    rsi = v5491;

    // 0x14242aac0: sub rsi, r14
    rsi = v5531;

    // 0x14242aac3: sub rsi, r15
    rsi = v5533;

    // 0x14242aac6: sub rsi, r12
    rsi = v5541;

    // 0x14242aada: sub rsi, rax
    rsi = v5549;

    // 0x14242aaee: sub rsi, rdx
    rsi = v5571;

    // 0x14242aafb: mov r8, qword ptr [rbp - 8]
    r8 = v3589;

    // 0x14242aaff: xor r8, rdi
    r8 = v5601;

    // 0x14242ab06: mov rcx, r8
    rcx = v5612;

    // 0x14242ab0d: mov r9, r8
    r9 = v5612;

    // 0x14242ab3b: mov rsi, r9
    rsi = v5662;

    // 0x14242ab3e: sub rsi, r14
    rsi = v5695;

    // 0x14242ab41: sub rsi, r15
    rsi = v5697;

    // 0x14242ab44: sub rsi, r12
    rsi = v5705;

    // 0x14242ab47: sub rsi, rax
    rsi = v5713;

    // 0x14242ab4a: sub rsi, rdx
    rsi = v5721;

    // 0x14242ab4d: sub rsi, rcx
    rsi = v5729;

    // 0x14242ab5d: add r14, qword ptr [rbp - 0xd8]
    r14 = v2792;

    // 0x14242ab64: add r14, r15
    r14 = v5755;

    // 0x14242ab67: add r14, r12
    r14 = v5763;

    // 0x14242ab6a: add r14, rax
    r14 = v5771;

    // 0x14242ab6d: add r14, rdx
    r14 = v5779;

    // 0x14242ab70: add r14, rcx
    r14 = v5787;

    // 0x14242ab84: add rax, rdi
    rax = v5805;

    // 0x14242ab8b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3080;

    // 0x14242ab92: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2805;

    // 0x14242ab96: sub rsi, rax
    rsi = t53;

    // 0x14242ab99: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4398;

    // 0x14242abb6: lea rbx, [rcx + rax]
    rbx = v5836;

    // 0x14242abcb: sub rdx, rbx
    rdx = t54;

    // 0x14242abce: mov rdi, rdx
    rdi = v5897;

    // 0x14242abd6: add rcx, rdi
    rcx = v5907;

    // 0x14242abd9: sub rsi, rcx
    rsi = v5840;

    // 0x14242abeb: add rbx, rdi
    rbx = v5874;

    // 0x14242abee: mov r12, qword ptr [rbp - 0x88]
    r12 = v4740;

    // 0x14242abf9: add rdi, rsi
    rdi = v5943;

    // 0x14242abfc: sub rdx, rdi
    rdx = v5897;

    // 0x14242abff: sub r8, rbx
    r8 = t55;

    // 0x14242ac02: sub r8, rsi
    r8 = v5963;

    // 0x14242ac05: mov r13, qword ptr [rbp - 0x78]
    r13 = v5417;

    // 0x14242ac0d: sub rdx, r13
    rdx = v5955;

    // 0x14242ac14: lea r11, [rbx + rsi]
    r11 = v5933;

    // 0x14242ac1c: add r11, rcx
    r11 = v5997;

    // 0x14242ac1f: sub r8, rcx
    r8 = v5971;

    // 0x14242ac2c: mov r15, qword ptr [rbp - 8]
    r15 = v3589;

    // 0x14242ac30: mov r9, r15
    r9 = v6019;

    // 0x14242ac33: xor r9, rdi
    r9 = v6017;

    // 0x14242ac3a: mov rcx, r9
    rcx = v6030;

    // 0x14242ac41: mov r10, r9
    r10 = v6030;

    // 0x14242ac58: xor r15, r14
    r15 = v6066;

    // 0x14242ac5f: mov rcx, r15
    rcx = v6075;

    // 0x14242ac66: mov r9, r15
    r9 = v6075;

    // 0x14242ac85: mov rax, qword ptr [rbp - 0x108]
    rax = v4221;

    // 0x14242acaf: sub rcx, rbx
    rcx = t55;

    // 0x14242acb2: sub r10, rbx
    r10 = t56;

    // 0x14242acb5: sub rcx, rsi
    rcx = v6151;

    // 0x14242acb8: sub r10, rsi
    r10 = v6159;

    // 0x14242acbb: sub rcx, r13
    rcx = v6167;

    // 0x14242acbe: sub r10, r13
    r10 = v6175;

    // 0x14242acc1: sub rcx, rdx
    rcx = v6183;

    // 0x14242acc4: sub r10, rdx
    r10 = v6191;

    // 0x14242acc7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5511;

    // 0x14242accf: add r11, r8
    r11 = v6001;

    // 0x14242acd2: sub rcx, r8
    rcx = v6199;

    // 0x14242acd5: sub r10, r8
    r10 = v6207;

    // 0x14242acd8: mov r13, qword ptr [rbp - 0x58]
    r13 = v5482;

    // 0x14242ace0: add r11, rcx
    r11 = v6221;

    // 0x14242ace3: sub r10, rcx
    r10 = v6237;

    // 0x14242acf0: add rcx, r10
    rcx = t57;

    // 0x14242acf3: mov r14, qword ptr [rbp - 0x30]
    r14 = v5453;

    // 0x14242acfb: add rcx, r11
    rcx = v6251;

    // 0x14242ad08: mov r11, qword ptr [rbp - 0x20]
    r11 = v2846;

    // 0x14242ad0f: mov rax, qword ptr [rbp - 0xb0]
    rax = v4877;

    // 0x14242ad16: sub rsi, rax
    rsi = v6295;

    // 0x14242ad2e: mov r10, qword ptr [rbp - 0x38]
    r10 = v2818;

    // 0x14242ad32: sub r10, rax
    r10 = v6326;

    // 0x14242ad35: sub r10, rdx
    r10 = v6328;

    // 0x14242ad38: add rdx, rax
    rdx = v6302;

    // 0x14242ad41: mov rax, qword ptr [rbp - 0x98]
    rax = v2874;

    // 0x14242ad52: or rsi, r12
    rsi = v6367;

    // 0x14242ad59: mov rdi, r10
    rdi = v6336;

    // 0x14242ad5c: imul rdi, rsi
    rdi = v6392;

    // 0x14242ad6e: add rdx, rdi
    rdx = v6394;

    // 0x14242ad71: sub rsi, rdi
    rsi = t58;

    // 0x14242ad74: mov r12, qword ptr [rbp - 0x78]
    r12 = v5417;

    // 0x14242ad78: mov r8, r12
    r8 = v6420;

    // 0x14242ad7f: add rdi, r8
    rdi = v6394;

    // 0x14242ad82: sub r10, rdi
    r10 = t59;

    // 0x14242ad85: neg rdi
    rdi = t60;

    // 0x14242ad8c: add r8, rdi
    r8 = v6452;

    // 0x14242ad8f: add rdx, r8
    rdx = v6404;

    // 0x14242ad92: sub rsi, r8
    rsi = v6412;

    // 0x14242ad95: mov r8, r10
    r8 = v6436;

    // 0x14242ad98: sub r8, rdi
    r8 = v6480;

    // 0x14242ad9f: add rdx, rsi
    rdx = v6464;

    // 0x14242ada2: sub r8, rsi
    r8 = v6482;

    // 0x14242ada5: mov rsi, r13
    rsi = v6245;

    // 0x14242ada8: mov rbx, r13
    rbx = v6245;

    // 0x14242adab: mov rdi, r14
    rdi = v6277;

    // 0x14242adae: or rsi, r14
    rsi = v6277;

    // 0x14242adb9: add r8, rdx
    r8 = v6494;

    // 0x14242adc9: mov r10, qword ptr [rbp - 0x120]
    r10 = v3002;

    // 0x14242add0: sub rdx, r10
    rdx = t61;

    // 0x14242addd: add rsi, rdx
    rsi = t62;

    // 0x14242ade0: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4710;

    // 0x14242ade7: or rdx, qword ptr [rbp - 0x110]
    rdx = t63;

    // 0x14242adee: or rdx, qword ptr [rbp - 0x100]
    rdx = t64;

    // 0x14242adf5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4246;

    // 0x14242ae01: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2673;

    // 0x14242ae05: mov r15, qword ptr [rbp - 0x50]
    r15 = v5817;

    // 0x14242ae14: mov r8, rdx
    r8 = v6606;

    // 0x14242ae17: setne cl
    rcx = t65;

    // 0x14242ae1a: or cl, al
    rcx = t66;

    // 0x14242ae1c: movzx ecx, cl
    rcx = t67;

    // 0x14242ae22: or rcx, r13
    rcx = v6245;

    // 0x14242ae25: mov r14, r12
    r14 = v6420;

    // 0x14242ae28: or rcx, r12
    rcx = v6420;

    // 0x14242ae2f: add rcx, r10
    rcx = v6555;

    // 0x14242ae57: sub rdx, rcx
    rdx = t68;

    // 0x14242ae5e: sub rsi, rcx
    rsi = t69;

    // 0x14242ae61: add rcx, rdx
    rcx = v6685;

    // 0x14242ae64: sub rsi, rdx
    rsi = v6722;

    // 0x14242ae71: add rdx, rsi
    rdx = t70;

    // 0x14242ae78: add rdx, rcx
    rdx = v6730;

    // 0x14242ae8c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2833;

    // 0x14242ae9b: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3015;

    // 0x14242aea2: sub rsi, rdx
    rsi = t71;

    // 0x14242aeaf: add rsi, r11
    rsi = t72;

    // 0x14242aeb2: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6815;

    // 0x14242aec5: add rcx, rsi
    rcx = t73;

    // 0x14242aec8: sub rdi, rcx
    rdi = t74;

    // 0x14242aed5: add r8, rdi
    r8 = t75;

    // 0x14242aed8: mov rcx, r12
    rcx = v6420;

    // 0x14242aedf: lea r10, [rsi + rcx]
    r10 = v6823;

    // 0x14242aee3: neg r10
    r10 = t76;

    // 0x14242aeea: add r10, rcx
    r10 = v6861;

    // 0x14242aef7: mov rdx, qword ptr [rbp - 8]
    rdx = v3589;

    // 0x14242aefb: mov r12, rdx
    r12 = v6889;

    // 0x14242aefe: xor r12, rdi
    r12 = v6887;

    // 0x14242af05: mov rcx, r12
    rcx = v6900;

    // 0x14242af0c: mov r15, r12
    r15 = v6900;

    // 0x14242af20: xor rdx, r13
    rdx = v6929;

    // 0x14242af27: mov rcx, rdx
    rcx = v6938;

    // 0x14242af2e: mov rax, rdx
    rax = v6938;

    // 0x14242af63: sub r8, r10
    r8 = v6851;

    // 0x14242af75: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2833;

    // 0x14242af7c: mov rax, r12
    rax = v7029;

    // 0x14242af89: mov rdi, r12
    rdi = v7029;

    // 0x14242afa1: add rsi, qword ptr [rbp - 0x20]
    rsi = t77;

    // 0x14242afa5: add rsi, r10
    rsi = v7095;

    // 0x14242afd0: sub r11, rsi
    r11 = t78;

    // 0x14242afd3: add r15, r11
    r15 = t79;

    // 0x14242afd6: sub r15, r8
    r15 = v7144;

    // 0x14242afdd: mov rdx, r9
    rdx = v7122;

    // 0x14242afff: add r9, r11
    r9 = t80;

    // 0x14242b002: sub r9, r8
    r9 = v7223;

    // 0x14242b005: add rsi, r8
    rsi = v7103;

    // 0x14242b008: sub r9, r15
    r9 = v7231;

    // 0x14242b00b: add rsi, r15
    rsi = v7239;

    // 0x14242b018: add rax, rsi
    rax = t81;

    // 0x14242b020: add rax, r9
    rax = v7265;

    // 0x14242b023: mov r9, qword ptr [rbp - 0x80]
    r9 = v2673;

    // 0x14242b039: mov rsi, rax
    rsi = v7298;

    // 0x14242b067: or r8, rsi
    r8 = v7360;

    // 0x14242b06a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3028;

    // 0x14242b06e: sub rdx, r8
    rdx = t82;

    // 0x14242b071: mov rdi, rdx
    rdi = v7399;

    // 0x14242b074: mov r10, qword ptr [rbp - 0x18]
    r10 = v6374;

    // 0x14242b078: imul rdi, r10
    rdi = v7407;

    // 0x14242b08a: lea rcx, [rdi + r8]
    rcx = t83;

    // 0x14242b08e: sub rsi, rdi
    rsi = t84;

    // 0x14242b091: mov rax, r14
    rax = v6672;

    // 0x14242b098: add rdi, rax
    rdi = v7411;

    // 0x14242b09b: sub rdx, rdi
    rdx = t85;

    // 0x14242b09e: neg rdi
    rdi = t86;

    // 0x14242b0a5: add rax, rdi
    rax = v7461;

    // 0x14242b0a8: add rcx, rax
    rcx = v7421;

    // 0x14242b0ab: sub rsi, rax
    rsi = v7423;

    // 0x14242b0ae: mov rax, rdx
    rax = v7445;

    // 0x14242b0b1: sub rax, rdi
    rax = v7489;

    // 0x14242b0b4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5511;

    // 0x14242b0bc: add rcx, rsi
    rcx = v7473;

    // 0x14242b0bf: sub rax, rsi
    rax = v7491;

    // 0x14242b0c2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6516;

    // 0x14242b0ca: add rax, rcx
    rax = v7505;

    // 0x14242b0da: mov r13, r14
    r13 = v6672;

    // 0x14242b0dd: mov r15, qword ptr [rbp - 0x130]
    r15 = v3572;

    // 0x14242b103: mov rax, r14
    rax = v7568;

    // 0x14242b106: or rax, rdx
    rax = v7596;

    // 0x14242b109: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3041;

    // 0x14242b110: lea rdx, [rcx + rdi]
    rdx = v7577;

    // 0x14242b114: imul rax, rdx
    rax = v7607;

    // 0x14242b127: add rdx, rcx
    rdx = v7577;

    // 0x14242b131: mov rcx, rsi
    rcx = v7521;

    // 0x14242b138: add rax, rdx
    rax = v7635;

    // 0x14242b142: mov rsi, r9
    rsi = v7285;

    // 0x14242b145: mov r12, qword ptr [rbp - 0x140]
    r12 = v3119;

    // 0x14242b14c: sub r12, qword ptr [rbp - 0xd0]
    r12 = t87;

    // 0x14242b153: mov rdx, r12
    rdx = v7672;

    // 0x14242b156: mov rax, qword ptr [rbp - 0xc0]
    rax = v4398;

    // 0x14242b181: mov r11, qword ptr [rbp - 0x28]
    r11 = v4486;

    // 0x14242b185: or rax, r11
    rax = v7711;

    // 0x14242b188: or rax, qword ptr [rbp - 0x88]
    rax = v4740;

    // 0x14242b18f: mov r8, rcx
    r8 = v7639;

    // 0x14242b192: or rax, rcx
    rax = v7639;

    // 0x14242b195: or rax, r13
    rax = v7555;

    // 0x14242b19a: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3067;

    // 0x14242b1a1: sub rdi, rdx
    rdi = v7745;

    // 0x14242b1a8: add rax, rdx
    rax = v7743;

    // 0x14242b1ab: mov rcx, rsi
    rcx = v7668;

    // 0x14242b1b5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3080;

    // 0x14242b1bc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6593;

    // 0x14242b1c0: sub rdx, rsi
    rdx = v7780;

    // 0x14242b1c3: mov rax, r15
    rax = v7559;

    // 0x14242b1c6: or rax, r8
    rax = v7792;

    // 0x14242b1c9: imul rax, rdx
    rax = v7784;

    // 0x14242b1cd: add rax, rsi
    rax = v7801;

    // 0x14242b1d7: mov r15, qword ptr [rbp - 0x150]
    r15 = v3093;

    // 0x14242b1de: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4877;

    // 0x14242b1e5: sub r15, rdx
    r15 = v7824;

    // 0x14242b1e8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6374;

    // 0x14242b1fe: add rdx, rsi
    rdx = v7838;

    // 0x14242b201: sub rax, rsi
    rax = v7844;

    // 0x14242b204: mov rdi, r13
    rdi = v7555;

    // 0x14242b20b: add rsi, rdi
    rsi = v7866;

    // 0x14242b20e: sub r15, rsi
    r15 = v7828;

    // 0x14242b214: mov r13, rbx
    r13 = v6512;

    // 0x14242b21b: add rdi, rsi
    rdi = v7896;

    // 0x14242b21e: add rdx, rdi
    rdx = v7900;

    // 0x14242b221: sub rax, rdi
    rax = v7856;

    // 0x14242b224: sub r15, rsi
    r15 = v7878;

    // 0x14242b22c: add rdx, rax
    rdx = v7932;

    // 0x14242b22f: sub r15, rax
    r15 = v7924;

    // 0x14242b232: mov rbx, r8
    rbx = v7727;

    // 0x14242b239: add r15, rdx
    r15 = v7936;

    // 0x14242b23c: mov rax, rcx
    rax = v7767;

    // 0x14242b246: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7577;

    // 0x14242b24a: add rcx, qword ptr [rbp - 0xc8]
    rcx = t88;

    // 0x14242b251: or r14, r8
    r14 = v7568;

    // 0x14242b254: imul r14, rcx
    r14 = v7981;

    // 0x14242b258: add r14, qword ptr [rbp - 0x40]
    r14 = t89;

    // 0x14242b263: mov rax, qword ptr [rbp - 0xd0]
    rax = v3054;

    // 0x14242b26a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5856;

    // 0x14242b26e: sub rdx, rax
    rdx = t90;

    // 0x14242b271: mov rsi, qword ptr [rbp - 8]
    rsi = v7684;

    // 0x14242b275: sub rdx, rsi
    rdx = v8023;

    // 0x14242b282: add rdx, rcx
    rdx = t91;

    // 0x14242b285: lea rdi, [rsi + rax]
    rdi = v8019;

    // 0x14242b289: sub r12, rsi
    r12 = v7672;

    // 0x14242b28c: mov r8, rdx
    r8 = v8043;

    // 0x14242b28f: mov rcx, rdx
    rcx = v8043;

    // 0x14242b292: mov rdx, r11
    rdx = v7711;

    // 0x14242b2a3: lea rsi, [r10 + r11]
    rsi = v8071;

    // 0x14242b2af: sub r10, rsi
    r10 = v7707;

    // 0x14242b2bc: add r15, r10
    r15 = v8098;

    // 0x14242b2bf: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4740;

    // 0x14242b2ca: sub r10, r15
    r10 = v8090;

    // 0x14242b2d7: lea rax, [r10 + r14]
    rax = v8122;

    // 0x14242b2db: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5417;

    // 0x14242b2e7: or rdx, rsi
    rdx = v8108;

    // 0x14242b2ea: add rdi, r8
    rdi = v8051;

    // 0x14242b2ed: sub r12, r8
    r12 = v8053;

    // 0x14242b2f0: sub rcx, r8
    rcx = v8063;

    // 0x14242b2f7: add rdi, rdx
    rdi = v8150;

    // 0x14242b2fa: sub rcx, rdx
    rcx = v8166;

    // 0x14242b2fd: sub r12, rdx
    r12 = v8158;

    // 0x14242b304: add rdi, rcx
    rdi = v8178;

    // 0x14242b307: mov rax, r12
    rax = v8194;

    // 0x14242b30a: sub rax, rcx
    rax = v8214;

    // 0x14242b311: add rax, rdi
    rax = v8206;

    // 0x14242b314: mov r8, qword ptr [rbp - 0x80]
    r8 = v2673;

    // 0x14242b31f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x14242b326: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6790;

    // 0x14242b33a: mov rcx, r13
    rcx = v7894;

    // 0x14242b33d: mov rdx, r13
    rdx = v7894;

    // 0x14242b340: or rdx, qword ptr [rbp - 0x98]
    rdx = v2874;

    // 0x14242b34e: or rdx, rdi
    rdx = v8275;

    // 0x14242b351: imul rdx, rax
    rdx = v8263;

    // 0x14242b355: mov r13, qword ptr [rbp - 0x90]
    r13 = v5491;

    // 0x14242b35c: mov rax, r13
    rax = v8295;

    // 0x14242b370: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5511;

    // 0x14242b378: sub rax, rbx
    rax = v8299;

    // 0x14242b38c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5662;

    // 0x14242b393: sub rcx, rbx
    rcx = v8341;

    // 0x14242b396: sub rcx, r12
    rcx = v8349;

    // 0x14242b3ae: add rdx, rbx
    rdx = v8379;

    // 0x14242b3b1: add rdx, r12
    rdx = v8387;

    // 0x14242b3c1: add rbx, rax
    rbx = v8405;

    // 0x14242b3cb: mov rbx, r13
    rbx = v8295;

    // 0x14242b3db: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2833;

    // 0x14242b3f2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5482;

    // 0x14242b3fa: add rax, rbx
    rax = v8456;

    // 0x14242b404: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8128;

    // 0x14242b408: sub r10, rsi
    r10 = v8114;

    // 0x14242b40b: add r11, r10
    r11 = v8071;

    // 0x14242b412: sub r10, r11
    r10 = v8491;

    // 0x14242b415: add r14, r10
    r14 = v8122;

    // 0x14242b41c: sub r10, r14
    r10 = v8511;

    // 0x14242b429: add rax, r10
    rax = v8539;

    // 0x14242b431: add r9, rcx
    r9 = v8444;

    // 0x14242b434: add r9, qword ptr [rbp - 8]
    r9 = v8553;

    // 0x14242b438: add r9, r15
    r9 = v8561;

    // 0x14242b43b: add r9, rsi
    r9 = v8569;

    // 0x14242b43e: add r9, r11
    r9 = v8577;

    // 0x14242b441: add r9, r14
    r9 = v8585;

    // 0x14242b444: add r9, rax
    r9 = v8593;

    // 0x14242b458: mov r12, r8
    r12 = v8236;

    // 0x14242b462: pop rbp
    rbp = v2057;

    // 0x140413d25: mov rsp, r12
    rsp = v8627;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6283;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6538;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6760;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7277;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7527;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7649;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7759;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7805;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7958;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8000;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8228;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fcb8: mov rax, rcx
    rax = v8655;

    // 0x14008fcbb: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14008fcc5: mov r9, rcx
    r9 = v8655;

    // 0x14008fcc8: imul r9, r8
    r9 = t92;

    // 0x14008fccc: mov r10, r9
    r10 = v8771;

    // 0x14008fccf: shr r10, 0x20
    r10 = t93;

    // 0x14008fcd3: mov rcx, r9
    rcx = v8771;

    // 0x14008fcd6: shr rcx, 0x3c
    rcx = t94;

    // 0x14008fcda: shr r10, cl
    r10 = t95;

    // 0x14008fcdd: xor r10, r9
    r10 = t96;

    // 0x14008fce0: imul r10, r8
    r10 = t97;

    // 0x14008fce4: xor r10, rax
    r10 = t98;

    // 0x14008fce7: mov bl, byte ptr [rdx + 8]
    rbx = t99;

    // 0x14008fcea: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008fcfd: imul rdx, r10
    rdx = t100;

    // 0x14008fd0b: xor rcx, rax
    rcx = t101;

    // 0x14008fd0e: xor rcx, rdx
    rcx = t102;

    // 0x14008fd1b: imul rax, r10
    rax = t103;

    // 0x14008fd26: sub rdx, rax
    rdx = t104;

    // 0x14008fd29: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t105;
    *(uint8_t*)0x7fff001fee4e = t106;
    *(uint8_t*)0x7fff001fee4d = t107;
    *(uint8_t*)0x7fff001fee4c = t108;
    *(uint8_t*)0x7fff001fee4b = t109;
    *(uint8_t*)0x7fff001fee4a = t110;
    *(uint8_t*)0x7fff001fee49 = t111;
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
    *(uint8_t*)0x7fff001fee77 = t112;
    *(uint8_t*)0x7fff001fee76 = t113;
    *(uint8_t*)0x7fff001fee75 = t114;
    *(uint8_t*)0x7fff001fee74 = t115;
    *(uint8_t*)0x7fff001fee73 = t116;
    *(uint8_t*)0x7fff001fee72 = t117;
    *(uint8_t*)0x7fff001fee71 = t118;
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
    *(uint8_t*)0x7fff001fee97 = t119;
    *(uint8_t*)0x7fff001fee96 = t120;
    *(uint8_t*)0x7fff001fee95 = t121;
    *(uint8_t*)0x7fff001fee94 = t122;
    *(uint8_t*)0x7fff001fee93 = t123;
    *(uint8_t*)0x7fff001fee92 = t124;
    *(uint8_t*)0x7fff001fee91 = t125;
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
    *(uint8_t*)0x7fff001feecf = t126;
    *(uint8_t*)0x7fff001feece = t127;
    *(uint8_t*)0x7fff001feecd = t128;
    *(uint8_t*)0x7fff001feecc = t129;
    *(uint8_t*)0x7fff001feecb = t130;
    *(uint8_t*)0x7fff001feeca = t131;
    *(uint8_t*)0x7fff001feec9 = t132;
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
    *(uint8_t*)0x7fff001fee27 = t133;
    *(uint8_t*)0x7fff001fee26 = t134;
    *(uint8_t*)0x7fff001fee25 = t135;
    *(uint8_t*)0x7fff001fee24 = t136;
    *(uint8_t*)0x7fff001fee23 = t137;
    *(uint8_t*)0x7fff001fee22 = t138;
    *(uint8_t*)0x7fff001fee21 = t139;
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
    *(uint8_t*)0x7fff001fef2f = t140;
    *(uint8_t*)0x7fff001fef2e = t141;
    *(uint8_t*)0x7fff001fef2d = t142;
    *(uint8_t*)0x7fff001fef2c = t143;
    *(uint8_t*)0x7fff001fef2b = t144;
    *(uint8_t*)0x7fff001fef2a = t145;
    *(uint8_t*)0x7fff001fef29 = t146;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t147;
    *(uint8_t*)0x7fff001fef3e = t148;
    *(uint8_t*)0x7fff001fef3d = t149;
    *(uint8_t*)0x7fff001fef3c = t150;
    *(uint8_t*)0x7fff001fef3b = t151;
    *(uint8_t*)0x7fff001fef3a = t152;
    *(uint8_t*)0x7fff001fef39 = t153;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t154;
    *(uint8_t*)0x7fff001fef46 = t155;
    *(uint8_t*)0x7fff001fef45 = t156;
    *(uint8_t*)0x7fff001fef44 = t157;
    *(uint8_t*)0x7fff001fef43 = t158;
    *(uint8_t*)0x7fff001fef42 = t159;
    *(uint8_t*)0x7fff001fef41 = t160;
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
    *(uint8_t*)0x7fff001fef67 = t161;
    *(uint8_t*)0x7fff001fef66 = t162;
    *(uint8_t*)0x7fff001fef65 = t163;
    *(uint8_t*)0x7fff001fef64 = t164;
    *(uint8_t*)0x7fff001fef63 = t165;
    *(uint8_t*)0x7fff001fef62 = t166;
    *(uint8_t*)0x7fff001fef61 = t167;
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
    *(uint8_t*)0x7fff001fef97 = t168;
    *(uint8_t*)0x7fff001fef96 = t169;
    *(uint8_t*)0x7fff001fef95 = t170;
    *(uint8_t*)0x7fff001fef94 = t171;
    *(uint8_t*)0x7fff001fef93 = t172;
    *(uint8_t*)0x7fff001fef92 = t173;
    *(uint8_t*)0x7fff001fef91 = t174;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t175;
    *(uint8_t*)0x7fff001fef9e = t176;
    *(uint8_t*)0x7fff001fef9d = t177;
    *(uint8_t*)0x7fff001fef9c = t178;
    *(uint8_t*)0x7fff001fef9b = t179;
    *(uint8_t*)0x7fff001fef9a = t180;
    *(uint8_t*)0x7fff001fef99 = t181;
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
    *(uint8_t*)0x7fff001fefb7 = t182;
    *(uint8_t*)0x7fff001fefb6 = t183;
    *(uint8_t*)0x7fff001fefb5 = t184;
    *(uint8_t*)0x7fff001fefb4 = t185;
    *(uint8_t*)0x7fff001fefb3 = t186;
    *(uint8_t*)0x7fff001fefb2 = t187;
    *(uint8_t*)0x7fff001fefb1 = t188;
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

    // 0x1403a8d32: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400b0737: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400b0748: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14242a20e: push rbp
    *(uint8_t*)0x7fff001fee37 = t161;
    *(uint8_t*)0x7fff001fee36 = t162;
    *(uint8_t*)0x7fff001fee35 = t163;
    *(uint8_t*)0x7fff001fee34 = t164;
    *(uint8_t*)0x7fff001fee33 = t165;
    *(uint8_t*)0x7fff001fee32 = t166;
    *(uint8_t*)0x7fff001fee31 = t167;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14242a21d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x16;
    *(uint8_t*)0x7fff001fed5e = 0xe6;
    *(uint8_t*)0x7fff001fed5d = 0xb5;
    *(uint8_t*)0x7fff001fed5c = 0x9b;
    *(uint8_t*)0x7fff001fed5b = 0x52;
    *(uint8_t*)0x7fff001fed5a = 0xd;
    *(uint8_t*)0x7fff001fed59 = 0xa5;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x14242a229: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t189;
    *(uint8_t*)0x7fff001fedee = t190;
    *(uint8_t*)0x7fff001feded = t191;
    *(uint8_t*)0x7fff001fedec = t192;
    *(uint8_t*)0x7fff001fedeb = t193;
    *(uint8_t*)0x7fff001fedea = t194;
    *(uint8_t*)0x7fff001fede9 = t195;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x14242a232: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t196;
    *(uint8_t*)0x7fff001fedfe = t197;
    *(uint8_t*)0x7fff001fedfd = t198;
    *(uint8_t*)0x7fff001fedfc = t199;
    *(uint8_t*)0x7fff001fedfb = t200;
    *(uint8_t*)0x7fff001fedfa = t201;
    *(uint8_t*)0x7fff001fedf9 = t202;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x14242a246: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2833;

    // 0x14242a26e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe47dd6a8146e13d5;

    // 0x14242a274: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2874;

    // 0x14242a287: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe47dd6a8146e13d6;

    // 0x14242a2b7: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2906;

    // 0x14242a2e8: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t203;
    *(uint8_t*)0x7fff001fed16 = t204;
    *(uint8_t*)0x7fff001fed15 = t205;
    *(uint8_t*)0x7fff001fed14 = t206;
    *(uint8_t*)0x7fff001fed13 = t207;
    *(uint8_t*)0x7fff001fed12 = t208;
    *(uint8_t*)0x7fff001fed11 = t209;
    *(uint64_t*)0x7fff001fed10 = v3002;

    // 0x14242a2f7: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t210;
    *(uint8_t*)0x7fff001fed0e = t211;
    *(uint8_t*)0x7fff001fed0d = t212;
    *(uint8_t*)0x7fff001fed0c = t213;
    *(uint8_t*)0x7fff001fed0b = t214;
    *(uint8_t*)0x7fff001fed0a = t215;
    *(uint8_t*)0x7fff001fed09 = t216;
    *(uint64_t*)0x7fff001fed08 = v3015;

    // 0x14242a306: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t217;
    *(uint8_t*)0x7fff001fedc6 = t218;
    *(uint8_t*)0x7fff001fedc5 = t219;
    *(uint8_t*)0x7fff001fedc4 = t220;
    *(uint8_t*)0x7fff001fedc3 = t221;
    *(uint8_t*)0x7fff001fedc2 = t222;
    *(uint8_t*)0x7fff001fedc1 = t223;
    *(uint64_t*)0x7fff001fedc0 = v3028;

    // 0x14242a312: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3041;

    // 0x14242a321: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t224;
    *(uint8_t*)0x7fff001fed66 = t225;
    *(uint8_t*)0x7fff001fed65 = t226;
    *(uint8_t*)0x7fff001fed64 = t227;
    *(uint8_t*)0x7fff001fed63 = t228;
    *(uint8_t*)0x7fff001fed62 = t229;
    *(uint8_t*)0x7fff001fed61 = t230;
    *(uint64_t*)0x7fff001fed60 = v3054;

    // 0x14242a330: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t231;
    *(uint8_t*)0x7fff001fecee = t232;
    *(uint8_t*)0x7fff001feced = t233;
    *(uint8_t*)0x7fff001fecec = t234;
    *(uint8_t*)0x7fff001feceb = t235;
    *(uint8_t*)0x7fff001fecea = t236;
    *(uint8_t*)0x7fff001fece9 = t237;
    *(uint64_t*)0x7fff001fece8 = v3067;

    // 0x14242a33f: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t238;
    *(uint8_t*)0x7fff001fed7e = t239;
    *(uint8_t*)0x7fff001fed7d = t240;
    *(uint8_t*)0x7fff001fed7c = t241;
    *(uint8_t*)0x7fff001fed7b = t242;
    *(uint8_t*)0x7fff001fed7a = t243;
    *(uint8_t*)0x7fff001fed79 = t244;
    *(uint64_t*)0x7fff001fed78 = v3080;

    // 0x14242a34e: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3093;

    // 0x14242a35d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t245;
    *(uint8_t*)0x7fff001fed6e = t246;
    *(uint8_t*)0x7fff001fed6d = t247;
    *(uint8_t*)0x7fff001fed6c = t248;
    *(uint8_t*)0x7fff001fed6b = t249;
    *(uint8_t*)0x7fff001fed6a = t250;
    *(uint8_t*)0x7fff001fed69 = t251;
    *(uint64_t*)0x7fff001fed68 = v3106;

    // 0x14242a36c: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t252;
    *(uint8_t*)0x7fff001fecf6 = t253;
    *(uint8_t*)0x7fff001fecf5 = t254;
    *(uint8_t*)0x7fff001fecf4 = t255;
    *(uint8_t*)0x7fff001fecf3 = t256;
    *(uint8_t*)0x7fff001fecf2 = t257;
    *(uint8_t*)0x7fff001fecf1 = t258;
    *(uint64_t*)0x7fff001fecf0 = v3119;

    // 0x14242a37d: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v2992;

    // 0x14242a38b: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2846;

    // 0x14242a3d8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3234;

    // 0x14242a452: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3378;

    // 0x14242a488: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3340;

    // 0x14242a4db: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3540;

    // 0x14242a4ea: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3572;

    // 0x14242a569: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3589;

    // 0x14242a58c: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3765;

    // 0x14242a596: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v3685;

    // 0x14242a5ee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1eb0e05403ad5042;

    // 0x14242a5fe: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3899;

    // 0x14242a711: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4221;

    // 0x14242a726: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4246;

    // 0x14242a76d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x21fd1f2fc6bb3e88;

    // 0x14242a7a5: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4398;

    // 0x14242a7ed: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4486;

    // 0x14242a814: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t259;
    *(uint8_t*)0x7fff001fed26 = t260;
    *(uint8_t*)0x7fff001fed25 = t261;
    *(uint8_t*)0x7fff001fed24 = t262;
    *(uint8_t*)0x7fff001fed23 = t263;
    *(uint8_t*)0x7fff001fed22 = t264;
    *(uint8_t*)0x7fff001fed21 = t265;
    *(uint64_t*)0x7fff001fed20 = v4534;

    // 0x14242a85f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t266;
    *(uint8_t*)0x7fff001fed36 = t267;
    *(uint8_t*)0x7fff001fed35 = t268;
    *(uint8_t*)0x7fff001fed34 = t269;
    *(uint8_t*)0x7fff001fed33 = t270;
    *(uint8_t*)0x7fff001fed32 = t271;
    *(uint8_t*)0x7fff001fed31 = t272;
    *(uint64_t*)0x7fff001fed30 = v4628;

    // 0x14242a8a8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t273;
    *(uint8_t*)0x7fff001fed3e = t274;
    *(uint8_t*)0x7fff001fed3d = t275;
    *(uint8_t*)0x7fff001fed3c = t276;
    *(uint8_t*)0x7fff001fed3b = t277;
    *(uint8_t*)0x7fff001fed3a = t278;
    *(uint8_t*)0x7fff001fed39 = t279;
    *(uint64_t*)0x7fff001fed38 = v4710;

    // 0x14242a8b7: and ecx, edx
    *(bytes<0>*)<sym> = t280;

    // 0x14242a8be: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4740;

    // 0x14242a91b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x6;
    *(uint8_t*)0x7fff001fed4e = 0x96;
    *(uint8_t*)0x7fff001fed4d = 0x46;
    *(uint8_t*)0x7fff001fed4c = 0xd9;
    *(uint8_t*)0x7fff001fed4b = 0xd1;
    *(uint8_t*)0x7fff001fed4a = 0x99;
    *(uint8_t*)0x7fff001fed49 = 0xbb;
    *(uint64_t*)0x7fff001fed48 = v4858;

    // 0x14242a925: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4877;

    // 0x14242a93b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242a942: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14242a94c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4935;

    // 0x14242a95f: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x14242a97b: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0xffffc063;

    // 0x14242a98a: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x1;

    // 0x14242a9a5: cmp bx, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x14242a9b0: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4959;

    // 0x14242a9d5: cmp r13d, 0x101
    *(bytes<0>*)<sym> = 0xffffffc0;

    // 0x14242a9ef: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x1d;

    // 0x14242a9f9: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xffffffc0;

    // 0x14242aa0c: cmp dx, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242aa1e: cmp si, bx
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x14242aa29: test eax, 0x3ffd
    *(bytes<0>*)<sym> = 0x3ffc;

    // 0x14242aa3a: cmp r13w, 3
    *(bytes<0>*)<sym> = 0xffff;

    // 0x14242aa5a: mov dword ptr [rbp - 0xa4], r9d
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14242aa71: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5417;

    // 0x14242aa80: cmp qword ptr [rbp - 0x40], 0
    *(bytes<0>*)<sym> = v3540;

    // 0x14242aa8f: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5453;

    // 0x14242aaaa: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x47;
    *(uint8_t*)0x7fff001feda6 = 0xda;
    *(uint8_t*)0x7fff001feda5 = 0xcd;
    *(uint8_t*)0x7fff001feda4 = 0xe4;
    *(uint8_t*)0x7fff001feda3 = 0x90;
    *(uint8_t*)0x7fff001feda2 = 0x8e;
    *(uint8_t*)0x7fff001feda1 = 0x2d;
    *(uint64_t*)0x7fff001feda0 = v5491;

    // 0x14242aab9: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5511;

    // 0x14242ab2f: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x16;
    *(uint8_t*)0x7fff001fedce = 0x13;
    *(uint8_t*)0x7fff001fedcd = 0x89;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0x84;
    *(uint8_t*)0x7fff001fedca = 0x86;
    *(uint8_t*)0x7fff001fedc9 = 0xac;
    *(uint64_t*)0x7fff001fedc8 = v5662;

    // 0x14242ab37: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5482;

    // 0x14242ab87: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xa8;
    *(uint8_t*)0x7fff001fede6 = 0x4d;
    *(uint8_t*)0x7fff001fede5 = 0x66;
    *(uint8_t*)0x7fff001fede4 = 0xd0;
    *(uint8_t*)0x7fff001fede3 = 0xb0;
    *(uint8_t*)0x7fff001fede2 = 0x54;
    *(uint8_t*)0x7fff001fede1 = 0xd;
    *(uint64_t*)0x7fff001fede0 = v5817;

    // 0x14242abb2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xc8;
    *(uint8_t*)0x7fff001fedee = 0xfa;
    *(uint8_t*)0x7fff001feded = 0xf2;
    *(uint8_t*)0x7fff001fedec = 0x4d;
    *(uint8_t*)0x7fff001fedeb = 0x9a;
    *(uint8_t*)0x7fff001fedea = 0xdf;
    *(uint8_t*)0x7fff001fede9 = 0xae;
    *(uint64_t*)0x7fff001fede8 = v5856;

    // 0x14242abc7: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x88;
    *(uint8_t*)0x7fff001fedf6 = 0x6c;
    *(uint8_t*)0x7fff001fedf5 = 0x32;
    *(uint8_t*)0x7fff001fedf4 = 0xfd;
    *(uint8_t*)0x7fff001fedf3 = 0xf0;
    *(uint8_t*)0x7fff001fedf2 = 0x4d;
    *(uint8_t*)0x7fff001fedf1 = 0x7f;
    *(uint64_t*)0x7fff001fedf0 = v5878;

    // 0x14242ad55: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6374;

    // 0x14242adb1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6516;

    // 0x14242adfd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6593;

    // 0x14242ae09: mov qword ptr [rdx], r15
    *(uint8_t*)0x7fff001fee47 = 0xa8;
    *(uint8_t*)0x7fff001fee46 = 0x4d;
    *(uint8_t*)0x7fff001fee45 = 0x66;
    *(uint8_t*)0x7fff001fee44 = 0xd0;
    *(uint8_t*)0x7fff001fee43 = 0xb0;
    *(uint8_t*)0x7fff001fee42 = 0x54;
    *(uint8_t*)0x7fff001fee41 = 0xd;
    *(uint64_t*)0x7fff001fee40 = v6608;

    // 0x14242ae0c: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t281;
    *(uint8_t*)0x7fff001fee4e = t282;
    *(uint8_t*)0x7fff001fee4d = t283;
    *(uint8_t*)0x7fff001fee4c = t284;
    *(uint8_t*)0x7fff001fee4b = t285;
    *(uint8_t*)0x7fff001fee4a = t286;
    *(uint8_t*)0x7fff001fee49 = t287;
    *(uint64_t*)0x7fff001fee48 = v6283;

    // 0x14242ae10: mov qword ptr [rdx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t288;
    *(uint8_t*)0x7fff001fee76 = t289;
    *(uint8_t*)0x7fff001fee75 = t290;
    *(uint8_t*)0x7fff001fee74 = t291;
    *(uint8_t*)0x7fff001fee73 = t292;
    *(uint8_t*)0x7fff001fee72 = t293;
    *(uint8_t*)0x7fff001fee71 = t294;
    *(uint64_t*)0x7fff001fee70 = v6538;

    // 0x14242ae1c: movzx ecx, cl
    *(bytes<0>*)<sym> = t295;
    *(bytes<0>*)<sym> = t296;

    // 0x14242ae7b: mov qword ptr [r8 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t297;
    *(uint8_t*)0x7fff001fee96 = t298;
    *(uint8_t*)0x7fff001fee95 = t299;
    *(uint8_t*)0x7fff001fee94 = t300;
    *(uint8_t*)0x7fff001fee93 = t301;
    *(uint8_t*)0x7fff001fee92 = t302;
    *(uint8_t*)0x7fff001fee91 = t303;
    *(uint64_t*)0x7fff001fee90 = v6760;

    // 0x14242ae97: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xf9;
    *(uint8_t*)0x7fff001fee16 = 0x27;
    *(uint8_t*)0x7fff001fee15 = 0x6a;
    *(uint8_t*)0x7fff001fee14 = 0xc;
    *(uint8_t*)0x7fff001fee13 = 0x13;
    *(uint8_t*)0x7fff001fee12 = 0xad;
    *(uint8_t*)0x7fff001fee11 = 0xba;
    *(uint64_t*)0x7fff001fee10 = v6790;

    // 0x14242af94: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1682d812;

    // 0x14242afee: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x140003dc3;

    // 0x14242b027: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t304;
    *(uint8_t*)0x7fff001feece = t305;
    *(uint8_t*)0x7fff001feecd = t306;
    *(uint8_t*)0x7fff001feecc = t307;
    *(uint8_t*)0x7fff001feecb = t308;
    *(uint8_t*)0x7fff001feeca = t309;
    *(uint8_t*)0x7fff001feec9 = t310;
    *(uint64_t*)0x7fff001feec8 = v7277;

    // 0x14242b052: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xffffffffffff0040;

    // 0x14242b05c: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xffe3;

    // 0x14242b0cd: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t311;
    *(uint8_t*)0x7fff001fef2e = t312;
    *(uint8_t*)0x7fff001fef2d = t313;
    *(uint8_t*)0x7fff001fef2c = t314;
    *(uint8_t*)0x7fff001fef2b = t315;
    *(uint8_t*)0x7fff001fef2a = t316;
    *(uint8_t*)0x7fff001fef29 = t317;
    *(uint64_t*)0x7fff001fef28 = v7527;

    // 0x14242b0ff: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x77;
    *(uint8_t*)0x7fff001fedc6 = 0x93;
    *(uint8_t*)0x7fff001fedc5 = 0xcd;
    *(uint8_t*)0x7fff001fedc4 = 0x2;
    *(uint8_t*)0x7fff001fedc3 = 0xf;
    *(uint8_t*)0x7fff001fedc2 = 0xb2;
    *(uint8_t*)0x7fff001fedc1 = 0x80;
    *(uint64_t*)0x7fff001fedc0 = v7577;

    // 0x14242b13b: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7649;

    // 0x14242b161: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7684;

    // 0x14242b1ae: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v7759;

    // 0x14242b1d0: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t318;
    *(uint8_t*)0x7fff001fef66 = t319;
    *(uint8_t*)0x7fff001fef65 = t320;
    *(uint8_t*)0x7fff001fef64 = t321;
    *(uint8_t*)0x7fff001fef63 = t322;
    *(uint8_t*)0x7fff001fef62 = t323;
    *(uint8_t*)0x7fff001fef61 = t324;
    *(uint64_t*)0x7fff001fef60 = v7805;

    // 0x14242b23f: mov qword ptr [rcx + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7958;

    // 0x14242b25c: mov qword ptr [rax + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t325;
    *(uint8_t*)0x7fff001fef96 = t326;
    *(uint8_t*)0x7fff001fef95 = t327;
    *(uint8_t*)0x7fff001fef94 = t328;
    *(uint8_t*)0x7fff001fef93 = t329;
    *(uint8_t*)0x7fff001fef92 = t330;
    *(uint8_t*)0x7fff001fef91 = t331;
    *(uint64_t*)0x7fff001fef90 = v8000;

    // 0x14242b2ab: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8075;

    // 0x14242b2e3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8128;

    // 0x14242b318: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t332;
    *(uint8_t*)0x7fff001fefb6 = t333;
    *(uint8_t*)0x7fff001fefb5 = t334;
    *(uint8_t*)0x7fff001fefb4 = t335;
    *(uint8_t*)0x7fff001fefb3 = t336;
    *(uint8_t*)0x7fff001fefb2 = t337;
    *(uint8_t*)0x7fff001fefb1 = t338;
    *(uint64_t*)0x7fff001fefb0 = v8228;

    // 0x14242b3c4: mov qword ptr [r8 + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = 0x87;
    *(uint8_t*)0x7fff001fefde = 0xd4;
    *(uint8_t*)0x7fff001fefdd = 0x43;
    *(uint8_t*)0x7fff001fefdc = 0x3;
    *(uint8_t*)0x7fff001fefdb = 0x2f;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xfc;
    *(uint64_t*)0x7fff001fefd8 = v8413;

    // 0x14242b3fd: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x44;
    *(uint8_t*)0x7fff001fefe1 = 0xe4;
    *(uint64_t*)0x7fff001fefe0 = v8470;

    // 0x140413d28: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint64_t*)0x7fff001fee38 = 0x140413d2d;

    // 0x140413d35: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint64_t*)0x7fff001feff8 = 0x140413d39;

    // 0x14008fcb2: push rsi
    *(uint8_t*)0x7fff001feff7 = t339;
    *(uint8_t*)0x7fff001feff6 = t340;
    *(uint8_t*)0x7fff001feff5 = t341;
    *(uint8_t*)0x7fff001feff4 = t342;
    *(uint8_t*)0x7fff001feff3 = t343;
    *(uint8_t*)0x7fff001feff2 = t344;
    *(uint8_t*)0x7fff001feff1 = t345;
    *(uint64_t*)0x7fff001feff0 = v8675;

    // 0x14008fcb3: push rbx
    *(uint8_t*)0x7fff001fefef = t346;
    *(uint8_t*)0x7fff001fefee = t347;
    *(uint8_t*)0x7fff001fefed = t348;
    *(uint8_t*)0x7fff001fefec = t349;
    *(uint8_t*)0x7fff001fefeb = t350;
    *(uint8_t*)0x7fff001fefea = t351;
    *(uint8_t*)0x7fff001fefe9 = t352;
    *(uint64_t*)0x7fff001fefe8 = v8705;

    // 0x14008fd29: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfd;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fd2b;

    // 0xdf282a8b7226f81c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0xdf282a8b7226f81e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0xdf282a8b7226f820: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0xdf282a8b7226f822: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xdf282a8b7226f824: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xdf282a8b7226f826: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xdf282a8b7226f828: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0xdf282a8b7226f82a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0xdf282a8b7226f82c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0xdf282a8b7226f82e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0xdf282a8b7226f830: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0xdf282a8b7226f832: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0xdf282a8b7226f834: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0xdf282a8b7226f836: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xdf282a8b7226f838: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xdf282a8b7226f83a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xdf282a8b7226f83c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0xdf282a8b7226f83e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0xdf282a8b7226f840: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0xdf282a8b7226f842: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xdf282a8b7226f844: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xdf282a8b7226f846: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xdf282a8b7226f848: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0xdf282a8b7226f84a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xdf282a8b7226f84c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xdf282a8b7226f84e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xdf282a8b7226f850: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xdf282a8b7226f852: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0xdf282a8b7226f854: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0xdf282a8b7226f856: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xdf282a8b7226f858: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xdf282a8b7226f85a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xdf282a8b7226f85c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xdf282a8b7226f85e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xdf282a8b7226f860: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xdf282a8b7226f862: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xdf282a8b7226f864: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xdf282a8b7226f866: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xdf282a8b7226f868: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xdf282a8b7226f86a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xdf282a8b7226f86c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xdf282a8b7226f86e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xdf282a8b7226f870: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;
```
