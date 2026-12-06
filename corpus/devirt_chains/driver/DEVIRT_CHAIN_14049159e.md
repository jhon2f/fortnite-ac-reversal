# Devirtualized pseudocode — chain driver_14049159e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049159e` |
| seed | `0xdf37fd16f4587c2d` |
| insns_emulated | `4000` |
| expected_insns | `1126` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5e642c864b9e4620` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1092 |
| raw mem_writes | 6886 |
| stmts after lifting | 2510 |
| constant-only writes before fold | 1518 |
| constant-only writes after fold  | 1518 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 908 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.95 |

## Final register state (meta.final_regs)

```
   rax = 0x5e642c864b9e3070
   rcx = 0x147c4fce02778f30
   rdx = 0x4126cc72e2550837
   r12 = 0xc9861530268ae440
   r13 = 0xde533e7153f92180
   rsp = 0x7fff001fef98
   rip = 0x5e642c864b9e4622
```

## CSE common sub-expressions

```
    t1 = (v3242 - v2853)
    t2 = (v3235 + v3255)
    t3 = (v3324 + v3274)
    t4 = (v3561 * v3574)
    t5 = (v3591 + v3576)
    t6 = (v3612 + v3542)
    t7 = (v3760 + v3753)
    t8 = -(v3762)
    t9 = (v3770 + v2782)
   t10 = (v3778 + 0xfffffffffffffeb8)
   t11 = (v3794 + v3786)
   t12 = (v3753 + v3255)
   t13 = (v4282 + v4274)
   t14 = (v4499 + v3242)
   t15 = (v4501 + v4513)
   t16 = (v4749 >> 0x27)
   t17 = (v6141 * v6143)
   t18 = (v6151 * v6143)
   t19 = (v6166 + v3576)
   t20 = (v6203 - v6262)
   t21 = (v6274 + v6266)
   t22 = (v6187 + v6262)
   t23 = (v6284 + v6313)
   t24 = -(v6313)
   t25 = (v6380 & v4520)
   t26 = (v6395 - v6388)
   t27 = (v6438 - v6388)
   t28 = (v6445 - v6432)
   t29 = (v6461 + v6453)
   t30 = (v6388 + v6432)
   t31 = (v6471 + v6489)
   t32 = -(v6489)
   t33 = zext<?>(v6547)
   t34 = zext<?>(v6555)
   t35 = (v6616 * v6618)
   t36 = (v6618 * v6635)
   t37 = zext<?>(v6652)
   t38 = zext<?>(v6660)
   t39 = zext<?>(v6775)
   t40 = zext<?>(v6786)
   t41 = (v6802 << 0x1e)
   t42 = (v6661 | v6812)
   t43 = zext<?>(v6826)
   t44 = concat(0x0, zext<?>(v6954))
   t45 = zext<?>(v7021)
   t46 = (v7022 << 0x3c)
   t47 = (v6819 & v7031)
   t48 = (v7033 | v7024)
   t49 = (v7078 * v3867)
   t50 = (v6637 + v7040)
   t51 = (v7121 + v7105)
   t52 = zext<?>(v7257)
   t53 = zext<?>(v7260)
   t54 = zext<?>(v7285)
   t55 = (v7255 - v7286)
   t56 = (v7321 + v7286)
   t57 = (v7040 - v7378)
   t58 = -(v7378)
   t59 = (v7468 - v7461)
   t60 = (v7470 + v7478)
   t61 = -(v7504)
   t62 = (v7512 - v7461)
   t63 = (v7520 + v7478)
   t64 = (v7480 - v7504)
   t65 = (v7504 + v7461)
   t66 = (v7536 - v7552)
   t67 = (v7544 + v7552)
   t68 = (v7572 + v7564)
   t69 = (v8041 - v8043)
   t70 = (v8045 + v8034)
   t71 = (v8053 + v8069)
   t72 = (v8084 - v8043)
   t73 = (v8043 + v4626)
   t74 = (v8086 - v8104)
   t75 = (v8094 + v8104)
   t76 = (v8687 * v8807)
   t77 = (v8813 >> 0x20)
   t78 = (v8822 >> 0x3c)
   t79 = (v8815 >> (zext<64>(extract<7:0>(v8824)) & 0x3f))
   t80 = (v8831 ^ v8809)
   t81 = (v8840 * v8807)
   t82 = (v8847 ^ v8803)
   t83 = (v8858 * v8851)
   t84 = (v8864 ^ v8803)
   t85 = (v8866 ^ v8860)
   t86 = (v8880 * v8851)
   t87 = (v8886 ^ v8882)
   t88 = (v8838 * v8851)
   t89 = (v8899 - v8895)
   t90 = extract<63:56>(v2048)
   t91 = extract<55:48>(v2048)
   t92 = extract<47:40>(v2048)
   t93 = extract<39:32>(v2048)
   t94 = extract<31:24>(v2048)
   t95 = extract<23:16>(v2048)
   t96 = extract<15:8>(v2048)
   t97 = extract<63:56>(v2050)
   t98 = extract<55:48>(v2050)
   t99 = extract<47:40>(v2050)
  t100 = extract<39:32>(v2050)
  t101 = extract<31:24>(v2050)
  t102 = extract<23:16>(v2050)
  t103 = extract<15:8>(v2050)
  t104 = extract<63:56>(v2054)
  t105 = extract<55:48>(v2054)
  t106 = extract<47:40>(v2054)
  t107 = extract<39:32>(v2054)
  t108 = extract<31:24>(v2054)
  t109 = extract<23:16>(v2054)
  t110 = extract<15:8>(v2054)
  t111 = extract<63:56>(v2058)
  t112 = extract<55:48>(v2058)
  t113 = extract<47:40>(v2058)
  t114 = extract<39:32>(v2058)
  t115 = extract<31:24>(v2058)
  t116 = extract<23:16>(v2058)
  t117 = extract<15:8>(v2058)
  t118 = extract<63:56>(v2056)
  t119 = extract<55:48>(v2056)
  t120 = extract<47:40>(v2056)
  t121 = extract<39:32>(v2056)
  t122 = extract<31:24>(v2056)
  t123 = extract<23:16>(v2056)
  t124 = extract<15:8>(v2056)
  t125 = extract<63:56>(v2051)
  t126 = extract<55:48>(v2051)
  t127 = extract<47:40>(v2051)
  t128 = extract<39:32>(v2051)
  t129 = extract<31:24>(v2051)
  t130 = extract<23:16>(v2051)
  t131 = extract<15:8>(v2051)
  t132 = extract<63:56>(v2053)
  t133 = extract<55:48>(v2053)
  t134 = extract<47:40>(v2053)
  t135 = extract<39:32>(v2053)
  t136 = extract<31:24>(v2053)
  t137 = extract<23:16>(v2053)
  t138 = extract<15:8>(v2053)
  t139 = extract<63:56>(v2055)
  t140 = extract<55:48>(v2055)
  t141 = extract<47:40>(v2055)
  t142 = extract<39:32>(v2055)
  t143 = extract<31:24>(v2055)
  t144 = extract<23:16>(v2055)
  t145 = extract<15:8>(v2055)
  t146 = extract<63:56>(v2057)
  t147 = extract<55:48>(v2057)
  t148 = extract<47:40>(v2057)
  t149 = extract<39:32>(v2057)
  t150 = extract<31:24>(v2057)
  t151 = extract<23:16>(v2057)
  t152 = extract<15:8>(v2057)
  t153 = extract<63:56>(v2403)
  t154 = extract<55:48>(v2403)
  t155 = extract<47:40>(v2403)
  t156 = extract<39:32>(v2403)
  t157 = extract<31:24>(v2403)
  t158 = extract<23:16>(v2403)
  t159 = extract<15:8>(v2403)
  t160 = extract<63:56>(v2059)
  t161 = extract<55:48>(v2059)
  t162 = extract<47:40>(v2059)
  t163 = extract<39:32>(v2059)
  t164 = extract<31:24>(v2059)
  t165 = extract<23:16>(v2059)
  t166 = extract<15:8>(v2059)
  t167 = extract<63:56>(v2049)
  t168 = extract<55:48>(v2049)
  t169 = extract<47:40>(v2049)
  t170 = extract<39:32>(v2049)
  t171 = extract<31:24>(v2049)
  t172 = extract<23:16>(v2049)
  t173 = extract<15:8>(v2049)
  t174 = extract<63:56>(v3242)
  t175 = extract<55:48>(v3242)
  t176 = extract<47:40>(v3242)
  t177 = extract<39:32>(v3242)
  t178 = extract<31:24>(v3242)
  t179 = extract<23:16>(v3242)
  t180 = extract<15:8>(v3242)
  t181 = extract<63:56>(v3255)
  t182 = extract<55:48>(v3255)
  t183 = extract<47:40>(v3255)
  t184 = extract<39:32>(v3255)
  t185 = extract<31:24>(v3255)
  t186 = extract<23:16>(v3255)
  t187 = extract<15:8>(v3255)
  t188 = extract<63:56>(v3561)
  t189 = extract<55:48>(v3561)
  t190 = extract<47:40>(v3561)
  t191 = extract<39:32>(v3561)
  t192 = extract<31:24>(v3561)
  t193 = extract<23:16>(v3561)
  t194 = extract<15:8>(v3561)
  t195 = extract<63:56>(v3576)
  t196 = extract<55:48>(v3576)
  t197 = extract<47:40>(v3576)
  t198 = extract<39:32>(v3576)
  t199 = extract<31:24>(v3576)
  t200 = extract<23:16>(v3576)
  t201 = extract<15:8>(v3576)
  t202 = extract<63:56>(v3593)
  t203 = extract<55:48>(v3593)
  t204 = extract<47:40>(v3593)
  t205 = extract<39:32>(v3593)
  t206 = extract<31:24>(v3593)
  t207 = extract<23:16>(v3593)
  t208 = extract<15:8>(v3593)
  t209 = extract<63:56>(v3614)
  t210 = extract<55:48>(v3614)
  t211 = extract<47:40>(v3614)
  t212 = extract<39:32>(v3614)
  t213 = extract<31:24>(v3614)
  t214 = extract<23:16>(v3614)
  t215 = extract<15:8>(v3614)
  t216 = extract<63:56>(v3828)
  t217 = extract<55:48>(v3828)
  t218 = extract<47:40>(v3828)
  t219 = extract<39:32>(v3828)
  t220 = extract<31:24>(v3828)
  t221 = extract<23:16>(v3828)
  t222 = extract<15:8>(v3828)
  t223 = extract<63:56>(v3867)
  t224 = extract<55:48>(v3867)
  t225 = extract<47:40>(v3867)
  t226 = extract<39:32>(v3867)
  t227 = extract<31:24>(v3867)
  t228 = extract<23:16>(v3867)
  t229 = extract<15:8>(v3867)
  t230 = extract<63:56>(v3880)
  t231 = extract<55:48>(v3880)
  t232 = extract<47:40>(v3880)
  t233 = extract<39:32>(v3880)
  t234 = extract<31:24>(v3880)
  t235 = extract<23:16>(v3880)
  t236 = extract<15:8>(v3880)
  t237 = extract<63:56>(v3893)
  t238 = extract<55:48>(v3893)
  t239 = extract<47:40>(v3893)
  t240 = extract<39:32>(v3893)
  t241 = extract<31:24>(v3893)
  t242 = extract<23:16>(v3893)
  t243 = extract<15:8>(v3893)
  t244 = extract<63:56>(v3906)
  t245 = extract<55:48>(v3906)
  t246 = extract<47:40>(v3906)
  t247 = extract<39:32>(v3906)
  t248 = extract<31:24>(v3906)
  t249 = extract<23:16>(v3906)
  t250 = extract<15:8>(v3906)
  t251 = extract<63:56>(v4520)
  t252 = extract<55:48>(v4520)
  t253 = extract<47:40>(v4520)
  t254 = extract<39:32>(v4520)
  t255 = extract<31:24>(v4520)
  t256 = extract<23:16>(v4520)
  t257 = extract<15:8>(v4520)
  t258 = extract<63:56>(v4751)
  t259 = extract<55:48>(v4751)
  t260 = extract<47:40>(v4751)
  t261 = extract<39:32>(v4751)
  t262 = extract<31:24>(v4751)
  t263 = extract<23:16>(v4751)
  t264 = extract<15:8>(v4751)
  t265 = extract<63:56>(v6348)
  t266 = extract<55:48>(v6348)
  t267 = extract<47:40>(v6348)
  t268 = extract<39:32>(v6348)
  t269 = extract<31:24>(v6348)
  t270 = extract<23:16>(v6348)
  t271 = extract<15:8>(v6348)
  t272 = extract<63:56>(v6513)
  t273 = extract<55:48>(v6513)
  t274 = extract<47:40>(v6513)
  t275 = extract<39:32>(v6513)
  t276 = extract<31:24>(v6513)
  t277 = extract<23:16>(v6513)
  t278 = extract<15:8>(v6513)
  t279 = (extract<31:0>(v6545) >> 0x9)
  t280 = (v6547 & 0xff8)
  t281 = extract<63:56>(v6620)
  t282 = extract<55:48>(v6620)
  t283 = extract<47:40>(v6620)
  t284 = extract<39:32>(v6620)
  t285 = extract<31:24>(v6620)
  t286 = extract<23:16>(v6620)
  t287 = extract<15:8>(v6620)
  t288 = (v6555 & 0x3fffffff)
  t289 = zext<?>(v6767)
  t290 = (v6775 & 0x3fffffff)
  t291 = extract<63:56>(v6974)
  t292 = extract<55:48>(v6974)
  t293 = extract<47:40>(v6974)
  t294 = extract<39:32>(v6974)
  t295 = extract<31:24>(v6974)
  t296 = extract<23:16>(v6974)
  t297 = extract<15:8>(v6974)
  t298 = zext<?>(v6954)
  t299 = zext<?>(v7020)
  t300 = extract<63:56>(v7125)
  t301 = extract<55:48>(v7125)
  t302 = extract<47:40>(v7125)
  t303 = extract<39:32>(v7125)
  t304 = extract<31:24>(v7125)
  t305 = extract<23:16>(v7125)
  t306 = extract<15:8>(v7125)
  t307 = extract<31:0>(v7255)
  t308 = (v7257 >> 0x1b)
  t309 = (v7260 & 0x25a9206a)
  t310 = extract<63:56>(v7596)
  t311 = extract<55:48>(v7596)
  t312 = extract<47:40>(v7596)
  t313 = extract<39:32>(v7596)
  t314 = extract<31:24>(v7596)
  t315 = extract<23:16>(v7596)
  t316 = extract<15:8>(v7596)
  t317 = extract<63:56>(v7933)
  t318 = extract<55:48>(v7933)
  t319 = extract<47:40>(v7933)
  t320 = extract<39:32>(v7933)
  t321 = extract<31:24>(v7933)
  t322 = extract<23:16>(v7933)
  t323 = extract<15:8>(v7933)
  t324 = extract<63:56>(v7946)
  t325 = extract<55:48>(v7946)
  t326 = extract<47:40>(v7946)
  t327 = extract<39:32>(v7946)
  t328 = extract<31:24>(v7946)
  t329 = extract<23:16>(v7946)
  t330 = extract<15:8>(v7946)
  t331 = extract<63:56>(v7959)
  t332 = extract<55:48>(v7959)
  t333 = extract<47:40>(v7959)
  t334 = extract<39:32>(v7959)
  t335 = extract<31:24>(v7959)
  t336 = extract<23:16>(v7959)
  t337 = extract<15:8>(v7959)
  t338 = extract<63:56>(v7325)
  t339 = extract<55:48>(v7325)
  t340 = extract<47:40>(v7325)
  t341 = extract<39:32>(v7325)
  t342 = extract<31:24>(v7325)
  t343 = extract<23:16>(v7325)
  t344 = extract<15:8>(v7325)
  t345 = extract<63:56>(v7440)
  t346 = extract<55:48>(v7440)
  t347 = extract<47:40>(v7440)
  t348 = extract<39:32>(v7440)
  t349 = extract<31:24>(v7440)
  t350 = extract<23:16>(v7440)
  t351 = extract<15:8>(v7440)
  t352 = extract<63:56>(v7586)
  t353 = extract<55:48>(v7586)
  t354 = extract<47:40>(v7586)
  t355 = extract<39:32>(v7586)
  t356 = extract<31:24>(v7586)
  t357 = extract<23:16>(v7586)
  t358 = extract<15:8>(v7586)
  t359 = extract<63:56>(v8130)
  t360 = extract<55:48>(v8130)
  t361 = extract<47:40>(v8130)
  t362 = extract<39:32>(v8130)
  t363 = extract<31:24>(v8130)
  t364 = extract<23:16>(v8130)
  t365 = extract<15:8>(v8130)
  t366 = extract<63:56>(v8667)
  t367 = extract<55:48>(v8667)
  t368 = extract<47:40>(v8667)
  t369 = extract<39:32>(v8667)
  t370 = extract<31:24>(v8667)
  t371 = extract<23:16>(v8667)
  t372 = extract<15:8>(v8667)
  t373 = extract<63:56>(v8643)
  t374 = extract<55:48>(v8643)
  t375 = extract<47:40>(v8643)
  t376 = extract<39:32>(v8643)
  t377 = extract<31:24>(v8643)
  t378 = extract<23:16>(v8643)
  t379 = extract<15:8>(v8643)
  t380 = extract<63:56>(v8665)
  t381 = extract<55:48>(v8665)
  t382 = extract<47:40>(v8665)
  t383 = extract<39:32>(v8665)
  t384 = extract<31:24>(v8665)
  t385 = extract<23:16>(v8665)
  t386 = extract<15:8>(v8665)
  t387 = extract<63:56>(v8651)
  t388 = extract<55:48>(v8651)
  t389 = extract<47:40>(v8651)
  t390 = extract<39:32>(v8651)
  t391 = extract<31:24>(v8651)
  t392 = extract<23:16>(v8651)
  t393 = extract<15:8>(v8651)
  t394 = extract<63:56>(v8683)
  t395 = extract<55:48>(v8683)
  t396 = extract<47:40>(v8683)
  t397 = extract<39:32>(v8683)
  t398 = extract<31:24>(v8683)
  t399 = extract<23:16>(v8683)
  t400 = extract<15:8>(v8683)
  t401 = extract<63:56>(v8681)
  t402 = extract<55:48>(v8681)
  t403 = extract<47:40>(v8681)
  t404 = extract<39:32>(v8681)
  t405 = extract<31:24>(v8681)
  t406 = extract<23:16>(v8681)
  t407 = extract<15:8>(v8681)
  t408 = extract<7:0>(v8901)
  t409 = (0x2 * extract<7:0>(v8901))
  t410 = (0x3 * extract<7:0>(v8901))
  t411 = (0x4 * extract<7:0>(v8901))
  t412 = (0x5 * extract<7:0>(v8901))
  t413 = (0x6 * extract<7:0>(v8901))
  t414 = (0x7 * extract<7:0>(v8901))
  t415 = (0x8 * extract<7:0>(v8901))
  t416 = (0x9 * extract<7:0>(v8901))
  t417 = (0xa * extract<7:0>(v8901))
  t418 = (0xb * extract<7:0>(v8901))
  t419 = (0xc * extract<7:0>(v8901))
  t420 = (0xd * extract<7:0>(v8901))
  t421 = (0xe * extract<7:0>(v8901))
  t422 = (0xf * extract<7:0>(v8901))
  t423 = (0x10 * extract<7:0>(v8901))
  t424 = (0x11 * extract<7:0>(v8901))
  t425 = (0x12 * extract<7:0>(v8901))
  t426 = (0x13 * extract<7:0>(v8901))
  t427 = (0x14 * extract<7:0>(v8901))
  t428 = (0x15 * extract<7:0>(v8901))
  t429 = (0x16 * extract<7:0>(v8901))
  t430 = (0x17 * extract<7:0>(v8901))
  t431 = (0x18 * extract<7:0>(v8901))
  t432 = (0x19 * extract<7:0>(v8901))
  t433 = (0x1a * extract<7:0>(v8901))
  t434 = (0x1b * extract<7:0>(v8901))
  t435 = (0x1c * extract<7:0>(v8901))
  t436 = (0x1d * extract<7:0>(v8901))
  t437 = (0x1e * extract<7:0>(v8901))
  t438 = (0x1f * extract<7:0>(v8901))
  t439 = (0x20 * extract<7:0>(v8901))
  t440 = (0x21 * extract<7:0>(v8901))
  t441 = (0x22 * extract<7:0>(v8901))
  t442 = (0x23 * extract<7:0>(v8901))
  t443 = (0x24 * extract<7:0>(v8901))
  t444 = (0x25 * extract<7:0>(v8901))
  t445 = (0x26 * extract<7:0>(v8901))
  t446 = (0x27 * extract<7:0>(v8901))
  t447 = (0x28 * extract<7:0>(v8901))
  t448 = (0x29 * extract<7:0>(v8901))
  t449 = (0x2a * extract<7:0>(v8901))
  t450 = (0x2b * extract<7:0>(v8901))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142945e0f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141846c9d: mov rbp, rsp
    rbp = v2770;

    // 0x141846ca7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141846cb6: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141846ce5: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141846d15: mov rdi, rax
    rdi = v2880;

    // 0x141846d18: mov r9, rax
    r9 = v2880;

    // 0x141846d1b: xor rdi, rsi
    rdi = v2882;

    // 0x141846d22: mov rcx, rdi
    rcx = v2895;

    // 0x141846d29: mov rax, rdi
    rax = v2895;

    // 0x141846d51: mov rsi, r9
    rsi = v2886;

    // 0x141846d54: xor rsi, rdx
    rsi = v2945;

    // 0x141846d5b: mov rcx, rsi
    rcx = v2956;

    // 0x141846d62: mov rdi, rsi
    rdi = v2956;

    // 0x141846d76: mov r11, rdi
    r11 = v2992;

    // 0x141846d83: mov rsi, r9
    rsi = v2886;

    // 0x141846d8a: xor rsi, rdx
    rsi = v3005;

    // 0x141846d91: mov rcx, rsi
    rcx = v3027;

    // 0x141846d98: mov rdi, rsi
    rdi = v3027;

    // 0x141846dd1: mov rax, r13
    rax = v2853;

    // 0x141846dd9: or rsi, rcx
    rsi = v3058;

    // 0x141846de9: mov rdi, r9
    rdi = v2886;

    // 0x141846dec: xor rdi, rsi
    rdi = v3131;

    // 0x141846df3: mov rcx, rdi
    rcx = v3142;

    // 0x141846dfa: mov r9, rdi
    r9 = v3142;

    // 0x141846e29: imul r8, rcx
    r8 = v2926;

    // 0x141846e3d: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141846e49: sub rax, r13
    rax = t1;

    // 0x141846e50: add rdx, rax
    rdx = t2;

    // 0x141846e5d: mov r9, r10
    r9 = v2851;

    // 0x141846e60: mov rdi, r10
    rdi = v2851;

    // 0x141846e63: xor rdi, rsi
    rdi = v3282;

    // 0x141846e6a: mov rcx, rdi
    rcx = v3295;

    // 0x141846e71: mov rax, rdi
    rax = v3295;

    // 0x141846e85: add rbx, rdx
    rbx = t3;

    // 0x141846e99: mov rsi, r10
    rsi = v2851;

    // 0x141846e9c: xor rsi, rdx
    rsi = v3345;

    // 0x141846ea3: mov rcx, rsi
    rcx = v3356;

    // 0x141846eaa: mov r15, rsi
    r15 = v3356;

    // 0x141846ec8: mov rsi, r10
    rsi = v2851;

    // 0x141846ecb: xor rsi, rdx
    rsi = v3403;

    // 0x141846ed2: mov rcx, rsi
    rcx = v3414;

    // 0x141846ed9: mov rdi, rsi
    rdi = v3414;

    // 0x141846ef0: mov r10, rcx
    r10 = v3445;

    // 0x141846f11: mov rdi, rax
    rdi = v3485;

    // 0x141846f1b: imul r8, qword ptr [rbp - 0x18]
    r8 = v3225;

    // 0x141846f49: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141846f5c: imul rax, rsi
    rax = t4;

    // 0x141846f67: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141846f6f: add rdx, rax
    rdx = t5;

    // 0x141846f79: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141846f81: add rax, rcx
    rax = t6;

    // 0x141846f8d: mov rcx, rdi
    rcx = v3492;

    // 0x141846fa0: mov rsi, r9
    rsi = v3284;

    // 0x141846faa: xor rsi, rdx
    rsi = v3651;

    // 0x141846fb1: mov rcx, rsi
    rcx = v3673;

    // 0x141846fb8: mov r10, rsi
    r10 = v3673;

    // 0x141846ff4: mov rax, qword ptr [rbp - 0x28]
    rax = v3242;

    // 0x141846ff8: add rax, rdx
    rax = t7;

    // 0x141846ffb: neg rax
    rax = t8;

    // 0x141846ffe: add rax, rbp
    rax = t9;

    // 0x141847001: add rax, -0x148
    rax = t10;

    // 0x141847011: add rdi, rax
    rdi = t11;

    // 0x14184701b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141847026: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14184703b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141847047: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141847056: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141847065: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141847074: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141847099: or r14, rax
    r14 = v3921;

    // 0x1418470a6: mov rax, r14
    rax = v3934;

    // 0x1418470a9: xor rax, r12
    rax = v3941;

    // 0x1418470b0: mov rcx, rax
    rcx = v3952;

    // 0x1418470b7: mov rsi, rax
    rsi = v3952;

    // 0x1418470c4: mov r8, rsi
    r8 = v3981;

    // 0x1418470d1: mov r10, r14
    r10 = v3934;

    // 0x1418470d4: xor r10, rsi
    r10 = v3990;

    // 0x1418470db: mov rcx, r10
    rcx = v4001;

    // 0x1418470e2: mov rax, r10
    rax = v4001;

    // 0x141847104: mov r10, r14
    r10 = v3934;

    // 0x141847107: xor r10, rsi
    r10 = v4052;

    // 0x14184710e: mov rcx, r10
    rcx = v4063;

    // 0x141847115: mov r12, r10
    r12 = v4063;

    // 0x14184714a: or rax, rcx
    rax = v4094;

    // 0x14184714d: mov r12, rax
    r12 = v4139;

    // 0x14184715e: mov rsi, r14
    rsi = v3934;

    // 0x141847161: xor rsi, rax
    rsi = v4159;

    // 0x141847168: mov rcx, rsi
    rcx = v4170;

    // 0x14184716f: mov r10, rsi
    r10 = v4170;

    // 0x1418471a1: or rax, r12
    rax = v4146;

    // 0x1418471a8: add rdx, qword ptr [rbp - 0x10]
    rdx = t12;

    // 0x1418471ac: sub rdx, rbx
    rdx = v4266;

    // 0x1418471b9: add rax, rdx
    rax = t13;

    // 0x1418471c0: add rax, rdi
    rax = v4284;

    // 0x1418471c3: lea rdx, [rbx + r13]
    rdx = v2853;

    // 0x1418471c7: mov r12, qword ptr [rbp - 0x18]
    r12 = v2838;

    // 0x1418471cb: imul rax, r12
    rax = v4296;

    // 0x1418471e8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2805;

    // 0x1418471ef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3854;

    // 0x14184723d: imul rdi, rsi
    rdi = v4388;

    // 0x14184724a: mov r11, rcx
    r11 = v4343;

    // 0x141847250: imul rax, r12
    rax = v4450;

    // 0x141847268: add rdi, qword ptr [rbp - 0x28]
    rdi = t14;

    // 0x141847276: mov r10, rbx
    r10 = v4334;

    // 0x14184727c: add rdi, rax
    rdi = t15;

    // 0x14184727f: mov r9, rdi
    r9 = v4520;

    // 0x141847289: mov rax, qword ptr [rbp - 0xd0]
    rax = v3542;

    // 0x141847293: imul rax, rsi
    rax = v4543;

    // 0x1418472c2: add rcx, rdi
    rcx = v4586;

    // 0x1418472c5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3522;

    // 0x1418472d2: mov rbx, rcx
    rbx = v4614;

    // 0x1418472e9: mov rsi, r11
    rsi = v4466;

    // 0x141847310: mov rdi, r10
    rdi = v4511;

    // 0x141847337: mov r10, rsi
    r10 = v4722;

    // 0x141847342: mov rsi, r9
    rsi = v4528;

    // 0x141847345: shr rsi, cl
    rsi = t16;

    // 0x14184734f: imul rax, r12
    rax = v4704;

    // 0x14184735d: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3284;

    // 0x141847364: mov rdi, r11
    rdi = v4775;

    // 0x141847367: xor rdi, rsi
    rdi = v4773;

    // 0x14184736e: mov rcx, rdi
    rcx = v4786;

    // 0x141847375: mov r9, rdi
    r9 = v4786;

    // 0x14184739a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3733;

    // 0x1418473a9: mov r15, rax
    r15 = v4885;

    // 0x1418473c1: mov rdx, r9
    rdx = v4845;

    // 0x1418473c4: sub rdx, rax
    rdx = v4919;

    // 0x1418473d1: mov r10, r11
    r10 = v4775;

    // 0x1418473d4: xor r10, r9
    r10 = v4929;

    // 0x1418473db: mov rcx, r10
    rcx = v4940;

    // 0x1418473e2: mov rdi, r10
    rdi = v4940;

    // 0x14184740a: mov r10, r11
    r10 = v4775;

    // 0x14184740d: xor r10, r9
    r10 = v4990;

    // 0x141847414: mov rcx, r10
    rcx = v5001;

    // 0x14184741b: mov rdx, r10
    rdx = v5001;

    // 0x141847439: mov r10, r11
    r10 = v4775;

    // 0x14184743c: mov r13, r11
    r13 = v4775;

    // 0x14184743f: xor r10, r9
    r10 = v5048;

    // 0x141847446: mov rcx, r10
    rcx = v5061;

    // 0x14184744d: mov r11, r10
    r11 = v5061;

    // 0x14184747b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4409;

    // 0x141847486: imul rbx, r12
    rbx = v4622;

    // 0x1418474a8: mov r10, r13
    r10 = v5052;

    // 0x1418474ab: xor r10, r9
    r10 = v5181;

    // 0x1418474b2: mov rcx, r10
    rcx = v5192;

    // 0x1418474b9: mov r11, r10
    r11 = v5192;

    // 0x1418474e4: mov r10, rcx
    r10 = v5253;

    // 0x1418474f5: mov r9, r13
    r9 = v5052;

    // 0x1418474f8: xor r9, rdi
    r9 = v5273;

    // 0x1418474ff: mov rcx, r9
    rcx = v5284;

    // 0x141847506: mov r11, r9
    r11 = v5284;

    // 0x14184750d: shr r11, cl
    r11 = v5299;

    // 0x141847521: add rsi, rax
    rsi = v4915;

    // 0x141847524: mov rax, r11
    rax = v5324;

    // 0x141847527: sub rax, rsi
    rax = v5350;

    // 0x141847541: mov r9, qword ptr [rbp - 0x58]
    r9 = v2886;

    // 0x141847545: xor r9, rax
    r9 = v5370;

    // 0x14184754c: mov rcx, r9
    rcx = v5381;

    // 0x141847553: mov rdi, r9
    rdi = v5381;

    // 0x141847568: mov rcx, rdi
    rcx = v5421;

    // 0x141847576: mov rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x14184757a: mov rdi, r12
    rdi = v4306;

    // 0x141847591: sub r13, rbx
    r13 = v5469;

    // 0x141847594: imul r13, rax
    r13 = v5471;

    // 0x141847598: sub rcx, rsi
    rcx = v5428;

    // 0x14184759b: sub rcx, rdx
    rcx = v5483;

    // 0x1418475ae: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3203;

    // 0x1418475b8: imul rax, rcx
    rax = v5509;

    // 0x1418475d1: xor r14, r9
    r14 = v5558;

    // 0x1418475d8: mov rcx, r14
    rcx = v5567;

    // 0x1418475df: mov r10, r14
    r10 = v5567;

    // 0x1418475ed: mov r15, qword ptr [rbp - 0x60]
    r15 = v4237;

    // 0x141847602: sub r10, rsi
    r10 = v5618;

    // 0x141847605: sub r10, rdx
    r10 = v5625;

    // 0x141847625: mov r12, qword ptr [rbp - 0x78]
    r12 = v3841;

    // 0x141847629: mov r10, r12
    r10 = v5669;

    // 0x141847633: mov rcx, r10
    rcx = v5680;

    // 0x14184763a: mov r8, r10
    r8 = v5680;

    // 0x141847651: mov r14, r12
    r14 = v5669;

    // 0x14184765b: mov rcx, r14
    rcx = v5727;

    // 0x141847662: mov r10, r14
    r10 = v5727;

    // 0x141847684: mov r11, r12
    r11 = v5669;

    // 0x14184768e: mov rcx, r11
    rcx = v5789;

    // 0x141847695: mov r14, r11
    r14 = v5789;

    // 0x14184769c: shr r14, cl
    r14 = v5804;

    // 0x1418476d0: mov r11, r12
    r11 = v5669;

    // 0x1418476da: mov rcx, r11
    rcx = v5872;

    // 0x1418476e1: mov r14, r11
    r14 = v5872;

    // 0x141847702: imul rdi, r15
    rdi = v5659;

    // 0x14184771a: mov r11, r12
    r11 = v5669;

    // 0x141847724: mov rcx, r11
    rcx = v5959;

    // 0x14184772b: mov r12, r11
    r12 = v5959;

    // 0x141847747: mov rcx, r12
    rcx = v6006;

    // 0x14184774a: sub rcx, rsi
    rcx = v6024;

    // 0x14184774d: sub rcx, rdx
    rcx = v6026;

    // 0x141847766: add rbx, qword ptr [rbp - 0xc8]
    rbx = v3815;

    // 0x141847787: add rax, rdx
    rax = v6110;

    // 0x141847798: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3561;

    // 0x14184779c: imul rax, rcx
    rax = t17;

    // 0x1418477ad: imul rdi, rcx
    rdi = t18;

    // 0x1418477bb: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x1418477c2: add rcx, qword ptr [rbp - 0x88]
    rcx = t19;

    // 0x1418477c9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3593;

    // 0x1418477d5: add rax, rdx
    rax = v6145;

    // 0x1418477d8: sub rdi, rdx
    rdi = v6158;

    // 0x1418477db: sub rcx, rdx
    rcx = v6173;

    // 0x1418477de: mov r11, qword ptr [rbp - 0x50]
    r11 = v5253;

    // 0x1418477e2: or r11, qword ptr [rbp - 0x58]
    r11 = v5449;

    // 0x1418477e6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4885;

    // 0x1418477ea: or rsi, qword ptr [rbp - 0x30]
    rsi = v5519;

    // 0x1418477ee: mov rdx, rsi
    rdx = v6222;

    // 0x1418477f1: mov r9, rsi
    r9 = v6222;

    // 0x141847802: imul rdx, rdi
    rdx = v6195;

    // 0x141847806: sub rcx, rdx
    rcx = t20;

    // 0x141847813: add rsi, rcx
    rsi = t21;

    // 0x141847816: add rax, rdx
    rax = t22;

    // 0x141847819: mov rcx, rdi
    rcx = v6195;

    // 0x141847823: imul rsi, r15
    rsi = v6276;

    // 0x141847827: add rax, rsi
    rax = t23;

    // 0x14184782a: sub rcx, rsi
    rcx = t24;

    // 0x141847835: add rcx, rax
    rcx = v6317;

    // 0x141847849: mov rsi, r8
    rsi = v6164;

    // 0x14184785c: and rcx, qword ptr [rbp - 0xf0]
    rcx = t25;

    // 0x141847863: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3828;

    // 0x14184786a: sub r8, rcx
    r8 = t26;

    // 0x14184786d: mov rax, qword ptr [rbp - 0x10]
    rax = v5128;

    // 0x141847871: or rax, r11
    rax = v6405;

    // 0x141847874: or rax, r9
    rax = v6407;

    // 0x14184787b: imul rax, r8
    rax = v6397;

    // 0x14184788c: sub rdx, rcx
    rdx = t27;

    // 0x14184788f: sub rdx, rax
    rdx = t28;

    // 0x14184789c: add rsi, rdx
    rsi = t29;

    // 0x14184789f: add rcx, rax
    rcx = t30;

    // 0x1418478a2: mov rdx, r8
    rdx = v6397;

    // 0x1418478a8: imul rsi, r15
    rsi = v6463;

    // 0x1418478ac: add rcx, rsi
    rcx = t31;

    // 0x1418478af: sub rdx, rsi
    rdx = t32;

    // 0x1418478b6: add rdx, rcx
    rdx = v6493;

    // 0x1418478c5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4312;

    // 0x1418478cd: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3880;

    // 0x1418478d4: shr r13d, 9
    r13 = t33;

    // 0x1418478d8: and r13d, 0xff8
    r13 = t34;

    // 0x1418478e9: mov rsi, rdx
    rsi = v6534;

    // 0x1418478ec: mov edx, r13d
    rdx = t34;

    // 0x1418478f1: add r13d, ecx
    r13 = t34;

    // 0x1418478f4: mov r10d, r13d
    r10 = t34;

    // 0x1418478f7: sub r13d, edx
    r13 = t34;

    // 0x141847904: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3867;

    // 0x14184790b: imul rdi, r11
    rdi = t35;

    // 0x14184791d: imul r11, rdx
    r11 = t36;

    // 0x14184792c: and r10d, ecx
    r10 = t37;

    // 0x14184792f: and r13d, ecx
    r13 = t38;

    // 0x141847932: mov rdi, rsi
    rdi = v6587;

    // 0x14184796e: adc r8d, r14d
    r8 = t39;

    // 0x141847971: mov esi, r8d
    rsi = t39;

    // 0x141847974: and esi, ecx
    rsi = t40;

    // 0x141847979: sbb r8d, 0
    r8 = t39;

    // 0x14184797d: mov r14d, r8d
    r14 = t39;

    // 0x141847980: shl r8, 0x1e
    r8 = t41;

    // 0x141847984: or r13, r8
    r13 = t42;

    // 0x141847987: and r14d, ecx
    r14 = t43;

    // 0x1418479d9: adc al, 0
    rax = t44;

    // 0x1418479e5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4480;

    // 0x1418479ec: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4751;

    // 0x1418479fa: sbb al, 0
    rax = t44;

    // 0x1418479fc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4655;

    // 0x141847a00: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4815;

    // 0x141847a07: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5146;

    // 0x141847a12: movzx eax, al
    rax = t45;

    // 0x141847a15: shl rax, 0x3c
    rax = t46;

    // 0x141847a23: and r13, rcx
    r13 = t47;

    // 0x141847a26: or r13, rax
    r13 = t48;

    // 0x141847a29: mov r10, qword ptr [rbp - 0x18]
    r10 = v5988;

    // 0x141847a2d: mov r12, qword ptr [rbp - 0x70]
    r12 = v6213;

    // 0x141847a31: or r12, r10
    r12 = v7049;

    // 0x141847a34: mov rax, r12
    rax = v7051;

    // 0x141847a37: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5600;

    // 0x141847a52: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t49;

    // 0x141847a5a: add r11, r13
    r11 = t50;

    // 0x141847a5d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4865;

    // 0x141847a65: mov r8, qword ptr [rbp - 0x80]
    r8 = v6620;

    // 0x141847a69: add r8, r11
    r8 = v7103;

    // 0x141847a6c: sub rdx, r11
    rdx = v7085;

    // 0x141847a6f: imul rdx, rax
    rdx = v7113;

    // 0x141847a73: add rdx, r8
    rdx = t51;

    // 0x141847a7a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3284;

    // 0x141847a81: mov rdx, rdi
    rdx = v6974;

    // 0x141847a84: sub rdx, rax
    rdx = v7146;

    // 0x141847a8b: mov r14, qword ptr [rbp - 0x68]
    r14 = v4312;

    // 0x141847a8f: sub r14, rax
    r14 = v7160;

    // 0x141847a92: sub r14, rdx
    r14 = v7162;

    // 0x141847a95: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4885;

    // 0x141847a9d: add r14, rdx
    r14 = v7156;

    // 0x141847aa0: add rax, r14
    rax = v7184;

    // 0x141847aa7: mov rdx, rsi
    rdx = v7060;

    // 0x141847ab4: add r14, rax
    r14 = v7192;

    // 0x141847ab7: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x141847ac4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3880;

    // 0x141847acb: mov eax, esi
    rax = t52;

    // 0x141847acd: shr eax, cl
    rax = t53;

    // 0x141847ade: and eax, ecx
    rax = t54;

    // 0x141847ae0: sub rsi, rax
    rsi = t55;

    // 0x141847ae3: mov rcx, r10
    rcx = v7047;

    // 0x141847ae6: or rcx, rdx
    rcx = v7207;

    // 0x141847ae9: mov r10, rdx
    r10 = v7207;

    // 0x141847aec: mov r11, qword ptr [rbp - 0x10]
    r11 = v6414;

    // 0x141847af3: imul rcx, rsi
    rcx = v7293;

    // 0x141847af7: add rcx, rax
    rcx = t56;

    // 0x141847afe: or r15, r9
    r15 = v7333;

    // 0x141847b15: or r15, rax
    r15 = v7358;

    // 0x141847b26: mov rax, qword ptr [rbp - 0x128]
    rax = v3893;

    // 0x141847b2d: sub r13, rax
    r13 = t57;

    // 0x141847b35: sub rsi, rax
    rsi = t58;

    // 0x141847b38: sub rsi, r13
    rsi = v7392;

    // 0x141847b3f: add rsi, r13
    rsi = v7388;

    // 0x141847b42: add rax, rsi
    rax = v7378;

    // 0x141847b4c: add rsi, rax
    rsi = v7420;

    // 0x141847b64: mov r9, qword ptr [rbp - 0x130]
    r9 = v3906;

    // 0x141847b6b: sub r9, rax
    r9 = t59;

    // 0x141847b78: add r9, rdi
    r9 = t60;

    // 0x141847b81: or rdx, qword ptr [rbp - 0x30]
    rdx = v5519;

    // 0x141847b85: imul rdx, r9
    rdx = v7480;

    // 0x141847b89: mov r12, qword ptr [rbp - 0x68]
    r12 = v4312;

    // 0x141847b8d: mov r8, r12
    r8 = v7508;

    // 0x141847b90: sub r8, rdx
    r8 = t61;

    // 0x141847b93: sub r8, rax
    r8 = t62;

    // 0x141847b96: add r8, rdi
    r8 = t63;

    // 0x141847b99: sub r9, rdx
    r9 = t64;

    // 0x141847b9c: add rdx, rax
    rdx = t65;

    // 0x141847b9f: imul r8, r10
    r8 = v7528;

    // 0x141847ba3: sub r9, r8
    r9 = t66;

    // 0x141847ba6: add rdx, r8
    rdx = t67;

    // 0x141847bb3: add rax, rdx
    rax = t68;

    // 0x141847bbb: add rax, r9
    rax = v7574;

    // 0x141847bbe: mov r13, qword ptr [rbp - 0x138]
    r13 = v3614;

    // 0x141847bc5: imul r11, r13
    r11 = v7594;

    // 0x141847bfe: mov rdx, r12
    rdx = v7508;

    // 0x141847c0a: mov r11, r12
    r11 = v7508;

    // 0x141847c3e: mov r15, qword ptr [rbp - 0x40]
    r15 = v2805;

    // 0x141847c5b: mov r11, r12
    r11 = v7508;

    // 0x141847c5e: mov r9, r12
    r9 = v7508;

    // 0x141847c70: mov r12, r11
    r12 = v7846;

    // 0x141847c96: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x141847c9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6122;

    // 0x141847ca5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6348;

    // 0x141847cb1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6513;

    // 0x141847cbd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7125;

    // 0x141847cfe: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3542;

    // 0x141847d05: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7596;

    // 0x141847d09: sub rcx, rdx
    rcx = t69;

    // 0x141847d0c: add rcx, rax
    rcx = t70;

    // 0x141847d1a: add rcx, r9
    rcx = t71;

    // 0x141847d1d: mov rax, r13
    rax = v7594;

    // 0x141847d20: sub rax, rdx
    rax = t72;

    // 0x141847d23: add rdx, qword ptr [rbp - 0xa0]
    rdx = t73;

    // 0x141847d2a: mov r15, qword ptr [rbp - 0x60]
    r15 = v5600;

    // 0x141847d2e: imul rcx, r15
    rcx = v8076;

    // 0x141847d32: sub rax, rcx
    rax = t74;

    // 0x141847d35: add rdx, rcx
    rdx = t75;

    // 0x141847d38: mov r14, qword ptr [rbp - 0x18]
    r14 = v5988;

    // 0x141847d40: add rdx, rax
    rdx = v8116;

    // 0x141847d5c: mov r13, qword ptr [rbp - 0x28]
    r13 = v4885;

    // 0x141847d64: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5324;

    // 0x141847d6b: sub rdx, rax
    rdx = v8165;

    // 0x141847d7b: mov r11, qword ptr [rbp - 0x50]
    r11 = v5253;

    // 0x141847d91: sub rdx, rsi
    rdx = v8193;

    // 0x141847d94: mov r10, qword ptr [rbp - 0x58]
    r10 = v5449;

    // 0x141847d98: imul rdx, r10
    rdx = v8195;

    // 0x141847d9c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3815;

    // 0x141847da3: lea rdi, [rsi + r9]
    rdi = v8209;

    // 0x141847db7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6006;

    // 0x141847dbb: sub rdi, rsi
    rdi = v8231;

    // 0x141847dbe: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5519;

    // 0x141847dc2: imul r8, rbx
    r8 = v8223;

    // 0x141847dd9: add rax, r9
    rax = v8209;

    // 0x141847ddc: add rax, rcx
    rax = v8273;

    // 0x141847df6: add rcx, rsi
    rcx = v8307;

    // 0x141847e4b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4865;

    // 0x141847e6b: add rcx, rdx
    rcx = v8407;

    // 0x141847e72: sub rdx, rcx
    rdx = v8403;

    // 0x141847e7f: add rsi, rdx
    rsi = v8429;

    // 0x141847e86: sub rdx, rsi
    rdx = v8421;

    // 0x141847e93: add rdi, rdx
    rdi = v8451;

    // 0x141847e96: imul rdi, r10
    rdi = v8453;

    // 0x141847eaa: imul r8, rbx
    r8 = v8475;

    // 0x141847ebe: imul r9, r15
    r9 = v8497;

    // 0x141847ed6: add rax, qword ptr [rbp - 0xd8]
    rax = v2792;

    // 0x141847edd: add rax, rcx
    rax = v8531;

    // 0x141847ee0: add rax, rsi
    rax = v8539;

    // 0x141847eec: add rax, r10
    rax = v8571;

    // 0x141847f07: pop rbp
    rbp = v2057;

    // 0x1403cb122: mov rsp, r12
    rsp = v7918;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7933;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7946;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v7959;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7228;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7325;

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
    rbx = v7440;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7586;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8130;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14015fc02: mov rbx, r8
    rbx = v8637;

    // 0x14015fc05: mov rsi, rdx
    rsi = v8687;

    // 0x14015fc08: mov rdi, rcx
    rdi = v8631;

    // 0x14015fc15: imul rdx, rax
    rdx = t76;

    // 0x14015fc19: mov r12, rdx
    r12 = v8809;

    // 0x14015fc1c: shr r12, 0x20
    r12 = t77;

    // 0x14015fc20: mov rcx, rdx
    rcx = v8809;

    // 0x14015fc23: shr rcx, 0x3c
    rcx = t78;

    // 0x14015fc27: shr r12, cl
    r12 = t79;

    // 0x14015fc34: xor r12, rdx
    r12 = t80;

    // 0x14015fc37: imul r12, rax
    r12 = t81;

    // 0x14015fc3b: xor r12, rsi
    r12 = t82;

    // 0x14015fc48: imul rax, r12
    rax = t83;

    // 0x14015fc56: xor r15, rsi
    r15 = t84;

    // 0x14015fc59: xor r15, rax
    r15 = t85;

    // 0x14015fc66: imul rax, r12
    rax = t86;

    // 0x14015fc74: xor rdx, rax
    rdx = t87;

    // 0x14015fc77: imul r13, r12
    r13 = t88;

    // 0x14015fc82: sub rax, r13
    rax = t89;

    // 0x14015fc85: mov rcx, r15
    rcx = v8873;

    // 0x14015fc88: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t90;
    *(uint8_t*)0x7fff001fee4e = t91;
    *(uint8_t*)0x7fff001fee4d = t92;
    *(uint8_t*)0x7fff001fee4c = t93;
    *(uint8_t*)0x7fff001fee4b = t94;
    *(uint8_t*)0x7fff001fee4a = t95;
    *(uint8_t*)0x7fff001fee49 = t96;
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
    *(uint8_t*)0x7fff001fee77 = t97;
    *(uint8_t*)0x7fff001fee76 = t98;
    *(uint8_t*)0x7fff001fee75 = t99;
    *(uint8_t*)0x7fff001fee74 = t100;
    *(uint8_t*)0x7fff001fee73 = t101;
    *(uint8_t*)0x7fff001fee72 = t102;
    *(uint8_t*)0x7fff001fee71 = t103;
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
    *(uint8_t*)0x7fff001fee97 = t104;
    *(uint8_t*)0x7fff001fee96 = t105;
    *(uint8_t*)0x7fff001fee95 = t106;
    *(uint8_t*)0x7fff001fee94 = t107;
    *(uint8_t*)0x7fff001fee93 = t108;
    *(uint8_t*)0x7fff001fee92 = t109;
    *(uint8_t*)0x7fff001fee91 = t110;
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
    *(uint8_t*)0x7fff001feecf = t111;
    *(uint8_t*)0x7fff001feece = t112;
    *(uint8_t*)0x7fff001feecd = t113;
    *(uint8_t*)0x7fff001feecc = t114;
    *(uint8_t*)0x7fff001feecb = t115;
    *(uint8_t*)0x7fff001feeca = t116;
    *(uint8_t*)0x7fff001feec9 = t117;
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
    *(uint8_t*)0x7fff001fee27 = t118;
    *(uint8_t*)0x7fff001fee26 = t119;
    *(uint8_t*)0x7fff001fee25 = t120;
    *(uint8_t*)0x7fff001fee24 = t121;
    *(uint8_t*)0x7fff001fee23 = t122;
    *(uint8_t*)0x7fff001fee22 = t123;
    *(uint8_t*)0x7fff001fee21 = t124;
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
    *(uint8_t*)0x7fff001fef2f = t125;
    *(uint8_t*)0x7fff001fef2e = t126;
    *(uint8_t*)0x7fff001fef2d = t127;
    *(uint8_t*)0x7fff001fef2c = t128;
    *(uint8_t*)0x7fff001fef2b = t129;
    *(uint8_t*)0x7fff001fef2a = t130;
    *(uint8_t*)0x7fff001fef29 = t131;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t132;
    *(uint8_t*)0x7fff001fef3e = t133;
    *(uint8_t*)0x7fff001fef3d = t134;
    *(uint8_t*)0x7fff001fef3c = t135;
    *(uint8_t*)0x7fff001fef3b = t136;
    *(uint8_t*)0x7fff001fef3a = t137;
    *(uint8_t*)0x7fff001fef39 = t138;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t139;
    *(uint8_t*)0x7fff001fef46 = t140;
    *(uint8_t*)0x7fff001fef45 = t141;
    *(uint8_t*)0x7fff001fef44 = t142;
    *(uint8_t*)0x7fff001fef43 = t143;
    *(uint8_t*)0x7fff001fef42 = t144;
    *(uint8_t*)0x7fff001fef41 = t145;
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
    *(uint8_t*)0x7fff001fef67 = t146;
    *(uint8_t*)0x7fff001fef66 = t147;
    *(uint8_t*)0x7fff001fef65 = t148;
    *(uint8_t*)0x7fff001fef64 = t149;
    *(uint8_t*)0x7fff001fef63 = t150;
    *(uint8_t*)0x7fff001fef62 = t151;
    *(uint8_t*)0x7fff001fef61 = t152;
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
    *(uint8_t*)0x7fff001fef97 = t153;
    *(uint8_t*)0x7fff001fef96 = t154;
    *(uint8_t*)0x7fff001fef95 = t155;
    *(uint8_t*)0x7fff001fef94 = t156;
    *(uint8_t*)0x7fff001fef93 = t157;
    *(uint8_t*)0x7fff001fef92 = t158;
    *(uint8_t*)0x7fff001fef91 = t159;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t160;
    *(uint8_t*)0x7fff001fef9e = t161;
    *(uint8_t*)0x7fff001fef9d = t162;
    *(uint8_t*)0x7fff001fef9c = t163;
    *(uint8_t*)0x7fff001fef9b = t164;
    *(uint8_t*)0x7fff001fef9a = t165;
    *(uint8_t*)0x7fff001fef99 = t166;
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
    *(uint8_t*)0x7fff001fefb7 = t167;
    *(uint8_t*)0x7fff001fefb6 = t168;
    *(uint8_t*)0x7fff001fefb5 = t169;
    *(uint8_t*)0x7fff001fefb4 = t170;
    *(uint8_t*)0x7fff001fefb3 = t171;
    *(uint8_t*)0x7fff001fefb2 = t172;
    *(uint8_t*)0x7fff001fefb1 = t173;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404915b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142945e20: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142945e31: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141846c9c: push rbp
    *(uint8_t*)0x7fff001fee37 = t146;
    *(uint8_t*)0x7fff001fee36 = t147;
    *(uint8_t*)0x7fff001fee35 = t148;
    *(uint8_t*)0x7fff001fee34 = t149;
    *(uint8_t*)0x7fff001fee33 = t150;
    *(uint8_t*)0x7fff001fee32 = t151;
    *(uint8_t*)0x7fff001fee31 = t152;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141846caf: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x141846cc8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb5d1739dc5ad;

    // 0x141846ccb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141846cdb: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb5d1739dc5ae;

    // 0x141846ce1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x141846d86: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2886;

    // 0x141846db9: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3003;

    // 0x141846e18: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141846e25: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3203;

    // 0x141846e45: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t174;
    *(uint8_t*)0x7fff001fee0e = t175;
    *(uint8_t*)0x7fff001fee0d = t176;
    *(uint8_t*)0x7fff001fee0c = t177;
    *(uint8_t*)0x7fff001fee0b = t178;
    *(uint8_t*)0x7fff001fee0a = t179;
    *(uint8_t*)0x7fff001fee09 = t180;
    *(uint64_t*)0x7fff001fee08 = v3242;

    // 0x141846e4c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
    *(uint64_t*)0x7fff001fee20 = v3255;

    // 0x141846ef3: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3445;

    // 0x141846f14: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3485;

    // 0x141846f2a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x75;
    *(uint8_t*)0x7fff001fedf6 = 0xb;
    *(uint8_t*)0x7fff001fedf5 = 0xf7;
    *(uint8_t*)0x7fff001fedf4 = 0x86;
    *(uint8_t*)0x7fff001fedf3 = 0x65;
    *(uint8_t*)0x7fff001fedf2 = 0x7d;
    *(uint8_t*)0x7fff001fedf1 = 0xa;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141846f31: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3522;

    // 0x141846f42: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xde;
    *(uint8_t*)0x7fff001fed66 = 0x2;
    *(uint8_t*)0x7fff001fed65 = 0x81;
    *(uint8_t*)0x7fff001fed64 = 0x24;
    *(uint8_t*)0x7fff001fed63 = 0x5c;
    *(uint8_t*)0x7fff001fed62 = 0xab;
    *(uint8_t*)0x7fff001fed61 = 0xf;
    *(uint64_t*)0x7fff001fed60 = v3542;

    // 0x141846f4e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t188;
    *(uint8_t*)0x7fff001fedb6 = t189;
    *(uint8_t*)0x7fff001fedb5 = t190;
    *(uint8_t*)0x7fff001fedb4 = t191;
    *(uint8_t*)0x7fff001fedb3 = t192;
    *(uint8_t*)0x7fff001fedb2 = t193;
    *(uint8_t*)0x7fff001fedb1 = t194;
    *(uint64_t*)0x7fff001fedb0 = v3561;

    // 0x141846f60: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t195;
    *(uint8_t*)0x7fff001fedae = t196;
    *(uint8_t*)0x7fff001fedad = t197;
    *(uint8_t*)0x7fff001fedac = t198;
    *(uint8_t*)0x7fff001fedab = t199;
    *(uint8_t*)0x7fff001fedaa = t200;
    *(uint8_t*)0x7fff001feda9 = t201;
    *(uint64_t*)0x7fff001feda8 = v3576;

    // 0x141846f72: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t202;
    *(uint8_t*)0x7fff001feda6 = t203;
    *(uint8_t*)0x7fff001feda5 = t204;
    *(uint8_t*)0x7fff001feda4 = t205;
    *(uint8_t*)0x7fff001feda3 = t206;
    *(uint8_t*)0x7fff001feda2 = t207;
    *(uint8_t*)0x7fff001feda1 = t208;
    *(uint64_t*)0x7fff001feda0 = v3593;

    // 0x141846f84: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t209;
    *(uint8_t*)0x7fff001fecfe = t210;
    *(uint8_t*)0x7fff001fecfd = t211;
    *(uint8_t*)0x7fff001fecfc = t212;
    *(uint8_t*)0x7fff001fecfb = t213;
    *(uint8_t*)0x7fff001fecfa = t214;
    *(uint8_t*)0x7fff001fecf9 = t215;
    *(uint64_t*)0x7fff001fecf8 = v3614;

    // 0x141846fa3: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3284;

    // 0x141846fe3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3733;

    // 0x141847014: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x14184701f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x23;
    *(uint8_t*)0x7fff001fed6e = 0x59;
    *(uint8_t*)0x7fff001fed6d = 0x50;
    *(uint8_t*)0x7fff001fed6c = 0xb7;
    *(uint8_t*)0x7fff001fed6b = 0x21;
    *(uint8_t*)0x7fff001fed6a = 0x80;
    *(uint8_t*)0x7fff001fed69 = 0x78;
    *(uint64_t*)0x7fff001fed68 = v3815;

    // 0x14184702b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t216;
    *(uint8_t*)0x7fff001fed8e = t217;
    *(uint8_t*)0x7fff001fed8d = t218;
    *(uint8_t*)0x7fff001fed8c = t219;
    *(uint8_t*)0x7fff001fed8b = t220;
    *(uint8_t*)0x7fff001fed8a = t221;
    *(uint8_t*)0x7fff001fed89 = t222;
    *(uint64_t*)0x7fff001fed88 = v3828;

    // 0x141847037: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3841;

    // 0x141847043: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3854;

    // 0x14184704f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t223;
    *(uint8_t*)0x7fff001fed7e = t224;
    *(uint8_t*)0x7fff001fed7d = t225;
    *(uint8_t*)0x7fff001fed7c = t226;
    *(uint8_t*)0x7fff001fed7b = t227;
    *(uint8_t*)0x7fff001fed7a = t228;
    *(uint8_t*)0x7fff001fed79 = t229;
    *(uint64_t*)0x7fff001fed78 = v3867;

    // 0x14184705e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t230;
    *(uint8_t*)0x7fff001fed76 = t231;
    *(uint8_t*)0x7fff001fed75 = t232;
    *(uint8_t*)0x7fff001fed74 = t233;
    *(uint8_t*)0x7fff001fed73 = t234;
    *(uint8_t*)0x7fff001fed72 = t235;
    *(uint8_t*)0x7fff001fed71 = t236;
    *(uint64_t*)0x7fff001fed70 = v3880;

    // 0x14184706d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t237;
    *(uint8_t*)0x7fff001fed0e = t238;
    *(uint8_t*)0x7fff001fed0d = t239;
    *(uint8_t*)0x7fff001fed0c = t240;
    *(uint8_t*)0x7fff001fed0b = t241;
    *(uint8_t*)0x7fff001fed0a = t242;
    *(uint8_t*)0x7fff001fed09 = t243;
    *(uint64_t*)0x7fff001fed08 = v3893;

    // 0x14184707c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t244;
    *(uint8_t*)0x7fff001fed06 = t245;
    *(uint8_t*)0x7fff001fed05 = t246;
    *(uint8_t*)0x7fff001fed04 = t247;
    *(uint8_t*)0x7fff001fed03 = t248;
    *(uint8_t*)0x7fff001fed02 = t249;
    *(uint8_t*)0x7fff001fed01 = t250;
    *(uint64_t*)0x7fff001fed00 = v3906;

    // 0x141847136: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x8b;
    *(uint8_t*)0x7fff001fed4e = 0x44;
    *(uint8_t*)0x7fff001fed4d = 0xa4;
    *(uint8_t*)0x7fff001fed4c = 0x96;
    *(uint8_t*)0x7fff001fed4b = 0xa5;
    *(uint8_t*)0x7fff001fed4a = 0x2c;
    *(uint8_t*)0x7fff001fed49 = 0x37;
    *(uint64_t*)0x7fff001fed48 = v4030;

    // 0x141847150: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4139;

    // 0x14184719a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4237;

    // 0x1418471d3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4312;

    // 0x14184722f: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4409;

    // 0x141847257: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xb2;
    *(uint8_t*)0x7fff001fed26 = 0xd6;
    *(uint8_t*)0x7fff001fed25 = 0x15;
    *(uint8_t*)0x7fff001fed24 = 0xb7;
    *(uint8_t*)0x7fff001fed23 = 0xfe;
    *(uint8_t*)0x7fff001fed22 = 0x5c;
    *(uint8_t*)0x7fff001fed21 = 0x19;
    *(uint64_t*)0x7fff001fed20 = v4480;

    // 0x141847282: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t251;
    *(uint8_t*)0x7fff001fed46 = t252;
    *(uint8_t*)0x7fff001fed45 = t253;
    *(uint8_t*)0x7fff001fed44 = t254;
    *(uint8_t*)0x7fff001fed43 = t255;
    *(uint8_t*)0x7fff001fed42 = t256;
    *(uint8_t*)0x7fff001fed41 = t257;
    *(uint64_t*)0x7fff001fed40 = v4520;

    // 0x1418472e2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x21;
    *(uint8_t*)0x7fff001fed96 = 0xfd;
    *(uint8_t*)0x7fff001fed95 = 0x7e;
    *(uint8_t*)0x7fff001fed94 = 0xdb;
    *(uint8_t*)0x7fff001fed93 = 0xa3;
    *(uint8_t*)0x7fff001fed92 = 0x54;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v4626;

    // 0x1418472f2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4655;

    // 0x141847348: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t258;
    *(uint8_t*)0x7fff001fed2e = t259;
    *(uint8_t*)0x7fff001fed2d = t260;
    *(uint8_t*)0x7fff001fed2c = t261;
    *(uint8_t*)0x7fff001fed2b = t262;
    *(uint8_t*)0x7fff001fed2a = t263;
    *(uint8_t*)0x7fff001fed29 = t264;
    *(uint64_t*)0x7fff001fed28 = v4751;

    // 0x141847382: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x15;
    *(uint8_t*)0x7fff001fed31 = 0xfb;
    *(uint64_t*)0x7fff001fed30 = v4815;

    // 0x141847393: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x4f;
    *(uint8_t*)0x7fff001fed9e = 0xeb;
    *(uint8_t*)0x7fff001fed9d = 0xa5;
    *(uint8_t*)0x7fff001fed9c = 0x5;
    *(uint8_t*)0x7fff001fed9b = 0x2f;
    *(uint8_t*)0x7fff001fed9a = 0x51;
    *(uint8_t*)0x7fff001fed99 = 0x64;
    *(uint64_t*)0x7fff001fed98 = v4845;

    // 0x1418473a1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4865;

    // 0x1418473ac: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4885;

    // 0x141847482: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5128;

    // 0x14184748a: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3;
    *(uint64_t*)0x7fff001fed38 = v5146;

    // 0x1418474d7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9c83491d0a7170b0;

    // 0x1418474e7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5253;

    // 0x14184751a: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0xb6;
    *(uint8_t*)0x7fff001fed1e = 0x4e;
    *(uint8_t*)0x7fff001fed1d = 0xb5;
    *(uint8_t*)0x7fff001fed1c = 0x67;
    *(uint8_t*)0x7fff001fed1b = 0xfe;
    *(uint8_t*)0x7fff001fed1a = 0x8d;
    *(uint8_t*)0x7fff001fed19 = 0x30;
    *(uint64_t*)0x7fff001fed18 = v5324;

    // 0x14184756b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x83;
    *(uint8_t*)0x7fff001fed16 = 0x14;
    *(uint8_t*)0x7fff001fed15 = 0xb4;
    *(uint8_t*)0x7fff001fed14 = 0x2c;
    *(uint8_t*)0x7fff001fed13 = 0xee;
    *(uint8_t*)0x7fff001fed12 = 0xf8;
    *(uint8_t*)0x7fff001fed11 = 0x2;
    *(uint64_t*)0x7fff001fed10 = v5421;

    // 0x14184757f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5449;

    // 0x1418475b4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5519;

    // 0x1418475bc: cmp qword ptr [rbp - 0x70], 0
    *(bytes<0>*)<sym> = v4139;

    // 0x141847743: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0xa2;
    *(uint8_t*)0x7fff001fedbe = 0xaf;
    *(uint8_t*)0x7fff001fedbd = 0x44;
    *(uint8_t*)0x7fff001fedbc = 0x99;
    *(uint8_t*)0x7fff001fedbb = 0xb2;
    *(uint8_t*)0x7fff001fedba = 0x26;
    *(uint8_t*)0x7fff001fedb9 = 0xd8;
    *(uint64_t*)0x7fff001fedb8 = v6006;

    // 0x14184778a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x83;
    *(uint8_t*)0x7fff001fedee = 0x1a;
    *(uint8_t*)0x7fff001feded = 0x52;
    *(uint8_t*)0x7fff001fedec = 0x9;
    *(uint8_t*)0x7fff001fedeb = 0xb5;
    *(uint8_t*)0x7fff001fedea = 0xd2;
    *(uint8_t*)0x7fff001fede9 = 0x7e;
    *(uint64_t*)0x7fff001fede8 = v6122;

    // 0x1418477f4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6222;

    // 0x1418477fe: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6213;

    // 0x14184781f: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5600;

    // 0x141847831: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5988;

    // 0x141847838: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t265;
    *(uint8_t*)0x7fff001feda6 = t266;
    *(uint8_t*)0x7fff001feda5 = t267;
    *(uint8_t*)0x7fff001feda4 = t268;
    *(uint8_t*)0x7fff001feda3 = t269;
    *(uint8_t*)0x7fff001feda2 = t270;
    *(uint8_t*)0x7fff001feda1 = t271;
    *(uint64_t*)0x7fff001feda0 = v6348;

    // 0x141847877: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6414;

    // 0x1418478b9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t272;
    *(uint8_t*)0x7fff001fed8e = t273;
    *(uint8_t*)0x7fff001fed8d = t274;
    *(uint8_t*)0x7fff001fed8c = t275;
    *(uint8_t*)0x7fff001fed8b = t276;
    *(uint8_t*)0x7fff001fed8a = t277;
    *(uint8_t*)0x7fff001fed89 = t278;
    *(uint64_t*)0x7fff001fed88 = v6513;

    // 0x1418478d4: shr r13d, 9
    *(bytes<0>*)<sym> = t279;

    // 0x1418478d8: and r13d, 0xff8
    *(bytes<0>*)<sym> = t280;

    // 0x14184790f: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t281;
    *(uint8_t*)0x7fff001fedb6 = t282;
    *(uint8_t*)0x7fff001fedb5 = t283;
    *(uint8_t*)0x7fff001fedb4 = t284;
    *(uint8_t*)0x7fff001fedb3 = t285;
    *(uint8_t*)0x7fff001fedb2 = t286;
    *(uint8_t*)0x7fff001fedb1 = t287;
    *(uint64_t*)0x7fff001fedb0 = v6620;

    // 0x14184792c: and r10d, ecx
    *(bytes<0>*)<sym> = t288;

    // 0x14184792f: and r13d, ecx
    *(bytes<0>*)<sym> = t288;

    // 0x141847950: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184795f: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x141847968: cmp r10d, r15d
    *(bytes<0>*)<sym> = v6652;

    // 0x14184796e: adc r8d, r14d
    *(bytes<0>*)<sym> = t289;

    // 0x141847974: and esi, ecx
    *(bytes<0>*)<sym> = t290;

    // 0x141847976: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141847987: and r14d, ecx
    *(bytes<0>*)<sym> = t290;

    // 0x141847997: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184799e: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418479ba: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x1418479c5: test edx, 0x3ffc0001
    *(bytes<0>*)<sym> = 0x3ffc0001;

    // 0x1418479d5: cmp esi, ecx
    *(bytes<0>*)<sym> = v6786;

    // 0x1418479f3: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fed57 = t291;
    *(uint8_t*)0x7fff001fed56 = t292;
    *(uint8_t*)0x7fff001fed55 = t293;
    *(uint8_t*)0x7fff001fed54 = t294;
    *(uint8_t*)0x7fff001fed53 = t295;
    *(uint8_t*)0x7fff001fed52 = t296;
    *(uint8_t*)0x7fff001fed51 = t297;
    *(uint64_t*)0x7fff001fed50 = v6974;

    // 0x1418479f7: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141847a0e: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v7005;

    // 0x141847a12: movzx eax, al
    *(bytes<0>*)<sym> = t298;
    *(bytes<0>*)<sym> = t299;

    // 0x141847a76: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t300;
    *(uint8_t*)0x7fff001fedfe = t301;
    *(uint8_t*)0x7fff001fedfd = t302;
    *(uint8_t*)0x7fff001fedfc = t303;
    *(uint8_t*)0x7fff001fedfb = t304;
    *(uint8_t*)0x7fff001fedfa = t305;
    *(uint8_t*)0x7fff001fedf9 = t306;
    *(uint64_t*)0x7fff001fedf8 = v7125;

    // 0x141847acb: mov eax, esi
    *(bytes<0>*)<sym> = t307;

    // 0x141847acd: shr eax, cl
    *(bytes<0>*)<sym> = t308;

    // 0x141847ade: and eax, ecx
    *(bytes<0>*)<sym> = t309;

    // 0x141847bc9: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
    *(uint64_t*)0x7fff001fee20 = v7596;

    // 0x141847c1b: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141847c22: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0xec538f;

    // 0x141847c76: cmp r15d, 0x4bc158
    *(bytes<0>*)<sym> = 0x0;

    // 0x141847c87: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141847c94: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x522bfc;

    // 0x141847ca1: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x83;
    *(uint8_t*)0x7fff001fee46 = 0x1a;
    *(uint8_t*)0x7fff001fee45 = 0x52;
    *(uint8_t*)0x7fff001fee44 = 0x9;
    *(uint8_t*)0x7fff001fee43 = 0xb5;
    *(uint8_t*)0x7fff001fee42 = 0xd2;
    *(uint8_t*)0x7fff001fee41 = 0x7e;
    *(uint64_t*)0x7fff001fee40 = v7920;

    // 0x141847cac: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
    *(uint64_t*)0x7fff001fee48 = v7933;

    // 0x141847cb8: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t324;
    *(uint8_t*)0x7fff001fee76 = t325;
    *(uint8_t*)0x7fff001fee75 = t326;
    *(uint8_t*)0x7fff001fee74 = t327;
    *(uint8_t*)0x7fff001fee73 = t328;
    *(uint8_t*)0x7fff001fee72 = t329;
    *(uint8_t*)0x7fff001fee71 = t330;
    *(uint64_t*)0x7fff001fee70 = v7946;

    // 0x141847cc1: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v7959;

    // 0x141847cc9: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7228;

    // 0x141847cd1: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v7325;

    // 0x141847cd9: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t345;
    *(uint8_t*)0x7fff001fef96 = t346;
    *(uint8_t*)0x7fff001fef95 = t347;
    *(uint8_t*)0x7fff001fef94 = t348;
    *(uint8_t*)0x7fff001fef93 = t349;
    *(uint8_t*)0x7fff001fef92 = t350;
    *(uint8_t*)0x7fff001fef91 = t351;
    *(uint64_t*)0x7fff001fef90 = v7440;

    // 0x141847ce1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t352;
    *(uint8_t*)0x7fff001fef9e = t353;
    *(uint8_t*)0x7fff001fef9d = t354;
    *(uint8_t*)0x7fff001fef9c = t355;
    *(uint8_t*)0x7fff001fef9b = t356;
    *(uint8_t*)0x7fff001fef9a = t357;
    *(uint8_t*)0x7fff001fef99 = t358;
    *(uint64_t*)0x7fff001fef98 = v7586;

    // 0x141847d43: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t359;
    *(uint8_t*)0x7fff001fefb6 = t360;
    *(uint8_t*)0x7fff001fefb5 = t361;
    *(uint8_t*)0x7fff001fefb4 = t362;
    *(uint8_t*)0x7fff001fefb3 = t363;
    *(uint8_t*)0x7fff001fefb2 = t364;
    *(uint8_t*)0x7fff001fefb1 = t365;
    *(uint64_t*)0x7fff001fefb0 = v8130;

    // 0x141847df9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8319;

    // 0x141847e0b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8338;

    // 0x141847e1d: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8351;

    // 0x141847e39: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8374;

    // 0x1403cb125: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x1403cb12a;

    // 0x1403cb132: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x1403cb136;

    // 0x14015fbf3: push r15
    *(uint8_t*)0x7fff001feff7 = t366;
    *(uint8_t*)0x7fff001feff6 = t367;
    *(uint8_t*)0x7fff001feff5 = t368;
    *(uint8_t*)0x7fff001feff4 = t369;
    *(uint8_t*)0x7fff001feff3 = t370;
    *(uint8_t*)0x7fff001feff2 = t371;
    *(uint8_t*)0x7fff001feff1 = t372;
    *(uint64_t*)0x7fff001feff0 = v8667;

    // 0x14015fbf5: push r14
    *(uint8_t*)0x7fff001fefef = t373;
    *(uint8_t*)0x7fff001fefee = t374;
    *(uint8_t*)0x7fff001fefed = t375;
    *(uint8_t*)0x7fff001fefec = t376;
    *(uint8_t*)0x7fff001fefeb = t377;
    *(uint8_t*)0x7fff001fefea = t378;
    *(uint8_t*)0x7fff001fefe9 = t379;
    *(uint64_t*)0x7fff001fefe8 = v8643;

    // 0x14015fbf7: push r13
    *(uint8_t*)0x7fff001fefe7 = t380;
    *(uint8_t*)0x7fff001fefe6 = t381;
    *(uint8_t*)0x7fff001fefe5 = t382;
    *(uint8_t*)0x7fff001fefe4 = t383;
    *(uint8_t*)0x7fff001fefe3 = t384;
    *(uint8_t*)0x7fff001fefe2 = t385;
    *(uint8_t*)0x7fff001fefe1 = t386;
    *(uint64_t*)0x7fff001fefe0 = v8665;

    // 0x14015fbf9: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8641;

    // 0x14015fbfb: push rsi
    *(uint8_t*)0x7fff001fefd7 = t387;
    *(uint8_t*)0x7fff001fefd6 = t388;
    *(uint8_t*)0x7fff001fefd5 = t389;
    *(uint8_t*)0x7fff001fefd4 = t390;
    *(uint8_t*)0x7fff001fefd3 = t391;
    *(uint8_t*)0x7fff001fefd2 = t392;
    *(uint8_t*)0x7fff001fefd1 = t393;
    *(uint64_t*)0x7fff001fefd0 = v8651;

    // 0x14015fbfc: push rdi
    *(uint8_t*)0x7fff001fefcf = t394;
    *(uint8_t*)0x7fff001fefce = t395;
    *(uint8_t*)0x7fff001fefcd = t396;
    *(uint8_t*)0x7fff001fefcc = t397;
    *(uint8_t*)0x7fff001fefcb = t398;
    *(uint8_t*)0x7fff001fefca = t399;
    *(uint8_t*)0x7fff001fefc9 = t400;
    *(uint64_t*)0x7fff001fefc8 = v8683;

    // 0x14015fbfd: push rbx
    *(uint8_t*)0x7fff001fefc7 = t401;
    *(uint8_t*)0x7fff001fefc6 = t402;
    *(uint8_t*)0x7fff001fefc5 = t403;
    *(uint8_t*)0x7fff001fefc4 = t404;
    *(uint8_t*)0x7fff001fefc3 = t405;
    *(uint8_t*)0x7fff001fefc2 = t406;
    *(uint8_t*)0x7fff001fefc1 = t407;
    *(uint64_t*)0x7fff001fefc0 = v8681;

    // 0x14015fc88: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x15;
    *(uint8_t*)0x7fff001fef99 = 0xfc;
    *(uint64_t*)0x7fff001fef98 = 0x14015fc8a;

    // 0x5e642c864b9e3070: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t408;
    *(uint8_t*)0x5e642c864b9e3070 = t408;

    // 0x5e642c864b9e3072: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t409;
    *(uint8_t*)0x5e642c864b9e3070 = t409;

    // 0x5e642c864b9e3074: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t410;
    *(uint8_t*)0x5e642c864b9e3070 = t410;

    // 0x5e642c864b9e3076: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t411;
    *(uint8_t*)0x5e642c864b9e3070 = t411;

    // 0x5e642c864b9e3078: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t412;
    *(uint8_t*)0x5e642c864b9e3070 = t412;

    // 0x5e642c864b9e307a: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t413;
    *(uint8_t*)0x5e642c864b9e3070 = t413;

    // 0x5e642c864b9e307c: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t414;
    *(uint8_t*)0x5e642c864b9e3070 = t414;

    // 0x5e642c864b9e307e: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t415;
    *(uint8_t*)0x5e642c864b9e3070 = t415;

    // 0x5e642c864b9e3080: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t416;
    *(uint8_t*)0x5e642c864b9e3070 = t416;

    // 0x5e642c864b9e3082: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t417;
    *(uint8_t*)0x5e642c864b9e3070 = t417;

    // 0x5e642c864b9e3084: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t418;
    *(uint8_t*)0x5e642c864b9e3070 = t418;

    // 0x5e642c864b9e3086: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t419;
    *(uint8_t*)0x5e642c864b9e3070 = t419;

    // 0x5e642c864b9e3088: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t420;
    *(uint8_t*)0x5e642c864b9e3070 = t420;

    // 0x5e642c864b9e308a: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t421;
    *(uint8_t*)0x5e642c864b9e3070 = t421;

    // 0x5e642c864b9e308c: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t422;
    *(uint8_t*)0x5e642c864b9e3070 = t422;

    // 0x5e642c864b9e308e: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t423;
    *(uint8_t*)0x5e642c864b9e3070 = t423;

    // 0x5e642c864b9e3090: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t424;
    *(uint8_t*)0x5e642c864b9e3070 = t424;

    // 0x5e642c864b9e3092: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t425;
    *(uint8_t*)0x5e642c864b9e3070 = t425;

    // 0x5e642c864b9e3094: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t426;
    *(uint8_t*)0x5e642c864b9e3070 = t426;

    // 0x5e642c864b9e3096: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t427;
    *(uint8_t*)0x5e642c864b9e3070 = t427;

    // 0x5e642c864b9e3098: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t428;
    *(uint8_t*)0x5e642c864b9e3070 = t428;

    // 0x5e642c864b9e309a: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t429;
    *(uint8_t*)0x5e642c864b9e3070 = t429;

    // 0x5e642c864b9e309c: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t430;
    *(uint8_t*)0x5e642c864b9e3070 = t430;

    // 0x5e642c864b9e309e: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t431;
    *(uint8_t*)0x5e642c864b9e3070 = t431;

    // 0x5e642c864b9e30a0: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t432;
    *(uint8_t*)0x5e642c864b9e3070 = t432;

    // 0x5e642c864b9e30a2: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t433;
    *(uint8_t*)0x5e642c864b9e3070 = t433;

    // 0x5e642c864b9e30a4: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t434;
    *(uint8_t*)0x5e642c864b9e3070 = t434;

    // 0x5e642c864b9e30a6: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t435;
    *(uint8_t*)0x5e642c864b9e3070 = t435;

    // 0x5e642c864b9e30a8: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t436;
    *(uint8_t*)0x5e642c864b9e3070 = t436;

    // 0x5e642c864b9e30aa: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t437;
    *(uint8_t*)0x5e642c864b9e3070 = t437;

    // 0x5e642c864b9e30ac: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t438;
    *(uint8_t*)0x5e642c864b9e3070 = t438;

    // 0x5e642c864b9e30ae: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t439;
    *(uint8_t*)0x5e642c864b9e3070 = t439;

    // 0x5e642c864b9e30b0: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t440;
    *(uint8_t*)0x5e642c864b9e3070 = t440;

    // 0x5e642c864b9e30b2: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t441;
    *(uint8_t*)0x5e642c864b9e3070 = t441;

    // 0x5e642c864b9e30b4: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t442;
    *(uint8_t*)0x5e642c864b9e3070 = t442;

    // 0x5e642c864b9e30b6: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t443;
    *(uint8_t*)0x5e642c864b9e3070 = t443;

    // 0x5e642c864b9e30b8: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t444;
    *(uint8_t*)0x5e642c864b9e3070 = t444;

    // 0x5e642c864b9e30ba: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t445;
    *(uint8_t*)0x5e642c864b9e3070 = t445;

    // 0x5e642c864b9e30bc: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t446;
    *(uint8_t*)0x5e642c864b9e3070 = t446;

    // 0x5e642c864b9e30be: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t447;
    *(uint8_t*)0x5e642c864b9e3070 = t447;

    // 0x5e642c864b9e30c0: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t448;
    *(uint8_t*)0x5e642c864b9e3070 = t448;

    // 0x5e642c864b9e30c2: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t449;
    *(uint8_t*)0x5e642c864b9e3070 = t449;

    // 0x5e642c864b9e30c4: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t450;
    *(uint8_t*)0x5e642c864b9e3070 = t450;
```
