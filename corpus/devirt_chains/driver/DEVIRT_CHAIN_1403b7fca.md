# Devirtualized pseudocode — chain driver_1403b7fca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b7fca` |
| seed | `0x81ebe2a50ed2fd98` |
| insns_emulated | `3444` |
| expected_insns | `1201` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b3d6333f406f5f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1127 |
| raw mem_writes | 5557 |
| stmts after lifting | 2406 |
| constant-only writes before fold | 1470 |
| constant-only writes after fold  | 1470 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 835 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.37 |

## Final register state (meta.final_regs)

```
   rax = 0x8b3d6333f405e55
   rcx = 0xc
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8b3d6333f406f61
```

## CSE common sub-expressions

```
    t1 = (v2807 * v2792)
    t2 = (v2828 * v2826)
    t3 = (v2965 + v2834)
    t4 = (v6307 ^ v6303)
    t5 = (v6309 * v6303)
    t6 = (v6320 >> 0x3c)
    t7 = (v6329 >> 0x20)
    t8 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
    t9 = (v6338 ^ v6316)
   t10 = (v6355 * v6303)
   t11 = (v6368 ^ v6366)
   t12 = (v6370 * v6366)
   t13 = (v6381 >> 0x3c)
   t14 = (v6390 >> 0x20)
   t15 = (v6392 >> (zext<64>(extract<7:0>(v6383)) & 0x3f))
   t16 = (v6399 ^ v6377)
   t17 = (v6406 * v6366)
   t18 = (v6413 ^ v6362)
   t19 = concat(0x0, ((v6469 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v6473)
   t21 = (v6485 ^ v6483)
   t22 = (v6487 * v6483)
   t23 = (v6498 >> 0x3c)
   t24 = (v6507 >> 0x20)
   t25 = (v6509 >> (zext<64>(extract<7:0>(v6500)) & 0x3f))
   t26 = (v6516 ^ v6494)
   t27 = (v6523 * v6483)
   t28 = zext<?>(v6536)
   t29 = (v6530 ^ v6362)
   t30 = concat(0x0, ((v6566 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v6570)
   t32 = (v6582 ^ v6580)
   t33 = (v6584 * v6580)
   t34 = (v6595 >> 0x3c)
   t35 = (v6604 >> 0x20)
   t36 = (v6606 >> (zext<64>(extract<7:0>(v6597)) & 0x3f))
   t37 = (v6613 ^ v6591)
   t38 = (v6620 * v6580)
   t39 = (v6627 ^ v6362)
   t40 = concat(0x0, ((v6646 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v6661)
   t42 = zext<?>(v6669)
   t43 = (v6305 ^ v6679)
   t44 = (v6681 * v6679)
   t45 = (v6692 >> 0x3c)
   t46 = (v6701 >> 0x20)
   t47 = (v6703 >> (zext<64>(extract<7:0>(v6694)) & 0x3f))
   t48 = (v6710 ^ v6688)
   t49 = (v6717 * v6679)
   t50 = (v6724 ^ v6362)
   t51 = (v6746 - v5366)
   t52 = (v6748 - v5472)
   t53 = (v6764 - v6276)
   t54 = (v6772 - v6443)
   t55 = (v6788 + v6780)
   t56 = (v6790 * v6677)
   t57 = (v6832 + v6872)
   t58 = (v6990 - v6977)
   t59 = (v7006 + v6998)
   t60 = (v7016 + v7036)
   t61 = -(v7036)
   t62 = (v7048 * v6870)
   t63 = (v7056 + v7040)
   t64 = (v7092 - v7094)
   t65 = (v7094 + v7104)
   t66 = (v7116 - v7108)
   t67 = (v7132 - v7108)
   t68 = (v7139 - v7126)
   t69 = (v7157 + v7149)
   t70 = (v7104 + v7126)
   t71 = (v7096 - v7167)
   t72 = (v7126 + v7147)
   t73 = (v7175 - v7191)
   t74 = (v7183 + v7191)
   t75 = (v7197 * v6870)
   t76 = (v7205 + v7213)
   t77 = (v7261 & v7259)
   t78 = (v7249 & v7259)
   t79 = (v7238 >> 0x2a)
   t80 = zext<?>(v7293)
   t81 = zext<?>(v7309)
   t82 = zext<?>(v7333)
   t83 = (v7334 << 0x2a)
   t84 = (v7386 - v7349)
   t85 = -(v7349)
   t86 = (v7396 + v7349)
   t87 = (v7400 - v7396)
   t88 = (v7388 - v7396)
   t89 = (v7408 + v7426)
   t90 = (v7418 - v7426)
   t91 = (v7438 * v6870)
   t92 = (v7446 + v7430)
   t93 = (v7847 * v7854)
   t94 = (v7854 & 0xffffffffffffff00)
   t95 = (v7878 | v7871)
   t96 = (v7887 * v7880)
   t97 = (v7889 + v7893)
   t98 = (v7893 - v7903)
   t99 = (v7880 + v7909)
  t100 = (v7909 + v7871)
  t101 = (v7956 + v7964)
  t102 = (v8161 * v7450)
  t103 = (v8169 + v8153)
  t104 = -(v8260)
  t105 = (v8250 - v8260)
  t106 = (v8286 - v8282)
  t107 = (v8294 * v7450)
  t108 = (v8244 * v7450)
  t109 = (v7450 | v8224)
  t110 = (v8330 + v8194)
  t111 = (v8340 - v8194)
  t112 = (v8332 + v8007)
  t113 = (v8342 - v8007)
  t114 = (v8358 * v8323)
  t115 = (v8366 + v8350)
  t116 = (v8389 + v8282)
  t117 = (v8306 + v8391)
  t118 = zext<?>(v8554)
  t119 = zext<?>(v8557)
  t120 = zext<?>(v8565)
  t121 = zext<?>(v8568)
  t122 = zext<?>(v8576)
  t123 = (v8586 + v6728)
  t124 = zext<?>(v8631)
  t125 = zext<?>(v8634)
  t126 = zext<?>(v8651)
  t127 = zext<?>(v8660)
  t128 = zext<?>(v8665)
  t129 = (v8594 >> 0x20)
  t130 = zext<?>(v8776)
  t131 = zext<?>(v8793)
  t132 = zext<?>(v8802)
  t133 = (v8897 + v8308)
  t134 = (v8905 + v6876)
  t135 = (v8921 + v8913)
  t136 = extract<63:56>(v2048)
  t137 = extract<55:48>(v2048)
  t138 = extract<47:40>(v2048)
  t139 = extract<39:32>(v2048)
  t140 = extract<31:24>(v2048)
  t141 = extract<23:16>(v2048)
  t142 = extract<15:8>(v2048)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2051)
  t172 = extract<55:48>(v2051)
  t173 = extract<47:40>(v2051)
  t174 = extract<39:32>(v2051)
  t175 = extract<31:24>(v2051)
  t176 = extract<23:16>(v2051)
  t177 = extract<15:8>(v2051)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2057)
  t193 = extract<55:48>(v2057)
  t194 = extract<47:40>(v2057)
  t195 = extract<39:32>(v2057)
  t196 = extract<31:24>(v2057)
  t197 = extract<23:16>(v2057)
  t198 = extract<15:8>(v2057)
  t199 = extract<63:56>(v2403)
  t200 = extract<55:48>(v2403)
  t201 = extract<47:40>(v2403)
  t202 = extract<39:32>(v2403)
  t203 = extract<31:24>(v2403)
  t204 = extract<23:16>(v2403)
  t205 = extract<15:8>(v2403)
  t206 = extract<63:56>(v2059)
  t207 = extract<55:48>(v2059)
  t208 = extract<47:40>(v2059)
  t209 = extract<39:32>(v2059)
  t210 = extract<31:24>(v2059)
  t211 = extract<23:16>(v2059)
  t212 = extract<15:8>(v2059)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v2792)
  t221 = extract<55:48>(v2792)
  t222 = extract<47:40>(v2792)
  t223 = extract<39:32>(v2792)
  t224 = extract<31:24>(v2792)
  t225 = extract<23:16>(v2792)
  t226 = extract<15:8>(v2792)
  t227 = extract<63:56>(v2809)
  t228 = extract<55:48>(v2809)
  t229 = extract<47:40>(v2809)
  t230 = extract<39:32>(v2809)
  t231 = extract<31:24>(v2809)
  t232 = extract<23:16>(v2809)
  t233 = extract<15:8>(v2809)
  t234 = extract<63:56>(v2830)
  t235 = extract<55:48>(v2830)
  t236 = extract<47:40>(v2830)
  t237 = extract<39:32>(v2830)
  t238 = extract<31:24>(v2830)
  t239 = extract<23:16>(v2830)
  t240 = extract<15:8>(v2830)
  t241 = extract<63:56>(v2992)
  t242 = extract<55:48>(v2992)
  t243 = extract<47:40>(v2992)
  t244 = extract<39:32>(v2992)
  t245 = extract<31:24>(v2992)
  t246 = extract<23:16>(v2992)
  t247 = extract<15:8>(v2992)
  t248 = extract<63:56>(v3005)
  t249 = extract<55:48>(v3005)
  t250 = extract<47:40>(v3005)
  t251 = extract<39:32>(v3005)
  t252 = extract<31:24>(v3005)
  t253 = extract<23:16>(v3005)
  t254 = extract<15:8>(v3005)
  t255 = extract<63:56>(v3018)
  t256 = extract<55:48>(v3018)
  t257 = extract<47:40>(v3018)
  t258 = extract<39:32>(v3018)
  t259 = extract<31:24>(v3018)
  t260 = extract<23:16>(v3018)
  t261 = extract<15:8>(v3018)
  t262 = extract<63:56>(v3044)
  t263 = extract<55:48>(v3044)
  t264 = extract<47:40>(v3044)
  t265 = extract<39:32>(v3044)
  t266 = extract<31:24>(v3044)
  t267 = extract<23:16>(v3044)
  t268 = extract<15:8>(v3044)
  t269 = extract<63:56>(v3059)
  t270 = extract<55:48>(v3059)
  t271 = extract<47:40>(v3059)
  t272 = extract<39:32>(v3059)
  t273 = extract<31:24>(v3059)
  t274 = extract<23:16>(v3059)
  t275 = extract<15:8>(v3059)
  t276 = extract<63:56>(v3072)
  t277 = extract<55:48>(v3072)
  t278 = extract<47:40>(v3072)
  t279 = extract<39:32>(v3072)
  t280 = extract<31:24>(v3072)
  t281 = extract<23:16>(v3072)
  t282 = extract<15:8>(v3072)
  t283 = extract<63:56>(v3085)
  t284 = extract<55:48>(v3085)
  t285 = extract<47:40>(v3085)
  t286 = extract<39:32>(v3085)
  t287 = extract<31:24>(v3085)
  t288 = extract<23:16>(v3085)
  t289 = extract<15:8>(v3085)
  t290 = (v6447 - v6454)
  t291 = extract<31:0>(v6471)
  t292 = ((v6469 == 1) ? 0x1 : 0x0)
  t293 = (v6473 & 0x1)
  t294 = (v6544 - v6551)
  t295 = extract<31:0>(v6568)
  t296 = ((v6566 == 1) ? 0x1 : 0x0)
  t297 = (v6631 - v6638)
  t298 = ((v6646 == 1) ? 0x1 : 0x0)
  t299 = extract<31:0>(v6650)
  t300 = (v6570 & extract<31:0>(v6650))
  t301 = (v6661 & v6536)
  t302 = extract<63:56>(v6728)
  t303 = extract<55:48>(v6728)
  t304 = extract<47:40>(v6728)
  t305 = extract<39:32>(v6728)
  t306 = extract<31:24>(v6728)
  t307 = extract<23:16>(v6728)
  t308 = extract<15:8>(v6728)
  t309 = extract<63:56>(v6876)
  t310 = extract<55:48>(v6876)
  t311 = extract<47:40>(v6876)
  t312 = extract<39:32>(v6876)
  t313 = extract<31:24>(v6876)
  t314 = extract<23:16>(v6876)
  t315 = extract<15:8>(v6876)
  t316 = extract<63:56>(v7060)
  t317 = extract<55:48>(v7060)
  t318 = extract<47:40>(v7060)
  t319 = extract<39:32>(v7060)
  t320 = extract<31:24>(v7060)
  t321 = extract<23:16>(v7060)
  t322 = extract<15:8>(v7060)
  t323 = extract<63:56>(v7217)
  t324 = extract<55:48>(v7217)
  t325 = extract<47:40>(v7217)
  t326 = extract<39:32>(v7217)
  t327 = extract<31:24>(v7217)
  t328 = extract<23:16>(v7217)
  t329 = extract<15:8>(v7217)
  t330 = extract<31:0>(v7277)
  t331 = (v7270 - v7263)
  t332 = (extract<31:0>(v7277) + zext<?>(v7303))
  t333 = (v7309 - (v7293 + zext<?>(v7327)))
  t334 = extract<63:56>(v7494)
  t335 = extract<55:48>(v7494)
  t336 = extract<47:40>(v7494)
  t337 = extract<39:32>(v7494)
  t338 = extract<31:24>(v7494)
  t339 = extract<23:16>(v7494)
  t340 = extract<15:8>(v7494)
  t341 = extract<63:56>(v7856)
  t342 = extract<55:48>(v7856)
  t343 = extract<47:40>(v7856)
  t344 = extract<39:32>(v7856)
  t345 = extract<31:24>(v7856)
  t346 = extract<23:16>(v7856)
  t347 = extract<15:8>(v7856)
  t348 = extract<63:56>(v8173)
  t349 = extract<55:48>(v8173)
  t350 = extract<47:40>(v8173)
  t351 = extract<39:32>(v8173)
  t352 = extract<31:24>(v8173)
  t353 = extract<23:16>(v8173)
  t354 = extract<15:8>(v8173)
  t355 = extract<63:56>(v8308)
  t356 = extract<55:48>(v8308)
  t357 = extract<47:40>(v8308)
  t358 = extract<39:32>(v8308)
  t359 = extract<31:24>(v8308)
  t360 = extract<23:16>(v8308)
  t361 = extract<15:8>(v8308)
  t362 = extract<63:56>(v8370)
  t363 = extract<55:48>(v8370)
  t364 = extract<47:40>(v8370)
  t365 = extract<39:32>(v8370)
  t366 = extract<31:24>(v8370)
  t367 = extract<23:16>(v8370)
  t368 = extract<15:8>(v8370)
  t369 = extract<63:56>(v8399)
  t370 = extract<55:48>(v8399)
  t371 = extract<47:40>(v8399)
  t372 = extract<39:32>(v8399)
  t373 = extract<31:24>(v8399)
  t374 = extract<23:16>(v8399)
  t375 = extract<15:8>(v8399)
  t376 = (v8554 & 0x1)
  t377 = (v8565 & extract<31:0>(v6568))
  t378 = (v8568 & v8557)
  t379 = extract<31:0>(v8594)
  t380 = (v8631 - 0x7912447f)
  t381 = (v8634 - 0x6edbb81)
  t382 = (v8651 * v8576)
  t383 = (v8660 + 0x80000000)
  t384 = extract<31:24>(v8665)
  t385 = extract<23:16>(v8665)
  t386 = extract<15:8>(v8665)
  t387 = (extract<31:0>(v8769) - 0xc689a36c)
  t388 = (v8776 - 0x39765c94)
  t389 = (v8793 * v8576)
  t390 = extract<31:24>(v8802)
  t391 = extract<23:16>(v8802)
  t392 = extract<15:8>(v8802)
  t393 = extract<7:0>(v8802)
  t394 = extract<7:0>(v8989)
  t395 = (0x2 * extract<7:0>(v8989))
  t396 = (0x3 * extract<7:0>(v8989))
  t397 = (0x4 * extract<7:0>(v8989))
  t398 = (0x5 * extract<7:0>(v8989))
  t399 = (0x6 * extract<7:0>(v8989))
  t400 = (0x7 * extract<7:0>(v8989))
  t401 = (0x8 * extract<7:0>(v8989))
  t402 = (0x9 * extract<7:0>(v8989))
  t403 = (0xa * extract<7:0>(v8989))
  t404 = (0xb * extract<7:0>(v8989))
  t405 = (0xc * extract<7:0>(v8989))
  t406 = (0xd * extract<7:0>(v8989))
  t407 = (0xe * extract<7:0>(v8989))
  t408 = (0xf * extract<7:0>(v8989))
  t409 = (0x10 * extract<7:0>(v8989))
  t410 = (0x11 * extract<7:0>(v8989))
  t411 = (0x12 * extract<7:0>(v8989))
  t412 = (0x13 * extract<7:0>(v8989))
  t413 = (0x14 * extract<7:0>(v8989))
  t414 = (0x15 * extract<7:0>(v8989))
  t415 = (0x16 * extract<7:0>(v8989))
  t416 = (0x17 * extract<7:0>(v8989))
  t417 = (0x18 * extract<7:0>(v8989))
  t418 = (0x19 * extract<7:0>(v8989))
  t419 = (0x1a * extract<7:0>(v8989))
  t420 = (0x1b * extract<7:0>(v8989))
  t421 = (0x1c * extract<7:0>(v8989))
  t422 = (0x1d * extract<7:0>(v8989))
  t423 = (0x1e * extract<7:0>(v8989))
  t424 = (0x1f * extract<7:0>(v8989))
  t425 = (0x20 * extract<7:0>(v8989))
  t426 = (0x21 * extract<7:0>(v8989))
  t427 = (0x22 * extract<7:0>(v8989))
  t428 = (0x23 * extract<7:0>(v8989))
  t429 = (0x24 * extract<7:0>(v8989))
  t430 = (0x25 * extract<7:0>(v8989))
  t431 = (0x26 * extract<7:0>(v8989))
  t432 = (0x27 * extract<7:0>(v8989))
  t433 = (0x28 * extract<7:0>(v8989))
  t434 = (0x29 * extract<7:0>(v8989))
  t435 = (0x2a * extract<7:0>(v8989))
  t436 = (0x2b * extract<7:0>(v8989))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140078271: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422ceae9: mov rbp, rsp
    rbp = v2770;

    // 0x1422ceaf3: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1422ceb02: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1422ceb14: imul rax, rcx
    rax = t1;

    // 0x1422ceb18: mov rdx, rax
    rdx = v2809;

    // 0x1422ceb2c: mov rax, rcx
    rax = v2792;

    // 0x1422ceb2f: imul rax, rsi
    rax = t2;

    // 0x1422ceb33: mov rsi, rax
    rsi = v2830;

    // 0x1422ceb64: mov r8, rcx
    r8 = v2889;

    // 0x1422ceb6b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1422ceba9: add rax, rsi
    rax = t3;

    // 0x1422cebac: imul rax, r8
    rax = v2967;

    // 0x1422cebb0: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1422cebbb: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1422cebc4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1422cebd0: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1422cebdf: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1422cebeb: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1422cebfa: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1422cec02: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1422cec11: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1422cec1d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1422cec2f: mov rax, r9
    rax = v3057;

    // 0x1422ced43: mov rdx, r14
    rdx = v3562;

    // 0x1422ced46: xor rdx, rax
    rdx = v3569;

    // 0x1422ced4d: mov rcx, rdx
    rcx = v3580;

    // 0x1422ced54: mov r9, rdx
    r9 = v3580;

    // 0x1422ced6b: mov rsi, r14
    rsi = v3562;

    // 0x1422ced6e: xor rsi, rdx
    rsi = v3616;

    // 0x1422ced75: mov rcx, rsi
    rcx = v3627;

    // 0x1422ced7c: mov rdi, rsi
    rdi = v3627;

    // 0x1422cedb4: mov rsi, r14
    rsi = v3562;

    // 0x1422cedbb: xor rsi, rax
    rsi = v3707;

    // 0x1422cedc2: mov rcx, rsi
    rcx = v3729;

    // 0x1422cedc9: mov rdi, rsi
    rdi = v3729;

    // 0x1422cedf3: or rdx, rcx
    rdx = v3778;

    // 0x1422cee03: xor r14, rdx
    r14 = v3812;

    // 0x1422cee0a: mov rcx, r14
    rcx = v3821;

    // 0x1422cee11: mov rdi, r14
    rdi = v3821;

    // 0x1422cee43: imul r13, rcx
    r13 = v2957;

    // 0x1422cee47: mov rdi, rcx
    rdi = v3892;

    // 0x1422cee51: mov rcx, r14
    rcx = v3905;

    // 0x1422cee5e: mov rax, rcx
    rax = v3911;

    // 0x1422cee67: mov r11, qword ptr [rbp - 0x70]
    r11 = v2889;

    // 0x1422cee6b: imul rax, r11
    rax = v3921;

    // 0x1422cee84: mov r13, qword ptr [rbp - 0x28]
    r13 = v2805;

    // 0x1422cee9c: imul rdx, rdi
    rdx = v3977;

    // 0x1422ceea4: mov rax, rcx
    rax = v3911;

    // 0x1422ceead: imul rax, r11
    rax = v4002;

    // 0x1422ceed0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3031;

    // 0x1422ceed4: mov rax, rbx
    rax = v4054;

    // 0x1422ceef7: imul rsi, r15
    rsi = v4085;

    // 0x1422cef2b: imul rax, r15
    rax = v4140;

    // 0x1422cef42: mov rdx, rbx
    rdx = v4054;

    // 0x1422cef58: mov r8, rdx
    r8 = v4178;

    // 0x1422cef78: imul rdx, rdi
    rdx = v4207;

    // 0x1422cef85: imul rcx, r11
    rcx = v4244;

    // 0x1422cefa0: mov rdi, rcx
    rdi = v4293;

    // 0x1422cefa3: mov rcx, qword ptr [rbp - 8]
    rcx = v3057;

    // 0x1422cefa7: mov rax, rcx
    rax = v4303;

    // 0x1422cefd7: add rcx, rdx
    rcx = v4316;

    // 0x1422cefda: imul rdi, r15
    rdi = v4301;

    // 0x1422cf016: mov r14, rcx
    r14 = v4335;

    // 0x1422cf01d: mov rdx, rcx
    rdx = v4335;

    // 0x1422cf061: mov r14, rcx
    r14 = v4335;

    // 0x1422cf0d3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2904;

    // 0x1422cf0fe: imul rcx, r15
    rcx = v4757;

    // 0x1422cf11f: mov rcx, rax
    rcx = v4817;

    // 0x1422cf138: imul rax, rcx
    rax = v4829;

    // 0x1422cf14c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3562;

    // 0x1422cf150: xor rdx, rax
    rdx = v4868;

    // 0x1422cf157: mov rcx, rdx
    rcx = v4879;

    // 0x1422cf15e: mov rsi, rdx
    rsi = v4879;

    // 0x1422cf189: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4041;

    // 0x1422cf190: mov r8, r10
    r8 = v4938;

    // 0x1422cf193: xor r8, rsi
    r8 = v4936;

    // 0x1422cf19a: mov rcx, r8
    rcx = v4949;

    // 0x1422cf1a1: mov rdx, r8
    rdx = v4949;

    // 0x1422cf1a8: shr rdx, cl
    rdx = v4964;

    // 0x1422cf1b5: mov r9, r10
    r9 = v4938;

    // 0x1422cf1b8: mov rbx, r10
    rbx = v4938;

    // 0x1422cf1bb: xor r9, rdi
    r9 = v4978;

    // 0x1422cf1c2: mov rcx, r9
    rcx = v4991;

    // 0x1422cf1c9: mov r10, r9
    r10 = v4991;

    // 0x1422cf1fb: mov r8, rbx
    r8 = v4982;

    // 0x1422cf1fe: xor r8, rsi
    r8 = v5058;

    // 0x1422cf205: mov rcx, r8
    rcx = v5069;

    // 0x1422cf20c: mov r9, r8
    r9 = v5069;

    // 0x1422cf22d: imul rax, qword ptr [rbp - 0x78]
    rax = v4928;

    // 0x1422cf245: mov r8, rbx
    r8 = v4982;

    // 0x1422cf248: xor r8, rdi
    r8 = v5145;

    // 0x1422cf24f: mov rcx, r8
    rcx = v5156;

    // 0x1422cf256: mov r9, r8
    r9 = v5156;

    // 0x1422cf27d: mov r10, rdi
    r10 = v5220;

    // 0x1422cf28a: mov r8, rbx
    r8 = v4982;

    // 0x1422cf28d: xor r8, rdi
    r8 = v5224;

    // 0x1422cf294: mov rcx, r8
    rcx = v5235;

    // 0x1422cf29b: mov r9, r8
    r9 = v5235;

    // 0x1422cf2a2: shr r9, cl
    r9 = v5250;

    // 0x1422cf2a8: mov rbx, r10
    rbx = v5264;

    // 0x1422cf2d3: mov r8, qword ptr [rbp - 8]
    r8 = v3057;

    // 0x1422cf2d7: mov rdi, r8
    rdi = v5322;

    // 0x1422cf2da: xor rdi, rdx
    rdi = v5320;

    // 0x1422cf2e1: mov rcx, rdi
    rcx = v5333;

    // 0x1422cf2e8: mov rsi, rdi
    rsi = v5333;

    // 0x1422cf2f6: add r10, rax
    r10 = v5125;

    // 0x1422cf30a: mov rdi, r8
    rdi = v5322;

    // 0x1422cf30d: xor rdi, rdx
    rdi = v5385;

    // 0x1422cf314: mov rcx, rdi
    rcx = v5396;

    // 0x1422cf31b: mov rax, rdi
    rax = v5396;

    // 0x1422cf32f: mov r15, qword ptr [rbp - 0x70]
    r15 = v2889;

    // 0x1422cf347: imul rdx, rcx
    rdx = v5460;

    // 0x1422cf34b: mov r13, rdx
    r13 = v5468;

    // 0x1422cf36d: mov rdi, r8
    rdi = v5322;

    // 0x1422cf370: mov r12, r8
    r12 = v5322;

    // 0x1422cf373: xor rdi, rsi
    rdi = v5500;

    // 0x1422cf37a: mov rcx, rdi
    rcx = v5513;

    // 0x1422cf381: mov r8, rdi
    r8 = v5513;

    // 0x1422cf3b5: mov r8, r12
    r8 = v5504;

    // 0x1422cf3b8: xor r8, rdi
    r8 = v5586;

    // 0x1422cf3bf: mov rcx, r8
    rcx = v5597;

    // 0x1422cf3c6: mov r9, r8
    r9 = v5597;

    // 0x1422cf3d0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4264;

    // 0x1422cf3d4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4343;

    // 0x1422cf40c: mov r9, rcx
    r9 = v5677;

    // 0x1422cf419: mov rdi, r12
    rdi = v5504;

    // 0x1422cf41c: xor rdi, rsi
    rdi = v5686;

    // 0x1422cf423: mov rcx, rdi
    rcx = v5697;

    // 0x1422cf42a: mov r8, rdi
    r8 = v5697;

    // 0x1422cf44c: mov rdx, r8
    rdx = v5755;

    // 0x1422cf45f: mov r8, r11
    r8 = v5671;

    // 0x1422cf462: xor r8, rsi
    r8 = v5791;

    // 0x1422cf469: mov rcx, r8
    rcx = v5802;

    // 0x1422cf470: mov rax, r8
    rax = v5802;

    // 0x1422cf498: mov rsi, r11
    rsi = v5671;

    // 0x1422cf49b: xor rsi, rdx
    rsi = v5852;

    // 0x1422cf4a2: mov rcx, rsi
    rcx = v5863;

    // 0x1422cf4a9: mov r8, rsi
    r8 = v5863;

    // 0x1422cf4e6: mov rsi, r11
    rsi = v5671;

    // 0x1422cf4e9: xor rsi, rdx
    rsi = v5942;

    // 0x1422cf4f0: mov rcx, rsi
    rcx = v5953;

    // 0x1422cf4f7: mov r8, rsi
    r8 = v5953;

    // 0x1422cf536: mov r9, r11
    r9 = v5671;

    // 0x1422cf540: mov r8, r11
    r8 = v5671;

    // 0x1422cf543: xor r8, rsi
    r8 = v6037;

    // 0x1422cf54a: mov rcx, r8
    rcx = v6061;

    // 0x1422cf551: mov r11, r8
    r11 = v6061;

    // 0x1422cf586: mov r11, rsi
    r11 = v6138;

    // 0x1422cf597: mov rsi, r9
    rsi = v6039;

    // 0x1422cf59a: xor rsi, rdx
    rsi = v6158;

    // 0x1422cf5a1: mov rcx, rsi
    rcx = v6169;

    // 0x1422cf5a8: mov r8, rsi
    r8 = v6169;

    // 0x1422cf5c3: mov rax, r8
    rax = v6209;

    // 0x1422cf5c9: mov rcx, r13
    rcx = v5472;

    // 0x1422cf5d6: sub rax, rdi
    rax = v6250;

    // 0x1422cf5e6: imul r13, r11
    r13 = v6268;

    // 0x1422cf5ea: lea rax, [rcx + rdi]
    rax = v6237;

    // 0x1422cf603: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3072;

    // 0x1422cf607: mov r14, rdx
    r14 = v6305;

    // 0x1422cf60a: xor r14, rbx
    r14 = t4;

    // 0x1422cf60d: imul r14, rbx
    r14 = t5;

    // 0x1422cf611: mov rcx, r14
    rcx = v6316;

    // 0x1422cf614: shr rcx, 0x3c
    rcx = t6;

    // 0x1422cf618: mov rax, r14
    rax = v6316;

    // 0x1422cf61b: shr rax, 0x20
    rax = t7;

    // 0x1422cf61f: shr rax, cl
    rax = t8;

    // 0x1422cf62f: xor rax, r14
    rax = t9;

    // 0x1422cf632: imul rax, rbx
    rax = t10;

    // 0x1422cf640: mov rbx, rdx
    rbx = v6305;

    // 0x1422cf643: xor rbx, r8
    rbx = t11;

    // 0x1422cf646: imul rbx, r8
    rbx = t12;

    // 0x1422cf64a: mov rcx, rbx
    rcx = v6377;

    // 0x1422cf64d: shr rcx, 0x3c
    rcx = t13;

    // 0x1422cf651: mov r14, rbx
    r14 = v6377;

    // 0x1422cf654: shr r14, 0x20
    r14 = t14;

    // 0x1422cf658: shr r14, cl
    r14 = t15;

    // 0x1422cf65b: xor r14, rbx
    r14 = t16;

    // 0x1422cf65e: imul r14, r8
    r14 = t17;

    // 0x1422cf662: mov r11, qword ptr [rbp - 0x28]
    r11 = v2805;

    // 0x1422cf669: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4039;

    // 0x1422cf67a: imul rsi, rcx
    rsi = v6347;

    // 0x1422cf67e: xor r14, rax
    r14 = t18;

    // 0x1422cf690: sete bl
    rbx = t19;

    // 0x1422cf693: mov r12d, ebx
    r12 = t20;

    // 0x1422cf6a6: mov rbx, rdx
    rbx = v6305;

    // 0x1422cf6a9: xor rbx, r8
    rbx = t21;

    // 0x1422cf6ac: imul rbx, r8
    rbx = t22;

    // 0x1422cf6b0: mov rcx, rbx
    rcx = v6494;

    // 0x1422cf6b3: shr rcx, 0x3c
    rcx = t23;

    // 0x1422cf6b7: mov r14, rbx
    r14 = v6494;

    // 0x1422cf6ba: shr r14, 0x20
    r14 = t24;

    // 0x1422cf6be: shr r14, cl
    r14 = t25;

    // 0x1422cf6c1: xor r14, rbx
    r14 = t26;

    // 0x1422cf6c4: imul r14, r8
    r14 = t27;

    // 0x1422cf6c8: mov r8d, r12d
    r8 = t20;

    // 0x1422cf6cb: and r8d, r15d
    r8 = t28;

    // 0x1422cf6ce: xor r14, rax
    r14 = t29;

    // 0x1422cf6e0: sete bl
    rbx = t30;

    // 0x1422cf6e3: mov r15d, ebx
    r15 = t31;

    // 0x1422cf6f6: mov r14, rdx
    r14 = v6305;

    // 0x1422cf6f9: xor r14, rbx
    r14 = t32;

    // 0x1422cf6fc: imul r14, rbx
    r14 = t33;

    // 0x1422cf700: mov rcx, r14
    rcx = v6591;

    // 0x1422cf703: shr rcx, 0x3c
    rcx = t34;

    // 0x1422cf707: mov r12, r14
    r12 = v6591;

    // 0x1422cf70a: shr r12, 0x20
    r12 = t35;

    // 0x1422cf70e: shr r12, cl
    r12 = t36;

    // 0x1422cf711: xor r12, r14
    r12 = t37;

    // 0x1422cf714: imul r12, rbx
    r12 = t38;

    // 0x1422cf718: xor r12, rax
    r12 = t39;

    // 0x1422cf72d: sete cl
    rcx = t40;

    // 0x1422cf736: mov r9d, r15d
    r9 = t31;

    // 0x1422cf739: and r9d, ecx
    r9 = t41;

    // 0x1422cf73c: and r9d, r8d
    r9 = t42;

    // 0x1422cf73f: mov rbx, r9
    rbx = v6670;

    // 0x1422cf74c: xor rdx, r8
    rdx = t43;

    // 0x1422cf74f: imul rdx, r8
    rdx = t44;

    // 0x1422cf753: mov rcx, rdx
    rcx = v6688;

    // 0x1422cf756: shr rcx, 0x3c
    rcx = t45;

    // 0x1422cf75a: mov r9, rdx
    r9 = v6688;

    // 0x1422cf75d: shr r9, 0x20
    r9 = t46;

    // 0x1422cf761: shr r9, cl
    r9 = t47;

    // 0x1422cf764: xor r9, rdx
    r9 = t48;

    // 0x1422cf767: imul r9, r8
    r9 = t49;

    // 0x1422cf76b: xor r9, rax
    r9 = t50;

    // 0x1422cf775: mov rax, r9
    rax = v6728;

    // 0x1422cf778: sub rax, r10
    rax = t51;

    // 0x1422cf77b: sub rax, qword ptr [rbp - 0xc8]
    rax = t52;

    // 0x1422cf782: sub rax, rdi
    rax = v6756;

    // 0x1422cf785: sub rax, r13
    rax = t53;

    // 0x1422cf788: sub rax, rsi
    rax = t54;

    // 0x1422cf795: add rdi, rax
    rdi = t55;

    // 0x1422cf7b6: mov r15, r11
    r15 = v6417;

    // 0x1422cf7c2: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3943;

    // 0x1422cf7c9: mov rdx, r12
    rdx = v6859;

    // 0x1422cf7cf: mov r11, rbx
    r11 = v6677;

    // 0x1422cf7d2: imul rdi, rbx
    rdi = t56;

    // 0x1422cf7d6: add r9, rdi
    r9 = t57;

    // 0x1422cf7dd: mov r8, qword ptr [rbp - 0x68]
    r8 = v2992;

    // 0x1422cf7e1: sub r8, rdx
    r8 = v6895;

    // 0x1422cf7e4: mov rax, qword ptr [rbp - 0x20]
    rax = v5726;

    // 0x1422cf7e8: or rax, qword ptr [rbp - 0x18]
    rax = v5440;

    // 0x1422cf7ef: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3870;

    // 0x1422cf7f6: or rcx, qword ptr [rbp - 0x100]
    rcx = v3778;

    // 0x1422cf801: or rax, r13
    rax = v6907;

    // 0x1422cf804: or rax, qword ptr [rbp - 0x50]
    rax = v6932;

    // 0x1422cf808: or rax, qword ptr [rbp - 0x38]
    rax = v6939;

    // 0x1422cf80c: mov rbx, rax
    rbx = v6946;

    // 0x1422cf80f: mov r14, qword ptr [rbp - 0x40]
    r14 = v6138;

    // 0x1422cf816: mov rcx, rbx
    rcx = v6957;

    // 0x1422cf81d: imul rcx, r8
    rcx = v6897;

    // 0x1422cf82e: sub rsi, rdx
    rsi = v6983;

    // 0x1422cf831: sub rsi, rcx
    rsi = t58;

    // 0x1422cf83e: add rdi, rsi
    rdi = t59;

    // 0x1422cf841: add rdx, rcx
    rdx = v6977;

    // 0x1422cf844: mov rsi, r8
    rsi = v6897;

    // 0x1422cf84a: mov r8, qword ptr [rbp - 0x30]
    r8 = v6430;

    // 0x1422cf84e: imul rdi, r8
    rdi = v7008;

    // 0x1422cf852: add rdx, rdi
    rdx = t60;

    // 0x1422cf855: sub rsi, rdi
    rsi = t61;

    // 0x1422cf858: imul rsi, r11
    rsi = t62;

    // 0x1422cf85c: add rsi, rdx
    rsi = t63;

    // 0x1422cf85f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2673;

    // 0x1422cf86d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3005;

    // 0x1422cf874: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3072;

    // 0x1422cf878: sub rsi, rdx
    rsi = t64;

    // 0x1422cf87b: imul rax, rsi
    rax = v7096;

    // 0x1422cf87f: add rdx, rax
    rdx = t65;

    // 0x1422cf882: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3059;

    // 0x1422cf889: sub rdi, rdx
    rdi = t66;

    // 0x1422cf88c: imul rdi, r14
    rdi = v7118;

    // 0x1422cf89d: sub rcx, rdx
    rcx = t67;

    // 0x1422cf8a0: mov r9, rdx
    r9 = v7108;

    // 0x1422cf8a3: sub rcx, rdi
    rcx = t68;

    // 0x1422cf8b0: add rdx, rcx
    rdx = t69;

    // 0x1422cf8b3: add rax, rdi
    rax = t70;

    // 0x1422cf8b6: sub rsi, rax
    rsi = t71;

    // 0x1422cf8b9: add rdi, r9
    rdi = t72;

    // 0x1422cf8bc: imul rdx, r8
    rdx = v7159;

    // 0x1422cf8c0: mov r14, r8
    r14 = v7034;

    // 0x1422cf8c3: sub rsi, rdx
    rsi = t73;

    // 0x1422cf8c6: add rdi, rdx
    rdi = t74;

    // 0x1422cf8c9: imul rsi, r11
    rsi = t75;

    // 0x1422cf8cd: add rdi, rsi
    rdi = t76;

    // 0x1422cf8d4: mov rax, r12
    rax = v6859;

    // 0x1422cf8d7: mov r8, qword ptr [rbp - 0x118]
    r8 = v3018;

    // 0x1422cf8de: or rax, r8
    rax = v7238;

    // 0x1422cf8e1: lea rcx, [r12 + r8]
    rcx = v7238;

    // 0x1422cf8e5: mov rdx, rcx
    rdx = v7247;

    // 0x1422cf8f5: mov rsi, r8
    rsi = v7238;

    // 0x1422cf8f8: and rsi, rax
    rsi = t77;

    // 0x1422cf8fb: and rdx, rax
    rdx = t78;

    // 0x1422cf8fe: shr r8, 0x2a
    r8 = t79;

    // 0x1422cf909: or edi, r8d
    rdi = t80;

    // 0x1422cf90f: adc r12d, r8d
    r12 = t81;

    // 0x1422cf918: sbb r12d, edi
    r12 = t82;

    // 0x1422cf91b: shl r12, 0x2a
    r12 = t83;

    // 0x1422cf91f: or r12, rcx
    r12 = v7342;

    // 0x1422cf940: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3044;

    // 0x1422cf947: sub rsi, r12
    rsi = t84;

    // 0x1422cf94a: imul rbx, rsi
    rbx = v7388;

    // 0x1422cf94e: sub rdx, r12
    rdx = t85;

    // 0x1422cf951: lea rax, [rbx + r12]
    rax = t86;

    // 0x1422cf955: sub rdx, rbx
    rdx = t87;

    // 0x1422cf958: sub rsi, rbx
    rsi = t88;

    // 0x1422cf95b: imul rdx, r14
    rdx = v7410;

    // 0x1422cf95f: add rax, rdx
    rax = t89;

    // 0x1422cf962: sub rsi, rdx
    rsi = t90;

    // 0x1422cf965: imul rsi, r11
    rsi = t91;

    // 0x1422cf969: mov rbx, r11
    rbx = v6870;

    // 0x1422cf976: mov r9, qword ptr [rbp - 0x58]
    r9 = v3562;

    // 0x1422cf97a: mov rdi, r9
    rdi = v7454;

    // 0x1422cf97d: xor rdi, rdx
    rdi = v7452;

    // 0x1422cf984: mov rcx, rdi
    rcx = v7465;

    // 0x1422cf98b: mov r8, rdi
    r8 = v7465;

    // 0x1422cf995: add rsi, rax
    rsi = t92;

    // 0x1422cf9af: mov rsi, r9
    rsi = v7454;

    // 0x1422cf9b2: xor rsi, rax
    rsi = v7524;

    // 0x1422cf9b9: mov rcx, rsi
    rcx = v7535;

    // 0x1422cf9c0: mov rdi, rsi
    rdi = v7535;

    // 0x1422cf9d1: or r13, qword ptr [rbp - 0x50]
    r13 = v3694;

    // 0x1422cf9e3: mov rcx, qword ptr [rbp - 8]
    rcx = v3057;

    // 0x1422cf9eb: mov r8, rcx
    r8 = v7606;

    // 0x1422cf9ee: mov rdx, rcx
    rdx = v7606;

    // 0x1422cf9f6: mov r12, qword ptr [rbp - 0x38]
    r12 = v5264;

    // 0x1422cf9fa: or r13, r12
    r13 = v7625;

    // 0x1422cf9fd: sub rdx, r8
    rdx = v7614;

    // 0x1422cfa04: add r8, r13
    r8 = v7642;

    // 0x1422cfa07: sub rdi, r8
    rdi = v7608;

    // 0x1422cfa0a: mov r9, qword ptr [rbp - 0x18]
    r9 = v5440;

    // 0x1422cfa12: add r13, rdi
    r13 = v7664;

    // 0x1422cfa15: sub rdx, r13
    rdx = v7634;

    // 0x1422cfa18: mov rax, qword ptr [rbp - 0x10]
    rax = v4719;

    // 0x1422cfa1c: sub rax, r8
    rax = v7684;

    // 0x1422cfa23: sub rax, rdi
    rax = v7686;

    // 0x1422cfa34: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5671;

    // 0x1422cfa3b: mov r8, rsi
    r8 = v7717;

    // 0x1422cfa3e: xor r8, rdi
    r8 = v7715;

    // 0x1422cfa45: mov rcx, r8
    rcx = v7728;

    // 0x1422cfa4c: mov rax, r8
    rax = v7728;

    // 0x1422cfa63: mov rax, rsi
    rax = v7717;

    // 0x1422cfa66: xor rax, r14
    rax = v7764;

    // 0x1422cfa6d: mov rcx, rax
    rcx = v7775;

    // 0x1422cfa74: mov r11, rax
    r11 = v7775;

    // 0x1422cfa8c: mov rax, r15
    rax = v6840;

    // 0x1422cfa93: mov rcx, rax
    rcx = v7835;

    // 0x1422cfaa3: mov r8, qword ptr [rbp - 0x130]
    r8 = v2792;

    // 0x1422cfaaa: imul rax, r8
    rax = t93;

    // 0x1422cfab2: and r8, 0xffffffffffffff00
    r8 = t94;

    // 0x1422cfabc: or rdi, r8
    rdi = t95;

    // 0x1422cfac9: imul r15, rdi
    r15 = t96;

    // 0x1422cfacd: mov r10, qword ptr [rbp - 0x128]
    r10 = v2830;

    // 0x1422cfad4: add r15, r10
    r15 = t97;

    // 0x1422cfad7: imul r15, r9
    r15 = v7895;

    // 0x1422cfadb: mov rsi, r9
    rsi = v7662;

    // 0x1422cfade: sub r10, r15
    r10 = t98;

    // 0x1422cfae1: add rdi, r10
    rdi = t99;

    // 0x1422cfae4: add r10, r8
    r10 = t100;

    // 0x1422cfae7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5726;

    // 0x1422cfafa: sub r10, rdi
    r10 = v7925;

    // 0x1422cfb01: add r10, r8
    r10 = t101;

    // 0x1422cfb0e: imul r9, qword ptr [rbp - 0x78]
    r9 = v7974;

    // 0x1422cfb28: mov rax, qword ptr [rbp - 0x40]
    rax = v6138;

    // 0x1422cfb2c: imul r10, rax
    r10 = v7966;

    // 0x1422cfb30: sub r9, r8
    r9 = v7976;

    // 0x1422cfb40: imul r8, rsi
    r8 = v8021;

    // 0x1422cfb60: sub r9, rsi
    r9 = v8044;

    // 0x1422cfb70: imul rsi, rax
    rsi = v8087;

    // 0x1422cfb78: or rax, rcx
    rax = v8005;

    // 0x1422cfb7f: add r13, rax
    r13 = v8117;

    // 0x1422cfb82: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7696;

    // 0x1422cfb86: sub rcx, rax
    rcx = v8129;

    // 0x1422cfb89: sub rdx, rax
    rdx = v7676;

    // 0x1422cfb8c: mov rax, qword ptr [rbp - 0x30]
    rax = v6430;

    // 0x1422cfb90: imul rcx, rax
    rcx = v8131;

    // 0x1422cfb94: add r13, rcx
    r13 = v8149;

    // 0x1422cfb9a: imul rdx, rbx
    rdx = t102;

    // 0x1422cfb9e: add rdx, r13
    rdx = t103;

    // 0x1422cfba1: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1422cfbb0: add r15, rdi
    r15 = v7903;

    // 0x1422cfbc3: imul r11, rax
    r11 = v8212;

    // 0x1422cfbc7: mov rdx, rax
    rdx = v8147;

    // 0x1422cfbda: mov rdi, rax
    rdi = v8236;

    // 0x1422cfbdd: mov rax, qword ptr [rbp - 0x138]
    rax = v3085;

    // 0x1422cfbe4: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4041;

    // 0x1422cfbeb: sub rax, rsi
    rax = v8246;

    // 0x1422cfbee: mov r8, qword ptr [rbp - 0x68]
    r8 = v6957;

    // 0x1422cfbf2: imul r8, rax
    r8 = v8250;

    // 0x1422cfbf6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7367;

    // 0x1422cfbfa: sub rcx, rsi
    rcx = v8264;

    // 0x1422cfbfd: sub rcx, r8
    rcx = t104;

    // 0x1422cfc00: imul rcx, rdx
    rcx = v8274;

    // 0x1422cfc04: sub rax, r8
    rax = t105;

    // 0x1422cfc07: sub rax, rcx
    rax = t106;

    // 0x1422cfc0a: imul rax, rbx
    rax = t107;

    // 0x1422cfc0e: mov r13, rax
    r13 = v8302;

    // 0x1422cfc11: imul rdi, rbx
    rdi = t108;

    // 0x1422cfc19: or rbx, rdx
    rbx = t109;

    // 0x1422cfc1c: mov rax, qword ptr [rbp - 0x140]
    rax = v2809;

    // 0x1422cfc23: add rax, r15
    rax = t110;

    // 0x1422cfc26: mov r9, qword ptr [rbp - 8]
    r9 = v7856;

    // 0x1422cfc2a: sub r9, r15
    r9 = t111;

    // 0x1422cfc2d: add rax, r10
    rax = t112;

    // 0x1422cfc30: sub r9, r10
    r9 = t113;

    // 0x1422cfc33: imul r9, rbx
    r9 = t114;

    // 0x1422cfc37: add r9, rax
    r9 = t115;

    // 0x1422cfc42: lea rax, [r8 + rsi]
    rax = v8260;

    // 0x1422cfc46: add rax, rcx
    rax = t116;

    // 0x1422cfc49: add r13, rax
    r13 = t117;

    // 0x1422cfc5e: mov rax, qword ptr [rbp - 0xb8]
    rax = v2979;

    // 0x1422cfc6f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2904;

    // 0x1422cfc94: mov rcx, rax
    rcx = v8420;

    // 0x1422cfc9d: mov r15, qword ptr [rbp - 0x18]
    r15 = v5440;

    // 0x1422cfcae: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5726;

    // 0x1422cfcd0: mov eax, dword ptr [rbp - 0x84]
    rax = t118;

    // 0x1422cfcd6: and eax, dword ptr [rbp - 0xa0]
    rax = t119;

    // 0x1422cfcdc: mov r8d, dword ptr [rbp - 0x8c]
    r8 = t120;

    // 0x1422cfce3: and r8d, dword ptr [rbp - 0x88]
    r8 = t121;

    // 0x1422cfcea: and r8d, eax
    r8 = t122;

    // 0x1422cfcfa: add rbx, qword ptr [rbp - 0xd8]
    rbx = t123;

    // 0x1422cfd14: mov ecx, ebx
    rcx = t124;

    // 0x1422cfd16: sub ecx, r13d
    rcx = t125;

    // 0x1422cfd1c: sub ecx, eax
    rcx = t126;

    // 0x1422cfd1e: imul ecx, r8d
    rcx = t127;

    // 0x1422cfd22: add ecx, r13d
    rcx = t128;

    // 0x1422cfd61: shr rbx, 0x20
    rbx = t129;

    // 0x1422cfd65: sub ebx, esi
    rbx = t130;

    // 0x1422cfd6a: sub ebx, r14d
    rbx = t131;

    // 0x1422cfd6d: imul ebx, r8d
    rbx = t132;

    // 0x1422cfd71: add ebx, esi
    rbx = t132;

    // 0x1422cfda2: imul rax, qword ptr [rbp - 0x78]
    rax = v8851;

    // 0x1422cfdab: add rax, qword ptr [rbp - 0x58]
    rax = v8857;

    // 0x1422cfdb3: add rax, qword ptr [rbp - 0x38]
    rax = v8873;

    // 0x1422cfdbe: add rax, qword ptr [rbp - 0x10]
    rax = t133;

    // 0x1422cfdc2: add rax, qword ptr [rbp - 0x60]
    rax = t134;

    // 0x1422cfdd0: add rcx, rax
    rcx = t135;

    // 0x1422cfdda: pop rbp
    rbp = v2057;

    // 0x14040a415: mov rsp, r12
    rsp = v8181;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7060;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7217;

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
    r9 = v7494;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8173;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8370;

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
    rdx = v8399;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040a425: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t136;
    *(uint8_t*)0x7fff001fee4e = t137;
    *(uint8_t*)0x7fff001fee4d = t138;
    *(uint8_t*)0x7fff001fee4c = t139;
    *(uint8_t*)0x7fff001fee4b = t140;
    *(uint8_t*)0x7fff001fee4a = t141;
    *(uint8_t*)0x7fff001fee49 = t142;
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
    *(uint8_t*)0x7fff001fee77 = t143;
    *(uint8_t*)0x7fff001fee76 = t144;
    *(uint8_t*)0x7fff001fee75 = t145;
    *(uint8_t*)0x7fff001fee74 = t146;
    *(uint8_t*)0x7fff001fee73 = t147;
    *(uint8_t*)0x7fff001fee72 = t148;
    *(uint8_t*)0x7fff001fee71 = t149;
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
    *(uint8_t*)0x7fff001fee97 = t150;
    *(uint8_t*)0x7fff001fee96 = t151;
    *(uint8_t*)0x7fff001fee95 = t152;
    *(uint8_t*)0x7fff001fee94 = t153;
    *(uint8_t*)0x7fff001fee93 = t154;
    *(uint8_t*)0x7fff001fee92 = t155;
    *(uint8_t*)0x7fff001fee91 = t156;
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
    *(uint8_t*)0x7fff001feecf = t157;
    *(uint8_t*)0x7fff001feece = t158;
    *(uint8_t*)0x7fff001feecd = t159;
    *(uint8_t*)0x7fff001feecc = t160;
    *(uint8_t*)0x7fff001feecb = t161;
    *(uint8_t*)0x7fff001feeca = t162;
    *(uint8_t*)0x7fff001feec9 = t163;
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
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001fef2f = t171;
    *(uint8_t*)0x7fff001fef2e = t172;
    *(uint8_t*)0x7fff001fef2d = t173;
    *(uint8_t*)0x7fff001fef2c = t174;
    *(uint8_t*)0x7fff001fef2b = t175;
    *(uint8_t*)0x7fff001fef2a = t176;
    *(uint8_t*)0x7fff001fef29 = t177;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t178;
    *(uint8_t*)0x7fff001fef3e = t179;
    *(uint8_t*)0x7fff001fef3d = t180;
    *(uint8_t*)0x7fff001fef3c = t181;
    *(uint8_t*)0x7fff001fef3b = t182;
    *(uint8_t*)0x7fff001fef3a = t183;
    *(uint8_t*)0x7fff001fef39 = t184;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t185;
    *(uint8_t*)0x7fff001fef46 = t186;
    *(uint8_t*)0x7fff001fef45 = t187;
    *(uint8_t*)0x7fff001fef44 = t188;
    *(uint8_t*)0x7fff001fef43 = t189;
    *(uint8_t*)0x7fff001fef42 = t190;
    *(uint8_t*)0x7fff001fef41 = t191;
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
    *(uint8_t*)0x7fff001fef67 = t192;
    *(uint8_t*)0x7fff001fef66 = t193;
    *(uint8_t*)0x7fff001fef65 = t194;
    *(uint8_t*)0x7fff001fef64 = t195;
    *(uint8_t*)0x7fff001fef63 = t196;
    *(uint8_t*)0x7fff001fef62 = t197;
    *(uint8_t*)0x7fff001fef61 = t198;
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
    *(uint8_t*)0x7fff001fef97 = t199;
    *(uint8_t*)0x7fff001fef96 = t200;
    *(uint8_t*)0x7fff001fef95 = t201;
    *(uint8_t*)0x7fff001fef94 = t202;
    *(uint8_t*)0x7fff001fef93 = t203;
    *(uint8_t*)0x7fff001fef92 = t204;
    *(uint8_t*)0x7fff001fef91 = t205;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t206;
    *(uint8_t*)0x7fff001fef9e = t207;
    *(uint8_t*)0x7fff001fef9d = t208;
    *(uint8_t*)0x7fff001fef9c = t209;
    *(uint8_t*)0x7fff001fef9b = t210;
    *(uint8_t*)0x7fff001fef9a = t211;
    *(uint8_t*)0x7fff001fef99 = t212;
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
    *(uint8_t*)0x7fff001fefb7 = t213;
    *(uint8_t*)0x7fff001fefb6 = t214;
    *(uint8_t*)0x7fff001fefb5 = t215;
    *(uint8_t*)0x7fff001fefb4 = t216;
    *(uint8_t*)0x7fff001fefb3 = t217;
    *(uint8_t*)0x7fff001fefb2 = t218;
    *(uint8_t*)0x7fff001fefb1 = t219;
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

    // 0x1403b7fe1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140078282: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140078293: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422ceae8: push rbp
    *(uint8_t*)0x7fff001fee37 = t192;
    *(uint8_t*)0x7fff001fee36 = t193;
    *(uint8_t*)0x7fff001fee35 = t194;
    *(uint8_t*)0x7fff001fee34 = t195;
    *(uint8_t*)0x7fff001fee33 = t196;
    *(uint8_t*)0x7fff001fee32 = t197;
    *(uint8_t*)0x7fff001fee31 = t198;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422ceafb: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t220;
    *(uint8_t*)0x7fff001fed06 = t221;
    *(uint8_t*)0x7fff001fed05 = t222;
    *(uint8_t*)0x7fff001fed04 = t223;
    *(uint8_t*)0x7fff001fed03 = t224;
    *(uint8_t*)0x7fff001fed02 = t225;
    *(uint8_t*)0x7fff001fed01 = t226;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x1422ceb1b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t227;
    *(uint8_t*)0x7fff001fecf6 = t228;
    *(uint8_t*)0x7fff001fecf5 = t229;
    *(uint8_t*)0x7fff001fecf4 = t230;
    *(uint8_t*)0x7fff001fecf3 = t231;
    *(uint8_t*)0x7fff001fecf2 = t232;
    *(uint8_t*)0x7fff001fecf1 = t233;
    *(uint64_t*)0x7fff001fecf0 = v2809;

    // 0x1422ceb36: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t234;
    *(uint8_t*)0x7fff001fed0e = t235;
    *(uint8_t*)0x7fff001fed0d = t236;
    *(uint8_t*)0x7fff001fed0c = t237;
    *(uint8_t*)0x7fff001fed0b = t238;
    *(uint8_t*)0x7fff001fed0a = t239;
    *(uint8_t*)0x7fff001fed09 = t240;
    *(uint64_t*)0x7fff001fed08 = v2830;

    // 0x1422ceb47: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x83fa5d02bcb0bc33;

    // 0x1422ceb5a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x83fa5d02bcb0bc34;

    // 0x1422ceb5d: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1422ceb67: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2889;

    // 0x1422ceb73: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2904;

    // 0x1422ceb81: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2919;

    // 0x1422cebb4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x9c;
    *(uint8_t*)0x7fff001fed7e = 0xc9;
    *(uint8_t*)0x7fff001fed7d = 0xf6;
    *(uint8_t*)0x7fff001fed7c = 0x77;
    *(uint8_t*)0x7fff001fed7b = 0xb3;
    *(uint8_t*)0x7fff001fed7a = 0x64;
    *(uint8_t*)0x7fff001fed79 = 0x42;
    *(uint64_t*)0x7fff001fed78 = v2979;

    // 0x1422cebc0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t241;
    *(uint8_t*)0x7fff001fedce = t242;
    *(uint8_t*)0x7fff001fedcd = t243;
    *(uint8_t*)0x7fff001fedcc = t244;
    *(uint8_t*)0x7fff001fedcb = t245;
    *(uint8_t*)0x7fff001fedca = t246;
    *(uint8_t*)0x7fff001fedc9 = t247;
    *(uint64_t*)0x7fff001fedc8 = v2992;

    // 0x1422cebc9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t248;
    *(uint8_t*)0x7fff001fed2e = t249;
    *(uint8_t*)0x7fff001fed2d = t250;
    *(uint8_t*)0x7fff001fed2c = t251;
    *(uint8_t*)0x7fff001fed2b = t252;
    *(uint8_t*)0x7fff001fed2a = t253;
    *(uint8_t*)0x7fff001fed29 = t254;
    *(uint64_t*)0x7fff001fed28 = v3005;

    // 0x1422cebd8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t255;
    *(uint8_t*)0x7fff001fed1e = t256;
    *(uint8_t*)0x7fff001fed1d = t257;
    *(uint8_t*)0x7fff001fed1c = t258;
    *(uint8_t*)0x7fff001fed1b = t259;
    *(uint8_t*)0x7fff001fed1a = t260;
    *(uint8_t*)0x7fff001fed19 = t261;
    *(uint64_t*)0x7fff001fed18 = v3018;

    // 0x1422cebe7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3031;

    // 0x1422cebf3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t262;
    *(uint8_t*)0x7fff001fed16 = t263;
    *(uint8_t*)0x7fff001fed15 = t264;
    *(uint8_t*)0x7fff001fed14 = t265;
    *(uint8_t*)0x7fff001fed13 = t266;
    *(uint8_t*)0x7fff001fed12 = t267;
    *(uint8_t*)0x7fff001fed11 = t268;
    *(uint64_t*)0x7fff001fed10 = v3044;

    // 0x1422cec0a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t269;
    *(uint8_t*)0x7fff001fed26 = t270;
    *(uint8_t*)0x7fff001fed25 = t271;
    *(uint8_t*)0x7fff001fed24 = t272;
    *(uint8_t*)0x7fff001fed23 = t273;
    *(uint8_t*)0x7fff001fed22 = t274;
    *(uint8_t*)0x7fff001fed21 = t275;
    *(uint64_t*)0x7fff001fed20 = v3059;

    // 0x1422cec19: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t276;
    *(uint8_t*)0x7fff001fedee = t277;
    *(uint8_t*)0x7fff001feded = t278;
    *(uint8_t*)0x7fff001fedec = t279;
    *(uint8_t*)0x7fff001fedeb = t280;
    *(uint8_t*)0x7fff001fedea = t281;
    *(uint8_t*)0x7fff001fede9 = t282;
    *(uint64_t*)0x7fff001fede8 = v3072;

    // 0x1422cec25: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t283;
    *(uint8_t*)0x7fff001fecfe = t284;
    *(uint8_t*)0x7fff001fecfd = t285;
    *(uint8_t*)0x7fff001fecfc = t286;
    *(uint8_t*)0x7fff001fecfb = t287;
    *(uint8_t*)0x7fff001fecfa = t288;
    *(uint8_t*)0x7fff001fecf9 = t289;
    *(uint64_t*)0x7fff001fecf8 = v3085;

    // 0x1422cec32: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3057;

    // 0x1422cec58: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1422cec75: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422cec7f: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422cecb5: cmp bx, si
    *(bytes<0>*)<sym> = 0x8001;

    // 0x1422cecd3: cmp cx, si
    *(bytes<0>*)<sym> = 0xe001;

    // 0x1422cecdb: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x1fff;

    // 0x1422cecf1: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ced17: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ced23: cmp si, r12w
    *(bytes<0>*)<sym> = 0x1fff;

    // 0x1422ceda6: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3694;

    // 0x1422cedb7: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3562;

    // 0x1422cedea: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3778;

    // 0x1422cee32: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3870;

    // 0x1422cee73: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3943;

    // 0x1422ceea0: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3903;

    // 0x1422ceebe: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x4bc71ecfa49a5a28;

    // 0x1422ceec9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4041;

    // 0x1422cef0a: mov dword ptr [rsi + r14], edx
    *(uint8_t*)0x7fff001ff02b = 0x80;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x80000000;

    // 0x1422cef3e: mov dword ptr [rax + r14], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x4;
    *(uint32_t*)0x7fff001ff020 = 0x4;

    // 0x1422cef8c: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4264;

    // 0x1422cefde: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4343;

    // 0x1422cf02d: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422cf035: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422cf074: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422cf084: cmp ebx, 0xd6333f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422cf097: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422cf0a4: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422cf0cf: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4719;

    // 0x1422cf0f7: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4039;

    // 0x1422cf276: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe59d36729e042529;

    // 0x1422cf2ab: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v5264;

    // 0x1422cf336: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5440;

    // 0x1422cf35d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa37003944eddb98;

    // 0x1422cf3a4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8be746d1ed3f9f76;

    // 0x1422cf3d8: mov qword ptr [rbx + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x8;
    *(uint8_t*)0x7fff001ff00e = 0xb3;
    *(uint8_t*)0x7fff001ff00d = 0xd6;
    *(uint8_t*)0x7fff001ff00c = 0x33;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0x40;
    *(uint8_t*)0x7fff001ff009 = 0x5e;
    *(uint64_t*)0x7fff001ff008 = v4790;

    // 0x1422cf3f0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcf5e1bfc6f9a36b0;

    // 0x1422cf437: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5726;

    // 0x1422cf445: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0xf2;
    *(uint8_t*)0x7fff001fed3e = 0xb6;
    *(uint8_t*)0x7fff001fed3d = 0xf4;
    *(uint8_t*)0x7fff001fed3c = 0xa3;
    *(uint8_t*)0x7fff001fed3b = 0x17;
    *(uint8_t*)0x7fff001fed3a = 0xc3;
    *(uint8_t*)0x7fff001fed39 = 0x8c;
    *(uint64_t*)0x7fff001fed38 = v5755;

    // 0x1422cf4cd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422cf4d6: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x1422cf51d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422cf526: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x1;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x1422cf539: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5671;

    // 0x1422cf56f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422cf57a: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x1422cf589: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6138;

    // 0x1422cf5bc: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x3;
    *(uint8_t*)0x7fff001fed56 = 0xdf;
    *(uint8_t*)0x7fff001fed55 = 0xf2;
    *(uint8_t*)0x7fff001fed54 = 0xb5;
    *(uint8_t*)0x7fff001fed53 = 0xb5;
    *(uint8_t*)0x7fff001fed52 = 0xd6;
    *(uint8_t*)0x7fff001fed51 = 0xd2;
    *(uint64_t*)0x7fff001fed50 = v6209;

    // 0x1422cf5cc: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0xb7;
    *(uint8_t*)0x7fff001fed6e = 0x5c;
    *(uint8_t*)0x7fff001fed6d = 0xa9;
    *(uint8_t*)0x7fff001fed6c = 0x68;
    *(uint8_t*)0x7fff001fed6b = 0xfa;
    *(uint8_t*)0x7fff001fed6a = 0x27;
    *(uint8_t*)0x7fff001fed69 = 0x26;
    *(uint64_t*)0x7fff001fed68 = v5472;

    // 0x1422cf5ee: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6280;

    // 0x1422cf676: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6430;

    // 0x1422cf68d: cmp r14, rcx
    *(bytes<0>*)<sym> = t290;

    // 0x1422cf693: mov r12d, ebx
    *(bytes<0>*)<sym> = t291;

    // 0x1422cf696: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t292;
    *(uint32_t*)0x7fff001feda4 = t291;

    // 0x1422cf6cb: and r8d, r15d
    *(bytes<0>*)<sym> = t293;

    // 0x1422cf6dd: cmp r14, rcx
    *(bytes<0>*)<sym> = t294;

    // 0x1422cf6e3: mov r15d, ebx
    *(bytes<0>*)<sym> = t295;

    // 0x1422cf6e6: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = t296;
    *(uint32_t*)0x7fff001feda8 = t295;

    // 0x1422cf725: cmp r12, rcx
    *(bytes<0>*)<sym> = t297;

    // 0x1422cf730: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t298;
    *(uint32_t*)0x7fff001fedac = t299;

    // 0x1422cf739: and r9d, ecx
    *(bytes<0>*)<sym> = t300;

    // 0x1422cf73c: and r9d, r8d
    *(bytes<0>*)<sym> = t301;

    // 0x1422cf76e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t302;
    *(uint8_t*)0x7fff001fed5e = t303;
    *(uint8_t*)0x7fff001fed5d = t304;
    *(uint8_t*)0x7fff001fed5c = t305;
    *(uint8_t*)0x7fff001fed5b = t306;
    *(uint8_t*)0x7fff001fed5a = t307;
    *(uint8_t*)0x7fff001fed59 = t308;
    *(uint64_t*)0x7fff001fed58 = v6728;

    // 0x1422cf7d9: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t309;
    *(uint8_t*)0x7fff001fedd6 = t310;
    *(uint8_t*)0x7fff001fedd5 = t311;
    *(uint8_t*)0x7fff001fedd4 = t312;
    *(uint8_t*)0x7fff001fedd3 = t313;
    *(uint8_t*)0x7fff001fedd2 = t314;
    *(uint8_t*)0x7fff001fedd1 = t315;
    *(uint64_t*)0x7fff001fedd0 = v6876;

    // 0x1422cf819: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6957;

    // 0x1422cf866: mov qword ptr [r10], r9
    *(uint8_t*)0x7fff001fee47 = t309;
    *(uint8_t*)0x7fff001fee46 = t310;
    *(uint8_t*)0x7fff001fee45 = t311;
    *(uint8_t*)0x7fff001fee44 = t312;
    *(uint8_t*)0x7fff001fee43 = t313;
    *(uint8_t*)0x7fff001fee42 = t314;
    *(uint8_t*)0x7fff001fee41 = t315;
    *(uint64_t*)0x7fff001fee40 = v6876;

    // 0x1422cf869: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
    *(uint64_t*)0x7fff001fee48 = v7060;

    // 0x1422cf8d0: mov qword ptr [r10 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
    *(uint64_t*)0x7fff001fee70 = v7217;

    // 0x1422cf909: or edi, r8d
    *(bytes<0>*)<sym> = t330;

    // 0x1422cf90c: cmp rdx, rsi
    *(bytes<0>*)<sym> = t331;

    // 0x1422cf90f: adc r12d, r8d
    *(bytes<0>*)<sym> = t332;

    // 0x1422cf915: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7270;

    // 0x1422cf918: sbb r12d, edi
    *(bytes<0>*)<sym> = t333;

    // 0x1422cf93c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7367;

    // 0x1422cf998: mov qword ptr [r10 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v7494;

    // 0x1422cfa26: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7696;

    // 0x1422cfaae: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t341;
    *(uint8_t*)0x7fff001fee2e = t342;
    *(uint8_t*)0x7fff001fee2d = t343;
    *(uint8_t*)0x7fff001fee2c = t344;
    *(uint8_t*)0x7fff001fee2b = t345;
    *(uint8_t*)0x7fff001fee2a = t346;
    *(uint8_t*)0x7fff001fee29 = t347;
    *(uint64_t*)0x7fff001fee28 = v7856;

    // 0x1422cfb24: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7990;

    // 0x1422cfb44: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x48;
    *(uint8_t*)0x7fff001fede6 = 0xa3;
    *(uint8_t*)0x7fff001fede5 = 0x56;
    *(uint8_t*)0x7fff001fede4 = 0x97;
    *(uint8_t*)0x7fff001fede3 = 0x5;
    *(uint8_t*)0x7fff001fede2 = 0xd2;
    *(uint8_t*)0x7fff001fede1 = 0x4b;
    *(uint64_t*)0x7fff001fede0 = v8029;

    // 0x1422cfb5c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8062;

    // 0x1422cfb74: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x1f;
    *(uint8_t*)0x7fff001fee0e = 0x57;
    *(uint8_t*)0x7fff001fee0d = 0x6f;
    *(uint8_t*)0x7fff001fee0c = 0x12;
    *(uint8_t*)0x7fff001fee0b = 0x9e;
    *(uint8_t*)0x7fff001fee0a = 0x11;
    *(uint8_t*)0x7fff001fee09 = 0x68;
    *(uint64_t*)0x7fff001fee08 = v8095;

    // 0x1422cfba8: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t348;
    *(uint8_t*)0x7fff001fef36 = t349;
    *(uint8_t*)0x7fff001fef35 = t350;
    *(uint8_t*)0x7fff001fef34 = t351;
    *(uint8_t*)0x7fff001fef33 = t352;
    *(uint8_t*)0x7fff001fef32 = t353;
    *(uint8_t*)0x7fff001fef31 = t354;
    *(uint64_t*)0x7fff001fef30 = v8173;

    // 0x1422cfc15: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
    *(uint64_t*)0x7fff001fee20 = v8308;

    // 0x1422cfc3a: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t362;
    *(uint8_t*)0x7fff001fef46 = t363;
    *(uint8_t*)0x7fff001fef45 = t364;
    *(uint8_t*)0x7fff001fef44 = t365;
    *(uint8_t*)0x7fff001fef43 = t366;
    *(uint8_t*)0x7fff001fef42 = t367;
    *(uint8_t*)0x7fff001fef41 = t368;
    *(uint64_t*)0x7fff001fef40 = v8370;

    // 0x1422cfc4c: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t369;
    *(uint8_t*)0x7fff001fefb6 = t370;
    *(uint8_t*)0x7fff001fefb5 = t371;
    *(uint8_t*)0x7fff001fefb4 = t372;
    *(uint8_t*)0x7fff001fefb3 = t373;
    *(uint8_t*)0x7fff001fefb2 = t374;
    *(uint8_t*)0x7fff001fefb1 = t375;
    *(uint64_t*)0x7fff001fefb0 = v8399;

    // 0x1422cfc76: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x9c;
    *(uint8_t*)0x7fff001fee2e = 0xc9;
    *(uint8_t*)0x7fff001fee2d = 0xf6;
    *(uint8_t*)0x7fff001fee2c = 0x78;
    *(uint8_t*)0x7fff001fee2b = 0xf3;
    *(uint8_t*)0x7fff001fee2a = 0x64;
    *(uint8_t*)0x7fff001fee29 = 0x80;
    *(uint64_t*)0x7fff001fee28 = v8440;

    // 0x1422cfcd0: mov eax, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t299;

    // 0x1422cfcd6: and eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t376;

    // 0x1422cfcdc: mov r8d, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t291;

    // 0x1422cfce3: and r8d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t377;

    // 0x1422cfcea: and r8d, eax
    *(bytes<0>*)<sym> = t378;

    // 0x1422cfd14: mov ecx, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x1422cfd16: sub ecx, r13d
    *(bytes<0>*)<sym> = t380;

    // 0x1422cfd1c: sub ecx, eax
    *(bytes<0>*)<sym> = t381;

    // 0x1422cfd1e: imul ecx, r8d
    *(bytes<0>*)<sym> = t382;

    // 0x1422cfd22: add ecx, r13d
    *(bytes<0>*)<sym> = t383;

    // 0x1422cfd25: mov dword ptr [r12 + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = t384;
    *(uint8_t*)0x7fff001fefda = t385;
    *(uint8_t*)0x7fff001fefd9 = t386;
    *(uint32_t*)0x7fff001fefd8 = v8665;

    // 0x1422cfd65: sub ebx, esi
    *(bytes<0>*)<sym> = t387;

    // 0x1422cfd6a: sub ebx, r14d
    *(bytes<0>*)<sym> = t388;

    // 0x1422cfd6d: imul ebx, r8d
    *(bytes<0>*)<sym> = t389;

    // 0x1422cfd73: mov dword ptr [r12 + 0x19c], ebx
    *(uint8_t*)0x7fff001fefdf = t390;
    *(uint8_t*)0x7fff001fefde = t391;
    *(uint8_t*)0x7fff001fefdd = t392;
    *(uint8_t*)0x7fff001fefdc = t393;
    *(uint32_t*)0x7fff001fefdc = v8802;

    // 0x1422cfd90: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3c;
    *(uint8_t*)0x7fff001fefe1 = 0x3d;
    *(uint64_t*)0x7fff001fefe0 = v8832;

    // 0x14040a418: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa4;
    *(uint64_t*)0x7fff001fee38 = 0x14040a41d;

    // 0x14040a425: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa4;
    *(uint64_t*)0x7fff001feff8 = 0x14040a429;

    // 0x8b3d6333f405e55: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t394;
    *(uint8_t*)0x8b3d6333f405e55 = t394;

    // 0x8b3d6333f405e57: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t395;
    *(uint8_t*)0x8b3d6333f405e55 = t395;

    // 0x8b3d6333f405e59: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t396;
    *(uint8_t*)0x8b3d6333f405e55 = t396;

    // 0x8b3d6333f405e5b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t397;
    *(uint8_t*)0x8b3d6333f405e55 = t397;

    // 0x8b3d6333f405e5d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t398;
    *(uint8_t*)0x8b3d6333f405e55 = t398;

    // 0x8b3d6333f405e5f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t399;
    *(uint8_t*)0x8b3d6333f405e55 = t399;

    // 0x8b3d6333f405e61: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t400;
    *(uint8_t*)0x8b3d6333f405e55 = t400;

    // 0x8b3d6333f405e63: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t401;
    *(uint8_t*)0x8b3d6333f405e55 = t401;

    // 0x8b3d6333f405e65: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t402;
    *(uint8_t*)0x8b3d6333f405e55 = t402;

    // 0x8b3d6333f405e67: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t403;
    *(uint8_t*)0x8b3d6333f405e55 = t403;

    // 0x8b3d6333f405e69: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t404;
    *(uint8_t*)0x8b3d6333f405e55 = t404;

    // 0x8b3d6333f405e6b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t405;
    *(uint8_t*)0x8b3d6333f405e55 = t405;

    // 0x8b3d6333f405e6d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t406;
    *(uint8_t*)0x8b3d6333f405e55 = t406;

    // 0x8b3d6333f405e6f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t407;
    *(uint8_t*)0x8b3d6333f405e55 = t407;

    // 0x8b3d6333f405e71: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t408;
    *(uint8_t*)0x8b3d6333f405e55 = t408;

    // 0x8b3d6333f405e73: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t409;
    *(uint8_t*)0x8b3d6333f405e55 = t409;

    // 0x8b3d6333f405e75: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t410;
    *(uint8_t*)0x8b3d6333f405e55 = t410;

    // 0x8b3d6333f405e77: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t411;
    *(uint8_t*)0x8b3d6333f405e55 = t411;

    // 0x8b3d6333f405e79: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t412;
    *(uint8_t*)0x8b3d6333f405e55 = t412;

    // 0x8b3d6333f405e7b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t413;
    *(uint8_t*)0x8b3d6333f405e55 = t413;

    // 0x8b3d6333f405e7d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t414;
    *(uint8_t*)0x8b3d6333f405e55 = t414;

    // 0x8b3d6333f405e7f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t415;
    *(uint8_t*)0x8b3d6333f405e55 = t415;

    // 0x8b3d6333f405e81: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t416;
    *(uint8_t*)0x8b3d6333f405e55 = t416;

    // 0x8b3d6333f405e83: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t417;
    *(uint8_t*)0x8b3d6333f405e55 = t417;

    // 0x8b3d6333f405e85: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t418;
    *(uint8_t*)0x8b3d6333f405e55 = t418;

    // 0x8b3d6333f405e87: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t419;
    *(uint8_t*)0x8b3d6333f405e55 = t419;

    // 0x8b3d6333f405e89: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t420;
    *(uint8_t*)0x8b3d6333f405e55 = t420;

    // 0x8b3d6333f405e8b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t421;
    *(uint8_t*)0x8b3d6333f405e55 = t421;

    // 0x8b3d6333f405e8d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t422;
    *(uint8_t*)0x8b3d6333f405e55 = t422;

    // 0x8b3d6333f405e8f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t423;
    *(uint8_t*)0x8b3d6333f405e55 = t423;

    // 0x8b3d6333f405e91: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t424;
    *(uint8_t*)0x8b3d6333f405e55 = t424;

    // 0x8b3d6333f405e93: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t425;
    *(uint8_t*)0x8b3d6333f405e55 = t425;

    // 0x8b3d6333f405e95: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t426;
    *(uint8_t*)0x8b3d6333f405e55 = t426;

    // 0x8b3d6333f405e97: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t427;
    *(uint8_t*)0x8b3d6333f405e55 = t427;

    // 0x8b3d6333f405e99: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t428;
    *(uint8_t*)0x8b3d6333f405e55 = t428;

    // 0x8b3d6333f405e9b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t429;
    *(uint8_t*)0x8b3d6333f405e55 = t429;

    // 0x8b3d6333f405e9d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t430;
    *(uint8_t*)0x8b3d6333f405e55 = t430;

    // 0x8b3d6333f405e9f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t431;
    *(uint8_t*)0x8b3d6333f405e55 = t431;

    // 0x8b3d6333f405ea1: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t432;
    *(uint8_t*)0x8b3d6333f405e55 = t432;

    // 0x8b3d6333f405ea3: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t433;
    *(uint8_t*)0x8b3d6333f405e55 = t433;

    // 0x8b3d6333f405ea5: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t434;
    *(uint8_t*)0x8b3d6333f405e55 = t434;

    // 0x8b3d6333f405ea7: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t435;
    *(uint8_t*)0x8b3d6333f405e55 = t435;

    // 0x8b3d6333f405ea9: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t436;
    *(uint8_t*)0x8b3d6333f405e55 = t436;
```
