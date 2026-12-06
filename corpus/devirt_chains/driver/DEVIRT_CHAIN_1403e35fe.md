# Devirtualized pseudocode — chain driver_1403e35fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e35fe` |
| seed | `0x1d3f2c534ca4b4fb` |
| insns_emulated | `3821` |
| expected_insns | `2674` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x779758cc4092065c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1158 |
| raw mem_writes | 6521 |
| stmts after lifting | 2767 |
| constant-only writes before fold | 1758 |
| constant-only writes after fold  | 1758 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 1047 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x17d8eb8c657ae85a
   rcx = 0x9978fa468eaf3f2f
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x779758cc4092065e
```

## CSE common sub-expressions

```
    t1 = (v3300 - v3283)
    t2 = (v3302 + v3293)
    t3 = (v3326 + v3318)
    t4 = (v6378 * v3510)
    t5 = (v6386 ^ v6384)
    t6 = (v6388 * v6384)
    t7 = (v6399 >> 0x3c)
    t8 = (v6408 >> 0x20)
    t9 = (v6410 >> (zext<64>(extract<7:0>(v6401)) & 0x3f))
   t10 = (v6417 ^ v6395)
   t11 = (v6434 * v6384)
   t12 = (v6447 ^ v6445)
   t13 = (v6449 * v6445)
   t14 = (v6460 >> 0x3c)
   t15 = (v6469 >> 0x20)
   t16 = (v6471 >> (zext<64>(extract<7:0>(v6462)) & 0x3f))
   t17 = (v6478 ^ v6456)
   t18 = (v6485 * v6445)
   t19 = (v6441 ^ v6492)
   t20 = (v6505 ^ v6503)
   t21 = (v6507 * v6503)
   t22 = (v6518 >> 0x3c)
   t23 = (v6527 >> 0x20)
   t24 = (v6529 >> (zext<64>(extract<7:0>(v6520)) & 0x3f))
   t25 = (v6543 ^ v6496)
   t26 = (v6536 ^ v6514)
   t27 = (v6552 * v6503)
   t28 = (v6559 ^ v6492)
   t29 = (v6570 ^ v6563)
   t30 = (v6572 | v6545)
   t31 = concat(extract<63:8>(v6609), ((v6614 == 1) ? 0x1 : 0x0))
   t32 = (v6620 ^ v6618)
   t33 = (v6633 * v6618)
   t34 = (v6644 >> 0x3c)
   t35 = (v6653 >> 0x20)
   t36 = (v6655 >> (zext<64>(extract<7:0>(v6646)) & 0x3f))
   t37 = concat(extract<63:8>(v6609), 0x0)
   t38 = (v6662 ^ v6640)
   t39 = (v6693 * v6618)
   t40 = (v6700 ^ v6492)
   t41 = concat(0x0, ((v6719 == 1) ? 0x1 : 0x0))
   t42 = (v6380 ^ v6764)
   t43 = (v6766 * v6764)
   t44 = (v6777 >> 0x3c)
   t45 = (v6786 >> 0x20)
   t46 = (v6788 >> (zext<64>(extract<7:0>(v6779)) & 0x3f))
   t47 = (v6795 ^ v6773)
   t48 = (v6802 * v6764)
   t49 = (v6809 ^ v6492)
   t50 = (v6831 - v5879)
   t51 = (v6873 + v6865)
   t52 = (v6937 & v6933)
   t53 = (v6954 * v6946)
   t54 = (v6971 * v6946)
   t55 = (v6981 & v6977)
   t56 = (v6983 + v6983)
   t57 = (v6977 + v6979)
   t58 = (v6998 - v6990)
   t59 = (v7018 & v7016)
   t60 = (v7006 & v7016)
   t61 = (v7008 & v7016)
   t62 = (v7043 + v7041)
   t63 = (v6973 + v6935)
   t64 = (v7097 >> 0x2a)
   t65 = (v6979 >> 0x29)
   t66 = zext<?>(v7113)
   t67 = concat(0x0, (((~(v7130) & ~(v7134)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v7138)
   t69 = zext<?>(v7154)
   t70 = zext<?>(v7163)
   t71 = zext<?>(v7172)
   t72 = (v7173 << 0x2a)
   t73 = (v7181 | v7034)
   t74 = (v7219 + v7188)
   t75 = (v7091 - v7257)
   t76 = (v7043 + v7053)
   t77 = (v7389 - v7349)
   t78 = (v7767 * v7769)
   t79 = (v7775 * v7769)
   t80 = (v7763 + v7769)
   t81 = (v7763 - v7783)
   t82 = (v7771 + v7787)
   t83 = (v7777 + v7787)
   t84 = (v8058 + v8050)
   t85 = (v8295 * v3380)
   t86 = (v8297 + v7219)
   t87 = (v8301 - v8319)
   t88 = (v8311 + v8319)
   t89 = (v7783 + v8401)
   t90 = (v8440 * v8442)
   t91 = (v8693 * v8695)
   t92 = (v8749 - v8741)
   t93 = (v8771 * v8745)
   t94 = (v8785 - v8765)
   t95 = (v8793 + v8765)
   t96 = (v8833 + v8825)
   t97 = (v8866 + v6380)
   t98 = (v8868 - v8876)
   t99 = (v9279 * v9277)
  t100 = (v9285 >> 0x20)
  t101 = (v9294 >> 0x3c)
  t102 = (v9287 >> (zext<64>(extract<7:0>(v9296)) & 0x3f))
  t103 = (v9303 ^ v9281)
  t104 = (v9310 * v9277)
  t105 = (v9317 ^ v9275)
  t106 = (v9328 * v9321)
  t107 = (v9334 ^ v9275)
  t108 = (v9336 ^ v9330)
  t109 = (v9350 * v9321)
  t110 = (v9356 ^ v9352)
  t111 = (v9365 * v9321)
  t112 = (v9371 - v9367)
  t113 = extract<63:56>(v2048)
  t114 = extract<55:48>(v2048)
  t115 = extract<47:40>(v2048)
  t116 = extract<39:32>(v2048)
  t117 = extract<31:24>(v2048)
  t118 = extract<23:16>(v2048)
  t119 = extract<15:8>(v2048)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2054)
  t128 = extract<55:48>(v2054)
  t129 = extract<47:40>(v2054)
  t130 = extract<39:32>(v2054)
  t131 = extract<31:24>(v2054)
  t132 = extract<23:16>(v2054)
  t133 = extract<15:8>(v2054)
  t134 = extract<63:56>(v2058)
  t135 = extract<55:48>(v2058)
  t136 = extract<47:40>(v2058)
  t137 = extract<39:32>(v2058)
  t138 = extract<31:24>(v2058)
  t139 = extract<23:16>(v2058)
  t140 = extract<15:8>(v2058)
  t141 = extract<63:56>(v2056)
  t142 = extract<55:48>(v2056)
  t143 = extract<47:40>(v2056)
  t144 = extract<39:32>(v2056)
  t145 = extract<31:24>(v2056)
  t146 = extract<23:16>(v2056)
  t147 = extract<15:8>(v2056)
  t148 = extract<63:56>(v2051)
  t149 = extract<55:48>(v2051)
  t150 = extract<47:40>(v2051)
  t151 = extract<39:32>(v2051)
  t152 = extract<31:24>(v2051)
  t153 = extract<23:16>(v2051)
  t154 = extract<15:8>(v2051)
  t155 = extract<63:56>(v2053)
  t156 = extract<55:48>(v2053)
  t157 = extract<47:40>(v2053)
  t158 = extract<39:32>(v2053)
  t159 = extract<31:24>(v2053)
  t160 = extract<23:16>(v2053)
  t161 = extract<15:8>(v2053)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2057)
  t170 = extract<55:48>(v2057)
  t171 = extract<47:40>(v2057)
  t172 = extract<39:32>(v2057)
  t173 = extract<31:24>(v2057)
  t174 = extract<23:16>(v2057)
  t175 = extract<15:8>(v2057)
  t176 = extract<63:56>(v2403)
  t177 = extract<55:48>(v2403)
  t178 = extract<47:40>(v2403)
  t179 = extract<39:32>(v2403)
  t180 = extract<31:24>(v2403)
  t181 = extract<23:16>(v2403)
  t182 = extract<15:8>(v2403)
  t183 = extract<63:56>(v2059)
  t184 = extract<55:48>(v2059)
  t185 = extract<47:40>(v2059)
  t186 = extract<39:32>(v2059)
  t187 = extract<31:24>(v2059)
  t188 = extract<23:16>(v2059)
  t189 = extract<15:8>(v2059)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v3380)
  t198 = extract<55:48>(v3380)
  t199 = extract<47:40>(v3380)
  t200 = extract<39:32>(v3380)
  t201 = extract<31:24>(v3380)
  t202 = extract<23:16>(v3380)
  t203 = extract<15:8>(v3380)
  t204 = extract<63:56>(v3393)
  t205 = extract<55:48>(v3393)
  t206 = extract<47:40>(v3393)
  t207 = extract<39:32>(v3393)
  t208 = extract<31:24>(v3393)
  t209 = extract<23:16>(v3393)
  t210 = extract<15:8>(v3393)
  t211 = extract<63:56>(v3406)
  t212 = extract<55:48>(v3406)
  t213 = extract<47:40>(v3406)
  t214 = extract<39:32>(v3406)
  t215 = extract<31:24>(v3406)
  t216 = extract<23:16>(v3406)
  t217 = extract<15:8>(v3406)
  t218 = extract<63:56>(v3432)
  t219 = extract<55:48>(v3432)
  t220 = extract<47:40>(v3432)
  t221 = extract<39:32>(v3432)
  t222 = extract<31:24>(v3432)
  t223 = extract<23:16>(v3432)
  t224 = extract<15:8>(v3432)
  t225 = extract<63:56>(v3445)
  t226 = extract<55:48>(v3445)
  t227 = extract<47:40>(v3445)
  t228 = extract<39:32>(v3445)
  t229 = extract<31:24>(v3445)
  t230 = extract<23:16>(v3445)
  t231 = extract<15:8>(v3445)
  t232 = extract<63:56>(v3471)
  t233 = extract<55:48>(v3471)
  t234 = extract<47:40>(v3471)
  t235 = extract<39:32>(v3471)
  t236 = extract<31:24>(v3471)
  t237 = extract<23:16>(v3471)
  t238 = extract<15:8>(v3471)
  t239 = extract<63:56>(v3497)
  t240 = extract<55:48>(v3497)
  t241 = extract<47:40>(v3497)
  t242 = extract<39:32>(v3497)
  t243 = extract<31:24>(v3497)
  t244 = extract<23:16>(v3497)
  t245 = extract<15:8>(v3497)
  t246 = extract<63:56>(v3510)
  t247 = extract<55:48>(v3510)
  t248 = extract<47:40>(v3510)
  t249 = extract<39:32>(v3510)
  t250 = extract<31:24>(v3510)
  t251 = extract<23:16>(v3510)
  t252 = extract<15:8>(v3510)
  t253 = extract<63:56>(v6380)
  t254 = extract<55:48>(v6380)
  t255 = extract<47:40>(v6380)
  t256 = extract<39:32>(v6380)
  t257 = extract<31:24>(v6380)
  t258 = extract<23:16>(v6380)
  t259 = extract<15:8>(v6380)
  t260 = (v6704 - v6711)
  t261 = extract<63:56>(v6813)
  t262 = extract<55:48>(v6813)
  t263 = extract<47:40>(v6813)
  t264 = extract<39:32>(v6813)
  t265 = extract<31:24>(v6813)
  t266 = extract<23:16>(v6813)
  t267 = extract<15:8>(v6813)
  t268 = extract<63:56>(v6956)
  t269 = extract<55:48>(v6956)
  t270 = extract<47:40>(v6956)
  t271 = extract<39:32>(v6956)
  t272 = extract<31:24>(v6956)
  t273 = extract<23:16>(v6956)
  t274 = extract<15:8>(v6956)
  t275 = (extract<31:0>(v7106) & 0x269708)
  t276 = (v7034 - v7027)
  t277 = (extract<31:0>(v7136) | v7113)
  t278 = (v7027 - v7020)
  t279 = (extract<31:0>(v7099) + zext<?>(v7148))
  t280 = (v7154 - v7138)
  t281 = (v7163 + 0x134b84)
  t282 = extract<63:56>(v7188)
  t283 = extract<55:48>(v7188)
  t284 = extract<47:40>(v7188)
  t285 = extract<39:32>(v7188)
  t286 = extract<31:24>(v7188)
  t287 = extract<23:16>(v7188)
  t288 = extract<15:8>(v7188)
  t289 = extract<63:56>(v7219)
  t290 = extract<55:48>(v7219)
  t291 = extract<47:40>(v7219)
  t292 = extract<39:32>(v7219)
  t293 = extract<31:24>(v7219)
  t294 = extract<23:16>(v7219)
  t295 = extract<15:8>(v7219)
  t296 = extract<63:56>(v7242)
  t297 = extract<55:48>(v7242)
  t298 = extract<47:40>(v7242)
  t299 = extract<39:32>(v7242)
  t300 = extract<31:24>(v7242)
  t301 = extract<23:16>(v7242)
  t302 = extract<15:8>(v7242)
  t303 = extract<63:56>(v7265)
  t304 = extract<55:48>(v7265)
  t305 = extract<47:40>(v7265)
  t306 = extract<39:32>(v7265)
  t307 = extract<31:24>(v7265)
  t308 = extract<23:16>(v7265)
  t309 = extract<15:8>(v7265)
  t310 = extract<63:56>(v7795)
  t311 = extract<55:48>(v7795)
  t312 = extract<47:40>(v7795)
  t313 = extract<39:32>(v7795)
  t314 = extract<31:24>(v7795)
  t315 = extract<23:16>(v7795)
  t316 = extract<15:8>(v7795)
  t317 = extract<63:56>(v8371)
  t318 = extract<55:48>(v8371)
  t319 = extract<47:40>(v8371)
  t320 = extract<39:32>(v8371)
  t321 = extract<31:24>(v8371)
  t322 = extract<23:16>(v8371)
  t323 = extract<15:8>(v8371)
  t324 = extract<63:56>(v8421)
  t325 = extract<55:48>(v8421)
  t326 = extract<47:40>(v8421)
  t327 = extract<39:32>(v8421)
  t328 = extract<31:24>(v8421)
  t329 = extract<23:16>(v8421)
  t330 = extract<15:8>(v8421)
  t331 = extract<63:56>(v8452)
  t332 = extract<55:48>(v8452)
  t333 = extract<47:40>(v8452)
  t334 = extract<39:32>(v8452)
  t335 = extract<31:24>(v8452)
  t336 = extract<23:16>(v8452)
  t337 = extract<15:8>(v8452)
  t338 = extract<63:56>(v8548)
  t339 = extract<55:48>(v8548)
  t340 = extract<47:40>(v8548)
  t341 = extract<39:32>(v8548)
  t342 = extract<31:24>(v8548)
  t343 = extract<23:16>(v8548)
  t344 = extract<15:8>(v8548)
  t345 = extract<63:56>(v8629)
  t346 = extract<55:48>(v8629)
  t347 = extract<47:40>(v8629)
  t348 = extract<39:32>(v8629)
  t349 = extract<31:24>(v8629)
  t350 = extract<23:16>(v8629)
  t351 = extract<15:8>(v8629)
  t352 = extract<63:56>(v8847)
  t353 = extract<55:48>(v8847)
  t354 = extract<47:40>(v8847)
  t355 = extract<39:32>(v8847)
  t356 = extract<31:24>(v8847)
  t357 = extract<23:16>(v8847)
  t358 = extract<15:8>(v8847)
  t359 = extract<63:56>(v9171)
  t360 = extract<55:48>(v9171)
  t361 = extract<47:40>(v9171)
  t362 = extract<39:32>(v9171)
  t363 = extract<31:24>(v9171)
  t364 = extract<23:16>(v9171)
  t365 = extract<15:8>(v9171)
  t366 = extract<63:56>(v9203)
  t367 = extract<55:48>(v9203)
  t368 = extract<47:40>(v9203)
  t369 = extract<39:32>(v9203)
  t370 = extract<31:24>(v9203)
  t371 = extract<23:16>(v9203)
  t372 = extract<15:8>(v9203)
  t373 = extract<63:56>(v9201)
  t374 = extract<55:48>(v9201)
  t375 = extract<47:40>(v9201)
  t376 = extract<39:32>(v9201)
  t377 = extract<31:24>(v9201)
  t378 = extract<23:16>(v9201)
  t379 = extract<15:8>(v9201)
  t380 = extract<7:0>(v9367)
  t381 = (0x2 * extract<7:0>(v9367))
  t382 = (0x3 * extract<7:0>(v9367))
  t383 = (0x4 * extract<7:0>(v9367))
  t384 = (0x5 * extract<7:0>(v9367))
  t385 = (0x6 * extract<7:0>(v9367))
  t386 = (0x7 * extract<7:0>(v9367))
  t387 = (0x8 * extract<7:0>(v9367))
  t388 = (0x9 * extract<7:0>(v9367))
  t389 = (0xa * extract<7:0>(v9367))
  t390 = (0xb * extract<7:0>(v9367))
  t391 = (0xc * extract<7:0>(v9367))
  t392 = (0xd * extract<7:0>(v9367))
  t393 = (0xe * extract<7:0>(v9367))
  t394 = (0xf * extract<7:0>(v9367))
  t395 = (0x10 * extract<7:0>(v9367))
  t396 = (0x11 * extract<7:0>(v9367))
  t397 = (0x12 * extract<7:0>(v9367))
  t398 = (0x13 * extract<7:0>(v9367))
  t399 = (0x14 * extract<7:0>(v9367))
  t400 = (0x15 * extract<7:0>(v9367))
  t401 = (0x16 * extract<7:0>(v9367))
  t402 = (0x17 * extract<7:0>(v9367))
  t403 = (0x18 * extract<7:0>(v9367))
  t404 = (0x19 * extract<7:0>(v9367))
  t405 = (0x1a * extract<7:0>(v9367))
  t406 = (0x1b * extract<7:0>(v9367))
  t407 = (0x1c * extract<7:0>(v9367))
  t408 = (0x1d * extract<7:0>(v9367))
  t409 = (0x1e * extract<7:0>(v9367))
  t410 = (0x1f * extract<7:0>(v9367))
  t411 = (0x20 * extract<7:0>(v9367))
  t412 = (0x21 * extract<7:0>(v9367))
  t413 = (0x22 * extract<7:0>(v9367))
  t414 = (0x23 * extract<7:0>(v9367))
  t415 = (0x24 * extract<7:0>(v9367))
  t416 = (0x25 * extract<7:0>(v9367))
  t417 = (0x26 * extract<7:0>(v9367))
  t418 = (0x27 * extract<7:0>(v9367))
  t419 = (0x28 * extract<7:0>(v9367))
  t420 = (0x29 * extract<7:0>(v9367))
  t421 = (0x2a * extract<7:0>(v9367))
  t422 = (0x2b * extract<7:0>(v9367))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141907efe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140518e59: mov rbp, rsp
    rbp = v2770;

    // 0x140518e63: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140518e6b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140518e7a: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140518e9b: mov rdi, rcx
    rdi = v2818;

    // 0x140518e9e: mov r8, rcx
    r8 = v2818;

    // 0x140518ea1: xor rdi, rsi
    rdi = v2820;

    // 0x140518ea8: mov rcx, rdi
    rcx = v2833;

    // 0x140518eaf: mov rdx, rdi
    rdx = v2833;

    // 0x140518ed1: mov rdi, r8
    rdi = v2824;

    // 0x140518ed4: mov r10, r8
    r10 = v2824;

    // 0x140518ed7: xor rdi, rsi
    rdi = v2875;

    // 0x140518ede: mov rcx, rdi
    rcx = v2888;

    // 0x140518ee5: mov r8, rdi
    r8 = v2888;

    // 0x140518ef9: mov r11, r8
    r11 = v2924;

    // 0x140518f13: mov rdx, r10
    rdx = v2879;

    // 0x140518f1a: xor rdx, rsi
    rdx = v2946;

    // 0x140518f21: mov rcx, rdx
    rcx = v2968;

    // 0x140518f28: mov r8, rdx
    r8 = v2968;

    // 0x140518f32: mov rcx, rbx
    rcx = v2862;

    // 0x140518f38: mov rbx, rcx
    rbx = v2999;

    // 0x140518f69: or rcx, rdi
    rcx = v2939;

    // 0x140518f7a: mov r8, r10
    r8 = v2879;

    // 0x140518f7d: xor r8, rdi
    r8 = v3084;

    // 0x140518f84: mov rcx, r8
    rcx = v3095;

    // 0x140518f8b: mov r10, r8
    r10 = v3095;

    // 0x140518fbf: imul rcx, rdi
    rcx = v3152;

    // 0x14051902d: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140519035: sub rsi, rax
    rsi = t1;

    // 0x140519038: add rsi, rcx
    rsi = t2;

    // 0x14051903b: sub rsi, rdx
    rsi = v3310;

    // 0x140519048: add rcx, rsi
    rcx = t3;

    // 0x14051904b: add rax, rdx
    rax = v3283;

    // 0x140519056: add rax, rcx
    rax = v3336;

    // 0x140519059: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140519064: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140519070: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14051907c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140519088: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140519097: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1405190a6: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1405190c4: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1405190e2: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1405190f1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140519123: mov rdx, r15
    rdx = v3228;

    // 0x140519129: mov rsi, rax
    rsi = v3540;

    // 0x14051914d: imul rdx, rax
    rdx = v3583;

    // 0x14051918c: add rax, rsi
    rax = v3670;

    // 0x140519219: mov rsi, r15
    rsi = v3228;

    // 0x14051921f: mov rdi, rdx
    rdi = v3883;

    // 0x140519237: mov rdx, rsi
    rdx = v3915;

    // 0x14051923a: mov r14, qword ptr [rbp - 0x28]
    r14 = v3611;

    // 0x14051923e: imul rdx, r14
    rdx = v3934;

    // 0x14051927d: mov rdi, rsi
    rdi = v3975;

    // 0x140519283: lea rbx, [rdx + rsi]
    rbx = v3971;

    // 0x14051929b: or rsi, rbx
    rsi = v4003;

    // 0x1405192b0: imul r8, r14
    r8 = v4077;

    // 0x140519330: mov r9, qword ptr [rbp - 8]
    r9 = v2807;

    // 0x140519354: imul rdx, r14
    rdx = v4334;

    // 0x140519386: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3158;

    // 0x14051938a: imul rsi, rdi
    rsi = v4389;

    // 0x140519394: mov rdx, r8
    rdx = v4369;

    // 0x1405193a1: mov r15, r8
    r15 = v4423;

    // 0x1405193a4: mov r11, r8
    r11 = v4423;

    // 0x1405193ad: mov rbx, rdx
    rbx = v4419;

    // 0x1405193b0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3213;

    // 0x1405193bb: add rsi, rax
    rsi = v4443;

    // 0x1405193c5: sub r15, rax
    r15 = v4435;

    // 0x1405193dc: mov r15, rax
    r15 = v4503;

    // 0x140519445: imul rcx, rdi
    rcx = v4663;

    // 0x14051947b: mov r13, qword ptr [rbp - 0x38]
    r13 = v2999;

    // 0x14051947f: mov r9, r13
    r9 = v4740;

    // 0x1405194a5: mov rdi, r8
    rdi = v4637;

    // 0x1405194af: mov rdx, r8
    rdx = v4637;

    // 0x1405194b5: mov rsi, rdx
    rsi = v4783;

    // 0x1405194c5: mov rcx, rax
    rcx = v4764;

    // 0x1405194d7: mov r8, r12
    r8 = v4453;

    // 0x1405194e6: mov r14, r12
    r14 = v4453;

    // 0x1405194e9: mov r8, rax
    r8 = v4764;

    // 0x140519529: mov rbx, r8
    rbx = v4952;

    // 0x140519533: mov rcx, rbx
    rcx = v4970;

    // 0x14051953a: mov r12, rbx
    r12 = v4970;

    // 0x14051954e: mov r15, r8
    r15 = v4952;

    // 0x140519558: mov rcx, r15
    rcx = v5010;

    // 0x14051955f: mov rsi, r15
    rsi = v5010;

    // 0x140519566: shr rsi, cl
    rsi = v5025;

    // 0x140519591: mov rbx, r8
    rbx = v4952;

    // 0x14051959b: mov rcx, rbx
    rcx = v5088;

    // 0x1405195a2: mov r15, rbx
    r15 = v5088;

    // 0x1405195d7: mov rcx, r8
    rcx = v5160;

    // 0x1405195de: mov rbx, r8
    rbx = v5160;

    // 0x14051961b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3583;

    // 0x14051961f: sub rcx, r9
    rcx = v5263;

    // 0x140519622: add r9, qword ptr [rbp - 0xd8]
    r9 = v3638;

    // 0x140519630: mov rax, r13
    rax = v4740;

    // 0x140519644: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3611;

    // 0x140519648: imul rcx, rdx
    rcx = v5265;

    // 0x140519654: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3915;

    // 0x140519658: sub rcx, rax
    rcx = v5333;

    // 0x14051965b: imul rcx, rdx
    rcx = v5335;

    // 0x140519663: add rax, qword ptr [rbp - 0x58]
    rax = v3952;

    // 0x140519675: mov r11, qword ptr [rbp - 0x10]
    r11 = v3525;

    // 0x140519679: mov rsi, r11
    rsi = v5379;

    // 0x14051967c: xor rsi, rdx
    rsi = v5377;

    // 0x140519683: mov rcx, rsi
    rcx = v5390;

    // 0x14051968a: mov rax, rsi
    rax = v5390;

    // 0x140519691: shr rax, cl
    rax = v5405;

    // 0x14051969e: mov r10, r11
    r10 = v5379;

    // 0x1405196a1: mov rbx, r11
    rbx = v5379;

    // 0x1405196a4: xor r10, r8
    r10 = v5419;

    // 0x1405196ab: mov rcx, r10
    rcx = v5432;

    // 0x1405196b2: mov r11, r10
    r11 = v5432;

    // 0x1405196d4: mov r8, rbx
    r8 = v5423;

    // 0x1405196d7: xor r8, rsi
    r8 = v5483;

    // 0x1405196de: mov rcx, r8
    rcx = v5494;

    // 0x1405196e5: mov rdx, r8
    rdx = v5494;

    // 0x140519703: mov r8, rbx
    r8 = v5423;

    // 0x140519706: xor r8, rsi
    r8 = v5541;

    // 0x14051970d: mov rcx, r8
    rcx = v5552;

    // 0x140519714: mov r10, r8
    r10 = v5552;

    // 0x14051976c: mov r10, rbx
    r10 = v5423;

    // 0x14051976f: xor r10, r8
    r10 = v5661;

    // 0x140519776: mov rcx, r10
    rcx = v5672;

    // 0x14051977d: mov r11, r10
    r11 = v5672;

    // 0x1405197a8: mov r9, rax
    r9 = v5733;

    // 0x1405197b9: mov r8, qword ptr [rbp - 0x20]
    r8 = v2879;

    // 0x1405197bd: xor r8, rax
    r8 = v5753;

    // 0x1405197c4: mov rcx, r8
    rcx = v5764;

    // 0x1405197cb: mov rsi, r8
    rsi = v5764;

    // 0x1405197e4: sub rsi, rdx
    rsi = v5804;

    // 0x1405197f4: imul r13, qword ptr [rbp - 0x78]
    r13 = v5825;

    // 0x140519803: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3975;

    // 0x14051980a: mov rsi, r8
    rsi = v5839;

    // 0x14051980d: xor rsi, rax
    rsi = v5837;

    // 0x140519814: mov rcx, rsi
    rcx = v5850;

    // 0x14051981b: mov r11, rsi
    r11 = v5850;

    // 0x140519825: add r13, rdx
    r13 = v5833;

    // 0x140519839: mov rsi, r8
    rsi = v5839;

    // 0x14051983c: xor rsi, rax
    rsi = v5898;

    // 0x140519843: mov rcx, rsi
    rcx = v5909;

    // 0x14051984a: mov rdx, rsi
    rdx = v5909;

    // 0x140519851: shr rdx, cl
    rdx = v5924;

    // 0x14051985b: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x14051985f: mov r9, r14
    r9 = v4856;

    // 0x14051987a: mov r14, rcx
    r14 = v5981;

    // 0x14051989d: mov r11, r8
    r11 = v5839;

    // 0x1405198a0: xor r11, r10
    r11 = v6013;

    // 0x1405198a7: mov rcx, r11
    rcx = v6024;

    // 0x1405198ae: mov rbx, r11
    rbx = v6024;

    // 0x1405198d5: mov rax, qword ptr [rbp - 0x48]
    rax = v4503;

    // 0x1405198ee: mov rbx, r8
    rbx = v5839;

    // 0x1405198f1: xor rbx, r10
    rbx = v6101;

    // 0x1405198f8: mov rcx, rbx
    rcx = v6112;

    // 0x1405198ff: mov r15, rbx
    r15 = v6112;

    // 0x140519909: mov rax, qword ptr [rbp - 0xd0]
    rax = v4459;

    // 0x140519910: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4486;

    // 0x140519946: mov r10, r8
    r10 = v5839;

    // 0x140519949: xor r10, rdi
    r10 = v6191;

    // 0x140519950: mov rcx, r10
    rcx = v6202;

    // 0x140519957: mov r8, r10
    r8 = v6202;

    // 0x140519975: mov rcx, r8
    rcx = v6260;

    // 0x140519982: sub rcx, r14
    rcx = v6280;

    // 0x1405199a1: lea rsi, [rax + r13]
    rsi = v5879;

    // 0x1405199be: add rsi, r11
    rsi = v6341;

    // 0x1405199cb: imul rdx, qword ptr [rbp - 0x98]
    rdx = t4;

    // 0x1405199dd: mov r15, rdx
    r15 = v6380;

    // 0x1405199e0: xor r15, r14
    r15 = t5;

    // 0x1405199e3: imul r15, r14
    r15 = t6;

    // 0x1405199e7: mov rcx, r15
    rcx = v6395;

    // 0x1405199ea: shr rcx, 0x3c
    rcx = t7;

    // 0x1405199ee: mov rbx, r15
    rbx = v6395;

    // 0x1405199f1: shr rbx, 0x20
    rbx = t8;

    // 0x1405199f5: shr rbx, cl
    rbx = t9;

    // 0x140519a05: xor rbx, r15
    rbx = t10;

    // 0x140519a08: imul rbx, r14
    rbx = t11;

    // 0x140519a16: mov r15, rdx
    r15 = v6380;

    // 0x140519a19: xor r15, r14
    r15 = t12;

    // 0x140519a1c: imul r15, r14
    r15 = t13;

    // 0x140519a20: mov rcx, r15
    rcx = v6456;

    // 0x140519a23: shr rcx, 0x3c
    rcx = t14;

    // 0x140519a27: mov rsi, r15
    rsi = v6456;

    // 0x140519a2a: shr rsi, 0x20
    rsi = t15;

    // 0x140519a2e: shr rsi, cl
    rsi = t16;

    // 0x140519a31: xor rsi, r15
    rsi = t17;

    // 0x140519a34: imul rsi, r14
    rsi = t18;

    // 0x140519a38: xor rbx, rsi
    rbx = t19;

    // 0x140519a45: mov r15, rdx
    r15 = v6380;

    // 0x140519a48: xor r15, r14
    r15 = t20;

    // 0x140519a4b: imul r15, r14
    r15 = t21;

    // 0x140519a4f: mov rcx, r15
    rcx = v6514;

    // 0x140519a52: shr rcx, 0x3c
    rcx = t22;

    // 0x140519a56: mov r12, r15
    r12 = v6514;

    // 0x140519a59: shr r12, 0x20
    r12 = t23;

    // 0x140519a5d: shr r12, cl
    r12 = t24;

    // 0x140519a6a: xor rcx, rbx
    rcx = t25;

    // 0x140519a6d: xor r12, r15
    r12 = t26;

    // 0x140519a70: imul r12, r14
    r12 = t27;

    // 0x140519a74: xor r12, rsi
    r12 = t28;

    // 0x140519a81: xor rbx, r12
    rbx = t29;

    // 0x140519a84: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x140519a8b: mov rax, qword ptr [rbp - 0x70]
    rax = v3273;

    // 0x140519aa1: or rbx, rcx
    rbx = t30;

    // 0x140519aa4: sete bl
    rbx = t31;

    // 0x140519ab1: mov r15, rdx
    r15 = v6380;

    // 0x140519abb: xor r15, r14
    r15 = t32;

    // 0x140519abe: imul r15, r14
    r15 = t33;

    // 0x140519ac2: mov rcx, r15
    rcx = v6640;

    // 0x140519ac5: shr rcx, 0x3c
    rcx = t34;

    // 0x140519ac9: mov r12, r15
    r12 = v6640;

    // 0x140519acc: shr r12, 0x20
    r12 = t35;

    // 0x140519ad0: shr r12, cl
    r12 = t36;

    // 0x140519ad3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4675;

    // 0x140519ad7: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4721;

    // 0x140519ade: mov r9, qword ptr [rbp - 0x60]
    r9 = v4841;

    // 0x140519ae6: and bl, al
    rbx = t37;

    // 0x140519ae8: xor r12, r15
    r12 = t38;

    // 0x140519aeb: imul r12, r14
    r12 = t39;

    // 0x140519aef: xor r12, rsi
    r12 = t40;

    // 0x140519aff: mov rax, qword ptr [rbp - 0xb8]
    rax = v5273;

    // 0x140519b06: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5314;

    // 0x140519b16: sete al
    rax = t41;

    // 0x140519b1e: mov r12, rax
    r12 = v6744;

    // 0x140519b2f: xor rdx, r9
    rdx = t42;

    // 0x140519b32: imul rdx, r9
    rdx = t43;

    // 0x140519b36: mov rcx, rdx
    rcx = v6773;

    // 0x140519b39: shr rcx, 0x3c
    rcx = t44;

    // 0x140519b3d: mov rax, rdx
    rax = v6773;

    // 0x140519b40: shr rax, 0x20
    rax = t45;

    // 0x140519b44: shr rax, cl
    rax = t46;

    // 0x140519b47: xor rax, rdx
    rax = t47;

    // 0x140519b4a: imul rax, r9
    rax = t48;

    // 0x140519b4e: xor rax, rsi
    rax = t49;

    // 0x140519b55: mov rcx, rax
    rcx = v6813;

    // 0x140519b58: sub rcx, r13
    rcx = t50;

    // 0x140519b5b: sub rcx, qword ptr [rbp - 0xa0]
    rcx = v6833;

    // 0x140519b62: sub rcx, r8
    rcx = v6841;

    // 0x140519b65: sub rcx, r11
    rcx = v6849;

    // 0x140519b68: sub rcx, rdi
    rcx = v6857;

    // 0x140519b75: add rax, rcx
    rax = t51;

    // 0x140519b7f: add r13, qword ptr [rbp - 0x48]
    r13 = v6883;

    // 0x140519b83: add r13, r11
    r13 = v6891;

    // 0x140519b86: add r13, rdi
    r13 = v6899;

    // 0x140519b8d: add r13, rax
    r13 = v6907;

    // 0x140519b90: mov rax, qword ptr [rbp - 0x40]
    rax = v5343;

    // 0x140519b94: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5358;

    // 0x140519ba3: mov r11, qword ptr [rbp - 0x100]
    r11 = v3380;

    // 0x140519baa: mov rax, r11
    rax = v6935;

    // 0x140519bad: and rax, rcx
    rax = t52;

    // 0x140519bb0: add rax, qword ptr [rbp - 0x10]
    rax = v6939;

    // 0x140519bbe: imul rcx, rax
    rcx = t53;

    // 0x140519bd3: imul rbx, rax
    rbx = t54;

    // 0x140519be1: mov r10, qword ptr [rbp - 0x80]
    r10 = v3406;

    // 0x140519be5: mov rdx, r10
    rdx = v6979;

    // 0x140519be8: and rdx, rax
    rdx = t55;

    // 0x140519beb: add rdx, rdx
    rdx = t56;

    // 0x140519bee: add rax, r10
    rax = t57;

    // 0x140519bf1: mov rdi, rax
    rdi = v6998;

    // 0x140519bf4: sub rax, rdx
    rax = t58;

    // 0x140519c01: mov r9, r10
    r9 = v6979;

    // 0x140519c04: and r9, rsi
    r9 = t59;

    // 0x140519c07: and rdi, rsi
    rdi = t60;

    // 0x140519c0a: and rax, rsi
    rax = t61;

    // 0x140519c17: mov r15, qword ptr [rbp - 0x98]
    r15 = v3510;

    // 0x140519c1e: lea r8, [r15 + r12]
    r8 = t62;

    // 0x140519c22: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5733;

    // 0x140519c2a: sub r12, r8
    r12 = v7041;

    // 0x140519c3e: lea rcx, [rbx + r11]
    rcx = t63;

    // 0x140519c46: mov r11, r10
    r11 = v6979;

    // 0x140519c49: shr r11, 0x2a
    r11 = t64;

    // 0x140519c4d: shr r10, 0x29
    r10 = t65;

    // 0x140519c51: and r10d, 0x269708
    r10 = t66;

    // 0x140519c5d: seta sil
    rsi = t67;

    // 0x140519c61: or esi, r10d
    rsi = t68;

    // 0x140519c67: adc r11d, 0
    r11 = t69;

    // 0x140519c6b: sub r11d, esi
    r11 = t70;

    // 0x140519c6e: add r11d, 0x134b84
    r11 = t71;

    // 0x140519c75: shl r11, 0x2a
    r11 = t72;

    // 0x140519c79: or r11, rax
    r11 = t73;

    // 0x140519c83: mov rsi, rdx
    rsi = v7093;

    // 0x140519c8d: sub rbx, rdx
    rbx = v6973;

    // 0x140519c94: lea rax, [rbx + r11]
    rax = t74;

    // 0x140519c98: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3158;

    // 0x140519c9c: imul rax, rdx
    rax = v7238;

    // 0x140519ca7: add rax, rsi
    rax = v7242;

    // 0x140519caa: sub rcx, rax
    rcx = t75;

    // 0x140519cbe: mov rsi, qword ptr [rbp - 8]
    rsi = v2807;

    // 0x140519cc5: sub rax, r8
    rax = v7288;

    // 0x140519ced: mov r9, qword ptr [rbp - 0x50]
    r9 = v6353;

    // 0x140519cf1: mov rcx, r9
    rcx = v7336;

    // 0x140519cf4: mov r11, qword ptr [rbp - 0x58]
    r11 = v6231;

    // 0x140519cf8: or rcx, r11
    rcx = v7340;

    // 0x140519cfb: imul rbx, rdx
    rbx = v7305;

    // 0x140519d09: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5953;

    // 0x140519d18: add r15, r12
    r15 = t76;

    // 0x140519d1b: sub r15, rbx
    r15 = t77;

    // 0x140519d1e: sub r15, r14
    r15 = v7397;

    // 0x140519d36: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5733;

    // 0x140519d48: add r8, rax
    r8 = v7436;

    // 0x140519d4b: imul r8, rdx
    r8 = v7438;

    // 0x140519d71: sub rax, r8
    rax = v7461;

    // 0x140519d7f: or rcx, rdi
    rcx = v7372;

    // 0x140519da5: sub rdx, rcx
    rdx = v7557;

    // 0x140519dac: add rdx, rcx
    rdx = v7553;

    // 0x140519daf: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6260;

    // 0x140519db3: sub rcx, rdx
    rcx = v7579;

    // 0x140519dcd: mov rcx, rsi
    rcx = v7286;

    // 0x140519de8: or rcx, r11
    rcx = v7632;

    // 0x140519def: add rdi, rdx
    rdi = v7571;

    // 0x140519df2: mov r10, rdi
    r10 = v7650;

    // 0x140519e03: mov r8, qword ptr [rbp - 0x108]
    r8 = v4637;

    // 0x140519e0e: mov r12, qword ptr [rbp - 0x90]
    r12 = v3484;

    // 0x140519e15: lea rsi, [r12 + r13]
    rsi = v7675;

    // 0x140519e19: imul rsi, rcx
    rsi = v7681;

    // 0x140519e35: mov rdx, r9
    rdx = v7336;

    // 0x140519e4a: sub rsi, r10
    rsi = v7729;

    // 0x140519e55: or rdx, rcx
    rdx = v7639;

    // 0x140519e71: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3393;

    // 0x140519e78: imul rdi, rsi
    rdi = t78;

    // 0x140519e86: imul r15, rsi
    r15 = t79;

    // 0x140519e8a: lea r9, [rcx + rsi]
    r9 = t80;

    // 0x140519e8e: imul r9, rdx
    r9 = v7781;

    // 0x140519e92: sub rcx, r9
    rcx = t81;

    // 0x140519e95: add rdi, rcx
    rdi = t82;

    // 0x140519e9c: add r15, rcx
    r15 = t83;

    // 0x140519ea9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2794;

    // 0x140519ebe: add rdi, qword ptr [rbp - 0x10]
    rdi = v3525;

    // 0x140519ede: lea r11, [rdi + rcx]
    r11 = v7855;

    // 0x140519ee2: imul r11, rdx
    r11 = v7859;

    // 0x140519ee9: add r10, rdi
    r10 = v7865;

    // 0x140519ef0: add rdi, rsi
    rdi = v7826;

    // 0x140519ef3: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3458;

    // 0x140519f2c: add rbx, rdx
    rbx = v7931;

    // 0x140519f3d: add r10, rdx
    r10 = v7931;

    // 0x140519f63: add r14, r13
    r14 = v7969;

    // 0x140519f66: add rsi, r13
    rsi = v7969;

    // 0x140519f69: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7650;

    // 0x140519f6d: mov r13, qword ptr [rbp - 0x80]
    r13 = v7739;

    // 0x140519f7b: sub r8, rdx
    r8 = v7997;

    // 0x140519f7e: sub r8, r13
    r8 = v7999;

    // 0x140519f81: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6592;

    // 0x140519f93: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6813;

    // 0x140519f97: sub rcx, rdx
    rcx = v8032;

    // 0x140519f9a: sub rcx, r13
    rcx = v8034;

    // 0x140519f9d: sub rcx, r8
    rcx = v8042;

    // 0x140519faa: add rdx, rcx
    rdx = t84;

    // 0x140519fad: mov r8, rdx
    r8 = v8060;

    // 0x140519fb0: sub rax, qword ptr [rbp - 0x38]
    rax = v7494;

    // 0x140519fcc: sub rax, rcx
    rax = v8070;

    // 0x140519fdc: mov rax, qword ptr [rbp - 8]
    rax = v7795;

    // 0x140519fe8: sub r15, rax
    r15 = v7814;

    // 0x140519feb: mov r13, qword ptr [rbp - 0x60]
    r13 = v6744;

    // 0x140519ff3: mov rax, qword ptr [rbp - 0x10]
    rax = v7873;

    // 0x140519fff: sub rdi, rax
    rdi = v7892;

    // 0x14051a006: mov rdx, r12
    rdx = v8015;

    // 0x14051a009: or rdx, qword ptr [rbp - 0x78]
    rdx = v3158;

    // 0x14051a00d: or rdx, r13
    rdx = v8183;

    // 0x14051a018: sub r10, rbx
    r10 = v7949;

    // 0x14051a01f: mov rax, qword ptr [rbp - 0x18]
    rax = v7714;

    // 0x14051a023: sub r14, rax
    r14 = v7977;

    // 0x14051a02a: sub rsi, rax
    rsi = v7985;

    // 0x14051a02d: sub rsi, r14
    rsi = v8238;

    // 0x14051a047: or r13, r12
    r13 = v8015;

    // 0x14051a054: imul rax, qword ptr [rbp - 0x100]
    rax = t85;

    // 0x14051a05c: add rax, qword ptr [rbp - 0x48]
    rax = t86;

    // 0x14051a060: mov r12, qword ptr [rbp - 0xa0]
    r12 = v7093;

    // 0x14051a067: add r12, qword ptr [rbp - 0xc0]
    r12 = v6956;

    // 0x14051a06e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7242;

    // 0x14051a075: sub rax, rcx
    rax = t87;

    // 0x14051a078: add r12, rcx
    r12 = t88;

    // 0x14051a07b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7265;

    // 0x14051a087: sub rax, rcx
    rax = v8321;

    // 0x14051a08a: add r12, rcx
    r12 = v8329;

    // 0x14051a091: add r12, rax
    r12 = v8351;

    // 0x14051a094: mov rax, r12
    rax = v8363;

    // 0x14051a097: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x14051a09e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7317;

    // 0x14051a0ba: add r9, rax
    r9 = t89;

    // 0x14051a0bd: add r9, qword ptr [rbp - 8]
    r9 = v8405;

    // 0x14051a0c1: add r9, r15
    r9 = v8413;

    // 0x14051a0d3: mov r9, qword ptr [rbp - 0x160]
    r9 = v3432;

    // 0x14051a0da: imul rax, r9
    rax = t90;

    // 0x14051a0e2: add rax, r9
    rax = v8442;

    // 0x14051a0f7: mov r8, qword ptr [rbp - 0x108]
    r8 = v4637;

    // 0x14051a105: add r11, qword ptr [rbp - 0x10]
    r11 = v8154;

    // 0x14051a109: add r11, rdi
    r11 = v8177;

    // 0x14051a114: mov r9, qword ptr [rbp - 0x28]
    r9 = v5733;

    // 0x14051a118: or rdx, r9
    rdx = v8190;

    // 0x14051a11b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7525;

    // 0x14051a11f: or rdx, rbx
    rdx = v8516;

    // 0x14051a12c: imul rax, rdx
    rax = v8532;

    // 0x14051a13d: imul rdi, qword ptr [rbp - 0x168]
    rdi = v3445;

    // 0x14051a162: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7908;

    // 0x14051a166: add rcx, rax
    rcx = v8572;

    // 0x14051a169: add rcx, qword ptr [rbp - 0x50]
    rcx = v8197;

    // 0x14051a16d: add r10, rcx
    r10 = v8586;

    // 0x14051a182: imul rax, rdx
    rax = v8613;

    // 0x14051a193: imul rcx, qword ptr [rbp - 0x170]
    rcx = v3471;

    // 0x14051a1b8: add rax, qword ptr [rbp - 0x18]
    rax = v7714;

    // 0x14051a1bc: add rax, r14
    rax = v8234;

    // 0x14051a1bf: add rsi, rax
    rsi = v8666;

    // 0x14051a1d4: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7188;

    // 0x14051a1db: imul rax, rsi
    rax = t91;

    // 0x14051a1e9: mov r11, qword ptr [rbp - 0x120]
    r11 = v7603;

    // 0x14051a1f3: add rax, rcx
    rax = v8697;

    // 0x14051a1fa: add rsi, rcx
    rsi = v8695;

    // 0x14051a1fd: sub rsi, rax
    rsi = v8725;

    // 0x14051a200: imul rsi, qword ptr [rbp - 0x78]
    rsi = v8733;

    // 0x14051a205: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3497;

    // 0x14051a20c: lea rdx, [rcx + rdi]
    rdx = v8745;

    // 0x14051a210: sub rdx, rax
    rdx = v8747;

    // 0x14051a213: sub rdx, rsi
    rdx = t92;

    // 0x14051a216: mov r8, rsi
    r8 = v8741;

    // 0x14051a227: imul rsi, rdi
    rsi = t93;

    // 0x14051a22b: add rsi, rcx
    rsi = v8773;

    // 0x14051a22e: sub rsi, rax
    rsi = v8777;

    // 0x14051a231: add rax, r11
    rax = v8703;

    // 0x14051a234: sub rsi, r8
    rsi = t94;

    // 0x14051a237: add rax, r8
    rax = t95;

    // 0x14051a23a: sub rsi, rdx
    rsi = v8801;

    // 0x14051a23d: add rax, rdx
    rax = v8809;

    // 0x14051a24a: add rcx, rax
    rcx = t96;

    // 0x14051a251: add rcx, rsi
    rcx = v8835;

    // 0x14051a25c: mov rax, qword ptr [rbp - 0x148]
    rax = v7053;

    // 0x14051a263: add rax, qword ptr [rbp - 0xd0]
    rax = t97;

    // 0x14051a26a: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7349;

    // 0x14051a271: sub rax, rdx
    rax = t98;

    // 0x14051a274: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7374;

    // 0x14051a27b: sub rax, rsi
    rax = v8878;

    // 0x14051a27e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7413;

    // 0x14051a285: sub rax, rdi
    rax = v8888;

    // 0x14051a28c: mov rcx, rax
    rcx = v8906;

    // 0x14051a28f: add rdx, qword ptr [rbp - 0x150]
    rdx = v8876;

    // 0x14051a296: add rdx, rsi
    rdx = v8912;

    // 0x14051a299: add rdx, rdi
    rdx = v8920;

    // 0x14051a2a9: add rax, rcx
    rax = v8938;

    // 0x14051a2b4: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3367;

    // 0x14051a2bb: mov rax, qword ptr [rbp - 0x20]
    rax = v7650;

    // 0x14051a2bf: add rax, rcx
    rax = v8965;

    // 0x14051a2c2: add rax, qword ptr [rbp - 0x80]
    rax = v8969;

    // 0x14051a2c6: add rax, qword ptr [rbp - 0xe8]
    rax = v8977;

    // 0x14051a2cd: mov rdx, rax
    rdx = v8985;

    // 0x14051a2dd: add rax, qword ptr [rbp - 0x68]
    rax = v8997;

    // 0x14051a313: add rax, qword ptr [rbp - 0x110]
    rax = v3419;

    // 0x14051a321: add rax, qword ptr [rbp - 0x128]
    rax = v9067;

    // 0x14051a328: add rax, qword ptr [rbp - 0x38]
    rax = v9075;

    // 0x14051a32c: add rax, qword ptr [rbp - 0x90]
    rax = v9083;

    // 0x14051a333: add rax, qword ptr [rbp - 0xe0]
    rax = v9091;

    // 0x14051a352: pop rbp
    rbp = v2057;

    // 0x14046ee26: mov rsp, r12
    rsp = v8373;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8371;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8421;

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
    r9 = v8452;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8495;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8548;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8594;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8629;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8674;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8847;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8946;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9207;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9151;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9151;

    // 0x1401b0898: imul rdx, rax
    rdx = t99;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9281;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t100;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9281;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t101;

    // 0x1401b08aa: shr rbx, cl
    rbx = t102;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t103;

    // 0x1401b08b0: imul rbx, rax
    rbx = t104;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t105;

    // 0x1401b08c1: imul rax, rbx
    rax = t106;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t107;

    // 0x1401b08d2: xor rcx, rax
    rcx = t108;

    // 0x1401b08df: imul rax, rbx
    rax = t109;

    // 0x1401b08ed: xor r8, rax
    r8 = t110;

    // 0x1401b08fa: imul rax, rbx
    rax = t111;

    // 0x1401b0905: sub r9, rax
    r9 = t112;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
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
    *(uint8_t*)0x7fff001fee77 = t120;
    *(uint8_t*)0x7fff001fee76 = t121;
    *(uint8_t*)0x7fff001fee75 = t122;
    *(uint8_t*)0x7fff001fee74 = t123;
    *(uint8_t*)0x7fff001fee73 = t124;
    *(uint8_t*)0x7fff001fee72 = t125;
    *(uint8_t*)0x7fff001fee71 = t126;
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
    *(uint8_t*)0x7fff001fee97 = t127;
    *(uint8_t*)0x7fff001fee96 = t128;
    *(uint8_t*)0x7fff001fee95 = t129;
    *(uint8_t*)0x7fff001fee94 = t130;
    *(uint8_t*)0x7fff001fee93 = t131;
    *(uint8_t*)0x7fff001fee92 = t132;
    *(uint8_t*)0x7fff001fee91 = t133;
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
    *(uint8_t*)0x7fff001feecf = t134;
    *(uint8_t*)0x7fff001feece = t135;
    *(uint8_t*)0x7fff001feecd = t136;
    *(uint8_t*)0x7fff001feecc = t137;
    *(uint8_t*)0x7fff001feecb = t138;
    *(uint8_t*)0x7fff001feeca = t139;
    *(uint8_t*)0x7fff001feec9 = t140;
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
    *(uint8_t*)0x7fff001fee27 = t141;
    *(uint8_t*)0x7fff001fee26 = t142;
    *(uint8_t*)0x7fff001fee25 = t143;
    *(uint8_t*)0x7fff001fee24 = t144;
    *(uint8_t*)0x7fff001fee23 = t145;
    *(uint8_t*)0x7fff001fee22 = t146;
    *(uint8_t*)0x7fff001fee21 = t147;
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
    *(uint8_t*)0x7fff001fef2f = t148;
    *(uint8_t*)0x7fff001fef2e = t149;
    *(uint8_t*)0x7fff001fef2d = t150;
    *(uint8_t*)0x7fff001fef2c = t151;
    *(uint8_t*)0x7fff001fef2b = t152;
    *(uint8_t*)0x7fff001fef2a = t153;
    *(uint8_t*)0x7fff001fef29 = t154;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t155;
    *(uint8_t*)0x7fff001fef3e = t156;
    *(uint8_t*)0x7fff001fef3d = t157;
    *(uint8_t*)0x7fff001fef3c = t158;
    *(uint8_t*)0x7fff001fef3b = t159;
    *(uint8_t*)0x7fff001fef3a = t160;
    *(uint8_t*)0x7fff001fef39 = t161;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t162;
    *(uint8_t*)0x7fff001fef46 = t163;
    *(uint8_t*)0x7fff001fef45 = t164;
    *(uint8_t*)0x7fff001fef44 = t165;
    *(uint8_t*)0x7fff001fef43 = t166;
    *(uint8_t*)0x7fff001fef42 = t167;
    *(uint8_t*)0x7fff001fef41 = t168;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t169;
    *(uint8_t*)0x7fff001fef66 = t170;
    *(uint8_t*)0x7fff001fef65 = t171;
    *(uint8_t*)0x7fff001fef64 = t172;
    *(uint8_t*)0x7fff001fef63 = t173;
    *(uint8_t*)0x7fff001fef62 = t174;
    *(uint8_t*)0x7fff001fef61 = t175;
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
    *(uint8_t*)0x7fff001fef97 = t176;
    *(uint8_t*)0x7fff001fef96 = t177;
    *(uint8_t*)0x7fff001fef95 = t178;
    *(uint8_t*)0x7fff001fef94 = t179;
    *(uint8_t*)0x7fff001fef93 = t180;
    *(uint8_t*)0x7fff001fef92 = t181;
    *(uint8_t*)0x7fff001fef91 = t182;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t183;
    *(uint8_t*)0x7fff001fef9e = t184;
    *(uint8_t*)0x7fff001fef9d = t185;
    *(uint8_t*)0x7fff001fef9c = t186;
    *(uint8_t*)0x7fff001fef9b = t187;
    *(uint8_t*)0x7fff001fef9a = t188;
    *(uint8_t*)0x7fff001fef99 = t189;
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
    *(uint8_t*)0x7fff001fefb7 = t190;
    *(uint8_t*)0x7fff001fefb6 = t191;
    *(uint8_t*)0x7fff001fefb5 = t192;
    *(uint8_t*)0x7fff001fefb4 = t193;
    *(uint8_t*)0x7fff001fefb3 = t194;
    *(uint8_t*)0x7fff001fefb2 = t195;
    *(uint8_t*)0x7fff001fefb1 = t196;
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

    // 0x1403e3615: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141907f0f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141907f20: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140518e58: push rbp
    *(uint8_t*)0x7fff001fee37 = t169;
    *(uint8_t*)0x7fff001fee36 = t170;
    *(uint8_t*)0x7fff001fee35 = t171;
    *(uint8_t*)0x7fff001fee34 = t172;
    *(uint8_t*)0x7fff001fee33 = t173;
    *(uint8_t*)0x7fff001fee32 = t174;
    *(uint8_t*)0x7fff001fee31 = t175;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140518e73: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x140518f16: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2879;

    // 0x140518f3b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2999;

    // 0x140518f56: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2935;

    // 0x140518fa9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140518fbb: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3158;

    // 0x140518fcd: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xd29a4061ab3a8af9;

    // 0x140518fe5: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xd29a4061ab3a8afa;

    // 0x140518fec: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3213;

    // 0x140519013: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x79238e47e7bfca50;

    // 0x14051904e: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3273;

    // 0x14051905d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x2d;
    *(uint8_t*)0x7fff001fed46 = 0x34;
    *(uint8_t*)0x7fff001fed45 = 0x51;
    *(uint8_t*)0x7fff001fed44 = 0x15;
    *(uint8_t*)0x7fff001fed43 = 0x9d;
    *(uint8_t*)0x7fff001fed42 = 0x9;
    *(uint8_t*)0x7fff001fed41 = 0x52;
    *(uint64_t*)0x7fff001fed40 = v3367;

    // 0x140519069: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t197;
    *(uint8_t*)0x7fff001fed36 = t198;
    *(uint8_t*)0x7fff001fed35 = t199;
    *(uint8_t*)0x7fff001fed34 = t200;
    *(uint8_t*)0x7fff001fed33 = t201;
    *(uint8_t*)0x7fff001fed32 = t202;
    *(uint8_t*)0x7fff001fed31 = t203;
    *(uint64_t*)0x7fff001fed30 = v3380;

    // 0x140519075: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t204;
    *(uint8_t*)0x7fff001fed56 = t205;
    *(uint8_t*)0x7fff001fed55 = t206;
    *(uint8_t*)0x7fff001fed54 = t207;
    *(uint8_t*)0x7fff001fed53 = t208;
    *(uint8_t*)0x7fff001fed52 = t209;
    *(uint8_t*)0x7fff001fed51 = t210;
    *(uint64_t*)0x7fff001fed50 = v3393;

    // 0x140519084: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t211;
    *(uint8_t*)0x7fff001fedb6 = t212;
    *(uint8_t*)0x7fff001fedb5 = t213;
    *(uint8_t*)0x7fff001fedb4 = t214;
    *(uint8_t*)0x7fff001fedb3 = t215;
    *(uint8_t*)0x7fff001fedb2 = t216;
    *(uint8_t*)0x7fff001fedb1 = t217;
    *(uint64_t*)0x7fff001fedb0 = v3406;

    // 0x140519090: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3419;

    // 0x14051909f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t218;
    *(uint8_t*)0x7fff001fecd6 = t219;
    *(uint8_t*)0x7fff001fecd5 = t220;
    *(uint8_t*)0x7fff001fecd4 = t221;
    *(uint8_t*)0x7fff001fecd3 = t222;
    *(uint8_t*)0x7fff001fecd2 = t223;
    *(uint8_t*)0x7fff001fecd1 = t224;
    *(uint64_t*)0x7fff001fecd0 = v3432;

    // 0x1405190ae: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t225;
    *(uint8_t*)0x7fff001fecce = t226;
    *(uint8_t*)0x7fff001feccd = t227;
    *(uint8_t*)0x7fff001feccc = t228;
    *(uint8_t*)0x7fff001feccb = t229;
    *(uint8_t*)0x7fff001fecca = t230;
    *(uint8_t*)0x7fff001fecc9 = t231;
    *(uint64_t*)0x7fff001fecc8 = v3445;

    // 0x1405190bd: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3458;

    // 0x1405190cc: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t232;
    *(uint8_t*)0x7fff001fecc6 = t233;
    *(uint8_t*)0x7fff001fecc5 = t234;
    *(uint8_t*)0x7fff001fecc4 = t235;
    *(uint8_t*)0x7fff001fecc3 = t236;
    *(uint8_t*)0x7fff001fecc2 = t237;
    *(uint8_t*)0x7fff001fecc1 = t238;
    *(uint64_t*)0x7fff001fecc0 = v3471;

    // 0x1405190db: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3484;

    // 0x1405190ea: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t239;
    *(uint8_t*)0x7fff001fecbe = t240;
    *(uint8_t*)0x7fff001fecbd = t241;
    *(uint8_t*)0x7fff001fecbc = t242;
    *(uint8_t*)0x7fff001fecbb = t243;
    *(uint8_t*)0x7fff001fecba = t244;
    *(uint8_t*)0x7fff001fecb9 = t245;
    *(uint64_t*)0x7fff001fecb8 = v3497;

    // 0x1405190f9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t246;
    *(uint8_t*)0x7fff001fed9e = t247;
    *(uint8_t*)0x7fff001fed9d = t248;
    *(uint8_t*)0x7fff001fed9c = t249;
    *(uint8_t*)0x7fff001fed9b = t250;
    *(uint8_t*)0x7fff001fed9a = t251;
    *(uint8_t*)0x7fff001fed99 = t252;
    *(uint64_t*)0x7fff001fed98 = v3510;

    // 0x14051910e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3525;

    // 0x14051911f: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x14051912c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3540;

    // 0x14051913d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3583;

    // 0x140519149: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3611;

    // 0x140519165: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v3638;

    // 0x1405191a7: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405191cd: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405191d9: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405191dc: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x140519204: mov dword ptr [rdx + r8], r11d
    *(uint8_t*)0x7fff001fed1b = 0x53;
    *(uint8_t*)0x7fff001fed1a = 0xe9;
    *(uint8_t*)0x7fff001fed19 = 0xef;
    *(uint32_t*)0x7fff001fed18 = 0x53e9ef83;

    // 0x140519222: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3883;

    // 0x140519233: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3915;

    // 0x140519252: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3952;

    // 0x14051926c: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3975;

    // 0x140519292: cmp rbx, rdi
    *(bytes<0>*)<sym> = v4003;

    // 0x1405192c2: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfa;

    // 0x1405192c9: cmp al, 5
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1405192ce: cmp al, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405192ee: cmp dl, 3
    *(bytes<0>*)<sym> = 0x2;

    // 0x1405192f4: test r12b, r12b
    *(bytes<0>*)<sym> = 0x2;

    // 0x140519301: cmp dil, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x14051930b: cmp bl, dl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140519322: mov byte ptr [r8 + rsi], r11b
    *(uint8_t*)0x7fff001fed18 = 0x7b;

    // 0x1405193be: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4459;

    // 0x1405193cd: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v4486;

    // 0x1405193df: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4503;

    // 0x1405193fb: cmp dx, ax
    *(bytes<0>*)<sym> = 0x1;

    // 0x140519410: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14051944c: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4675;

    // 0x140519474: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4721;

    // 0x1405194a8: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x53;
    *(uint8_t*)0x7fff001fed2a = 0xe9;
    *(uint8_t*)0x7fff001fed29 = 0xef;
    *(uint64_t*)0x7fff001fed28 = v4637;

    // 0x1405194e2: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4841;

    // 0x1405194f0: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405194f7: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffac161083;

    // 0x140519629: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5273;

    // 0x14051964c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5314;

    // 0x14051965f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5343;

    // 0x140519667: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5358;

    // 0x140519745: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xc7;
    *(uint8_t*)0x7fff001fed5e = 0x34;
    *(uint8_t*)0x7fff001fed5d = 0x2;
    *(uint8_t*)0x7fff001fed5c = 0x3e;
    *(uint8_t*)0x7fff001fed5b = 0xcb;
    *(uint8_t*)0x7fff001fed5a = 0xa8;
    *(uint8_t*)0x7fff001fed59 = 0xf3;
    *(uint64_t*)0x7fff001fed58 = v5617;

    // 0x14051979b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1adf1d058be20aac;

    // 0x1405197ab: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5733;

    // 0x140519865: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5953;

    // 0x14051988c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb5803f38571d8575;

    // 0x1405198d2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x537bafb50f663257;

    // 0x140519917: mov dword ptr [rcx + rax], edi
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x4;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint32_t*)0x7fff001ff080 = 0x40000;

    // 0x14051992e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe0d9bdaf7b35c743;

    // 0x140519963: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6231;

    // 0x140519971: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6260;

    // 0x14051997b: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v5985;

    // 0x14051999d: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6328;

    // 0x1405199b6: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6353;

    // 0x140519a96: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6592;

    // 0x140519ab4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t253;
    *(uint8_t*)0x7fff001fed66 = t254;
    *(uint8_t*)0x7fff001fed65 = t255;
    *(uint8_t*)0x7fff001fed64 = t256;
    *(uint8_t*)0x7fff001fed63 = t257;
    *(uint8_t*)0x7fff001fed62 = t258;
    *(uint8_t*)0x7fff001fed61 = t259;
    *(uint64_t*)0x7fff001fed60 = v6380;

    // 0x140519ae2: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v6671;

    // 0x140519afc: cmp r12, rcx
    *(bytes<0>*)<sym> = t260;

    // 0x140519b0d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x53;
    *(uint8_t*)0x7fff001fee02 = 0xe9;
    *(uint8_t*)0x7fff001fee01 = 0xef;
    *(uint64_t*)0x7fff001fee00 = v6725;

    // 0x140519b21: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6744;

    // 0x140519b51: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t261;
    *(uint8_t*)0x7fff001fedce = t262;
    *(uint8_t*)0x7fff001fedcd = t263;
    *(uint8_t*)0x7fff001fedcc = t264;
    *(uint8_t*)0x7fff001fedcb = t265;
    *(uint8_t*)0x7fff001fedca = t266;
    *(uint8_t*)0x7fff001fedc9 = t267;
    *(uint64_t*)0x7fff001fedc8 = v6813;

    // 0x140519bc2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t268;
    *(uint8_t*)0x7fff001fed76 = t269;
    *(uint8_t*)0x7fff001fed75 = t270;
    *(uint8_t*)0x7fff001fed74 = t271;
    *(uint8_t*)0x7fff001fed73 = t272;
    *(uint8_t*)0x7fff001fed72 = t273;
    *(uint8_t*)0x7fff001fed71 = t274;
    *(uint64_t*)0x7fff001fed70 = v6956;

    // 0x140519c2d: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7049;

    // 0x140519c37: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0xe7;
    *(uint8_t*)0x7fff001fecee = 0xed;
    *(uint8_t*)0x7fff001feced = 0xb;
    *(uint8_t*)0x7fff001fecec = 0xf0;
    *(uint8_t*)0x7fff001feceb = 0xe2;
    *(uint8_t*)0x7fff001fecea = 0x1b;
    *(uint8_t*)0x7fff001fece9 = 0x1f;
    *(uint64_t*)0x7fff001fece8 = v7053;

    // 0x140519c51: and r10d, 0x269708
    *(bytes<0>*)<sym> = t275;

    // 0x140519c5a: cmp rax, rdi
    *(bytes<0>*)<sym> = t276;

    // 0x140519c61: or esi, r10d
    *(bytes<0>*)<sym> = t277;

    // 0x140519c64: cmp rdi, r9
    *(bytes<0>*)<sym> = t278;

    // 0x140519c67: adc r11d, 0
    *(bytes<0>*)<sym> = t279;

    // 0x140519c6b: sub r11d, esi
    *(bytes<0>*)<sym> = t280;

    // 0x140519c6e: add r11d, 0x134b84
    *(bytes<0>*)<sym> = t281;

    // 0x140519c7c: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t282;
    *(uint8_t*)0x7fff001fed7e = t283;
    *(uint8_t*)0x7fff001fed7d = t284;
    *(uint8_t*)0x7fff001fed7c = t285;
    *(uint8_t*)0x7fff001fed7b = t286;
    *(uint8_t*)0x7fff001fed7a = t287;
    *(uint8_t*)0x7fff001fed79 = t288;
    *(uint64_t*)0x7fff001fed78 = v7188;

    // 0x140519c86: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7093;

    // 0x140519c90: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t289;
    *(uint8_t*)0x7fff001fedee = t290;
    *(uint8_t*)0x7fff001feded = t291;
    *(uint8_t*)0x7fff001fedec = t292;
    *(uint8_t*)0x7fff001fedeb = t293;
    *(uint8_t*)0x7fff001fedea = t294;
    *(uint8_t*)0x7fff001fede9 = t295;
    *(uint64_t*)0x7fff001fede8 = v7219;

    // 0x140519ca0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t296;
    *(uint8_t*)0x7fff001fed86 = t297;
    *(uint8_t*)0x7fff001fed85 = t298;
    *(uint8_t*)0x7fff001fed84 = t299;
    *(uint8_t*)0x7fff001fed83 = t300;
    *(uint8_t*)0x7fff001fed82 = t301;
    *(uint8_t*)0x7fff001fed81 = t302;
    *(uint64_t*)0x7fff001fed80 = v7242;

    // 0x140519cad: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t303;
    *(uint8_t*)0x7fff001fed8e = t304;
    *(uint8_t*)0x7fff001fed8d = t305;
    *(uint8_t*)0x7fff001fed8c = t306;
    *(uint8_t*)0x7fff001fed8b = t307;
    *(uint8_t*)0x7fff001fed8a = t308;
    *(uint8_t*)0x7fff001fed89 = t309;
    *(uint64_t*)0x7fff001fed88 = v7265;

    // 0x140519ce9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xd2;
    *(uint8_t*)0x7fff001fedf6 = 0xa1;
    *(uint8_t*)0x7fff001fedf5 = 0xa2;
    *(uint8_t*)0x7fff001fedf4 = 0x8c;
    *(uint8_t*)0x7fff001fedf3 = 0x91;
    *(uint8_t*)0x7fff001fedf2 = 0x5;
    *(uint8_t*)0x7fff001fedf1 = 0xa6;
    *(uint64_t*)0x7fff001fedf0 = v7317;

    // 0x140519cff: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0xe7;
    *(uint8_t*)0x7fff001fecf6 = 0xed;
    *(uint8_t*)0x7fff001fecf5 = 0xb;
    *(uint8_t*)0x7fff001fecf4 = 0xf0;
    *(uint8_t*)0x7fff001fecf3 = 0xe2;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0x1f;
    *(uint64_t*)0x7fff001fecf0 = v7349;

    // 0x140519d11: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7374;

    // 0x140519d25: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7413;

    // 0x140519d4f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xcb;
    *(uint8_t*)0x7fff001fed06 = 0x13;
    *(uint8_t*)0x7fff001fed05 = 0xb8;
    *(uint8_t*)0x7fff001fed04 = 0x78;
    *(uint8_t*)0x7fff001fed03 = 0xab;
    *(uint8_t*)0x7fff001fed02 = 0x45;
    *(uint8_t*)0x7fff001fed01 = 0x74;
    *(uint64_t*)0x7fff001fed00 = v7446;

    // 0x140519d6a: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7479;

    // 0x140519d7b: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7510;

    // 0x140519d82: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7525;

    // 0x140519dd3: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x8f;
    *(uint8_t*)0x7fff001fed16 = 0xbb;
    *(uint8_t*)0x7fff001fed15 = 0x5;
    *(uint8_t*)0x7fff001fed14 = 0x56;
    *(uint8_t*)0x7fff001fed13 = 0x74;
    *(uint8_t*)0x7fff001fed12 = 0x91;
    *(uint8_t*)0x7fff001fed11 = 0x2b;
    *(uint64_t*)0x7fff001fed10 = v7603;

    // 0x140519df5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7650;

    // 0x140519e1d: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xd;
    *(uint8_t*)0x7fff001fedae = 0xec;
    *(uint8_t*)0x7fff001fedad = 0xf5;
    *(uint8_t*)0x7fff001fedac = 0x1a;
    *(uint8_t*)0x7fff001fedab = 0xbc;
    *(uint8_t*)0x7fff001fedaa = 0x29;
    *(uint8_t*)0x7fff001feda9 = 0x79;
    *(uint64_t*)0x7fff001feda8 = v7683;

    // 0x140519e3c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7714;

    // 0x140519e51: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7739;

    // 0x140519e98: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t310;
    *(uint8_t*)0x7fff001fee2e = t311;
    *(uint8_t*)0x7fff001fee2d = t312;
    *(uint8_t*)0x7fff001fee2c = t313;
    *(uint8_t*)0x7fff001fee2b = t314;
    *(uint8_t*)0x7fff001fee2a = t315;
    *(uint8_t*)0x7fff001fee29 = t316;
    *(uint64_t*)0x7fff001fee28 = v7795;

    // 0x140519eec: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v7873;

    // 0x140519f0c: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7908;

    // 0x140519f8c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8017;

    // 0x140519fc5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8088;

    // 0x140519fe4: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8123;

    // 0x140519ffb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8154;

    // 0x14051a014: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8197;

    // 0x14051a038: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8258;

    // 0x14051a040: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8273;

    // 0x14051a0a2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd2;
    *(uint8_t*)0x7fff001fee46 = 0xa1;
    *(uint8_t*)0x7fff001fee45 = 0xa2;
    *(uint8_t*)0x7fff001fee44 = 0x8c;
    *(uint8_t*)0x7fff001fee43 = 0x91;
    *(uint8_t*)0x7fff001fee42 = 0x5;
    *(uint8_t*)0x7fff001fee41 = 0xa6;
    *(uint64_t*)0x7fff001fee40 = v8375;

    // 0x14051a0a6: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
    *(uint64_t*)0x7fff001fee48 = v8371;

    // 0x14051a0c4: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t324;
    *(uint8_t*)0x7fff001fee76 = t325;
    *(uint8_t*)0x7fff001fee75 = t326;
    *(uint8_t*)0x7fff001fee74 = t327;
    *(uint8_t*)0x7fff001fee73 = t328;
    *(uint8_t*)0x7fff001fee72 = t329;
    *(uint8_t*)0x7fff001fee71 = t330;
    *(uint64_t*)0x7fff001fee70 = v8421;

    // 0x14051a0e5: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v8452;

    // 0x14051a10c: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8495;

    // 0x14051a145: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v8548;

    // 0x14051a170: mov qword ptr [r12 + 0x108], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8594;

    // 0x14051a19b: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
    *(uint64_t*)0x7fff001fef60 = v8629;

    // 0x14051a1c2: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8674;

    // 0x14051a254: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t352;
    *(uint8_t*)0x7fff001fef9e = t353;
    *(uint8_t*)0x7fff001fef9d = t354;
    *(uint8_t*)0x7fff001fef9c = t355;
    *(uint8_t*)0x7fff001fef9b = t356;
    *(uint8_t*)0x7fff001fef9a = t357;
    *(uint8_t*)0x7fff001fef99 = t358;
    *(uint64_t*)0x7fff001fef98 = v8847;

    // 0x14051a2ac: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x4;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8946;

    // 0x14051a2e1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd0;
    *(uint8_t*)0x7fff001fefde = 0xdf;
    *(uint8_t*)0x7fff001fefdd = 0x6c;
    *(uint8_t*)0x7fff001fefdc = 0x33;
    *(uint8_t*)0x7fff001fefdb = 0xc5;
    *(uint8_t*)0x7fff001fefda = 0xf;
    *(uint8_t*)0x7fff001fefd9 = 0x17;
    *(uint64_t*)0x7fff001fefd8 = v9005;

    // 0x14051a2fd: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9034;

    // 0x14046ee29: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x14046ee2e;

    // 0x14046ee36: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x14046ee3a;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t359;
    *(uint8_t*)0x7fff001feff6 = t360;
    *(uint8_t*)0x7fff001feff5 = t361;
    *(uint8_t*)0x7fff001feff4 = t362;
    *(uint8_t*)0x7fff001feff3 = t363;
    *(uint8_t*)0x7fff001feff2 = t364;
    *(uint8_t*)0x7fff001feff1 = t365;
    *(uint64_t*)0x7fff001feff0 = v9171;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t366;
    *(uint8_t*)0x7fff001fefee = t367;
    *(uint8_t*)0x7fff001fefed = t368;
    *(uint8_t*)0x7fff001fefec = t369;
    *(uint8_t*)0x7fff001fefeb = t370;
    *(uint8_t*)0x7fff001fefea = t371;
    *(uint8_t*)0x7fff001fefe9 = t372;
    *(uint64_t*)0x7fff001fefe8 = v9203;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t373;
    *(uint8_t*)0x7fff001fefe6 = t374;
    *(uint8_t*)0x7fff001fefe5 = t375;
    *(uint8_t*)0x7fff001fefe4 = t376;
    *(uint8_t*)0x7fff001fefe3 = t377;
    *(uint8_t*)0x7fff001fefe2 = t378;
    *(uint8_t*)0x7fff001fefe1 = t379;
    *(uint64_t*)0x7fff001fefe0 = v9201;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x779758cc4091f2d8: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t380;
    *(uint8_t*)0x17d8eb8c657ae85a = t380;

    // 0x779758cc4091f2da: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t381;
    *(uint8_t*)0x17d8eb8c657ae85a = t381;

    // 0x779758cc4091f2dc: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t382;
    *(uint8_t*)0x17d8eb8c657ae85a = t382;

    // 0x779758cc4091f2de: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t383;
    *(uint8_t*)0x17d8eb8c657ae85a = t383;

    // 0x779758cc4091f2e0: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t384;
    *(uint8_t*)0x17d8eb8c657ae85a = t384;

    // 0x779758cc4091f2e2: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t385;
    *(uint8_t*)0x17d8eb8c657ae85a = t385;

    // 0x779758cc4091f2e4: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t386;
    *(uint8_t*)0x17d8eb8c657ae85a = t386;

    // 0x779758cc4091f2e6: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t387;
    *(uint8_t*)0x17d8eb8c657ae85a = t387;

    // 0x779758cc4091f2e8: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t388;
    *(uint8_t*)0x17d8eb8c657ae85a = t388;

    // 0x779758cc4091f2ea: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t389;
    *(uint8_t*)0x17d8eb8c657ae85a = t389;

    // 0x779758cc4091f2ec: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t390;
    *(uint8_t*)0x17d8eb8c657ae85a = t390;

    // 0x779758cc4091f2ee: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t391;
    *(uint8_t*)0x17d8eb8c657ae85a = t391;

    // 0x779758cc4091f2f0: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t392;
    *(uint8_t*)0x17d8eb8c657ae85a = t392;

    // 0x779758cc4091f2f2: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t393;
    *(uint8_t*)0x17d8eb8c657ae85a = t393;

    // 0x779758cc4091f2f4: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t394;
    *(uint8_t*)0x17d8eb8c657ae85a = t394;

    // 0x779758cc4091f2f6: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t395;
    *(uint8_t*)0x17d8eb8c657ae85a = t395;

    // 0x779758cc4091f2f8: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t396;
    *(uint8_t*)0x17d8eb8c657ae85a = t396;

    // 0x779758cc4091f2fa: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t397;
    *(uint8_t*)0x17d8eb8c657ae85a = t397;

    // 0x779758cc4091f2fc: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t398;
    *(uint8_t*)0x17d8eb8c657ae85a = t398;

    // 0x779758cc4091f2fe: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t399;
    *(uint8_t*)0x17d8eb8c657ae85a = t399;

    // 0x779758cc4091f300: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t400;
    *(uint8_t*)0x17d8eb8c657ae85a = t400;

    // 0x779758cc4091f302: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t401;
    *(uint8_t*)0x17d8eb8c657ae85a = t401;

    // 0x779758cc4091f304: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t402;
    *(uint8_t*)0x17d8eb8c657ae85a = t402;

    // 0x779758cc4091f306: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t403;
    *(uint8_t*)0x17d8eb8c657ae85a = t403;

    // 0x779758cc4091f308: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t404;
    *(uint8_t*)0x17d8eb8c657ae85a = t404;

    // 0x779758cc4091f30a: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t405;
    *(uint8_t*)0x17d8eb8c657ae85a = t405;

    // 0x779758cc4091f30c: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t406;
    *(uint8_t*)0x17d8eb8c657ae85a = t406;

    // 0x779758cc4091f30e: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t407;
    *(uint8_t*)0x17d8eb8c657ae85a = t407;

    // 0x779758cc4091f310: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t408;
    *(uint8_t*)0x17d8eb8c657ae85a = t408;

    // 0x779758cc4091f312: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t409;
    *(uint8_t*)0x17d8eb8c657ae85a = t409;

    // 0x779758cc4091f314: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t410;
    *(uint8_t*)0x17d8eb8c657ae85a = t410;

    // 0x779758cc4091f316: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t411;
    *(uint8_t*)0x17d8eb8c657ae85a = t411;

    // 0x779758cc4091f318: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t412;
    *(uint8_t*)0x17d8eb8c657ae85a = t412;

    // 0x779758cc4091f31a: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t413;
    *(uint8_t*)0x17d8eb8c657ae85a = t413;

    // 0x779758cc4091f31c: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t414;
    *(uint8_t*)0x17d8eb8c657ae85a = t414;

    // 0x779758cc4091f31e: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t415;
    *(uint8_t*)0x17d8eb8c657ae85a = t415;

    // 0x779758cc4091f320: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t416;
    *(uint8_t*)0x17d8eb8c657ae85a = t416;

    // 0x779758cc4091f322: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t417;
    *(uint8_t*)0x17d8eb8c657ae85a = t417;

    // 0x779758cc4091f324: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t418;
    *(uint8_t*)0x17d8eb8c657ae85a = t418;

    // 0x779758cc4091f326: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t419;
    *(uint8_t*)0x17d8eb8c657ae85a = t419;

    // 0x779758cc4091f328: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t420;
    *(uint8_t*)0x17d8eb8c657ae85a = t420;

    // 0x779758cc4091f32a: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t421;
    *(uint8_t*)0x17d8eb8c657ae85a = t421;

    // 0x779758cc4091f32c: add byte ptr [rax], al
    *(uint8_t*)0x17d8eb8c657ae85a = t422;
    *(uint8_t*)0x17d8eb8c657ae85a = t422;
```
