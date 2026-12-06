# Devirtualized pseudocode — chain driver_14047cb06

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047cb06` |
| seed | `0x672fe5054a357d72` |
| insns_emulated | `3790` |
| expected_insns | `3110` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a20` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1103 |
| raw mem_writes | 6410 |
| stmts after lifting | 2463 |
| constant-only writes before fold | 1453 |
| constant-only writes after fold  | 1453 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 785 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a22
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v5865 * v5867)
    t3 = (v5875 * v5873)
    t4 = (v5881 * v5867)
    t5 = (v5869 + v5932)
    t6 = (v5888 - v5932)
    t7 = (v5877 - v5932)
    t8 = (v5952 + v3468)
    t9 = (v6184 - v6182)
   t10 = (v6239 - v6182)
   t11 = (v6241 + v6232)
   t12 = (v6249 - v6315)
   t13 = (v6327 + v6319)
   t14 = (v6349 + v6341)
   t15 = -(v6341)
   t16 = (v6542 - v6535)
   t17 = (v6552 + v6544)
   t18 = (v6602 + v6655)
   t19 = (v6763 & v6773)
   t20 = (v6791 >> 0x23)
   t21 = zext<?>(v6811)
   t22 = zext<?>(v6827)
   t23 = zext<?>(v6851)
   t24 = (v6852 << 0x23)
   t25 = (v6874 - v6867)
   t26 = zext<?>(v6915)
   t27 = zext<?>(v6923)
   t28 = zext<?>(v6980)
   t29 = (v7013 >> 0x17)
   t30 = zext<?>(v7022)
   t31 = zext<?>(v7025)
   t32 = concat(0x0, (((~(v7042) & ~(v7046)) == 1) ? 0x1 : 0x0))
   t33 = concat(0x0, (((~(v7059) & ~(v7063)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v7067)
   t35 = zext<?>(v7078)
   t36 = zext<?>(v7086)
   t37 = zext<?>(v7095)
   t38 = zext<?>(v7104)
   t39 = (v7096 << 0x17)
   t40 = (v6752 >> 0x2e)
   t41 = zext<?>(v7142)
   t42 = concat(0x0, (((~(v7159) & ~(v7163)) == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v7167)
   t44 = concat(0x0, ((v7188 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v7192)
   t46 = zext<?>(v7200)
   t47 = concat(0x0, (((~(v7217) & ~(v7221)) == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v7305)
   t49 = zext<?>(v7314)
   t50 = concat(0x0, ((v7335 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v7339)
   t52 = zext<?>(v7347)
   t53 = zext<?>(v7355)
   t54 = zext<?>(v7364)
   t55 = zext<?>(v7373)
   t56 = zext<?>(v7382)
   t57 = (v7391 & v7119)
   t58 = (v7383 << 0x2e)
   t59 = (v7393 - v7409)
   t60 = (v7411 + v7400)
   t61 = (v7475 - v6867)
   t62 = (v7515 + v7523)
   t63 = (v7816 & 0xffffffffffffff00)
   t64 = (v7825 | v7818)
   t65 = (v7834 * v7827)
   t66 = (v7880 * v7827)
   t67 = (v7970 | v7818)
   t68 = (v7972 + v7882)
   t69 = (v7836 + v7987)
   t70 = (v7882 - v7987)
   t71 = (v8007 + v7999)
   t72 = (v7783 + v7999)
   t73 = (v8041 + v8033)
   t74 = -(v8176)
   t75 = (v7792 - v8176)
   t76 = (v8192 - v8188)
   t77 = (v8208 + v8200)
   t78 = (v8176 + v8222)
   t79 = -(v8222)
   t80 = (v8684 * v8682)
   t81 = (v8690 >> 0x20)
   t82 = (v8699 >> 0x3c)
   t83 = (v8692 >> (zext<64>(extract<7:0>(v8701)) & 0x3f))
   t84 = (v8708 ^ v8686)
   t85 = (v8717 * v8682)
   t86 = (v8724 ^ v8678)
   t87 = (v8680 << 0x30)
   t88 = (v8735 | v8574)
   t89 = (v8749 * v8728)
   t90 = -(v8751)
   t91 = (v8767 * v8728)
   t92 = (v8773 ^ v8678)
   t93 = (v8775 ^ v8769)
   t94 = (v8789 * v8728)
   t95 = (v8795 - v8791)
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
  t180 = extract<63:56>(v3390)
  t181 = extract<55:48>(v3390)
  t182 = extract<47:40>(v3390)
  t183 = extract<39:32>(v3390)
  t184 = extract<31:24>(v3390)
  t185 = extract<23:16>(v3390)
  t186 = extract<15:8>(v3390)
  t187 = extract<63:56>(v3403)
  t188 = extract<55:48>(v3403)
  t189 = extract<47:40>(v3403)
  t190 = extract<39:32>(v3403)
  t191 = extract<31:24>(v3403)
  t192 = extract<23:16>(v3403)
  t193 = extract<15:8>(v3403)
  t194 = extract<63:56>(v3429)
  t195 = extract<55:48>(v3429)
  t196 = extract<47:40>(v3429)
  t197 = extract<39:32>(v3429)
  t198 = extract<31:24>(v3429)
  t199 = extract<23:16>(v3429)
  t200 = extract<15:8>(v3429)
  t201 = extract<63:56>(v3442)
  t202 = extract<55:48>(v3442)
  t203 = extract<47:40>(v3442)
  t204 = extract<39:32>(v3442)
  t205 = extract<31:24>(v3442)
  t206 = extract<23:16>(v3442)
  t207 = extract<15:8>(v3442)
  t208 = extract<63:56>(v3455)
  t209 = extract<55:48>(v3455)
  t210 = extract<47:40>(v3455)
  t211 = extract<39:32>(v3455)
  t212 = extract<31:24>(v3455)
  t213 = extract<23:16>(v3455)
  t214 = extract<15:8>(v3455)
  t215 = extract<63:56>(v3468)
  t216 = extract<55:48>(v3468)
  t217 = extract<47:40>(v3468)
  t218 = extract<39:32>(v3468)
  t219 = extract<31:24>(v3468)
  t220 = extract<23:16>(v3468)
  t221 = extract<15:8>(v3468)
  t222 = extract<63:56>(v3481)
  t223 = extract<55:48>(v3481)
  t224 = extract<47:40>(v3481)
  t225 = extract<39:32>(v3481)
  t226 = extract<31:24>(v3481)
  t227 = extract<23:16>(v3481)
  t228 = extract<15:8>(v3481)
  t229 = extract<63:56>(v3494)
  t230 = extract<55:48>(v3494)
  t231 = extract<47:40>(v3494)
  t232 = extract<39:32>(v3494)
  t233 = extract<31:24>(v3494)
  t234 = extract<23:16>(v3494)
  t235 = extract<15:8>(v3494)
  t236 = extract<63:56>(v3507)
  t237 = extract<55:48>(v3507)
  t238 = extract<47:40>(v3507)
  t239 = extract<39:32>(v3507)
  t240 = extract<31:24>(v3507)
  t241 = extract<23:16>(v3507)
  t242 = extract<15:8>(v3507)
  t243 = extract<63:56>(v6154)
  t244 = extract<55:48>(v6154)
  t245 = extract<47:40>(v6154)
  t246 = extract<39:32>(v6154)
  t247 = extract<31:24>(v6154)
  t248 = extract<23:16>(v6154)
  t249 = extract<15:8>(v6154)
  t250 = extract<63:56>(v6382)
  t251 = extract<55:48>(v6382)
  t252 = extract<47:40>(v6382)
  t253 = extract<39:32>(v6382)
  t254 = extract<31:24>(v6382)
  t255 = extract<23:16>(v6382)
  t256 = extract<15:8>(v6382)
  t257 = extract<63:56>(v6659)
  t258 = extract<55:48>(v6659)
  t259 = extract<47:40>(v6659)
  t260 = extract<39:32>(v6659)
  t261 = extract<31:24>(v6659)
  t262 = extract<23:16>(v6659)
  t263 = extract<15:8>(v6659)
  t264 = extract<31:0>(v6793)
  t265 = (extract<31:0>(v6793) + zext<?>(v6821))
  t266 = (v6827 - (v6811 + zext<?>(v6845)))
  t267 = extract<63:56>(v6876)
  t268 = extract<55:48>(v6876)
  t269 = extract<47:40>(v6876)
  t270 = extract<39:32>(v6876)
  t271 = extract<31:24>(v6876)
  t272 = extract<23:16>(v6876)
  t273 = extract<15:8>(v6876)
  t274 = extract<31:0>(v6752)
  t275 = (v6923 & 0x7fffff)
  t276 = extract<31:0>(v7015)
  t277 = -(v6980)
  t278 = (v7022 + extract<31:0>(v7048))
  t279 = (v7067 & 0x7fffff)
  t280 = (v7067 - v7025)
  t281 = (v7086 - extract<31:0>(v7065))
  t282 = (0x7fffff & v7095)
  t283 = extract<31:0>(v7133)
  t284 = -(v7078)
  t285 = (extract<31:0>(v7015) + extract<31:0>(v7048))
  t286 = (v7167 & 0x7fffff)
  t287 = (extract<31:0>(v7190) & extract<31:0>(v7048))
  t288 = (v7192 | extract<31:0>(v7165))
  t289 = (v7104 - v7078)
  t290 = extract<63:56>(v7238)
  t291 = extract<55:48>(v7238)
  t292 = extract<47:40>(v7238)
  t293 = extract<39:32>(v7238)
  t294 = extract<31:24>(v7238)
  t295 = extract<23:16>(v7238)
  t296 = extract<15:8>(v7238)
  t297 = extract<63:56>(v7251)
  t298 = extract<55:48>(v7251)
  t299 = extract<47:40>(v7251)
  t300 = extract<39:32>(v7251)
  t301 = extract<31:24>(v7251)
  t302 = extract<23:16>(v7251)
  t303 = extract<15:8>(v7251)
  t304 = extract<63:56>(v7275)
  t305 = extract<55:48>(v7275)
  t306 = extract<47:40>(v7275)
  t307 = extract<39:32>(v7275)
  t308 = extract<31:24>(v7275)
  t309 = extract<23:16>(v7275)
  t310 = extract<15:8>(v7275)
  t311 = (v7025 + extract<31:0>(v7065))
  t312 = -(v7305)
  t313 = (v7314 & 0x7fffff)
  t314 = (extract<31:0>(v7337) & extract<31:0>(v7065))
  t315 = (v7339 | extract<31:0>(v7303))
  t316 = (v7347 + v7142)
  t317 = (v7364 + v7200)
  t318 = (v7373 - v7355)
  t319 = extract<63:56>(v7603)
  t320 = extract<55:48>(v7603)
  t321 = extract<47:40>(v7603)
  t322 = extract<39:32>(v7603)
  t323 = extract<31:24>(v7603)
  t324 = extract<23:16>(v7603)
  t325 = extract<15:8>(v7603)
  t326 = extract<63:56>(v7760)
  t327 = extract<55:48>(v7760)
  t328 = extract<47:40>(v7760)
  t329 = extract<39:32>(v7760)
  t330 = extract<31:24>(v7760)
  t331 = extract<23:16>(v7760)
  t332 = extract<15:8>(v7760)
  t333 = extract<63:56>(v8157)
  t334 = extract<55:48>(v8157)
  t335 = extract<47:40>(v8157)
  t336 = extract<39:32>(v8157)
  t337 = extract<31:24>(v8157)
  t338 = extract<23:16>(v8157)
  t339 = extract<15:8>(v8157)
  t340 = extract<63:56>(v8252)
  t341 = extract<55:48>(v8252)
  t342 = extract<47:40>(v8252)
  t343 = extract<39:32>(v8252)
  t344 = extract<31:24>(v8252)
  t345 = extract<23:16>(v8252)
  t346 = extract<15:8>(v8252)
  t347 = extract<63:56>(v8556)
  t348 = extract<55:48>(v8556)
  t349 = extract<47:40>(v8556)
  t350 = extract<39:32>(v8556)
  t351 = extract<31:24>(v8556)
  t352 = extract<23:16>(v8556)
  t353 = extract<15:8>(v8556)
  t354 = extract<63:56>(v8564)
  t355 = extract<55:48>(v8564)
  t356 = extract<47:40>(v8564)
  t357 = extract<39:32>(v8564)
  t358 = extract<31:24>(v8564)
  t359 = extract<23:16>(v8564)
  t360 = extract<15:8>(v8564)
  t361 = extract<63:56>(v8596)
  t362 = extract<55:48>(v8596)
  t363 = extract<47:40>(v8596)
  t364 = extract<39:32>(v8596)
  t365 = extract<31:24>(v8596)
  t366 = extract<23:16>(v8596)
  t367 = extract<15:8>(v8596)
  t368 = extract<63:56>(v8594)
  t369 = extract<55:48>(v8594)
  t370 = extract<47:40>(v8594)
  t371 = extract<39:32>(v8594)
  t372 = extract<31:24>(v8594)
  t373 = extract<23:16>(v8594)
  t374 = extract<15:8>(v8594)
  t375 = extract<7:0>(v8742)
  t376 = (0x2 * extract<7:0>(v8742))
  t377 = (0x3 * extract<7:0>(v8742))
  t378 = (0x4 * extract<7:0>(v8742))
  t379 = (0x5 * extract<7:0>(v8742))
  t380 = (0x6 * extract<7:0>(v8742))
  t381 = (0x7 * extract<7:0>(v8742))
  t382 = (0x8 * extract<7:0>(v8742))
  t383 = (0x9 * extract<7:0>(v8742))
  t384 = (0xa * extract<7:0>(v8742))
  t385 = (0xb * extract<7:0>(v8742))
  t386 = (0xc * extract<7:0>(v8742))
  t387 = (0xd * extract<7:0>(v8742))
  t388 = (0xe * extract<7:0>(v8742))
  t389 = (0xf * extract<7:0>(v8742))
  t390 = (0x10 * extract<7:0>(v8742))
  t391 = (0x11 * extract<7:0>(v8742))
  t392 = (0x12 * extract<7:0>(v8742))
  t393 = (0x13 * extract<7:0>(v8742))
  t394 = (0x14 * extract<7:0>(v8742))
  t395 = (0x15 * extract<7:0>(v8742))
  t396 = (0x16 * extract<7:0>(v8742))
  t397 = (0x17 * extract<7:0>(v8742))
  t398 = (0x18 * extract<7:0>(v8742))
  t399 = (0x19 * extract<7:0>(v8742))
  t400 = (0x1a * extract<7:0>(v8742))
  t401 = (0x1b * extract<7:0>(v8742))
  t402 = (0x1c * extract<7:0>(v8742))
  t403 = (0x1d * extract<7:0>(v8742))
  t404 = (0x1e * extract<7:0>(v8742))
  t405 = (0x1f * extract<7:0>(v8742))
  t406 = (0x20 * extract<7:0>(v8742))
  t407 = (0x21 * extract<7:0>(v8742))
  t408 = (0x22 * extract<7:0>(v8742))
  t409 = (0x23 * extract<7:0>(v8742))
  t410 = (0x24 * extract<7:0>(v8742))
  t411 = (0x25 * extract<7:0>(v8742))
  t412 = (0x26 * extract<7:0>(v8742))
  t413 = (0x27 * extract<7:0>(v8742))
  t414 = (0x28 * extract<7:0>(v8742))
  t415 = (0x29 * extract<7:0>(v8742))
  t416 = (0x2a * extract<7:0>(v8742))
  t417 = (0x2b * extract<7:0>(v8742))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410142c6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d51c41: mov rbp, rsp
    rbp = v2770;

    // 0x140d51c4b: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140d51c53: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140d51c5b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140d51c72: mov r14, rax
    r14 = v2794;

    // 0x140d51c78: mov rdx, rcx
    rdx = v2811;

    // 0x140d51c86: mov rcx, rax
    rcx = v2831;

    // 0x140d51c89: mov r15, rax
    r15 = v2831;

    // 0x140d51ce3: setb bl
    rbx = t1;

    // 0x140d51ce9: or bl, r9b
    rbx = t1;

    // 0x140d51cf6: mov rdx, rsi
    rdx = v2792;

    // 0x140d51d00: sub rax, rcx
    rax = v2984;

    // 0x140d51d06: imul rax, rsi
    rax = v2992;

    // 0x140d51d0d: add r8, rcx
    r8 = v3006;

    // 0x140d51d13: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140d51d4c: mov rax, r14
    rax = v2809;

    // 0x140d51d4f: mov rsi, r14
    rsi = v2809;

    // 0x140d51d52: xor rsi, r11
    rsi = v3078;

    // 0x140d51d59: mov rcx, rsi
    rcx = v3091;

    // 0x140d51d60: mov r9, rsi
    r9 = v3091;

    // 0x140d51d77: mov rdx, r12
    rdx = v2673;

    // 0x140d51d7a: mov r12, rax
    r12 = v3080;

    // 0x140d51d7d: xor r12, r14
    r12 = v3127;

    // 0x140d51d84: mov rcx, r12
    rcx = v3140;

    // 0x140d51d8b: mov rsi, r12
    rsi = v3140;

    // 0x140d51dad: mov r14, rax
    r14 = v3080;

    // 0x140d51db7: xor r14, r11
    r14 = v3191;

    // 0x140d51dbe: mov rcx, r14
    rcx = v3213;

    // 0x140d51dc5: mov r12, r14
    r12 = v3213;

    // 0x140d51df7: mov r9, r15
    r9 = v2835;

    // 0x140d51e00: or r14, rcx
    r14 = v3244;

    // 0x140d51e15: mov r12, rax
    r12 = v3080;

    // 0x140d51e18: xor r12, r14
    r12 = v3326;

    // 0x140d51e1f: mov rcx, r12
    rcx = v3337;

    // 0x140d51e26: mov r13, r12
    r13 = v3337;

    // 0x140d51e37: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x140d51e41: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x140d51e49: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x140d51e59: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x140d51e61: mov rcx, qword ptr [rdx + 0x88]
    rcx = v2058;

    // 0x140d51e6f: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x140d51e7d: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v2053;

    // 0x140d51e8b: mov rcx, qword ptr [rdx + 0x100]
    rcx = v2055;

    // 0x140d51e99: mov rcx, qword ptr [rdx + 0x158]
    rcx = v2059;

    // 0x140d51ea4: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x140d51eff: mov rcx, r15
    rcx = v2835;

    // 0x140d51f02: mov rax, qword ptr [rbp - 0x98]
    rax = v3030;

    // 0x140d51f0c: mov r11, rcx
    r11 = v3597;

    // 0x140d51f1f: mov r13, qword ptr [rbp - 0x28]
    r13 = v2811;

    // 0x140d51f2a: add r8, r14
    r8 = v3631;

    // 0x140d51f2d: imul rbx, r12
    rbx = v3070;

    // 0x140d51f41: mov r8, r9
    r8 = v3291;

    // 0x140d51f4a: mov r15, qword ptr [rbp - 8]
    r15 = v2925;

    // 0x140d51f52: add rbx, r11
    rbx = v3679;

    // 0x140d51f5f: sub r8, r11
    r8 = v3703;

    // 0x140d51f62: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2895;

    // 0x140d51f82: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2792;

    // 0x140d51f86: mov r11, rbx
    r11 = v3747;

    // 0x140d52006: add r8, r11
    r8 = v3876;

    // 0x140d52009: imul rdx, r12
    rdx = v3841;

    // 0x140d5202f: add rcx, rax
    rcx = v3928;

    // 0x140d52036: sub r9, rax
    r9 = v3942;

    // 0x140d52055: mov rax, rbx
    rax = v3747;

    // 0x140d52078: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2837;

    // 0x140d52093: add rdx, r8
    rdx = v4045;

    // 0x140d52096: imul rcx, r12
    rcx = v4004;

    // 0x140d5209a: mov r13, r12
    r13 = v3577;

    // 0x140d520d1: mov r8, r15
    r8 = v3687;

    // 0x140d520d8: add r11, rdi
    r11 = v4096;

    // 0x140d520df: sub rax, rdi
    rax = v4132;

    // 0x140d520ec: mov r15, r10
    r15 = v2796;

    // 0x140d52121: mov rdx, r9
    rdx = v3962;

    // 0x140d52127: sub rdx, rdi
    rdx = v4236;

    // 0x140d52137: add rcx, rdi
    rcx = v4226;

    // 0x140d52151: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3080;

    // 0x140d52158: mov rdi, r10
    rdi = v4282;

    // 0x140d5215b: xor rdi, rdx
    rdi = v4280;

    // 0x140d52162: mov rcx, rdi
    rcx = v4293;

    // 0x140d52169: mov r11, rdi
    r11 = v4293;

    // 0x140d52173: mov r12, rsi
    r12 = v3719;

    // 0x140d5217a: add r9, r8
    r9 = v4272;

    // 0x140d5219f: mov rsi, r10
    rsi = v4282;

    // 0x140d521a2: mov r14, r10
    r14 = v4282;

    // 0x140d521a5: xor rsi, r8
    rsi = v4364;

    // 0x140d521ac: mov rcx, rsi
    rcx = v4377;

    // 0x140d521b3: mov rdi, rsi
    rdi = v4377;

    // 0x140d521ca: mov rbx, r10
    rbx = v4282;

    // 0x140d521cd: xor rbx, r11
    rbx = v4413;

    // 0x140d521d4: mov rcx, rbx
    rcx = v4424;

    // 0x140d521db: mov rsi, rbx
    rsi = v4424;

    // 0x140d521fd: mov r11, r10
    r11 = v4282;

    // 0x140d52200: xor r11, r8
    r11 = v4475;

    // 0x140d52207: mov rcx, r11
    rcx = v4486;

    // 0x140d5220e: mov rbx, r11
    rbx = v4486;

    // 0x140d52225: mov r10, rcx
    r10 = v4517;

    // 0x140d5225b: imul rdx, r13
    rdx = v4356;

    // 0x140d52261: mov rcx, r8
    rcx = v4557;

    // 0x140d52275: mov r11, r14
    r11 = v4368;

    // 0x140d52278: xor r11, r8
    r11 = v4611;

    // 0x140d5227f: mov rcx, r11
    rcx = v4622;

    // 0x140d52286: mov rbx, r11
    rbx = v4622;

    // 0x140d522b8: mov r10, rcx
    r10 = v4693;

    // 0x140d522c9: mov r8, r14
    r8 = v4368;

    // 0x140d522cc: xor r8, rdi
    r8 = v4713;

    // 0x140d522d3: mov rcx, r8
    rcx = v4724;

    // 0x140d522da: mov r11, r8
    r11 = v4724;

    // 0x140d522f5: mov rcx, r11
    rcx = v4764;

    // 0x140d5230c: add rsi, rdx
    rsi = v4589;

    // 0x140d5230f: mov r12, rsi
    r12 = v4806;

    // 0x140d5231c: mov r10, r14
    r10 = v4368;

    // 0x140d5231f: mov rsi, r14
    rsi = v4368;

    // 0x140d52322: xor rsi, rdx
    rsi = v4816;

    // 0x140d52329: mov rcx, rsi
    rcx = v4829;

    // 0x140d52330: mov r14, rsi
    r14 = v4829;

    // 0x140d52344: mov r11, r10
    r11 = v4818;

    // 0x140d52347: xor r11, r8
    r11 = v4858;

    // 0x140d5234e: mov rcx, r11
    rcx = v4869;

    // 0x140d52355: mov rbx, r11
    rbx = v4869;

    // 0x140d5235c: shr rbx, cl
    rbx = v4884;

    // 0x140d5237d: mov r11, rcx
    r11 = v4929;

    // 0x140d52391: mov rsi, r10
    rsi = v4818;

    // 0x140d52394: xor rsi, rdx
    rsi = v4949;

    // 0x140d5239b: mov rcx, rsi
    rcx = v4960;

    // 0x140d523a2: mov r8, rsi
    r8 = v4960;

    // 0x140d523c3: mov r8, rcx
    r8 = v5009;

    // 0x140d523cd: mov rdx, qword ptr [rbp - 8]
    rdx = v2925;

    // 0x140d523f3: lea rsi, [r12 + rdi]
    rsi = v4814;

    // 0x140d523f7: mov r15, r12
    r15 = v4814;

    // 0x140d52419: mov rcx, r11
    rcx = v4936;

    // 0x140d5242c: mov r11, r10
    r11 = v4818;

    // 0x140d5242f: xor r11, r8
    r11 = v5129;

    // 0x140d52436: mov rcx, r11
    rcx = v5140;

    // 0x140d5243d: mov r12, r11
    r12 = v5140;

    // 0x140d52447: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4146;

    // 0x140d5247c: mov rdx, rcx
    rdx = v5233;

    // 0x140d5248d: mov r8, r10
    r8 = v4818;

    // 0x140d52490: xor r8, rax
    r8 = v5253;

    // 0x140d52497: mov rcx, r8
    rcx = v5264;

    // 0x140d5249e: mov r9, r8
    r9 = v5264;

    // 0x140d524b5: sub r9, rdi
    r9 = v5311;

    // 0x140d524b8: sub r9, r13
    r9 = v5319;

    // 0x140d524e1: sub r10, rax
    r10 = v5362;

    // 0x140d524f1: mov rax, qword ptr [rbp - 0xc0]
    rax = v3962;

    // 0x140d524f8: mov r11, rax
    r11 = v5382;

    // 0x140d524fb: xor r11, r9
    r11 = v5380;

    // 0x140d52502: mov rcx, r11
    rcx = v5393;

    // 0x140d52509: mov r8, r11
    r8 = v5393;

    // 0x140d5251d: mov r15, rax
    r15 = v5382;

    // 0x140d52520: xor r15, rbx
    r15 = v5422;

    // 0x140d52527: mov rcx, r15
    rcx = v5433;

    // 0x140d5252e: mov r12, r15
    r12 = v5433;

    // 0x140d52535: shr r12, cl
    r12 = v5448;

    // 0x140d52560: mov r12, rax
    r12 = v5382;

    // 0x140d52563: mov rbx, rax
    rbx = v5382;

    // 0x140d52566: xor rbx, r11
    rbx = v5500;

    // 0x140d5256d: mov rcx, rbx
    rcx = v5513;

    // 0x140d52574: mov r15, rbx
    r15 = v5513;

    // 0x140d52595: mov rax, qword ptr [rbp - 0x88]
    rax = v2796;

    // 0x140d5259e: mov rax, qword ptr [rbp - 0x10]
    rax = v2895;

    // 0x140d525c4: mov r11, r12
    r11 = v5502;

    // 0x140d525c7: xor r11, r9
    r11 = v5615;

    // 0x140d525ce: mov rcx, r11
    rcx = v5626;

    // 0x140d525d5: mov r15, r11
    r15 = v5626;

    // 0x140d52606: mov rdx, r9
    rdx = v5689;

    // 0x140d52613: mov r11, r12
    r11 = v5502;

    // 0x140d52616: xor r11, r9
    r11 = v5698;

    // 0x140d5261d: mov rcx, r11
    rcx = v5709;

    // 0x140d52624: mov rbx, r11
    rbx = v5709;

    // 0x140d5263f: sub rbx, rdi
    rbx = v5756;

    // 0x140d52642: sub rbx, r13
    rbx = v5764;

    // 0x140d52645: sub rbx, r14
    rbx = v5772;

    // 0x140d52648: sub rbx, r10
    rbx = v5780;

    // 0x140d5265f: add rsi, qword ptr [rbp - 0xe0]
    rsi = v5806;

    // 0x140d52666: add rsi, r10
    rsi = v5814;

    // 0x140d5267a: mov r11, rdx
    r11 = v5696;

    // 0x140d5267d: add rax, rcx
    rax = v5832;

    // 0x140d5268e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3390;

    // 0x140d52692: imul rax, rcx
    rax = t2;

    // 0x140d526a0: mov rsi, rcx
    rsi = v5867;

    // 0x140d526a3: imul rsi, r13
    rsi = t3;

    // 0x140d526aa: imul r13, rcx
    r13 = t4;

    // 0x140d526ae: mov r8, qword ptr [rbp - 0x88]
    r8 = v2796;

    // 0x140d526be: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3725;

    // 0x140d526c5: mov rdx, r9
    rdx = v5911;

    // 0x140d526cb: add rdx, rsi
    rdx = v5877;

    // 0x140d526ce: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3577;

    // 0x140d526d5: imul rdx, r10
    rdx = v5922;

    // 0x140d526d9: add rax, rdx
    rax = t5;

    // 0x140d526dc: sub r13, rdx
    r13 = t6;

    // 0x140d526df: sub rsi, rdx
    rsi = t7;

    // 0x140d526e2: mov rdi, r13
    rdi = v5944;

    // 0x140d526ed: mov rbx, r8
    rbx = v5892;

    // 0x140d526f6: mov rdx, r9
    rdx = v5911;

    // 0x140d526fc: add rdx, rsi
    rdx = v5952;

    // 0x140d526ff: sub rdx, rdi
    rdx = v5994;

    // 0x140d52702: mov rcx, rdx
    rcx = v6002;

    // 0x140d52705: mov r15, qword ptr [rbp - 0x18]
    r15 = v5050;

    // 0x140d52711: add rax, r8
    rax = v5936;

    // 0x140d52714: sub r13, r8
    r13 = v5944;

    // 0x140d52717: mov r8, r13
    r8 = v6028;

    // 0x140d5271a: mov r12, qword ptr [rbp - 0x20]
    r12 = v5101;

    // 0x140d52722: sub rdx, rcx
    rdx = v6002;

    // 0x140d52725: sub rdx, r8
    rdx = v6044;

    // 0x140d52728: add rsi, qword ptr [rbp - 0xc8]
    rsi = t8;

    // 0x140d5272f: sub rsi, rdi
    rsi = v6060;

    // 0x140d52732: sub rsi, rcx
    rsi = v6068;

    // 0x140d52735: mov r14, qword ptr [rbp - 8]
    r14 = v5233;

    // 0x140d5273d: sub rsi, r8
    rsi = v6076;

    // 0x140d52744: sub rsi, rdx
    rsi = v6090;

    // 0x140d52747: add rax, rcx
    rax = v6020;

    // 0x140d5274a: mov rdx, r13
    rdx = v6028;

    // 0x140d5274d: sub rdx, rcx
    rdx = v6116;

    // 0x140d52750: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5582;

    // 0x140d5275b: add rax, rsi
    rax = v6108;

    // 0x140d5275e: sub rdx, rsi
    rdx = v6118;

    // 0x140d52761: mov r13, r11
    r13 = v5844;

    // 0x140d52768: add rdx, rax
    rdx = v6132;

    // 0x140d5276f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4671;

    // 0x140d5277d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3403;

    // 0x140d52781: mov r8, qword ptr [rbp - 0x58]
    r8 = v3494;

    // 0x140d52785: sub r8, rdi
    r8 = t9;

    // 0x140d52788: mov rax, qword ptr [rbp - 0x28]
    rax = v2811;

    // 0x140d52795: mov rdx, rax
    rdx = v6205;

    // 0x140d527b0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x140d527b4: sub rcx, rdi
    rcx = t10;

    // 0x140d527b7: add rcx, rax
    rcx = t11;

    // 0x140d527c4: mov rdx, r15
    rdx = v6012;

    // 0x140d527d0: mov r15, r14
    r15 = v6084;

    // 0x140d527d7: mov rax, r8
    rax = v6186;

    // 0x140d527da: imul rax, r11
    rax = v6313;

    // 0x140d527de: sub rcx, rax
    rcx = t12;

    // 0x140d527eb: add r11, rcx
    r11 = t13;

    // 0x140d527f2: add r11, rax
    r11 = v6315;

    // 0x140d527f5: mov rax, rdi
    rax = v6182;

    // 0x140d527f8: add rax, r11
    rax = t14;

    // 0x140d527fb: neg r11
    r11 = t15;

    // 0x140d52806: add r11, rax
    r11 = v6351;

    // 0x140d5281a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3416;

    // 0x140d5282e: mov rax, rcx
    rax = v6422;

    // 0x140d52835: mov r11, rdx
    r11 = v6277;

    // 0x140d52846: mov rdx, rdi
    rdx = v6410;

    // 0x140d52849: sub r14, rax
    r14 = v6440;

    // 0x140d52850: sub rcx, rax
    rcx = v6422;

    // 0x140d52853: sub rcx, r14
    rcx = v6458;

    // 0x140d52856: add r14, rax
    r14 = v6432;

    // 0x140d5285d: add r14, rcx
    r14 = v6482;

    // 0x140d52860: add rdx, r14
    rdx = v6444;

    // 0x140d52863: mov rax, r13
    rax = v6148;

    // 0x140d52866: or rax, r9
    rax = v6126;

    // 0x140d52870: mov r8, rax
    r8 = v6504;

    // 0x140d52873: add r14, rdx
    r14 = v6494;

    // 0x140d52883: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3429;

    // 0x140d52887: sub rdx, rcx
    rdx = t16;

    // 0x140d52894: add rax, rdx
    rax = t17;

    // 0x140d52897: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5209;

    // 0x140d528d4: or rcx, r8
    rcx = v6624;

    // 0x140d528db: imul rax, rcx
    rax = v6554;

    // 0x140d528df: add r9, rax
    r9 = t18;

    // 0x140d528e6: mov rax, r11
    rax = v6436;

    // 0x140d528e9: or rax, r12
    rax = v6038;

    // 0x140d528ec: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4693;

    // 0x140d528f0: or rax, rdi
    rax = v6687;

    // 0x140d528f3: or rax, r10
    rax = v5930;

    // 0x140d528f6: or rax, r15
    rax = v6696;

    // 0x140d528f9: or rax, r8
    rax = v6703;

    // 0x140d52906: imul rcx, rax
    rcx = v6717;

    // 0x140d52917: imul rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x140d52920: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3725;

    // 0x140d52927: mov rax, r15
    rax = v6748;

    // 0x140d5292a: mov r12, qword ptr [rbp - 0x110]
    r12 = v3442;

    // 0x140d52931: or rax, r12
    rax = v6752;

    // 0x140d52934: lea rcx, [r15 + r12]
    rcx = v6752;

    // 0x140d52938: mov rdx, rcx
    rdx = v6761;

    // 0x140d52948: mov rsi, r15
    rsi = v6748;

    // 0x140d5294e: and rdx, rax
    rdx = t19;

    // 0x140d52951: mov r8, r12
    r8 = v6752;

    // 0x140d52954: shr r8, 0x23
    r8 = t20;

    // 0x140d52958: mov r13, r15
    r13 = v6748;

    // 0x140d52962: or ebx, r8d
    rbx = t21;

    // 0x140d52968: adc r13d, r8d
    r13 = t22;

    // 0x140d52971: sbb r13d, ebx
    r13 = t23;

    // 0x140d52974: shl r13, 0x23
    r13 = t24;

    // 0x140d52978: or r13, rcx
    r13 = v6860;

    // 0x140d5297b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3455;

    // 0x140d52982: sub rcx, r13
    rcx = t25;

    // 0x140d5298e: mov rax, qword ptr [rbp - 0x120]
    rax = v3555;

    // 0x140d52995: or rax, qword ptr [rbp - 0x78]
    rax = v3306;

    // 0x140d5299f: or eax, r12d
    rax = t26;

    // 0x140d529a2: lea r8d, [r15 + r12]
    r8 = t27;

    // 0x140d529a6: mov esi, r8d
    rsi = t27;

    // 0x140d529ac: or rdx, rdi
    rdx = v6687;

    // 0x140d529c5: and esi, edx
    rsi = t28;

    // 0x140d529ca: mov r11, r15
    r11 = v6748;

    // 0x140d529d7: mov rax, r12
    rax = v6752;

    // 0x140d529da: shr rax, 0x17
    rax = t29;

    // 0x140d529de: lea r9d, [r11 + rax]
    r9 = t30;

    // 0x140d529e2: or r11d, eax
    r11 = t31;

    // 0x140d529e9: seta dil
    rdi = t32;

    // 0x140d529f2: seta bl
    rbx = t33;

    // 0x140d529f5: add r9d, edi
    r9 = t34;

    // 0x140d529f8: mov esi, r9d
    rsi = t34;

    // 0x140d529fb: and esi, edx
    rsi = t35;

    // 0x140d529fd: sub r9d, r11d
    r9 = t36;

    // 0x140d52a00: sub r9d, ebx
    r9 = t37;

    // 0x140d52a03: and edx, r9d
    rdx = t38;

    // 0x140d52a06: shl r9, 0x17
    r9 = t39;

    // 0x140d52a0a: or r8, r9
    r8 = v7112;

    // 0x140d52a11: shr r12, 0x2e
    r12 = t40;

    // 0x140d52a18: or r9d, r12d
    r9 = t41;

    // 0x140d52a20: seta cl
    rcx = t42;

    // 0x140d52a23: add eax, edi
    rax = t43;

    // 0x140d52a2d: sete r10b
    r10 = t44;

    // 0x140d52a31: and r10d, edi
    r10 = t45;

    // 0x140d52a34: or r10d, ecx
    r10 = t46;

    // 0x140d52a3b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3129;

    // 0x140d52a42: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5846;

    // 0x140d52a49: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6154;

    // 0x140d52a51: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6382;

    // 0x140d52a5d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6659;

    // 0x140d52a65: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6733;

    // 0x140d52a70: mov r14, rcx
    r14 = v7223;

    // 0x140d52a73: seta al
    rax = t47;

    // 0x140d52a76: add r11d, ebx
    r11 = t48;

    // 0x140d52a79: neg r11d
    r11 = t49;

    // 0x140d52a85: sete cl
    rcx = t50;

    // 0x140d52a88: and ecx, ebx
    rcx = t51;

    // 0x140d52a8a: or ecx, eax
    rcx = t52;

    // 0x140d52a8c: add ecx, r9d
    rcx = t53;

    // 0x140d52a8f: add r15d, r12d
    r15 = t54;

    // 0x140d52a92: add r15d, r10d
    r15 = t55;

    // 0x140d52a95: sub r15d, ecx
    r15 = t56;

    // 0x140d52aa2: and rax, r8
    rax = t57;

    // 0x140d52aa5: shl r15, 0x2e
    r15 = t58;

    // 0x140d52aa9: mov r9, qword ptr [rbp - 0x78]
    r9 = v6954;

    // 0x140d52aad: lea rdx, [r9 + r13]
    rdx = v6867;

    // 0x140d52ab1: sub rax, rdx
    rax = t59;

    // 0x140d52ab4: add rax, r15
    rax = t60;

    // 0x140d52ab7: mov rcx, rax
    rcx = v7419;

    // 0x140d52abf: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6876;

    // 0x140d52ac6: sub rdi, r9
    rdi = v7433;

    // 0x140d52ac9: sub rdi, rcx
    rdi = v7435;

    // 0x140d52acc: mov rsi, rdi
    rsi = v7443;

    // 0x140d52acf: mov r8, rdi
    r8 = v7443;

    // 0x140d52ad7: sub rax, rcx
    rax = v7419;

    // 0x140d52ada: sub rax, rsi
    rax = v7459;

    // 0x140d52add: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4106;

    // 0x140d52ae4: sub rdi, r13
    rdi = t61;

    // 0x140d52ae7: sub rdi, r9
    rdi = v7477;

    // 0x140d52aea: mov r10, qword ptr [rbp - 8]
    r10 = v5233;

    // 0x140d52af2: sub rdi, rsi
    rdi = v7485;

    // 0x140d52af5: sub rdi, rcx
    rdi = v7499;

    // 0x140d52af8: sub rdi, rax
    rdi = v7507;

    // 0x140d52b05: add rdi, r9
    rdi = t62;

    // 0x140d52b08: mov r9, rdi
    r9 = v7525;

    // 0x140d52b0b: sub r8, rsi
    r8 = v7453;

    // 0x140d52b0e: sub r8, rax
    r8 = v7535;

    // 0x140d52b11: add rcx, rdx
    rcx = v7409;

    // 0x140d52b14: add rcx, rsi
    rcx = v7551;

    // 0x140d52b17: add rcx, rax
    rcx = v7559;

    // 0x140d52b1a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5582;

    // 0x140d52b25: sub r8, r9
    r8 = v7543;

    // 0x140d52b28: add rcx, r9
    rcx = v7567;

    // 0x140d52b2b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6148;

    // 0x140d52b33: add rcx, r8
    rcx = v7589;

    // 0x140d52b36: mov r12, r14
    r12 = v7301;

    // 0x140d52b4e: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3080;

    // 0x140d52b59: mov r8, qword ptr [rbp - 0x58]
    r8 = v6257;

    // 0x140d52b5d: or r8, r10
    r8 = v7634;

    // 0x140d52b6e: mov rcx, r8
    rcx = v7643;

    // 0x140d52b75: add rcx, rsi
    rcx = v7630;

    // 0x140d52b84: add rdx, qword ptr [rbp - 0x138]
    rdx = v3788;

    // 0x140d52b8b: add rdx, r8
    rdx = v7673;

    // 0x140d52b92: add rax, r8
    rax = v7663;

    // 0x140d52b99: add rcx, rdx
    rcx = v7701;

    // 0x140d52b9c: sub rax, rdx
    rax = v7693;

    // 0x140d52ba3: add rax, rcx
    rax = v7705;

    // 0x140d52bae: mov rax, qword ptr [rbp - 0xc8]
    rax = v3468;

    // 0x140d52bb5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3522;

    // 0x140d52bbc: sub rax, rcx
    rax = v7744;

    // 0x140d52bbf: imul rax, qword ptr [rbp - 0x70]
    rax = v7748;

    // 0x140d52bc4: add rax, rcx
    rax = v7756;

    // 0x140d52bd9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2796;

    // 0x140d52bf6: mov r15, qword ptr [rbp - 0x148]
    r15 = v3481;

    // 0x140d52bfd: mov rdi, r15
    rdi = v7814;

    // 0x140d52c00: and rdi, 0xffffffffffffff00
    rdi = t63;

    // 0x140d52c0b: or r8, rdi
    r8 = t64;

    // 0x140d52c18: imul rsi, r8
    rsi = t65;

    // 0x140d52c26: mov r10, r14
    r10 = v7628;

    // 0x140d52c29: xor r10, r9
    r10 = v7840;

    // 0x140d52c30: mov rcx, r10
    rcx = v7851;

    // 0x140d52c37: mov r11, r10
    r11 = v7851;

    // 0x140d52c4b: imul rbx, r8
    rbx = t66;

    // 0x140d52c60: mov r11, r14
    r11 = v7628;

    // 0x140d52c63: xor r11, r8
    r11 = v7897;

    // 0x140d52c6a: mov rcx, r11
    rcx = v7908;

    // 0x140d52c71: mov r10, r11
    r10 = v7908;

    // 0x140d52c78: shr r10, cl
    r10 = v7923;

    // 0x140d52c91: or rcx, rdi
    rcx = t67;

    // 0x140d52c94: add rcx, rbx
    rcx = t68;

    // 0x140d52c97: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v7979;

    // 0x140d52c9f: add rsi, rcx
    rsi = t69;

    // 0x140d52ca2: sub rbx, rcx
    rbx = t70;

    // 0x140d52ca5: mov r8, r15
    r8 = v7814;

    // 0x140d52ca8: add r8, rbx
    r8 = t71;

    // 0x140d52cab: add rax, rbx
    rax = t72;

    // 0x140d52cae: mov rcx, r8
    rcx = v8009;

    // 0x140d52cb1: mov r9, qword ptr [rbp - 0x80]
    r9 = v4693;

    // 0x140d52cb9: sub rax, rcx
    rax = v8017;

    // 0x140d52cc6: add rdi, rax
    rdi = t73;

    // 0x140d52cc9: add rsi, rcx
    rsi = v7991;

    // 0x140d52ccc: sub r8, rcx
    r8 = v8009;

    // 0x140d52ccf: mov rax, rdi
    rax = v8043;

    // 0x140d52cd2: mov r10, qword ptr [rbp - 0x18]
    r10 = v5050;

    // 0x140d52cda: add rsi, rax
    rsi = v8051;

    // 0x140d52cdd: sub r8, rax
    r8 = v8059;

    // 0x140d52ce0: sub rdi, rax
    rdi = v8043;

    // 0x140d52ce3: mov rax, r8
    rax = v8083;

    // 0x140d52ce6: mov r11, qword ptr [rbp - 0x20]
    r11 = v5101;

    // 0x140d52cee: add rsi, rax
    rsi = v8075;

    // 0x140d52cf1: sub rdi, rax
    rdi = v8091;

    // 0x140d52cf4: sub r8, rax
    r8 = v8083;

    // 0x140d52cf7: mov rbx, qword ptr [rbp - 8]
    rbx = v5233;

    // 0x140d52cff: add rsi, rdi
    rsi = v8107;

    // 0x140d52d02: sub r8, rdi
    r8 = v8123;

    // 0x140d52d0a: add r8, rsi
    r8 = v8137;

    // 0x140d52d15: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3507;

    // 0x140d52d1c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3962;

    // 0x140d52d23: sub rsi, rcx
    rsi = t74;

    // 0x140d52d26: imul rsi, qword ptr [rbp - 0x28]
    rsi = v8180;

    // 0x140d52d2b: sub rdx, rcx
    rdx = t75;

    // 0x140d52d2e: sub rdx, rsi
    rdx = t76;

    // 0x140d52d3b: add rax, rdx
    rax = t77;

    // 0x140d52d42: add rax, rsi
    rax = v8188;

    // 0x140d52d45: add rcx, rax
    rcx = t78;

    // 0x140d52d48: neg rax
    rax = t79;

    // 0x140d52d4b: mov r14, qword ptr [rbp - 0x38]
    r14 = v6148;

    // 0x140d52d53: add rax, rcx
    rax = v8230;

    // 0x140d52d7d: sub rcx, rax
    rcx = v8285;

    // 0x140d52d80: add rax, qword ptr [rbp - 0xd0]
    rax = v3377;

    // 0x140d52d98: add rdx, rcx
    rdx = v8305;

    // 0x140d52dad: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6936;

    // 0x140d52dcd: add rcx, rdx
    rcx = v8350;

    // 0x140d52dd4: sub rdx, rcx
    rdx = v8346;

    // 0x140d52de1: add rsi, rdx
    rsi = v8372;

    // 0x140d52de8: sub rdx, rsi
    rdx = v8364;

    // 0x140d52df5: add rdi, rdx
    rdi = v8394;

    // 0x140d52dfc: sub rdx, rdi
    rdx = v8386;

    // 0x140d52e09: add r8, rdx
    r8 = v8416;

    // 0x140d52e10: sub rdx, r8
    rdx = v8408;

    // 0x140d52e1d: add r9, rdx
    r9 = v8438;

    // 0x140d52e24: add rax, qword ptr [rbp - 0x98]
    rax = v3030;

    // 0x140d52e2b: add rax, rcx
    rax = v8452;

    // 0x140d52e2e: add rax, rsi
    rax = v8460;

    // 0x140d52e31: add rax, rdi
    rax = v8468;

    // 0x140d52e34: add rax, r8
    rax = v8476;

    // 0x140d52e37: add rax, r9
    rax = v8484;

    // 0x140d52e52: pop rbp
    rbp = v2057;

    // 0x14048d502: mov rsp, r12
    rsp = v7611;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7238;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7251;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6525;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7275;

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
    r9 = v7603;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7725;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7760;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8157;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8252;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8550;

    // 0x14014ff7b: mov rax, rcx
    rax = v8544;

    // 0x14014ff88: mov r10, rsi
    r10 = v8678;

    // 0x14014ff8b: imul r10, r8
    r10 = t80;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8686;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t81;

    // 0x14014ff96: mov rcx, r10
    rcx = v8686;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t82;

    // 0x14014ff9d: shr rbx, cl
    rbx = t83;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8600;

    // 0x14014ffa3: xor rbx, r10
    rbx = t84;

    // 0x14014ffa6: imul rbx, r8
    rbx = t85;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t86;

    // 0x14014ffad: shl rax, 0x30
    rax = t87;

    // 0x14014ffb1: or rax, r9
    rax = t88;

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
    rdx = v8742;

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

    // 0x14047cb1d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410142d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410142e8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d51c40: push rbp
    *(uint8_t*)0x7fff001fee37 = t152;
    *(uint8_t*)0x7fff001fee36 = t153;
    *(uint8_t*)0x7fff001fee35 = t154;
    *(uint8_t*)0x7fff001fee34 = t155;
    *(uint8_t*)0x7fff001fee33 = t156;
    *(uint8_t*)0x7fff001fee32 = t157;
    *(uint8_t*)0x7fff001fee31 = t158;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d51c7b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2811;

    // 0x140d51c8f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x140d51cb4: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xdd6f9c699811f936;

    // 0x140d51cbb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2895;

    // 0x140d51ccb: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf50c20c80f4e88fa;

    // 0x140d51cd2: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2925;

    // 0x140d51ce0: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf50c20c80f4e88f9;

    // 0x140d51cf9: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140d51d1b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3030;

    // 0x140d51db0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3080;

    // 0x140d51de6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3180;

    // 0x140d51e03: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3306;

    // 0x140d51e30: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v3129;

    // 0x140d51e3a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x92;
    *(uint8_t*)0x7fff001fed66 = 0xe8;
    *(uint8_t*)0x7fff001fed65 = 0x1d;
    *(uint8_t*)0x7fff001fed64 = 0xd7;
    *(uint8_t*)0x7fff001fed63 = 0x3a;
    *(uint8_t*)0x7fff001fed62 = 0x1a;
    *(uint8_t*)0x7fff001fed61 = 0x60;
    *(uint64_t*)0x7fff001fed60 = v3377;

    // 0x140d51e45: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t180;
    *(uint8_t*)0x7fff001fede6 = t181;
    *(uint8_t*)0x7fff001fede5 = t182;
    *(uint8_t*)0x7fff001fede4 = t183;
    *(uint8_t*)0x7fff001fede3 = t184;
    *(uint8_t*)0x7fff001fede2 = t185;
    *(uint8_t*)0x7fff001fede1 = t186;
    *(uint64_t*)0x7fff001fede0 = v3390;

    // 0x140d51e4d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t187;
    *(uint8_t*)0x7fff001fedd6 = t188;
    *(uint8_t*)0x7fff001fedd5 = t189;
    *(uint8_t*)0x7fff001fedd4 = t190;
    *(uint8_t*)0x7fff001fedd3 = t191;
    *(uint8_t*)0x7fff001fedd2 = t192;
    *(uint8_t*)0x7fff001fedd1 = t193;
    *(uint64_t*)0x7fff001fedd0 = v3403;

    // 0x140d51e55: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3416;

    // 0x140d51e5d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t194;
    *(uint8_t*)0x7fff001fedce = t195;
    *(uint8_t*)0x7fff001fedcd = t196;
    *(uint8_t*)0x7fff001fedcc = t197;
    *(uint8_t*)0x7fff001fedcb = t198;
    *(uint8_t*)0x7fff001fedca = t199;
    *(uint8_t*)0x7fff001fedc9 = t200;
    *(uint64_t*)0x7fff001fedc8 = v3429;

    // 0x140d51e68: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t201;
    *(uint8_t*)0x7fff001fed26 = t202;
    *(uint8_t*)0x7fff001fed25 = t203;
    *(uint8_t*)0x7fff001fed24 = t204;
    *(uint8_t*)0x7fff001fed23 = t205;
    *(uint8_t*)0x7fff001fed22 = t206;
    *(uint8_t*)0x7fff001fed21 = t207;
    *(uint64_t*)0x7fff001fed20 = v3442;

    // 0x140d51e76: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t208;
    *(uint8_t*)0x7fff001feda6 = t209;
    *(uint8_t*)0x7fff001feda5 = t210;
    *(uint8_t*)0x7fff001feda4 = t211;
    *(uint8_t*)0x7fff001feda3 = t212;
    *(uint8_t*)0x7fff001feda2 = t213;
    *(uint8_t*)0x7fff001feda1 = t214;
    *(uint64_t*)0x7fff001feda0 = v3455;

    // 0x140d51e84: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t215;
    *(uint8_t*)0x7fff001fed6e = t216;
    *(uint8_t*)0x7fff001fed6d = t217;
    *(uint8_t*)0x7fff001fed6c = t218;
    *(uint8_t*)0x7fff001fed6b = t219;
    *(uint8_t*)0x7fff001fed6a = t220;
    *(uint8_t*)0x7fff001fed69 = t221;
    *(uint64_t*)0x7fff001fed68 = v3468;

    // 0x140d51e92: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t222;
    *(uint8_t*)0x7fff001fecee = t223;
    *(uint8_t*)0x7fff001feced = t224;
    *(uint8_t*)0x7fff001fecec = t225;
    *(uint8_t*)0x7fff001feceb = t226;
    *(uint8_t*)0x7fff001fecea = t227;
    *(uint8_t*)0x7fff001fece9 = t228;
    *(uint64_t*)0x7fff001fece8 = v3481;

    // 0x140d51ea0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t229;
    *(uint8_t*)0x7fff001fedde = t230;
    *(uint8_t*)0x7fff001feddd = t231;
    *(uint8_t*)0x7fff001feddc = t232;
    *(uint8_t*)0x7fff001feddb = t233;
    *(uint8_t*)0x7fff001fedda = t234;
    *(uint8_t*)0x7fff001fedd9 = t235;
    *(uint64_t*)0x7fff001fedd8 = v3494;

    // 0x140d51eab: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t236;
    *(uint8_t*)0x7fff001fece6 = t237;
    *(uint8_t*)0x7fff001fece5 = t238;
    *(uint8_t*)0x7fff001fece4 = t239;
    *(uint8_t*)0x7fff001fece3 = t240;
    *(uint8_t*)0x7fff001fece2 = t241;
    *(uint8_t*)0x7fff001fece1 = t242;
    *(uint64_t*)0x7fff001fece0 = v3507;

    // 0x140d51ec0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3522;

    // 0x140d51ede: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3555;

    // 0x140d51f6e: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3725;

    // 0x140d51fb6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x16;
    *(uint8_t*)0x7fff001fecfe = 0x39;
    *(uint8_t*)0x7fff001fecfd = 0x30;
    *(uint8_t*)0x7fff001fecfc = 0x52;
    *(uint8_t*)0x7fff001fecfb = 0x4a;
    *(uint8_t*)0x7fff001fecfa = 0xdb;
    *(uint8_t*)0x7fff001fecf9 = 0x66;
    *(uint64_t*)0x7fff001fecf8 = v3788;

    // 0x140d51fc1: mov qword ptr [r8 + r14], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x16;
    *(uint8_t*)0x7fff001fecd6 = 0x39;
    *(uint8_t*)0x7fff001fecd5 = 0x30;
    *(uint8_t*)0x7fff001fecd4 = 0x52;
    *(uint8_t*)0x7fff001fecd3 = 0x4a;
    *(uint8_t*)0x7fff001fecd2 = 0xdb;
    *(uint8_t*)0x7fff001fecd1 = 0x66;
    *(uint64_t*)0x7fff001fecd0 = v3788;

    // 0x140d52041: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3962;

    // 0x140d5209d: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3577;

    // 0x140d520c4: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xd5;
    *(uint8_t*)0x7fff001fed1e = 0xd6;
    *(uint8_t*)0x7fff001fed1d = 0x69;
    *(uint8_t*)0x7fff001fed1c = 0xaf;
    *(uint8_t*)0x7fff001fed1b = 0x9a;
    *(uint8_t*)0x7fff001fed1a = 0x1d;
    *(uint8_t*)0x7fff001fed19 = 0x15;
    *(uint64_t*)0x7fff001fed18 = v4106;

    // 0x140d520db: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4146;

    // 0x140d520ff: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x55;
    *(uint8_t*)0x7fff001fedae = 0xdd;
    *(uint8_t*)0x7fff001fedad = 0x17;
    *(uint8_t*)0x7fff001fedac = 0xf8;
    *(uint8_t*)0x7fff001fedab = 0xcb;
    *(uint8_t*)0x7fff001fedaa = 0x34;
    *(uint8_t*)0x7fff001feda9 = 0xeb;
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x140d52228: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x5a;
    *(uint8_t*)0x7fff001fed2e = 0x4d;
    *(uint8_t*)0x7fff001fed2d = 0x7c;
    *(uint8_t*)0x7fff001fed2c = 0x37;
    *(uint8_t*)0x7fff001fed2b = 0x4a;
    *(uint8_t*)0x7fff001fed2a = 0x7e;
    *(uint8_t*)0x7fff001fed29 = 0x2;
    *(uint64_t*)0x7fff001fed28 = v4517;

    // 0x140d52246: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4557;

    // 0x140d522a7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x9f;
    *(uint8_t*)0x7fff001fed36 = 0x5f;
    *(uint8_t*)0x7fff001fed35 = 0x28;
    *(uint8_t*)0x7fff001fed34 = 0x68;
    *(uint8_t*)0x7fff001fed33 = 0x34;
    *(uint8_t*)0x7fff001fed32 = 0x13;
    *(uint8_t*)0x7fff001fed31 = 0x34;
    *(uint64_t*)0x7fff001fed30 = v4671;

    // 0x140d522bb: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4693;

    // 0x140d522ee: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0xc2;
    *(uint8_t*)0x7fff001fed0e = 0xd6;
    *(uint8_t*)0x7fff001fed0d = 0xe6;
    *(uint8_t*)0x7fff001fed0c = 0xcc;
    *(uint8_t*)0x7fff001fed0b = 0x57;
    *(uint8_t*)0x7fff001fed0a = 0xc;
    *(uint8_t*)0x7fff001fed09 = 0x39;
    *(uint64_t*)0x7fff001fed08 = v4764;

    // 0x140d52380: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x44;
    *(uint8_t*)0x7fff001fed3e = 0x66;
    *(uint8_t*)0x7fff001fed3d = 0xa3;
    *(uint8_t*)0x7fff001fed3c = 0xf1;
    *(uint8_t*)0x7fff001fed3b = 0x3c;
    *(uint8_t*)0x7fff001fed3a = 0x1e;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4929;

    // 0x140d523c6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x99;
    *(uint8_t*)0x7fff001fed46 = 0x13;
    *(uint8_t*)0x7fff001fed45 = 0x6a;
    *(uint8_t*)0x7fff001fed44 = 0x2f;
    *(uint8_t*)0x7fff001fed43 = 0x6d;
    *(uint8_t*)0x7fff001fed42 = 0xaa;
    *(uint8_t*)0x7fff001fed41 = 0xb0;
    *(uint64_t*)0x7fff001fed40 = v5009;

    // 0x140d523e6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5050;

    // 0x140d523fa: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0xc1;
    *(uint8_t*)0x7fff001fed5e = 0x87;
    *(uint8_t*)0x7fff001fed5d = 0xe5;
    *(uint8_t*)0x7fff001fed5c = 0x82;
    *(uint8_t*)0x7fff001fed5b = 0x2e;
    *(uint8_t*)0x7fff001fed5a = 0x7a;
    *(uint8_t*)0x7fff001fed59 = 0x6a;
    *(uint64_t*)0x7fff001fed58 = v4814;

    // 0x140d52411: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5101;

    // 0x140d5244b: mov qword ptr [rax + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4328;

    // 0x140d52468: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x5;
    *(uint8_t*)0x7fff001fed4e = 0x9e;
    *(uint8_t*)0x7fff001fed4d = 0xad;
    *(uint8_t*)0x7fff001fed4c = 0x80;
    *(uint8_t*)0x7fff001fed4b = 0x50;
    *(uint8_t*)0x7fff001fed4a = 0xbb;
    *(uint8_t*)0x7fff001fed49 = 0x1e;
    *(uint64_t*)0x7fff001fed48 = v5209;

    // 0x140d5247f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5233;

    // 0x140d524d0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5349;

    // 0x140d525a7: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5582;

    // 0x140d525f3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x196bd0e5ab935ff0;

    // 0x140d52680: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xa5;
    *(uint8_t*)0x7fff001fee26 = 0x99;
    *(uint8_t*)0x7fff001fee25 = 0x51;
    *(uint8_t*)0x7fff001fee24 = 0x74;
    *(uint8_t*)0x7fff001fee23 = 0xb9;
    *(uint8_t*)0x7fff001fee22 = 0xbd;
    *(uint8_t*)0x7fff001fee21 = 0x69;
    *(uint64_t*)0x7fff001fee20 = v5846;

    // 0x140d5276b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t243;
    *(uint8_t*)0x7fff001fede6 = t244;
    *(uint8_t*)0x7fff001fede5 = t245;
    *(uint8_t*)0x7fff001fede4 = t246;
    *(uint8_t*)0x7fff001fede3 = t247;
    *(uint8_t*)0x7fff001fede2 = t248;
    *(uint8_t*)0x7fff001fede1 = t249;
    *(uint64_t*)0x7fff001fede0 = v6154;

    // 0x140d527bd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6257;

    // 0x140d527d3: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6293;

    // 0x140d52802: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6148;

    // 0x140d52809: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t250;
    *(uint8_t*)0x7fff001fedd6 = t251;
    *(uint8_t*)0x7fff001fedd5 = t252;
    *(uint8_t*)0x7fff001fedd4 = t253;
    *(uint8_t*)0x7fff001fedd3 = t254;
    *(uint8_t*)0x7fff001fedd2 = t255;
    *(uint8_t*)0x7fff001fedd1 = t256;
    *(uint64_t*)0x7fff001fedd0 = v6382;

    // 0x140d528d0: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6523;

    // 0x140d528d7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6637;

    // 0x140d528e2: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t257;
    *(uint8_t*)0x7fff001fedce = t258;
    *(uint8_t*)0x7fff001fedcd = t259;
    *(uint8_t*)0x7fff001fedcc = t260;
    *(uint8_t*)0x7fff001fedcb = t261;
    *(uint8_t*)0x7fff001fedca = t262;
    *(uint8_t*)0x7fff001fedc9 = t263;
    *(uint64_t*)0x7fff001fedc8 = v6659;

    // 0x140d5291c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v6733;

    // 0x140d52962: or ebx, r8d
    *(bytes<0>*)<sym> = t264;

    // 0x140d52965: cmp rdx, rsi
    *(bytes<0>*)<sym> = v6784;

    // 0x140d52968: adc r13d, r8d
    *(bytes<0>*)<sym> = t265;

    // 0x140d5296e: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6784;

    // 0x140d52971: sbb r13d, ebx
    *(bytes<0>*)<sym> = t266;

    // 0x140d52985: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t267;
    *(uint8_t*)0x7fff001feda6 = t268;
    *(uint8_t*)0x7fff001feda5 = t269;
    *(uint8_t*)0x7fff001feda4 = t270;
    *(uint8_t*)0x7fff001feda3 = t271;
    *(uint8_t*)0x7fff001feda2 = t272;
    *(uint8_t*)0x7fff001feda1 = t273;
    *(uint64_t*)0x7fff001feda0 = v6876;

    // 0x140d5299f: or eax, r12d
    *(bytes<0>*)<sym> = t274;

    // 0x140d529a2: lea r8d, [r15 + r12]
    *(bytes<0>*)<sym> = t274;

    // 0x140d529af: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6936;

    // 0x140d529b7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6954;

    // 0x140d529c5: and esi, edx
    *(bytes<0>*)<sym> = t275;

    // 0x140d529de: lea r9d, [r11 + rax]
    *(bytes<0>*)<sym> = t276;

    // 0x140d529e2: or r11d, eax
    *(bytes<0>*)<sym> = t276;

    // 0x140d529e7: cmp ebx, esi
    *(bytes<0>*)<sym> = t277;

    // 0x140d529ef: cmp r8d, esi
    *(bytes<0>*)<sym> = t277;

    // 0x140d529f5: add r9d, edi
    *(bytes<0>*)<sym> = t278;

    // 0x140d529fb: and esi, edx
    *(bytes<0>*)<sym> = t279;

    // 0x140d529fd: sub r9d, r11d
    *(bytes<0>*)<sym> = t280;

    // 0x140d52a00: sub r9d, ebx
    *(bytes<0>*)<sym> = t281;

    // 0x140d52a03: and edx, r9d
    *(bytes<0>*)<sym> = t282;

    // 0x140d52a18: or r9d, r12d
    *(bytes<0>*)<sym> = t283;

    // 0x140d52a1d: cmp r10d, esi
    *(bytes<0>*)<sym> = t284;

    // 0x140d52a23: add eax, edi
    *(bytes<0>*)<sym> = t285;

    // 0x140d52a28: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t286;

    // 0x140d52a31: and r10d, edi
    *(bytes<0>*)<sym> = t287;

    // 0x140d52a34: or r10d, ecx
    *(bytes<0>*)<sym> = t288;

    // 0x140d52a39: cmp edx, esi
    *(bytes<0>*)<sym> = t289;

    // 0x140d52a46: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0xa5;
    *(uint8_t*)0x7fff001fee46 = 0x99;
    *(uint8_t*)0x7fff001fee45 = 0x51;
    *(uint8_t*)0x7fff001fee44 = 0x74;
    *(uint8_t*)0x7fff001fee43 = 0xb9;
    *(uint8_t*)0x7fff001fee42 = 0xbd;
    *(uint8_t*)0x7fff001fee41 = 0x69;
    *(uint64_t*)0x7fff001fee40 = v7225;

    // 0x140d52a4d: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
    *(uint64_t*)0x7fff001fee48 = v7238;

    // 0x140d52a55: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
    *(uint64_t*)0x7fff001fee70 = v7251;

    // 0x140d52a59: mov qword ptr [rcx + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6525;

    // 0x140d52a61: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
    *(uint64_t*)0x7fff001fee90 = v7275;

    // 0x140d52a69: mov qword ptr [rcx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7288;

    // 0x140d52a76: add r11d, ebx
    *(bytes<0>*)<sym> = t311;

    // 0x140d52a79: neg r11d
    *(bytes<0>*)<sym> = t312;

    // 0x140d52a7e: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t313;

    // 0x140d52a88: and ecx, ebx
    *(bytes<0>*)<sym> = t314;

    // 0x140d52a8a: or ecx, eax
    *(bytes<0>*)<sym> = t315;

    // 0x140d52a8c: add ecx, r9d
    *(bytes<0>*)<sym> = t316;

    // 0x140d52a8f: add r15d, r12d
    *(bytes<0>*)<sym> = t283;

    // 0x140d52a92: add r15d, r10d
    *(bytes<0>*)<sym> = t317;

    // 0x140d52a95: sub r15d, ecx
    *(bytes<0>*)<sym> = t318;

    // 0x140d52b39: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t319;
    *(uint8_t*)0x7fff001fef2e = t320;
    *(uint8_t*)0x7fff001fef2d = t321;
    *(uint8_t*)0x7fff001fef2c = t322;
    *(uint8_t*)0x7fff001fef2b = t323;
    *(uint8_t*)0x7fff001fef2a = t324;
    *(uint8_t*)0x7fff001fef29 = t325;
    *(uint64_t*)0x7fff001fef28 = v7603;

    // 0x140d52ba6: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7725;

    // 0x140d52bc7: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t326;
    *(uint8_t*)0x7fff001fef3e = t327;
    *(uint8_t*)0x7fff001fef3d = t328;
    *(uint8_t*)0x7fff001fef3c = t329;
    *(uint8_t*)0x7fff001fef3b = t330;
    *(uint8_t*)0x7fff001fef3a = t331;
    *(uint8_t*)0x7fff001fef39 = t332;
    *(uint64_t*)0x7fff001fef38 = v7760;

    // 0x140d52d0d: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t333;
    *(uint8_t*)0x7fff001fef46 = t334;
    *(uint8_t*)0x7fff001fef45 = t335;
    *(uint8_t*)0x7fff001fef44 = t336;
    *(uint8_t*)0x7fff001fef43 = t337;
    *(uint8_t*)0x7fff001fef42 = t338;
    *(uint8_t*)0x7fff001fef41 = t339;
    *(uint64_t*)0x7fff001fef40 = v8157;

    // 0x140d52d56: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t340;
    *(uint8_t*)0x7fff001fefb6 = t341;
    *(uint8_t*)0x7fff001fefb5 = t342;
    *(uint8_t*)0x7fff001fefb4 = t343;
    *(uint8_t*)0x7fff001fefb3 = t344;
    *(uint8_t*)0x7fff001fefb2 = t345;
    *(uint8_t*)0x7fff001fefb1 = t346;
    *(uint64_t*)0x7fff001fefb0 = v8252;

    // 0x140d52d9b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8317;

    // 0x14048d505: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x14048d50a;

    // 0x14048d512: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x14048d516;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t347;
    *(uint8_t*)0x7fff001feff6 = t348;
    *(uint8_t*)0x7fff001feff5 = t349;
    *(uint8_t*)0x7fff001feff4 = t350;
    *(uint8_t*)0x7fff001feff3 = t351;
    *(uint8_t*)0x7fff001feff2 = t352;
    *(uint8_t*)0x7fff001feff1 = t353;
    *(uint64_t*)0x7fff001feff0 = v8556;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t354;
    *(uint8_t*)0x7fff001fefee = t355;
    *(uint8_t*)0x7fff001fefed = t356;
    *(uint8_t*)0x7fff001fefec = t357;
    *(uint8_t*)0x7fff001fefeb = t358;
    *(uint8_t*)0x7fff001fefea = t359;
    *(uint8_t*)0x7fff001fefe9 = t360;
    *(uint64_t*)0x7fff001fefe8 = v8564;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t361;
    *(uint8_t*)0x7fff001fefe6 = t362;
    *(uint8_t*)0x7fff001fefe5 = t363;
    *(uint8_t*)0x7fff001fefe4 = t364;
    *(uint8_t*)0x7fff001fefe3 = t365;
    *(uint8_t*)0x7fff001fefe2 = t366;
    *(uint8_t*)0x7fff001fefe1 = t367;
    *(uint64_t*)0x7fff001fefe0 = v8596;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t368;
    *(uint8_t*)0x7fff001fefde = t369;
    *(uint8_t*)0x7fff001fefdd = t370;
    *(uint8_t*)0x7fff001fefdc = t371;
    *(uint8_t*)0x7fff001fefdb = t372;
    *(uint8_t*)0x7fff001fefda = t373;
    *(uint8_t*)0x7fff001fefd9 = t374;
    *(uint64_t*)0x7fff001fefd8 = v8594;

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
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;
```
