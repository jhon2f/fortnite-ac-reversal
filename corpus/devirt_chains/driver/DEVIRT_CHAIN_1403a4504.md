# Devirtualized pseudocode — chain driver_1403a4504

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a4504` |
| seed | `0xfe20a69bbc032f08` |
| insns_emulated | `3192` |
| expected_insns | `1105` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa0a2e446f6b2afb4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1058 |
| raw mem_writes | 5259 |
| stmts after lifting | 2405 |
| constant-only writes before fold | 1493 |
| constant-only writes after fold  | 1493 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 774 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.12 |

## Final register state (meta.final_regs)

```
   rax = 0x2197fb1752c4d5c8
   rcx = 0xdac5816b498168c9
   rdx = 0xa0a2e446f6b2a018
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xa0a2e446f6b2afb6
```

## CSE common sub-expressions

```
    t1 = (v3883 ^ v2403)
    t2 = -(v4112)
    t3 = (v4170 + v4151)
    t4 = (v6168 ^ v6164)
    t5 = (v6170 * v6164)
    t6 = (v6181 >> 0x3c)
    t7 = (v6190 >> 0x20)
    t8 = (v6192 >> (zext<64>(extract<7:0>(v6183)) & 0x3f))
    t9 = (v6199 ^ v6177)
   t10 = (v6216 * v6164)
   t11 = (v6229 ^ v6227)
   t12 = (v6231 * v6227)
   t13 = (v6242 >> 0x3c)
   t14 = (v6251 >> 0x20)
   t15 = (v6253 >> (zext<64>(extract<7:0>(v6244)) & 0x3f))
   t16 = (v6260 ^ v6238)
   t17 = (v6267 * v6227)
   t18 = (v6223 ^ v6274)
   t19 = (v6285 ^ v6278)
   t20 = (v6296 ^ v6294)
   t21 = (v6298 * v6294)
   t22 = (v6309 >> 0x3c)
   t23 = (v6318 >> 0x20)
   t24 = (v6320 >> (zext<64>(extract<7:0>(v6311)) & 0x3f))
   t25 = (v6327 ^ v6305)
   t26 = (v6334 * v6294)
   t27 = (v6341 ^ v6274)
   t28 = (v6354 ^ v6352)
   t29 = (v6356 * v6352)
   t30 = (v6367 >> 0x3c)
   t31 = (v6376 >> 0x20)
   t32 = (v6378 >> (zext<64>(extract<7:0>(v6369)) & 0x3f))
   t33 = (v6392 ^ v6345)
   t34 = (v6394 | v6287)
   t35 = (v6385 ^ v6363)
   t36 = (v6408 * v6352)
   t37 = (v6415 ^ v6274)
   t38 = (v6426 ^ v6419)
   t39 = (v6428 | v6401)
   t40 = concat(0x0, ((v6496 == 1) ? 0x1 : 0x0))
   t41 = (v6166 ^ v6511)
   t42 = (v6513 * v6511)
   t43 = (v6524 >> 0x3c)
   t44 = (v6533 >> 0x20)
   t45 = (v6535 >> (zext<64>(extract<7:0>(v6526)) & 0x3f))
   t46 = (v6542 ^ v6520)
   t47 = (v6549 * v6511)
   t48 = (v6556 ^ v6274)
   t49 = (v6612 + v6604)
   t50 = (v6782 * v6789)
   t51 = (v6789 + v6717)
   t52 = (v6791 + v6717)
   t53 = (v6923 - v6897)
   t54 = (v6897 * v6909)
   t55 = zext<?>(v7283)
   t56 = zext<?>(v7291)
   t57 = zext<?>(v7304)
   t58 = zext<?>(v7309)
   t59 = zext<?>(v7317)
   t60 = (v7332 >> 0x19)
   t61 = zext<?>(v7343)
   t62 = zext<?>(v7346)
   t63 = zext<?>(v7363)
   t64 = zext<?>(v7366)
   t65 = concat(0x0, (((~(v7400) & ~(v7404)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v7418)
   t67 = zext<?>(v7434)
   t68 = zext<?>(v7443)
   t69 = (v7435 << 0x19)
   t70 = (v7334 >> 0x32)
   t71 = zext<?>(v7503)
   t72 = concat(0x0, (((~(v7592) & ~(v7596)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v7650)
   t74 = zext<?>(v7659)
   t75 = concat(0x0, ((v7680 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v7684)
   t77 = zext<?>(v7692)
   t78 = zext<?>(v7700)
   t79 = zext<?>(v7711)
   t80 = zext<?>(v7728)
   t81 = (v7458 & v7737)
   t82 = (v7729 << 0x32)
   t83 = (v7739 | v7746)
   t84 = (v7944 - v7753)
   t85 = (v7954 + v7753)
   t86 = (v8040 * v8042)
   t87 = (v8100 - v8094)
   t88 = (v8086 - v8094)
   t89 = (v8205 + v8227)
   t90 = (v8243 * v8227)
   t91 = (v8250 + v8205)
   t92 = (v8321 - v8319)
   t93 = (v8331 + v8323)
   t94 = (v8620 * v8618)
   t95 = (v8626 >> 0x20)
   t96 = (v8635 >> 0x3c)
   t97 = (v8628 >> (zext<64>(extract<7:0>(v8637)) & 0x3f))
   t98 = (v8644 ^ v8622)
   t99 = (v8651 * v8618)
  t100 = (v8658 ^ v8616)
  t101 = concat(extract<63:8>(v8556), vip_ctx_208)
  t102 = (v8673 * v8662)
  t103 = (v8679 ^ v8616)
  t104 = (v8681 ^ v8675)
  t105 = (v8695 * v8662)
  t106 = (v8701 - v8697)
  t107 = extract<63:56>(v2048)
  t108 = extract<55:48>(v2048)
  t109 = extract<47:40>(v2048)
  t110 = extract<39:32>(v2048)
  t111 = extract<31:24>(v2048)
  t112 = extract<23:16>(v2048)
  t113 = extract<15:8>(v2048)
  t114 = extract<63:56>(v2050)
  t115 = extract<55:48>(v2050)
  t116 = extract<47:40>(v2050)
  t117 = extract<39:32>(v2050)
  t118 = extract<31:24>(v2050)
  t119 = extract<23:16>(v2050)
  t120 = extract<15:8>(v2050)
  t121 = extract<63:56>(v2054)
  t122 = extract<55:48>(v2054)
  t123 = extract<47:40>(v2054)
  t124 = extract<39:32>(v2054)
  t125 = extract<31:24>(v2054)
  t126 = extract<23:16>(v2054)
  t127 = extract<15:8>(v2054)
  t128 = extract<63:56>(v2058)
  t129 = extract<55:48>(v2058)
  t130 = extract<47:40>(v2058)
  t131 = extract<39:32>(v2058)
  t132 = extract<31:24>(v2058)
  t133 = extract<23:16>(v2058)
  t134 = extract<15:8>(v2058)
  t135 = extract<63:56>(v2056)
  t136 = extract<55:48>(v2056)
  t137 = extract<47:40>(v2056)
  t138 = extract<39:32>(v2056)
  t139 = extract<31:24>(v2056)
  t140 = extract<23:16>(v2056)
  t141 = extract<15:8>(v2056)
  t142 = extract<63:56>(v2051)
  t143 = extract<55:48>(v2051)
  t144 = extract<47:40>(v2051)
  t145 = extract<39:32>(v2051)
  t146 = extract<31:24>(v2051)
  t147 = extract<23:16>(v2051)
  t148 = extract<15:8>(v2051)
  t149 = extract<63:56>(v2053)
  t150 = extract<55:48>(v2053)
  t151 = extract<47:40>(v2053)
  t152 = extract<39:32>(v2053)
  t153 = extract<31:24>(v2053)
  t154 = extract<23:16>(v2053)
  t155 = extract<15:8>(v2053)
  t156 = extract<63:56>(v2055)
  t157 = extract<55:48>(v2055)
  t158 = extract<47:40>(v2055)
  t159 = extract<39:32>(v2055)
  t160 = extract<31:24>(v2055)
  t161 = extract<23:16>(v2055)
  t162 = extract<15:8>(v2055)
  t163 = extract<63:56>(v2057)
  t164 = extract<55:48>(v2057)
  t165 = extract<47:40>(v2057)
  t166 = extract<39:32>(v2057)
  t167 = extract<31:24>(v2057)
  t168 = extract<23:16>(v2057)
  t169 = extract<15:8>(v2057)
  t170 = extract<63:56>(v2403)
  t171 = extract<55:48>(v2403)
  t172 = extract<47:40>(v2403)
  t173 = extract<39:32>(v2403)
  t174 = extract<31:24>(v2403)
  t175 = extract<23:16>(v2403)
  t176 = extract<15:8>(v2403)
  t177 = extract<63:56>(v2059)
  t178 = extract<55:48>(v2059)
  t179 = extract<47:40>(v2059)
  t180 = extract<39:32>(v2059)
  t181 = extract<31:24>(v2059)
  t182 = extract<23:16>(v2059)
  t183 = extract<15:8>(v2059)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v4112)
  t192 = extract<55:48>(v4112)
  t193 = extract<47:40>(v4112)
  t194 = extract<39:32>(v4112)
  t195 = extract<31:24>(v4112)
  t196 = extract<23:16>(v4112)
  t197 = extract<15:8>(v4112)
  t198 = extract<63:56>(v4151)
  t199 = extract<55:48>(v4151)
  t200 = extract<47:40>(v4151)
  t201 = extract<39:32>(v4151)
  t202 = extract<31:24>(v4151)
  t203 = extract<23:16>(v4151)
  t204 = extract<15:8>(v4151)
  t205 = extract<63:56>(v4172)
  t206 = extract<55:48>(v4172)
  t207 = extract<47:40>(v4172)
  t208 = extract<39:32>(v4172)
  t209 = extract<31:24>(v4172)
  t210 = extract<23:16>(v4172)
  t211 = extract<15:8>(v4172)
  t212 = extract<63:56>(v4855)
  t213 = extract<55:48>(v4855)
  t214 = extract<47:40>(v4855)
  t215 = extract<39:32>(v4855)
  t216 = extract<31:24>(v4855)
  t217 = extract<23:16>(v4855)
  t218 = extract<15:8>(v4855)
  t219 = extract<63:56>(v4881)
  t220 = extract<55:48>(v4881)
  t221 = extract<47:40>(v4881)
  t222 = extract<39:32>(v4881)
  t223 = extract<31:24>(v4881)
  t224 = extract<23:16>(v4881)
  t225 = extract<15:8>(v4881)
  t226 = extract<63:56>(v4894)
  t227 = extract<55:48>(v4894)
  t228 = extract<47:40>(v4894)
  t229 = extract<39:32>(v4894)
  t230 = extract<31:24>(v4894)
  t231 = extract<23:16>(v4894)
  t232 = extract<15:8>(v4894)
  t233 = extract<63:56>(v4907)
  t234 = extract<55:48>(v4907)
  t235 = extract<47:40>(v4907)
  t236 = extract<39:32>(v4907)
  t237 = extract<31:24>(v4907)
  t238 = extract<23:16>(v4907)
  t239 = extract<15:8>(v4907)
  t240 = extract<63:56>(v4920)
  t241 = extract<55:48>(v4920)
  t242 = extract<47:40>(v4920)
  t243 = extract<39:32>(v4920)
  t244 = extract<31:24>(v4920)
  t245 = extract<23:16>(v4920)
  t246 = extract<15:8>(v4920)
  t247 = extract<63:56>(v4933)
  t248 = extract<55:48>(v4933)
  t249 = extract<47:40>(v4933)
  t250 = extract<39:32>(v4933)
  t251 = extract<31:24>(v4933)
  t252 = extract<23:16>(v4933)
  t253 = extract<15:8>(v4933)
  t254 = extract<63:56>(v4946)
  t255 = extract<55:48>(v4946)
  t256 = extract<47:40>(v4946)
  t257 = extract<39:32>(v4946)
  t258 = extract<31:24>(v4946)
  t259 = extract<23:16>(v4946)
  t260 = extract<15:8>(v4946)
  t261 = extract<63:56>(v4959)
  t262 = extract<55:48>(v4959)
  t263 = extract<47:40>(v4959)
  t264 = extract<39:32>(v4959)
  t265 = extract<31:24>(v4959)
  t266 = extract<23:16>(v4959)
  t267 = extract<15:8>(v4959)
  t268 = extract<63:56>(v6560)
  t269 = extract<55:48>(v6560)
  t270 = extract<47:40>(v6560)
  t271 = extract<39:32>(v6560)
  t272 = extract<31:24>(v6560)
  t273 = extract<23:16>(v6560)
  t274 = extract<15:8>(v6560)
  t275 = extract<63:56>(v7059)
  t276 = extract<55:48>(v7059)
  t277 = extract<47:40>(v7059)
  t278 = extract<39:32>(v7059)
  t279 = extract<31:24>(v7059)
  t280 = extract<23:16>(v7059)
  t281 = extract<15:8>(v7059)
  t282 = extract<31:0>(v7281)
  t283 = (v7304 & 0x1ffffff)
  t284 = (v7291 & 0x1ffffff)
  t285 = extract<31:0>(v7336)
  t286 = (v7343 & 0x1ffffff)
  t287 = -(v7317)
  t288 = (v7363 & 0x1ffffff)
  t289 = -(extract<31:0>(v7406))
  t290 = (0x1ffffff & v7434)
  t291 = extract<63:56>(v7483)
  t292 = extract<55:48>(v7483)
  t293 = extract<47:40>(v7483)
  t294 = extract<39:32>(v7483)
  t295 = extract<31:24>(v7483)
  t296 = extract<23:16>(v7483)
  t297 = extract<15:8>(v7483)
  t298 = extract<31:0>(v7483)
  t299 = (v7443 - v7418)
  t300 = extract<63:56>(v6885)
  t301 = extract<55:48>(v6885)
  t302 = extract<47:40>(v6885)
  t303 = extract<39:32>(v6885)
  t304 = extract<31:24>(v6885)
  t305 = extract<23:16>(v6885)
  t306 = extract<15:8>(v6885)
  t307 = extract<63:56>(v7624)
  t308 = extract<55:48>(v7624)
  t309 = extract<47:40>(v7624)
  t310 = extract<39:32>(v7624)
  t311 = extract<31:24>(v7624)
  t312 = extract<23:16>(v7624)
  t313 = extract<15:8>(v7624)
  t314 = (v7366 + extract<31:0>(v7406))
  t315 = -(v7650)
  t316 = (v7659 & 0x1ffffff)
  t317 = (extract<31:0>(v7682) & extract<31:0>(v7406))
  t318 = (v7684 | extract<31:0>(v7648))
  t319 = (v7692 + v7503)
  t320 = (v7711 - v7700)
  t321 = extract<63:56>(v7958)
  t322 = extract<55:48>(v7958)
  t323 = extract<47:40>(v7958)
  t324 = extract<39:32>(v7958)
  t325 = extract<31:24>(v7958)
  t326 = extract<23:16>(v7958)
  t327 = extract<15:8>(v7958)
  t328 = extract<63:56>(v8052)
  t329 = extract<55:48>(v8052)
  t330 = extract<47:40>(v8052)
  t331 = extract<39:32>(v8052)
  t332 = extract<31:24>(v8052)
  t333 = extract<23:16>(v8052)
  t334 = extract<15:8>(v8052)
  t335 = extract<63:56>(v8156)
  t336 = extract<55:48>(v8156)
  t337 = extract<47:40>(v8156)
  t338 = extract<39:32>(v8156)
  t339 = extract<31:24>(v8156)
  t340 = extract<23:16>(v8156)
  t341 = extract<15:8>(v8156)
  t342 = extract<63:56>(v8526)
  t343 = extract<55:48>(v8526)
  t344 = extract<47:40>(v8526)
  t345 = extract<39:32>(v8526)
  t346 = extract<31:24>(v8526)
  t347 = extract<23:16>(v8526)
  t348 = extract<15:8>(v8526)
  t349 = extract<63:56>(v8556)
  t350 = extract<55:48>(v8556)
  t351 = extract<47:40>(v8556)
  t352 = extract<39:32>(v8556)
  t353 = extract<31:24>(v8556)
  t354 = extract<23:16>(v8556)
  t355 = extract<15:8>(v8556)
  t356 = extract<7:0>(v8697)
  t357 = (0x2 * extract<7:0>(v8697))
  t358 = (0x3 * extract<7:0>(v8697))
  t359 = (0x4 * extract<7:0>(v8697))
  t360 = (0x5 * extract<7:0>(v8697))
  t361 = (0x6 * extract<7:0>(v8697))
  t362 = (0x7 * extract<7:0>(v8697))
  t363 = (0x8 * extract<7:0>(v8697))
  t364 = (0x9 * extract<7:0>(v8697))
  t365 = (0xa * extract<7:0>(v8697))
  t366 = (0xb * extract<7:0>(v8697))
  t367 = (0xc * extract<7:0>(v8697))
  t368 = (0xd * extract<7:0>(v8697))
  t369 = (0xe * extract<7:0>(v8697))
  t370 = (0xf * extract<7:0>(v8697))
  t371 = (0x10 * extract<7:0>(v8697))
  t372 = (0x11 * extract<7:0>(v8697))
  t373 = (0x12 * extract<7:0>(v8697))
  t374 = (0x13 * extract<7:0>(v8697))
  t375 = (0x14 * extract<7:0>(v8697))
  t376 = (0x15 * extract<7:0>(v8697))
  t377 = (0x16 * extract<7:0>(v8697))
  t378 = (0x17 * extract<7:0>(v8697))
  t379 = (0x18 * extract<7:0>(v8697))
  t380 = (0x19 * extract<7:0>(v8697))
  t381 = (0x1a * extract<7:0>(v8697))
  t382 = (0x1b * extract<7:0>(v8697))
  t383 = (0x1c * extract<7:0>(v8697))
  t384 = (0x1d * extract<7:0>(v8697))
  t385 = (0x1e * extract<7:0>(v8697))
  t386 = (0x1f * extract<7:0>(v8697))
  t387 = (0x20 * extract<7:0>(v8697))
  t388 = (0x21 * extract<7:0>(v8697))
  t389 = (0x22 * extract<7:0>(v8697))
  t390 = (0x23 * extract<7:0>(v8697))
  t391 = (0x24 * extract<7:0>(v8697))
  t392 = (0x25 * extract<7:0>(v8697))
  t393 = (0x26 * extract<7:0>(v8697))
  t394 = (0x27 * extract<7:0>(v8697))
  t395 = (0x28 * extract<7:0>(v8697))
  t396 = (0x29 * extract<7:0>(v8697))
  t397 = (0x2a * extract<7:0>(v8697))
  t398 = (0x2b * extract<7:0>(v8697))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141502135: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14295b202: mov rbp, rsp
    rbp = v2783;

    // 0x14295b210: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14295b21d: mov r8, r13
    r8 = v2816;

    // 0x14295b231: mov r9, rsi
    r9 = v2833;

    // 0x14295b238: add r9, rdi
    r9 = v2829;

    // 0x14295b245: mov r11, r13
    r11 = v2816;

    // 0x14295b256: mov rcx, r10
    rcx = v2872;

    // 0x14295b25d: add rcx, r9
    rcx = v2846;

    // 0x14295b2af: mov r8, rax
    r8 = v2900;

    // 0x14295b2bd: mov r11, r13
    r11 = v2816;

    // 0x14295b354: mov r8, qword ptr [rbp - 0x30]
    r8 = v2673;

    // 0x14295b358: mov r11, qword ptr [r8 + 0x1a0]
    r11 = v2744;

    // 0x14295b3c0: mov rsi, rcx
    rsi = v3451;

    // 0x14295b3eb: mov r10, rcx
    r10 = v3502;

    // 0x14295b3ff: mov rdx, r13
    rdx = v2816;

    // 0x14295b402: xor rdx, rax
    rdx = v3517;

    // 0x14295b409: mov rcx, rdx
    rcx = v3528;

    // 0x14295b410: mov rdi, rdx
    rdi = v3528;

    // 0x14295b41d: mov r9, rdi
    r9 = v3557;

    // 0x14295b42a: mov r8, r13
    r8 = v2816;

    // 0x14295b42d: xor r8, rdi
    r8 = v3566;

    // 0x14295b434: mov rcx, r8
    rcx = v3577;

    // 0x14295b43b: mov rdx, r8
    rdx = v3577;

    // 0x14295b45d: mov rdi, r13
    rdi = v2816;

    // 0x14295b460: xor rdi, rax
    rdi = v3628;

    // 0x14295b467: mov rcx, rdi
    rcx = v3639;

    // 0x14295b46e: mov r8, rdi
    r8 = v3639;

    // 0x14295b48f: mov rbx, r9
    rbx = v3606;

    // 0x14295b4a3: or r10, rsi
    r10 = v3504;

    // 0x14295b4a6: mov r12, rsi
    r12 = v3453;

    // 0x14295b4b4: mov rax, r9
    rax = v3737;

    // 0x14295b4ba: imul rax, r10
    rax = v3741;

    // 0x14295b4d4: mov rdi, r13
    rdi = v2816;

    // 0x14295b4d7: xor rdi, rdx
    rdi = v3780;

    // 0x14295b4de: mov rcx, rdi
    rcx = v3791;

    // 0x14295b4e5: mov r8, rdi
    r8 = v3791;

    // 0x14295b510: mov rbx, rcx
    rbx = v3852;

    // 0x14295b53e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2673;

    // 0x14295b542: mov rdx, qword ptr [rsi + 0xc0]
    rdx = v2390;

    // 0x14295b549: mov rax, r9
    rax = v3737;

    // 0x14295b54f: mov rcx, rax
    rcx = v3906;

    // 0x14295b562: imul rdi, r10
    rdi = v3926;

    // 0x14295b594: imul rcx, r10
    rcx = v3995;

    // 0x14295b5cd: add rdx, rax
    rdx = v4025;

    // 0x14295b5d3: mov rdi, rsi
    rdi = v3900;

    // 0x14295b5d6: mov rsi, qword ptr [rsi + 0xa8]
    rsi = v2315;

    // 0x14295b5f4: xor r14, qword ptr [rdi + 0x150]
    r14 = t1;

    // 0x14295b615: sub rcx, r14
    rcx = t2;

    // 0x14295b61c: mov rdi, qword ptr [rdi + 8]
    rdi = v2048;

    // 0x14295b620: add rdi, rcx
    rdi = t3;

    // 0x14295b64f: mov r9, rdi
    r9 = v4226;

    // 0x14295b666: sub rcx, rax
    rcx = v4250;

    // 0x14295b679: add rdx, rax
    rdx = v4276;

    // 0x14295b680: add rdx, rdi
    rdx = v4284;

    // 0x14295b6b9: mov rbx, r13
    rbx = v2816;

    // 0x14295b6bf: mov r14, r13
    r14 = v2816;

    // 0x14295b6cd: mov rax, r13
    rax = v2816;

    // 0x14295b6f2: mov r15, rdi
    r15 = v4426;

    // 0x14295b702: mov r12, rcx
    r12 = v4447;

    // 0x14295b71b: add r15, rsi
    r15 = v4472;

    // 0x14295b722: add r12, r15
    r12 = v4483;

    // 0x14295b762: mov rdi, r14
    rdi = v4515;

    // 0x14295b7e6: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x14295b7ea: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14295b7f4: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14295b80a: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x14295b815: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x14295b820: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14295b82e: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x14295b83c: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14295b84a: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14295b858: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14295b866: mov r13, qword ptr [rax + 0x198]
    r13 = v2729;

    // 0x14295b86d: mov rax, qword ptr [rbp - 0x98]
    rax = v3402;

    // 0x14295b874: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3749;

    // 0x14295b88d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3957;

    // 0x14295b8d8: add r9, r10
    r9 = v5072;

    // 0x14295b8db: mov rax, rcx
    rax = v5054;

    // 0x14295b900: add rax, rcx
    rax = v5110;

    // 0x14295b914: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2816;

    // 0x14295b918: xor rdx, rax
    rdx = v5141;

    // 0x14295b91f: mov rcx, rdx
    rcx = v5152;

    // 0x14295b926: mov rdi, rdx
    rdi = v5152;

    // 0x14295b93b: mov r10, rdi
    r10 = v5192;

    // 0x14295b94f: mov r9, rsi
    r9 = v5010;

    // 0x14295b952: xor rsi, rax
    rsi = v5212;

    // 0x14295b959: mov rcx, rsi
    rcx = v5223;

    // 0x14295b960: mov rdx, rsi
    rdx = v5223;

    // 0x14295b967: shr rdx, cl
    rdx = v5238;

    // 0x14295b977: mov r8, r9
    r8 = v5214;

    // 0x14295b97a: xor r8, rdi
    r8 = v5259;

    // 0x14295b981: mov rcx, r8
    rcx = v5270;

    // 0x14295b988: mov rsi, r8
    rsi = v5270;

    // 0x14295b9aa: mov rdi, r9
    rdi = v5214;

    // 0x14295b9ad: xor rdi, rax
    rdi = v5321;

    // 0x14295b9b4: mov rcx, rdi
    rcx = v5332;

    // 0x14295b9bb: mov r8, rdi
    r8 = v5332;

    // 0x14295b9f0: mov rdi, rax
    rdi = v5401;

    // 0x14295ba0c: mov r14, r11
    r14 = v3323;

    // 0x14295ba1a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3472;

    // 0x14295ba2e: sub rsi, r8
    rsi = v5472;

    // 0x14295ba35: mov rax, rcx
    rax = v5363;

    // 0x14295ba48: mov r11, r9
    r11 = v5214;

    // 0x14295ba52: xor r9, rdi
    r9 = v5497;

    // 0x14295ba59: mov rcx, r9
    rcx = v5519;

    // 0x14295ba60: mov r10, r9
    r10 = v5519;

    // 0x14295ba8f: mov r10, rax
    r10 = v5600;

    // 0x14295ba9c: mov rdi, r11
    rdi = v5499;

    // 0x14295ba9f: xor rdi, rax
    rdi = v5604;

    // 0x14295baa6: mov rcx, rdi
    rcx = v5615;

    // 0x14295baad: mov r9, rdi
    r9 = v5615;

    // 0x14295bacb: add rsi, r8
    rsi = v5431;

    // 0x14295bace: sub r9, rsi
    r9 = v5675;

    // 0x14295bae2: add rdi, rsi
    rdi = v5682;

    // 0x14295baef: mov rax, r13
    rax = v4972;

    // 0x14295baf9: mov rcx, rax
    rcx = v5731;

    // 0x14295bb00: mov rdx, rax
    rdx = v5731;

    // 0x14295bb17: mov r9, r13
    r9 = v4972;

    // 0x14295bb21: mov rcx, r9
    rcx = v5778;

    // 0x14295bb28: mov rax, r9
    rax = v5778;

    // 0x14295bb4a: mov r8, r13
    r8 = v4972;

    // 0x14295bb54: mov rcx, r8
    rcx = v5840;

    // 0x14295bb5b: mov r9, r8
    r9 = v5840;

    // 0x14295bb72: mov rdx, rcx
    rdx = v5871;

    // 0x14295bb9a: mov r11, qword ptr [rbp - 0x38]
    r11 = v3453;

    // 0x14295bbae: sub r15, rdi
    r15 = v5940;

    // 0x14295bbbf: mov rcx, rdx
    rcx = v5878;

    // 0x14295bbd2: mov r9, r13
    r9 = v4972;

    // 0x14295bbe3: mov rcx, r9
    rcx = v6000;

    // 0x14295bbea: mov r10, r9
    r10 = v6000;

    // 0x14295bc2c: mov rcx, r13
    rcx = v6092;

    // 0x14295bc33: mov r8, r13
    r8 = v6092;

    // 0x14295bc4c: sub r8, rdi
    r8 = v6141;

    // 0x14295bc4f: sub r8, r15
    r8 = v6148;

    // 0x14295bc5c: mov r12, qword ptr [rbp - 0x48]
    r12 = v4894;

    // 0x14295bc60: mov r10, r12
    r10 = v6166;

    // 0x14295bc63: xor r10, rax
    r10 = t4;

    // 0x14295bc66: imul r10, rax
    r10 = t5;

    // 0x14295bc6a: mov rcx, r10
    rcx = v6177;

    // 0x14295bc6d: shr rcx, 0x3c
    rcx = t6;

    // 0x14295bc71: mov r9, r10
    r9 = v6177;

    // 0x14295bc74: shr r9, 0x20
    r9 = t7;

    // 0x14295bc78: shr r9, cl
    r9 = t8;

    // 0x14295bc88: xor r9, r10
    r9 = t9;

    // 0x14295bc8b: imul r9, rax
    r9 = t10;

    // 0x14295bc99: mov r8, r12
    r8 = v6166;

    // 0x14295bc9c: xor r8, rax
    r8 = t11;

    // 0x14295bc9f: imul r8, rax
    r8 = t12;

    // 0x14295bca3: mov rcx, r8
    rcx = v6238;

    // 0x14295bca6: shr rcx, 0x3c
    rcx = t13;

    // 0x14295bcaa: mov r13, r8
    r13 = v6238;

    // 0x14295bcad: shr r13, 0x20
    r13 = t14;

    // 0x14295bcb1: shr r13, cl
    r13 = t15;

    // 0x14295bcb4: xor r13, r8
    r13 = t16;

    // 0x14295bcb7: imul r13, rax
    r13 = t17;

    // 0x14295bcbb: xor r9, r13
    r9 = t18;

    // 0x14295bcc8: xor rax, r9
    rax = t19;

    // 0x14295bcd5: mov r10, r12
    r10 = v6166;

    // 0x14295bcd8: xor r10, r9
    r10 = t20;

    // 0x14295bcdb: imul r10, r9
    r10 = t21;

    // 0x14295bcdf: mov rcx, r10
    rcx = v6305;

    // 0x14295bce2: shr rcx, 0x3c
    rcx = t22;

    // 0x14295bce6: mov r8, r10
    r8 = v6305;

    // 0x14295bce9: shr r8, 0x20
    r8 = t23;

    // 0x14295bced: shr r8, cl
    r8 = t24;

    // 0x14295bcf0: xor r8, r10
    r8 = t25;

    // 0x14295bcf3: imul r8, r9
    r8 = t26;

    // 0x14295bcf7: xor r8, r13
    r8 = t27;

    // 0x14295bd04: mov r10, r12
    r10 = v6166;

    // 0x14295bd07: xor r10, r9
    r10 = t28;

    // 0x14295bd0a: imul r10, r9
    r10 = t29;

    // 0x14295bd0e: mov rcx, r10
    rcx = v6363;

    // 0x14295bd11: shr rcx, 0x3c
    rcx = t30;

    // 0x14295bd15: mov r11, r10
    r11 = v6363;

    // 0x14295bd18: shr r11, 0x20
    r11 = t31;

    // 0x14295bd1c: shr r11, cl
    r11 = t32;

    // 0x14295bd29: xor rcx, r8
    rcx = t33;

    // 0x14295bd2c: or rcx, rax
    rcx = t34;

    // 0x14295bd2f: xor r11, r10
    r11 = t35;

    // 0x14295bd32: imul r11, r9
    r11 = t36;

    // 0x14295bd36: xor r11, r13
    r11 = t37;

    // 0x14295bd43: xor r8, r11
    r8 = t38;

    // 0x14295bd4a: mov r11, rsi
    r11 = v6123;

    // 0x14295bd4d: mov r9, qword ptr [rbp - 0x18]
    r9 = v4226;

    // 0x14295bd54: mov rsi, r14
    rsi = v5435;

    // 0x14295bd5e: add rax, rdi
    rax = v5712;

    // 0x14295bd6b: sub r14, rax
    r14 = v6464;

    // 0x14295bd7a: or r8, rcx
    r8 = t39;

    // 0x14295bd82: sete cl
    rcx = t40;

    // 0x14295bd88: mov rbx, rcx
    rbx = v6502;

    // 0x14295bd95: xor r12, r8
    r12 = t41;

    // 0x14295bd98: imul r12, r8
    r12 = t42;

    // 0x14295bd9c: mov rcx, r12
    rcx = v6520;

    // 0x14295bd9f: shr rcx, 0x3c
    rcx = t43;

    // 0x14295bda3: mov r9, r12
    r9 = v6520;

    // 0x14295bda6: shr r9, 0x20
    r9 = t44;

    // 0x14295bdaa: shr r9, cl
    r9 = t45;

    // 0x14295bdad: xor r9, r12
    r9 = t46;

    // 0x14295bdb0: imul r9, r8
    r9 = t47;

    // 0x14295bdb4: xor r9, r13
    r9 = t48;

    // 0x14295bdbe: mov rcx, r9
    rcx = v6560;

    // 0x14295bdc1: sub rcx, rdi
    rcx = v6578;

    // 0x14295bdc4: sub rcx, r15
    rcx = v6580;

    // 0x14295bdc7: sub rcx, rdx
    rcx = v6588;

    // 0x14295bdca: sub rcx, r14
    rcx = v6596;

    // 0x14295bdd7: add rdx, rcx
    rdx = t49;

    // 0x14295bdda: add rax, qword ptr [rbp - 0xa8]
    rax = v4842;

    // 0x14295bde1: add rax, r14
    rax = v6622;

    // 0x14295bdf5: mov r13, rbx
    r13 = v6509;

    // 0x14295bdf8: add rcx, rdx
    rcx = v6640;

    // 0x14295be07: mov r14, qword ptr [rbp - 0x28]
    r14 = v4995;

    // 0x14295be0b: mov rax, r14
    rax = v6688;

    // 0x14295be1d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4130;

    // 0x14295be25: add rdx, qword ptr [rbp - 0x70]
    rdx = v4112;

    // 0x14295be29: mov r9, qword ptr [rbp - 0x68]
    r9 = v4151;

    // 0x14295be2d: add rax, r9
    rax = v6717;

    // 0x14295be30: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5454;

    // 0x14295be38: mov r15, r11
    r15 = v6439;

    // 0x14295be3b: mov rsi, r11
    rsi = v6439;

    // 0x14295be3e: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5950;

    // 0x14295be45: or rsi, rbx
    rsi = v6737;

    // 0x14295be4c: mov r10, qword ptr [rbp - 0x40]
    r10 = v5646;

    // 0x14295be50: mov rcx, r10
    rcx = v6757;

    // 0x14295be53: or rcx, rsi
    rcx = v6739;

    // 0x14295be56: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4172;

    // 0x14295be5a: sub rsi, rax
    rsi = v6768;

    // 0x14295be64: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4881;

    // 0x14295be6b: imul r8, rcx
    r8 = t50;

    // 0x14295be6f: add rcx, r9
    rcx = t51;

    // 0x14295be72: add r8, r9
    r8 = t52;

    // 0x14295be75: add rdx, rax
    rdx = v6709;

    // 0x14295be78: sub rcx, rax
    rcx = v6795;

    // 0x14295be7b: sub r8, rax
    r8 = v6803;

    // 0x14295be7e: add rdx, rsi
    rdx = v6811;

    // 0x14295be81: sub rcx, rsi
    rcx = v6819;

    // 0x14295be84: sub r8, rsi
    r8 = v6827;

    // 0x14295be87: mov r12, qword ptr [rbp - 0x38]
    r12 = v6474;

    // 0x14295be8f: add rdx, rcx
    rdx = v6835;

    // 0x14295be92: sub r8, rcx
    r8 = v6851;

    // 0x14295be99: add r8, rdx
    r8 = v6865;

    // 0x14295be9c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3852;

    // 0x14295bea0: mov rax, rdx
    rax = v6893;

    // 0x14295bea3: mov r9, qword ptr [rbp - 0x90]
    r9 = v4855;

    // 0x14295beca: add rax, r9
    rax = v6897;

    // 0x14295becd: mov r11, qword ptr [rbp - 0x100]
    r11 = v4946;

    // 0x14295bed4: sub r11, r9
    r11 = t53;

    // 0x14295bed7: add r11, rcx
    r11 = v6925;

    // 0x14295bede: add rax, r11
    rax = v6915;

    // 0x14295bee1: sub rcx, r11
    rcx = v6905;

    // 0x14295bee4: imul r9, rsi
    r9 = t54;

    // 0x14295bee8: mov rdi, r15
    rdi = v6733;

    // 0x14295beeb: or rdi, r10
    rdi = v6757;

    // 0x14295bef2: mov rsi, rbx
    rsi = v6737;

    // 0x14295bef5: or rsi, r12
    rsi = v6859;

    // 0x14295bef8: or rsi, rdi
    rsi = v6967;

    // 0x14295bf03: add r9, rcx
    r9 = v6961;

    // 0x14295bf06: add rax, rsi
    rax = v6945;

    // 0x14295bf09: mov rcx, r9
    rcx = v7016;

    // 0x14295bf0c: sub rcx, rsi
    rcx = v7032;

    // 0x14295bf0f: mov r12, r13
    r12 = v6652;

    // 0x14295bf1a: add rcx, rax
    rcx = v7024;

    // 0x14295bf24: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6063;

    // 0x14295bf51: mov rcx, r11
    rcx = v7109;

    // 0x14295bf54: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3502;

    // 0x14295bf5b: or rcx, rdi
    rcx = v7129;

    // 0x14295bf5e: mov r10, rcx
    r10 = v7131;

    // 0x14295bf6f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5582;

    // 0x14295bfbb: mov rax, qword ptr [rbp - 0x128]
    rax = v4081;

    // 0x14295bfca: add r15, rax
    r15 = v7259;

    // 0x14295bfcd: mov r11, r14
    r11 = v6688;

    // 0x14295bfd3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4894;

    // 0x14295bfd7: or eax, edx
    rax = t55;

    // 0x14295bfd9: lea r10d, [r14 + rdx]
    r10 = t56;

    // 0x14295bfdd: mov ecx, r10d
    rcx = t56;

    // 0x14295bfe3: mov esi, edx
    rsi = t57;

    // 0x14295bfea: and esi, eax
    rsi = t58;

    // 0x14295bfec: and ecx, eax
    rcx = t59;

    // 0x14295bff1: mov r13, rdx
    r13 = v7281;

    // 0x14295bff4: mov r12, rdx
    r12 = v7281;

    // 0x14295bff7: shr r13, 0x19
    r13 = t60;

    // 0x14295bffb: mov ebx, r13d
    rbx = t61;

    // 0x14295bffe: and ebx, eax
    rbx = t62;

    // 0x14295c00a: lea edi, [r14 + r13]
    rdi = t63;

    // 0x14295c00e: or r13d, r14d
    r13 = t64;

    // 0x14295c01d: seta sil
    rsi = t65;

    // 0x14295c021: add edi, edx
    rdi = t63;

    // 0x14295c023: mov ecx, edi
    rcx = t63;

    // 0x14295c025: and ecx, r9d
    rcx = t66;

    // 0x14295c02b: sub edi, esi
    rdi = t67;

    // 0x14295c02d: and r9d, edi
    r9 = t68;

    // 0x14295c030: shl rdi, 0x19
    rdi = t69;

    // 0x14295c034: or r10, rdi
    r10 = v7451;

    // 0x14295c03f: shr r12, 0x32
    r12 = t70;

    // 0x14295c04a: or edi, r12d
    rdi = t71;

    // 0x14295c05e: mov r12, qword ptr [rbp - 0x138]
    r12 = v4296;

    // 0x14295c065: mov r11, qword ptr [rbp - 0x110]
    r11 = v5122;

    // 0x14295c088: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2673;

    // 0x14295c08c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6654;

    // 0x14295c097: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7059;

    // 0x14295c0a9: seta al
    rax = t72;

    // 0x14295c0ac: add r13d, esi
    r13 = t73;

    // 0x14295c0af: neg r13d
    r13 = t74;

    // 0x14295c0bb: sete cl
    rcx = t75;

    // 0x14295c0be: and ecx, esi
    rcx = t76;

    // 0x14295c0c0: or ecx, eax
    rcx = t77;

    // 0x14295c0c2: add ecx, edi
    rcx = t78;

    // 0x14295c0c4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7465;

    // 0x14295c0c8: add edx, dword ptr [rbp - 0x48]
    rdx = t79;

    // 0x14295c0cb: add edx, ebx
    rdx = t79;

    // 0x14295c0cd: sub edx, ecx
    rdx = t80;

    // 0x14295c0d9: and r10, rax
    r10 = t81;

    // 0x14295c0dc: shl rdx, 0x32
    rdx = t82;

    // 0x14295c0e0: or r10, rdx
    r10 = t83;

    // 0x14295c0e3: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5950;

    // 0x14295c0ea: or rsi, qword ptr [rbp - 0xb0]
    rsi = v3502;

    // 0x14295c0f1: or rsi, qword ptr [rbp - 0x60]
    rsi = v7762;

    // 0x14295c0f5: or rsi, qword ptr [rbp - 0x68]
    rsi = v7769;

    // 0x14295c0f9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2816;

    // 0x14295c0fd: mov rax, qword ptr [rbp - 0x98]
    rax = v3402;

    // 0x14295c10b: mov r13, rsi
    r13 = v7776;

    // 0x14295c10e: imul rsi, rcx
    rsi = v7787;

    // 0x14295c112: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5054;

    // 0x14295c11f: mov r8, qword ptr [rbp - 0x38]
    r8 = v6474;

    // 0x14295c140: add rbx, rdx
    rbx = v7842;

    // 0x14295c148: sub rdx, rbx
    rdx = v7838;

    // 0x14295c155: add r14, rdx
    r14 = v7864;

    // 0x14295c158: mov r11, qword ptr [rbp - 0x40]
    r11 = v5646;

    // 0x14295c160: sub rdx, r14
    rdx = v7856;

    // 0x14295c16d: add r15, rdx
    r15 = v7888;

    // 0x14295c170: mov r9, qword ptr [rbp - 0x70]
    r9 = v6739;

    // 0x14295c178: sub rdx, r15
    rdx = v7880;

    // 0x14295c185: add r12, rdx
    r12 = v7912;

    // 0x14295c18c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6652;

    // 0x14295c190: or r8, rcx
    r8 = v7926;

    // 0x14295c193: mov rax, r13
    rax = v7806;

    // 0x14295c196: or rax, r8
    rax = v7935;

    // 0x14295c199: mov r13, qword ptr [rbp - 0x140]
    r13 = v4907;

    // 0x14295c1a0: sub r13, r10
    r13 = t84;

    // 0x14295c1a3: imul r13, rax
    r13 = v7946;

    // 0x14295c1a7: add r13, r10
    r13 = t85;

    // 0x14295c1aa: mov r10, qword ptr [rbp - 0x30]
    r10 = v2673;

    // 0x14295c1b5: mov r13, rsi
    r13 = v7808;

    // 0x14295c1b8: mov rax, qword ptr [rbp - 0x98]
    rax = v3402;

    // 0x14295c1c2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7787;

    // 0x14295c1c9: add rax, rdi
    rax = v7832;

    // 0x14295c1cc: sub rsi, rdi
    rsi = v7993;

    // 0x14295c1d3: add rsi, rax
    rsi = v8001;

    // 0x14295c1e7: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4920;

    // 0x14295c1ee: imul rax, rsi
    rax = t86;

    // 0x14295c1fa: add rax, rsi
    rax = v8042;

    // 0x14295c204: mov r13, r10
    r13 = v7966;

    // 0x14295c207: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7131;

    // 0x14295c20b: or rcx, r11
    rcx = v8073;

    // 0x14295c20e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4933;

    // 0x14295c215: mov rax, qword ptr [rbp - 0x150]
    rax = v4978;

    // 0x14295c21c: sub rsi, rax
    rsi = v8082;

    // 0x14295c21f: imul rcx, rsi
    rcx = v8086;

    // 0x14295c223: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4972;

    // 0x14295c22a: sub rdi, rax
    rdi = v8098;

    // 0x14295c22d: sub rdi, rcx
    rdi = t87;

    // 0x14295c234: add rax, rcx
    rax = v8094;

    // 0x14295c237: sub rsi, rcx
    rsi = t88;

    // 0x14295c23a: add rax, rdi
    rax = v8120;

    // 0x14295c23d: sub rsi, rdi
    rsi = v8128;

    // 0x14295c244: add rsi, rax
    rsi = v8136;

    // 0x14295c24e: mov r8, qword ptr [rbp - 0x50]
    r8 = v3852;

    // 0x14295c252: mov rax, r8
    rax = v8175;

    // 0x14295c255: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4868;

    // 0x14295c27c: add rax, rdi
    rax = v8179;

    // 0x14295c282: mov r11, qword ptr [rbp - 0x120]
    r11 = v5214;

    // 0x14295c289: add r11, rcx
    r11 = v8205;

    // 0x14295c291: mov r10, qword ptr [rbp - 0x168]
    r10 = v4959;

    // 0x14295c298: lea rdi, [rcx + r10]
    rdi = t89;

    // 0x14295c29c: sub rdi, r11
    rdi = v8229;

    // 0x14295c2a7: imul rsi, r10
    rsi = t90;

    // 0x14295c2ab: add rsi, rcx
    rsi = t91;

    // 0x14295c2ae: add rax, r11
    rax = v8197;

    // 0x14295c2b1: sub rsi, r11
    rsi = v8254;

    // 0x14295c2b4: add rax, rdi
    rax = v8262;

    // 0x14295c2b7: sub rsi, rdi
    rsi = v8270;

    // 0x14295c2ba: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6652;

    // 0x14295c2c2: add rsi, rax
    rsi = v8278;

    // 0x14295c2cc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5192;

    // 0x14295c2d3: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6560;

    // 0x14295c2da: sub rsi, rcx
    rsi = t92;

    // 0x14295c2e7: add rax, rsi
    rax = t93;

    // 0x14295c2f1: mov rsi, rcx
    rsi = v8341;

    // 0x14295c305: add rcx, rax
    rcx = v8353;

    // 0x14295c308: mov rax, r8
    rax = v8175;

    // 0x14295c320: sub rdx, r12
    rdx = v7904;

    // 0x14295c323: add rdx, rcx
    rdx = v8386;

    // 0x14295c32a: add rax, qword ptr [rbp - 0xb8]
    rax = v3902;

    // 0x14295c331: add rax, rbx
    rax = v8412;

    // 0x14295c334: add rax, r14
    rax = v8420;

    // 0x14295c337: add rax, r15
    rax = v8428;

    // 0x14295c33a: add rax, r12
    rax = v8436;

    // 0x14295c33d: add rax, rdx
    rax = v8444;

    // 0x14295c351: mov r12, r13
    r12 = v8071;

    // 0x14295c35b: pop rbp
    rbp = v2057;

    // 0x1403a87df: mov rsp, r12
    rsp = v8478;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6885;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7624;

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
    r9 = v7958;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8021;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8052;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8156;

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
    rdx = v8300;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8506;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8506;

    // 0x140016112: imul r9, r8
    r9 = t94;

    // 0x140016116: mov r10, r9
    r10 = v8622;

    // 0x140016119: shr r10, 0x20
    r10 = t95;

    // 0x14001611d: mov rcx, r9
    rcx = v8622;

    // 0x140016120: shr rcx, 0x3c
    rcx = t96;

    // 0x140016124: shr r10, cl
    r10 = t97;

    // 0x140016127: xor r10, r9
    r10 = t98;

    // 0x14001612a: imul r10, r8
    r10 = t99;

    // 0x14001612e: xor r10, rax
    r10 = t100;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t101;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t102;

    // 0x140016155: xor rcx, rax
    rcx = t103;

    // 0x140016158: xor rcx, rdx
    rcx = t104;

    // 0x140016165: imul rax, r10
    rax = t105;

    // 0x140016170: sub rdx, rax
    rdx = t106;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t107;
    *(uint8_t*)0x7fff001fee4e = t108;
    *(uint8_t*)0x7fff001fee4d = t109;
    *(uint8_t*)0x7fff001fee4c = t110;
    *(uint8_t*)0x7fff001fee4b = t111;
    *(uint8_t*)0x7fff001fee4a = t112;
    *(uint8_t*)0x7fff001fee49 = t113;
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
    *(uint8_t*)0x7fff001fee77 = t114;
    *(uint8_t*)0x7fff001fee76 = t115;
    *(uint8_t*)0x7fff001fee75 = t116;
    *(uint8_t*)0x7fff001fee74 = t117;
    *(uint8_t*)0x7fff001fee73 = t118;
    *(uint8_t*)0x7fff001fee72 = t119;
    *(uint8_t*)0x7fff001fee71 = t120;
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
    *(uint8_t*)0x7fff001fee97 = t121;
    *(uint8_t*)0x7fff001fee96 = t122;
    *(uint8_t*)0x7fff001fee95 = t123;
    *(uint8_t*)0x7fff001fee94 = t124;
    *(uint8_t*)0x7fff001fee93 = t125;
    *(uint8_t*)0x7fff001fee92 = t126;
    *(uint8_t*)0x7fff001fee91 = t127;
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
    *(uint8_t*)0x7fff001feecf = t128;
    *(uint8_t*)0x7fff001feece = t129;
    *(uint8_t*)0x7fff001feecd = t130;
    *(uint8_t*)0x7fff001feecc = t131;
    *(uint8_t*)0x7fff001feecb = t132;
    *(uint8_t*)0x7fff001feeca = t133;
    *(uint8_t*)0x7fff001feec9 = t134;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t135;
    *(uint8_t*)0x7fff001fee26 = t136;
    *(uint8_t*)0x7fff001fee25 = t137;
    *(uint8_t*)0x7fff001fee24 = t138;
    *(uint8_t*)0x7fff001fee23 = t139;
    *(uint8_t*)0x7fff001fee22 = t140;
    *(uint8_t*)0x7fff001fee21 = t141;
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
    *(uint8_t*)0x7fff001fef2f = t142;
    *(uint8_t*)0x7fff001fef2e = t143;
    *(uint8_t*)0x7fff001fef2d = t144;
    *(uint8_t*)0x7fff001fef2c = t145;
    *(uint8_t*)0x7fff001fef2b = t146;
    *(uint8_t*)0x7fff001fef2a = t147;
    *(uint8_t*)0x7fff001fef29 = t148;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t149;
    *(uint8_t*)0x7fff001fef3e = t150;
    *(uint8_t*)0x7fff001fef3d = t151;
    *(uint8_t*)0x7fff001fef3c = t152;
    *(uint8_t*)0x7fff001fef3b = t153;
    *(uint8_t*)0x7fff001fef3a = t154;
    *(uint8_t*)0x7fff001fef39 = t155;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t156;
    *(uint8_t*)0x7fff001fef46 = t157;
    *(uint8_t*)0x7fff001fef45 = t158;
    *(uint8_t*)0x7fff001fef44 = t159;
    *(uint8_t*)0x7fff001fef43 = t160;
    *(uint8_t*)0x7fff001fef42 = t161;
    *(uint8_t*)0x7fff001fef41 = t162;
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
    *(uint8_t*)0x7fff001fef67 = t163;
    *(uint8_t*)0x7fff001fef66 = t164;
    *(uint8_t*)0x7fff001fef65 = t165;
    *(uint8_t*)0x7fff001fef64 = t166;
    *(uint8_t*)0x7fff001fef63 = t167;
    *(uint8_t*)0x7fff001fef62 = t168;
    *(uint8_t*)0x7fff001fef61 = t169;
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
    *(uint8_t*)0x7fff001fef97 = t170;
    *(uint8_t*)0x7fff001fef96 = t171;
    *(uint8_t*)0x7fff001fef95 = t172;
    *(uint8_t*)0x7fff001fef94 = t173;
    *(uint8_t*)0x7fff001fef93 = t174;
    *(uint8_t*)0x7fff001fef92 = t175;
    *(uint8_t*)0x7fff001fef91 = t176;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t177;
    *(uint8_t*)0x7fff001fef9e = t178;
    *(uint8_t*)0x7fff001fef9d = t179;
    *(uint8_t*)0x7fff001fef9c = t180;
    *(uint8_t*)0x7fff001fef9b = t181;
    *(uint8_t*)0x7fff001fef9a = t182;
    *(uint8_t*)0x7fff001fef99 = t183;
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
    *(uint8_t*)0x7fff001fefb7 = t184;
    *(uint8_t*)0x7fff001fefb6 = t185;
    *(uint8_t*)0x7fff001fefb5 = t186;
    *(uint8_t*)0x7fff001fefb4 = t187;
    *(uint8_t*)0x7fff001fefb3 = t188;
    *(uint8_t*)0x7fff001fefb2 = t189;
    *(uint8_t*)0x7fff001fefb1 = t190;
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

    // 0x1403a451b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141502146: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141502154: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141502169: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x18;
    *(uint8_t*)0x7fff001fefe6 = 0x92;
    *(uint8_t*)0x7fff001fefe5 = 0xc9;
    *(uint8_t*)0x7fff001fefe4 = 0x96;
    *(uint8_t*)0x7fff001fefe3 = 0xd7;
    *(uint8_t*)0x7fff001fefe2 = 0x10;
    *(uint8_t*)0x7fff001fefe1 = 0xa6;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14295b201: push rbp
    *(uint8_t*)0x7fff001fee37 = t163;
    *(uint8_t*)0x7fff001fee36 = t164;
    *(uint8_t*)0x7fff001fee35 = t165;
    *(uint8_t*)0x7fff001fee34 = t166;
    *(uint8_t*)0x7fff001fee33 = t167;
    *(uint8_t*)0x7fff001fee32 = t168;
    *(uint8_t*)0x7fff001fee31 = t169;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14295b20c: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x14295b290: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b298: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b2d6: cmp rdi, r9
    *(bytes<0>*)<sym> = v2829;

    // 0x14295b2dc: cmp rax, r9
    *(bytes<0>*)<sym> = v2900;

    // 0x14295b333: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b33c: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b34e: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b362: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b393: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xe8;
    *(uint8_t*)0x7fff001fed9e = 0x8d;
    *(uint8_t*)0x7fff001fed9d = 0x41;
    *(uint8_t*)0x7fff001fed9c = 0x16;
    *(uint8_t*)0x7fff001fed9b = 0xe2;
    *(uint8_t*)0x7fff001fed9a = 0x9f;
    *(uint8_t*)0x7fff001fed99 = 0xea;
    *(uint64_t*)0x7fff001fed98 = v3402;

    // 0x14295b3a4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x86cf16783fea1d9d;

    // 0x14295b3ba: cmp r11, rax
    *(bytes<0>*)<sym> = 0x86cf16783fea1d9e;

    // 0x14295b3cf: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf9de618deb88ded8;

    // 0x14295b3d5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3472;

    // 0x14295b3e5: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf9de618deb88ded7;

    // 0x14295b3ee: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3502;

    // 0x14295b492: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3606;

    // 0x14295b4a9: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3453;

    // 0x14295b4be: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3749;

    // 0x14295b503: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc61cb50eb0dd4594;

    // 0x14295b513: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3852;

    // 0x14295b569: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3902;

    // 0x14295b573: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3957;

    // 0x14295b5e0: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v4081;

    // 0x14295b5fb: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t191;
    *(uint8_t*)0x7fff001fedc6 = t192;
    *(uint8_t*)0x7fff001fedc5 = t193;
    *(uint8_t*)0x7fff001fedc4 = t194;
    *(uint8_t*)0x7fff001fedc3 = t195;
    *(uint8_t*)0x7fff001fedc2 = t196;
    *(uint8_t*)0x7fff001fedc1 = t197;
    *(uint64_t*)0x7fff001fedc0 = v4112;

    // 0x14295b603: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v4130;

    // 0x14295b618: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t198;
    *(uint8_t*)0x7fff001fedce = t199;
    *(uint8_t*)0x7fff001fedcd = t200;
    *(uint8_t*)0x7fff001fedcc = t201;
    *(uint8_t*)0x7fff001fedcb = t202;
    *(uint8_t*)0x7fff001fedca = t203;
    *(uint8_t*)0x7fff001fedc9 = t204;
    *(uint64_t*)0x7fff001fedc8 = v4151;

    // 0x14295b623: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t205;
    *(uint8_t*)0x7fff001fedbe = t206;
    *(uint8_t*)0x7fff001fedbd = t207;
    *(uint8_t*)0x7fff001fedbc = t208;
    *(uint8_t*)0x7fff001fedbb = t209;
    *(uint8_t*)0x7fff001fedba = t210;
    *(uint8_t*)0x7fff001fedb9 = t211;
    *(uint64_t*)0x7fff001fedb8 = v4172;

    // 0x14295b635: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6324c55b5b632f81;

    // 0x14295b648: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6324c55b5b632f82;

    // 0x14295b652: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4226;

    // 0x14295b683: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xbb;
    *(uint8_t*)0x7fff001fecfe = 0xa2;
    *(uint8_t*)0x7fff001fecfd = 0x27;
    *(uint8_t*)0x7fff001fecfc = 0x7b;
    *(uint8_t*)0x7fff001fecfb = 0xf5;
    *(uint8_t*)0x7fff001fecfa = 0x75;
    *(uint8_t*)0x7fff001fecf9 = 0xc6;
    *(uint64_t*)0x7fff001fecf8 = v4296;

    // 0x14295b6c2: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2816;

    // 0x14295b76c: cmp rsi, r15
    *(bytes<0>*)<sym> = v4472;

    // 0x14295b773: cmp r14, r15
    *(bytes<0>*)<sym> = v4515;

    // 0x14295b786: cmp eax, edx
    *(bytes<0>*)<sym> = 0x2a94539;

    // 0x14295b791: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b7ce: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b7e4: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x2769bdf8;

    // 0x14295b7ed: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x6;
    *(uint8_t*)0x7fff001fed8e = 0x29;
    *(uint8_t*)0x7fff001fed8d = 0xf4;
    *(uint8_t*)0x7fff001fed8c = 0x62;
    *(uint8_t*)0x7fff001fed8b = 0xe9;
    *(uint8_t*)0x7fff001fed8a = 0x4d;
    *(uint8_t*)0x7fff001fed89 = 0x67;
    *(uint64_t*)0x7fff001fed88 = v4842;

    // 0x14295b7f8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t212;
    *(uint8_t*)0x7fff001feda6 = t213;
    *(uint8_t*)0x7fff001feda5 = t214;
    *(uint8_t*)0x7fff001feda4 = t215;
    *(uint8_t*)0x7fff001feda3 = t216;
    *(uint8_t*)0x7fff001feda2 = t217;
    *(uint8_t*)0x7fff001feda1 = t218;
    *(uint64_t*)0x7fff001feda0 = v4855;

    // 0x14295b803: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v4868;

    // 0x14295b80e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t219;
    *(uint8_t*)0x7fff001fed3e = t220;
    *(uint8_t*)0x7fff001fed3d = t221;
    *(uint8_t*)0x7fff001fed3c = t222;
    *(uint8_t*)0x7fff001fed3b = t223;
    *(uint8_t*)0x7fff001fed3a = t224;
    *(uint8_t*)0x7fff001fed39 = t225;
    *(uint64_t*)0x7fff001fed38 = v4881;

    // 0x14295b81c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t226;
    *(uint8_t*)0x7fff001fedee = t227;
    *(uint8_t*)0x7fff001feded = t228;
    *(uint8_t*)0x7fff001fedec = t229;
    *(uint8_t*)0x7fff001fedeb = t230;
    *(uint8_t*)0x7fff001fedea = t231;
    *(uint8_t*)0x7fff001fede9 = t232;
    *(uint64_t*)0x7fff001fede8 = v4894;

    // 0x14295b827: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t233;
    *(uint8_t*)0x7fff001fecf6 = t234;
    *(uint8_t*)0x7fff001fecf5 = t235;
    *(uint8_t*)0x7fff001fecf4 = t236;
    *(uint8_t*)0x7fff001fecf3 = t237;
    *(uint8_t*)0x7fff001fecf2 = t238;
    *(uint8_t*)0x7fff001fecf1 = t239;
    *(uint64_t*)0x7fff001fecf0 = v4907;

    // 0x14295b835: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t240;
    *(uint8_t*)0x7fff001fecee = t241;
    *(uint8_t*)0x7fff001feced = t242;
    *(uint8_t*)0x7fff001fecec = t243;
    *(uint8_t*)0x7fff001feceb = t244;
    *(uint8_t*)0x7fff001fecea = t245;
    *(uint8_t*)0x7fff001fece9 = t246;
    *(uint64_t*)0x7fff001fece8 = v4920;

    // 0x14295b843: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t247;
    *(uint8_t*)0x7fff001fecde = t248;
    *(uint8_t*)0x7fff001fecdd = t249;
    *(uint8_t*)0x7fff001fecdc = t250;
    *(uint8_t*)0x7fff001fecdb = t251;
    *(uint8_t*)0x7fff001fecda = t252;
    *(uint8_t*)0x7fff001fecd9 = t253;
    *(uint64_t*)0x7fff001fecd8 = v4933;

    // 0x14295b851: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t254;
    *(uint8_t*)0x7fff001fed36 = t255;
    *(uint8_t*)0x7fff001fed35 = t256;
    *(uint8_t*)0x7fff001fed34 = t257;
    *(uint8_t*)0x7fff001fed33 = t258;
    *(uint8_t*)0x7fff001fed32 = t259;
    *(uint8_t*)0x7fff001fed31 = t260;
    *(uint64_t*)0x7fff001fed30 = v4946;

    // 0x14295b85f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t261;
    *(uint8_t*)0x7fff001fecce = t262;
    *(uint8_t*)0x7fff001feccd = t263;
    *(uint8_t*)0x7fff001feccc = t264;
    *(uint8_t*)0x7fff001feccb = t265;
    *(uint8_t*)0x7fff001fecca = t266;
    *(uint8_t*)0x7fff001fecc9 = t267;
    *(uint64_t*)0x7fff001fecc8 = v4959;

    // 0x14295b87c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4978;

    // 0x14295b895: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4995;

    // 0x14295b8ca: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xb9;
    *(uint8_t*)0x7fff001fed1e = 0xda;
    *(uint8_t*)0x7fff001fed1d = 0x6f;
    *(uint8_t*)0x7fff001fed1c = 0x7e;
    *(uint8_t*)0x7fff001fed1b = 0x2;
    *(uint8_t*)0x7fff001fed1a = 0xa9;
    *(uint8_t*)0x7fff001fed19 = 0x45;
    *(uint64_t*)0x7fff001fed18 = v5054;

    // 0x14295b903: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x1;
    *(uint8_t*)0x7fff001fed21 = 0x60;
    *(uint64_t*)0x7fff001fed20 = v5122;

    // 0x14295b93e: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x3c;
    *(uint8_t*)0x7fff001fed06 = 0x2b;
    *(uint8_t*)0x7fff001fed05 = 0xab;
    *(uint8_t*)0x7fff001fed04 = 0xe7;
    *(uint8_t*)0x7fff001fed03 = 0x68;
    *(uint8_t*)0x7fff001fed02 = 0x28;
    *(uint8_t*)0x7fff001fed01 = 0xaa;
    *(uint64_t*)0x7fff001fed00 = v5192;

    // 0x14295b9d2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x8d;
    *(uint8_t*)0x7fff001fed56 = 0x19;
    *(uint8_t*)0x7fff001fed55 = 0x21;
    *(uint8_t*)0x7fff001fed54 = 0x43;
    *(uint8_t*)0x7fff001fed53 = 0x34;
    *(uint8_t*)0x7fff001fed52 = 0xb9;
    *(uint8_t*)0x7fff001fed51 = 0x4b;
    *(uint64_t*)0x7fff001fed50 = v5363;

    // 0x14295b9f3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x6b;
    *(uint8_t*)0x7fff001fed4e = 0x9f;
    *(uint8_t*)0x7fff001fed4d = 0xf1;
    *(uint8_t*)0x7fff001fed4c = 0x4;
    *(uint8_t*)0x7fff001fed4b = 0x2f;
    *(uint8_t*)0x7fff001fed4a = 0x9e;
    *(uint8_t*)0x7fff001fed49 = 0x36;
    *(uint64_t*)0x7fff001fed48 = v5401;

    // 0x14295ba14: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x98;

    // 0x14295ba20: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5454;

    // 0x14295ba4b: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5214;

    // 0x14295ba85: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x30;
    *(uint8_t*)0x7fff001fed5e = 0xbc;
    *(uint8_t*)0x7fff001fed5d = 0xc8;
    *(uint8_t*)0x7fff001fed5c = 0x85;
    *(uint8_t*)0x7fff001fed5b = 0xf;
    *(uint8_t*)0x7fff001fed5a = 0x1d;
    *(uint8_t*)0x7fff001fed59 = 0xf3;
    *(uint64_t*)0x7fff001fed58 = v5582;

    // 0x14295babd: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5646;

    // 0x14295bb75: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x5b;
    *(uint8_t*)0x7fff001fed66 = 0x1b;
    *(uint8_t*)0x7fff001fed65 = 0xf3;
    *(uint8_t*)0x7fff001fed64 = 0x79;
    *(uint8_t*)0x7fff001fed63 = 0xd1;
    *(uint8_t*)0x7fff001fed62 = 0x43;
    *(uint8_t*)0x7fff001fed61 = 0x47;
    *(uint64_t*)0x7fff001fed60 = v5871;

    // 0x14295bb93: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xba;
    *(uint8_t*)0x7fff001fed6e = 0x6d;
    *(uint8_t*)0x7fff001fed6d = 0x16;
    *(uint8_t*)0x7fff001fed6c = 0xf1;
    *(uint8_t*)0x7fff001fed6b = 0x6e;
    *(uint8_t*)0x7fff001fed6a = 0xc0;
    *(uint8_t*)0x7fff001fed69 = 0x70;
    *(uint64_t*)0x7fff001fed68 = v5911;

    // 0x14295bbb4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5950;

    // 0x14295bbd5: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x2a;
    *(uint8_t*)0x7fff001fed2e = 0x72;
    *(uint8_t*)0x7fff001fed2d = 0x59;
    *(uint8_t*)0x7fff001fed2c = 0x80;
    *(uint8_t*)0x7fff001fed2b = 0xc3;
    *(uint8_t*)0x7fff001fed2a = 0x3e;
    *(uint8_t*)0x7fff001fed29 = 0xce;
    *(uint64_t*)0x7fff001fed28 = v4972;

    // 0x14295bc10: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xf6;
    *(uint8_t*)0x7fff001fed76 = 0xa3;
    *(uint8_t*)0x7fff001fed75 = 0xd7;
    *(uint8_t*)0x7fff001fed74 = 0x4b;
    *(uint8_t*)0x7fff001fed73 = 0xe;
    *(uint8_t*)0x7fff001fed72 = 0xd0;
    *(uint8_t*)0x7fff001fed71 = 0x7e;
    *(uint64_t*)0x7fff001fed70 = v6063;

    // 0x14295bd72: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6474;

    // 0x14295bdb7: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t268;
    *(uint8_t*)0x7fff001fed46 = t269;
    *(uint8_t*)0x7fff001fed45 = t270;
    *(uint8_t*)0x7fff001fed44 = t271;
    *(uint8_t*)0x7fff001fed43 = t272;
    *(uint8_t*)0x7fff001fed42 = t273;
    *(uint8_t*)0x7fff001fed41 = t274;
    *(uint64_t*)0x7fff001fed40 = v6560;

    // 0x14295bdfb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x1e;
    *(uint8_t*)0x7fff001fee26 = 0x13;
    *(uint8_t*)0x7fff001fee25 = 0xd0;
    *(uint8_t*)0x7fff001fee24 = 0x99;
    *(uint8_t*)0x7fff001fee23 = 0xd4;
    *(uint8_t*)0x7fff001fee22 = 0xda;
    *(uint8_t*)0x7fff001fee21 = 0x8d;
    *(uint64_t*)0x7fff001fee20 = v6654;

    // 0x14295be48: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6739;

    // 0x14295beee: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6967;

    // 0x14295befb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6994;

    // 0x14295bf12: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6652;

    // 0x14295bf1d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t275;
    *(uint8_t*)0x7fff001feda6 = t276;
    *(uint8_t*)0x7fff001feda5 = t277;
    *(uint8_t*)0x7fff001feda4 = t278;
    *(uint8_t*)0x7fff001feda3 = t279;
    *(uint8_t*)0x7fff001feda2 = t280;
    *(uint8_t*)0x7fff001feda1 = t281;
    *(uint64_t*)0x7fff001feda0 = v7059;

    // 0x14295bf4d: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7109;

    // 0x14295bf61: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7131;

    // 0x14295bfaa: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7239;

    // 0x14295bfd7: or eax, edx
    *(bytes<0>*)<sym> = t282;

    // 0x14295bfd9: lea r10d, [r14 + rdx]
    *(bytes<0>*)<sym> = t282;

    // 0x14295bfe3: mov esi, edx
    *(bytes<0>*)<sym> = t282;

    // 0x14295bfea: and esi, eax
    *(bytes<0>*)<sym> = t283;

    // 0x14295bfec: and ecx, eax
    *(bytes<0>*)<sym> = t284;

    // 0x14295bffb: mov ebx, r13d
    *(bytes<0>*)<sym> = t285;

    // 0x14295bffe: and ebx, eax
    *(bytes<0>*)<sym> = t286;

    // 0x14295c00a: lea edi, [r14 + r13]
    *(bytes<0>*)<sym> = t285;

    // 0x14295c00e: or r13d, r14d
    *(bytes<0>*)<sym> = t285;

    // 0x14295c013: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295c01a: cmp r10d, ecx
    *(bytes<0>*)<sym> = t287;

    // 0x14295c025: and ecx, r9d
    *(bytes<0>*)<sym> = t288;

    // 0x14295c02b: sub edi, esi
    *(bytes<0>*)<sym> = t289;

    // 0x14295c02d: and r9d, edi
    *(bytes<0>*)<sym> = t290;

    // 0x14295c03b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7465;

    // 0x14295c043: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t291;
    *(uint8_t*)0x7fff001fedee = t292;
    *(uint8_t*)0x7fff001feded = t293;
    *(uint8_t*)0x7fff001fedec = t294;
    *(uint8_t*)0x7fff001fedeb = t295;
    *(uint8_t*)0x7fff001fedea = t296;
    *(uint8_t*)0x7fff001fede9 = t297;
    *(uint64_t*)0x7fff001fede8 = v7483;

    // 0x14295c04a: or edi, r12d
    *(bytes<0>*)<sym> = t298;

    // 0x14295c04f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295c06c: mov qword ptr [rbx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7532;

    // 0x14295c075: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295c085: cmp r9d, ecx
    *(bytes<0>*)<sym> = t299;

    // 0x14295c090: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1e;
    *(uint8_t*)0x7fff001fee46 = 0x13;
    *(uint8_t*)0x7fff001fee45 = 0xd0;
    *(uint8_t*)0x7fff001fee44 = 0x99;
    *(uint8_t*)0x7fff001fee43 = 0xd4;
    *(uint8_t*)0x7fff001fee42 = 0xda;
    *(uint8_t*)0x7fff001fee41 = 0x8d;
    *(uint64_t*)0x7fff001fee40 = v7600;

    // 0x14295c093: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
    *(uint64_t*)0x7fff001fee48 = v6885;

    // 0x14295c09e: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t307;
    *(uint8_t*)0x7fff001fee76 = t308;
    *(uint8_t*)0x7fff001fee75 = t309;
    *(uint8_t*)0x7fff001fee74 = t310;
    *(uint8_t*)0x7fff001fee73 = t311;
    *(uint8_t*)0x7fff001fee72 = t312;
    *(uint8_t*)0x7fff001fee71 = t313;
    *(uint64_t*)0x7fff001fee70 = v7624;

    // 0x14295c0a2: mov qword ptr [rdx + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7269;

    // 0x14295c0ac: add r13d, esi
    *(bytes<0>*)<sym> = t314;

    // 0x14295c0af: neg r13d
    *(bytes<0>*)<sym> = t315;

    // 0x14295c0b4: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = t316;

    // 0x14295c0be: and ecx, esi
    *(bytes<0>*)<sym> = t317;

    // 0x14295c0c0: or ecx, eax
    *(bytes<0>*)<sym> = t318;

    // 0x14295c0c2: add ecx, edi
    *(bytes<0>*)<sym> = t319;

    // 0x14295c0c8: add edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t298;

    // 0x14295c0cd: sub edx, ecx
    *(bytes<0>*)<sym> = t320;

    // 0x14295c107: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x17;
    *(uint8_t*)0x7fff001fedde = 0x72;
    *(uint8_t*)0x7fff001feddd = 0xbe;
    *(uint8_t*)0x7fff001feddc = 0xe9;
    *(uint8_t*)0x7fff001feddb = 0x1d;
    *(uint8_t*)0x7fff001fedda = 0x60;
    *(uint8_t*)0x7fff001fedd9 = 0x15;
    *(uint64_t*)0x7fff001fedd8 = v7787;

    // 0x14295c1ae: mov qword ptr [r10 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t321;
    *(uint8_t*)0x7fff001fef2e = t322;
    *(uint8_t*)0x7fff001fef2d = t323;
    *(uint8_t*)0x7fff001fef2c = t324;
    *(uint8_t*)0x7fff001fef2b = t325;
    *(uint8_t*)0x7fff001fef2a = t326;
    *(uint8_t*)0x7fff001fef29 = t327;
    *(uint64_t*)0x7fff001fef28 = v7958;

    // 0x14295c1d6: mov qword ptr [r10 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8021;

    // 0x14295c1fd: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t328;
    *(uint8_t*)0x7fff001fef3e = t329;
    *(uint8_t*)0x7fff001fef3d = t330;
    *(uint8_t*)0x7fff001fef3c = t331;
    *(uint8_t*)0x7fff001fef3b = t332;
    *(uint8_t*)0x7fff001fef3a = t333;
    *(uint8_t*)0x7fff001fef39 = t334;
    *(uint64_t*)0x7fff001fef38 = v8052;

    // 0x14295c247: mov qword ptr [r10 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t335;
    *(uint8_t*)0x7fff001fef46 = t336;
    *(uint8_t*)0x7fff001fef45 = t337;
    *(uint8_t*)0x7fff001fef44 = t338;
    *(uint8_t*)0x7fff001fef43 = t339;
    *(uint8_t*)0x7fff001fef42 = t340;
    *(uint8_t*)0x7fff001fef41 = t341;
    *(uint64_t*)0x7fff001fef40 = v8156;

    // 0x14295c2c5: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v8300;

    // 0x14295c30b: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x64;
    *(uint8_t*)0x7fff001fefde = 0x66;
    *(uint8_t*)0x7fff001fefdd = 0xbd;
    *(uint8_t*)0x7fff001fefdc = 0x17;
    *(uint8_t*)0x7fff001fefdb = 0x59;
    *(uint8_t*)0x7fff001fefda = 0xb8;
    *(uint8_t*)0x7fff001fefd9 = 0x4d;
    *(uint64_t*)0x7fff001fefd8 = v8365;

    // 0x1403a87e2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x87;
    *(uint64_t*)0x7fff001fee38 = 0x1403a87e7;

    // 0x1403a87ef: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x87;
    *(uint64_t*)0x7fff001feff8 = 0x1403a87f3;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t342;
    *(uint8_t*)0x7fff001feff6 = t343;
    *(uint8_t*)0x7fff001feff5 = t344;
    *(uint8_t*)0x7fff001feff4 = t345;
    *(uint8_t*)0x7fff001feff3 = t346;
    *(uint8_t*)0x7fff001feff2 = t347;
    *(uint8_t*)0x7fff001feff1 = t348;
    *(uint64_t*)0x7fff001feff0 = v8526;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t349;
    *(uint8_t*)0x7fff001fefee = t350;
    *(uint8_t*)0x7fff001fefed = t351;
    *(uint8_t*)0x7fff001fefec = t352;
    *(uint8_t*)0x7fff001fefeb = t353;
    *(uint8_t*)0x7fff001fefea = t354;
    *(uint8_t*)0x7fff001fefe9 = t355;
    *(uint64_t*)0x7fff001fefe8 = v8556;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xa0a2e446f6b2a018: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t356;
    *(uint8_t*)0x2197fb1752c4d5c8 = t356;

    // 0xa0a2e446f6b2a01a: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t357;
    *(uint8_t*)0x2197fb1752c4d5c8 = t357;

    // 0xa0a2e446f6b2a01c: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t358;
    *(uint8_t*)0x2197fb1752c4d5c8 = t358;

    // 0xa0a2e446f6b2a01e: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t359;
    *(uint8_t*)0x2197fb1752c4d5c8 = t359;

    // 0xa0a2e446f6b2a020: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t360;
    *(uint8_t*)0x2197fb1752c4d5c8 = t360;

    // 0xa0a2e446f6b2a022: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t361;
    *(uint8_t*)0x2197fb1752c4d5c8 = t361;

    // 0xa0a2e446f6b2a024: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t362;
    *(uint8_t*)0x2197fb1752c4d5c8 = t362;

    // 0xa0a2e446f6b2a026: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t363;
    *(uint8_t*)0x2197fb1752c4d5c8 = t363;

    // 0xa0a2e446f6b2a028: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t364;
    *(uint8_t*)0x2197fb1752c4d5c8 = t364;

    // 0xa0a2e446f6b2a02a: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t365;
    *(uint8_t*)0x2197fb1752c4d5c8 = t365;

    // 0xa0a2e446f6b2a02c: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t366;
    *(uint8_t*)0x2197fb1752c4d5c8 = t366;

    // 0xa0a2e446f6b2a02e: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t367;
    *(uint8_t*)0x2197fb1752c4d5c8 = t367;

    // 0xa0a2e446f6b2a030: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t368;
    *(uint8_t*)0x2197fb1752c4d5c8 = t368;

    // 0xa0a2e446f6b2a032: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t369;
    *(uint8_t*)0x2197fb1752c4d5c8 = t369;

    // 0xa0a2e446f6b2a034: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t370;
    *(uint8_t*)0x2197fb1752c4d5c8 = t370;

    // 0xa0a2e446f6b2a036: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t371;
    *(uint8_t*)0x2197fb1752c4d5c8 = t371;

    // 0xa0a2e446f6b2a038: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t372;
    *(uint8_t*)0x2197fb1752c4d5c8 = t372;

    // 0xa0a2e446f6b2a03a: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t373;
    *(uint8_t*)0x2197fb1752c4d5c8 = t373;

    // 0xa0a2e446f6b2a03c: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t374;
    *(uint8_t*)0x2197fb1752c4d5c8 = t374;

    // 0xa0a2e446f6b2a03e: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t375;
    *(uint8_t*)0x2197fb1752c4d5c8 = t375;

    // 0xa0a2e446f6b2a040: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t376;
    *(uint8_t*)0x2197fb1752c4d5c8 = t376;

    // 0xa0a2e446f6b2a042: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t377;
    *(uint8_t*)0x2197fb1752c4d5c8 = t377;

    // 0xa0a2e446f6b2a044: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t378;
    *(uint8_t*)0x2197fb1752c4d5c8 = t378;

    // 0xa0a2e446f6b2a046: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t379;
    *(uint8_t*)0x2197fb1752c4d5c8 = t379;

    // 0xa0a2e446f6b2a048: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t380;
    *(uint8_t*)0x2197fb1752c4d5c8 = t380;

    // 0xa0a2e446f6b2a04a: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t381;
    *(uint8_t*)0x2197fb1752c4d5c8 = t381;

    // 0xa0a2e446f6b2a04c: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t382;
    *(uint8_t*)0x2197fb1752c4d5c8 = t382;

    // 0xa0a2e446f6b2a04e: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t383;
    *(uint8_t*)0x2197fb1752c4d5c8 = t383;

    // 0xa0a2e446f6b2a050: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t384;
    *(uint8_t*)0x2197fb1752c4d5c8 = t384;

    // 0xa0a2e446f6b2a052: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t385;
    *(uint8_t*)0x2197fb1752c4d5c8 = t385;

    // 0xa0a2e446f6b2a054: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t386;
    *(uint8_t*)0x2197fb1752c4d5c8 = t386;

    // 0xa0a2e446f6b2a056: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t387;
    *(uint8_t*)0x2197fb1752c4d5c8 = t387;

    // 0xa0a2e446f6b2a058: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t388;
    *(uint8_t*)0x2197fb1752c4d5c8 = t388;

    // 0xa0a2e446f6b2a05a: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t389;
    *(uint8_t*)0x2197fb1752c4d5c8 = t389;

    // 0xa0a2e446f6b2a05c: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t390;
    *(uint8_t*)0x2197fb1752c4d5c8 = t390;

    // 0xa0a2e446f6b2a05e: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t391;
    *(uint8_t*)0x2197fb1752c4d5c8 = t391;

    // 0xa0a2e446f6b2a060: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t392;
    *(uint8_t*)0x2197fb1752c4d5c8 = t392;

    // 0xa0a2e446f6b2a062: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t393;
    *(uint8_t*)0x2197fb1752c4d5c8 = t393;

    // 0xa0a2e446f6b2a064: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t394;
    *(uint8_t*)0x2197fb1752c4d5c8 = t394;

    // 0xa0a2e446f6b2a066: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t395;
    *(uint8_t*)0x2197fb1752c4d5c8 = t395;

    // 0xa0a2e446f6b2a068: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t396;
    *(uint8_t*)0x2197fb1752c4d5c8 = t396;

    // 0xa0a2e446f6b2a06a: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t397;
    *(uint8_t*)0x2197fb1752c4d5c8 = t397;

    // 0xa0a2e446f6b2a06c: add byte ptr [rax], al
    *(uint8_t*)0x2197fb1752c4d5c8 = t398;
    *(uint8_t*)0x2197fb1752c4d5c8 = t398;
```
