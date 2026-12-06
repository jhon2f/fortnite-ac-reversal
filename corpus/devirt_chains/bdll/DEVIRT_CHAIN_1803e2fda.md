# Devirtualized pseudocode — chain bdll_1803e2fda

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e2fda` |
| seed | `0xb22aeaa3360959e8` |
| insns_emulated | `3853` |
| expected_insns | `1125` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd019f262c5cd9ebf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1131 |
| raw mem_writes | 6469 |
| stmts after lifting | 2482 |
| constant-only writes before fold | 1520 |
| constant-only writes after fold  | 1520 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 881 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0xd019f262c5cd8a6d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xd34dfc384ff81fc3
   rsp = 0x7fff001fef68
   rip = 0xd019f262c5cd9ec1
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4037)
    t2 = (v6326 ^ v6322)
    t3 = (v6328 * v6322)
    t4 = (v6339 >> 0x3c)
    t5 = (v6348 >> 0x20)
    t6 = (v6350 >> (zext<64>(extract<7:0>(v6341)) & 0x3f))
    t7 = (v6357 ^ v6335)
    t8 = (v6373 ^ v6371)
    t9 = (v6375 * v6371)
   t10 = (v6386 >> 0x3c)
   t11 = (v6395 >> 0x20)
   t12 = (v6397 >> (zext<64>(extract<7:0>(v6388)) & 0x3f))
   t13 = (v6364 * v6322)
   t14 = (v6404 ^ v6382)
   t15 = (v6415 * v6371)
   t16 = (v6422 ^ v6411)
   t17 = (v6435 ^ v6433)
   t18 = (v6437 * v6433)
   t19 = (v6448 >> 0x3c)
   t20 = (v6457 >> 0x20)
   t21 = (v6459 >> (zext<64>(extract<7:0>(v6450)) & 0x3f))
   t22 = (v6473 ^ v6426)
   t23 = (v6466 ^ v6444)
   t24 = (v6482 * v6433)
   t25 = (v6489 ^ v6411)
   t26 = (v6500 ^ v6493)
   t27 = (v6502 | v6475)
   t28 = (v6518 ^ v6516)
   t29 = (v6520 * v6516)
   t30 = (v6531 >> 0x3c)
   t31 = (v6540 >> 0x20)
   t32 = (v6542 >> (zext<64>(extract<7:0>(v6533)) & 0x3f))
   t33 = (v6549 ^ v6527)
   t34 = (v6556 * v6516)
   t35 = (v6563 ^ v6411)
   t36 = (v6574 ^ v6567)
   t37 = (v6576 | v6509)
   t38 = concat(0x0, ((v6614 == 1) ? 0x1 : 0x0))
   t39 = (v6324 ^ v6618)
   t40 = (v6620 * v6618)
   t41 = (v6631 >> 0x3c)
   t42 = (v6640 >> 0x20)
   t43 = (v6642 >> (zext<64>(extract<7:0>(v6633)) & 0x3f))
   t44 = (v6649 ^ v6627)
   t45 = (v6663 * v6618)
   t46 = (v6670 ^ v6411)
   t47 = (v6674 - v5707)
   t48 = (v6721 + v6713)
   t49 = (v6809 - v6811)
   t50 = (v6813 + v6800)
   t51 = (v6829 + v6821)
   t52 = (v6890 - v6811)
   t53 = (v6892 + v6881)
   t54 = (v6920 + v6912)
   t55 = (v7094 - v7087)
   t56 = (v7087 + v7108)
   t57 = (v7114 - v7112)
   t58 = (v7124 - v7112)
   t59 = (v7096 - v7108)
   t60 = (v7184 + v7108)
   t61 = (v7270 ^ v4090)
   t62 = (v7272 - v7290)
   t63 = (v7290 + v7302)
   t64 = (v7308 - v7306)
   t65 = (v7322 - v7306)
   t66 = (v7351 + v7343)
   t67 = (v7292 - v7302)
   t68 = (v7399 + v7302)
   t69 = (v7478 ^ v7268)
   t70 = (v7486 - v7493)
   t71 = -(v7493)
   t72 = -(v7693)
   t73 = (v7687 - v7707)
   t74 = (v7725 + v7715)
   t75 = (v7898 - v7900)
   t76 = concat(extract<63:8>(v7787), 0x1)
   t77 = (v8109 + v7900)
   t78 = (v8703 * v8701)
   t79 = (v8709 >> 0x20)
   t80 = (v8718 >> 0x3c)
   t81 = (v8711 >> (zext<64>(extract<7:0>(v8720)) & 0x3f))
   t82 = (v8727 ^ v8705)
   t83 = (v8738 * v8701)
   t84 = (v8747 ^ v8685)
   t85 = (v8745 * v8751)
   t86 = (v8736 ^ v8685)
   t87 = (v8781 ^ v8777)
   t88 = (v8734 * v8751)
   t89 = (v8693 ^ v8685)
   t90 = (v8799 ^ v8795)
   t91 = (v8691 * v8751)
   t92 = (v8813 ^ v8689)
   t93 = (v8699 * v8751)
   t94 = -(v8824)
   t95 = (v8840 * v8751)
   t96 = -(v8842)
   t97 = (v8858 * v8751)
   t98 = -(v8860)
   t99 = (v8697 * v8751)
  t100 = -(v8876)
  t101 = (v8695 * v8751)
  t102 = (v8896 - v8892)
  t103 = extract<63:56>(v2059)
  t104 = extract<55:48>(v2059)
  t105 = extract<47:40>(v2059)
  t106 = extract<39:32>(v2059)
  t107 = extract<31:24>(v2059)
  t108 = extract<23:16>(v2059)
  t109 = extract<15:8>(v2059)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2056)
  t118 = extract<55:48>(v2056)
  t119 = extract<47:40>(v2056)
  t120 = extract<39:32>(v2056)
  t121 = extract<31:24>(v2056)
  t122 = extract<23:16>(v2056)
  t123 = extract<15:8>(v2056)
  t124 = extract<63:56>(v2048)
  t125 = extract<55:48>(v2048)
  t126 = extract<47:40>(v2048)
  t127 = extract<39:32>(v2048)
  t128 = extract<31:24>(v2048)
  t129 = extract<23:16>(v2048)
  t130 = extract<15:8>(v2048)
  t131 = extract<63:56>(v2049)
  t132 = extract<55:48>(v2049)
  t133 = extract<47:40>(v2049)
  t134 = extract<39:32>(v2049)
  t135 = extract<31:24>(v2049)
  t136 = extract<23:16>(v2049)
  t137 = extract<15:8>(v2049)
  t138 = extract<63:56>(v2055)
  t139 = extract<55:48>(v2055)
  t140 = extract<47:40>(v2055)
  t141 = extract<39:32>(v2055)
  t142 = extract<31:24>(v2055)
  t143 = extract<23:16>(v2055)
  t144 = extract<15:8>(v2055)
  t145 = extract<63:56>(v2054)
  t146 = extract<55:48>(v2054)
  t147 = extract<47:40>(v2054)
  t148 = extract<39:32>(v2054)
  t149 = extract<31:24>(v2054)
  t150 = extract<23:16>(v2054)
  t151 = extract<15:8>(v2054)
  t152 = extract<63:56>(v2051)
  t153 = extract<55:48>(v2051)
  t154 = extract<47:40>(v2051)
  t155 = extract<39:32>(v2051)
  t156 = extract<31:24>(v2051)
  t157 = extract<23:16>(v2051)
  t158 = extract<15:8>(v2051)
  t159 = extract<63:56>(v2247)
  t160 = extract<55:48>(v2247)
  t161 = extract<47:40>(v2247)
  t162 = extract<39:32>(v2247)
  t163 = extract<31:24>(v2247)
  t164 = extract<23:16>(v2247)
  t165 = extract<15:8>(v2247)
  t166 = extract<63:56>(v2058)
  t167 = extract<55:48>(v2058)
  t168 = extract<47:40>(v2058)
  t169 = extract<39:32>(v2058)
  t170 = extract<31:24>(v2058)
  t171 = extract<23:16>(v2058)
  t172 = extract<15:8>(v2058)
  t173 = extract<63:56>(v2053)
  t174 = extract<55:48>(v2053)
  t175 = extract<47:40>(v2053)
  t176 = extract<39:32>(v2053)
  t177 = extract<31:24>(v2053)
  t178 = extract<23:16>(v2053)
  t179 = extract<15:8>(v2053)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
  t187 = extract<63:56>(v3972)
  t188 = extract<55:48>(v3972)
  t189 = extract<47:40>(v3972)
  t190 = extract<39:32>(v3972)
  t191 = extract<31:24>(v3972)
  t192 = extract<23:16>(v3972)
  t193 = extract<15:8>(v3972)
  t194 = extract<63:56>(v3985)
  t195 = extract<55:48>(v3985)
  t196 = extract<47:40>(v3985)
  t197 = extract<39:32>(v3985)
  t198 = extract<31:24>(v3985)
  t199 = extract<23:16>(v3985)
  t200 = extract<15:8>(v3985)
  t201 = extract<63:56>(v4011)
  t202 = extract<55:48>(v4011)
  t203 = extract<47:40>(v4011)
  t204 = extract<39:32>(v4011)
  t205 = extract<31:24>(v4011)
  t206 = extract<23:16>(v4011)
  t207 = extract<15:8>(v4011)
  t208 = extract<63:56>(v4024)
  t209 = extract<55:48>(v4024)
  t210 = extract<47:40>(v4024)
  t211 = extract<39:32>(v4024)
  t212 = extract<31:24>(v4024)
  t213 = extract<23:16>(v4024)
  t214 = extract<15:8>(v4024)
  t215 = extract<31:0>(v2055)
  t216 = extract<63:56>(v4038)
  t217 = extract<55:48>(v4038)
  t218 = extract<47:40>(v4038)
  t219 = extract<39:32>(v4038)
  t220 = extract<63:56>(v4051)
  t221 = extract<55:48>(v4051)
  t222 = extract<47:40>(v4051)
  t223 = extract<39:32>(v4051)
  t224 = extract<31:24>(v4051)
  t225 = extract<23:16>(v4051)
  t226 = extract<15:8>(v4051)
  t227 = extract<63:56>(v4064)
  t228 = extract<55:48>(v4064)
  t229 = extract<47:40>(v4064)
  t230 = extract<39:32>(v4064)
  t231 = extract<31:24>(v4064)
  t232 = extract<23:16>(v4064)
  t233 = extract<15:8>(v4064)
  t234 = extract<63:56>(v4077)
  t235 = extract<55:48>(v4077)
  t236 = extract<47:40>(v4077)
  t237 = extract<39:32>(v4077)
  t238 = extract<31:24>(v4077)
  t239 = extract<23:16>(v4077)
  t240 = extract<15:8>(v4077)
  t241 = extract<63:56>(v4103)
  t242 = extract<55:48>(v4103)
  t243 = extract<47:40>(v4103)
  t244 = extract<39:32>(v4103)
  t245 = extract<31:24>(v4103)
  t246 = extract<23:16>(v4103)
  t247 = extract<15:8>(v4103)
  t248 = extract<63:56>(v4116)
  t249 = extract<55:48>(v4116)
  t250 = extract<47:40>(v4116)
  t251 = extract<39:32>(v4116)
  t252 = extract<31:24>(v4116)
  t253 = extract<23:16>(v4116)
  t254 = extract<15:8>(v4116)
  t255 = extract<63:56>(v5097)
  t256 = extract<55:48>(v5097)
  t257 = extract<47:40>(v5097)
  t258 = extract<39:32>(v5097)
  t259 = extract<31:24>(v5097)
  t260 = extract<23:16>(v5097)
  t261 = extract<15:8>(v5097)
  t262 = extract<63:56>(v5234)
  t263 = extract<55:48>(v5234)
  t264 = extract<47:40>(v5234)
  t265 = extract<39:32>(v5234)
  t266 = extract<31:24>(v5234)
  t267 = extract<23:16>(v5234)
  t268 = extract<15:8>(v5234)
  t269 = extract<63:56>(v7272)
  t270 = extract<55:48>(v7272)
  t271 = extract<47:40>(v7272)
  t272 = extract<39:32>(v7272)
  t273 = extract<31:24>(v7272)
  t274 = extract<23:16>(v7272)
  t275 = extract<15:8>(v7272)
  t276 = extract<63:56>(v7004)
  t277 = extract<55:48>(v7004)
  t278 = extract<47:40>(v7004)
  t279 = extract<39:32>(v7004)
  t280 = extract<31:24>(v7004)
  t281 = extract<23:16>(v7004)
  t282 = extract<15:8>(v7004)
  t283 = extract<63:56>(v7260)
  t284 = extract<55:48>(v7260)
  t285 = extract<47:40>(v7260)
  t286 = extract<39:32>(v7260)
  t287 = extract<31:24>(v7260)
  t288 = extract<23:16>(v7260)
  t289 = extract<15:8>(v7260)
  t290 = extract<63:56>(v7459)
  t291 = extract<55:48>(v7459)
  t292 = extract<47:40>(v7459)
  t293 = extract<39:32>(v7459)
  t294 = extract<31:24>(v7459)
  t295 = extract<23:16>(v7459)
  t296 = extract<15:8>(v7459)
  t297 = extract<63:56>(v7559)
  t298 = extract<55:48>(v7559)
  t299 = extract<47:40>(v7559)
  t300 = extract<39:32>(v7559)
  t301 = extract<31:24>(v7559)
  t302 = extract<23:16>(v7559)
  t303 = extract<15:8>(v7559)
  t304 = extract<63:56>(v7787)
  t305 = extract<55:48>(v7787)
  t306 = extract<47:40>(v7787)
  t307 = extract<39:32>(v7787)
  t308 = extract<31:24>(v7787)
  t309 = extract<23:16>(v7787)
  t310 = extract<15:8>(v7787)
  t311 = extract<63:56>(v8113)
  t312 = extract<55:48>(v8113)
  t313 = extract<47:40>(v8113)
  t314 = extract<39:32>(v8113)
  t315 = extract<31:24>(v8113)
  t316 = extract<23:16>(v8113)
  t317 = extract<15:8>(v8113)
  t318 = extract<63:56>(v8525)
  t319 = extract<55:48>(v8525)
  t320 = extract<47:40>(v8525)
  t321 = extract<39:32>(v8525)
  t322 = extract<31:24>(v8525)
  t323 = extract<23:16>(v8525)
  t324 = extract<15:8>(v8525)
  t325 = extract<63:56>(v8529)
  t326 = extract<55:48>(v8529)
  t327 = extract<47:40>(v8529)
  t328 = extract<39:32>(v8529)
  t329 = extract<31:24>(v8529)
  t330 = extract<23:16>(v8529)
  t331 = extract<15:8>(v8529)
  t332 = extract<63:56>(v8549)
  t333 = extract<55:48>(v8549)
  t334 = extract<47:40>(v8549)
  t335 = extract<39:32>(v8549)
  t336 = extract<31:24>(v8549)
  t337 = extract<23:16>(v8549)
  t338 = extract<15:8>(v8549)
  t339 = extract<63:56>(v8545)
  t340 = extract<55:48>(v8545)
  t341 = extract<47:40>(v8545)
  t342 = extract<39:32>(v8545)
  t343 = extract<31:24>(v8545)
  t344 = extract<23:16>(v8545)
  t345 = extract<15:8>(v8545)
  t346 = extract<63:56>(v8503)
  t347 = extract<55:48>(v8503)
  t348 = extract<47:40>(v8503)
  t349 = extract<39:32>(v8503)
  t350 = extract<31:24>(v8503)
  t351 = extract<23:16>(v8503)
  t352 = extract<15:8>(v8503)
  t353 = extract<63:56>(v8559)
  t354 = extract<55:48>(v8559)
  t355 = extract<47:40>(v8559)
  t356 = extract<39:32>(v8559)
  t357 = extract<31:24>(v8559)
  t358 = extract<23:16>(v8559)
  t359 = extract<15:8>(v8559)
  t360 = extract<63:56>(v8537)
  t361 = extract<55:48>(v8537)
  t362 = extract<47:40>(v8537)
  t363 = extract<39:32>(v8537)
  t364 = extract<31:24>(v8537)
  t365 = extract<23:16>(v8537)
  t366 = extract<15:8>(v8537)
  t367 = extract<63:56>(v8687)
  t368 = extract<55:48>(v8687)
  t369 = extract<47:40>(v8687)
  t370 = extract<39:32>(v8687)
  t371 = extract<31:24>(v8687)
  t372 = extract<23:16>(v8687)
  t373 = extract<15:8>(v8687)
  t374 = extract<7:0>(v8898)
  t375 = (0x2 * extract<7:0>(v8898))
  t376 = (0x3 * extract<7:0>(v8898))
  t377 = (0x4 * extract<7:0>(v8898))
  t378 = (0x5 * extract<7:0>(v8898))
  t379 = (0x6 * extract<7:0>(v8898))
  t380 = (0x7 * extract<7:0>(v8898))
  t381 = (0x8 * extract<7:0>(v8898))
  t382 = (0x9 * extract<7:0>(v8898))
  t383 = (0xa * extract<7:0>(v8898))
  t384 = (0xb * extract<7:0>(v8898))
  t385 = (0xc * extract<7:0>(v8898))
  t386 = (0xd * extract<7:0>(v8898))
  t387 = (0xe * extract<7:0>(v8898))
  t388 = (0xf * extract<7:0>(v8898))
  t389 = (0x10 * extract<7:0>(v8898))
  t390 = (0x11 * extract<7:0>(v8898))
  t391 = (0x12 * extract<7:0>(v8898))
  t392 = (0x13 * extract<7:0>(v8898))
  t393 = (0x14 * extract<7:0>(v8898))
  t394 = (0x15 * extract<7:0>(v8898))
  t395 = (0x16 * extract<7:0>(v8898))
  t396 = (0x17 * extract<7:0>(v8898))
  t397 = (0x18 * extract<7:0>(v8898))
  t398 = (0x19 * extract<7:0>(v8898))
  t399 = (0x1a * extract<7:0>(v8898))
  t400 = (0x1b * extract<7:0>(v8898))
  t401 = (0x1c * extract<7:0>(v8898))
  t402 = (0x1d * extract<7:0>(v8898))
  t403 = (0x1e * extract<7:0>(v8898))
  t404 = (0x1f * extract<7:0>(v8898))
  t405 = (0x20 * extract<7:0>(v8898))
  t406 = (0x21 * extract<7:0>(v8898))
  t407 = (0x22 * extract<7:0>(v8898))
  t408 = (0x23 * extract<7:0>(v8898))
  t409 = (0x24 * extract<7:0>(v8898))
  t410 = (0x25 * extract<7:0>(v8898))
  t411 = (0x26 * extract<7:0>(v8898))
  t412 = (0x27 * extract<7:0>(v8898))
  t413 = (0x28 * extract<7:0>(v8898))
  t414 = (0x29 * extract<7:0>(v8898))
  t415 = (0x2a * extract<7:0>(v8898))
  t416 = (0x2b * extract<7:0>(v8898))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ebdf66: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f08e30: mov rbp, rsp
    rbp = v2770;

    // 0x180f08e3a: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180f08e42: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180f08e86: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180f08e98: mov rax, r14
    rax = v2869;

    // 0x180f08eb9: mov r8, rdi
    r8 = v2865;

    // 0x180f08ebc: xor r8, rsi
    r8 = v2901;

    // 0x180f08ec3: mov rcx, r8
    rcx = v2912;

    // 0x180f08eca: mov rax, r8
    rax = v2912;

    // 0x180f08ed7: add r9, rdx
    r9 = v2941;

    // 0x180f08eef: mov rsi, rdi
    rsi = v2865;

    // 0x180f08ef2: xor rsi, rdx
    rsi = v2979;

    // 0x180f08ef9: mov rcx, rsi
    rcx = v2990;

    // 0x180f08f00: mov rbx, rsi
    rbx = v2990;

    // 0x180f08f1e: mov rdx, rdi
    rdx = v2865;

    // 0x180f08f21: mov r10, rdi
    r10 = v2865;

    // 0x180f08f28: xor rdx, rsi
    rdx = v3037;

    // 0x180f08f2f: mov rcx, rdx
    rcx = v3061;

    // 0x180f08f36: mov r8, rdx
    r8 = v3061;

    // 0x180f08f8e: or rdx, rcx
    rdx = v3092;

    // 0x180f08fa6: xor r10, r8
    r10 = v3193;

    // 0x180f08fad: mov rcx, r10
    rcx = v3202;

    // 0x180f08fb4: mov r11, r10
    r11 = v3202;

    // 0x180f08fea: imul rcx, rdx
    rcx = v3280;

    // 0x180f08fee: mov r10, rdx
    r10 = v3273;

    // 0x180f09013: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2822;

    // 0x180f0901f: imul rax, rcx
    rax = v3326;

    // 0x180f09048: imul r8, r10
    r8 = v3403;

    // 0x180f09058: imul rax, rcx
    rax = v3417;

    // 0x180f0907d: imul r8, r10
    r8 = v3472;

    // 0x180f09095: imul rax, rcx
    rax = v3497;

    // 0x180f090c0: imul r9, r10
    r9 = v3574;

    // 0x180f090c7: imul rax, rcx
    rax = v3594;

    // 0x180f090e5: mov r11, rdi
    r11 = v3641;

    // 0x180f090e8: xor r11, r10
    r11 = v3643;

    // 0x180f090ef: mov rcx, r11
    rcx = v3654;

    // 0x180f090f6: mov r8, r11
    r8 = v3654;

    // 0x180f0910a: mov r14, rdi
    r14 = v3641;

    // 0x180f0910d: xor r14, rax
    r14 = v3683;

    // 0x180f09114: mov rcx, r14
    rcx = v3694;

    // 0x180f0911b: mov r9, r14
    r9 = v3694;

    // 0x180f0914d: mov r10, rdi
    r10 = v3641;

    // 0x180f09150: xor r10, r8
    r10 = v3761;

    // 0x180f09157: mov rcx, r10
    rcx = v3772;

    // 0x180f0915e: mov r11, r10
    r11 = v3772;

    // 0x180f0917f: or r8, rax
    r8 = v3754;

    // 0x180f0918c: xor rdi, rax
    rdi = v3835;

    // 0x180f09193: mov rcx, rdi
    rcx = v3844;

    // 0x180f0919a: mov r10, rdi
    r10 = v3844;

    // 0x180f091e2: or rax, r8
    rax = v3828;

    // 0x180f091e5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f091f0: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180f091fc: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f09208: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180f09214: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180f0921d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180f0922c: mov eax, dword ptr [r12 + 0xa0]
    rax = t1;

    // 0x180f09238: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180f09244: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180f09253: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180f09271: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180f09280: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180f09296: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2949;

    // 0x180f092ac: mov r14, r10
    r14 = v4133;

    // 0x180f092af: xor r14, r8
    r14 = v4137;

    // 0x180f092b6: mov rcx, r14
    rcx = v4148;

    // 0x180f092bd: mov rbx, r14
    rbx = v4148;

    // 0x180f092d1: mov rax, r10
    rax = v4133;

    // 0x180f092d4: xor rax, rdi
    rax = v4177;

    // 0x180f092db: mov rcx, rax
    rcx = v4188;

    // 0x180f092e9: mov r12, rax
    r12 = v4188;

    // 0x180f092f0: shr r12, cl
    r12 = v4214;

    // 0x180f0931b: mov r14, r10
    r14 = v4133;

    // 0x180f0931e: xor r14, rax
    r14 = v4266;

    // 0x180f09325: mov rcx, r14
    rcx = v4277;

    // 0x180f0932c: mov r12, r14
    r12 = v4277;

    // 0x180f09357: mov rax, r10
    rax = v4133;

    // 0x180f0935a: xor rax, rdx
    rax = v4333;

    // 0x180f09361: mov rcx, rax
    rcx = v4344;

    // 0x180f09368: mov r12, rax
    r12 = v4344;

    // 0x180f093a3: mov r15, r10
    r15 = v4133;

    // 0x180f09440: mov rax, rbx
    rax = v4738;

    // 0x180f0944a: mov rcx, rax
    rcx = v4751;

    // 0x180f09451: mov r8, rax
    r8 = v4751;

    // 0x180f09468: mov rdx, rbx
    rdx = v4738;

    // 0x180f09472: mov rcx, rdx
    rcx = v4798;

    // 0x180f09479: mov r14, rdx
    r14 = v4798;

    // 0x180f0949b: mov rdx, rbx
    rdx = v4738;

    // 0x180f094a5: mov rcx, rdx
    rcx = v4860;

    // 0x180f094ac: mov r10, rdx
    r10 = v4860;

    // 0x180f094f4: mov rdx, rbx
    rdx = v4738;

    // 0x180f094fe: mov rcx, rdx
    rcx = v4967;

    // 0x180f09505: mov r10, rdx
    r10 = v4967;

    // 0x180f0954b: mov rcx, rbx
    rcx = v5064;

    // 0x180f09552: mov rdx, rbx
    rdx = v5064;

    // 0x180f09566: mov r15, qword ptr [rbp - 0x40]
    r15 = v3365;

    // 0x180f0956a: mov r12, qword ptr [rbp - 0x68]
    r12 = v4051;

    // 0x180f095b6: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2865;

    // 0x180f095ba: mov r8, rbx
    r8 = v5192;

    // 0x180f095bd: xor r8, rax
    r8 = v5190;

    // 0x180f095c4: mov rcx, r8
    rcx = v5203;

    // 0x180f095cb: mov rdx, r8
    rdx = v5203;

    // 0x180f095df: mov r15, qword ptr [rbp - 0x60]
    r15 = v4116;

    // 0x180f095f8: mov rsi, rbx
    rsi = v5192;

    // 0x180f095fb: xor rsi, rax
    rsi = v5258;

    // 0x180f09602: mov rcx, rsi
    rcx = v5269;

    // 0x180f09609: mov r8, rsi
    r8 = v5269;

    // 0x180f0962a: mov r15, rax
    r15 = v5318;

    // 0x180f0963e: mov rsi, rbx
    rsi = v5192;

    // 0x180f09641: xor rsi, rax
    rsi = v5338;

    // 0x180f09648: mov rcx, rsi
    rcx = v5349;

    // 0x180f0964f: mov r8, rsi
    r8 = v5349;

    // 0x180f0967e: imul r11, rax
    r11 = v4891;

    // 0x180f09684: mov rax, rcx
    rax = v5398;

    // 0x180f09698: mov r8, rbx
    r8 = v5192;

    // 0x180f0969b: xor r8, rax
    r8 = v5458;

    // 0x180f096a2: mov rcx, r8
    rcx = v5469;

    // 0x180f096a9: mov r10, r8
    r10 = v5469;

    // 0x180f096d6: mov r10, rax
    r10 = v5543;

    // 0x180f096e3: mov r8, rbx
    r8 = v5192;

    // 0x180f096e6: xor r8, rax
    r8 = v5547;

    // 0x180f096ed: mov rcx, r8
    rcx = v5558;

    // 0x180f096f4: mov r14, r8
    r14 = v5558;

    // 0x180f09708: mov r15, qword ptr [rbp - 0x30]
    r15 = v3536;

    // 0x180f09728: mov rax, r14
    rax = v5627;

    // 0x180f0973b: mov rax, rbx
    rax = v5192;

    // 0x180f0973e: xor rax, rdi
    rax = v4177;

    // 0x180f09745: mov rcx, rax
    rcx = v5674;

    // 0x180f0974c: mov rdx, rax
    rdx = v5674;

    // 0x180f09753: shr rdx, cl
    rdx = v5689;

    // 0x180f0975a: add r14, r11
    r14 = v5436;

    // 0x180f0976f: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x180f09773: mov r11, qword ptr [rbp - 8]
    r11 = v2852;

    // 0x180f0978f: mov rcx, rdx
    rcx = v5726;

    // 0x180f09795: sub rcx, r12
    rcx = v5782;

    // 0x180f097a5: mov rdi, rax
    rdi = v5800;

    // 0x180f097b2: mov r8, rbx
    r8 = v5192;

    // 0x180f097b5: xor r8, rsi
    r8 = v5810;

    // 0x180f097bc: mov rcx, r8
    rcx = v5821;

    // 0x180f097c3: mov rdx, r8
    rdx = v5821;

    // 0x180f097da: mov r10, rbx
    r10 = v5192;

    // 0x180f097dd: xor r10, r9
    r10 = v5857;

    // 0x180f097e4: mov rcx, r10
    rcx = v5868;

    // 0x180f097eb: mov r8, r10
    r8 = v5868;

    // 0x180f0980d: mov r9, rbx
    r9 = v5192;

    // 0x180f09810: xor r9, rsi
    r9 = v5919;

    // 0x180f09817: mov rcx, r9
    rcx = v5930;

    // 0x180f0981e: mov r10, r9
    r10 = v5930;

    // 0x180f09835: mov rcx, rax
    rcx = v5961;

    // 0x180f0985d: mov rax, qword ptr [rbp - 0x20]
    rax = v3286;

    // 0x180f0987d: mov r9, rbx
    r9 = v5192;

    // 0x180f09880: mov r15, rbx
    r15 = v5192;

    // 0x180f09883: xor r9, r8
    r9 = v6052;

    // 0x180f0988a: mov rcx, r9
    rcx = v6065;

    // 0x180f09891: mov r10, r9
    r10 = v6065;

    // 0x180f098a5: mov rax, qword ptr [rbp - 0x38]
    rax = v3622;

    // 0x180f098b6: mov rax, r11
    rax = v5746;

    // 0x180f098e1: mov rax, rsi
    rax = v6160;

    // 0x180f098f2: mov r8, r15
    r8 = v6056;

    // 0x180f098f5: xor r8, rsi
    r8 = v6180;

    // 0x180f098fc: mov rcx, r8
    rcx = v6191;

    // 0x180f09903: mov r9, r8
    r9 = v6191;

    // 0x180f0990a: shr r9, cl
    r9 = v6206;

    // 0x180f0991b: mov rcx, r9
    rcx = v6231;

    // 0x180f09921: sub rcx, r12
    rcx = v6251;

    // 0x180f0992b: sub rcx, rdi
    rcx = v6259;

    // 0x180f09943: lea rcx, [rdx + r14]
    rcx = v5707;

    // 0x180f09947: add rcx, rsi
    rcx = v6302;

    // 0x180f09961: mov rax, qword ptr [rbp - 0x90]
    rax = v3972;

    // 0x180f09968: mov r9, rax
    r9 = v6324;

    // 0x180f0996b: xor r9, r8
    r9 = t2;

    // 0x180f0996e: imul r9, r8
    r9 = t3;

    // 0x180f09972: mov rcx, r9
    rcx = v6335;

    // 0x180f09975: shr rcx, 0x3c
    rcx = t4;

    // 0x180f09979: mov r15, r9
    r15 = v6335;

    // 0x180f0997c: shr r15, 0x20
    r15 = t5;

    // 0x180f09980: shr r15, cl
    r15 = t6;

    // 0x180f09983: xor r15, r9
    r15 = t7;

    // 0x180f09990: mov r13, rax
    r13 = v6324;

    // 0x180f09993: xor r13, r9
    r13 = t8;

    // 0x180f09996: imul r13, r9
    r13 = t9;

    // 0x180f0999a: mov rcx, r13
    rcx = v6382;

    // 0x180f0999d: shr rcx, 0x3c
    rcx = t10;

    // 0x180f099a1: mov r10, r13
    r10 = v6382;

    // 0x180f099a4: shr r10, 0x20
    r10 = t11;

    // 0x180f099a8: shr r10, cl
    r10 = t12;

    // 0x180f099ab: imul r15, r8
    r15 = t13;

    // 0x180f099af: xor r10, r13
    r10 = t14;

    // 0x180f099b2: imul r10, r9
    r10 = t15;

    // 0x180f099b6: xor r10, r15
    r10 = t16;

    // 0x180f099c3: mov r9, rax
    r9 = v6324;

    // 0x180f099c6: xor r9, r8
    r9 = t17;

    // 0x180f099c9: imul r9, r8
    r9 = t18;

    // 0x180f099cd: mov rcx, r9
    rcx = v6444;

    // 0x180f099d0: shr rcx, 0x3c
    rcx = t19;

    // 0x180f099d4: mov r13, r9
    r13 = v6444;

    // 0x180f099d7: shr r13, 0x20
    r13 = t20;

    // 0x180f099db: shr r13, cl
    r13 = t21;

    // 0x180f099e8: xor rcx, r10
    rcx = t22;

    // 0x180f099eb: xor r13, r9
    r13 = t23;

    // 0x180f099ee: imul r13, r8
    r13 = t24;

    // 0x180f099f2: xor r13, r15
    r13 = t25;

    // 0x180f099ff: xor r10, r13
    r10 = t26;

    // 0x180f09a02: or r10, rcx
    r10 = t27;

    // 0x180f09a0f: mov r9, rax
    r9 = v6324;

    // 0x180f09a12: xor r9, r8
    r9 = t28;

    // 0x180f09a15: imul r9, r8
    r9 = t29;

    // 0x180f09a19: mov rcx, r9
    rcx = v6527;

    // 0x180f09a1c: shr rcx, 0x3c
    rcx = t30;

    // 0x180f09a20: mov r13, r9
    r13 = v6527;

    // 0x180f09a23: shr r13, 0x20
    r13 = t31;

    // 0x180f09a27: shr r13, cl
    r13 = t32;

    // 0x180f09a2a: xor r13, r9
    r13 = t33;

    // 0x180f09a2d: imul r13, r8
    r13 = t34;

    // 0x180f09a31: xor r13, r15
    r13 = t35;

    // 0x180f09a3e: xor rcx, r13
    rcx = t36;

    // 0x180f09a41: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x180f09a48: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3305;

    // 0x180f09a5a: or rcx, r10
    rcx = t37;

    // 0x180f09a5d: sete r8b
    r8 = t38;

    // 0x180f09a6b: xor rax, r9
    rax = t39;

    // 0x180f09a6e: imul rax, r9
    rax = t40;

    // 0x180f09a72: mov rcx, rax
    rcx = v6627;

    // 0x180f09a75: shr rcx, 0x3c
    rcx = t41;

    // 0x180f09a79: mov r10, rax
    r10 = v6627;

    // 0x180f09a7c: shr r10, 0x20
    r10 = t42;

    // 0x180f09a80: shr r10, cl
    r10 = t43;

    // 0x180f09a86: xor r10, rax
    r10 = t44;

    // 0x180f09a89: imul r10, r9
    r10 = t45;

    // 0x180f09a8d: xor r10, r15
    r10 = t46;

    // 0x180f09a90: sub r10, r14
    r10 = t47;

    // 0x180f09a93: sub r10, r12
    r10 = v6681;

    // 0x180f09a96: sub r10, qword ptr [rbp - 0xc8]
    r10 = v6689;

    // 0x180f09a9d: sub r10, rsi
    r10 = v6697;

    // 0x180f09aa0: sub r10, r11
    r10 = v6705;

    // 0x180f09aad: add rax, r10
    rax = t48;

    // 0x180f09ab7: add r14, rdx
    r14 = v6731;

    // 0x180f09aba: add r14, rsi
    r14 = v6739;

    // 0x180f09abd: add r14, r11
    r14 = v6747;

    // 0x180f09ad1: add r14, rax
    r14 = v6769;

    // 0x180f09ae2: mov rdx, rdi
    rdx = v6583;

    // 0x180f09ae8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4077;

    // 0x180f09aef: mov rcx, rdi
    rcx = v6807;

    // 0x180f09af2: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3985;

    // 0x180f09af9: sub rcx, rsi
    rcx = t49;

    // 0x180f09afc: add rcx, rax
    rcx = t50;

    // 0x180f09b09: add rax, rcx
    rax = t51;

    // 0x180f09b0c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4941;

    // 0x180f09b10: or rcx, qword ptr [rbp - 0xd8]
    rcx = v5038;

    // 0x180f09b17: mov r14, qword ptr [rbp - 0x30]
    r14 = v5598;

    // 0x180f09b1b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5166;

    // 0x180f09b22: or r9, r14
    r9 = v6848;

    // 0x180f09b25: or rcx, r9
    rcx = v6852;

    // 0x180f09b28: mov r9, rcx
    r9 = v6859;

    // 0x180f09b3c: mov r10, rdx
    r10 = v6798;

    // 0x180f09b3f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2792;

    // 0x180f09b43: sub rdx, rsi
    rdx = t52;

    // 0x180f09b46: add rdx, rcx
    rdx = t53;

    // 0x180f09b4d: sub rdx, rax
    rdx = v6900;

    // 0x180f09b5a: add r15, rdx
    r15 = t54;

    // 0x180f09b5d: mov r12, qword ptr [rbp - 0x10]
    r12 = v5748;

    // 0x180f09b65: add r15, rax
    r15 = v6908;

    // 0x180f09b68: or rbx, r13
    rbx = v6596;

    // 0x180f09b6b: mov rcx, rsi
    rcx = v6811;

    // 0x180f09b6e: add rcx, r15
    rcx = v6951;

    // 0x180f09b71: mov rdx, rbx
    rdx = v6944;

    // 0x180f09b74: mov r13, qword ptr [rbp - 0x20]
    r13 = v6021;

    // 0x180f09b78: or rdx, r13
    rdx = v6963;

    // 0x180f09b7b: mov r11, qword ptr [rbp - 8]
    r11 = v6160;

    // 0x180f09b7f: or rdx, r11
    rdx = v6972;

    // 0x180f09b8d: add r15, rcx
    r15 = v6953;

    // 0x180f09b9a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4436;

    // 0x180f09ba1: add rcx, rax
    rcx = v7012;

    // 0x180f09bcc: mov rax, rdi
    rax = v6807;

    // 0x180f09bcf: sub rax, rdx
    rax = t55;

    // 0x180f09bd2: mov r9, qword ptr [rbp - 0x40]
    r9 = v5418;

    // 0x180f09bd6: mov rcx, r9
    rcx = v7104;

    // 0x180f09bd9: imul rcx, rax
    rcx = v7096;

    // 0x180f09bdd: lea rsi, [rdx + rcx]
    rsi = t56;

    // 0x180f09be1: mov r8, qword ptr [rbp - 0x70]
    r8 = v4011;

    // 0x180f09be5: sub r8, rsi
    r8 = t57;

    // 0x180f09be8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4038;

    // 0x180f09bec: sub rdi, rsi
    rdi = t58;

    // 0x180f09bef: mov r10, r8
    r10 = v7116;

    // 0x180f09bf6: sub rdi, r10
    rdi = v7126;

    // 0x180f09bfd: sub r8, r10
    r8 = v7116;

    // 0x180f09c00: sub r8, rdi
    r8 = v7152;

    // 0x180f09c03: sub rax, rcx
    rax = t59;

    // 0x180f09c06: sub rax, r10
    rax = v7168;

    // 0x180f09c09: add r10, rdx
    r10 = v7087;

    // 0x180f09c0c: add r10, rcx
    r10 = t60;

    // 0x180f09c0f: or r11, r13
    r11 = v6963;

    // 0x180f09c12: mov rcx, r8
    rcx = v7160;

    // 0x180f09c1d: sub rax, rcx
    rax = v7176;

    // 0x180f09c20: sub rax, rdi
    rax = v7224;

    // 0x180f09c23: add r10, rdi
    r10 = v7192;

    // 0x180f09c26: add r10, rcx
    r10 = v7240;

    // 0x180f09c2d: add r10, rax
    r10 = v7248;

    // 0x180f09c30: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4103;

    // 0x180f09c37: mov rcx, rsi
    rcx = v7268;

    // 0x180f09c3a: xor rcx, qword ptr [rbp - 0xb0]
    rcx = t61;

    // 0x180f09c45: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3972;

    // 0x180f09c4c: sub rcx, rdi
    rcx = t62;

    // 0x180f09c4f: mov rdx, r9
    rdx = v7104;

    // 0x180f09c52: imul rdx, rcx
    rdx = v7292;

    // 0x180f09c56: lea rax, [rdi + rdx]
    rax = t63;

    // 0x180f09c5a: mov r12, qword ptr [rbp - 0x120]
    r12 = v4024;

    // 0x180f09c61: sub r12, rax
    r12 = t64;

    // 0x180f09c6e: mov r13, qword ptr [rbp - 0x50]
    r13 = v2794;

    // 0x180f09c75: sub r9, rax
    r9 = t65;

    // 0x180f09c78: mov r8, r14
    r8 = v6848;

    // 0x180f09c7f: sub r9, r8
    r9 = v7329;

    // 0x180f09c8c: add rax, r9
    rax = t66;

    // 0x180f09c8f: mov r14, qword ptr [rbp - 0x10]
    r14 = v5748;

    // 0x180f09c97: sub r12, r8
    r12 = v7310;

    // 0x180f09c9a: sub r12, rax
    r12 = v7367;

    // 0x180f09c9d: sub rcx, rdx
    rcx = t67;

    // 0x180f09ca0: sub rcx, r8
    rcx = v7383;

    // 0x180f09ca3: add r8, rdi
    r8 = v7290;

    // 0x180f09ca6: add r8, rdx
    r8 = t68;

    // 0x180f09ca9: mov rdx, r12
    rdx = v7375;

    // 0x180f09cb0: sub rcx, rdx
    rcx = v7391;

    // 0x180f09cb3: sub rcx, rax
    rcx = v7421;

    // 0x180f09cb6: add r8, rax
    r8 = v7407;

    // 0x180f09cb9: add r8, rdx
    r8 = v7437;

    // 0x180f09cc0: mov r11, rbx
    r11 = v6944;

    // 0x180f09cc3: add r8, rcx
    r8 = v7445;

    // 0x180f09ce0: xor rcx, rsi
    rcx = t69;

    // 0x180f09ce3: mov rax, qword ptr [rbp - 0x128]
    rax = v4064;

    // 0x180f09cea: sub rcx, rax
    rcx = t70;

    // 0x180f09cf2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2865;

    // 0x180f09cf6: mov r13, rdx
    r13 = v7507;

    // 0x180f09cf9: sub r13, rax
    r13 = t71;

    // 0x180f09cfc: sub r13, rcx
    r13 = v7511;

    // 0x180f09d03: add r13, rcx
    r13 = v7503;

    // 0x180f09d06: add rax, r13
    rax = v7493;

    // 0x180f09d11: add r13, rax
    r13 = v7539;

    // 0x180f09d1e: mov rdi, rdx
    rdi = v7507;

    // 0x180f09d21: xor rdi, r9
    rdi = v7567;

    // 0x180f09d28: mov rcx, rdi
    rcx = v7578;

    // 0x180f09d2f: mov rsi, rdi
    rsi = v7578;

    // 0x180f09d43: mov rbx, rdx
    rbx = v7507;

    // 0x180f09d46: xor rdx, r12
    rdx = v7607;

    // 0x180f09d4d: mov rcx, rdx
    rcx = v7618;

    // 0x180f09d54: mov rax, rdx
    rax = v7618;

    // 0x180f09d8a: mov rdx, rbx
    rdx = v7609;

    // 0x180f09d8d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4077;

    // 0x180f09d94: sub rdx, rcx
    rdx = t72;

    // 0x180f09d9b: add rcx, rdx
    rcx = v7693;

    // 0x180f09d9e: sub rax, rcx
    rax = t73;

    // 0x180f09da1: mov rsi, rcx
    rsi = v7707;

    // 0x180f09dae: add rcx, rax
    rcx = t74;

    // 0x180f09db6: add rsi, rcx
    rsi = v7723;

    // 0x180f09db9: add rcx, rdx
    rcx = v7703;

    // 0x180f09dbc: mov rax, qword ptr [rbp - 8]
    rax = v6160;

    // 0x180f09dc4: or rax, r11
    rax = v7457;

    // 0x180f09dce: add rcx, rsi
    rcx = v7739;

    // 0x180f09ddb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2794;

    // 0x180f09de2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4090;

    // 0x180f09e04: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2822;

    // 0x180f09e0b: or rdi, r9
    rdi = v7844;

    // 0x180f09e0e: or rdi, r11
    rdi = v7846;

    // 0x180f09e11: or rdi, qword ptr [rbp - 0x70]
    rdi = v7853;

    // 0x180f09e15: imul rdi, rsi
    rdi = v7818;

    // 0x180f09e29: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5525;

    // 0x180f09e37: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7272;

    // 0x180f09e3b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4103;

    // 0x180f09e42: sub rbx, r14
    rbx = t75;

    // 0x180f09e45: mov rdi, r9
    rdi = v7844;

    // 0x180f09e54: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3251;

    // 0x180f09e5b: or rsi, qword ptr [rbp - 0x148]
    rsi = v3173;

    // 0x180f09e66: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6136;

    // 0x180f09e7e: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x180f09e85: mov r9, qword ptr [rbp - 0x38]
    r9 = v6777;

    // 0x180f09eb7: setne cl
    rcx = t76;

    // 0x180f09eba: or cl, dil
    rcx = t76;

    // 0x180f09ed6: mov r10, qword ptr [rbp - 0x80]
    r10 = v7457;

    // 0x180f09eda: or rax, r10
    rax = v8093;

    // 0x180f09edd: imul rax, rbx
    rax = v7902;

    // 0x180f09ee1: add rax, r14
    rax = t77;

    // 0x180f09eec: mov rax, qword ptr [rbp - 0x48]
    rax = v2865;

    // 0x180f09ef0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4436;

    // 0x180f09ef7: sub rax, rcx
    rax = v8132;

    // 0x180f09efa: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6974;

    // 0x180f09efe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5748;

    // 0x180f09f02: or rdx, rdi
    rdx = v8146;

    // 0x180f09f09: add rdx, rcx
    rdx = v8134;

    // 0x180f09f14: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5627;

    // 0x180f09f1b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5726;

    // 0x180f09f32: mov r8, qword ptr [rbp - 0x20]
    r8 = v6021;

    // 0x180f09f3a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6231;

    // 0x180f09f41: sub rcx, rax
    rcx = v8208;

    // 0x180f09f44: mov rsi, rcx
    rsi = v8216;

    // 0x180f09f5b: add rdx, rax
    rdx = v8236;

    // 0x180f09f6b: mov r9, qword ptr [rbp - 8]
    r9 = v6160;

    // 0x180f09f73: add rax, rcx
    rax = v8254;

    // 0x180f09f88: mov rax, qword ptr [rbp - 0x40]
    rax = v5418;

    // 0x180f09f8c: imul rcx, rax
    rcx = v8287;

    // 0x180f09fa1: imul rdx, rax
    rdx = v8303;

    // 0x180f09fbd: sub rdx, rax
    rdx = v8305;

    // 0x180f09fd1: sub rdx, rsi
    rdx = v8331;

    // 0x180f09fe5: sub rdx, rdi
    rdx = v8353;

    // 0x180f09ff9: sub rdx, r8
    rdx = v8375;

    // 0x180f0a00d: add rax, rcx
    rax = v8295;

    // 0x180f0a010: add rax, rsi
    rax = v8419;

    // 0x180f0a013: add rax, rdi
    rax = v8427;

    // 0x180f0a016: add rax, r8
    rax = v8435;

    // 0x180f0a019: add rax, r9
    rax = v8443;

    // 0x180f0a034: pop rbp
    rbp = v2057;

    // 0x180400ad7: mov rsp, r12
    rsp = v7969;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7004;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7260;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7459;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7559;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7787;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7881;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8113;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8159;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v8519;

    // 0x180185c2c: mov r8, rcx
    r8 = v8517;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v8685;

    // 0x180185c78: imul rax, rdx
    rax = t78;

    // 0x180185c7c: mov rbp, rax
    rbp = v8705;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t79;

    // 0x180185c83: mov rcx, rax
    rcx = v8705;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t80;

    // 0x180185c8a: shr rbp, cl
    rbp = t81;

    // 0x180185ca1: xor rbp, rax
    rbp = t82;

    // 0x180185cae: imul rbp, rdx
    rbp = t83;

    // 0x180185cb2: xor rbp, r15
    rbp = t84;

    // 0x180185e2a: imul rax, rbp
    rax = t85;

    // 0x180185e2e: xor r14, r15
    r14 = t86;

    // 0x180185e31: xor r14, rax
    r14 = t87;

    // 0x180185e34: imul rsi, rbp
    rsi = t88;

    // 0x180185e38: xor rbx, r15
    rbx = t89;

    // 0x180185e3b: xor rbx, rsi
    rbx = t90;

    // 0x180185e3e: imul rdi, rbp
    rdi = t91;

    // 0x180185e42: xor rdi, r10
    rdi = t92;

    // 0x180185e45: imul r12, rbp
    r12 = t93;

    // 0x180185e50: neg r12
    r12 = t94;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t95;

    // 0x180185e6c: neg rax
    rax = t96;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t97;

    // 0x180185e88: neg rax
    rax = t98;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t99;

    // 0x180185e9a: neg r13
    r13 = t100;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t101;

    // 0x180185eac: sub rax, r9
    rax = t102;

    // 0x180185eaf: mov r8, r14
    r8 = v8788;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t103;
    *(uint8_t*)0x7fff001fee4e = t104;
    *(uint8_t*)0x7fff001fee4d = t105;
    *(uint8_t*)0x7fff001fee4c = t106;
    *(uint8_t*)0x7fff001fee4b = t107;
    *(uint8_t*)0x7fff001fee4a = t108;
    *(uint8_t*)0x7fff001fee49 = t109;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t110;
    *(uint8_t*)0x7fff001fee7e = t111;
    *(uint8_t*)0x7fff001fee7d = t112;
    *(uint8_t*)0x7fff001fee7c = t113;
    *(uint8_t*)0x7fff001fee7b = t114;
    *(uint8_t*)0x7fff001fee7a = t115;
    *(uint8_t*)0x7fff001fee79 = t116;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t117;
    *(uint8_t*)0x7fff001fee26 = t118;
    *(uint8_t*)0x7fff001fee25 = t119;
    *(uint8_t*)0x7fff001fee24 = t120;
    *(uint8_t*)0x7fff001fee23 = t121;
    *(uint8_t*)0x7fff001fee22 = t122;
    *(uint8_t*)0x7fff001fee21 = t123;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t124;
    *(uint8_t*)0x7fff001feebe = t125;
    *(uint8_t*)0x7fff001feebd = t126;
    *(uint8_t*)0x7fff001feebc = t127;
    *(uint8_t*)0x7fff001feebb = t128;
    *(uint8_t*)0x7fff001feeba = t129;
    *(uint8_t*)0x7fff001feeb9 = t130;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t131;
    *(uint8_t*)0x7fff001feec6 = t132;
    *(uint8_t*)0x7fff001feec5 = t133;
    *(uint8_t*)0x7fff001feec4 = t134;
    *(uint8_t*)0x7fff001feec3 = t135;
    *(uint8_t*)0x7fff001feec2 = t136;
    *(uint8_t*)0x7fff001feec1 = t137;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t138;
    *(uint8_t*)0x7fff001feee6 = t139;
    *(uint8_t*)0x7fff001feee5 = t140;
    *(uint8_t*)0x7fff001feee4 = t141;
    *(uint8_t*)0x7fff001feee3 = t142;
    *(uint8_t*)0x7fff001feee2 = t143;
    *(uint8_t*)0x7fff001feee1 = t144;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t145;
    *(uint8_t*)0x7fff001feefe = t146;
    *(uint8_t*)0x7fff001feefd = t147;
    *(uint8_t*)0x7fff001feefc = t148;
    *(uint8_t*)0x7fff001feefb = t149;
    *(uint8_t*)0x7fff001feefa = t150;
    *(uint8_t*)0x7fff001feef9 = t151;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t152;
    *(uint8_t*)0x7fff001fef0e = t153;
    *(uint8_t*)0x7fff001fef0d = t154;
    *(uint8_t*)0x7fff001fef0c = t155;
    *(uint8_t*)0x7fff001fef0b = t156;
    *(uint8_t*)0x7fff001fef0a = t157;
    *(uint8_t*)0x7fff001fef09 = t158;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t159;
    *(uint8_t*)0x7fff001fef36 = t160;
    *(uint8_t*)0x7fff001fef35 = t161;
    *(uint8_t*)0x7fff001fef34 = t162;
    *(uint8_t*)0x7fff001fef33 = t163;
    *(uint8_t*)0x7fff001fef32 = t164;
    *(uint8_t*)0x7fff001fef31 = t165;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t166;
    *(uint8_t*)0x7fff001fef66 = t167;
    *(uint8_t*)0x7fff001fef65 = t168;
    *(uint8_t*)0x7fff001fef64 = t169;
    *(uint8_t*)0x7fff001fef63 = t170;
    *(uint8_t*)0x7fff001fef62 = t171;
    *(uint8_t*)0x7fff001fef61 = t172;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t173;
    *(uint8_t*)0x7fff001fef7e = t174;
    *(uint8_t*)0x7fff001fef7d = t175;
    *(uint8_t*)0x7fff001fef7c = t176;
    *(uint8_t*)0x7fff001fef7b = t177;
    *(uint8_t*)0x7fff001fef7a = t178;
    *(uint8_t*)0x7fff001fef79 = t179;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t180;
    *(uint8_t*)0x7fff001fefbe = t181;
    *(uint8_t*)0x7fff001fefbd = t182;
    *(uint8_t*)0x7fff001fefbc = t183;
    *(uint8_t*)0x7fff001fefbb = t184;
    *(uint8_t*)0x7fff001fefba = t185;
    *(uint8_t*)0x7fff001fefb9 = t186;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e2ff1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ebdf77: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ebdf88: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f08e2f: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f08e63: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf2be34716a2e00f7;

    // 0x180f08e69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2822;

    // 0x180f08e7c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf2be34716a2e00f8;

    // 0x180f08e82: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2852;

    // 0x180f08eda: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2949;

    // 0x180f08f24: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x180f08f64: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3026;

    // 0x180f08f91: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3173;

    // 0x180f08fd5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3251;

    // 0x180f08ffd: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x7a878943bb105932;

    // 0x180f09003: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3305;

    // 0x180f09026: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3365;

    // 0x180f09081: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3286;

    // 0x180f0908e: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x180f0909c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3536;

    // 0x180f090d4: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3622;

    // 0x180f091bb: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x24;
    *(uint8_t*)0x7fff001fede6 = 0x76;
    *(uint8_t*)0x7fff001fede5 = 0x22;
    *(uint8_t*)0x7fff001fede4 = 0x7c;
    *(uint8_t*)0x7fff001fede3 = 0x4;
    *(uint8_t*)0x7fff001fede2 = 0x88;
    *(uint8_t*)0x7fff001fede1 = 0x6;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x180f091df: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0xae265180;

    // 0x180f091e9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x9b;
    *(uint8_t*)0x7fff001fed7e = 0x5b;
    *(uint8_t*)0x7fff001fed7d = 0x85;
    *(uint8_t*)0x7fff001fed7c = 0xe1;
    *(uint8_t*)0x7fff001fed7b = 0xfc;
    *(uint8_t*)0x7fff001fed7a = 0x30;
    *(uint8_t*)0x7fff001fed79 = 0x7b;
    *(uint64_t*)0x7fff001fed78 = v3959;

    // 0x180f091f5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t187;
    *(uint8_t*)0x7fff001feda6 = t188;
    *(uint8_t*)0x7fff001feda5 = t189;
    *(uint8_t*)0x7fff001feda4 = t190;
    *(uint8_t*)0x7fff001feda3 = t191;
    *(uint8_t*)0x7fff001feda2 = t192;
    *(uint8_t*)0x7fff001feda1 = t193;
    *(uint64_t*)0x7fff001feda0 = v3972;

    // 0x180f09201: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t194;
    *(uint8_t*)0x7fff001fed1e = t195;
    *(uint8_t*)0x7fff001fed1d = t196;
    *(uint8_t*)0x7fff001fed1c = t197;
    *(uint8_t*)0x7fff001fed1b = t198;
    *(uint8_t*)0x7fff001fed1a = t199;
    *(uint8_t*)0x7fff001fed19 = t200;
    *(uint64_t*)0x7fff001fed18 = v3985;

    // 0x180f0920d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v3998;

    // 0x180f09219: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t201;
    *(uint8_t*)0x7fff001fedc6 = t202;
    *(uint8_t*)0x7fff001fedc5 = t203;
    *(uint8_t*)0x7fff001fedc4 = t204;
    *(uint8_t*)0x7fff001fedc3 = t205;
    *(uint8_t*)0x7fff001fedc2 = t206;
    *(uint8_t*)0x7fff001fedc1 = t207;
    *(uint64_t*)0x7fff001fedc0 = v4011;

    // 0x180f09225: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t208;
    *(uint8_t*)0x7fff001fed16 = t209;
    *(uint8_t*)0x7fff001fed15 = t210;
    *(uint8_t*)0x7fff001fed14 = t211;
    *(uint8_t*)0x7fff001fed13 = t212;
    *(uint8_t*)0x7fff001fed12 = t213;
    *(uint8_t*)0x7fff001fed11 = t214;
    *(uint64_t*)0x7fff001fed10 = v4024;

    // 0x180f0922c: mov eax, dword ptr [r12 + 0xa0]
    *(bytes<0>*)<sym> = t215;

    // 0x180f09234: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t216;
    *(uint8_t*)0x7fff001fedbe = t217;
    *(uint8_t*)0x7fff001fedbd = t218;
    *(uint8_t*)0x7fff001fedbc = t219;
    *(uint8_t*)0x7fff001fedbb = t142;
    *(uint8_t*)0x7fff001fedba = t143;
    *(uint8_t*)0x7fff001fedb9 = t144;
    *(uint64_t*)0x7fff001fedb8 = v4038;

    // 0x180f09240: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t220;
    *(uint8_t*)0x7fff001fedce = t221;
    *(uint8_t*)0x7fff001fedcd = t222;
    *(uint8_t*)0x7fff001fedcc = t223;
    *(uint8_t*)0x7fff001fedcb = t224;
    *(uint8_t*)0x7fff001fedca = t225;
    *(uint8_t*)0x7fff001fedc9 = t226;
    *(uint64_t*)0x7fff001fedc8 = v4051;

    // 0x180f0924c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t227;
    *(uint8_t*)0x7fff001fed0e = t228;
    *(uint8_t*)0x7fff001fed0d = t229;
    *(uint8_t*)0x7fff001fed0c = t230;
    *(uint8_t*)0x7fff001fed0b = t231;
    *(uint8_t*)0x7fff001fed0a = t232;
    *(uint8_t*)0x7fff001fed09 = t233;
    *(uint64_t*)0x7fff001fed08 = v4064;

    // 0x180f0925b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t234;
    *(uint8_t*)0x7fff001fed9e = t235;
    *(uint8_t*)0x7fff001fed9d = t236;
    *(uint8_t*)0x7fff001fed9c = t237;
    *(uint8_t*)0x7fff001fed9b = t238;
    *(uint8_t*)0x7fff001fed9a = t239;
    *(uint8_t*)0x7fff001fed99 = t240;
    *(uint64_t*)0x7fff001fed98 = v4077;

    // 0x180f0926a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v4090;

    // 0x180f09279: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t241;
    *(uint8_t*)0x7fff001fed96 = t242;
    *(uint8_t*)0x7fff001fed95 = t243;
    *(uint8_t*)0x7fff001fed94 = t244;
    *(uint8_t*)0x7fff001fed93 = t245;
    *(uint8_t*)0x7fff001fed92 = t246;
    *(uint8_t*)0x7fff001fed91 = t247;
    *(uint64_t*)0x7fff001fed90 = v4103;

    // 0x180f09288: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t248;
    *(uint8_t*)0x7fff001fedd6 = t249;
    *(uint8_t*)0x7fff001fedd5 = t250;
    *(uint8_t*)0x7fff001fedd4 = t251;
    *(uint8_t*)0x7fff001fedd3 = t252;
    *(uint8_t*)0x7fff001fedd2 = t253;
    *(uint8_t*)0x7fff001fedd1 = t254;
    *(uint64_t*)0x7fff001fedd0 = v4116;

    // 0x180f092e2: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x180f093c9: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4436;

    // 0x180f093d3: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x5;

    // 0x180f093e2: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f093f2: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09421: cmp r11b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x180f09427: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180f094dc: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f094e2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4941;

    // 0x180f09527: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f0952d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5038;

    // 0x180f0956e: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001fecdf = t255;
    *(uint8_t*)0x7fff001fecde = t256;
    *(uint8_t*)0x7fff001fecdd = t257;
    *(uint8_t*)0x7fff001fecdc = t258;
    *(uint8_t*)0x7fff001fecdb = t259;
    *(uint8_t*)0x7fff001fecda = t260;
    *(uint8_t*)0x7fff001fecd9 = t261;
    *(uint64_t*)0x7fff001fecd8 = v5097;

    // 0x180f09575: mov dword ptr [rbp - 0x68], r10d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x180f09592: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09599: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5166;

    // 0x180f095a6: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x180f095e3: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001fecdf = t262;
    *(uint8_t*)0x7fff001fecde = t263;
    *(uint8_t*)0x7fff001fecdd = t264;
    *(uint8_t*)0x7fff001fecdc = t265;
    *(uint8_t*)0x7fff001fecdb = t266;
    *(uint8_t*)0x7fff001fecda = t267;
    *(uint8_t*)0x7fff001fecd9 = t268;
    *(uint64_t*)0x7fff001fecd8 = v5234;

    // 0x180f0962d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xec;
    *(uint8_t*)0x7fff001fed2e = 0x4f;
    *(uint8_t*)0x7fff001fed2d = 0xb4;
    *(uint8_t*)0x7fff001fed2c = 0x97;
    *(uint8_t*)0x7fff001fed2b = 0x66;
    *(uint8_t*)0x7fff001fed2a = 0xb6;
    *(uint8_t*)0x7fff001fed29 = 0xae;
    *(uint64_t*)0x7fff001fed28 = v5318;

    // 0x180f09670: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x15;
    *(uint8_t*)0x7fff001fedd6 = 0xe6;
    *(uint8_t*)0x7fff001fedd5 = 0x85;
    *(uint8_t*)0x7fff001fedd4 = 0x15;
    *(uint8_t*)0x7fff001fedd3 = 0x65;
    *(uint8_t*)0x7fff001fedd2 = 0x71;
    *(uint8_t*)0x7fff001fedd1 = 0xa6;
    *(uint64_t*)0x7fff001fedd0 = v5398;

    // 0x180f0967a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5418;

    // 0x180f096cc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x25;
    *(uint8_t*)0x7fff001fed36 = 0x62;
    *(uint8_t*)0x7fff001fed35 = 0x44;
    *(uint8_t*)0x7fff001fed34 = 0xe;
    *(uint8_t*)0x7fff001fed33 = 0x96;
    *(uint8_t*)0x7fff001fed32 = 0x3d;
    *(uint8_t*)0x7fff001fed31 = 0x26;
    *(uint64_t*)0x7fff001fed30 = v5525;

    // 0x180f09713: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5598;

    // 0x180f09721: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x97;
    *(uint8_t*)0x7fff001fed26 = 0x46;
    *(uint8_t*)0x7fff001fed25 = 0xb7;
    *(uint8_t*)0x7fff001fed24 = 0xd8;
    *(uint8_t*)0x7fff001fed23 = 0x69;
    *(uint8_t*)0x7fff001fed22 = 0xa6;
    *(uint8_t*)0x7fff001fed21 = 0x9a;
    *(uint64_t*)0x7fff001fed20 = v5627;

    // 0x180f09768: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x9c;
    *(uint8_t*)0x7fff001fed3e = 0x68;
    *(uint8_t*)0x7fff001fed3d = 0xe7;
    *(uint8_t*)0x7fff001fed3c = 0xa3;
    *(uint8_t*)0x7fff001fed3b = 0x4d;
    *(uint8_t*)0x7fff001fed3a = 0x1;
    *(uint8_t*)0x7fff001fed39 = 0xd5;
    *(uint64_t*)0x7fff001fed38 = v5726;

    // 0x180f0977a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5748;

    // 0x180f09838: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xd9;
    *(uint8_t*)0x7fff001fed4e = 0x7;
    *(uint8_t*)0x7fff001fed4d = 0x14;
    *(uint8_t*)0x7fff001fed4c = 0x84;
    *(uint8_t*)0x7fff001fed4b = 0x34;
    *(uint8_t*)0x7fff001fed4a = 0xa8;
    *(uint8_t*)0x7fff001fed49 = 0x9f;
    *(uint64_t*)0x7fff001fed48 = v5961;

    // 0x180f09856: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x41;
    *(uint8_t*)0x7fff001fed46 = 0x75;
    *(uint8_t*)0x7fff001fed45 = 0x49;
    *(uint8_t*)0x7fff001fed44 = 0x57;
    *(uint8_t*)0x7fff001fed43 = 0x7;
    *(uint8_t*)0x7fff001fed42 = 0xd;
    *(uint8_t*)0x7fff001fed41 = 0x99;
    *(uint64_t*)0x7fff001fed40 = v6001;

    // 0x180f09864: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6021;

    // 0x180f098ac: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fecdb = 0xae;
    *(uint8_t*)0x7fff001fecda = 0x26;
    *(uint8_t*)0x7fff001fecd9 = 0x51;
    *(uint32_t*)0x7fff001fecd8 = 0xae265180;

    // 0x180f098cc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x3f;
    *(uint8_t*)0x7fff001fed56 = 0xe4;
    *(uint8_t*)0x7fff001fed55 = 0x39;
    *(uint8_t*)0x7fff001fed54 = 0x3b;
    *(uint8_t*)0x7fff001fed53 = 0x15;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0x75;
    *(uint64_t*)0x7fff001fed50 = v6136;

    // 0x180f098e4: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6160;

    // 0x180f09917: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x37;
    *(uint8_t*)0x7fff001fedde = 0x9f;
    *(uint8_t*)0x7fff001feddd = 0xe1;
    *(uint8_t*)0x7fff001feddc = 0x54;
    *(uint8_t*)0x7fff001feddb = 0xee;
    *(uint8_t*)0x7fff001fedda = 0xc9;
    *(uint8_t*)0x7fff001fedd9 = 0xbe;
    *(uint64_t*)0x7fff001fedd8 = v6231;

    // 0x180f09924: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6039;

    // 0x180f09ad4: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x5c;
    *(uint8_t*)0x7fff001fedfe = 0xfa;
    *(uint8_t*)0x7fff001fedfd = 0x30;
    *(uint8_t*)0x7fff001fedfc = 0x44;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0x49;
    *(uint8_t*)0x7fff001fedf9 = 0x7f;
    *(uint64_t*)0x7fff001fedf8 = v6777;

    // 0x180f09b2b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6859;

    // 0x180f09b82: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6974;

    // 0x180f09bbc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09c19: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7200;

    // 0x180f09c41: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t269;
    *(uint8_t*)0x7fff001fedbe = t270;
    *(uint8_t*)0x7fff001fedbd = t271;
    *(uint8_t*)0x7fff001fedbc = t272;
    *(uint8_t*)0x7fff001fedbb = t273;
    *(uint8_t*)0x7fff001fedba = t274;
    *(uint8_t*)0x7fff001fedb9 = t275;
    *(uint64_t*)0x7fff001fedb8 = v7272;

    // 0x180f09dc0: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7457;

    // 0x180f09e89: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x5c;
    *(uint8_t*)0x7fff001fee46 = 0xfa;
    *(uint8_t*)0x7fff001fee45 = 0x30;
    *(uint8_t*)0x7fff001fee44 = 0x44;
    *(uint8_t*)0x7fff001fee43 = 0xff;
    *(uint8_t*)0x7fff001fee42 = 0x49;
    *(uint8_t*)0x7fff001fee41 = 0x7f;
    *(uint64_t*)0x7fff001fee40 = v7971;

    // 0x180f09e8d: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t276;
    *(uint8_t*)0x7fff001fee7e = t277;
    *(uint8_t*)0x7fff001fee7d = t278;
    *(uint8_t*)0x7fff001fee7c = t279;
    *(uint8_t*)0x7fff001fee7b = t280;
    *(uint8_t*)0x7fff001fee7a = t281;
    *(uint8_t*)0x7fff001fee79 = t282;
    *(uint64_t*)0x7fff001fee78 = v7004;

    // 0x180f09e92: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t283;
    *(uint8_t*)0x7fff001feebe = t284;
    *(uint8_t*)0x7fff001feebd = t285;
    *(uint8_t*)0x7fff001feebc = t286;
    *(uint8_t*)0x7fff001feebb = t287;
    *(uint8_t*)0x7fff001feeba = t288;
    *(uint8_t*)0x7fff001feeb9 = t289;
    *(uint64_t*)0x7fff001feeb8 = v7260;

    // 0x180f09e97: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t290;
    *(uint8_t*)0x7fff001feec6 = t291;
    *(uint8_t*)0x7fff001feec5 = t292;
    *(uint8_t*)0x7fff001feec4 = t293;
    *(uint8_t*)0x7fff001feec3 = t294;
    *(uint8_t*)0x7fff001feec2 = t295;
    *(uint8_t*)0x7fff001feec1 = t296;
    *(uint64_t*)0x7fff001feec0 = v7459;

    // 0x180f09e9f: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t297;
    *(uint8_t*)0x7fff001fef0e = t298;
    *(uint8_t*)0x7fff001fef0d = t299;
    *(uint8_t*)0x7fff001fef0c = t300;
    *(uint8_t*)0x7fff001fef0b = t301;
    *(uint8_t*)0x7fff001fef0a = t302;
    *(uint8_t*)0x7fff001fef09 = t303;
    *(uint64_t*)0x7fff001fef08 = v7559;

    // 0x180f09ea7: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t304;
    *(uint8_t*)0x7fff001fef36 = t305;
    *(uint8_t*)0x7fff001fef35 = t306;
    *(uint8_t*)0x7fff001fef34 = t307;
    *(uint8_t*)0x7fff001fef33 = t308;
    *(uint8_t*)0x7fff001fef32 = t309;
    *(uint8_t*)0x7fff001fef31 = t310;
    *(uint64_t*)0x7fff001fef30 = v7787;

    // 0x180f09eaf: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7881;

    // 0x180f09ee4: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t311;
    *(uint8_t*)0x7fff001fef66 = t312;
    *(uint8_t*)0x7fff001fef65 = t313;
    *(uint8_t*)0x7fff001fef64 = t314;
    *(uint8_t*)0x7fff001fef63 = t315;
    *(uint8_t*)0x7fff001fef62 = t316;
    *(uint8_t*)0x7fff001fef61 = t317;
    *(uint64_t*)0x7fff001fef60 = v8113;

    // 0x180f09f0c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8159;

    // 0x180f09f76: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8268;

    // 0x180400ada: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa;
    *(uint64_t*)0x7fff001fee38 = 0x180400adf;

    // 0x180400ae7: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa;
    *(uint64_t*)0x7fff001feff8 = 0x180400aec;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t318;
    *(uint8_t*)0x7fff001feff6 = t319;
    *(uint8_t*)0x7fff001feff5 = t320;
    *(uint8_t*)0x7fff001feff4 = t321;
    *(uint8_t*)0x7fff001feff3 = t322;
    *(uint8_t*)0x7fff001feff2 = t323;
    *(uint8_t*)0x7fff001feff1 = t324;
    *(uint64_t*)0x7fff001feff0 = v8525;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t325;
    *(uint8_t*)0x7fff001fefee = t326;
    *(uint8_t*)0x7fff001fefed = t327;
    *(uint8_t*)0x7fff001fefec = t328;
    *(uint8_t*)0x7fff001fefeb = t329;
    *(uint8_t*)0x7fff001fefea = t330;
    *(uint8_t*)0x7fff001fefe9 = t331;
    *(uint64_t*)0x7fff001fefe8 = v8529;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t332;
    *(uint8_t*)0x7fff001fefe6 = t333;
    *(uint8_t*)0x7fff001fefe5 = t334;
    *(uint8_t*)0x7fff001fefe4 = t335;
    *(uint8_t*)0x7fff001fefe3 = t336;
    *(uint8_t*)0x7fff001fefe2 = t337;
    *(uint8_t*)0x7fff001fefe1 = t338;
    *(uint64_t*)0x7fff001fefe0 = v8549;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8539;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t339;
    *(uint8_t*)0x7fff001fefd6 = t340;
    *(uint8_t*)0x7fff001fefd5 = t341;
    *(uint8_t*)0x7fff001fefd4 = t342;
    *(uint8_t*)0x7fff001fefd3 = t343;
    *(uint8_t*)0x7fff001fefd2 = t344;
    *(uint8_t*)0x7fff001fefd1 = t345;
    *(uint64_t*)0x7fff001fefd0 = v8545;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t346;
    *(uint8_t*)0x7fff001fefce = t347;
    *(uint8_t*)0x7fff001fefcd = t348;
    *(uint8_t*)0x7fff001fefcc = t349;
    *(uint8_t*)0x7fff001fefcb = t350;
    *(uint8_t*)0x7fff001fefca = t351;
    *(uint8_t*)0x7fff001fefc9 = t352;
    *(uint64_t*)0x7fff001fefc8 = v8503;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t353;
    *(uint8_t*)0x7fff001fefc6 = t354;
    *(uint8_t*)0x7fff001fefc5 = t355;
    *(uint8_t*)0x7fff001fefc4 = t356;
    *(uint8_t*)0x7fff001fefc3 = t357;
    *(uint8_t*)0x7fff001fefc2 = t358;
    *(uint8_t*)0x7fff001fefc1 = t359;
    *(uint64_t*)0x7fff001fefc0 = v8559;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t360;
    *(uint8_t*)0x7fff001fefbe = t361;
    *(uint8_t*)0x7fff001fefbd = t362;
    *(uint8_t*)0x7fff001fefbc = t363;
    *(uint8_t*)0x7fff001fefbb = t364;
    *(uint8_t*)0x7fff001fefba = t365;
    *(uint8_t*)0x7fff001fefb9 = t366;
    *(uint64_t*)0x7fff001fefb8 = v8537;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v8687;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t367;
    *(uint8_t*)0x7fff001fef9e = t368;
    *(uint8_t*)0x7fff001fef9d = t369;
    *(uint8_t*)0x7fff001fef9c = t370;
    *(uint8_t*)0x7fff001fef9b = t371;
    *(uint8_t*)0x7fff001fef9a = t372;
    *(uint8_t*)0x7fff001fef99 = t373;
    *(uint64_t*)0x7fff001fef98 = v8687;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xd019f262c5cd8a6d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t374;
    *(uint8_t*)0xd019f262c5cd8a6d = t374;

    // 0xd019f262c5cd8a6f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t375;
    *(uint8_t*)0xd019f262c5cd8a6d = t375;

    // 0xd019f262c5cd8a71: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t376;
    *(uint8_t*)0xd019f262c5cd8a6d = t376;

    // 0xd019f262c5cd8a73: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t377;
    *(uint8_t*)0xd019f262c5cd8a6d = t377;

    // 0xd019f262c5cd8a75: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t378;
    *(uint8_t*)0xd019f262c5cd8a6d = t378;

    // 0xd019f262c5cd8a77: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t379;
    *(uint8_t*)0xd019f262c5cd8a6d = t379;

    // 0xd019f262c5cd8a79: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t380;
    *(uint8_t*)0xd019f262c5cd8a6d = t380;

    // 0xd019f262c5cd8a7b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t381;
    *(uint8_t*)0xd019f262c5cd8a6d = t381;

    // 0xd019f262c5cd8a7d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t382;
    *(uint8_t*)0xd019f262c5cd8a6d = t382;

    // 0xd019f262c5cd8a7f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t383;
    *(uint8_t*)0xd019f262c5cd8a6d = t383;

    // 0xd019f262c5cd8a81: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t384;
    *(uint8_t*)0xd019f262c5cd8a6d = t384;

    // 0xd019f262c5cd8a83: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t385;
    *(uint8_t*)0xd019f262c5cd8a6d = t385;

    // 0xd019f262c5cd8a85: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t386;
    *(uint8_t*)0xd019f262c5cd8a6d = t386;

    // 0xd019f262c5cd8a87: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t387;
    *(uint8_t*)0xd019f262c5cd8a6d = t387;

    // 0xd019f262c5cd8a89: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t388;
    *(uint8_t*)0xd019f262c5cd8a6d = t388;

    // 0xd019f262c5cd8a8b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t389;
    *(uint8_t*)0xd019f262c5cd8a6d = t389;

    // 0xd019f262c5cd8a8d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t390;
    *(uint8_t*)0xd019f262c5cd8a6d = t390;

    // 0xd019f262c5cd8a8f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t391;
    *(uint8_t*)0xd019f262c5cd8a6d = t391;

    // 0xd019f262c5cd8a91: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t392;
    *(uint8_t*)0xd019f262c5cd8a6d = t392;

    // 0xd019f262c5cd8a93: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t393;
    *(uint8_t*)0xd019f262c5cd8a6d = t393;

    // 0xd019f262c5cd8a95: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t394;
    *(uint8_t*)0xd019f262c5cd8a6d = t394;

    // 0xd019f262c5cd8a97: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t395;
    *(uint8_t*)0xd019f262c5cd8a6d = t395;

    // 0xd019f262c5cd8a99: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t396;
    *(uint8_t*)0xd019f262c5cd8a6d = t396;

    // 0xd019f262c5cd8a9b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t397;
    *(uint8_t*)0xd019f262c5cd8a6d = t397;

    // 0xd019f262c5cd8a9d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t398;
    *(uint8_t*)0xd019f262c5cd8a6d = t398;

    // 0xd019f262c5cd8a9f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t399;
    *(uint8_t*)0xd019f262c5cd8a6d = t399;

    // 0xd019f262c5cd8aa1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t400;
    *(uint8_t*)0xd019f262c5cd8a6d = t400;

    // 0xd019f262c5cd8aa3: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t401;
    *(uint8_t*)0xd019f262c5cd8a6d = t401;

    // 0xd019f262c5cd8aa5: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t402;
    *(uint8_t*)0xd019f262c5cd8a6d = t402;

    // 0xd019f262c5cd8aa7: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t403;
    *(uint8_t*)0xd019f262c5cd8a6d = t403;

    // 0xd019f262c5cd8aa9: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t404;
    *(uint8_t*)0xd019f262c5cd8a6d = t404;

    // 0xd019f262c5cd8aab: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t405;
    *(uint8_t*)0xd019f262c5cd8a6d = t405;

    // 0xd019f262c5cd8aad: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t406;
    *(uint8_t*)0xd019f262c5cd8a6d = t406;

    // 0xd019f262c5cd8aaf: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t407;
    *(uint8_t*)0xd019f262c5cd8a6d = t407;

    // 0xd019f262c5cd8ab1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t408;
    *(uint8_t*)0xd019f262c5cd8a6d = t408;

    // 0xd019f262c5cd8ab3: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t409;
    *(uint8_t*)0xd019f262c5cd8a6d = t409;

    // 0xd019f262c5cd8ab5: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t410;
    *(uint8_t*)0xd019f262c5cd8a6d = t410;

    // 0xd019f262c5cd8ab7: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t411;
    *(uint8_t*)0xd019f262c5cd8a6d = t411;

    // 0xd019f262c5cd8ab9: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t412;
    *(uint8_t*)0xd019f262c5cd8a6d = t412;

    // 0xd019f262c5cd8abb: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t413;
    *(uint8_t*)0xd019f262c5cd8a6d = t413;

    // 0xd019f262c5cd8abd: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t414;
    *(uint8_t*)0xd019f262c5cd8a6d = t414;

    // 0xd019f262c5cd8abf: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t415;
    *(uint8_t*)0xd019f262c5cd8a6d = t415;

    // 0xd019f262c5cd8ac1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t416;
    *(uint8_t*)0xd019f262c5cd8a6d = t416;
```
