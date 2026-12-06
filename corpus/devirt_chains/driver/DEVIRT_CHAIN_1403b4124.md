# Devirtualized pseudocode — chain driver_1403b4124

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b4124` |
| seed | `0x30165be7ce103d7d` |
| insns_emulated | `3686` |
| expected_insns | `1178` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1122 |
| raw mem_writes | 6281 |
| stmts after lifting | 2669 |
| constant-only writes before fold | 1705 |
| constant-only writes after fold  | 1705 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 918 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.99 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258e6
```

## CSE common sub-expressions

```
    t1 = (v3097 - v3000)
    t2 = (v3101 - v3136)
    t3 = (v3151 + v3143)
    t4 = (v3136 + v3000)
    t5 = (v3165 + v3161)
    t6 = (v3091 + v3289)
    t7 = (v7112 - v7110)
    t8 = (v7149 + v7110)
    t9 = -(v7192)
   t10 = (v7192 + v7204)
   t11 = (v7208 - v7204)
   t12 = (v7204 + v7149)
   t13 = (v7240 - v7232)
   t14 = (v7216 + v7252)
   t15 = (v7242 - v7252)
   t16 = (v7297 - v7295)
   t17 = concat(extract<63:8>(v7114), 0xc8)
   t18 = concat(extract<63:8>(v7349), 0x1)
   t19 = concat(extract<63:8>(v7349), 0x0)
   t20 = (v7584 - v5518)
   t21 = (v7552 & v7598)
   t22 = (v7541 >> 0x27)
   t23 = zext<?>(v7632)
   t24 = zext<?>(v7648)
   t25 = zext<?>(v7672)
   t26 = (v7673 << 0x27)
   t27 = (v7706 - v7699)
   t28 = (v7699 - v7730)
   t29 = (v7730 + v7594)
   t30 = (v7732 - v7594)
   t31 = (v7586 - v7594)
   t32 = (v7740 + v7764)
   t33 = (v7756 - v7764)
   t34 = zext<?>(v7856)
   t35 = (v7879 - v7873)
   t36 = (v7897 + v7873)
   t37 = -(v7901)
   t38 = (v7919 + v7909)
   t39 = (v7942 - v7944)
   t40 = (v7954 + v7944)
   t41 = (v7979 - v7977)
   t42 = (v8034 + v7977)
   t43 = (v8071 - v8067)
   t44 = (v8091 + v8079)
   t45 = (v8114 - v8116)
   t46 = (v8126 + v8116)
   t47 = (v8157 + v8155)
   t48 = (v8159 - v8151)
   t49 = (v8189 + v8175)
   t50 = (v8442 - v8434)
   t51 = (v8432 - v8434)
   t52 = (v8462 - v8458)
   t53 = (v8434 + v8181)
   t54 = (v8482 + v8458)
   t55 = (v9017 * v9015)
   t56 = (v9023 >> 0x20)
   t57 = (v9032 >> 0x3c)
   t58 = (v9025 >> (zext<64>(extract<7:0>(v9034)) & 0x3f))
   t59 = (v9041 ^ v9019)
   t60 = (v9050 * v9015)
   t61 = (v9057 ^ v9011)
   t62 = (v9013 << 0x30)
   t63 = (v9068 | v8907)
   t64 = (v9082 * v9061)
   t65 = -(v9084)
   t66 = (v9100 * v9061)
   t67 = (v9106 ^ v9011)
   t68 = (v9108 ^ v9102)
   t69 = (v9122 * v9061)
   t70 = (v9128 - v9124)
   t71 = extract<63:56>(v2048)
   t72 = extract<55:48>(v2048)
   t73 = extract<47:40>(v2048)
   t74 = extract<39:32>(v2048)
   t75 = extract<31:24>(v2048)
   t76 = extract<23:16>(v2048)
   t77 = extract<15:8>(v2048)
   t78 = extract<63:56>(v2050)
   t79 = extract<55:48>(v2050)
   t80 = extract<47:40>(v2050)
   t81 = extract<39:32>(v2050)
   t82 = extract<31:24>(v2050)
   t83 = extract<23:16>(v2050)
   t84 = extract<15:8>(v2050)
   t85 = extract<63:56>(v2054)
   t86 = extract<55:48>(v2054)
   t87 = extract<47:40>(v2054)
   t88 = extract<39:32>(v2054)
   t89 = extract<31:24>(v2054)
   t90 = extract<23:16>(v2054)
   t91 = extract<15:8>(v2054)
   t92 = extract<63:56>(v2058)
   t93 = extract<55:48>(v2058)
   t94 = extract<47:40>(v2058)
   t95 = extract<39:32>(v2058)
   t96 = extract<31:24>(v2058)
   t97 = extract<23:16>(v2058)
   t98 = extract<15:8>(v2058)
   t99 = extract<63:56>(v2056)
  t100 = extract<55:48>(v2056)
  t101 = extract<47:40>(v2056)
  t102 = extract<39:32>(v2056)
  t103 = extract<31:24>(v2056)
  t104 = extract<23:16>(v2056)
  t105 = extract<15:8>(v2056)
  t106 = extract<63:56>(v2051)
  t107 = extract<55:48>(v2051)
  t108 = extract<47:40>(v2051)
  t109 = extract<39:32>(v2051)
  t110 = extract<31:24>(v2051)
  t111 = extract<23:16>(v2051)
  t112 = extract<15:8>(v2051)
  t113 = extract<63:56>(v2053)
  t114 = extract<55:48>(v2053)
  t115 = extract<47:40>(v2053)
  t116 = extract<39:32>(v2053)
  t117 = extract<31:24>(v2053)
  t118 = extract<23:16>(v2053)
  t119 = extract<15:8>(v2053)
  t120 = extract<63:56>(v2055)
  t121 = extract<55:48>(v2055)
  t122 = extract<47:40>(v2055)
  t123 = extract<39:32>(v2055)
  t124 = extract<31:24>(v2055)
  t125 = extract<23:16>(v2055)
  t126 = extract<15:8>(v2055)
  t127 = extract<63:56>(v2057)
  t128 = extract<55:48>(v2057)
  t129 = extract<47:40>(v2057)
  t130 = extract<39:32>(v2057)
  t131 = extract<31:24>(v2057)
  t132 = extract<23:16>(v2057)
  t133 = extract<15:8>(v2057)
  t134 = extract<63:56>(v2403)
  t135 = extract<55:48>(v2403)
  t136 = extract<47:40>(v2403)
  t137 = extract<39:32>(v2403)
  t138 = extract<31:24>(v2403)
  t139 = extract<23:16>(v2403)
  t140 = extract<15:8>(v2403)
  t141 = extract<63:56>(v2059)
  t142 = extract<55:48>(v2059)
  t143 = extract<47:40>(v2059)
  t144 = extract<39:32>(v2059)
  t145 = extract<31:24>(v2059)
  t146 = extract<23:16>(v2059)
  t147 = extract<15:8>(v2059)
  t148 = extract<63:56>(v2049)
  t149 = extract<55:48>(v2049)
  t150 = extract<47:40>(v2049)
  t151 = extract<39:32>(v2049)
  t152 = extract<31:24>(v2049)
  t153 = extract<23:16>(v2049)
  t154 = extract<15:8>(v2049)
  t155 = extract<63:56>(v2805)
  t156 = extract<55:48>(v2805)
  t157 = extract<47:40>(v2805)
  t158 = extract<39:32>(v2805)
  t159 = extract<31:24>(v2805)
  t160 = extract<23:16>(v2805)
  t161 = extract<15:8>(v2805)
  t162 = extract<63:56>(v2818)
  t163 = extract<55:48>(v2818)
  t164 = extract<47:40>(v2818)
  t165 = extract<39:32>(v2818)
  t166 = extract<31:24>(v2818)
  t167 = extract<23:16>(v2818)
  t168 = extract<15:8>(v2818)
  t169 = extract<63:56>(v2922)
  t170 = extract<55:48>(v2922)
  t171 = extract<47:40>(v2922)
  t172 = extract<39:32>(v2922)
  t173 = extract<31:24>(v2922)
  t174 = extract<23:16>(v2922)
  t175 = extract<15:8>(v2922)
  t176 = extract<63:56>(v2959)
  t177 = extract<55:48>(v2959)
  t178 = extract<47:40>(v2959)
  t179 = extract<39:32>(v2959)
  t180 = extract<31:24>(v2959)
  t181 = extract<23:16>(v2959)
  t182 = extract<15:8>(v2959)
  t183 = extract<63:56>(v2974)
  t184 = extract<55:48>(v2974)
  t185 = extract<47:40>(v2974)
  t186 = extract<39:32>(v2974)
  t187 = extract<31:24>(v2974)
  t188 = extract<23:16>(v2974)
  t189 = extract<15:8>(v2974)
  t190 = extract<63:56>(v3000)
  t191 = extract<55:48>(v3000)
  t192 = extract<47:40>(v3000)
  t193 = extract<39:32>(v3000)
  t194 = extract<31:24>(v3000)
  t195 = extract<23:16>(v3000)
  t196 = extract<15:8>(v3000)
  t197 = extract<63:56>(v3013)
  t198 = extract<55:48>(v3013)
  t199 = extract<47:40>(v3013)
  t200 = extract<39:32>(v3013)
  t201 = extract<31:24>(v3013)
  t202 = extract<23:16>(v3013)
  t203 = extract<15:8>(v3013)
  t204 = extract<63:56>(v3026)
  t205 = extract<55:48>(v3026)
  t206 = extract<47:40>(v3026)
  t207 = extract<39:32>(v3026)
  t208 = extract<31:24>(v3026)
  t209 = extract<23:16>(v3026)
  t210 = extract<15:8>(v3026)
  t211 = extract<63:56>(v3039)
  t212 = extract<55:48>(v3039)
  t213 = extract<47:40>(v3039)
  t214 = extract<39:32>(v3039)
  t215 = extract<31:24>(v3039)
  t216 = extract<23:16>(v3039)
  t217 = extract<15:8>(v3039)
  t218 = extract<63:56>(v3052)
  t219 = extract<55:48>(v3052)
  t220 = extract<47:40>(v3052)
  t221 = extract<39:32>(v3052)
  t222 = extract<31:24>(v3052)
  t223 = extract<23:16>(v3052)
  t224 = extract<15:8>(v3052)
  t225 = extract<63:56>(v3297)
  t226 = extract<55:48>(v3297)
  t227 = extract<47:40>(v3297)
  t228 = extract<39:32>(v3297)
  t229 = extract<31:24>(v3297)
  t230 = extract<23:16>(v3297)
  t231 = extract<15:8>(v3297)
  t232 = extract<63:56>(v7284)
  t233 = extract<55:48>(v7284)
  t234 = extract<47:40>(v7284)
  t235 = extract<39:32>(v7284)
  t236 = extract<31:24>(v7284)
  t237 = extract<23:16>(v7284)
  t238 = extract<15:8>(v7284)
  t239 = extract<63:56>(v7349)
  t240 = extract<55:48>(v7349)
  t241 = extract<47:40>(v7349)
  t242 = extract<39:32>(v7349)
  t243 = extract<31:24>(v7349)
  t244 = extract<23:16>(v7349)
  t245 = extract<15:8>(v7349)
  t246 = extract<31:0>(v7616)
  t247 = (extract<31:0>(v7616) + zext<?>(v7642))
  t248 = (v7648 - (v7632 + zext<?>(v7666)))
  t249 = extract<63:56>(v7576)
  t250 = extract<55:48>(v7576)
  t251 = extract<47:40>(v7576)
  t252 = extract<39:32>(v7576)
  t253 = extract<31:24>(v7576)
  t254 = extract<23:16>(v7576)
  t255 = extract<15:8>(v7576)
  t256 = extract<63:56>(v7788)
  t257 = extract<55:48>(v7788)
  t258 = extract<47:40>(v7788)
  t259 = extract<39:32>(v7788)
  t260 = extract<31:24>(v7788)
  t261 = extract<23:16>(v7788)
  t262 = extract<15:8>(v7788)
  t263 = extract<63:56>(v7728)
  t264 = extract<55:48>(v7728)
  t265 = extract<47:40>(v7728)
  t266 = extract<39:32>(v7728)
  t267 = extract<31:24>(v7728)
  t268 = extract<23:16>(v7728)
  t269 = extract<15:8>(v7728)
  t270 = (extract<31:0>(v7854) * 0x43684ec9)
  t271 = extract<63:56>(v7923)
  t272 = extract<55:48>(v7923)
  t273 = extract<47:40>(v7923)
  t274 = extract<39:32>(v7923)
  t275 = extract<31:24>(v7923)
  t276 = extract<23:16>(v7923)
  t277 = extract<15:8>(v7923)
  t278 = extract<63:56>(v7958)
  t279 = extract<55:48>(v7958)
  t280 = extract<47:40>(v7958)
  t281 = extract<39:32>(v7958)
  t282 = extract<31:24>(v7958)
  t283 = extract<23:16>(v7958)
  t284 = extract<15:8>(v7958)
  t285 = extract<63:56>(v8038)
  t286 = extract<55:48>(v8038)
  t287 = extract<47:40>(v8038)
  t288 = extract<39:32>(v8038)
  t289 = extract<31:24>(v8038)
  t290 = extract<23:16>(v8038)
  t291 = extract<15:8>(v8038)
  t292 = extract<63:56>(v8095)
  t293 = extract<55:48>(v8095)
  t294 = extract<47:40>(v8095)
  t295 = extract<39:32>(v8095)
  t296 = extract<31:24>(v8095)
  t297 = extract<23:16>(v8095)
  t298 = extract<15:8>(v8095)
  t299 = extract<63:56>(v8130)
  t300 = extract<55:48>(v8130)
  t301 = extract<47:40>(v8130)
  t302 = extract<39:32>(v8130)
  t303 = extract<31:24>(v8130)
  t304 = extract<23:16>(v8130)
  t305 = extract<15:8>(v8130)
  t306 = extract<63:56>(v8197)
  t307 = extract<55:48>(v8197)
  t308 = extract<47:40>(v8197)
  t309 = extract<39:32>(v8197)
  t310 = extract<31:24>(v8197)
  t311 = extract<23:16>(v8197)
  t312 = extract<15:8>(v8197)
  t313 = extract<63:56>(v8498)
  t314 = extract<55:48>(v8498)
  t315 = extract<47:40>(v8498)
  t316 = extract<39:32>(v8498)
  t317 = extract<31:24>(v8498)
  t318 = extract<23:16>(v8498)
  t319 = extract<15:8>(v8498)
  t320 = extract<63:56>(v8889)
  t321 = extract<55:48>(v8889)
  t322 = extract<47:40>(v8889)
  t323 = extract<39:32>(v8889)
  t324 = extract<31:24>(v8889)
  t325 = extract<23:16>(v8889)
  t326 = extract<15:8>(v8889)
  t327 = extract<63:56>(v8897)
  t328 = extract<55:48>(v8897)
  t329 = extract<47:40>(v8897)
  t330 = extract<39:32>(v8897)
  t331 = extract<31:24>(v8897)
  t332 = extract<23:16>(v8897)
  t333 = extract<15:8>(v8897)
  t334 = extract<63:56>(v8929)
  t335 = extract<55:48>(v8929)
  t336 = extract<47:40>(v8929)
  t337 = extract<39:32>(v8929)
  t338 = extract<31:24>(v8929)
  t339 = extract<23:16>(v8929)
  t340 = extract<15:8>(v8929)
  t341 = extract<63:56>(v8927)
  t342 = extract<55:48>(v8927)
  t343 = extract<47:40>(v8927)
  t344 = extract<39:32>(v8927)
  t345 = extract<31:24>(v8927)
  t346 = extract<23:16>(v8927)
  t347 = extract<15:8>(v8927)
  t348 = extract<7:0>(v9075)
  t349 = (0x2 * extract<7:0>(v9075))
  t350 = (0x3 * extract<7:0>(v9075))
  t351 = (0x4 * extract<7:0>(v9075))
  t352 = (0x5 * extract<7:0>(v9075))
  t353 = (0x6 * extract<7:0>(v9075))
  t354 = (0x7 * extract<7:0>(v9075))
  t355 = (0x8 * extract<7:0>(v9075))
  t356 = (0x9 * extract<7:0>(v9075))
  t357 = (0xa * extract<7:0>(v9075))
  t358 = (0xb * extract<7:0>(v9075))
  t359 = (0xc * extract<7:0>(v9075))
  t360 = (0xd * extract<7:0>(v9075))
  t361 = (0xe * extract<7:0>(v9075))
  t362 = (0xf * extract<7:0>(v9075))
  t363 = (0x10 * extract<7:0>(v9075))
  t364 = (0x11 * extract<7:0>(v9075))
  t365 = (0x12 * extract<7:0>(v9075))
  t366 = (0x13 * extract<7:0>(v9075))
  t367 = (0x14 * extract<7:0>(v9075))
  t368 = (0x15 * extract<7:0>(v9075))
  t369 = (0x16 * extract<7:0>(v9075))
  t370 = (0x17 * extract<7:0>(v9075))
  t371 = (0x18 * extract<7:0>(v9075))
  t372 = (0x19 * extract<7:0>(v9075))
  t373 = (0x1a * extract<7:0>(v9075))
  t374 = (0x1b * extract<7:0>(v9075))
  t375 = (0x1c * extract<7:0>(v9075))
  t376 = (0x1d * extract<7:0>(v9075))
  t377 = (0x1e * extract<7:0>(v9075))
  t378 = (0x1f * extract<7:0>(v9075))
  t379 = (0x20 * extract<7:0>(v9075))
  t380 = (0x21 * extract<7:0>(v9075))
  t381 = (0x22 * extract<7:0>(v9075))
  t382 = (0x23 * extract<7:0>(v9075))
  t383 = (0x24 * extract<7:0>(v9075))
  t384 = (0x25 * extract<7:0>(v9075))
  t385 = (0x26 * extract<7:0>(v9075))
  t386 = (0x27 * extract<7:0>(v9075))
  t387 = (0x28 * extract<7:0>(v9075))
  t388 = (0x29 * extract<7:0>(v9075))
  t389 = (0x2a * extract<7:0>(v9075))
  t390 = (0x2b * extract<7:0>(v9075))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142047e6d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bf7f04: mov rbp, rsp
    rbp = v2770;

    // 0x141bf7f0e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141bf7f19: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141bf7f22: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141bf7f34: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141bf7f3c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141bf7f7c: mov rcx, rdx
    rcx = v2890;

    // 0x141bf7f7f: mov r11, rdx
    r11 = v2890;

    // 0x141bf7f95: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141bf7fa1: imul rdx, rdi
    rdx = v2914;

    // 0x141bf7fa5: mov r10, rdi
    r10 = v2888;

    // 0x141bf7fab: mov rdi, rsi
    rdi = v2844;

    // 0x141bf7fb1: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141bf7fc0: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141bf7fc8: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141bf7fd7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141bf7fe3: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141bf7ff2: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141bf8001: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141bf8010: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141bf801f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141bf804c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141bf8063: mov rax, r11
    rax = v2894;

    // 0x141bf8066: mov r14, r11
    r14 = v2894;

    // 0x141bf8069: sub rax, r8
    rax = t1;

    // 0x141bf806c: mov rcx, r10
    rcx = v2939;

    // 0x141bf806f: imul rcx, rax
    rcx = v3101;

    // 0x141bf8086: sub rax, rcx
    rax = t2;

    // 0x141bf8093: add rdx, rax
    rdx = t3;

    // 0x141bf8096: imul rdx, r10
    rdx = v3153;

    // 0x141bf809a: add rcx, r8
    rcx = t4;

    // 0x141bf809d: add rcx, rdx
    rcx = t5;

    // 0x141bf80c4: mov rax, r9
    rax = v2972;

    // 0x141bf811c: add rsi, rdx
    rsi = t6;

    // 0x141bf8126: mov r11, rdx
    r11 = v3289;

    // 0x141bf8130: imul rcx, r10
    rcx = v3251;

    // 0x141bf8134: mov r13, r10
    r13 = v2939;

    // 0x141bf8151: mov r8, rsi
    r8 = v3363;

    // 0x141bf8154: mov r10, r14
    r10 = v3099;

    // 0x141bf8157: mov rdx, r14
    rdx = v3099;

    // 0x141bf8176: imul rsi, r8
    rsi = v3397;

    // 0x141bf817a: mov r14, r8
    r14 = v3365;

    // 0x141bf818a: mov r8, r15
    r8 = v2846;

    // 0x141bf81c7: imul rsi, r13
    rsi = v3484;

    // 0x141bf81f3: mov rcx, r9
    rcx = v2972;

    // 0x141bf81fe: mov rsi, rax
    rsi = v3552;

    // 0x141bf8218: mov r13, r9
    r13 = v2972;

    // 0x141bf8222: mov r15, rbx
    r15 = v3581;

    // 0x141bf822f: imul rdi, r9
    rdi = v3566;

    // 0x141bf8243: mov rdx, qword ptr [rsi + rdx]
    rdx = v3514;

    // 0x141bf825b: mov rsi, rax
    rsi = v3552;

    // 0x141bf826e: imul rdi, r9
    rdi = v3667;

    // 0x141bf8282: mov rdx, qword ptr [rsi + rdx]
    rdx = v3514;

    // 0x141bf829a: mov rsi, rax
    rsi = v3552;

    // 0x141bf82ad: imul rdi, r9
    rdi = v3731;

    // 0x141bf82c4: mov rsi, rax
    rsi = v3552;

    // 0x141bf82d7: imul rdi, r9
    rdi = v3780;

    // 0x141bf82ef: mov rdi, qword ptr [rsi + rdx]
    rdi = v3514;

    // 0x141bf8300: mov rdx, rax
    rdx = v3552;

    // 0x141bf8313: imul rsi, r9
    rsi = v3844;

    // 0x141bf832e: mov rdx, rax
    rdx = v3552;

    // 0x141bf8341: imul rsi, r9
    rsi = v3904;

    // 0x141bf836c: imul rdx, r9
    rdx = v3962;

    // 0x141bf83ac: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2949;

    // 0x141bf83d9: imul rcx, r11
    rcx = v4071;

    // 0x141bf83fe: mov rax, r15
    rax = v3598;

    // 0x141bf8407: imul rcx, qword ptr [rbp - 0x90]
    rcx = v4158;

    // 0x141bf840f: mov rax, r13
    rax = v3585;

    // 0x141bf8455: imul rsi, r14
    rsi = v4207;

    // 0x141bf8470: mov rbx, rcx
    rbx = v4300;

    // 0x141bf84a4: imul rdx, r14
    rdx = v4340;

    // 0x141bf84bf: mov rsi, rax
    rsi = v4398;

    // 0x141bf84c7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2987;

    // 0x141bf84cb: mov r10, rdx
    r10 = v4410;

    // 0x141bf84df: mov rax, r13
    rax = v4435;

    // 0x141bf84ed: mov r9, rdi
    r9 = v4448;

    // 0x141bf84ff: add r9, rcx
    r9 = v4461;

    // 0x141bf8509: mov r12, r9
    r12 = v4476;

    // 0x141bf850c: add r9, rax
    r9 = v4441;

    // 0x141bf8516: imul rbx, r11
    rbx = v4308;

    // 0x141bf851e: imul rsi, r11
    rsi = v4406;

    // 0x141bf8561: mov rcx, rsi
    rcx = v4555;

    // 0x141bf85de: mov rax, qword ptr [rbp - 0x70]
    rax = v2987;

    // 0x141bf85f1: mov rdx, rsi
    rdx = v4555;

    // 0x141bf8668: mov r14, qword ptr [rbp - 0x68]
    r14 = v3437;

    // 0x141bf8679: mov r10, rcx
    r10 = v5050;

    // 0x141bf869a: mov rax, qword ptr [rbp - 0x70]
    rax = v2987;

    // 0x141bf869e: mov rsi, rax
    rsi = v5109;

    // 0x141bf86a1: xor rsi, rdx
    rsi = v5107;

    // 0x141bf86a8: mov rcx, rsi
    rcx = v5120;

    // 0x141bf86af: mov r9, rsi
    r9 = v5120;

    // 0x141bf86c3: mov r8, rax
    r8 = v5109;

    // 0x141bf86c6: mov rbx, rax
    rbx = v5109;

    // 0x141bf86c9: xor r8, rdi
    r8 = v5149;

    // 0x141bf86d0: mov rcx, r8
    rcx = v5162;

    // 0x141bf86d7: mov rax, r8
    rax = v5162;

    // 0x141bf86f9: mov rsi, rbx
    rsi = v5153;

    // 0x141bf86fc: xor rsi, rdx
    rsi = v5213;

    // 0x141bf8703: mov rcx, rsi
    rcx = v5224;

    // 0x141bf870a: mov rdi, rsi
    rdi = v5224;

    // 0x141bf871b: imul r11, qword ptr [rbp - 0x88]
    r11 = v5099;

    // 0x141bf8759: mov r8, rdx
    r8 = v5339;

    // 0x141bf876d: mov r9, rbx
    r9 = v5153;

    // 0x141bf8770: mov rsi, rbx
    rsi = v5153;

    // 0x141bf8773: xor rsi, rdx
    rsi = v5354;

    // 0x141bf877a: mov rcx, rsi
    rcx = v5367;

    // 0x141bf8781: mov rdi, rsi
    rdi = v5367;

    // 0x141bf87b2: mov rsi, r9
    rsi = v5356;

    // 0x141bf87b5: xor rsi, rdx
    rsi = v5430;

    // 0x141bf87bc: mov rcx, rsi
    rcx = v5441;

    // 0x141bf87c3: mov rdi, rsi
    rdi = v5441;

    // 0x141bf87f5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3800;

    // 0x141bf87f9: mov rax, qword ptr [rax + rsi]
    rax = v3514;

    // 0x141bf880b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3864;

    // 0x141bf880f: mov rax, qword ptr [rax + rsi]
    rax = v3514;

    // 0x141bf8824: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3924;

    // 0x141bf8828: mov rax, qword ptr [rax + rsi]
    rax = v3514;

    // 0x141bf883d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4110;

    // 0x141bf885a: mov r8, r13
    r8 = v5569;

    // 0x141bf885d: xor r8, rax
    r8 = v5582;

    // 0x141bf8864: mov rcx, r8
    rcx = v5593;

    // 0x141bf886b: mov rsi, r8
    rsi = v5593;

    // 0x141bf8872: shr rsi, cl
    rsi = v5608;

    // 0x141bf8886: mov r9, r13
    r9 = v5569;

    // 0x141bf8889: xor r9, r8
    r9 = v5633;

    // 0x141bf8890: mov rcx, r9
    rcx = v5644;

    // 0x141bf8897: mov rax, r9
    rax = v5644;

    // 0x141bf88b8: mov r10, rcx
    r10 = v5693;

    // 0x141bf88cc: mov r8, r13
    r8 = v5569;

    // 0x141bf88cf: xor r8, rsi
    r8 = v5713;

    // 0x141bf88d6: mov rcx, r8
    rcx = v5724;

    // 0x141bf88dd: mov r9, r8
    r9 = v5724;

    // 0x141bf8915: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2939;

    // 0x141bf892c: sub rdx, r11
    rdx = v5837;

    // 0x141bf892f: imul rdx, rcx
    rdx = v5839;

    // 0x141bf8933: mov rcx, r10
    rcx = v5700;

    // 0x141bf8946: mov r8, r13
    r8 = v5569;

    // 0x141bf8949: xor r8, rsi
    r8 = v5862;

    // 0x141bf8950: mov rcx, r8
    rcx = v5873;

    // 0x141bf8957: mov r10, r8
    r10 = v5873;

    // 0x141bf8961: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4271;

    // 0x141bf8965: mov r9, qword ptr [rbp - 0x50]
    r9 = v4516;

    // 0x141bf899c: mov rbx, rsi
    rbx = v5959;

    // 0x141bf89ad: mov r8, r13
    r8 = v5569;

    // 0x141bf89b0: xor r8, rsi
    r8 = v5979;

    // 0x141bf89b7: mov rcx, r8
    rcx = v5990;

    // 0x141bf89be: mov rdi, r8
    rdi = v5990;

    // 0x141bf89d9: add rdx, r11
    rdx = v5847;

    // 0x141bf89dc: mov rax, rdi
    rax = v6030;

    // 0x141bf89f9: mov r10, r12
    r10 = v5906;

    // 0x141bf89fc: xor r10, rax
    r10 = v6076;

    // 0x141bf8a03: mov rcx, r10
    rcx = v6087;

    // 0x141bf8a0a: mov rsi, r10
    rsi = v6087;

    // 0x141bf8a18: add r8, rdx
    r8 = v6048;

    // 0x141bf8a2c: mov r10, r12
    r10 = v5906;

    // 0x141bf8a2f: xor r10, rdx
    r10 = v6139;

    // 0x141bf8a36: mov rcx, r10
    rcx = v6150;

    // 0x141bf8a3d: mov rax, r10
    rax = v6150;

    // 0x141bf8a5b: mov r10, r12
    r10 = v5906;

    // 0x141bf8a5e: xor r10, rdx
    r10 = v6197;

    // 0x141bf8a65: mov rcx, r10
    rcx = v6208;

    // 0x141bf8a6c: mov r11, r10
    r11 = v6208;

    // 0x141bf8a9a: mov rsi, r14
    rsi = v5059;

    // 0x141bf8aa7: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3425;

    // 0x141bf8ac5: imul r10, rsi
    r10 = v6301;

    // 0x141bf8ac9: mov r14, r10
    r14 = v6322;

    // 0x141bf8adc: mov r10, r12
    r10 = v5906;

    // 0x141bf8adf: xor r10, rsi
    r10 = v6337;

    // 0x141bf8ae6: mov rcx, r10
    rcx = v6348;

    // 0x141bf8aed: mov rbx, r10
    rbx = v6348;

    // 0x141bf8b1f: mov r11, rsi
    r11 = v6418;

    // 0x141bf8b33: mov rsi, r12
    rsi = v5906;

    // 0x141bf8b36: xor rsi, rdx
    rsi = v6438;

    // 0x141bf8b3d: mov rcx, rsi
    rcx = v6449;

    // 0x141bf8b44: mov rdi, rsi
    rdi = v6449;

    // 0x141bf8b5f: mov rax, rdi
    rax = v6489;

    // 0x141bf8b8d: mov rax, r12
    rax = v5906;

    // 0x141bf8b90: xor rax, rdi
    rax = v6557;

    // 0x141bf8b97: mov rcx, rax
    rcx = v6568;

    // 0x141bf8b9e: mov rdx, rax
    rdx = v6568;

    // 0x141bf8bb5: mov rbx, r12
    rbx = v5906;

    // 0x141bf8bb8: xor r12, r10
    r12 = v6604;

    // 0x141bf8bbf: mov rcx, r12
    rcx = v6615;

    // 0x141bf8bc6: mov rsi, r12
    rsi = v6615;

    // 0x141bf8bdf: mov rax, qword ptr [rbp - 0x68]
    rax = v3437;

    // 0x141bf8be5: mov r9, qword ptr [rbp - 0x88]
    r9 = v4024;

    // 0x141bf8bef: lea rdi, [r14 + r15]
    rdi = v6326;

    // 0x141bf8c0a: imul r10, rax
    r10 = v6688;

    // 0x141bf8c30: mov rax, rbx
    rax = v6606;

    // 0x141bf8c33: xor rax, rdx
    rax = v6736;

    // 0x141bf8c3a: mov rcx, rax
    rcx = v6747;

    // 0x141bf8c41: mov r12, rax
    r12 = v6747;

    // 0x141bf8c48: shr r12, cl
    r12 = v6762;

    // 0x141bf8c79: mov r12, rbx
    r12 = v6606;

    // 0x141bf8c80: xor r12, r8
    r12 = v6822;

    // 0x141bf8c87: mov rcx, r12
    rcx = v6844;

    // 0x141bf8c8e: mov rdx, r12
    rdx = v6844;

    // 0x141bf8ccd: mov rdx, rbx
    rdx = v6606;

    // 0x141bf8cd0: xor rdx, r8
    rdx = v6933;

    // 0x141bf8cd7: mov rcx, rdx
    rcx = v6944;

    // 0x141bf8cde: mov rax, rdx
    rax = v6944;

    // 0x141bf8ce8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4369;

    // 0x141bf8cec: mov r12, qword ptr [rbp - 0x30]
    r12 = v4531;

    // 0x141bf8cf0: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5268;

    // 0x141bf8d13: sub rax, r15
    rax = v7016;

    // 0x141bf8d48: mov r15, rdx
    r15 = v7078;

    // 0x141bf8d4b: add rax, rcx
    rax = v7068;

    // 0x141bf8d52: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2831;

    // 0x141bf8d56: mov r8, qword ptr [rbp - 0x28]
    r8 = v2805;

    // 0x141bf8d5a: sub r8, rdi
    r8 = t7;

    // 0x141bf8d5d: mov rax, qword ptr [rbp - 0x50]
    rax = v5959;

    // 0x141bf8d61: or rax, qword ptr [rbp - 0x10]
    rax = v5819;

    // 0x141bf8d69: or rax, qword ptr [rbp - 0x60]
    rax = v7124;

    // 0x141bf8d6d: imul rax, r8
    rax = v7114;

    // 0x141bf8d71: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3437;

    // 0x141bf8d7b: mov rdx, r13
    rdx = v5569;

    // 0x141bf8d81: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6418;

    // 0x141bf8d88: mov r14, r9
    r14 = v7179;

    // 0x141bf8d8b: mov r11, qword ptr [rbp - 0x18]
    r11 = v6309;

    // 0x141bf8d8f: or r14, r11
    r14 = v7183;

    // 0x141bf8d92: lea rcx, [rax + rdi]
    rcx = t8;

    // 0x141bf8d96: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6606;

    // 0x141bf8d9a: sub rsi, rcx
    rsi = t9;

    // 0x141bf8d9d: imul rsi, r14
    rsi = v7196;

    // 0x141bf8da1: sub rdx, rcx
    rdx = t9;

    // 0x141bf8da4: add rcx, rsi
    rcx = t10;

    // 0x141bf8da7: sub rdx, rsi
    rdx = t11;

    // 0x141bf8daa: add rsi, rax
    rsi = t12;

    // 0x141bf8dad: mov rax, r8
    rax = v7114;

    // 0x141bf8db0: sub rax, rsi
    rax = t13;

    // 0x141bf8db3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6696;

    // 0x141bf8db7: imul rdx, rsi
    rdx = v7224;

    // 0x141bf8dbb: add rcx, rdx
    rcx = t14;

    // 0x141bf8dbe: sub rax, rdx
    rax = t15;

    // 0x141bf8dc5: add rax, rcx
    rax = v7256;

    // 0x141bf8dc8: mov rcx, rax
    rcx = v7276;

    // 0x141bf8dcb: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5935;

    // 0x141bf8dd9: mov rax, qword ptr [rbp - 0xc0]
    rax = v3039;

    // 0x141bf8de0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2818;

    // 0x141bf8de4: sub rdx, rax
    rdx = t16;

    // 0x141bf8dea: mov r8b, byte ptr [rbp - 2]
    r8 = t17;

    // 0x141bf8dfd: or r10, r15
    r10 = v7089;

    // 0x141bf8e04: add rdx, rax
    rdx = v7295;

    // 0x141bf8e07: mov rax, rdi
    rax = v7110;

    // 0x141bf8e0a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5535;

    // 0x141bf8e14: mov rbx, r15
    rbx = v7089;

    // 0x141bf8e17: or rbx, rsi
    rbx = v7250;

    // 0x141bf8e1e: or rbx, r9
    rbx = v7371;

    // 0x141bf8e25: mov rsi, rbx
    rsi = v7389;

    // 0x141bf8e2b: mov r9, rsi
    r9 = v7409;

    // 0x141bf8e35: or r8b, bl
    r8 = t17;

    // 0x141bf8e3f: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x141bf8e46: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7091;

    // 0x141bf8e58: setne dl
    rdx = t18;

    // 0x141bf8e5b: or dl, bl
    rdx = t18;

    // 0x141bf8e5d: and dl, r8b
    rdx = t19;

    // 0x141bf8e63: mov r11, r9
    r11 = v7416;

    // 0x141bf8e66: or r11, rdx
    r11 = v7500;

    // 0x141bf8e69: imul rax, r11
    rax = v7361;

    // 0x141bf8e75: or r14, rdx
    r14 = v7185;

    // 0x141bf8e78: mov rdx, r13
    rdx = v5569;

    // 0x141bf8e7b: mov r9, qword ptr [rbp - 0x170]
    r9 = v2959;

    // 0x141bf8e82: or rdx, r9
    rdx = v7541;

    // 0x141bf8e85: lea r8, [r9 + r13]
    r8 = v7541;

    // 0x141bf8e89: mov rdi, r8
    rdi = v7550;

    // 0x141bf8e8f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v2922;

    // 0x141bf8e96: sub rsi, r13
    rsi = v7562;

    // 0x141bf8e99: imul rsi, r11
    rsi = v7564;

    // 0x141bf8e9d: add rsi, r13
    rsi = v7572;

    // 0x141bf8ea0: mov rdx, r9
    rdx = v7541;

    // 0x141bf8ea3: sub rdx, qword ptr [rbp - 0x58]
    rdx = t20;

    // 0x141bf8ea7: imul r14, rdx
    r14 = v7586;

    // 0x141bf8eb5: mov rbx, r13
    rbx = v5569;

    // 0x141bf8ebb: and rdi, rcx
    rdi = t21;

    // 0x141bf8ebe: shr r9, 0x27
    r9 = t22;

    // 0x141bf8ec9: or eax, r9d
    rax = t23;

    // 0x141bf8ecf: adc r13d, r9d
    r13 = t24;

    // 0x141bf8ed8: sbb r13d, eax
    r13 = t25;

    // 0x141bf8ee0: shl r13, 0x27
    r13 = t26;

    // 0x141bf8ee4: or r13, r8
    r13 = v7692;

    // 0x141bf8ee7: mov rax, qword ptr [rbp - 0x180]
    rax = v2974;

    // 0x141bf8eee: sub rax, r13
    rax = t27;

    // 0x141bf8ef5: add rax, r13
    rax = v7699;

    // 0x141bf8ef8: mov rcx, rax
    rcx = v7720;

    // 0x141bf8efb: mov rax, qword ptr [rbp - 0x58]
    rax = v5518;

    // 0x141bf8eff: sub r13, rax
    r13 = t28;

    // 0x141bf8f02: add rax, r14
    rax = t29;

    // 0x141bf8f05: sub r13, r14
    r13 = t30;

    // 0x141bf8f08: sub rdx, r14
    rdx = t31;

    // 0x141bf8f0b: imul r13, qword ptr [rbp - 0x20]
    r13 = v7748;

    // 0x141bf8f10: add rax, r13
    rax = t32;

    // 0x141bf8f13: sub rdx, r13
    rdx = t33;

    // 0x141bf8f1b: add rdx, rax
    rdx = v7768;

    // 0x141bf8f3b: imul rax, r11
    rax = v7816;

    // 0x141bf8f56: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3026;

    // 0x141bf8f5d: imul eax, edx, 0x43684ec9
    rax = t34;

    // 0x141bf8f63: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2987;

    // 0x141bf8f67: sub rax, rdi
    rax = v7857;

    // 0x141bf8f6a: mov r8, qword ptr [rbp - 0x28]
    r8 = v7124;

    // 0x141bf8f6e: imul rax, r8
    rax = v7863;

    // 0x141bf8f72: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5050;

    // 0x141bf8f79: sub rcx, rdi
    rcx = v7877;

    // 0x141bf8f7c: sub rcx, rax
    rcx = t35;

    // 0x141bf8f7f: mov r9, qword ptr [rbp - 0x18]
    r9 = v6309;

    // 0x141bf8f83: imul rcx, r9
    rcx = v7887;

    // 0x141bf8f87: add rcx, rax
    rcx = t36;

    // 0x141bf8f8a: lea rax, [rcx + rdi]
    rax = v7901;

    // 0x141bf8f8e: neg rcx
    rcx = t37;

    // 0x141bf8f91: imul rcx, qword ptr [rbp - 0x78]
    rcx = v7911;

    // 0x141bf8f96: add rcx, rax
    rcx = t38;

    // 0x141bf8fa1: mov rax, qword ptr [rbp - 0x188]
    rax = v3000;

    // 0x141bf8fa8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5552;

    // 0x141bf8faf: sub rax, rcx
    rax = t39;

    // 0x141bf8fb2: imul rax, r11
    rax = v7946;

    // 0x141bf8fb6: add rax, rcx
    rax = t40;

    // 0x141bf8fc1: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3052;

    // 0x141bf8fc8: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3013;

    // 0x141bf8fcf: sub rsi, rcx
    rsi = t41;

    // 0x141bf8fd2: mov rax, qword ptr [rbp - 0x10]
    rax = v5819;

    // 0x141bf8fd6: or rax, r9
    rax = v7989;

    // 0x141bf8fdd: mov r14, qword ptr [rbp - 0x50]
    r14 = v5959;

    // 0x141bf8fe1: or rax, r14
    rax = v7991;

    // 0x141bf8fe4: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6418;

    // 0x141bf8feb: or rax, r13
    rax = v8011;

    // 0x141bf8ff2: imul rax, rsi
    rax = v7981;

    // 0x141bf8ff6: add rax, rcx
    rax = t42;

    // 0x141bf9001: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3697;

    // 0x141bf9008: sub rsi, rdi
    rsi = v8057;

    // 0x141bf900b: imul rsi, r8
    rsi = v8059;

    // 0x141bf900f: sub rdx, rdi
    rdx = v7854;

    // 0x141bf9012: lea rax, [rsi + rdi]
    rax = v8067;

    // 0x141bf9016: sub rdx, rsi
    rdx = t43;

    // 0x141bf9019: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7409;

    // 0x141bf901d: imul rdx, rsi
    rdx = v8081;

    // 0x141bf9021: add rdx, rax
    rdx = t44;

    // 0x141bf902c: mov rax, qword ptr [rbp - 0xc0]
    rax = v3039;

    // 0x141bf9033: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3633;

    // 0x141bf903a: sub rax, rdx
    rax = t45;

    // 0x141bf903d: imul rax, r11
    rax = v8118;

    // 0x141bf9041: add rax, rdx
    rax = t46;

    // 0x141bf904c: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3974;

    // 0x141bf9053: imul rdx, r8
    rdx = v8149;

    // 0x141bf9057: mov r11, qword ptr [rbp - 0x158]
    r11 = v3289;

    // 0x141bf905e: mov rax, rcx
    rax = v7977;

    // 0x141bf9061: add rax, r11
    rax = t47;

    // 0x141bf9064: sub rax, rdx
    rax = t48;

    // 0x141bf9067: imul rax, rsi
    rax = v8167;

    // 0x141bf907f: add rdx, rax
    rdx = t49;

    // 0x141bf9094: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v3078;

    // 0x141bf909b: sub r9, rsi
    r9 = v8220;

    // 0x141bf90a3: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3065;

    // 0x141bf90aa: sbb r8, rdi
    r8 = v8232;

    // 0x141bf90ad: mov rax, qword ptr [rbp - 0x90]
    rax = v2939;

    // 0x141bf90b4: mov r10, qword ptr [rbp - 0x88]
    r10 = v4024;

    // 0x141bf90c4: mov rdx, rax
    rdx = v8253;

    // 0x141bf90d3: mov rbx, qword ptr [rbp - 0x128]
    rbx = v5339;

    // 0x141bf90df: mov r15, qword ptr [rbp - 0x68]
    r15 = v3437;

    // 0x141bf90e8: mov rdx, rbx
    rdx = v8293;

    // 0x141bf9102: mov rax, rdx
    rax = v8300;

    // 0x141bf9114: add rdx, r8
    rdx = v8352;

    // 0x141bf9117: add rax, rsi
    rax = v8218;

    // 0x141bf912d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5793;

    // 0x141bf9131: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7991;

    // 0x141bf9135: or rsi, rdi
    rsi = v8409;

    // 0x141bf9138: or rsi, r14
    rsi = v8411;

    // 0x141bf913b: or rsi, r13
    rsi = v8418;

    // 0x141bf913e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3297;

    // 0x141bf9145: imul rsi, rax
    rsi = v8432;

    // 0x141bf9149: mov rdx, r11
    rdx = v8155;

    // 0x141bf914c: mov r9, qword ptr [rbp - 0x48]
    r9 = v6606;

    // 0x141bf9150: add rdx, r9
    rdx = v8438;

    // 0x141bf9153: sub rdx, rsi
    rdx = t50;

    // 0x141bf9156: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8450;

    // 0x141bf915b: sub rax, rsi
    rax = t51;

    // 0x141bf915e: sub rax, rdx
    rax = t52;

    // 0x141bf9166: add rsi, rcx
    rsi = t53;

    // 0x141bf9169: add rsi, rdx
    rsi = t54;

    // 0x141bf916c: add rsi, rax
    rsi = v8490;

    // 0x141bf9177: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2792;

    // 0x141bf917e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5287;

    // 0x141bf9199: mov r9, qword ptr [rbp - 0x108]
    r9 = v6489;

    // 0x141bf91a3: mov r11, qword ptr [rbp - 0x28]
    r11 = v7124;

    // 0x141bf91a7: imul rcx, r11
    rcx = v8533;

    // 0x141bf91cf: add rax, rdx
    rax = v8593;

    // 0x141bf9211: mov rdx, rsi
    rdx = v8517;

    // 0x141bf9214: mov r9, qword ptr [rbp - 0x98]
    r9 = v2949;

    // 0x141bf922b: add rcx, rax
    rcx = v8674;

    // 0x141bf925c: add rcx, rdx
    rcx = v8713;

    // 0x141bf925f: imul rcx, r11
    rcx = v8715;

    // 0x141bf9273: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8737;

    // 0x141bf928c: sub rdx, rdi
    rdx = v8749;

    // 0x141bf929c: imul r8, qword ptr [rbp - 0x38]
    r8 = v8781;

    // 0x141bf92a1: add rax, r9
    rax = v8662;

    // 0x141bf92aa: add rax, rdi
    rax = v8809;

    // 0x141bf92c8: pop rbp
    rbp = v2057;

    // 0x140434942: mov rsp, r12
    rsp = v7445;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7284;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7349;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7513;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7576;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7788;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7728;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7923;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7958;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8038;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8095;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8130;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8197;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8498;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8883;

    // 0x14014ff7b: mov rax, rcx
    rax = v8877;

    // 0x14014ff88: mov r10, rsi
    r10 = v9011;

    // 0x14014ff8b: imul r10, r8
    r10 = t55;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9019;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t56;

    // 0x14014ff96: mov rcx, r10
    rcx = v9019;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t57;

    // 0x14014ff9d: shr rbx, cl
    rbx = t58;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8933;

    // 0x14014ffa3: xor rbx, r10
    rbx = t59;

    // 0x14014ffa6: imul rbx, r8
    rbx = t60;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t61;

    // 0x14014ffad: shl rax, 0x30
    rax = t62;

    // 0x14014ffb1: or rax, r9
    rax = t63;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t64;

    // 0x14014ffc9: neg rcx
    rcx = t65;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t66;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t67;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t68;

    // 0x14014fff8: imul rdx, rbx
    rdx = t69;

    // 0x140150003: sub r9, rdx
    r9 = t70;

    // 0x140150006: mov rdx, rax
    rdx = v9075;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t71;
    *(uint8_t*)0x7fff001fee4e = t72;
    *(uint8_t*)0x7fff001fee4d = t73;
    *(uint8_t*)0x7fff001fee4c = t74;
    *(uint8_t*)0x7fff001fee4b = t75;
    *(uint8_t*)0x7fff001fee4a = t76;
    *(uint8_t*)0x7fff001fee49 = t77;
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
    *(uint8_t*)0x7fff001fee77 = t78;
    *(uint8_t*)0x7fff001fee76 = t79;
    *(uint8_t*)0x7fff001fee75 = t80;
    *(uint8_t*)0x7fff001fee74 = t81;
    *(uint8_t*)0x7fff001fee73 = t82;
    *(uint8_t*)0x7fff001fee72 = t83;
    *(uint8_t*)0x7fff001fee71 = t84;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t85;
    *(uint8_t*)0x7fff001fee96 = t86;
    *(uint8_t*)0x7fff001fee95 = t87;
    *(uint8_t*)0x7fff001fee94 = t88;
    *(uint8_t*)0x7fff001fee93 = t89;
    *(uint8_t*)0x7fff001fee92 = t90;
    *(uint8_t*)0x7fff001fee91 = t91;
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
    *(uint8_t*)0x7fff001feecf = t92;
    *(uint8_t*)0x7fff001feece = t93;
    *(uint8_t*)0x7fff001feecd = t94;
    *(uint8_t*)0x7fff001feecc = t95;
    *(uint8_t*)0x7fff001feecb = t96;
    *(uint8_t*)0x7fff001feeca = t97;
    *(uint8_t*)0x7fff001feec9 = t98;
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
    *(uint8_t*)0x7fff001fee27 = t99;
    *(uint8_t*)0x7fff001fee26 = t100;
    *(uint8_t*)0x7fff001fee25 = t101;
    *(uint8_t*)0x7fff001fee24 = t102;
    *(uint8_t*)0x7fff001fee23 = t103;
    *(uint8_t*)0x7fff001fee22 = t104;
    *(uint8_t*)0x7fff001fee21 = t105;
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
    *(uint8_t*)0x7fff001fef2f = t106;
    *(uint8_t*)0x7fff001fef2e = t107;
    *(uint8_t*)0x7fff001fef2d = t108;
    *(uint8_t*)0x7fff001fef2c = t109;
    *(uint8_t*)0x7fff001fef2b = t110;
    *(uint8_t*)0x7fff001fef2a = t111;
    *(uint8_t*)0x7fff001fef29 = t112;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t113;
    *(uint8_t*)0x7fff001fef3e = t114;
    *(uint8_t*)0x7fff001fef3d = t115;
    *(uint8_t*)0x7fff001fef3c = t116;
    *(uint8_t*)0x7fff001fef3b = t117;
    *(uint8_t*)0x7fff001fef3a = t118;
    *(uint8_t*)0x7fff001fef39 = t119;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t120;
    *(uint8_t*)0x7fff001fef46 = t121;
    *(uint8_t*)0x7fff001fef45 = t122;
    *(uint8_t*)0x7fff001fef44 = t123;
    *(uint8_t*)0x7fff001fef43 = t124;
    *(uint8_t*)0x7fff001fef42 = t125;
    *(uint8_t*)0x7fff001fef41 = t126;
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
    *(uint8_t*)0x7fff001fef67 = t127;
    *(uint8_t*)0x7fff001fef66 = t128;
    *(uint8_t*)0x7fff001fef65 = t129;
    *(uint8_t*)0x7fff001fef64 = t130;
    *(uint8_t*)0x7fff001fef63 = t131;
    *(uint8_t*)0x7fff001fef62 = t132;
    *(uint8_t*)0x7fff001fef61 = t133;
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
    *(uint8_t*)0x7fff001fef97 = t134;
    *(uint8_t*)0x7fff001fef96 = t135;
    *(uint8_t*)0x7fff001fef95 = t136;
    *(uint8_t*)0x7fff001fef94 = t137;
    *(uint8_t*)0x7fff001fef93 = t138;
    *(uint8_t*)0x7fff001fef92 = t139;
    *(uint8_t*)0x7fff001fef91 = t140;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t141;
    *(uint8_t*)0x7fff001fef9e = t142;
    *(uint8_t*)0x7fff001fef9d = t143;
    *(uint8_t*)0x7fff001fef9c = t144;
    *(uint8_t*)0x7fff001fef9b = t145;
    *(uint8_t*)0x7fff001fef9a = t146;
    *(uint8_t*)0x7fff001fef99 = t147;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t148;
    *(uint8_t*)0x7fff001fefb6 = t149;
    *(uint8_t*)0x7fff001fefb5 = t150;
    *(uint8_t*)0x7fff001fefb4 = t151;
    *(uint8_t*)0x7fff001fefb3 = t152;
    *(uint8_t*)0x7fff001fefb2 = t153;
    *(uint8_t*)0x7fff001fefb1 = t154;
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

    // 0x1403b413b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142047e7e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142047e8f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bf7f03: push rbp
    *(uint8_t*)0x7fff001fee37 = t127;
    *(uint8_t*)0x7fff001fee36 = t128;
    *(uint8_t*)0x7fff001fee35 = t129;
    *(uint8_t*)0x7fff001fee34 = t130;
    *(uint8_t*)0x7fff001fee33 = t131;
    *(uint8_t*)0x7fff001fee32 = t132;
    *(uint8_t*)0x7fff001fee31 = t133;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bf7f12: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xfc;
    *(uint8_t*)0x7fff001fed6e = 0x69;
    *(uint8_t*)0x7fff001fed6d = 0x9d;
    *(uint8_t*)0x7fff001fed6c = 0x10;
    *(uint8_t*)0x7fff001fed6b = 0x51;
    *(uint8_t*)0x7fff001fed6a = 0xe0;
    *(uint8_t*)0x7fff001fed69 = 0xdc;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141bf7f1e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t155;
    *(uint8_t*)0x7fff001fee0e = t156;
    *(uint8_t*)0x7fff001fee0d = t157;
    *(uint8_t*)0x7fff001fee0c = t158;
    *(uint8_t*)0x7fff001fee0b = t159;
    *(uint8_t*)0x7fff001fee0a = t160;
    *(uint8_t*)0x7fff001fee09 = t161;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141bf7f27: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t162;
    *(uint8_t*)0x7fff001fedfe = t163;
    *(uint8_t*)0x7fff001fedfd = t164;
    *(uint8_t*)0x7fff001fedfc = t165;
    *(uint8_t*)0x7fff001fedfb = t166;
    *(uint8_t*)0x7fff001fedfa = t167;
    *(uint8_t*)0x7fff001fedf9 = t168;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x141bf7f30: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x141bf7f5b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcc08bbaba3969411;

    // 0x141bf7f5e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141bf7f6e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcc08bbaba3969412;

    // 0x141bf7f9a: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t169;
    *(uint8_t*)0x7fff001fecbe = t170;
    *(uint8_t*)0x7fff001fecbd = t171;
    *(uint8_t*)0x7fff001fecbc = t172;
    *(uint8_t*)0x7fff001fecbb = t173;
    *(uint8_t*)0x7fff001fecba = t174;
    *(uint8_t*)0x7fff001fecb9 = t175;
    *(uint64_t*)0x7fff001fecb8 = v2922;

    // 0x141bf7fb9: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t176;
    *(uint8_t*)0x7fff001fecc6 = t177;
    *(uint8_t*)0x7fff001fecc5 = t178;
    *(uint8_t*)0x7fff001fecc4 = t179;
    *(uint8_t*)0x7fff001fecc3 = t180;
    *(uint8_t*)0x7fff001fecc2 = t181;
    *(uint8_t*)0x7fff001fecc1 = t182;
    *(uint64_t*)0x7fff001fecc0 = v2959;

    // 0x141bf7fd0: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t183;
    *(uint8_t*)0x7fff001fecb6 = t184;
    *(uint8_t*)0x7fff001fecb5 = t185;
    *(uint8_t*)0x7fff001fecb4 = t186;
    *(uint8_t*)0x7fff001fecb3 = t187;
    *(uint8_t*)0x7fff001fecb2 = t188;
    *(uint8_t*)0x7fff001fecb1 = t189;
    *(uint64_t*)0x7fff001fecb0 = v2974;

    // 0x141bf7fdf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2987;

    // 0x141bf7feb: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t190;
    *(uint8_t*)0x7fff001fecae = t191;
    *(uint8_t*)0x7fff001fecad = t192;
    *(uint8_t*)0x7fff001fecac = t193;
    *(uint8_t*)0x7fff001fecab = t194;
    *(uint8_t*)0x7fff001fecaa = t195;
    *(uint8_t*)0x7fff001feca9 = t196;
    *(uint64_t*)0x7fff001feca8 = v3000;

    // 0x141bf7ffa: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t197;
    *(uint8_t*)0x7fff001fec8e = t198;
    *(uint8_t*)0x7fff001fec8d = t199;
    *(uint8_t*)0x7fff001fec8c = t200;
    *(uint8_t*)0x7fff001fec8b = t201;
    *(uint8_t*)0x7fff001fec8a = t202;
    *(uint8_t*)0x7fff001fec89 = t203;
    *(uint64_t*)0x7fff001fec88 = v3013;

    // 0x141bf8009: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t204;
    *(uint8_t*)0x7fff001feca6 = t205;
    *(uint8_t*)0x7fff001feca5 = t206;
    *(uint8_t*)0x7fff001feca4 = t207;
    *(uint8_t*)0x7fff001feca3 = t208;
    *(uint8_t*)0x7fff001feca2 = t209;
    *(uint8_t*)0x7fff001feca1 = t210;
    *(uint64_t*)0x7fff001feca0 = v3026;

    // 0x141bf8018: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t211;
    *(uint8_t*)0x7fff001fed76 = t212;
    *(uint8_t*)0x7fff001fed75 = t213;
    *(uint8_t*)0x7fff001fed74 = t214;
    *(uint8_t*)0x7fff001fed73 = t215;
    *(uint8_t*)0x7fff001fed72 = t216;
    *(uint8_t*)0x7fff001fed71 = t217;
    *(uint64_t*)0x7fff001fed70 = v3039;

    // 0x141bf8027: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t218;
    *(uint8_t*)0x7fff001fec96 = t219;
    *(uint8_t*)0x7fff001fec95 = t220;
    *(uint8_t*)0x7fff001fec94 = t221;
    *(uint8_t*)0x7fff001fec93 = t222;
    *(uint8_t*)0x7fff001fec92 = t223;
    *(uint8_t*)0x7fff001fec91 = t224;
    *(uint64_t*)0x7fff001fec90 = v3052;

    // 0x141bf8036: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3065;

    // 0x141bf8045: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3078;

    // 0x141bf8073: movdqu xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x141bf80b7: mov dword ptr [rdx + rcx], eax
    *(uint32_t*)0x7fff001fec60 = 0xc296ba19;

    // 0x141bf8108: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x65;
    *(uint8_t*)0x7fff001fec9e = 0xa3;
    *(uint8_t*)0x7fff001fec9d = 0xcd;
    *(uint8_t*)0x7fff001fec9c = 0xea;
    *(uint8_t*)0x7fff001fec9b = 0xd;
    *(uint8_t*)0x7fff001fec9a = 0xb9;
    *(uint8_t*)0x7fff001fec99 = 0x7c;
    *(uint64_t*)0x7fff001fec98 = v3268;

    // 0x141bf811f: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t225;
    *(uint8_t*)0x7fff001fec86 = t226;
    *(uint8_t*)0x7fff001fec85 = t227;
    *(uint8_t*)0x7fff001fec84 = t228;
    *(uint8_t*)0x7fff001fec83 = t229;
    *(uint8_t*)0x7fff001fec82 = t230;
    *(uint8_t*)0x7fff001fec81 = t231;
    *(uint64_t*)0x7fff001fec80 = v3297;

    // 0x141bf8129: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x26;
    *(uint8_t*)0x7fff001fecde = 0xaf;
    *(uint8_t*)0x7fff001fecdd = 0xe3;
    *(uint8_t*)0x7fff001fecdc = 0x81;
    *(uint8_t*)0x7fff001fecdb = 0x80;
    *(uint8_t*)0x7fff001fecda = 0xf7;
    *(uint8_t*)0x7fff001fecd9 = 0x67;
    *(uint64_t*)0x7fff001fecd8 = v3289;

    // 0x141bf8137: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2939;

    // 0x141bf814a: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x80aabce4a2316b72;

    // 0x141bf819d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2949;

    // 0x141bf81d8: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec67 = 0xc1;
    *(uint8_t*)0x7fff001fec66 = 0x9d;
    *(uint8_t*)0x7fff001fec65 = 0x7c;
    *(uint8_t*)0x7fff001fec64 = 0x4;
    *(uint8_t*)0x7fff001fec63 = 0xd0;
    *(uint8_t*)0x7fff001fec62 = 0x36;
    *(uint8_t*)0x7fff001fec61 = 0xc;
    *(uint64_t*)0x7fff001fec60 = v3514;

    // 0x141bf821b: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v2972;

    // 0x141bf8247: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0xc1;
    *(uint8_t*)0x7fff001fecce = 0x9d;
    *(uint8_t*)0x7fff001feccd = 0x7c;
    *(uint8_t*)0x7fff001feccc = 0x4;
    *(uint8_t*)0x7fff001feccb = 0xd0;
    *(uint8_t*)0x7fff001fecca = 0x36;
    *(uint8_t*)0x7fff001fecc9 = 0xc;
    *(uint64_t*)0x7fff001fecc8 = v3633;

    // 0x141bf8286: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xc1;
    *(uint8_t*)0x7fff001fecd6 = 0x9d;
    *(uint8_t*)0x7fff001fecd5 = 0x7c;
    *(uint8_t*)0x7fff001fecd4 = 0x4;
    *(uint8_t*)0x7fff001fecd3 = 0xd0;
    *(uint8_t*)0x7fff001fecd2 = 0x36;
    *(uint8_t*)0x7fff001fecd1 = 0xc;
    *(uint64_t*)0x7fff001fecd0 = v3697;

    // 0x141bf82e1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3800;

    // 0x141bf831d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3864;

    // 0x141bf834b: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3924;

    // 0x141bf8373: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xe8;
    *(uint8_t*)0x7fff001fece6 = 0x4d;
    *(uint8_t*)0x7fff001fece5 = 0x5f;
    *(uint8_t*)0x7fff001fece4 = 0x86;
    *(uint8_t*)0x7fff001fece3 = 0x51;
    *(uint8_t*)0x7fff001fece2 = 0x2d;
    *(uint8_t*)0x7fff001fece1 = 0x73;
    *(uint64_t*)0x7fff001fece0 = v3974;

    // 0x141bf8384: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1d0cb486b82d490f;

    // 0x141bf8398: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1d0cb486b82d4910;

    // 0x141bf83cc: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xa4;
    *(uint8_t*)0x7fff001fecec = 0xda;
    *(uint8_t*)0x7fff001feceb = 0xef;
    *(uint8_t*)0x7fff001fecea = 0x52;
    *(uint8_t*)0x7fff001fece9 = 0x50;
    *(uint64_t*)0x7fff001fece8 = v3598;

    // 0x141bf83e0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4110;

    // 0x141bf844e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3425;

    // 0x141bf845c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4271;

    // 0x141bf847d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xfa;
    *(uint8_t*)0x7fff001fedce = 0x25;
    *(uint8_t*)0x7fff001fedcd = 0xa4;
    *(uint8_t*)0x7fff001fedcc = 0xa5;
    *(uint8_t*)0x7fff001fedcb = 0x53;
    *(uint8_t*)0x7fff001fedca = 0xf4;
    *(uint8_t*)0x7fff001fedc9 = 0x29;
    *(uint64_t*)0x7fff001fedc8 = v3437;

    // 0x141bf84ab: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4369;

    // 0x141bf84fb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4461;

    // 0x141bf8502: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141bf850f: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4024;

    // 0x141bf851a: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4516;

    // 0x141bf8522: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4531;

    // 0x141bf8576: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf8580: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85a8: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85bc: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85fa: cmp qword ptr [rbp - 0x58], r12
    *(bytes<0>*)<sym> = v4461;

    // 0x141bf8602: cmp rsi, r12
    *(bytes<0>*)<sym> = v4555;

    // 0x141bf8623: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf8632: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf867c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xb4;
    *(uint8_t*)0x7fff001fed16 = 0x73;
    *(uint8_t*)0x7fff001fed15 = 0xee;
    *(uint8_t*)0x7fff001fed14 = 0x7a;
    *(uint8_t*)0x7fff001fed13 = 0xc7;
    *(uint8_t*)0x7fff001fed12 = 0xc8;
    *(uint8_t*)0x7fff001fed11 = 0xba;
    *(uint64_t*)0x7fff001fed10 = v5050;

    // 0x141bf8726: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v5268;

    // 0x141bf8730: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x37;
    *(uint8_t*)0x7fff001fecfe = 0x30;
    *(uint8_t*)0x7fff001fecfd = 0x71;
    *(uint8_t*)0x7fff001fecfc = 0xe5;
    *(uint8_t*)0x7fff001fecfb = 0xad;
    *(uint8_t*)0x7fff001fecfa = 0x5d;
    *(uint8_t*)0x7fff001fecf9 = 0xbe;
    *(uint64_t*)0x7fff001fecf8 = v5287;

    // 0x141bf8753: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6558364cfc7e8f9d;

    // 0x141bf875c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5339;

    // 0x141bf879f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb0d64a5f2e29af97;

    // 0x141bf87a5: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141bf87e8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc67533bdd323e2f9;

    // 0x141bf87fd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xc1;
    *(uint8_t*)0x7fff001fedde = 0x9d;
    *(uint8_t*)0x7fff001feddd = 0x7c;
    *(uint8_t*)0x7fff001feddc = 0x4;
    *(uint8_t*)0x7fff001feddb = 0xd0;
    *(uint8_t*)0x7fff001fedda = 0x36;
    *(uint8_t*)0x7fff001fedd9 = 0xc;
    *(uint64_t*)0x7fff001fedd8 = v5518;

    // 0x141bf8813: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xc1;
    *(uint8_t*)0x7fff001fed36 = 0x9d;
    *(uint8_t*)0x7fff001fed35 = 0x7c;
    *(uint8_t*)0x7fff001fed34 = 0x4;
    *(uint8_t*)0x7fff001fed33 = 0xd0;
    *(uint8_t*)0x7fff001fed32 = 0x36;
    *(uint8_t*)0x7fff001fed31 = 0xc;
    *(uint64_t*)0x7fff001fed30 = v5535;

    // 0x141bf882c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xc1;
    *(uint8_t*)0x7fff001fed26 = 0x9d;
    *(uint8_t*)0x7fff001fed25 = 0x7c;
    *(uint8_t*)0x7fff001fed24 = 0x4;
    *(uint8_t*)0x7fff001fed23 = 0xd0;
    *(uint8_t*)0x7fff001fed22 = 0x36;
    *(uint8_t*)0x7fff001fed21 = 0xc;
    *(uint64_t*)0x7fff001fed20 = v5552;

    // 0x141bf884a: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x141bf88bb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xd7;
    *(uint8_t*)0x7fff001fed46 = 0x6;
    *(uint8_t*)0x7fff001fed45 = 0xcc;
    *(uint8_t*)0x7fff001fed44 = 0xc;
    *(uint8_t*)0x7fff001fed43 = 0x79;
    *(uint8_t*)0x7fff001fed42 = 0xdd;
    *(uint8_t*)0x7fff001fed41 = 0xa7;
    *(uint64_t*)0x7fff001fed40 = v5693;

    // 0x141bf88fe: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x9f;
    *(uint8_t*)0x7fff001fed4e = 0xf7;
    *(uint8_t*)0x7fff001fed4d = 0x42;
    *(uint8_t*)0x7fff001fed4c = 0x4c;
    *(uint8_t*)0x7fff001fed4b = 0x45;
    *(uint8_t*)0x7fff001fed4a = 0x61;
    *(uint8_t*)0x7fff001fed49 = 0x15;
    *(uint64_t*)0x7fff001fed48 = v5773;

    // 0x141bf890a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5793;

    // 0x141bf891e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5819;

    // 0x141bf8987: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x86;
    *(uint8_t*)0x7fff001fed56 = 0xd;
    *(uint8_t*)0x7fff001fed55 = 0x96;
    *(uint8_t*)0x7fff001fed54 = 0x60;
    *(uint8_t*)0x7fff001fed53 = 0x2;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0xc;
    *(uint64_t*)0x7fff001fed50 = v5935;

    // 0x141bf899f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5959;

    // 0x141bf89d2: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xaf;
    *(uint8_t*)0x7fff001fed1e = 0xeb;
    *(uint8_t*)0x7fff001fed1d = 0xe6;
    *(uint8_t*)0x7fff001fed1c = 0x5a;
    *(uint8_t*)0x7fff001fed1b = 0x4c;
    *(uint8_t*)0x7fff001fed1a = 0x56;
    *(uint8_t*)0x7fff001fed19 = 0x4b;
    *(uint64_t*)0x7fff001fed18 = v6030;

    // 0x141bf8aa2: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0xc8;

    // 0x141bf8ac1: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6309;

    // 0x141bf8b0e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x843b6c6dd2af257f;

    // 0x141bf8b22: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6418;

    // 0x141bf8b58: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xa7;
    *(uint8_t*)0x7fff001fed2e = 0xac;
    *(uint8_t*)0x7fff001fed2d = 0x89;
    *(uint8_t*)0x7fff001fed2c = 0x93;
    *(uint8_t*)0x7fff001fed2b = 0x80;
    *(uint8_t*)0x7fff001fed2a = 0xc9;
    *(uint8_t*)0x7fff001fed29 = 0xa9;
    *(uint64_t*)0x7fff001fed28 = v6489;

    // 0x141bf8b65: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x22;
    *(uint8_t*)0x7fff001fed66 = 0x7b;
    *(uint8_t*)0x7fff001fed65 = 0x9;
    *(uint8_t*)0x7fff001fed64 = 0x8;
    *(uint8_t*)0x7fff001fed63 = 0x82;
    *(uint8_t*)0x7fff001fed62 = 0xba;
    *(uint8_t*)0x7fff001fed61 = 0x9c;
    *(uint64_t*)0x7fff001fed60 = v6120;

    // 0x141bf8b6f: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x4c;
    *(uint8_t*)0x7fff001fed5e = 0x7b;
    *(uint8_t*)0x7fff001fed5d = 0x54;
    *(uint8_t*)0x7fff001fed5c = 0x90;
    *(uint8_t*)0x7fff001fed5b = 0x32;
    *(uint8_t*)0x7fff001fed5a = 0xfd;
    *(uint8_t*)0x7fff001fed59 = 0xa4;
    *(uint64_t*)0x7fff001fed58 = v6326;

    // 0x141bf8c06: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6696;

    // 0x141bf8c1b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2183341fd0ff0390;

    // 0x141bf8c22: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141bf8c61: cmp r12, rax
    *(bytes<0>*)<sym> = 0x324f3c2ff0b0911e;

    // 0x141bf8c69: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141bf8c7c: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6606;

    // 0x141bf8cb4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xddf5679c49e8f9a6;

    // 0x141bf8cbd: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x141bf8cf7: mov qword ptr [r12 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6977;

    // 0x141bf8d4e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xa5;
    *(uint8_t*)0x7fff001fedf6 = 0xcf;
    *(uint8_t*)0x7fff001fedf5 = 0x9;
    *(uint8_t*)0x7fff001fedf4 = 0x9;
    *(uint8_t*)0x7fff001fedf3 = 0xde;
    *(uint8_t*)0x7fff001fedf2 = 0x6c;
    *(uint8_t*)0x7fff001fedf1 = 0x8b;
    *(uint64_t*)0x7fff001fedf0 = v7091;

    // 0x141bf8d65: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7124;

    // 0x141bf8df9: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7089;

    // 0x141bf8e1a: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7371;

    // 0x141bf8e21: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7389;

    // 0x141bf8e2e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7409;

    // 0x141bf8e4a: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xa5;
    *(uint8_t*)0x7fff001fee46 = 0xcf;
    *(uint8_t*)0x7fff001fee45 = 0x9;
    *(uint8_t*)0x7fff001fee44 = 0x9;
    *(uint8_t*)0x7fff001fee43 = 0xde;
    *(uint8_t*)0x7fff001fee42 = 0x6c;
    *(uint8_t*)0x7fff001fee41 = 0x8b;
    *(uint64_t*)0x7fff001fee40 = v7447;

    // 0x141bf8e4e: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t232;
    *(uint8_t*)0x7fff001fee4e = t233;
    *(uint8_t*)0x7fff001fee4d = t234;
    *(uint8_t*)0x7fff001fee4c = t235;
    *(uint8_t*)0x7fff001fee4b = t236;
    *(uint8_t*)0x7fff001fee4a = t237;
    *(uint8_t*)0x7fff001fee49 = t238;
    *(uint64_t*)0x7fff001fee48 = v7284;

    // 0x141bf8e53: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t239;
    *(uint8_t*)0x7fff001fee76 = t240;
    *(uint8_t*)0x7fff001fee75 = t241;
    *(uint8_t*)0x7fff001fee74 = t242;
    *(uint8_t*)0x7fff001fee73 = t243;
    *(uint8_t*)0x7fff001fee72 = t244;
    *(uint8_t*)0x7fff001fee71 = t245;
    *(uint64_t*)0x7fff001fee70 = v7349;

    // 0x141bf8e70: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7513;

    // 0x141bf8ec9: or eax, r9d
    *(bytes<0>*)<sym> = t246;

    // 0x141bf8ecc: cmp rdi, rbx
    *(bytes<0>*)<sym> = v7609;

    // 0x141bf8ecf: adc r13d, r9d
    *(bytes<0>*)<sym> = t247;

    // 0x141bf8ed5: cmp rdi, r8
    *(bytes<0>*)<sym> = v7609;

    // 0x141bf8ed8: sbb r13d, eax
    *(bytes<0>*)<sym> = t248;

    // 0x141bf8edb: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
    *(uint64_t*)0x7fff001fee90 = v7576;

    // 0x141bf8f1e: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
    *(uint64_t*)0x7fff001feec8 = v7788;

    // 0x141bf8f46: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7824;

    // 0x141bf8f4e: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t263;
    *(uint8_t*)0x7fff001fef2e = t264;
    *(uint8_t*)0x7fff001fef2d = t265;
    *(uint8_t*)0x7fff001fef2c = t266;
    *(uint8_t*)0x7fff001fef2b = t267;
    *(uint8_t*)0x7fff001fef2a = t268;
    *(uint8_t*)0x7fff001fef29 = t269;
    *(uint64_t*)0x7fff001fef28 = v7728;

    // 0x141bf8f5d: imul eax, edx, 0x43684ec9
    *(bytes<0>*)<sym> = t270;

    // 0x141bf8f99: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t271;
    *(uint8_t*)0x7fff001fef36 = t272;
    *(uint8_t*)0x7fff001fef35 = t273;
    *(uint8_t*)0x7fff001fef34 = t274;
    *(uint8_t*)0x7fff001fef33 = t275;
    *(uint8_t*)0x7fff001fef32 = t276;
    *(uint8_t*)0x7fff001fef31 = t277;
    *(uint64_t*)0x7fff001fef30 = v7923;

    // 0x141bf8fb9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t278;
    *(uint8_t*)0x7fff001fef3e = t279;
    *(uint8_t*)0x7fff001fef3d = t280;
    *(uint8_t*)0x7fff001fef3c = t281;
    *(uint8_t*)0x7fff001fef3b = t282;
    *(uint8_t*)0x7fff001fef3a = t283;
    *(uint8_t*)0x7fff001fef39 = t284;
    *(uint64_t*)0x7fff001fef38 = v7958;

    // 0x141bf8fd9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7991;

    // 0x141bf8ff9: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t285;
    *(uint8_t*)0x7fff001fef46 = t286;
    *(uint8_t*)0x7fff001fef45 = t287;
    *(uint8_t*)0x7fff001fef44 = t288;
    *(uint8_t*)0x7fff001fef43 = t289;
    *(uint8_t*)0x7fff001fef42 = t290;
    *(uint8_t*)0x7fff001fef41 = t291;
    *(uint64_t*)0x7fff001fef40 = v8038;

    // 0x141bf9024: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
    *(uint64_t*)0x7fff001fef60 = v8095;

    // 0x141bf9044: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t299;
    *(uint8_t*)0x7fff001fef96 = t300;
    *(uint8_t*)0x7fff001fef95 = t301;
    *(uint8_t*)0x7fff001fef94 = t302;
    *(uint8_t*)0x7fff001fef93 = t303;
    *(uint8_t*)0x7fff001fef92 = t304;
    *(uint8_t*)0x7fff001fef91 = t305;
    *(uint64_t*)0x7fff001fef90 = v8130;

    // 0x141bf9082: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t306;
    *(uint8_t*)0x7fff001fef9e = t307;
    *(uint8_t*)0x7fff001fef9d = t308;
    *(uint8_t*)0x7fff001fef9c = t309;
    *(uint8_t*)0x7fff001fef9b = t310;
    *(uint8_t*)0x7fff001fef9a = t311;
    *(uint8_t*)0x7fff001fef99 = t312;
    *(uint64_t*)0x7fff001fef98 = v8197;

    // 0x141bf911d: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8369;

    // 0x141bf9125: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8377;

    // 0x141bf916f: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t313;
    *(uint8_t*)0x7fff001fefb6 = t314;
    *(uint8_t*)0x7fff001fefb5 = t315;
    *(uint8_t*)0x7fff001fefb4 = t316;
    *(uint8_t*)0x7fff001fefb3 = t317;
    *(uint8_t*)0x7fff001fefb2 = t318;
    *(uint8_t*)0x7fff001fefb1 = t319;
    *(uint64_t*)0x7fff001fefb0 = v8498;

    // 0x141bf91d2: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8597;

    // 0x141bf91f4: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8627;

    // 0x141bf922e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8682;

    // 0x140434945: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x14043494a;

    // 0x140434952: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x140434956;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t320;
    *(uint8_t*)0x7fff001feff6 = t321;
    *(uint8_t*)0x7fff001feff5 = t322;
    *(uint8_t*)0x7fff001feff4 = t323;
    *(uint8_t*)0x7fff001feff3 = t324;
    *(uint8_t*)0x7fff001feff2 = t325;
    *(uint8_t*)0x7fff001feff1 = t326;
    *(uint64_t*)0x7fff001feff0 = v8889;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t327;
    *(uint8_t*)0x7fff001fefee = t328;
    *(uint8_t*)0x7fff001fefed = t329;
    *(uint8_t*)0x7fff001fefec = t330;
    *(uint8_t*)0x7fff001fefeb = t331;
    *(uint8_t*)0x7fff001fefea = t332;
    *(uint8_t*)0x7fff001fefe9 = t333;
    *(uint64_t*)0x7fff001fefe8 = v8897;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t334;
    *(uint8_t*)0x7fff001fefe6 = t335;
    *(uint8_t*)0x7fff001fefe5 = t336;
    *(uint8_t*)0x7fff001fefe4 = t337;
    *(uint8_t*)0x7fff001fefe3 = t338;
    *(uint8_t*)0x7fff001fefe2 = t339;
    *(uint8_t*)0x7fff001fefe1 = t340;
    *(uint64_t*)0x7fff001fefe0 = v8929;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t341;
    *(uint8_t*)0x7fff001fefde = t342;
    *(uint8_t*)0x7fff001fefdd = t343;
    *(uint8_t*)0x7fff001fefdc = t344;
    *(uint8_t*)0x7fff001fefdb = t345;
    *(uint8_t*)0x7fff001fefda = t346;
    *(uint8_t*)0x7fff001fefd9 = t347;
    *(uint64_t*)0x7fff001fefd8 = v8927;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;
```
