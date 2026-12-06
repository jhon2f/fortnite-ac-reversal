# Devirtualized pseudocode — chain driver_1403de057

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403de057` |
| seed | `0xf88d7563cf4c3f79` |
| insns_emulated | `3553` |
| expected_insns | `945` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259ac` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 934 |
| raw mem_writes | 6137 |
| stmts after lifting | 2137 |
| constant-only writes before fold | 1263 |
| constant-only writes after fold  | 1263 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 673 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259ae
```

## CSE common sub-expressions

```
    t1 = (v2820 - v2792)
    t2 = (v3767 & v3765)
    t3 = (0x2c + v3756)
    t4 = (v3776 & v3765)
    t5 = (v3785 >> 0x27)
    t6 = zext<?>(v3813)
    t7 = zext<?>(v3816)
    t8 = (v3817 << 0x27)
    t9 = (v3825 | v3778)
   t10 = (v3841 - v3832)
   t11 = (v5460 ^ v5456)
   t12 = (v5462 * v5456)
   t13 = (v5473 >> 0x3c)
   t14 = (v5482 >> 0x20)
   t15 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t16 = (v5491 ^ v5469)
   t17 = (v5518 * v5456)
   t18 = (v5531 ^ v5529)
   t19 = (v5533 * v5529)
   t20 = (v5544 >> 0x3c)
   t21 = (v5553 >> 0x20)
   t22 = (v5555 >> (zext<64>(extract<7:0>(v5546)) & 0x3f))
   t23 = (v5562 ^ v5540)
   t24 = (v5569 * v5529)
   t25 = (v5576 ^ v5525)
   t26 = (v5587 ^ v5580)
   t27 = (v5598 ^ v5596)
   t28 = (v5600 * v5596)
   t29 = (v5611 >> 0x3c)
   t30 = (v5620 >> 0x20)
   t31 = (v5622 >> (zext<64>(extract<7:0>(v5613)) & 0x3f))
   t32 = (v5629 ^ v5607)
   t33 = (v5636 * v5596)
   t34 = (v5643 ^ v5525)
   t35 = (v5656 ^ v5654)
   t36 = (v5658 * v5654)
   t37 = (v5669 >> 0x3c)
   t38 = (v5678 >> 0x20)
   t39 = (v5680 >> (zext<64>(extract<7:0>(v5671)) & 0x3f))
   t40 = (v5694 ^ v5647)
   t41 = (v5696 | v5589)
   t42 = (v5687 ^ v5665)
   t43 = (v5710 * v5654)
   t44 = (v5717 ^ v5525)
   t45 = (v5728 ^ v5721)
   t46 = (v5730 | v5703)
   t47 = concat(0x0, ((v5775 == 1) ? 0x1 : 0x0))
   t48 = (v5792 ^ v5790)
   t49 = (v5794 * v5790)
   t50 = (v5805 >> 0x3c)
   t51 = (v5814 >> 0x20)
   t52 = (v5816 >> (zext<64>(extract<7:0>(v5807)) & 0x3f))
   t53 = (v5823 ^ v5801)
   t54 = (v5830 * v5790)
   t55 = (v5837 ^ v5525)
   t56 = (v5877 + v5869)
   t57 = (v6434 - v6436)
   t58 = (v6463 - v6436)
   t59 = (v6488 + v6480)
   t60 = -(v6683)
   t61 = (v6677 - v6683)
   t62 = (v6715 + v6707)
   t63 = (v6774 & v6786)
   t64 = (v6763 >> 0x27)
   t65 = zext<?>(v6818)
   t66 = zext<?>(v6834)
   t67 = zext<?>(v6858)
   t68 = (v6859 << 0x27)
   t69 = (v6892 - v6885)
   t70 = (v6705 + 0x18)
   t71 = (v7027 & v6786)
   t72 = zext<?>(v7052)
   t73 = (v7053 << 0x27)
   t74 = (v7074 | v7035)
   t75 = (v7088 * v7090)
   t76 = (v7090 - v7081)
   t77 = (v7092 - v7081)
   t78 = (v5962 - v7293)
   t79 = (v7303 + v7295)
   t80 = (v7293 + v3624)
   t81 = (v7323 + v7321)
   t82 = (v7706 * v7704)
   t83 = (v7712 >> 0x20)
   t84 = (v7721 >> 0x3c)
   t85 = (v7714 >> (zext<64>(extract<7:0>(v7723)) & 0x3f))
   t86 = (v7730 ^ v7708)
   t87 = (v7739 * v7704)
   t88 = (v7746 ^ v7700)
   t89 = (v7771 * v7750)
   t90 = -(v7773)
   t91 = (v7789 * v7750)
   t92 = (v7795 ^ v7700)
   t93 = (v7797 ^ v7791)
   t94 = (v7811 * v7750)
   t95 = (v7817 - v7813)
   t96 = extract<63:56>(v2048)
   t97 = extract<55:48>(v2048)
   t98 = extract<47:40>(v2048)
   t99 = extract<39:32>(v2048)
  t100 = extract<31:24>(v2048)
  t101 = extract<23:16>(v2048)
  t102 = extract<15:8>(v2048)
  t103 = extract<63:56>(v2050)
  t104 = extract<55:48>(v2050)
  t105 = extract<47:40>(v2050)
  t106 = extract<39:32>(v2050)
  t107 = extract<31:24>(v2050)
  t108 = extract<23:16>(v2050)
  t109 = extract<15:8>(v2050)
  t110 = extract<63:56>(v2054)
  t111 = extract<55:48>(v2054)
  t112 = extract<47:40>(v2054)
  t113 = extract<39:32>(v2054)
  t114 = extract<31:24>(v2054)
  t115 = extract<23:16>(v2054)
  t116 = extract<15:8>(v2054)
  t117 = extract<63:56>(v2058)
  t118 = extract<55:48>(v2058)
  t119 = extract<47:40>(v2058)
  t120 = extract<39:32>(v2058)
  t121 = extract<31:24>(v2058)
  t122 = extract<23:16>(v2058)
  t123 = extract<15:8>(v2058)
  t124 = extract<63:56>(v2056)
  t125 = extract<55:48>(v2056)
  t126 = extract<47:40>(v2056)
  t127 = extract<39:32>(v2056)
  t128 = extract<31:24>(v2056)
  t129 = extract<23:16>(v2056)
  t130 = extract<15:8>(v2056)
  t131 = extract<63:56>(v2051)
  t132 = extract<55:48>(v2051)
  t133 = extract<47:40>(v2051)
  t134 = extract<39:32>(v2051)
  t135 = extract<31:24>(v2051)
  t136 = extract<23:16>(v2051)
  t137 = extract<15:8>(v2051)
  t138 = extract<63:56>(v2053)
  t139 = extract<55:48>(v2053)
  t140 = extract<47:40>(v2053)
  t141 = extract<39:32>(v2053)
  t142 = extract<31:24>(v2053)
  t143 = extract<23:16>(v2053)
  t144 = extract<15:8>(v2053)
  t145 = extract<63:56>(v2055)
  t146 = extract<55:48>(v2055)
  t147 = extract<47:40>(v2055)
  t148 = extract<39:32>(v2055)
  t149 = extract<31:24>(v2055)
  t150 = extract<23:16>(v2055)
  t151 = extract<15:8>(v2055)
  t152 = extract<63:56>(v2057)
  t153 = extract<55:48>(v2057)
  t154 = extract<47:40>(v2057)
  t155 = extract<39:32>(v2057)
  t156 = extract<31:24>(v2057)
  t157 = extract<23:16>(v2057)
  t158 = extract<15:8>(v2057)
  t159 = extract<63:56>(v2403)
  t160 = extract<55:48>(v2403)
  t161 = extract<47:40>(v2403)
  t162 = extract<39:32>(v2403)
  t163 = extract<31:24>(v2403)
  t164 = extract<23:16>(v2403)
  t165 = extract<15:8>(v2403)
  t166 = extract<63:56>(v2059)
  t167 = extract<55:48>(v2059)
  t168 = extract<47:40>(v2059)
  t169 = extract<39:32>(v2059)
  t170 = extract<31:24>(v2059)
  t171 = extract<23:16>(v2059)
  t172 = extract<15:8>(v2059)
  t173 = extract<63:56>(v2049)
  t174 = extract<55:48>(v2049)
  t175 = extract<47:40>(v2049)
  t176 = extract<39:32>(v2049)
  t177 = extract<31:24>(v2049)
  t178 = extract<23:16>(v2049)
  t179 = extract<15:8>(v2049)
  t180 = extract<63:56>(v2792)
  t181 = extract<55:48>(v2792)
  t182 = extract<47:40>(v2792)
  t183 = extract<39:32>(v2792)
  t184 = extract<31:24>(v2792)
  t185 = extract<23:16>(v2792)
  t186 = extract<15:8>(v2792)
  t187 = extract<63:56>(v3609)
  t188 = extract<55:48>(v3609)
  t189 = extract<47:40>(v3609)
  t190 = extract<39:32>(v3609)
  t191 = extract<31:24>(v3609)
  t192 = extract<23:16>(v3609)
  t193 = extract<15:8>(v3609)
  t194 = extract<63:56>(v3637)
  t195 = extract<55:48>(v3637)
  t196 = extract<47:40>(v3637)
  t197 = extract<39:32>(v3637)
  t198 = extract<31:24>(v3637)
  t199 = extract<23:16>(v3637)
  t200 = extract<15:8>(v3637)
  t201 = extract<63:56>(v3650)
  t202 = extract<55:48>(v3650)
  t203 = extract<47:40>(v3650)
  t204 = extract<39:32>(v3650)
  t205 = extract<31:24>(v3650)
  t206 = extract<23:16>(v3650)
  t207 = extract<15:8>(v3650)
  t208 = extract<63:56>(v3663)
  t209 = extract<55:48>(v3663)
  t210 = extract<47:40>(v3663)
  t211 = extract<39:32>(v3663)
  t212 = extract<31:24>(v3663)
  t213 = extract<23:16>(v3663)
  t214 = extract<15:8>(v3663)
  t215 = extract<63:56>(v3691)
  t216 = extract<55:48>(v3691)
  t217 = extract<47:40>(v3691)
  t218 = extract<39:32>(v3691)
  t219 = extract<31:24>(v3691)
  t220 = extract<23:16>(v3691)
  t221 = extract<15:8>(v3691)
  t222 = extract<63:56>(v3704)
  t223 = extract<55:48>(v3704)
  t224 = extract<47:40>(v3704)
  t225 = extract<39:32>(v3704)
  t226 = extract<31:24>(v3704)
  t227 = extract<23:16>(v3704)
  t228 = extract<15:8>(v3704)
  t229 = extract<63:56>(v3717)
  t230 = extract<55:48>(v3717)
  t231 = extract<47:40>(v3717)
  t232 = extract<39:32>(v3717)
  t233 = extract<31:24>(v3717)
  t234 = extract<23:16>(v3717)
  t235 = extract<15:8>(v3717)
  t236 = extract<63:56>(v3730)
  t237 = extract<55:48>(v3730)
  t238 = extract<47:40>(v3730)
  t239 = extract<39:32>(v3730)
  t240 = extract<31:24>(v3730)
  t241 = extract<23:16>(v3730)
  t242 = extract<15:8>(v3730)
  t243 = extract<63:56>(v3743)
  t244 = extract<55:48>(v3743)
  t245 = extract<47:40>(v3743)
  t246 = extract<39:32>(v3743)
  t247 = extract<31:24>(v3743)
  t248 = extract<23:16>(v3743)
  t249 = extract<15:8>(v3743)
  t250 = extract<63:56>(v3787)
  t251 = extract<55:48>(v3787)
  t252 = extract<47:40>(v3787)
  t253 = extract<39:32>(v3787)
  t254 = extract<31:24>(v3787)
  t255 = extract<23:16>(v3787)
  t256 = extract<15:8>(v3787)
  t257 = (v3778 - v3769)
  t258 = extract<31:0>(v3787)
  t259 = (v3813 + zext<?>(v3807))
  t260 = extract<63:56>(v4779)
  t261 = extract<55:48>(v4779)
  t262 = extract<47:40>(v4779)
  t263 = extract<39:32>(v4779)
  t264 = extract<31:24>(v4779)
  t265 = extract<23:16>(v4779)
  t266 = extract<15:8>(v4779)
  t267 = extract<63:56>(v5841)
  t268 = extract<55:48>(v5841)
  t269 = extract<47:40>(v5841)
  t270 = extract<39:32>(v5841)
  t271 = extract<31:24>(v5841)
  t272 = extract<23:16>(v5841)
  t273 = extract<15:8>(v5841)
  t274 = extract<63:56>(v6536)
  t275 = extract<55:48>(v6536)
  t276 = extract<47:40>(v6536)
  t277 = extract<39:32>(v6536)
  t278 = extract<31:24>(v6536)
  t279 = extract<23:16>(v6536)
  t280 = extract<15:8>(v6536)
  t281 = extract<31:0>(v6809)
  t282 = (extract<31:0>(v6809) + zext<?>(v6828))
  t283 = (v6834 - (v6818 + zext<?>(v6852)))
  t284 = extract<63:56>(v6751)
  t285 = extract<55:48>(v6751)
  t286 = extract<47:40>(v6751)
  t287 = extract<39:32>(v6751)
  t288 = extract<31:24>(v6751)
  t289 = extract<23:16>(v6751)
  t290 = extract<15:8>(v6751)
  t291 = extract<63:56>(v6930)
  t292 = extract<55:48>(v6930)
  t293 = extract<47:40>(v6930)
  t294 = extract<39:32>(v6930)
  t295 = extract<31:24>(v6930)
  t296 = extract<23:16>(v6930)
  t297 = extract<15:8>(v6930)
  t298 = (v7035 - 0x18)
  t299 = (extract<31:0>(v7050) + zext<?>(v7044))
  t300 = extract<63:56>(v7061)
  t301 = extract<55:48>(v7061)
  t302 = extract<47:40>(v7061)
  t303 = extract<39:32>(v7061)
  t304 = extract<31:24>(v7061)
  t305 = extract<23:16>(v7061)
  t306 = extract<15:8>(v7061)
  t307 = extract<63:56>(v7168)
  t308 = extract<55:48>(v7168)
  t309 = extract<47:40>(v7168)
  t310 = extract<39:32>(v7168)
  t311 = extract<31:24>(v7168)
  t312 = extract<23:16>(v7168)
  t313 = extract<15:8>(v7168)
  t314 = extract<63:56>(v7337)
  t315 = extract<55:48>(v7337)
  t316 = extract<47:40>(v7337)
  t317 = extract<39:32>(v7337)
  t318 = extract<31:24>(v7337)
  t319 = extract<23:16>(v7337)
  t320 = extract<15:8>(v7337)
  t321 = extract<63:56>(v7578)
  t322 = extract<55:48>(v7578)
  t323 = extract<47:40>(v7578)
  t324 = extract<39:32>(v7578)
  t325 = extract<31:24>(v7578)
  t326 = extract<23:16>(v7578)
  t327 = extract<15:8>(v7578)
  t328 = extract<63:56>(v7586)
  t329 = extract<55:48>(v7586)
  t330 = extract<47:40>(v7586)
  t331 = extract<39:32>(v7586)
  t332 = extract<31:24>(v7586)
  t333 = extract<23:16>(v7586)
  t334 = extract<15:8>(v7586)
  t335 = extract<63:56>(v7618)
  t336 = extract<55:48>(v7618)
  t337 = extract<47:40>(v7618)
  t338 = extract<39:32>(v7618)
  t339 = extract<31:24>(v7618)
  t340 = extract<23:16>(v7618)
  t341 = extract<15:8>(v7618)
  t342 = extract<63:56>(v7616)
  t343 = extract<55:48>(v7616)
  t344 = extract<47:40>(v7616)
  t345 = extract<39:32>(v7616)
  t346 = extract<31:24>(v7616)
  t347 = extract<23:16>(v7616)
  t348 = extract<15:8>(v7616)
  t349 = extract<7:0>(v7764)
  t350 = (0x2 * extract<7:0>(v7764))
  t351 = (0x3 * extract<7:0>(v7764))
  t352 = (0x4 * extract<7:0>(v7764))
  t353 = (0x5 * extract<7:0>(v7764))
  t354 = (0x6 * extract<7:0>(v7764))
  t355 = (0x7 * extract<7:0>(v7764))
  t356 = (0x8 * extract<7:0>(v7764))
  t357 = (0x9 * extract<7:0>(v7764))
  t358 = (0xa * extract<7:0>(v7764))
  t359 = (0xb * extract<7:0>(v7764))
  t360 = (0xc * extract<7:0>(v7764))
  t361 = (0xd * extract<7:0>(v7764))
  t362 = (0xe * extract<7:0>(v7764))
  t363 = (0xf * extract<7:0>(v7764))
  t364 = (0x10 * extract<7:0>(v7764))
  t365 = (0x11 * extract<7:0>(v7764))
  t366 = (0x12 * extract<7:0>(v7764))
  t367 = (0x13 * extract<7:0>(v7764))
  t368 = (0x14 * extract<7:0>(v7764))
  t369 = (0x15 * extract<7:0>(v7764))
  t370 = (0x16 * extract<7:0>(v7764))
  t371 = (0x17 * extract<7:0>(v7764))
  t372 = (0x18 * extract<7:0>(v7764))
  t373 = (0x19 * extract<7:0>(v7764))
  t374 = (0x1a * extract<7:0>(v7764))
  t375 = (0x1b * extract<7:0>(v7764))
  t376 = (0x1c * extract<7:0>(v7764))
  t377 = (0x1d * extract<7:0>(v7764))
  t378 = (0x1e * extract<7:0>(v7764))
  t379 = (0x1f * extract<7:0>(v7764))
  t380 = (0x20 * extract<7:0>(v7764))
  t381 = (0x21 * extract<7:0>(v7764))
  t382 = (0x22 * extract<7:0>(v7764))
  t383 = (0x23 * extract<7:0>(v7764))
  t384 = (0x24 * extract<7:0>(v7764))
  t385 = (0x25 * extract<7:0>(v7764))
  t386 = (0x26 * extract<7:0>(v7764))
  t387 = (0x27 * extract<7:0>(v7764))
  t388 = (0x28 * extract<7:0>(v7764))
  t389 = (0x29 * extract<7:0>(v7764))
  t390 = (0x2a * extract<7:0>(v7764))
  t391 = (0x2b * extract<7:0>(v7764))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14219de28: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416bfa48: mov rbp, rsp
    rbp = v2770;

    // 0x1416bfa52: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1416bfa5e: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1416bfa66: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1416bfa76: sub rsi, rax
    rsi = t1;

    // 0x1416bfaee: mov rax, r8
    rax = v2805;

    // 0x1416bfaf1: xor r8, rdx
    r8 = v2955;

    // 0x1416bfaf8: mov rcx, r8
    rcx = v2966;

    // 0x1416bfaff: mov rdi, r8
    rdi = v2966;

    // 0x1416bfb13: mov r10, rax
    r10 = v2957;

    // 0x1416bfb16: xor r10, r9
    r10 = v2995;

    // 0x1416bfb1d: mov rcx, r10
    rcx = v3006;

    // 0x1416bfb24: mov r11, r10
    r11 = v3006;

    // 0x1416bfb5a: mov r8, rax
    r8 = v2957;

    // 0x1416bfb5d: xor r8, rdi
    r8 = v3073;

    // 0x1416bfb64: mov rcx, r8
    rcx = v3095;

    // 0x1416bfb6b: mov r9, r8
    r9 = v3095;

    // 0x1416bfb9a: mov r9, rax
    r9 = v2957;

    // 0x1416bfb9d: xor r9, rdi
    r9 = v3162;

    // 0x1416bfba4: mov rcx, r9
    rcx = v3173;

    // 0x1416bfbab: mov r10, r9
    r10 = v3173;

    // 0x1416bfbe4: mov r11, rax
    r11 = v3249;

    // 0x1416bfbee: mov rcx, r11
    rcx = v3262;

    // 0x1416bfbf5: mov r10, r11
    r10 = v3262;

    // 0x1416bfc10: mov r11, rax
    r11 = v3249;

    // 0x1416bfc1a: mov rcx, r11
    rcx = v3313;

    // 0x1416bfc21: mov rdx, r11
    rdx = v3313;

    // 0x1416bfc4c: mov rbx, rax
    rbx = v3249;

    // 0x1416bfc5d: mov rcx, rbx
    rcx = v3391;

    // 0x1416bfc64: mov r10, rbx
    r10 = v3391;

    // 0x1416bfc90: mov rcx, rax
    rcx = v3458;

    // 0x1416bfc97: mov r14, rax
    r14 = v3458;

    // 0x1416bfcd6: mov rdx, rcx
    rdx = v3541;

    // 0x1416bfcdd: or rdi, r15
    rdi = v3066;

    // 0x1416bfce0: or rdi, r8
    rdi = v3155;

    // 0x1416bfcec: or rax, rdx
    rax = v3584;

    // 0x1416bfcf9: imul rcx, rax
    rcx = v3593;

    // 0x1416bfd0a: imul rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1416bfd1a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1416bfd25: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1416bfd31: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1416bfd3d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1416bfd49: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1416bfd51: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1416bfd60: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1416bfd6f: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1416bfd7b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1416bfd8a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1416bfd99: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1416bfda8: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2792;

    // 0x1416bfdbd: mov rax, rdi
    rax = v3756;

    // 0x1416bfdc0: and rax, r9
    rax = t2;

    // 0x1416bfdc3: lea rsi, [rdi + 0x2c]
    rsi = t3;

    // 0x1416bfdc7: and rsi, r9
    rsi = t4;

    // 0x1416bfdca: mov r9, rdi
    r9 = v3756;

    // 0x1416bfdcd: shr r9, 0x27
    r9 = t5;

    // 0x1416bfddb: mov eax, r9d
    rax = t6;

    // 0x1416bfdde: adc eax, 0
    rax = t7;

    // 0x1416bfde1: shl rax, 0x27
    rax = t8;

    // 0x1416bfde5: or rax, rsi
    rax = t9;

    // 0x1416bfdec: mov rsi, rdx
    rsi = v3839;

    // 0x1416bfdef: sub rsi, rax
    rsi = t10;

    // 0x1416bfdf2: mov r10, qword ptr [rbp - 0x18]
    r10 = v2877;

    // 0x1416bfdfa: mov r13, qword ptr [rbp - 0x58]
    r13 = v2807;

    // 0x1416bfe1d: mov rax, rdx
    rax = v3839;

    // 0x1416bfe23: mov rsi, rax
    rsi = v3894;

    // 0x1416bfe3a: mov rdx, r10
    rdx = v3851;

    // 0x1416bfe40: add r9, rdi
    r9 = v3928;

    // 0x1416bfe64: mov r14, rdx
    r14 = v3926;

    // 0x1416bfe6a: add r10, rsi
    r10 = v3977;

    // 0x1416bfe84: mov r11, rax
    r11 = v4004;

    // 0x1416bfe99: or r8, r15
    r8 = v3066;

    // 0x1416bfec3: mov r11, qword ptr [rbp - 0x10]
    r11 = v3236;

    // 0x1416bff1f: imul rdi, r11
    rdi = v4024;

    // 0x1416bff44: sub r8, rcx
    r8 = v4130;

    // 0x1416bff54: imul rdx, r11
    rdx = v4220;

    // 0x1416bff5b: add r9, rcx
    r9 = v4138;

    // 0x1416bff5e: mov rcx, qword ptr [rbp - 8]
    rcx = v2942;

    // 0x1416bff66: add r9, rax
    r9 = v4262;

    // 0x1416bff72: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2957;

    // 0x1416bff76: mov rbx, rdi
    rbx = v4297;

    // 0x1416bffa3: mov rcx, r11
    rcx = v4357;

    // 0x1416bffb5: add rcx, rax
    rcx = v4370;

    // 0x1416bffbf: mov r8, r10
    r8 = v4393;

    // 0x1416bffc6: add r8, rcx
    r8 = v4385;

    // 0x1416c000b: mov rcx, r8
    rcx = v4406;

    // 0x1416c002c: mov rdx, rax
    rdx = v4489;

    // 0x1416c007f: mov rax, qword ptr [rbp - 0x60]
    rax = v2957;

    // 0x1416c00a5: mov rdx, r13
    rdx = v4434;

    // 0x1416c00ae: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4416;

    // 0x1416c00bc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3704;

    // 0x1416c00c4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4322;

    // 0x1416c0134: mov rax, qword ptr [rbp - 0x90]
    rax = v3678;

    // 0x1416c013b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4339;

    // 0x1416c015c: mov r12, qword ptr [rbp - 0x58]
    r12 = v2807;

    // 0x1416c0166: mov r15, qword ptr [rbp - 0x18]
    r15 = v2877;

    // 0x1416c016e: sub rcx, rsi
    rcx = v5025;

    // 0x1416c017e: add rsi, rax
    rsi = v4988;

    // 0x1416c018e: mov r14, qword ptr [rbp - 8]
    r14 = v2942;

    // 0x1416c0196: add rdx, rdi
    rdx = v5067;

    // 0x1416c01a3: mov r10, qword ptr [rbp - 0x78]
    r10 = v4063;

    // 0x1416c01a7: mov rdi, r10
    rdi = v5091;

    // 0x1416c01aa: xor rdi, rax
    rdi = v5089;

    // 0x1416c01b1: mov rcx, rdi
    rcx = v5102;

    // 0x1416c01b8: mov rsi, rdi
    rsi = v5102;

    // 0x1416c01cf: mov r9, r10
    r9 = v5091;

    // 0x1416c01d2: xor r9, r8
    r9 = v5138;

    // 0x1416c01d9: mov rcx, r9
    rcx = v5149;

    // 0x1416c01e0: mov rdi, r9
    rdi = v5149;

    // 0x1416c0202: mov r9, r10
    r9 = v5091;

    // 0x1416c0205: mov r11, r10
    r11 = v5091;

    // 0x1416c0208: xor r9, r8
    r9 = v5200;

    // 0x1416c020f: mov rcx, r9
    rcx = v5213;

    // 0x1416c0216: mov r10, r9
    r10 = v5213;

    // 0x1416c024e: mov r9, r11
    r9 = v5204;

    // 0x1416c0251: xor r9, rdi
    r9 = v5279;

    // 0x1416c0258: mov rcx, r9
    rcx = v5290;

    // 0x1416c025f: mov r10, r9
    r10 = v5290;

    // 0x1416c0293: mov r9, r11
    r9 = v5204;

    // 0x1416c0296: xor r9, r8
    r9 = v5362;

    // 0x1416c029d: mov rcx, r9
    rcx = v5373;

    // 0x1416c02a4: mov r10, r9
    r10 = v5373;

    // 0x1416c02b8: mov r11, qword ptr [rbp - 0x38]
    r11 = v4276;

    // 0x1416c02dc: mov r9, rdx
    r9 = v5452;

    // 0x1416c02e9: mov r11, qword ptr [rbp - 0x40]
    r11 = v3663;

    // 0x1416c02ed: mov rsi, r11
    rsi = v5458;

    // 0x1416c02f0: xor rsi, rdx
    rsi = t11;

    // 0x1416c02f3: imul rsi, rdx
    rsi = t12;

    // 0x1416c02f7: mov rcx, rsi
    rcx = v5469;

    // 0x1416c02fa: shr rcx, 0x3c
    rcx = t13;

    // 0x1416c02fe: mov r8, rsi
    r8 = v5469;

    // 0x1416c0301: shr r8, 0x20
    r8 = t14;

    // 0x1416c0305: shr r8, cl
    r8 = t15;

    // 0x1416c030b: mov rbx, r9
    rbx = v5498;

    // 0x1416c0312: xor r8, rsi
    r8 = t16;

    // 0x1416c0315: imul r8, rdx
    r8 = t17;

    // 0x1416c0323: mov rsi, r11
    rsi = v5458;

    // 0x1416c0326: xor rsi, rdx
    rsi = t18;

    // 0x1416c0329: imul rsi, rdx
    rsi = t19;

    // 0x1416c032d: mov rcx, rsi
    rcx = v5540;

    // 0x1416c0330: shr rcx, 0x3c
    rcx = t20;

    // 0x1416c0334: mov rdi, rsi
    rdi = v5540;

    // 0x1416c0337: shr rdi, 0x20
    rdi = t21;

    // 0x1416c033b: shr rdi, cl
    rdi = t22;

    // 0x1416c033e: xor rdi, rsi
    rdi = t23;

    // 0x1416c0341: imul rdi, rdx
    rdi = t24;

    // 0x1416c0345: xor rdi, r8
    rdi = t25;

    // 0x1416c0352: xor rdx, rdi
    rdx = t26;

    // 0x1416c035f: mov r9, r11
    r9 = v5458;

    // 0x1416c0362: xor r9, rdi
    r9 = t27;

    // 0x1416c0365: imul r9, rdi
    r9 = t28;

    // 0x1416c0369: mov rcx, r9
    rcx = v5607;

    // 0x1416c036c: shr rcx, 0x3c
    rcx = t29;

    // 0x1416c0370: mov rsi, r9
    rsi = v5607;

    // 0x1416c0373: shr rsi, 0x20
    rsi = t30;

    // 0x1416c0377: shr rsi, cl
    rsi = t31;

    // 0x1416c037a: xor rsi, r9
    rsi = t32;

    // 0x1416c037d: imul rsi, rdi
    rsi = t33;

    // 0x1416c0381: xor rsi, r8
    rsi = t34;

    // 0x1416c038e: mov r9, r11
    r9 = v5458;

    // 0x1416c0391: xor r9, rdi
    r9 = t35;

    // 0x1416c0394: imul r9, rdi
    r9 = t36;

    // 0x1416c0398: mov rcx, r9
    rcx = v5665;

    // 0x1416c039b: shr rcx, 0x3c
    rcx = t37;

    // 0x1416c039f: mov r10, r9
    r10 = v5665;

    // 0x1416c03a2: shr r10, 0x20
    r10 = t38;

    // 0x1416c03a6: shr r10, cl
    r10 = t39;

    // 0x1416c03b3: xor rcx, rsi
    rcx = t40;

    // 0x1416c03b6: or rcx, rdx
    rcx = t41;

    // 0x1416c03b9: xor r10, r9
    r10 = t42;

    // 0x1416c03bc: imul r10, rdi
    r10 = t43;

    // 0x1416c03c0: xor r10, r8
    r10 = t44;

    // 0x1416c03cd: xor rsi, r10
    rsi = t45;

    // 0x1416c03d4: mov rbx, r12
    rbx = v5016;

    // 0x1416c03da: mov rdx, r15
    rdx = v5033;

    // 0x1416c03ea: sub rdi, rax
    rdi = v5754;

    // 0x1416c03f1: mov r13, r9
    r13 = v5747;

    // 0x1416c03f4: or rsi, rcx
    rsi = t46;

    // 0x1416c03fc: sete cl
    rcx = t47;

    // 0x1416c0401: mov rsi, rcx
    rsi = v5781;

    // 0x1416c040e: mov rdx, r11
    rdx = v5458;

    // 0x1416c0411: xor rdx, r9
    rdx = t48;

    // 0x1416c0414: imul rdx, r9
    rdx = t49;

    // 0x1416c0418: mov rcx, rdx
    rcx = v5801;

    // 0x1416c041b: shr rcx, 0x3c
    rcx = t50;

    // 0x1416c041f: mov r10, rdx
    r10 = v5801;

    // 0x1416c0422: shr r10, 0x20
    r10 = t51;

    // 0x1416c0426: shr r10, cl
    r10 = t52;

    // 0x1416c0429: xor r10, rdx
    r10 = t53;

    // 0x1416c042c: imul r10, r9
    r10 = t54;

    // 0x1416c0430: xor r10, r8
    r10 = t55;

    // 0x1416c0437: add rdi, rax
    rdi = v5737;

    // 0x1416c043a: mov rax, r10
    rax = v5841;

    // 0x1416c043d: sub rax, rdi
    rax = v5867;

    // 0x1416c044a: add r8, rax
    r8 = t56;

    // 0x1416c045b: sub r10, rdi
    r10 = v5891;

    // 0x1416c045e: sub r10, r8
    r10 = v5893;

    // 0x1416c046b: mov r12, qword ptr [rbp - 0x60]
    r12 = v2957;

    // 0x1416c046f: mov r11, r12
    r11 = v5911;

    // 0x1416c0472: xor r11, r9
    r11 = v5909;

    // 0x1416c0479: mov rcx, r11
    rcx = v5922;

    // 0x1416c0480: mov r15, r11
    r15 = v5922;

    // 0x1416c0495: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4080;

    // 0x1416c0499: mov rax, r14
    rax = v5075;

    // 0x1416c04a4: mov r9, rbx
    r9 = v5741;

    // 0x1416c04b5: mov r11, r15
    r11 = v5962;

    // 0x1416c04b8: sub r11, rdi
    r11 = v6019;

    // 0x1416c04bb: sub r11, r8
    r11 = v6021;

    // 0x1416c04be: sub r11, r10
    r11 = v6029;

    // 0x1416c04cb: mov rax, qword ptr [rbp - 0xc0]
    rax = v3249;

    // 0x1416c04d9: mov rcx, rax
    rcx = v6056;

    // 0x1416c04e0: mov r14, rax
    r14 = v6056;

    // 0x1416c0509: sub r14, rdi
    r14 = v6106;

    // 0x1416c050c: sub r14, r8
    r14 = v6117;

    // 0x1416c050f: sub r14, r10
    r14 = v6125;

    // 0x1416c0512: sub r14, rcx
    r14 = v6133;

    // 0x1416c0522: add rdi, qword ptr [rbp - 0x98]
    rdi = v3624;

    // 0x1416c0529: add rdi, r8
    rdi = v6159;

    // 0x1416c052c: add rdi, r10
    rdi = v6167;

    // 0x1416c052f: add rdi, rcx
    rdi = v6175;

    // 0x1416c053f: mov r8, qword ptr [rbp - 0x68]
    r8 = v3541;

    // 0x1416c0547: add rax, r11
    rax = v6193;

    // 0x1416c054a: mov r11, rax
    r11 = v6207;

    // 0x1416c0551: mov rax, r9
    rax = v5993;

    // 0x1416c055c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4048;

    // 0x1416c0563: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3704;

    // 0x1416c0567: sub rcx, rdi
    rcx = v6256;

    // 0x1416c0572: add rcx, rdi
    rcx = v6249;

    // 0x1416c0575: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3637;

    // 0x1416c057c: sub rdx, rcx
    rdx = v6289;

    // 0x1416c057f: mov rdi, rdx
    rdi = v6291;

    // 0x1416c0582: mov rbx, rsi
    rbx = v5788;

    // 0x1416c058d: mov r10, r12
    r10 = v5911;

    // 0x1416c0590: sub r10, rcx
    r10 = v6318;

    // 0x1416c0593: add rcx, rdi
    rcx = v6314;

    // 0x1416c0596: sub r10, rdi
    r10 = v6320;

    // 0x1416c0599: sub rdx, rdi
    rdx = v6291;

    // 0x1416c059c: mov rsi, qword ptr [rbp - 8]
    rsi = v6002;

    // 0x1416c05a4: add rcx, r10
    rcx = v6354;

    // 0x1416c05a7: sub rdx, r10
    rdx = v6344;

    // 0x1416c05aa: mov r9, qword ptr [rbp - 0x10]
    r9 = v5973;

    // 0x1416c05ae: mov rdi, r9
    rdi = v6374;

    // 0x1416c05b1: or rdi, r8
    rdi = v6201;

    // 0x1416c05b8: mov r14, rdi
    r14 = v6378;

    // 0x1416c05bf: add rdx, rcx
    rdx = v6358;

    // 0x1416c05c2: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2673;

    // 0x1416c05d0: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3650;

    // 0x1416c05d7: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3717;

    // 0x1416c05de: sub rdx, r11
    rdx = t57;

    // 0x1416c05e1: mov r10, rbx
    r10 = v6301;

    // 0x1416c05e4: or r10, r13
    r10 = v5768;

    // 0x1416c05e7: mov rcx, r10
    rcx = v6448;

    // 0x1416c05fb: sub rdi, r11
    rdi = t58;

    // 0x1416c05fe: mov rax, r11
    rax = v6436;

    // 0x1416c0601: sub rdi, rcx
    rdi = v6470;

    // 0x1416c060e: add r11, rdi
    r11 = t59;

    // 0x1416c0611: lea rdi, [rcx + rax]
    rdi = v6478;

    // 0x1416c0615: sub rdx, rcx
    rdx = v6438;

    // 0x1416c0618: mov r13, rsi
    r13 = v6352;

    // 0x1416c061f: add rdi, r11
    rdi = v6498;

    // 0x1416c0622: mov rax, rdx
    rax = v6500;

    // 0x1416c0625: sub rax, r11
    rax = v6522;

    // 0x1416c062c: add rax, rdi
    rax = v6514;

    // 0x1416c063d: mov rsi, r12
    rsi = v5911;

    // 0x1416c0640: mov rbx, r12
    rbx = v5911;

    // 0x1416c0643: xor rbx, rdi
    rbx = v6555;

    // 0x1416c064a: mov rcx, rbx
    rcx = v6568;

    // 0x1416c0651: mov r11, rbx
    r11 = v6568;

    // 0x1416c0658: shr r11, cl
    r11 = v6583;

    // 0x1416c0668: mov r14, r12
    r14 = v5911;

    // 0x1416c066b: xor r14, rbx
    r14 = v6604;

    // 0x1416c0672: mov rcx, r14
    rcx = v6615;

    // 0x1416c0679: mov r12, r14
    r12 = v6615;

    // 0x1416c06ac: mov r11, rsi
    r11 = v6557;

    // 0x1416c06af: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x1416c06b6: sub r11, rdx
    r11 = t60;

    // 0x1416c06bd: sub rdi, rdx
    rdi = t61;

    // 0x1416c06c0: mov r13, rdx
    r13 = v6683;

    // 0x1416c06c3: sub rdi, r11
    rdi = v6697;

    // 0x1416c06d0: add rcx, rdi
    rcx = t62;

    // 0x1416c06d7: add rcx, r11
    rcx = v6693;

    // 0x1416c06da: lea rdi, [rcx + rdx]
    rdi = v6683;

    // 0x1416c06e6: add rcx, rdi
    rcx = v6737;

    // 0x1416c06e9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4048;

    // 0x1416c06ed: mov r14, rdi
    r14 = v6759;

    // 0x1416c06f0: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3730;

    // 0x1416c06f7: or r14, rbx
    r14 = v6763;

    // 0x1416c06fa: lea r11, [rdi + rbx]
    r11 = v6763;

    // 0x1416c06fe: mov rax, r11
    rax = v6772;

    // 0x1416c0704: mov rdx, rdi
    rdx = v6759;

    // 0x1416c0714: and rax, r12
    rax = t63;

    // 0x1416c071b: shr rbx, 0x27
    rbx = t64;

    // 0x1416c0722: or r14d, ebx
    r14 = t65;

    // 0x1416c0728: adc edi, ebx
    rdi = t66;

    // 0x1416c0730: sbb edi, r14d
    rdi = t67;

    // 0x1416c0737: shl rdi, 0x27
    rdi = t68;

    // 0x1416c073b: or rdi, r11
    rdi = v6878;

    // 0x1416c073e: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3691;

    // 0x1416c0745: sub r11, rdi
    r11 = t69;

    // 0x1416c0748: mov rax, rdi
    rax = v6885;

    // 0x1416c074b: mov rcx, r10
    rcx = v6448;

    // 0x1416c074e: mov r14, qword ptr [rbp - 8]
    r14 = v6002;

    // 0x1416c0752: or rcx, r14
    rcx = v6906;

    // 0x1416c0755: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6378;

    // 0x1416c0759: mov rdi, rdx
    rdi = v6915;

    // 0x1416c075c: or rdi, rcx
    rdi = v6908;

    // 0x1416c0763: add rdi, rax
    rdi = v6902;

    // 0x1416c076d: mov r9, qword ptr [rbp - 0x58]
    r9 = v2807;

    // 0x1416c077c: or rdi, qword ptr [rbp - 0x108]
    rdi = v2847;

    // 0x1416c0783: or rdi, r14
    rdi = v6964;

    // 0x1416c0786: mov r14, qword ptr [rbp - 0x28]
    r14 = v5788;

    // 0x1416c078a: or rdi, r14
    rdi = v6971;

    // 0x1416c078d: or rdi, rdx
    rdi = v6980;

    // 0x1416c0790: mov rax, qword ptr [rbp - 0x48]
    rax = v4966;

    // 0x1416c0797: imul rsi, rdi
    rsi = v6996;

    // 0x1416c07a5: add r13, 0x18
    r13 = t70;

    // 0x1416c07a9: and r13, r12
    r13 = t71;

    // 0x1416c07b0: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3787;

    // 0x1416c07b7: adc ebx, 0
    rbx = t72;

    // 0x1416c07ba: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3609;

    // 0x1416c07c8: shl rbx, 0x27
    rbx = t73;

    // 0x1416c07cc: or rbx, r13
    rbx = t74;

    // 0x1416c07d9: mov r11, qword ptr [rbp - 0x20]
    r11 = v3704;

    // 0x1416c07dd: imul rdi, r11
    rdi = t75;

    // 0x1416c07e1: sub r11, rbx
    r11 = t76;

    // 0x1416c07e8: sub rdi, rbx
    rdi = t77;

    // 0x1416c07eb: add rbx, rcx
    rbx = v7081;

    // 0x1416c07ee: sub rdi, rcx
    rdi = v7108;

    // 0x1416c07f1: sub r11, rcx
    r11 = v7096;

    // 0x1416c07f4: mov r12, qword ptr [rbp - 0x10]
    r12 = v5973;

    // 0x1416c07fc: add rbx, rdi
    rbx = v7116;

    // 0x1416c07ff: sub r11, rdi
    r11 = v7132;

    // 0x1416c0802: mov r13, qword ptr [rbp - 0x68]
    r13 = v3541;

    // 0x1416c080a: add r11, rbx
    r11 = v7146;

    // 0x1416c0821: mov r11, qword ptr [rbp - 0x100]
    r11 = v3743;

    // 0x1416c0828: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4063;

    // 0x1416c082c: sub r11, rdx
    r11 = v7196;

    // 0x1416c0833: sub rcx, rdx
    rcx = v7189;

    // 0x1416c0836: sub rcx, r10
    rcx = v7212;

    // 0x1416c084a: sub r11, r10
    r11 = v7200;

    // 0x1416c084d: mov r9, qword ptr [rbp - 8]
    r9 = v6002;

    // 0x1416c0855: add rcx, rdi
    rcx = v7250;

    // 0x1416c0858: sub r11, rdi
    r11 = v7240;

    // 0x1416c0860: add r11, rcx
    r11 = v7254;

    // 0x1416c086a: mov rax, qword ptr [rbp - 0x40]
    rax = v5841;

    // 0x1416c086e: sub r15, rax
    r15 = t78;

    // 0x1416c087b: add rcx, r15
    rcx = t79;

    // 0x1416c087e: add rax, qword ptr [rbp - 0x98]
    rax = t80;

    // 0x1416c0885: mov rdx, rax
    rdx = v7313;

    // 0x1416c0892: add rax, rdx
    rax = t81;

    // 0x1416c0899: add rax, rcx
    rax = v7325;

    // 0x1416c08ad: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5498;

    // 0x1416c08cd: add rcx, rsi
    rcx = v7370;

    // 0x1416c08d5: sub rsi, rcx
    rsi = v7366;

    // 0x1416c08e2: add rdi, rsi
    rdi = v7392;

    // 0x1416c08e9: sub rsi, rdi
    rsi = v7384;

    // 0x1416c08f6: add rdx, rsi
    rdx = v7414;

    // 0x1416c08fd: sub rsi, rdx
    rsi = v7406;

    // 0x1416c090a: add r9, rsi
    r9 = v7436;

    // 0x1416c0911: sub rsi, r9
    rsi = v7428;

    // 0x1416c091e: add r10, rsi
    r10 = v7458;

    // 0x1416c0925: add rax, qword ptr [rbp - 0x90]
    rax = v3678;

    // 0x1416c092c: add rax, rcx
    rax = v7472;

    // 0x1416c092f: add rax, rdi
    rax = v7480;

    // 0x1416c0932: add rax, rdx
    rax = v7488;

    // 0x1416c0935: add rax, r9
    rax = v7496;

    // 0x1416c0938: add rax, r10
    rax = v7504;

    // 0x1416c094c: mov r12, r8
    r12 = v6410;

    // 0x1416c0956: pop rbp
    rbp = v2057;

    // 0x14047f1ef: mov rsp, r12
    rsp = v7538;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6402;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6536;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6751;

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
    r9 = v6930;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7008;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7061;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7168;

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
    rdx = v7274;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7572;

    // 0x14014ff7b: mov rax, rcx
    rax = v7566;

    // 0x14014ff88: mov r10, rsi
    r10 = v7700;

    // 0x14014ff8b: imul r10, r8
    r10 = t82;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7708;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t83;

    // 0x14014ff96: mov rcx, r10
    rcx = v7708;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t84;

    // 0x14014ff9d: shr rbx, cl
    rbx = t85;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7622;

    // 0x14014ffa3: xor rbx, r10
    rbx = t86;

    // 0x14014ffa6: imul rbx, r8
    rbx = t87;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t88;

    // 0x14014ffb1: or rax, r9
    rax = v7596;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t89;

    // 0x14014ffc9: neg rcx
    rcx = t90;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t91;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t92;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t93;

    // 0x14014fff8: imul rdx, rbx
    rdx = t94;

    // 0x140150003: sub r9, rdx
    r9 = t95;

    // 0x140150006: mov rdx, rax
    rdx = v7764;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t96;
    *(uint8_t*)0x7fff001fee4e = t97;
    *(uint8_t*)0x7fff001fee4d = t98;
    *(uint8_t*)0x7fff001fee4c = t99;
    *(uint8_t*)0x7fff001fee4b = t100;
    *(uint8_t*)0x7fff001fee4a = t101;
    *(uint8_t*)0x7fff001fee49 = t102;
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
    *(uint8_t*)0x7fff001fee77 = t103;
    *(uint8_t*)0x7fff001fee76 = t104;
    *(uint8_t*)0x7fff001fee75 = t105;
    *(uint8_t*)0x7fff001fee74 = t106;
    *(uint8_t*)0x7fff001fee73 = t107;
    *(uint8_t*)0x7fff001fee72 = t108;
    *(uint8_t*)0x7fff001fee71 = t109;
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
    *(uint8_t*)0x7fff001fee97 = t110;
    *(uint8_t*)0x7fff001fee96 = t111;
    *(uint8_t*)0x7fff001fee95 = t112;
    *(uint8_t*)0x7fff001fee94 = t113;
    *(uint8_t*)0x7fff001fee93 = t114;
    *(uint8_t*)0x7fff001fee92 = t115;
    *(uint8_t*)0x7fff001fee91 = t116;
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
    *(uint8_t*)0x7fff001feecf = t117;
    *(uint8_t*)0x7fff001feece = t118;
    *(uint8_t*)0x7fff001feecd = t119;
    *(uint8_t*)0x7fff001feecc = t120;
    *(uint8_t*)0x7fff001feecb = t121;
    *(uint8_t*)0x7fff001feeca = t122;
    *(uint8_t*)0x7fff001feec9 = t123;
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
    *(uint8_t*)0x7fff001fee27 = t124;
    *(uint8_t*)0x7fff001fee26 = t125;
    *(uint8_t*)0x7fff001fee25 = t126;
    *(uint8_t*)0x7fff001fee24 = t127;
    *(uint8_t*)0x7fff001fee23 = t128;
    *(uint8_t*)0x7fff001fee22 = t129;
    *(uint8_t*)0x7fff001fee21 = t130;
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
    *(uint8_t*)0x7fff001fef2f = t131;
    *(uint8_t*)0x7fff001fef2e = t132;
    *(uint8_t*)0x7fff001fef2d = t133;
    *(uint8_t*)0x7fff001fef2c = t134;
    *(uint8_t*)0x7fff001fef2b = t135;
    *(uint8_t*)0x7fff001fef2a = t136;
    *(uint8_t*)0x7fff001fef29 = t137;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t138;
    *(uint8_t*)0x7fff001fef3e = t139;
    *(uint8_t*)0x7fff001fef3d = t140;
    *(uint8_t*)0x7fff001fef3c = t141;
    *(uint8_t*)0x7fff001fef3b = t142;
    *(uint8_t*)0x7fff001fef3a = t143;
    *(uint8_t*)0x7fff001fef39 = t144;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t145;
    *(uint8_t*)0x7fff001fef46 = t146;
    *(uint8_t*)0x7fff001fef45 = t147;
    *(uint8_t*)0x7fff001fef44 = t148;
    *(uint8_t*)0x7fff001fef43 = t149;
    *(uint8_t*)0x7fff001fef42 = t150;
    *(uint8_t*)0x7fff001fef41 = t151;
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
    *(uint8_t*)0x7fff001fef67 = t152;
    *(uint8_t*)0x7fff001fef66 = t153;
    *(uint8_t*)0x7fff001fef65 = t154;
    *(uint8_t*)0x7fff001fef64 = t155;
    *(uint8_t*)0x7fff001fef63 = t156;
    *(uint8_t*)0x7fff001fef62 = t157;
    *(uint8_t*)0x7fff001fef61 = t158;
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
    *(uint8_t*)0x7fff001fef97 = t159;
    *(uint8_t*)0x7fff001fef96 = t160;
    *(uint8_t*)0x7fff001fef95 = t161;
    *(uint8_t*)0x7fff001fef94 = t162;
    *(uint8_t*)0x7fff001fef93 = t163;
    *(uint8_t*)0x7fff001fef92 = t164;
    *(uint8_t*)0x7fff001fef91 = t165;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t166;
    *(uint8_t*)0x7fff001fef9e = t167;
    *(uint8_t*)0x7fff001fef9d = t168;
    *(uint8_t*)0x7fff001fef9c = t169;
    *(uint8_t*)0x7fff001fef9b = t170;
    *(uint8_t*)0x7fff001fef9a = t171;
    *(uint8_t*)0x7fff001fef99 = t172;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t173;
    *(uint8_t*)0x7fff001fefb6 = t174;
    *(uint8_t*)0x7fff001fefb5 = t175;
    *(uint8_t*)0x7fff001fefb4 = t176;
    *(uint8_t*)0x7fff001fefb3 = t177;
    *(uint8_t*)0x7fff001fefb2 = t178;
    *(uint8_t*)0x7fff001fefb1 = t179;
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

    // 0x1403de06e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14219de39: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14219de4a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416bfa47: push rbp
    *(uint8_t*)0x7fff001fee37 = t152;
    *(uint8_t*)0x7fff001fee36 = t153;
    *(uint8_t*)0x7fff001fee35 = t154;
    *(uint8_t*)0x7fff001fee34 = t155;
    *(uint8_t*)0x7fff001fee33 = t156;
    *(uint8_t*)0x7fff001fee32 = t157;
    *(uint8_t*)0x7fff001fee31 = t158;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416bfa57: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t180;
    *(uint8_t*)0x7fff001fedae = t181;
    *(uint8_t*)0x7fff001fedad = t182;
    *(uint8_t*)0x7fff001fedac = t183;
    *(uint8_t*)0x7fff001fedab = t184;
    *(uint8_t*)0x7fff001fedaa = t185;
    *(uint8_t*)0x7fff001feda9 = t186;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1416bfa6e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x51;
    *(uint8_t*)0x7fff001fedde = 0xaa;
    *(uint8_t*)0x7fff001feddd = 0x3d;
    *(uint8_t*)0x7fff001feddc = 0x34;
    *(uint8_t*)0x7fff001feddb = 0x3f;
    *(uint8_t*)0x7fff001fedda = 0x87;
    *(uint8_t*)0x7fff001fedd9 = 0x4a;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x1416bfa85: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xed9de93789249075;

    // 0x1416bfa8b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2847;

    // 0x1416bfa9e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xed9de93789249076;

    // 0x1416bfaa4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x1416bfac7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb7c02f8628261a29;

    // 0x1416bfada: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb7c02f8628261a2a;

    // 0x1416bfae0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2942;

    // 0x1416bfb56: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2957;

    // 0x1416bfb7f: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3053;

    // 0x1416bfbd1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3236;

    // 0x1416bfc4f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3249;

    // 0x1416bfc78: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x7f;
    *(uint8_t*)0x7fff001fed7e = 0xa;
    *(uint8_t*)0x7fff001fed7d = 0x3a;
    *(uint8_t*)0x7fff001fed7c = 0xce;
    *(uint8_t*)0x7fff001fed7b = 0x1b;
    *(uint8_t*)0x7fff001fed7a = 0x56;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3349;

    // 0x1416bfcd9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3541;

    // 0x1416bfd13: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t187;
    *(uint8_t*)0x7fff001fed3e = t188;
    *(uint8_t*)0x7fff001fed3d = t189;
    *(uint8_t*)0x7fff001fed3c = t190;
    *(uint8_t*)0x7fff001fed3b = t191;
    *(uint8_t*)0x7fff001fed3a = t192;
    *(uint8_t*)0x7fff001fed39 = t193;
    *(uint64_t*)0x7fff001fed38 = v3609;

    // 0x1416bfd1e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xef;
    *(uint8_t*)0x7fff001fed9e = 0xb8;
    *(uint8_t*)0x7fff001fed9d = 0x69;
    *(uint8_t*)0x7fff001fed9c = 0x72;
    *(uint8_t*)0x7fff001fed9b = 0xd5;
    *(uint8_t*)0x7fff001fed9a = 0xbc;
    *(uint8_t*)0x7fff001fed99 = 0x29;
    *(uint64_t*)0x7fff001fed98 = v3624;

    // 0x1416bfd2a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t194;
    *(uint8_t*)0x7fff001fed6e = t195;
    *(uint8_t*)0x7fff001fed6d = t196;
    *(uint8_t*)0x7fff001fed6c = t197;
    *(uint8_t*)0x7fff001fed6b = t198;
    *(uint8_t*)0x7fff001fed6a = t199;
    *(uint8_t*)0x7fff001fed69 = t200;
    *(uint64_t*)0x7fff001fed68 = v3637;

    // 0x1416bfd36: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t201;
    *(uint8_t*)0x7fff001fed5e = t202;
    *(uint8_t*)0x7fff001fed5d = t203;
    *(uint8_t*)0x7fff001fed5c = t204;
    *(uint8_t*)0x7fff001fed5b = t205;
    *(uint8_t*)0x7fff001fed5a = t206;
    *(uint8_t*)0x7fff001fed59 = t207;
    *(uint64_t*)0x7fff001fed58 = v3650;

    // 0x1416bfd45: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t208;
    *(uint8_t*)0x7fff001fedf6 = t209;
    *(uint8_t*)0x7fff001fedf5 = t210;
    *(uint8_t*)0x7fff001fedf4 = t211;
    *(uint8_t*)0x7fff001fedf3 = t212;
    *(uint8_t*)0x7fff001fedf2 = t213;
    *(uint8_t*)0x7fff001fedf1 = t214;
    *(uint64_t*)0x7fff001fedf0 = v3663;

    // 0x1416bfd59: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3678;

    // 0x1416bfd68: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t215;
    *(uint8_t*)0x7fff001fed4e = t216;
    *(uint8_t*)0x7fff001fed4d = t217;
    *(uint8_t*)0x7fff001fed4c = t218;
    *(uint8_t*)0x7fff001fed4b = t219;
    *(uint8_t*)0x7fff001fed4a = t220;
    *(uint8_t*)0x7fff001fed49 = t221;
    *(uint64_t*)0x7fff001fed48 = v3691;

    // 0x1416bfd77: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t222;
    *(uint8_t*)0x7fff001fee16 = t223;
    *(uint8_t*)0x7fff001fee15 = t224;
    *(uint8_t*)0x7fff001fee14 = t225;
    *(uint8_t*)0x7fff001fee13 = t226;
    *(uint8_t*)0x7fff001fee12 = t227;
    *(uint8_t*)0x7fff001fee11 = t228;
    *(uint64_t*)0x7fff001fee10 = v3704;

    // 0x1416bfd83: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t229;
    *(uint8_t*)0x7fff001fed66 = t230;
    *(uint8_t*)0x7fff001fed65 = t231;
    *(uint8_t*)0x7fff001fed64 = t232;
    *(uint8_t*)0x7fff001fed63 = t233;
    *(uint8_t*)0x7fff001fed62 = t234;
    *(uint8_t*)0x7fff001fed61 = t235;
    *(uint64_t*)0x7fff001fed60 = v3717;

    // 0x1416bfd92: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t236;
    *(uint8_t*)0x7fff001fed56 = t237;
    *(uint8_t*)0x7fff001fed55 = t238;
    *(uint8_t*)0x7fff001fed54 = t239;
    *(uint8_t*)0x7fff001fed53 = t240;
    *(uint8_t*)0x7fff001fed52 = t241;
    *(uint8_t*)0x7fff001fed51 = t242;
    *(uint64_t*)0x7fff001fed50 = v3730;

    // 0x1416bfda1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t243;
    *(uint8_t*)0x7fff001fed36 = t244;
    *(uint8_t*)0x7fff001fed35 = t245;
    *(uint8_t*)0x7fff001fed34 = t246;
    *(uint8_t*)0x7fff001fed33 = t247;
    *(uint8_t*)0x7fff001fed32 = t248;
    *(uint8_t*)0x7fff001fed31 = t249;
    *(uint64_t*)0x7fff001fed30 = v3743;

    // 0x1416bfdaf: mov dword ptr [rsi + rdi], r13d
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x10;
    *(uint32_t*)0x0 = 0x1000;

    // 0x1416bfdd1: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t250;
    *(uint8_t*)0x7fff001fed46 = t251;
    *(uint8_t*)0x7fff001fed45 = t252;
    *(uint8_t*)0x7fff001fed44 = t253;
    *(uint8_t*)0x7fff001fed43 = t254;
    *(uint8_t*)0x7fff001fed42 = t255;
    *(uint8_t*)0x7fff001fed41 = t256;
    *(uint64_t*)0x7fff001fed40 = v3787;

    // 0x1416bfdd8: cmp rsi, rax
    *(bytes<0>*)<sym> = t257;

    // 0x1416bfddb: mov eax, r9d
    *(bytes<0>*)<sym> = t258;

    // 0x1416bfdde: adc eax, 0
    *(bytes<0>*)<sym> = t259;

    // 0x1416bfe0d: mov dword ptr [rsi + rax], edi
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x2;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint32_t*)0x2c = 0x20000;

    // 0x1416bfeaa: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4048;

    // 0x1416bfebc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4063;

    // 0x1416bff07: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1416bff1b: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4080;

    // 0x1416bff69: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4276;

    // 0x1416bff87: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4322;

    // 0x1416bff98: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4339;

    // 0x1416bffb1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4370;

    // 0x1416bffd6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4416;

    // 0x1416c001f: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c0029: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c0055: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x94;
    *(uint8_t*)0x7fff001fed94 = 0xd4;
    *(uint8_t*)0x7fff001fed93 = 0xe1;
    *(uint8_t*)0x7fff001fed92 = 0xc0;
    *(uint8_t*)0x7fff001fed91 = 0xb9;
    *(uint64_t*)0x7fff001fed90 = v4606;

    // 0x1416c005e: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c0067: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c00b5: cmp qword ptr [rbp - 0x28], r10
    *(bytes<0>*)<sym> = v4370;

    // 0x1416c00c8: mov qword ptr [rsi + rdi], rcx
    *(uint8_t*)0x7fff001fedc7 = t260;
    *(uint8_t*)0x7fff001fedc6 = t261;
    *(uint8_t*)0x7fff001fedc5 = t262;
    *(uint8_t*)0x7fff001fedc4 = t263;
    *(uint8_t*)0x7fff001fedc3 = t264;
    *(uint8_t*)0x7fff001fedc2 = t265;
    *(uint8_t*)0x7fff001fedc1 = t266;
    *(uint64_t*)0x7fff001fedc0 = v4779;

    // 0x1416c00cc: cmp r13, r10
    *(bytes<0>*)<sym> = v4434;

    // 0x1416c00f0: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c00ff: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c0130: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xde;
    *(uint8_t*)0x7fff001fedee = 0x60;
    *(uint8_t*)0x7fff001feded = 0x94;
    *(uint8_t*)0x7fff001fedec = 0xd4;
    *(uint8_t*)0x7fff001fedeb = 0xe1;
    *(uint8_t*)0x7fff001fedea = 0xc0;
    *(uint8_t*)0x7fff001fede9 = 0xb9;
    *(uint64_t*)0x7fff001fede8 = v4966;

    // 0x1416c02bc: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5081;

    // 0x1416c02d6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6961dd60ec535610;

    // 0x1416c030e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5498;

    // 0x1416c0433: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t267;
    *(uint8_t*)0x7fff001fedf6 = t268;
    *(uint8_t*)0x7fff001fedf5 = t269;
    *(uint8_t*)0x7fff001fedf4 = t270;
    *(uint8_t*)0x7fff001fedf3 = t271;
    *(uint8_t*)0x7fff001fedf2 = t272;
    *(uint8_t*)0x7fff001fedf1 = t273;
    *(uint64_t*)0x7fff001fedf0 = v5841;

    // 0x1416c049e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5973;

    // 0x1416c04ad: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6002;

    // 0x1416c054d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x3a;
    *(uint8_t*)0x7fff001fede6 = 0xce;
    *(uint8_t*)0x7fff001fede5 = 0x3b;
    *(uint8_t*)0x7fff001fede4 = 0xa9;
    *(uint8_t*)0x7fff001fede3 = 0x95;
    *(uint8_t*)0x7fff001fede2 = 0x15;
    *(uint8_t*)0x7fff001fede1 = 0x99;
    *(uint64_t*)0x7fff001fede0 = v6207;

    // 0x1416c056a: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5768;

    // 0x1416c0585: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5788;

    // 0x1416c05bb: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6378;

    // 0x1416c05c9: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = 0x3a;
    *(uint8_t*)0x7fff001fee46 = 0xce;
    *(uint8_t*)0x7fff001fee45 = 0x3b;
    *(uint8_t*)0x7fff001fee44 = 0xa9;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0x15;
    *(uint8_t*)0x7fff001fee41 = 0x99;
    *(uint64_t*)0x7fff001fee40 = v6215;

    // 0x1416c05cc: mov qword ptr [r8 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6402;

    // 0x1416c062f: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t274;
    *(uint8_t*)0x7fff001fee76 = t275;
    *(uint8_t*)0x7fff001fee75 = t276;
    *(uint8_t*)0x7fff001fee74 = t277;
    *(uint8_t*)0x7fff001fee73 = t278;
    *(uint8_t*)0x7fff001fee72 = t279;
    *(uint8_t*)0x7fff001fee71 = t280;
    *(uint64_t*)0x7fff001fee70 = v6536;

    // 0x1416c0722: or r14d, ebx
    *(bytes<0>*)<sym> = t281;

    // 0x1416c0725: cmp rax, rdx
    *(bytes<0>*)<sym> = v6795;

    // 0x1416c0728: adc edi, ebx
    *(bytes<0>*)<sym> = t282;

    // 0x1416c072d: cmp rax, r11
    *(bytes<0>*)<sym> = v6795;

    // 0x1416c0730: sbb edi, r14d
    *(bytes<0>*)<sym> = t283;

    // 0x1416c0733: mov qword ptr [r8 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t284;
    *(uint8_t*)0x7fff001fee96 = t285;
    *(uint8_t*)0x7fff001fee95 = t286;
    *(uint8_t*)0x7fff001fee94 = t287;
    *(uint8_t*)0x7fff001fee93 = t288;
    *(uint8_t*)0x7fff001fee92 = t289;
    *(uint8_t*)0x7fff001fee91 = t290;
    *(uint64_t*)0x7fff001fee90 = v6751;

    // 0x1416c0766: mov qword ptr [r8 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t291;
    *(uint8_t*)0x7fff001fef2e = t292;
    *(uint8_t*)0x7fff001fef2d = t293;
    *(uint8_t*)0x7fff001fef2c = t294;
    *(uint8_t*)0x7fff001fef2b = t295;
    *(uint8_t*)0x7fff001fef2a = t296;
    *(uint8_t*)0x7fff001fef29 = t297;
    *(uint64_t*)0x7fff001fef28 = v6930;

    // 0x1416c079e: mov qword ptr [r8 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7008;

    // 0x1416c07ac: cmp r13, 0x18
    *(bytes<0>*)<sym> = t298;

    // 0x1416c07b7: adc ebx, 0
    *(bytes<0>*)<sym> = t299;

    // 0x1416c07c1: mov qword ptr [r8 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t300;
    *(uint8_t*)0x7fff001fef46 = t301;
    *(uint8_t*)0x7fff001fef45 = t302;
    *(uint8_t*)0x7fff001fef44 = t303;
    *(uint8_t*)0x7fff001fef43 = t304;
    *(uint8_t*)0x7fff001fef42 = t305;
    *(uint8_t*)0x7fff001fef41 = t306;
    *(uint64_t*)0x7fff001fef40 = v7061;

    // 0x1416c080d: mov qword ptr [r8 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t307;
    *(uint8_t*)0x7fff001fef66 = t308;
    *(uint8_t*)0x7fff001fef65 = t309;
    *(uint8_t*)0x7fff001fef64 = t310;
    *(uint8_t*)0x7fff001fef63 = t311;
    *(uint8_t*)0x7fff001fef62 = t312;
    *(uint8_t*)0x7fff001fef61 = t313;
    *(uint64_t*)0x7fff001fef60 = v7168;

    // 0x1416c0863: mov qword ptr [r8 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7274;

    // 0x1416c089c: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t314;
    *(uint8_t*)0x7fff001fefde = t315;
    *(uint8_t*)0x7fff001fefdd = t316;
    *(uint8_t*)0x7fff001fefdc = t317;
    *(uint8_t*)0x7fff001fefdb = t318;
    *(uint8_t*)0x7fff001fefda = t319;
    *(uint8_t*)0x7fff001fefd9 = t320;
    *(uint64_t*)0x7fff001fefd8 = v7337;

    // 0x14047f1f2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x14047f1f7;

    // 0x14047f1ff: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x14047f203;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t321;
    *(uint8_t*)0x7fff001feff6 = t322;
    *(uint8_t*)0x7fff001feff5 = t323;
    *(uint8_t*)0x7fff001feff4 = t324;
    *(uint8_t*)0x7fff001feff3 = t325;
    *(uint8_t*)0x7fff001feff2 = t326;
    *(uint8_t*)0x7fff001feff1 = t327;
    *(uint64_t*)0x7fff001feff0 = v7578;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t328;
    *(uint8_t*)0x7fff001fefee = t329;
    *(uint8_t*)0x7fff001fefed = t330;
    *(uint8_t*)0x7fff001fefec = t331;
    *(uint8_t*)0x7fff001fefeb = t332;
    *(uint8_t*)0x7fff001fefea = t333;
    *(uint8_t*)0x7fff001fefe9 = t334;
    *(uint64_t*)0x7fff001fefe8 = v7586;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t335;
    *(uint8_t*)0x7fff001fefe6 = t336;
    *(uint8_t*)0x7fff001fefe5 = t337;
    *(uint8_t*)0x7fff001fefe4 = t338;
    *(uint8_t*)0x7fff001fefe3 = t339;
    *(uint8_t*)0x7fff001fefe2 = t340;
    *(uint8_t*)0x7fff001fefe1 = t341;
    *(uint64_t*)0x7fff001fefe0 = v7618;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t342;
    *(uint8_t*)0x7fff001fefde = t343;
    *(uint8_t*)0x7fff001fefdd = t344;
    *(uint8_t*)0x7fff001fefdc = t345;
    *(uint8_t*)0x7fff001fefdb = t346;
    *(uint8_t*)0x7fff001fefda = t347;
    *(uint8_t*)0x7fff001fefd9 = t348;
    *(uint64_t*)0x7fff001fefd8 = v7616;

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
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;
```
