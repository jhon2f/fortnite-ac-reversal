# Devirtualized pseudocode — chain driver_14040c568

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040c568` |
| seed | `0xbce99f03890ae6d2` |
| insns_emulated | `3728` |
| expected_insns | `1032` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a5c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1005 |
| raw mem_writes | 6420 |
| stmts after lifting | 2315 |
| constant-only writes before fold | 1363 |
| constant-only writes after fold  | 1363 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 704 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a5e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x1)
    t2 = (v4268 ^ v4266)
    t3 = (v4270 * v4266)
    t4 = (v4281 >> 0x3c)
    t5 = (v4290 >> 0x20)
    t6 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
    t7 = (v4299 ^ v4277)
    t8 = (v4315 ^ v4313)
    t9 = (v4317 * v4313)
   t10 = (v4328 >> 0x3c)
   t11 = (v4337 >> 0x20)
   t12 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
   t13 = (v4306 * v4266)
   t14 = (v4346 ^ v4324)
   t15 = (v4357 * v4313)
   t16 = (v4370 ^ v4368)
   t17 = (v4372 * v4368)
   t18 = (v4383 >> 0x3c)
   t19 = (v4392 >> 0x20)
   t20 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t21 = (v4401 ^ v4379)
   t22 = (v4408 * v4368)
   t23 = (v4415 ^ v4364)
   t24 = (v4426 ^ v4419)
   t25 = (v4437 ^ v4435)
   t26 = (v4439 * v4435)
   t27 = (v4450 >> 0x3c)
   t28 = (v4459 >> 0x20)
   t29 = (v4461 >> (zext<64>(extract<7:0>(v4452)) & 0x3f))
   t30 = (v4468 ^ v4446)
   t31 = (v4475 * v4435)
   t32 = (v4482 ^ v4364)
   t33 = (v4493 ^ v4486)
   t34 = (v4353 ^ v4364)
   t35 = (v4537 + v4519)
   t36 = (v4495 | v4428)
   t37 = concat(0x0, ((v4559 == 1) ? 0x1 : 0x0))
   t38 = (v4264 ^ v4563)
   t39 = (v4565 * v4563)
   t40 = (v4576 >> 0x3c)
   t41 = (v4585 >> 0x20)
   t42 = (v4587 >> (zext<64>(extract<7:0>(v4578)) & 0x3f))
   t43 = (v4594 ^ v4572)
   t44 = (v4601 * v4563)
   t45 = (v4608 ^ v4364)
   t46 = concat(0x0, ((v4627 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4779)
   t48 = (v4539 * v4787)
   t49 = (v5035 - v5009)
   t50 = (v5045 + v5009)
   t51 = (v5276 - v5268)
   t52 = (v5286 + v5278)
   t53 = (v5339 - v5300)
   t54 = (v5353 - v5300)
   t55 = (v5497 - v5300)
   t56 = (v5523 + v5515)
   t57 = (v5637 - v5300)
   t58 = (v5671 + v5663)
   t59 = (v5300 + v4629)
   t60 = (v5713 + v5705)
   t61 = (v5761 * v4642)
   t62 = (v5793 * v5763)
   t63 = (v5799 - v4642)
   t64 = (v5817 * v5819)
   t65 = (v5821 + v4642)
   t66 = (v5825 + v5837)
   t67 = (v5795 - v5837)
   t68 = (v5809 - v5865)
   t69 = (v5881 * v4642)
   t70 = (v4642 * v5819)
   t71 = (v5883 + v5849)
   t72 = (v5887 + v5849)
   t73 = (v6013 * v4644)
   t74 = (v6019 * v6015)
   t75 = (v6015 * v6025)
   t76 = (v6027 + v4644)
   t77 = -(v4644)
   t78 = (v6041 + v6021)
   t79 = (v6031 + v6061)
   t80 = (v6021 - v6061)
   t81 = (v6059 - v6089)
   t82 = (v4644 * v6025)
   t83 = (v6105 + v6073)
   t84 = concat(extract<63:8>(v6003), 0x1)
   t85 = (v6447 & v6445)
   t86 = (v6435 & v6445)
   t87 = (v6422 >> 0x22)
   t88 = zext<?>(v6481)
   t89 = zext<?>(v6497)
   t90 = zext<?>(v6521)
   t91 = (v6522 << 0x22)
   t92 = (v6587 - v6537)
   t93 = (v6966 * v6985)
   t94 = (v6991 * v6987)
   t95 = (v6993 + v6975)
   t96 = (v7014 * v7018)
   t97 = (v7024 * v7020)
   t98 = (v7030 * v7032)
   t99 = (v7034 + v7018)
  t100 = -(v7018)
  t101 = (v7048 + v7026)
  t102 = (v7038 + v7068)
  t103 = (v7026 - v7068)
  t104 = (v7056 - v7107)
  t105 = (v7123 * v7016)
  t106 = (v7153 + v7125)
  t107 = (v7125 - v7163)
  t108 = (v7175 + v7167)
  t109 = (v7197 + v7189)
  t110 = (v7218 * v6987)
  t111 = (v7220 + v6981)
  t112 = (v6997 + v7245)
  t113 = (v7261 - v7245)
  t114 = (v7269 - v7245)
  t115 = (v7408 - v7410)
  t116 = (v7438 + v7410)
  t117 = (v7514 * v7516)
  t118 = (v7516 * v7522)
  t119 = (v7518 + v7091)
  t120 = (v7524 + v7091)
  t121 = (v7637 + v4519)
  t122 = (v7639 * v7647)
  t123 = (v7653 - v7649)
  t124 = (v7663 + v7655)
  t125 = (v7685 - v7677)
  t126 = (v7699 - v7677)
  t127 = (v7719 + v7717)
  t128 = (v7733 - v7677)
  t129 = (v7761 + v7759)
  t130 = (v7677 + v4629)
  t131 = (v7795 + v7787)
  t132 = (v7838 + v7830)
  t133 = (v7817 * v7852)
  t134 = (v7858 + v7852)
  t135 = (v7854 + v3938)
  t136 = (v7878 + v7163)
  t137 = (v7926 + v7918)
  t138 = (v7928 + v5740)
  t139 = (v8112 * v8110)
  t140 = (v8118 >> 0x20)
  t141 = (v8127 >> 0x3c)
  t142 = (v8120 >> (zext<64>(extract<7:0>(v8129)) & 0x3f))
  t143 = (v8136 ^ v8114)
  t144 = (v8145 * v8110)
  t145 = (v8152 ^ v8106)
  t146 = (v8108 << 0x30)
  t147 = (v8163 | v8002)
  t148 = (v8177 * v8156)
  t149 = -(v8179)
  t150 = (v8195 * v8156)
  t151 = (v8201 ^ v8106)
  t152 = (v8203 ^ v8197)
  t153 = (v8217 * v8156)
  t154 = (v8223 - v8219)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2403)
  t219 = extract<55:48>(v2403)
  t220 = extract<47:40>(v2403)
  t221 = extract<39:32>(v2403)
  t222 = extract<31:24>(v2403)
  t223 = extract<23:16>(v2403)
  t224 = extract<15:8>(v2403)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<63:56>(v4519)
  t240 = extract<55:48>(v4519)
  t241 = extract<47:40>(v4519)
  t242 = extract<39:32>(v4519)
  t243 = extract<31:24>(v4519)
  t244 = extract<23:16>(v4519)
  t245 = extract<15:8>(v4519)
  t246 = (v4612 - v4619)
  t247 = extract<63:56>(v4659)
  t248 = extract<55:48>(v4659)
  t249 = extract<47:40>(v4659)
  t250 = extract<39:32>(v4659)
  t251 = extract<31:24>(v4659)
  t252 = extract<23:16>(v4659)
  t253 = extract<15:8>(v4659)
  t254 = extract<63:56>(v4672)
  t255 = extract<55:48>(v4672)
  t256 = extract<47:40>(v4672)
  t257 = extract<39:32>(v4672)
  t258 = extract<31:24>(v4672)
  t259 = extract<23:16>(v4672)
  t260 = extract<15:8>(v4672)
  t261 = extract<63:56>(v4685)
  t262 = extract<55:48>(v4685)
  t263 = extract<47:40>(v4685)
  t264 = extract<39:32>(v4685)
  t265 = extract<31:24>(v4685)
  t266 = extract<23:16>(v4685)
  t267 = extract<15:8>(v4685)
  t268 = extract<63:56>(v4711)
  t269 = extract<55:48>(v4711)
  t270 = extract<47:40>(v4711)
  t271 = extract<39:32>(v4711)
  t272 = extract<31:24>(v4711)
  t273 = extract<23:16>(v4711)
  t274 = extract<15:8>(v4711)
  t275 = (extract<31:0>(v4777) & extract<31:0>(v4561))
  t276 = extract<63:56>(v4780)
  t277 = extract<55:48>(v4780)
  t278 = extract<47:40>(v4780)
  t279 = extract<39:32>(v4780)
  t280 = extract<31:24>(v4779)
  t281 = extract<23:16>(v4779)
  t282 = extract<15:8>(v4779)
  t283 = extract<63:56>(v5740)
  t284 = extract<55:48>(v5740)
  t285 = extract<47:40>(v5740)
  t286 = extract<39:32>(v5740)
  t287 = extract<31:24>(v5740)
  t288 = extract<23:16>(v5740)
  t289 = extract<15:8>(v5740)
  t290 = extract<63:56>(v6274)
  t291 = extract<55:48>(v6274)
  t292 = extract<47:40>(v6274)
  t293 = extract<39:32>(v6274)
  t294 = extract<31:24>(v6274)
  t295 = extract<23:16>(v6274)
  t296 = extract<15:8>(v6274)
  t297 = extract<63:56>(v6003)
  t298 = extract<55:48>(v6003)
  t299 = extract<47:40>(v6003)
  t300 = extract<39:32>(v6003)
  t301 = extract<31:24>(v6003)
  t302 = extract<23:16>(v6003)
  t303 = extract<15:8>(v6003)
  t304 = extract<63:56>(v6197)
  t305 = extract<55:48>(v6197)
  t306 = extract<47:40>(v6197)
  t307 = extract<39:32>(v6197)
  t308 = extract<31:24>(v6197)
  t309 = extract<23:16>(v6197)
  t310 = extract<15:8>(v6197)
  t311 = extract<31:0>(v6463)
  t312 = (v6456 - v6449)
  t313 = (extract<31:0>(v6463) + zext<?>(v6491))
  t314 = (v6497 - (v6481 + zext<?>(v6515)))
  t315 = extract<63:56>(v6537)
  t316 = extract<55:48>(v6537)
  t317 = extract<47:40>(v6537)
  t318 = extract<39:32>(v6537)
  t319 = extract<31:24>(v6537)
  t320 = extract<23:16>(v6537)
  t321 = extract<15:8>(v6537)
  t322 = extract<63:56>(v6780)
  t323 = extract<55:48>(v6780)
  t324 = extract<47:40>(v6780)
  t325 = extract<39:32>(v6780)
  t326 = extract<31:24>(v6780)
  t327 = extract<23:16>(v6780)
  t328 = extract<15:8>(v6780)
  t329 = extract<63:56>(v7072)
  t330 = extract<55:48>(v7072)
  t331 = extract<47:40>(v7072)
  t332 = extract<39:32>(v7072)
  t333 = extract<31:24>(v7072)
  t334 = extract<23:16>(v7072)
  t335 = extract<15:8>(v7072)
  t336 = extract<63:56>(v7329)
  t337 = extract<55:48>(v7329)
  t338 = extract<47:40>(v7329)
  t339 = extract<39:32>(v7329)
  t340 = extract<31:24>(v7329)
  t341 = extract<23:16>(v7329)
  t342 = extract<15:8>(v7329)
  t343 = extract<63:56>(v7442)
  t344 = extract<55:48>(v7442)
  t345 = extract<47:40>(v7442)
  t346 = extract<39:32>(v7442)
  t347 = extract<31:24>(v7442)
  t348 = extract<23:16>(v7442)
  t349 = extract<15:8>(v7442)
  t350 = extract<63:56>(v7618)
  t351 = extract<55:48>(v7618)
  t352 = extract<47:40>(v7618)
  t353 = extract<39:32>(v7618)
  t354 = extract<31:24>(v7618)
  t355 = extract<23:16>(v7618)
  t356 = extract<15:8>(v7618)
  t357 = extract<63:56>(v7809)
  t358 = extract<55:48>(v7809)
  t359 = extract<47:40>(v7809)
  t360 = extract<39:32>(v7809)
  t361 = extract<31:24>(v7809)
  t362 = extract<23:16>(v7809)
  t363 = extract<15:8>(v7809)
  t364 = extract<63:56>(v7984)
  t365 = extract<55:48>(v7984)
  t366 = extract<47:40>(v7984)
  t367 = extract<39:32>(v7984)
  t368 = extract<31:24>(v7984)
  t369 = extract<23:16>(v7984)
  t370 = extract<15:8>(v7984)
  t371 = extract<63:56>(v7992)
  t372 = extract<55:48>(v7992)
  t373 = extract<47:40>(v7992)
  t374 = extract<39:32>(v7992)
  t375 = extract<31:24>(v7992)
  t376 = extract<23:16>(v7992)
  t377 = extract<15:8>(v7992)
  t378 = extract<63:56>(v8024)
  t379 = extract<55:48>(v8024)
  t380 = extract<47:40>(v8024)
  t381 = extract<39:32>(v8024)
  t382 = extract<31:24>(v8024)
  t383 = extract<23:16>(v8024)
  t384 = extract<15:8>(v8024)
  t385 = extract<63:56>(v8022)
  t386 = extract<55:48>(v8022)
  t387 = extract<47:40>(v8022)
  t388 = extract<39:32>(v8022)
  t389 = extract<31:24>(v8022)
  t390 = extract<23:16>(v8022)
  t391 = extract<15:8>(v8022)
  t392 = extract<7:0>(v8170)
  t393 = (0x2 * extract<7:0>(v8170))
  t394 = (0x3 * extract<7:0>(v8170))
  t395 = (0x4 * extract<7:0>(v8170))
  t396 = (0x5 * extract<7:0>(v8170))
  t397 = (0x6 * extract<7:0>(v8170))
  t398 = (0x7 * extract<7:0>(v8170))
  t399 = (0x8 * extract<7:0>(v8170))
  t400 = (0x9 * extract<7:0>(v8170))
  t401 = (0xa * extract<7:0>(v8170))
  t402 = (0xb * extract<7:0>(v8170))
  t403 = (0xc * extract<7:0>(v8170))
  t404 = (0xd * extract<7:0>(v8170))
  t405 = (0xe * extract<7:0>(v8170))
  t406 = (0xf * extract<7:0>(v8170))
  t407 = (0x10 * extract<7:0>(v8170))
  t408 = (0x11 * extract<7:0>(v8170))
  t409 = (0x12 * extract<7:0>(v8170))
  t410 = (0x13 * extract<7:0>(v8170))
  t411 = (0x14 * extract<7:0>(v8170))
  t412 = (0x15 * extract<7:0>(v8170))
  t413 = (0x16 * extract<7:0>(v8170))
  t414 = (0x17 * extract<7:0>(v8170))
  t415 = (0x18 * extract<7:0>(v8170))
  t416 = (0x19 * extract<7:0>(v8170))
  t417 = (0x1a * extract<7:0>(v8170))
  t418 = (0x1b * extract<7:0>(v8170))
  t419 = (0x1c * extract<7:0>(v8170))
  t420 = (0x1d * extract<7:0>(v8170))
  t421 = (0x1e * extract<7:0>(v8170))
  t422 = (0x1f * extract<7:0>(v8170))
  t423 = (0x20 * extract<7:0>(v8170))
  t424 = (0x21 * extract<7:0>(v8170))
  t425 = (0x22 * extract<7:0>(v8170))
  t426 = (0x23 * extract<7:0>(v8170))
  t427 = (0x24 * extract<7:0>(v8170))
  t428 = (0x25 * extract<7:0>(v8170))
  t429 = (0x26 * extract<7:0>(v8170))
  t430 = (0x27 * extract<7:0>(v8170))
  t431 = (0x28 * extract<7:0>(v8170))
  t432 = (0x29 * extract<7:0>(v8170))
  t433 = (0x2a * extract<7:0>(v8170))
  t434 = (0x2b * extract<7:0>(v8170))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425bf6aa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f0158b: mov rbp, rsp
    rbp = v2770;

    // 0x140f01595: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140f0159d: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140f015a9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140f015c4: mov rdx, rax
    rdx = v2820;

    // 0x140f0164a: mov r15, rbx
    r15 = v2970;

    // 0x140f0165a: sub rax, rcx
    rax = v2993;

    // 0x140f01660: add r10, rcx
    r10 = v3009;

    // 0x140f01672: mov r8, r9
    r8 = v2794;

    // 0x140f01675: xor r8, rsi
    r8 = v3034;

    // 0x140f0167c: mov rcx, r8
    rcx = v3045;

    // 0x140f01683: mov r11, r8
    r11 = v3045;

    // 0x140f01698: add r10, rax
    r10 = v3017;

    // 0x140f016b0: mov rdx, r9
    rdx = v2794;

    // 0x140f016b3: mov r8, r9
    r8 = v2794;

    // 0x140f016b6: xor r8, rsi
    r8 = v3121;

    // 0x140f016bd: mov rcx, r8
    rcx = v3134;

    // 0x140f016c4: mov rax, r8
    rax = v3134;

    // 0x140f016d8: mov r10, rdx
    r10 = v3123;

    // 0x140f016db: mov r12, rdx
    r12 = v3123;

    // 0x140f016de: xor r10, r9
    r10 = v3163;

    // 0x140f016e5: mov rcx, r10
    rcx = v3176;

    // 0x140f016ec: mov rdx, r10
    rdx = v3176;

    // 0x140f0170e: mov r8, r12
    r8 = v3167;

    // 0x140f01718: xor r8, rsi
    r8 = v3227;

    // 0x140f0171f: mov rcx, r8
    rcx = v3249;

    // 0x140f01726: mov r9, r8
    r9 = v3249;

    // 0x140f01797: setne r14b
    r14 = t1;

    // 0x140f017a8: mov r9, rcx
    r9 = v3424;

    // 0x140f017ab: mov r12, rcx
    r12 = v3424;

    // 0x140f017ae: xor r9, r8
    r9 = v3426;

    // 0x140f017b5: mov rcx, r9
    rcx = v3439;

    // 0x140f017bc: mov rsi, r9
    rsi = v3439;

    // 0x140f017d3: mov rax, r12
    rax = v3430;

    // 0x140f017d6: xor rax, r9
    rax = v3475;

    // 0x140f017dd: mov rcx, rax
    rcx = v3486;

    // 0x140f017e4: mov r10, rax
    r10 = v3486;

    // 0x140f01824: mov r8, r12
    r8 = v3430;

    // 0x140f01827: xor r8, rsi
    r8 = v3567;

    // 0x140f0182e: mov rcx, r8
    rcx = v3589;

    // 0x140f01835: mov r9, r8
    r9 = v3589;

    // 0x140f01872: mov r8, r12
    r8 = v3430;

    // 0x140f01875: xor r8, rsi
    r8 = v3673;

    // 0x140f0187c: mov rcx, r8
    rcx = v3684;

    // 0x140f01883: mov r9, r8
    r9 = v3684;

    // 0x140f018b1: or r14b, r11b
    r14 = t1;

    // 0x140f018de: or rcx, rax
    rcx = v3831;

    // 0x140f018eb: imul rax, rcx
    rax = v3840;

    // 0x140f018f9: imul rdx, rcx
    rdx = v3846;

    // 0x140f0194f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2820;

    // 0x140f01957: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x140f0195b: mov r8, qword ptr [r14 + 0xc0]
    r8 = v2390;

    // 0x140f01965: mov rax, rbx
    rax = v3940;

    // 0x140f0196b: sub rax, rcx
    rax = v3950;

    // 0x140f0197e: add r9, rcx
    r9 = v3976;

    // 0x140f01981: mov r11, qword ptr [rbp - 0x10]
    r11 = v3074;

    // 0x140f01989: add r9, rdx
    r9 = v3984;

    // 0x140f019a6: mov r10, r13
    r10 = v2807;

    // 0x140f019c0: sub rbx, rcx
    rbx = v4048;

    // 0x140f019da: add rsi, rcx
    rsi = v4085;

    // 0x140f019dd: mov rdx, r11
    rdx = v3992;

    // 0x140f019e4: add rsi, rax
    rsi = v4093;

    // 0x140f019f4: mov rax, r15
    rax = v2985;

    // 0x140f01a0b: mov rdi, rdx
    rdi = v4101;

    // 0x140f01a0e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x140f01a18: add r11, rcx
    r11 = v4152;

    // 0x140f01a43: add r13, rax
    r13 = v4210;

    // 0x140f01a67: mov rax, qword ptr [r14 + 0x88]
    rax = v2058;

    // 0x140f01a78: mov r8, rax
    r8 = v4264;

    // 0x140f01a7b: xor r8, rdx
    r8 = t2;

    // 0x140f01a7e: imul r8, rdx
    r8 = t3;

    // 0x140f01a82: mov rcx, r8
    rcx = v4277;

    // 0x140f01a85: shr rcx, 0x3c
    rcx = t4;

    // 0x140f01a89: mov rbx, r8
    rbx = v4277;

    // 0x140f01a8c: shr rbx, 0x20
    rbx = t5;

    // 0x140f01a90: shr rbx, cl
    rbx = t6;

    // 0x140f01a93: xor rbx, r8
    rbx = t7;

    // 0x140f01aa0: mov r15, rax
    r15 = v4264;

    // 0x140f01aa3: xor r15, r10
    r15 = t8;

    // 0x140f01aa6: imul r15, r10
    r15 = t9;

    // 0x140f01aaa: mov rcx, r15
    rcx = v4324;

    // 0x140f01aad: shr rcx, 0x3c
    rcx = t10;

    // 0x140f01ab1: mov r8, r15
    r8 = v4324;

    // 0x140f01ab4: shr r8, 0x20
    r8 = t11;

    // 0x140f01ab8: shr r8, cl
    r8 = t12;

    // 0x140f01abb: imul rbx, rdx
    rbx = t13;

    // 0x140f01abf: xor r8, r15
    r8 = t14;

    // 0x140f01ac2: imul r8, r10
    r8 = t15;

    // 0x140f01ad0: mov r10, rax
    r10 = v4264;

    // 0x140f01ad3: xor r10, rdx
    r10 = t16;

    // 0x140f01ad6: imul r10, rdx
    r10 = t17;

    // 0x140f01ada: mov rcx, r10
    rcx = v4379;

    // 0x140f01add: shr rcx, 0x3c
    rcx = t18;

    // 0x140f01ae1: mov r15, r10
    r15 = v4379;

    // 0x140f01ae4: shr r15, 0x20
    r15 = t19;

    // 0x140f01ae8: shr r15, cl
    r15 = t20;

    // 0x140f01aeb: xor r15, r10
    r15 = t21;

    // 0x140f01aee: imul r15, rdx
    r15 = t22;

    // 0x140f01af2: xor r15, r8
    r15 = t23;

    // 0x140f01aff: xor rdx, r15
    rdx = t24;

    // 0x140f01b0c: mov rdi, rax
    rdi = v4264;

    // 0x140f01b0f: xor rdi, r10
    rdi = t25;

    // 0x140f01b12: imul rdi, r10
    rdi = t26;

    // 0x140f01b16: mov rcx, rdi
    rcx = v4446;

    // 0x140f01b19: shr rcx, 0x3c
    rcx = t27;

    // 0x140f01b1d: mov r15, rdi
    r15 = v4446;

    // 0x140f01b20: shr r15, 0x20
    r15 = t28;

    // 0x140f01b24: shr r15, cl
    r15 = t29;

    // 0x140f01b27: xor r15, rdi
    r15 = t30;

    // 0x140f01b2a: imul r15, r10
    r15 = t31;

    // 0x140f01b2e: xor r15, r8
    r15 = t32;

    // 0x140f01b3b: xor rcx, r15
    rcx = t33;

    // 0x140f01b54: xor rbx, r8
    rbx = t34;

    // 0x140f01b68: add r10, rbx
    r10 = t35;

    // 0x140f01b6e: or rcx, rdx
    rcx = t36;

    // 0x140f01b71: sete r15b
    r15 = t37;

    // 0x140f01b7f: xor rax, rdx
    rax = t38;

    // 0x140f01b82: imul rax, rdx
    rax = t39;

    // 0x140f01b86: mov rcx, rax
    rcx = v4572;

    // 0x140f01b89: shr rcx, 0x3c
    rcx = t40;

    // 0x140f01b8d: mov rdi, rax
    rdi = v4572;

    // 0x140f01b90: shr rdi, 0x20
    rdi = t41;

    // 0x140f01b94: shr rdi, cl
    rdi = t42;

    // 0x140f01b97: xor rdi, rax
    rdi = t43;

    // 0x140f01b9a: imul rdi, rdx
    rdi = t44;

    // 0x140f01b9e: xor rdi, r8
    rdi = t45;

    // 0x140f01bae: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x140f01bb8: mov rdi, qword ptr [r14 + 8]
    rdi = v2048;

    // 0x140f01bbc: mov r8, qword ptr [r14 + 0x30]
    r8 = v2050;

    // 0x140f01bcb: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v2051;

    // 0x140f01bd9: mov rcx, qword ptr [r14 + 0x100]
    rcx = v2055;

    // 0x140f01be7: mov rcx, qword ptr [r14 + 0x150]
    rcx = v2403;

    // 0x140f01c03: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x140f01c1b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3091;

    // 0x140f01c64: sete al
    rax = t46;

    // 0x140f01c67: and eax, r15d
    rax = t47;

    // 0x140f01c6a: mov r12, rax
    r12 = v4780;

    // 0x140f01c7b: mov rax, rbx
    rax = v4728;

    // 0x140f01c7e: xor rax, r9
    rax = v4800;

    // 0x140f01c85: mov rcx, rax
    rcx = v4811;

    // 0x140f01c8c: mov rdx, rax
    rdx = v4811;

    // 0x140f01ca3: mov r14, rbx
    r14 = v4728;

    // 0x140f01ca6: xor r14, r11
    r14 = v4847;

    // 0x140f01cad: mov rcx, r14
    rcx = v4858;

    // 0x140f01cb4: mov rax, r14
    rax = v4858;

    // 0x140f01cd6: mov r11, rbx
    r11 = v4728;

    // 0x140f01cd9: xor r11, r9
    r11 = v4909;

    // 0x140f01ce0: mov rcx, r11
    rcx = v4920;

    // 0x140f01ce7: mov r14, r11
    r14 = v4920;

    // 0x140f01cfe: mov r15, rcx
    r15 = v4951;

    // 0x140f01d26: imul r10, r12
    r10 = t48;

    // 0x140f01d2a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4024;

    // 0x140f01d46: sub rdx, r10
    rdx = t49;

    // 0x140f01d49: imul rdx, rcx
    rdx = v5037;

    // 0x140f01d4d: mov rcx, r15
    rcx = v4958;

    // 0x140f01d61: mov r14, rbx
    r14 = v4728;

    // 0x140f01d6b: xor r14, r11
    r14 = v5060;

    // 0x140f01d72: mov rcx, r14
    rcx = v5082;

    // 0x140f01d79: mov r15, r14
    r15 = v5082;

    // 0x140f01d8d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4245;

    // 0x140f01dca: mov rsi, r11
    rsi = v5179;

    // 0x140f01ddb: mov r11, rbx
    r11 = v4728;

    // 0x140f01dde: xor r11, r9
    r11 = v5199;

    // 0x140f01de5: mov rcx, r11
    rcx = v5210;

    // 0x140f01dec: mov rbx, r11
    rbx = v5210;

    // 0x140f01e07: add rdx, r10
    rdx = t50;

    // 0x140f01e0a: mov rcx, rbx
    rcx = v5250;

    // 0x140f01e0d: sub rcx, rdx
    rcx = t51;

    // 0x140f01e1a: add rax, rcx
    rax = t52;

    // 0x140f01e21: add rax, rdx
    rax = v5268;

    // 0x140f01e43: sub rdx, rax
    rdx = t53;

    // 0x140f01e54: sub r9, rax
    r9 = t54;

    // 0x140f01e57: sub r9, rdx
    r9 = v5355;

    // 0x140f01e5a: mov r14, qword ptr [rbp - 0x80]
    r14 = v3409;

    // 0x140f01e6f: mov r11, qword ptr [rbp - 0x88]
    r11 = v3167;

    // 0x140f01e76: xor r11, r10
    r11 = v5382;

    // 0x140f01e7d: mov rcx, r11
    rcx = v5393;

    // 0x140f01e84: mov rbx, r11
    rbx = v5393;

    // 0x140f01eae: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4024;

    // 0x140f01ec5: mov rcx, rbx
    rcx = v5449;

    // 0x140f01ec8: sub rcx, rax
    rcx = t55;

    // 0x140f01ecb: sub rcx, rdx
    rcx = v5499;

    // 0x140f01ece: sub rcx, r9
    rcx = v5507;

    // 0x140f01edb: add r15, rcx
    r15 = t56;

    // 0x140f01ede: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3554;

    // 0x140f01ee8: mov r13, rcx
    r13 = v5542;

    // 0x140f01ef5: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3430;

    // 0x140f01efc: xor rbx, r10
    rbx = v5551;

    // 0x140f01f03: mov rcx, rbx
    rcx = v5562;

    // 0x140f01f0a: mov r11, rbx
    r11 = v5562;

    // 0x140f01f2a: mov r12, r14
    r12 = v5422;

    // 0x140f01f31: mov rcx, r11
    rcx = v5602;

    // 0x140f01f34: sub rcx, rax
    rcx = t57;

    // 0x140f01f37: sub rcx, rdx
    rcx = v5639;

    // 0x140f01f3a: sub rcx, r9
    rcx = v5647;

    // 0x140f01f3d: sub rcx, r15
    rcx = v5655;

    // 0x140f01f4a: add r10, rcx
    r10 = t58;

    // 0x140f01f4d: add rax, qword ptr [rbp - 0xc0]
    rax = t59;

    // 0x140f01f54: add rax, rdx
    rax = v5681;

    // 0x140f01f57: add rax, r9
    rax = v5689;

    // 0x140f01f5a: add rax, r15
    rax = v5697;

    // 0x140f01f67: add rcx, rax
    rcx = t60;

    // 0x140f01f6e: mov r15, r13
    r15 = v5549;

    // 0x140f01f75: add rcx, r10
    rcx = v5715;

    // 0x140f01f7c: mov r13, qword ptr [rbp - 0x78]
    r13 = v4780;

    // 0x140f01f80: mov rdx, r13
    rdx = v5759;

    // 0x140f01f83: imul rdx, rdi
    rdx = t61;

    // 0x140f01f8f: mov r10, qword ptr [rbp - 0x20]
    r10 = v4732;

    // 0x140f01fa2: imul r9, rdx
    r9 = t62;

    // 0x140f01fa6: mov rax, r9
    rax = v5795;

    // 0x140f01fa9: sub rax, rdi
    rax = t63;

    // 0x140f01fac: add rax, r10
    rax = v5801;

    // 0x140f01faf: mov rcx, rdx
    rcx = v5763;

    // 0x140f01fbc: imul rcx, r11
    rcx = t64;

    // 0x140f01fc0: add rcx, rdi
    rcx = t65;

    // 0x140f01fc3: mov r10, rax
    r10 = v5809;

    // 0x140f01fc6: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5017;

    // 0x140f01fcd: imul r10, rbx
    r10 = v5833;

    // 0x140f01fd1: add rcx, r10
    rcx = t66;

    // 0x140f01fd4: sub r9, r10
    r9 = t67;

    // 0x140f01fd7: mov r14, qword ptr [rbp - 0x10]
    r14 = v5179;

    // 0x140f01fdb: mov rdx, r14
    rdx = v5857;

    // 0x140f01fe2: add r10, rdx
    r10 = v5837;

    // 0x140f01fe5: sub rax, r10
    rax = t68;

    // 0x140f01ff2: imul r10, rdi
    r10 = t69;

    // 0x140f01ff6: imul rdi, r11
    rdi = t70;

    // 0x140f01ffa: add r10, r9
    r10 = t71;

    // 0x140f01ffd: add rdi, r9
    rdi = t72;

    // 0x140f02000: mov r11, qword ptr [rbp - 0x40]
    r11 = v5326;

    // 0x140f02008: sub r10, rax
    r10 = v5891;

    // 0x140f0200b: sub r10, rdx
    r10 = v5913;

    // 0x140f0200e: sub rdi, rax
    rdi = v5899;

    // 0x140f02011: sub rdi, rdx
    rdi = v5929;

    // 0x140f02014: add rdx, rcx
    rdx = v5841;

    // 0x140f02017: add rdx, rax
    rdx = v5945;

    // 0x140f0201a: or r12, qword ptr [rbp - 0x50]
    r12 = v5480;

    // 0x140f02026: sub rdi, r10
    rdi = v5937;

    // 0x140f02029: add rdx, r10
    rdx = v5953;

    // 0x140f02030: add rdx, rdi
    rdx = v5991;

    // 0x140f02033: mov r12, r13
    r12 = v5759;

    // 0x140f02036: mov rcx, r13
    rcx = v5759;

    // 0x140f02039: imul rcx, r8
    rcx = t73;

    // 0x140f02047: imul rdi, rcx
    rdi = t74;

    // 0x140f02055: imul rcx, r9
    rcx = t75;

    // 0x140f02059: add rcx, r8
    rcx = t76;

    // 0x140f0205c: mov rax, qword ptr [rbp - 0xe8]
    rax = v4762;

    // 0x140f02063: sub rax, r8
    rax = t77;

    // 0x140f02066: add rax, rdi
    rax = t78;

    // 0x140f02069: mov r10, rax
    r10 = v6049;

    // 0x140f0206c: mov rsi, rax
    rsi = v6049;

    // 0x140f0206f: imul r10, rbx
    r10 = v6057;

    // 0x140f02073: add rcx, r10
    rcx = t79;

    // 0x140f02076: sub rdi, r10
    rdi = t80;

    // 0x140f02079: mov rax, r14
    rax = v5857;

    // 0x140f0207c: mov r13, r14
    r13 = v5857;

    // 0x140f02083: add r10, rax
    r10 = v6061;

    // 0x140f02086: sub rsi, r10
    rsi = t81;

    // 0x140f02089: imul r8, r9
    r8 = t82;

    // 0x140f02091: add r8, rdi
    r8 = t83;

    // 0x140f02094: sub rdi, rax
    rdi = v6073;

    // 0x140f02097: sub rdi, rsi
    rdi = v6121;

    // 0x140f0209a: sub r8, rsi
    r8 = v6113;

    // 0x140f0209d: sub r8, rax
    r8 = v6137;

    // 0x140f020a0: add rax, rcx
    rax = v6065;

    // 0x140f020a3: add rax, rsi
    rax = v6153;

    // 0x140f020a6: mov r15, qword ptr [rbp - 0x28]
    r15 = v5961;

    // 0x140f020ae: sub r8, rdi
    r8 = v6145;

    // 0x140f020b1: add rax, rdi
    rax = v6161;

    // 0x140f020b4: mov r9, qword ptr [rbp - 0x60]
    r9 = v5549;

    // 0x140f020bc: add rax, r8
    rax = v6183;

    // 0x140f020bf: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5155;

    // 0x140f020cd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2820;

    // 0x140f020d4: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2957;

    // 0x140f020de: mov rdi, rcx
    rdi = v6225;

    // 0x140f020f3: mov rbx, rsi
    rbx = v6223;

    // 0x140f020fd: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2673;

    // 0x140f02101: mov r8, qword ptr [rbp - 0x30]
    r8 = v5740;

    // 0x140f02110: mov r8, rsi
    r8 = v6272;

    // 0x140f0211e: setne dl
    rdx = t84;

    // 0x140f02123: mov r11, rsi
    r11 = v6311;

    // 0x140f02135: or dl, bl
    rdx = t84;

    // 0x140f0213f: mov r14, r9
    r14 = v6191;

    // 0x140f0214c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2792;

    // 0x140f0215b: add rdx, rsi
    rdx = v6389;

    // 0x140f02165: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4732;

    // 0x140f02169: mov rcx, rsi
    rcx = v6418;

    // 0x140f0216c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4685;

    // 0x140f02173: or rcx, r8
    rcx = v6422;

    // 0x140f02176: lea rdx, [rsi + r8]
    rdx = v6422;

    // 0x140f0217a: mov r10, rsi
    r10 = v6418;

    // 0x140f0217d: mov rsi, rdx
    rsi = v6431;

    // 0x140f0218d: mov rdi, r8
    rdi = v6422;

    // 0x140f02190: and rdi, rcx
    rdi = t85;

    // 0x140f02193: and rsi, rcx
    rsi = t86;

    // 0x140f02196: shr r8, 0x22
    r8 = t87;

    // 0x140f0219a: mov r9, r10
    r9 = v6433;

    // 0x140f021a4: or ebx, r8d
    rbx = t88;

    // 0x140f021aa: adc r9d, r8d
    r9 = t89;

    // 0x140f021b3: sbb r9d, ebx
    r9 = t90;

    // 0x140f021b6: shl r9, 0x22
    r9 = t91;

    // 0x140f021ba: or r9, rdx
    r9 = v6530;

    // 0x140f021c9: mov rcx, r14
    rcx = v6385;

    // 0x140f021cc: or rcx, r15
    rcx = v6169;

    // 0x140f021cf: or rcx, rdx
    rcx = v6564;

    // 0x140f021d2: mov rax, qword ptr [rbp - 0x100]
    rax = v4659;

    // 0x140f021d9: sub rax, r9
    rax = t92;

    // 0x140f021e5: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3167;

    // 0x140f021ec: mov rdx, rbx
    rdx = v6603;

    // 0x140f021f2: mov rax, rbx
    rax = v6603;

    // 0x140f02203: mov rsi, r15
    rsi = v6630;

    // 0x140f02211: mov r10, r12
    r10 = v6643;

    // 0x140f0221f: add r10, r14
    r10 = v6656;

    // 0x140f02222: mov r9, r10
    r9 = v6660;

    // 0x140f02225: add r10, rsi
    r10 = v6636;

    // 0x140f02238: mov r11, r10
    r11 = v6670;

    // 0x140f0223b: mov r13, qword ptr [rbp - 0x108]
    r13 = v4646;

    // 0x140f02242: lea r8, [r10 + r13]
    r8 = v6696;

    // 0x140f02249: add r10, r10
    r10 = v6700;

    // 0x140f0224c: mov rsi, r8
    rsi = v6698;

    // 0x140f0224f: sub r8, r10
    r8 = v6698;

    // 0x140f02277: add rcx, qword ptr [rbp - 0x20]
    rcx = v6537;

    // 0x140f0228b: mov r12, r13
    r12 = v6696;

    // 0x140f02292: mov r15, rdi
    r15 = v6687;

    // 0x140f022a1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2673;

    // 0x140f022fc: mov rax, qword ptr [rbp - 0x78]
    rax = v4780;

    // 0x140f02300: imul r15, rax
    r15 = t93;

    // 0x140f0230e: imul r14, r15
    r14 = t94;

    // 0x140f02312: add r14, rcx
    r14 = t95;

    // 0x140f02315: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6238;

    // 0x140f02319: or rsi, qword ptr [rbp - 0xb8]
    rsi = v2957;

    // 0x140f02320: mov r10, rax
    r10 = v6985;

    // 0x140f02323: mov rdx, rax
    rdx = v6985;

    // 0x140f02326: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4711;

    // 0x140f0232d: imul r10, rcx
    r10 = t96;

    // 0x140f0233b: imul rbx, r10
    rbx = t97;

    // 0x140f0233f: mov rdi, r10
    rdi = v7020;

    // 0x140f0234c: imul rdi, rax
    rdi = t98;

    // 0x140f02350: add rdi, rcx
    rdi = t99;

    // 0x140f02353: mov r10, qword ptr [rbp - 0x110]
    r10 = v4747;

    // 0x140f0235a: sub r10, rcx
    r10 = t100;

    // 0x140f0235d: add r10, rbx
    r10 = t101;

    // 0x140f02360: mov rcx, r10
    rcx = v7056;

    // 0x140f02363: mov r9, qword ptr [rbp - 0x98]
    r9 = v5017;

    // 0x140f0236a: imul rcx, r9
    rcx = v7064;

    // 0x140f0236e: add rdi, rcx
    rdi = t102;

    // 0x140f02375: sub rbx, rcx
    rbx = t103;

    // 0x140f02378: mov rax, qword ptr [rbp - 0x10]
    rax = v5179;

    // 0x140f0237c: mov r12, rax
    r12 = v7099;

    // 0x140f02383: add rcx, r12
    rcx = v7068;

    // 0x140f02386: sub r10, rcx
    r10 = t104;

    // 0x140f02393: imul r8, rdx
    r8 = t105;

    // 0x140f02397: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5326;

    // 0x140f0239b: or rsi, rdx
    rsi = v7129;

    // 0x140f023b0: add r13, r8
    r13 = t106;

    // 0x140f023b3: imul r13, r9
    r13 = v7155;

    // 0x140f023b7: sub r8, r13
    r8 = t107;

    // 0x140f023c4: add rdi, r8
    rdi = t108;

    // 0x140f023cb: sub r8, rdi
    r8 = v7167;

    // 0x140f023d8: add rsi, r8
    rsi = t109;

    // 0x140f023df: or rdx, r9
    rdx = v7066;

    // 0x140f023ec: imul r9, r15
    r9 = t110;

    // 0x140f023f0: add r9, r11
    r9 = t111;

    // 0x140f023f3: or rdx, rax
    rdx = v7211;

    // 0x140f023f6: mov rcx, rax
    rcx = v7099;

    // 0x140f023f9: mov rax, qword ptr [rbp - 0x88]
    rax = v3167;

    // 0x140f02400: lea r11, [r9 + rax]
    r11 = v7224;

    // 0x140f02404: imul r11, rdx
    r11 = v7243;

    // 0x140f02424: add rdx, r9
    rdx = v7224;

    // 0x140f02427: add r15, r9
    r15 = v7224;

    // 0x140f0242a: add r14, r11
    r14 = t112;

    // 0x140f0242d: sub rdx, r11
    rdx = t113;

    // 0x140f02430: sub r15, r11
    r15 = t114;

    // 0x140f02433: mov r11, qword ptr [rbp - 0x28]
    r11 = v5961;

    // 0x140f0243b: add r14, rdx
    r14 = v7277;

    // 0x140f0243e: sub r15, rdx
    r15 = v7293;

    // 0x140f02441: mov r9, qword ptr [rbp - 0x60]
    r9 = v5549;

    // 0x140f02449: add r15, r14
    r15 = v7307;

    // 0x140f0244c: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x140f02457: mov rax, qword ptr [rbp - 0x128]
    rax = v4672;

    // 0x140f0245e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4728;

    // 0x140f02465: sub rax, rdx
    rax = v7350;

    // 0x140f02468: mov r15, qword ptr [rbp - 0x18]
    r15 = v7131;

    // 0x140f0246c: or r15, r11
    r15 = v7301;

    // 0x140f0246f: or r15, r9
    r15 = v7323;

    // 0x140f02472: or r15, rcx
    r15 = v7239;

    // 0x140f02479: add r15, rdx
    r15 = v7352;

    // 0x140f02483: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4685;

    // 0x140f0248a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6537;

    // 0x140f0248e: sub rdx, rcx
    rdx = t115;

    // 0x140f02491: mov rax, qword ptr [rbp - 0x48]
    rax = v6311;

    // 0x140f02495: or rax, r11
    rax = v7420;

    // 0x140f02498: or rax, r9
    rax = v7422;

    // 0x140f0249b: mov r15, r9
    r15 = v7323;

    // 0x140f0249e: imul rax, rdx
    rax = v7412;

    // 0x140f024a2: add rax, rcx
    rax = t116;

    // 0x140f024ac: mov r9, qword ptr [rbp - 0x150]
    r9 = v3875;

    // 0x140f024b3: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4698;

    // 0x140f024be: mov rax, qword ptr [rbp - 0xc8]
    rax = v3854;

    // 0x140f024c8: add rdx, r9
    rdx = v7465;

    // 0x140f024cb: add rdx, qword ptr [rbp - 0x138]
    rdx = v4504;

    // 0x140f024ea: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4711;

    // 0x140f024f1: imul rax, rdx
    rax = t117;

    // 0x140f024ff: imul rdx, rcx
    rdx = t118;

    // 0x140f02503: add rax, rbx
    rax = t119;

    // 0x140f02506: add rdx, rbx
    rdx = t120;

    // 0x140f02509: sub rax, r10
    rax = v7528;

    // 0x140f0250c: sub rax, r12
    rax = v7544;

    // 0x140f0250f: sub rdx, r10
    rdx = v7536;

    // 0x140f02512: sub rdx, r12
    rdx = v7560;

    // 0x140f02515: add r12, qword ptr [rbp - 0x38]
    r12 = v7072;

    // 0x140f02519: add r12, r10
    r12 = v7576;

    // 0x140f02520: mov rcx, r11
    rcx = v7301;

    // 0x140f02523: sub rdx, rax
    rdx = v7568;

    // 0x140f02526: add r12, rax
    r12 = v7584;

    // 0x140f0252d: add r12, rdx
    r12 = v7606;

    // 0x140f02541: add rax, qword ptr [rbp - 0x140]
    rax = t121;

    // 0x140f02548: mov r11, qword ptr [rbp - 0x78]
    r11 = v4780;

    // 0x140f0254c: imul rax, r11
    rax = t122;

    // 0x140f02550: mov r9, qword ptr [rbp - 0x120]
    r9 = v5250;

    // 0x140f02557: sub r9, rax
    r9 = t123;

    // 0x140f02564: add rdx, r9
    rdx = t124;

    // 0x140f0256c: add rdx, rax
    rdx = v7649;

    // 0x140f02579: sub rax, rdx
    rax = t125;

    // 0x140f02581: mov r9, qword ptr [rbp - 0x70]
    r9 = v5449;

    // 0x140f02585: sub r9, rdx
    r9 = t126;

    // 0x140f02588: sub r9, rax
    r9 = v7701;

    // 0x140f0258b: mov r10, r9
    r10 = v7709;

    // 0x140f02598: add r9, r10
    r9 = t127;

    // 0x140f025a0: mov r10, qword ptr [rbp - 0x68]
    r10 = v5602;

    // 0x140f025a4: sub r10, rdx
    r10 = t128;

    // 0x140f025a7: sub r10, rax
    r10 = v7735;

    // 0x140f025aa: sub r10, r9
    r10 = v7743;

    // 0x140f025ad: mov rbx, r10
    rbx = v7751;

    // 0x140f025ba: add r10, rbx
    r10 = t129;

    // 0x140f025bd: add rdx, qword ptr [rbp - 0xc0]
    rdx = t130;

    // 0x140f025c4: add rdx, rax
    rdx = v7771;

    // 0x140f025c7: add rdx, r9
    rdx = v7779;

    // 0x140f025d4: add r9, rdx
    r9 = t131;

    // 0x140f025db: add r9, r10
    r9 = v7797;

    // 0x140f025de: mov rax, r11
    rax = v7647;

    // 0x140f025e8: sub r8, rsi
    r8 = v7189;

    // 0x140f025f5: add rdx, r8
    rdx = t132;

    // 0x140f02606: imul rax, r9
    rax = t133;

    // 0x140f0260a: sub r8, rdx
    r8 = v7830;

    // 0x140f0260d: add r8, r9
    r8 = t134;

    // 0x140f02614: add rax, qword ptr [rbp - 0x148]
    rax = t135;

    // 0x140f0261b: add rax, r13
    rax = t136;

    // 0x140f0261e: add rax, rdi
    rax = v7886;

    // 0x140f02621: add rax, rsi
    rax = v7894;

    // 0x140f02624: add rax, rdx
    rax = v7902;

    // 0x140f02627: add rax, r8
    rax = v7910;

    // 0x140f02634: add rcx, rax
    rcx = t137;

    // 0x140f02637: add rcx, qword ptr [rbp - 0x30]
    rcx = t138;

    // 0x140f0263b: mov r12, r14
    r12 = v7337;

    // 0x140f02645: pop rbp
    rbp = v2057;

    // 0x1403b7f6b: mov rsp, r12
    rsp = v7944;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6003;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6197;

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
    r9 = v6780;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7329;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7389;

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
    rbx = v7442;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7618;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7978;

    // 0x14014ff7b: mov rax, rcx
    rax = v7972;

    // 0x14014ff88: mov r10, rsi
    r10 = v8106;

    // 0x14014ff8b: imul r10, r8
    r10 = t139;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8114;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t140;

    // 0x14014ff96: mov rcx, r10
    rcx = v8114;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t141;

    // 0x14014ff9d: shr rbx, cl
    rbx = t142;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8028;

    // 0x14014ffa3: xor rbx, r10
    rbx = t143;

    // 0x14014ffa6: imul rbx, r8
    rbx = t144;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t145;

    // 0x14014ffad: shl rax, 0x30
    rax = t146;

    // 0x14014ffb1: or rax, r9
    rax = t147;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t148;

    // 0x14014ffc9: neg rcx
    rcx = t149;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t150;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t151;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t152;

    // 0x14014fff8: imul rdx, rbx
    rdx = t153;

    // 0x140150003: sub r9, rdx
    r9 = t154;

    // 0x140150006: mov rdx, rax
    rdx = v8170;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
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
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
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
    *(uint8_t*)0x7fff001feecf = t176;
    *(uint8_t*)0x7fff001feece = t177;
    *(uint8_t*)0x7fff001feecd = t178;
    *(uint8_t*)0x7fff001feecc = t179;
    *(uint8_t*)0x7fff001feecb = t180;
    *(uint8_t*)0x7fff001feeca = t181;
    *(uint8_t*)0x7fff001feec9 = t182;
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
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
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
    *(uint8_t*)0x7fff001fef2f = t190;
    *(uint8_t*)0x7fff001fef2e = t191;
    *(uint8_t*)0x7fff001fef2d = t192;
    *(uint8_t*)0x7fff001fef2c = t193;
    *(uint8_t*)0x7fff001fef2b = t194;
    *(uint8_t*)0x7fff001fef2a = t195;
    *(uint8_t*)0x7fff001fef29 = t196;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t197;
    *(uint8_t*)0x7fff001fef3e = t198;
    *(uint8_t*)0x7fff001fef3d = t199;
    *(uint8_t*)0x7fff001fef3c = t200;
    *(uint8_t*)0x7fff001fef3b = t201;
    *(uint8_t*)0x7fff001fef3a = t202;
    *(uint8_t*)0x7fff001fef39 = t203;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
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
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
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

    // 0x14040c57f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425bf6bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425bf6cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f0158a: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f015a5: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140f015c7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x140f015f3: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xdc30c4ec5dc80317;

    // 0x140f01606: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xdc30c4ec5dc80318;

    // 0x140f01610: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140f0161f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1f7252b6fdf31e;

    // 0x140f01626: mov dword ptr [rbp - 0x40], edi
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x140f01635: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1f7252b6fdf31d;

    // 0x140f0163c: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2957;

    // 0x140f0164d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x140f01690: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3074;

    // 0x140f0169b: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3091;

    // 0x140f01711: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3167;

    // 0x140f01740: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3117;

    // 0x140f01759: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf57881cefd166008;

    // 0x140f01760: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140f01773: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x6ff158713b5647;

    // 0x140f0177a: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140f0178d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe4ec8cfc74ce04f4;

    // 0x140f01793: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3409;

    // 0x140f01808: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f0180f: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3554;

    // 0x140f0181d: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3430;

    // 0x140f01849: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xba;
    *(uint8_t*)0x7fff001fed46 = 0x45;
    *(uint8_t*)0x7fff001fed45 = 0x66;
    *(uint8_t*)0x7fff001fed44 = 0x3a;
    *(uint8_t*)0x7fff001fed43 = 0xae;
    *(uint8_t*)0x7fff001fed42 = 0x44;
    *(uint8_t*)0x7fff001fed41 = 0xd1;
    *(uint64_t*)0x7fff001fed40 = v3526;

    // 0x140f0185c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f01862: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x1;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x140f018a3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f018ab: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x140f018d5: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x9f;

    // 0x140f0190a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3854;

    // 0x140f0191e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3875;

    // 0x140f019d0: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3938;

    // 0x140f01a25: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4024;

    // 0x140f01a63: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4245;

    // 0x140f01b4d: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4504;

    // 0x140f01b57: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t239;
    *(uint8_t*)0x7fff001fecf6 = t240;
    *(uint8_t*)0x7fff001fecf5 = t241;
    *(uint8_t*)0x7fff001fecf4 = t242;
    *(uint8_t*)0x7fff001fecf3 = t243;
    *(uint8_t*)0x7fff001fecf2 = t244;
    *(uint8_t*)0x7fff001fecf1 = t245;
    *(uint64_t*)0x7fff001fecf0 = v4519;

    // 0x140f01bab: cmp rdi, rax
    *(bytes<0>*)<sym> = t246;

    // 0x140f01bb1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x64;
    *(uint8_t*)0x7fff001fed76 = 0xac;
    *(uint8_t*)0x7fff001fed75 = 0xab;
    *(uint8_t*)0x7fff001fed74 = 0xd9;
    *(uint8_t*)0x7fff001fed73 = 0x48;
    *(uint8_t*)0x7fff001fed72 = 0xe3;
    *(uint8_t*)0x7fff001fed71 = 0x3f;
    *(uint64_t*)0x7fff001fed70 = v4629;

    // 0x140f01bc4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v4646;

    // 0x140f01bd2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t247;
    *(uint8_t*)0x7fff001fed36 = t248;
    *(uint8_t*)0x7fff001fed35 = t249;
    *(uint8_t*)0x7fff001fed34 = t250;
    *(uint8_t*)0x7fff001fed33 = t251;
    *(uint8_t*)0x7fff001fed32 = t252;
    *(uint8_t*)0x7fff001fed31 = t253;
    *(uint64_t*)0x7fff001fed30 = v4659;

    // 0x140f01be0: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t254;
    *(uint8_t*)0x7fff001fed0e = t255;
    *(uint8_t*)0x7fff001fed0d = t256;
    *(uint8_t*)0x7fff001fed0c = t257;
    *(uint8_t*)0x7fff001fed0b = t258;
    *(uint8_t*)0x7fff001fed0a = t259;
    *(uint8_t*)0x7fff001fed09 = t260;
    *(uint64_t*)0x7fff001fed08 = v4672;

    // 0x140f01bee: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t261;
    *(uint8_t*)0x7fff001fed96 = t262;
    *(uint8_t*)0x7fff001fed95 = t263;
    *(uint8_t*)0x7fff001fed94 = t264;
    *(uint8_t*)0x7fff001fed93 = t265;
    *(uint8_t*)0x7fff001fed92 = t266;
    *(uint8_t*)0x7fff001fed91 = t267;
    *(uint64_t*)0x7fff001fed90 = v4685;

    // 0x140f01bfc: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4698;

    // 0x140f01c0a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t268;
    *(uint8_t*)0x7fff001fed86 = t269;
    *(uint8_t*)0x7fff001fed85 = t270;
    *(uint8_t*)0x7fff001fed84 = t271;
    *(uint8_t*)0x7fff001fed83 = t272;
    *(uint8_t*)0x7fff001fed82 = t273;
    *(uint8_t*)0x7fff001fed81 = t274;
    *(uint64_t*)0x7fff001fed80 = v4711;

    // 0x140f01c31: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4732;

    // 0x140f01c43: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4747;

    // 0x140f01c58: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4762;

    // 0x140f01c67: and eax, r15d
    *(bytes<0>*)<sym> = t275;

    // 0x140f01c6d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t276;
    *(uint8_t*)0x7fff001fedbe = t277;
    *(uint8_t*)0x7fff001fedbd = t278;
    *(uint8_t*)0x7fff001fedbc = t279;
    *(uint8_t*)0x7fff001fedbb = t280;
    *(uint8_t*)0x7fff001fedba = t281;
    *(uint8_t*)0x7fff001fedb9 = t282;
    *(uint64_t*)0x7fff001fedb8 = v4780;

    // 0x140f01d01: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x66;
    *(uint8_t*)0x7fff001fed5e = 0x49;
    *(uint8_t*)0x7fff001fed5d = 0xae;
    *(uint8_t*)0x7fff001fed5c = 0x7d;
    *(uint8_t*)0x7fff001fed5b = 0x7b;
    *(uint8_t*)0x7fff001fed5a = 0x3b;
    *(uint8_t*)0x7fff001fed59 = 0x14;
    *(uint64_t*)0x7fff001fed58 = v4951;

    // 0x140f01d1f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xa4;
    *(uint8_t*)0x7fff001fed56 = 0xa2;
    *(uint8_t*)0x7fff001fed55 = 0xf5;
    *(uint8_t*)0x7fff001fed54 = 0x9b;
    *(uint8_t*)0x7fff001fed53 = 0x91;
    *(uint8_t*)0x7fff001fed52 = 0xee;
    *(uint8_t*)0x7fff001fed51 = 0x7d;
    *(uint64_t*)0x7fff001fed50 = v4991;

    // 0x140f01d35: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5017;

    // 0x140f01d64: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4728;

    // 0x140f01d91: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5113;

    // 0x140f01db2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x46;
    *(uint8_t*)0x7fff001fed66 = 0x96;
    *(uint8_t*)0x7fff001fed65 = 0xbd;
    *(uint8_t*)0x7fff001fed64 = 0x55;
    *(uint8_t*)0x7fff001fed63 = 0x71;
    *(uint8_t*)0x7fff001fed62 = 0xe9;
    *(uint8_t*)0x7fff001fed61 = 0x5;
    *(uint64_t*)0x7fff001fed60 = v5155;

    // 0x140f01dcd: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5179;

    // 0x140f01e00: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0xcf;
    *(uint8_t*)0x7fff001fed16 = 0xc;
    *(uint8_t*)0x7fff001fed15 = 0xed;
    *(uint8_t*)0x7fff001fed14 = 0xa1;
    *(uint8_t*)0x7fff001fed13 = 0xd4;
    *(uint8_t*)0x7fff001fed12 = 0xf7;
    *(uint8_t*)0x7fff001fed11 = 0xb7;
    *(uint64_t*)0x7fff001fed10 = v5250;

    // 0x140f01e35: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5326;

    // 0x140f01eaa: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x77;
    *(uint8_t*)0x7fff001fedc6 = 0xaa;
    *(uint8_t*)0x7fff001fedc5 = 0x38;
    *(uint8_t*)0x7fff001fedc4 = 0xe1;
    *(uint8_t*)0x7fff001fedc3 = 0xbc;
    *(uint8_t*)0x7fff001fedc2 = 0x8d;
    *(uint8_t*)0x7fff001fedc1 = 0xa6;
    *(uint64_t*)0x7fff001fedc0 = v5449;

    // 0x140f01ebd: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5480;

    // 0x140f01f22: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x33;
    *(uint8_t*)0x7fff001fedce = 0xd1;
    *(uint8_t*)0x7fff001fedcd = 0xb6;
    *(uint8_t*)0x7fff001fedcc = 0xae;
    *(uint8_t*)0x7fff001fedcb = 0x6;
    *(uint8_t*)0x7fff001fedca = 0x47;
    *(uint8_t*)0x7fff001fedc9 = 0x4b;
    *(uint64_t*)0x7fff001fedc8 = v5602;

    // 0x140f01f2d: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5422;

    // 0x140f01f71: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5549;

    // 0x140f01f78: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t283;
    *(uint8_t*)0x7fff001fee06 = t284;
    *(uint8_t*)0x7fff001fee05 = t285;
    *(uint8_t*)0x7fff001fee04 = t286;
    *(uint8_t*)0x7fff001fee03 = t287;
    *(uint8_t*)0x7fff001fee02 = t288;
    *(uint8_t*)0x7fff001fee01 = t289;
    *(uint64_t*)0x7fff001fee00 = v5740;

    // 0x140f0201e: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5961;

    // 0x140f020ec: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6238;

    // 0x140f02105: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t290;
    *(uint8_t*)0x7fff001fee46 = t291;
    *(uint8_t*)0x7fff001fee45 = t292;
    *(uint8_t*)0x7fff001fee44 = t293;
    *(uint8_t*)0x7fff001fee43 = t294;
    *(uint8_t*)0x7fff001fee42 = t295;
    *(uint8_t*)0x7fff001fee41 = t296;
    *(uint64_t*)0x7fff001fee40 = v6274;

    // 0x140f02108: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
    *(uint64_t*)0x7fff001fee48 = v6003;

    // 0x140f0210c: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t304;
    *(uint8_t*)0x7fff001fee76 = t305;
    *(uint8_t*)0x7fff001fee75 = t306;
    *(uint8_t*)0x7fff001fee74 = t307;
    *(uint8_t*)0x7fff001fee73 = t308;
    *(uint8_t*)0x7fff001fee72 = t309;
    *(uint8_t*)0x7fff001fee71 = t310;
    *(uint64_t*)0x7fff001fee70 = v6197;

    // 0x140f02126: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6311;

    // 0x140f0215e: mov qword ptr [r8 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6399;

    // 0x140f021a4: or ebx, r8d
    *(bytes<0>*)<sym> = t311;

    // 0x140f021a7: cmp rsi, rdi
    *(bytes<0>*)<sym> = t312;

    // 0x140f021aa: adc r9d, r8d
    *(bytes<0>*)<sym> = t313;

    // 0x140f021b0: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6456;

    // 0x140f021b3: sbb r9d, ebx
    *(bytes<0>*)<sym> = t314;

    // 0x140f021bd: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t315;
    *(uint8_t*)0x7fff001fee16 = t316;
    *(uint8_t*)0x7fff001fee15 = t317;
    *(uint8_t*)0x7fff001fee14 = t318;
    *(uint8_t*)0x7fff001fee13 = t319;
    *(uint8_t*)0x7fff001fee12 = t320;
    *(uint8_t*)0x7fff001fee11 = t321;
    *(uint64_t*)0x7fff001fee10 = v6537;

    // 0x140f0229b: cmp r14, r9
    *(bytes<0>*)<sym> = v6656;

    // 0x140f022a5: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v6780;

    // 0x140f022ac: cmp rdi, r9
    *(bytes<0>*)<sym> = v6687;

    // 0x140f022c7: cmp rsi, r11
    *(bytes<0>*)<sym> = v6797;

    // 0x140f022d3: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f02371: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t329;
    *(uint8_t*)0x7fff001fedfe = t330;
    *(uint8_t*)0x7fff001fedfd = t331;
    *(uint8_t*)0x7fff001fedfc = t332;
    *(uint8_t*)0x7fff001fedfb = t333;
    *(uint8_t*)0x7fff001fedfa = t334;
    *(uint8_t*)0x7fff001fedf9 = t335;
    *(uint64_t*)0x7fff001fedf8 = v7072;

    // 0x140f0239e: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7131;

    // 0x140f02450: mov qword ptr [r14 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t336;
    *(uint8_t*)0x7fff001fef36 = t337;
    *(uint8_t*)0x7fff001fef35 = t338;
    *(uint8_t*)0x7fff001fef34 = t339;
    *(uint8_t*)0x7fff001fef33 = t340;
    *(uint8_t*)0x7fff001fef32 = t341;
    *(uint8_t*)0x7fff001fef31 = t342;
    *(uint64_t*)0x7fff001fef30 = v7329;

    // 0x140f0247c: mov qword ptr [r14 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v7389;

    // 0x140f024a5: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t343;
    *(uint8_t*)0x7fff001fef96 = t344;
    *(uint8_t*)0x7fff001fef95 = t345;
    *(uint8_t*)0x7fff001fef94 = t346;
    *(uint8_t*)0x7fff001fef93 = t347;
    *(uint8_t*)0x7fff001fef92 = t348;
    *(uint8_t*)0x7fff001fef91 = t349;
    *(uint64_t*)0x7fff001fef90 = v7442;

    // 0x140f024d2: mov qword ptr [r14 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7484;

    // 0x140f024d9: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7471;

    // 0x140f02530: mov qword ptr [r14 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
    *(uint64_t*)0x7fff001fefb0 = v7618;

    // 0x140f025e1: mov qword ptr [r14 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t357;
    *(uint8_t*)0x7fff001fefde = t358;
    *(uint8_t*)0x7fff001fefdd = t359;
    *(uint8_t*)0x7fff001fefdc = t360;
    *(uint8_t*)0x7fff001fefdb = t361;
    *(uint8_t*)0x7fff001fefda = t362;
    *(uint8_t*)0x7fff001fefd9 = t363;
    *(uint64_t*)0x7fff001fefd8 = v7809;

    // 0x1403b7f6e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x7f;
    *(uint64_t*)0x7fff001fee38 = 0x1403b7f73;

    // 0x1403b7f7b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x7f;
    *(uint64_t*)0x7fff001feff8 = 0x1403b7f7f;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t364;
    *(uint8_t*)0x7fff001feff6 = t365;
    *(uint8_t*)0x7fff001feff5 = t366;
    *(uint8_t*)0x7fff001feff4 = t367;
    *(uint8_t*)0x7fff001feff3 = t368;
    *(uint8_t*)0x7fff001feff2 = t369;
    *(uint8_t*)0x7fff001feff1 = t370;
    *(uint64_t*)0x7fff001feff0 = v7984;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t371;
    *(uint8_t*)0x7fff001fefee = t372;
    *(uint8_t*)0x7fff001fefed = t373;
    *(uint8_t*)0x7fff001fefec = t374;
    *(uint8_t*)0x7fff001fefeb = t375;
    *(uint8_t*)0x7fff001fefea = t376;
    *(uint8_t*)0x7fff001fefe9 = t377;
    *(uint64_t*)0x7fff001fefe8 = v7992;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t378;
    *(uint8_t*)0x7fff001fefe6 = t379;
    *(uint8_t*)0x7fff001fefe5 = t380;
    *(uint8_t*)0x7fff001fefe4 = t381;
    *(uint8_t*)0x7fff001fefe3 = t382;
    *(uint8_t*)0x7fff001fefe2 = t383;
    *(uint8_t*)0x7fff001fefe1 = t384;
    *(uint64_t*)0x7fff001fefe0 = v8024;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t385;
    *(uint8_t*)0x7fff001fefde = t386;
    *(uint8_t*)0x7fff001fefdd = t387;
    *(uint8_t*)0x7fff001fefdc = t388;
    *(uint8_t*)0x7fff001fefdb = t389;
    *(uint8_t*)0x7fff001fefda = t390;
    *(uint8_t*)0x7fff001fefd9 = t391;
    *(uint64_t*)0x7fff001fefd8 = v8022;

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
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;
```
