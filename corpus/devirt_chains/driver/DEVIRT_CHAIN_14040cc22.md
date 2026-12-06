# Devirtualized pseudocode — chain driver_14040cc22

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040cc22` |
| seed | `0xaec2d66283938b33` |
| insns_emulated | `4000` |
| expected_insns | `1481` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdcb2e7e611b989f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1406 |
| raw mem_writes | 6219 |
| stmts after lifting | 2791 |
| constant-only writes before fold | 1718 |
| constant-only writes after fold  | 1718 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 1054 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0xdcb2e7e611b976c2
   rcx = 0x0
   rdx = 0x7fff001ff300
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xdcb2e7e611b989f6
```

## CSE common sub-expressions

```
    t1 = (v3425 + v3406)
    t2 = (v3469 & v3467)
    t3 = (0x8 + v3465)
    t4 = (v3478 & v3467)
    t5 = (v3487 >> 0x26)
    t6 = zext<?>(v3504)
    t7 = zext<?>(v3507)
    t8 = (v3508 << 0x26)
    t9 = (v3480 - v3315)
   t10 = (v3523 + v3516)
   t11 = (v3543 - v3315)
   t12 = (v3465 + 0x18)
   t13 = (v3568 & v3467)
   t14 = zext<?>(v3593)
   t15 = (v3594 << 0x26)
   t16 = (v3578 - v3315)
   t17 = (v3609 + v3602)
   t18 = (v3762 >> 0x26)
   t19 = (0x10 + v3749)
   t20 = (v3771 & v3576)
   t21 = zext<?>(v3788)
   t22 = (v3789 << 0x26)
   t23 = (v3773 - v3936)
   t24 = (v3938 + v3929)
   t25 = (0x43 + v5785)
   t26 = (v5787 & v5789)
   t27 = (v5804 >> 0x26)
   t28 = zext<?>(v5821)
   t29 = (v5822 << 0x26)
   t30 = (v5791 - v5852)
   t31 = (v5854 + v5845)
   t32 = (v7212 + v7210)
   t33 = (v7543 ^ v7539)
   t34 = (v7545 * v7539)
   t35 = (v7556 >> 0x3c)
   t36 = (v7582 >> 0x20)
   t37 = zext<?>(v7593)
   t38 = (v7586 >> (zext<64>(extract<7:0>(v7558)) & 0x3f))
   t39 = (v7596 ^ v7552)
   t40 = (v7615 * v7539)
   t41 = (v7628 ^ v7626)
   t42 = (v7630 * v7626)
   t43 = (v7641 >> 0x3c)
   t44 = (v7650 >> 0x20)
   t45 = zext<?>(v7661)
   t46 = (v7654 >> (zext<64>(extract<7:0>(v7643)) & 0x3f))
   t47 = (v7664 ^ v7637)
   t48 = (v7671 * v7626)
   t49 = (v7622 ^ v7678)
   t50 = (v7703 ^ v7696)
   t51 = concat(0x0, ((v7717 == 0) ? 0x1 : 0x0))
   t52 = (v7734 ^ v7732)
   t53 = (v7736 * v7732)
   t54 = (v7747 >> 0x3c)
   t55 = (v7756 >> 0x20)
   t56 = zext<?>(v7767)
   t57 = (v7760 >> (zext<64>(extract<7:0>(v7749)) & 0x3f))
   t58 = (v7770 ^ v7743)
   t59 = (v7777 * v7732)
   t60 = (v7784 ^ v7678)
   t61 = (v7795 ^ v7788)
   t62 = concat(0x0, ((v7809 == 0) ? 0x1 : 0x0))
   t63 = (v7804 | v7712)
   t64 = concat(0xd6fdcb12305850, ((v7829 == 1) ? 0x1 : 0x0))
   t65 = (v7835 ^ v7833)
   t66 = (v7837 * v7833)
   t67 = (v7848 >> 0x3c)
   t68 = (v7857 >> 0x20)
   t69 = zext<?>(v7868)
   t70 = (v7861 >> (zext<64>(extract<7:0>(v7850)) & 0x3f))
   t71 = (v7871 ^ v7844)
   t72 = (v7878 * v7833)
   t73 = concat(0x0, (0x1 & ((v7829 == 1) ? 0x1 : 0x0)))
   t74 = (v7885 ^ v7678)
   t75 = concat(0x0, ((v7920 == 0) ? 0x1 : 0x0))
   t76 = concat(0x0, ((v7920 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v7940)
   t78 = zext<?>(v7943)
   t79 = (v7966 ^ v7964)
   t80 = (v7968 * v7964)
   t81 = (v7979 >> 0x3c)
   t82 = (v7988 >> 0x20)
   t83 = zext<?>(v8001)
   t84 = (v7994 >> (zext<64>(extract<7:0>(v7981)) & 0x3f))
   t85 = (v8004 ^ v7990)
   t86 = (v8011 * v7964)
   t87 = (v8018 ^ v7678)
   t88 = (v8042 - v7692)
   t89 = (v8058 + v8050)
   t90 = concat(extract<63:8>(v7981), 0xac)
   t91 = zext<?>(v8098)
   t92 = zext<?>(v8154)
   t93 = zext<?>(v8226)
   t94 = (v8272 * v7951)
   t95 = (v8274 + v7692)
   t96 = (v8321 - v8319)
   t97 = concat(extract<63:8>(v7951), 0x0)
   t98 = zext<?>(v8383)
   t99 = zext<?>(v8504)
  t100 = zext<?>(v8507)
  t101 = (v8552 - v8274)
  t102 = (v8576 + v8568)
  t103 = (v8643 - v8662)
  t104 = (v8678 + v8670)
  t105 = (v8697 + v8300)
  t106 = (v8729 + v8721)
  t107 = (v8843 - v8881)
  t108 = (v8897 * v7944)
  t109 = -(v8877)
  t110 = (v8911 - v8899)
  t111 = (v8933 - v8877)
  t112 = (v8941 - v8899)
  t113 = (v8889 - v8957)
  t114 = (v8973 + v8957)
  t115 = (v9001 + v9017)
  t116 = (v9134 - v9130)
  t117 = (v9248 * v9256)
  t118 = (v9238 - v9258)
  t119 = (v9270 + v9262)
  t120 = (v9294 + v9286)
  t121 = (v9142 * v9317)
  t122 = (v9166 - v9324)
  t123 = (v9328 + v9336)
  t124 = (v9346 + v9324)
  t125 = (v9393 - v9439)
  t126 = (v9447 * v9317)
  t127 = (v9455 + v9439)
  t128 = -(v9459)
  t129 = (v9530 * v9538)
  t130 = (v9540 + v9520)
  t131 = -(v9544)
  t132 = (v9633 | v7811)
  t133 = (v9640 | v7922)
  t134 = (v9668 * v9661)
  t135 = (v9674 + v9670)
  t136 = (v9699 * v9661)
  t137 = (v9705 + v9701)
  t138 = (v9751 | v9538)
  t139 = (v9774 * v9741)
  t140 = (v9804 - v9806)
  t141 = (v9818 * v9317)
  t142 = (v9832 - v9826)
  t143 = (v9840 + v9848)
  t144 = (v9868 + v9826)
  t145 = (v9886 + v9884)
  t146 = (v9953 - v9945)
  t147 = (v9963 + v9955)
  t148 = (v9965 * v7944)
  t149 = (v9973 + v9945)
  t150 = (v9985 - v9977)
  t151 = (v9977 + v3797)
  t152 = (v10007 + v9999)
  t153 = (v10050 + v10042)
  t154 = (v10080 + v9258)
  t155 = (v10120 + v10112)
  t156 = (v10122 + v8822)
  t157 = extract<63:56>(v2048)
  t158 = extract<55:48>(v2048)
  t159 = extract<47:40>(v2048)
  t160 = extract<39:32>(v2048)
  t161 = extract<31:24>(v2048)
  t162 = extract<23:16>(v2048)
  t163 = extract<15:8>(v2048)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2054)
  t172 = extract<55:48>(v2054)
  t173 = extract<47:40>(v2054)
  t174 = extract<39:32>(v2054)
  t175 = extract<31:24>(v2054)
  t176 = extract<23:16>(v2054)
  t177 = extract<15:8>(v2054)
  t178 = extract<63:56>(v2058)
  t179 = extract<55:48>(v2058)
  t180 = extract<47:40>(v2058)
  t181 = extract<39:32>(v2058)
  t182 = extract<31:24>(v2058)
  t183 = extract<23:16>(v2058)
  t184 = extract<15:8>(v2058)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2053)
  t200 = extract<55:48>(v2053)
  t201 = extract<47:40>(v2053)
  t202 = extract<39:32>(v2053)
  t203 = extract<31:24>(v2053)
  t204 = extract<23:16>(v2053)
  t205 = extract<15:8>(v2053)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2057)
  t214 = extract<55:48>(v2057)
  t215 = extract<47:40>(v2057)
  t216 = extract<39:32>(v2057)
  t217 = extract<31:24>(v2057)
  t218 = extract<23:16>(v2057)
  t219 = extract<15:8>(v2057)
  t220 = extract<63:56>(v2403)
  t221 = extract<55:48>(v2403)
  t222 = extract<47:40>(v2403)
  t223 = extract<39:32>(v2403)
  t224 = extract<31:24>(v2403)
  t225 = extract<23:16>(v2403)
  t226 = extract<15:8>(v2403)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<63:56>(v3427)
  t242 = extract<55:48>(v3427)
  t243 = extract<47:40>(v3427)
  t244 = extract<39:32>(v3427)
  t245 = extract<31:24>(v3427)
  t246 = extract<23:16>(v3427)
  t247 = extract<15:8>(v3427)
  t248 = (v3480 - v3471)
  t249 = extract<31:0>(v3489)
  t250 = (v3504 + zext<?>(v3498))
  t251 = (v3578 - v3471)
  t252 = (extract<31:0>(v3489) + zext<?>(v3587))
  t253 = extract<63:56>(v3749)
  t254 = extract<55:48>(v3749)
  t255 = extract<47:40>(v3749)
  t256 = extract<39:32>(v3749)
  t257 = extract<31:24>(v3749)
  t258 = extract<23:16>(v3749)
  t259 = extract<15:8>(v3749)
  t260 = (v3773 - 0x10)
  t261 = (extract<31:0>(v3764) + zext<?>(v3782))
  t262 = extract<63:56>(v3810)
  t263 = extract<55:48>(v3810)
  t264 = extract<47:40>(v3810)
  t265 = extract<39:32>(v3810)
  t266 = extract<31:24>(v3810)
  t267 = extract<23:16>(v3810)
  t268 = extract<15:8>(v3810)
  t269 = extract<63:56>(v3823)
  t270 = extract<55:48>(v3823)
  t271 = extract<47:40>(v3823)
  t272 = extract<39:32>(v3823)
  t273 = extract<31:24>(v3823)
  t274 = extract<23:16>(v3823)
  t275 = extract<15:8>(v3823)
  t276 = extract<63:56>(v3836)
  t277 = extract<55:48>(v3836)
  t278 = extract<47:40>(v3836)
  t279 = extract<39:32>(v3836)
  t280 = extract<31:24>(v3836)
  t281 = extract<23:16>(v3836)
  t282 = extract<15:8>(v3836)
  t283 = extract<63:56>(v3849)
  t284 = extract<55:48>(v3849)
  t285 = extract<47:40>(v3849)
  t286 = extract<39:32>(v3849)
  t287 = extract<31:24>(v3849)
  t288 = extract<23:16>(v3849)
  t289 = extract<15:8>(v3849)
  t290 = extract<63:56>(v3875)
  t291 = extract<55:48>(v3875)
  t292 = extract<47:40>(v3875)
  t293 = extract<39:32>(v3875)
  t294 = extract<31:24>(v3875)
  t295 = extract<23:16>(v3875)
  t296 = extract<15:8>(v3875)
  t297 = (v5791 - 0x43)
  t298 = (extract<31:0>(v5806) + zext<?>(v5815))
  t299 = extract<63:56>(v7214)
  t300 = extract<55:48>(v7214)
  t301 = extract<47:40>(v7214)
  t302 = extract<39:32>(v7214)
  t303 = extract<31:24>(v7214)
  t304 = extract<23:16>(v7214)
  t305 = extract<15:8>(v7214)
  t306 = extract<31:0>(v7558)
  t307 = extract<31:0>(v7643)
  t308 = extract<31:0>(v7749)
  t309 = extract<31:0>(v7850)
  t310 = (v7898 - v7905)
  t311 = (0x1 & ((v7829 == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v7939)
  t313 = (extract<31:0>(v7937) & v7940)
  t314 = extract<63:56>(v7944)
  t315 = extract<55:48>(v7944)
  t316 = extract<47:40>(v7944)
  t317 = extract<39:32>(v7944)
  t318 = extract<31:24>(v7943)
  t319 = extract<23:16>(v7943)
  t320 = extract<15:8>(v7943)
  t321 = extract<31:0>(v7981)
  t322 = extract<63:56>(v8022)
  t323 = extract<55:48>(v8022)
  t324 = extract<47:40>(v8022)
  t325 = extract<39:32>(v8022)
  t326 = extract<31:24>(v8022)
  t327 = extract<23:16>(v8022)
  t328 = extract<15:8>(v8022)
  t329 = extract<31:0>(v8096)
  t330 = extract<63:56>(v8274)
  t331 = extract<55:48>(v8274)
  t332 = extract<47:40>(v8274)
  t333 = extract<39:32>(v8274)
  t334 = extract<31:24>(v8274)
  t335 = extract<23:16>(v8274)
  t336 = extract<15:8>(v8274)
  t337 = extract<63:56>(v8300)
  t338 = extract<55:48>(v8300)
  t339 = extract<47:40>(v8300)
  t340 = extract<39:32>(v8300)
  t341 = extract<31:24>(v8300)
  t342 = extract<23:16>(v8300)
  t343 = extract<15:8>(v8300)
  t344 = extract<63:56>(v8822)
  t345 = extract<55:48>(v8822)
  t346 = extract<47:40>(v8822)
  t347 = extract<39:32>(v8822)
  t348 = extract<31:24>(v8822)
  t349 = extract<23:16>(v8822)
  t350 = extract<15:8>(v8822)
  t351 = extract<63:56>(v9031)
  t352 = extract<55:48>(v9031)
  t353 = extract<47:40>(v9031)
  t354 = extract<39:32>(v9031)
  t355 = extract<31:24>(v9031)
  t356 = extract<23:16>(v9031)
  t357 = extract<15:8>(v9031)
  t358 = extract<63:56>(v9368)
  t359 = extract<55:48>(v9368)
  t360 = extract<47:40>(v9368)
  t361 = extract<39:32>(v9368)
  t362 = extract<31:24>(v9368)
  t363 = extract<23:16>(v9368)
  t364 = extract<15:8>(v9368)
  t365 = extract<63:56>(v9487)
  t366 = extract<55:48>(v9487)
  t367 = extract<47:40>(v9487)
  t368 = extract<39:32>(v9487)
  t369 = extract<31:24>(v9487)
  t370 = extract<23:16>(v9487)
  t371 = extract<15:8>(v9487)
  t372 = extract<63:56>(v9610)
  t373 = extract<55:48>(v9610)
  t374 = extract<47:40>(v9610)
  t375 = extract<39:32>(v9610)
  t376 = extract<31:24>(v9610)
  t377 = extract<23:16>(v9610)
  t378 = extract<15:8>(v9610)
  t379 = extract<63:56>(v9785)
  t380 = extract<55:48>(v9785)
  t381 = extract<47:40>(v9785)
  t382 = extract<39:32>(v9785)
  t383 = extract<31:24>(v9785)
  t384 = extract<23:16>(v9785)
  t385 = extract<15:8>(v9785)
  t386 = extract<63:56>(v9900)
  t387 = extract<55:48>(v9900)
  t388 = extract<47:40>(v9900)
  t389 = extract<39:32>(v9900)
  t390 = extract<31:24>(v9900)
  t391 = extract<23:16>(v9900)
  t392 = extract<15:8>(v9900)
  t393 = extract<63:56>(v10017)
  t394 = extract<55:48>(v10017)
  t395 = extract<47:40>(v10017)
  t396 = extract<39:32>(v10017)
  t397 = extract<31:24>(v10017)
  t398 = extract<23:16>(v10017)
  t399 = extract<15:8>(v10017)
  t400 = extract<7:0>(v10198)
  t401 = (0x2 * extract<7:0>(v10198))
  t402 = (0x3 * extract<7:0>(v10198))
  t403 = (0x4 * extract<7:0>(v10198))
  t404 = (0x5 * extract<7:0>(v10198))
  t405 = (0x6 * extract<7:0>(v10198))
  t406 = (0x7 * extract<7:0>(v10198))
  t407 = (0x8 * extract<7:0>(v10198))
  t408 = (0x9 * extract<7:0>(v10198))
  t409 = (0xa * extract<7:0>(v10198))
  t410 = (0xb * extract<7:0>(v10198))
  t411 = (0xc * extract<7:0>(v10198))
  t412 = (0xd * extract<7:0>(v10198))
  t413 = (0xe * extract<7:0>(v10198))
  t414 = (0xf * extract<7:0>(v10198))
  t415 = (0x10 * extract<7:0>(v10198))
  t416 = (0x11 * extract<7:0>(v10198))
  t417 = (0x12 * extract<7:0>(v10198))
  t418 = (0x13 * extract<7:0>(v10198))
  t419 = (0x14 * extract<7:0>(v10198))
  t420 = (0x15 * extract<7:0>(v10198))
  t421 = (0x16 * extract<7:0>(v10198))
  t422 = (0x17 * extract<7:0>(v10198))
  t423 = (0x18 * extract<7:0>(v10198))
  t424 = (0x19 * extract<7:0>(v10198))
  t425 = (0x1a * extract<7:0>(v10198))
  t426 = (0x1b * extract<7:0>(v10198))
  t427 = (0x1c * extract<7:0>(v10198))
  t428 = (0x1d * extract<7:0>(v10198))
  t429 = (0x1e * extract<7:0>(v10198))
  t430 = (0x1f * extract<7:0>(v10198))
  t431 = (0x20 * extract<7:0>(v10198))
  t432 = (0x21 * extract<7:0>(v10198))
  t433 = (0x22 * extract<7:0>(v10198))
  t434 = (0x23 * extract<7:0>(v10198))
  t435 = (0x24 * extract<7:0>(v10198))
  t436 = (0x25 * extract<7:0>(v10198))
  t437 = (0x26 * extract<7:0>(v10198))
  t438 = (0x27 * extract<7:0>(v10198))
  t439 = (0x28 * extract<7:0>(v10198))
  t440 = (0x29 * extract<7:0>(v10198))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14010c7af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418deb5d: mov rbp, rsp
    rbp = v2770;

    // 0x1418deb67: mov r10, r12
    r10 = v2673;

    // 0x1418deb6a: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1418deb72: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1418deb81: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1418deb96: mov rcx, rdx
    rcx = v2794;

    // 0x1418deb99: mov r12, rdx
    r12 = v2794;

    // 0x1418debb4: mov rsi, rax
    rsi = v2854;

    // 0x1418debb7: mov r8, rax
    r8 = v2854;

    // 0x1418debba: xor rsi, rdx
    rsi = v2856;

    // 0x1418debc1: mov rax, rsi
    rax = v2869;

    // 0x1418debd3: mov rdi, rsi
    rdi = v2869;

    // 0x1418debe8: mov r9, rdi
    r9 = v2926;

    // 0x1418debf5: mov rsi, r8
    rsi = v2860;

    // 0x1418debf8: xor rsi, rdx
    rsi = v2932;

    // 0x1418debff: mov rax, rsi
    rax = v2943;

    // 0x1418dec06: mov rdi, rsi
    rdi = v2943;

    // 0x1418dec35: mov rdi, r8
    rdi = v2860;

    // 0x1418dec38: mov r14, r8
    r14 = v2860;

    // 0x1418dec3f: xor rdi, rsi
    rdi = v3003;

    // 0x1418dec46: mov rax, rdi
    rax = v3027;

    // 0x1418dec4d: mov r8, rdi
    r8 = v3027;

    // 0x1418dec70: mov r15, r9
    r15 = v2930;

    // 0x1418dec8a: mov r12, rcx
    r12 = v3106;

    // 0x1418decad: mov r8, r14
    r8 = v3007;

    // 0x1418decb0: xor r8, rdx
    r8 = v3142;

    // 0x1418decb7: mov rax, r8
    rax = v3153;

    // 0x1418decbe: mov r9, r8
    r9 = v3153;

    // 0x1418decf4: mov r9, r12
    r9 = v3114;

    // 0x1418ded39: mov rcx, r8
    rcx = v3315;

    // 0x1418ded3c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x1418ded4a: sub rdi, rax
    rdi = v3340;

    // 0x1418ded50: add rbx, rax
    rbx = v3356;

    // 0x1418ded53: imul rdi, rdx
    rdi = v3348;

    // 0x1418ded6e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2835;

    // 0x1418ded7c: mov rax, qword ptr [r10 + 0x170]
    rax = v2049;

    // 0x1418ded83: add rax, rcx
    rax = t1;

    // 0x1418deda0: mov r14, qword ptr [r10 + 0x158]
    r14 = v2059;

    // 0x1418dedb1: mov rdx, r14
    rdx = v3465;

    // 0x1418dedb4: and rdx, rax
    rdx = t2;

    // 0x1418dedb7: lea r12, [r14 + 8]
    r12 = t3;

    // 0x1418dedbb: and r12, rax
    r12 = t4;

    // 0x1418dedbe: mov rcx, r14
    rcx = v3465;

    // 0x1418dedc1: shr rcx, 0x26
    rcx = t5;

    // 0x1418dedc8: mov esi, ecx
    rsi = t6;

    // 0x1418dedca: adc esi, 0
    rsi = t7;

    // 0x1418dedcd: shl rsi, 0x26
    rsi = t8;

    // 0x1418dedd1: sub r12, r8
    r12 = t9;

    // 0x1418dedd4: add r12, rsi
    r12 = t10;

    // 0x1418deddb: mov r15, r14
    r15 = v3465;

    // 0x1418dedde: sub r15, r8
    r15 = t11;

    // 0x1418dede9: add r14, 0x18
    r14 = t12;

    // 0x1418deded: mov rsi, rax
    rsi = v3467;

    // 0x1418dedf0: and r14, rax
    r14 = t13;

    // 0x1418dedf6: adc ecx, 0
    rcx = t14;

    // 0x1418dedf9: shl rcx, 0x26
    rcx = t15;

    // 0x1418dedfd: sub r14, r8
    r14 = t16;

    // 0x1418dee00: add r14, rcx
    r14 = t17;

    // 0x1418dee14: mov rax, r9
    rax = v3227;

    // 0x1418dee1a: mov rdx, rcx
    rdx = v3627;

    // 0x1418dee3d: mov rax, qword ptr [rbp - 0x18]
    rax = v3321;

    // 0x1418dee41: sub rax, r13
    rax = v3704;

    // 0x1418dee4e: imul rax, qword ptr [rbp - 0x20]
    rax = v3722;

    // 0x1418dee57: mov rdx, qword ptr [r10 + 0x150]
    rdx = v2403;

    // 0x1418dee65: mov rcx, rdx
    rcx = v3749;

    // 0x1418dee68: shr rcx, 0x26
    rcx = t18;

    // 0x1418dee6c: lea r13, [rdx + 0x10]
    r13 = t19;

    // 0x1418dee70: and r13, rsi
    r13 = t20;

    // 0x1418dee77: adc ecx, 0
    rcx = t21;

    // 0x1418dee7a: mov rdx, qword ptr [r10]
    rdx = v2710;

    // 0x1418dee84: mov rdx, qword ptr [r10 + 8]
    rdx = v2048;

    // 0x1418dee8f: mov rdx, qword ptr [r10 + 0x30]
    rdx = v2050;

    // 0x1418dee9a: mov rdx, qword ptr [r10 + 0x50]
    rdx = v2054;

    // 0x1418deea2: mov rdx, qword ptr [r10 + 0x88]
    rdx = v2058;

    // 0x1418deeb0: mov rdx, qword ptr [r10 + 0xc0]
    rdx = v2390;

    // 0x1418deebe: mov rdx, qword ptr [r10 + 0xe8]
    rdx = v2051;

    // 0x1418deefd: shl rcx, 0x26
    rcx = t22;

    // 0x1418def08: sub r13, rdx
    r13 = t23;

    // 0x1418def0b: add r13, rcx
    r13 = t24;

    // 0x1418def12: mov r9, r8
    r9 = v3315;

    // 0x1418def1f: mov rdi, rbx
    rdi = v3954;

    // 0x1418def22: xor rdi, rsi
    rdi = v3958;

    // 0x1418def29: mov rax, rdi
    rax = v3969;

    // 0x1418def38: mov rdx, rdi
    rdx = v3969;

    // 0x1418def57: mov rdi, rbx
    rdi = v3954;

    // 0x1418def5a: xor rdi, rsi
    rdi = v4028;

    // 0x1418def61: mov rax, rdi
    rax = v4039;

    // 0x1418def6f: mov r12, rdi
    r12 = v4039;

    // 0x1418def9e: mov rdi, rbx
    rdi = v3954;

    // 0x1418defa1: xor rdi, rdx
    rdi = v4110;

    // 0x1418defa8: mov rax, rdi
    rax = v4121;

    // 0x1418defaf: mov r8, rdi
    r8 = v4121;

    // 0x1418defe1: xor rbx, rsi
    rbx = v4188;

    // 0x1418defe8: mov rax, rbx
    rax = v4197;

    // 0x1418defef: mov rdi, rbx
    rdi = v4197;

    // 0x1418df029: mov rsi, rbx
    rsi = v4264;

    // 0x1418df02c: xor rsi, rdx
    rsi = v4268;

    // 0x1418df033: mov rax, rsi
    rax = v4279;

    // 0x1418df03a: mov r12, rsi
    r12 = v4279;

    // 0x1418df059: mov rsi, rbx
    rsi = v4264;

    // 0x1418df05c: xor rsi, rdx
    rsi = v4323;

    // 0x1418df063: mov rax, rsi
    rax = v4334;

    // 0x1418df06a: mov rdi, rsi
    rdi = v4334;

    // 0x1418df075: shr rdi, cl
    rdi = v4351;

    // 0x1418df099: mov rdi, rbx
    rdi = v4264;

    // 0x1418df09c: xor rdi, rdx
    rdi = v4394;

    // 0x1418df0a3: mov rax, rdi
    rax = v4405;

    // 0x1418df0aa: mov r8, rdi
    r8 = v4405;

    // 0x1418df0dc: xor rbx, rsi
    rbx = v4472;

    // 0x1418df0e3: mov rax, rbx
    rax = v4481;

    // 0x1418df0ea: mov rdi, rbx
    rdi = v4481;

    // 0x1418df124: mov rbx, r9
    rbx = v4548;

    // 0x1418df127: xor rbx, rdi
    rbx = v4552;

    // 0x1418df12e: mov rax, rbx
    rax = v4563;

    // 0x1418df135: mov rdx, rbx
    rdx = v4563;

    // 0x1418df15e: mov rdi, r9
    rdi = v4548;

    // 0x1418df161: xor rdi, rsi
    rdi = v4624;

    // 0x1418df168: mov rax, rdi
    rax = v4635;

    // 0x1418df16f: mov r14, rdi
    r14 = v4635;

    // 0x1418df19e: mov rdi, r9
    rdi = v4548;

    // 0x1418df1a1: xor rdi, rdx
    rdi = v4695;

    // 0x1418df1a8: mov rax, rdi
    rax = v4706;

    // 0x1418df1af: mov rbx, rdi
    rbx = v4706;

    // 0x1418df1e1: mov rdi, r9
    rdi = v4548;

    // 0x1418df1e4: xor rdi, rsi
    rdi = v4773;

    // 0x1418df1eb: mov rax, rdi
    rax = v4784;

    // 0x1418df1f2: mov rbx, rdi
    rbx = v4784;

    // 0x1418df303: mov rsi, rax
    rsi = v5316;

    // 0x1418df306: mov rbx, rax
    rbx = v5316;

    // 0x1418df309: xor rsi, rdx
    rsi = v5318;

    // 0x1418df310: mov rax, rsi
    rax = v5331;

    // 0x1418df317: mov rdi, rsi
    rdi = v5331;

    // 0x1418df328: mov r14, rdi
    r14 = v5364;

    // 0x1418df335: mov r8, rbx
    r8 = v5322;

    // 0x1418df338: xor r8, rdi
    r8 = v5373;

    // 0x1418df33f: mov rax, r8
    rax = v5384;

    // 0x1418df346: mov rsi, r8
    rsi = v5384;

    // 0x1418df373: mov rdi, rbx
    rdi = v5322;

    // 0x1418df376: xor rdi, rdx
    rdi = v5439;

    // 0x1418df37d: mov rax, rdi
    rax = v5461;

    // 0x1418df384: mov r8, rdi
    r8 = v5461;

    // 0x1418df3d3: mov rdi, rbx
    rdi = v5322;

    // 0x1418df3d6: xor rdi, rsi
    rdi = v5561;

    // 0x1418df3dd: mov rax, rdi
    rax = v5572;

    // 0x1418df3e4: mov r8, rdi
    r8 = v5572;

    // 0x1418df417: mov rbx, rax
    rbx = v5637;

    // 0x1418df41a: mov rax, qword ptr [rbp - 0x68]
    rax = v3670;

    // 0x1418df41e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3734;

    // 0x1418df425: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3689;

    // 0x1418df42c: sub rax, rcx
    rax = v5654;

    // 0x1418df42f: add rax, r13
    rax = v5664;

    // 0x1418df432: mov r14, qword ptr [rbp - 0x48]
    r14 = v2794;

    // 0x1418df436: mov r10, qword ptr [rbp - 0x10]
    r10 = v3627;

    // 0x1418df43d: add r10, rcx
    r10 = v5684;

    // 0x1418df443: mov r12, qword ptr [rbp - 0x40]
    r12 = v3463;

    // 0x1418df44b: add r10, rax
    r10 = v5700;

    // 0x1418df458: mov r11, qword ptr [rbp - 0x38]
    r11 = v2809;

    // 0x1418df45f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3114;

    // 0x1418df473: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3218;

    // 0x1418df47b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3321;

    // 0x1418df47f: sub rdi, rdx
    rdi = v5759;

    // 0x1418df488: mov r9, qword ptr [rbp - 0x58]
    r9 = v3836;

    // 0x1418df48c: lea rsi, [r9 + 0x43]
    rsi = t25;

    // 0x1418df49a: and rsi, r8
    rsi = t26;

    // 0x1418df49d: mov r15, qword ptr [rbp - 0x20]
    r15 = v3302;

    // 0x1418df4a1: imul rdi, r15
    rdi = v5777;

    // 0x1418df4a5: mov r8, r9
    r8 = v5785;

    // 0x1418df4a8: shr r8, 0x26
    r8 = t27;

    // 0x1418df4b0: adc r8d, 0
    r8 = t28;

    // 0x1418df4c6: shl r8, 0x26
    r8 = t29;

    // 0x1418df4d1: sub rsi, r10
    rsi = t30;

    // 0x1418df4d4: add rsi, r8
    rsi = t31;

    // 0x1418df4de: sub rcx, rdx
    rcx = v5874;

    // 0x1418df4e1: add rcx, rsi
    rcx = v5882;

    // 0x1418df4e7: add rax, rdx
    rax = v5898;

    // 0x1418df4f1: add rax, rcx
    rax = v5914;

    // 0x1418df513: mov rdi, r11
    rdi = v5724;

    // 0x1418df519: mov rcx, r14
    rcx = v5680;

    // 0x1418df536: mov rax, r14
    rax = v5680;

    // 0x1418df539: mov rsi, r14
    rsi = v5680;

    // 0x1418df53f: mov rdx, r10
    rdx = v5852;

    // 0x1418df57c: mov r10, r15
    r10 = v5798;

    // 0x1418df57f: imul r11, r15
    r11 = v5982;

    // 0x1418df583: mov rcx, rdx
    rcx = v6002;

    // 0x1418df58d: add r13, rcx
    r13 = v6066;

    // 0x1418df59b: mov r13, rbx
    r13 = v5648;

    // 0x1418df5a5: add r14, rcx
    r14 = v6097;

    // 0x1418df5b2: mov rbx, rdi
    rbx = v5951;

    // 0x1418df5b8: mov r8, qword ptr [rbp - 0x30]
    r8 = v2835;

    // 0x1418df5dc: add rdx, r9
    rdx = v6153;

    // 0x1418df5e3: add r15, rdx
    r15 = v6171;

    // 0x1418df5f3: mov r9, rbx
    r9 = v6132;

    // 0x1418df5f6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3321;

    // 0x1418df60a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3272;

    // 0x1418df611: or rdx, r12
    rdx = v5708;

    // 0x1418df61b: mov rbx, rsi
    rbx = v5992;

    // 0x1418df61e: add rdi, rcx
    rdi = v6243;

    // 0x1418df632: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3114;

    // 0x1418df646: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3218;

    // 0x1418df65e: sub rsi, rcx
    rsi = v6316;

    // 0x1418df68b: imul rdx, r10
    rdx = v6334;

    // 0x1418df693: sub r8, rcx
    r8 = v6293;

    // 0x1418df699: add r8, rax
    r8 = v6385;

    // 0x1418df69f: add rdi, rcx
    rdi = v6401;

    // 0x1418df6a5: mov rsi, rdi
    rsi = v6417;

    // 0x1418df6ac: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2796;

    // 0x1418df6b3: mov rdi, r13
    rdi = v6431;

    // 0x1418df6c4: mov rax, rdi
    rax = v6435;

    // 0x1418df6ca: mov rcx, rax
    rcx = v6446;

    // 0x1418df6cd: add rsi, r8
    rsi = v6425;

    // 0x1418df6ed: mov rax, r9
    rax = v6208;

    // 0x1418df6fe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6078;

    // 0x1418df70a: mov r9, r12
    r9 = v5708;

    // 0x1418df71a: mov r12, rax
    r12 = v6498;

    // 0x1418df737: add rax, rcx
    rax = v6451;

    // 0x1418df746: add rcx, rax
    rcx = v6579;

    // 0x1418df756: add r8, r8
    r8 = v6591;

    // 0x1418df759: mov rsi, rcx
    rsi = v6581;

    // 0x1418df75c: sub rcx, r8
    rcx = v6581;

    // 0x1418df75f: mov r8, rax
    r8 = v6563;

    // 0x1418df776: mov r8, rax
    r8 = v6563;

    // 0x1418df7ab: mov rax, qword ptr [rbp - 0xe0]
    rax = v3862;

    // 0x1418df7b5: mov rcx, rdx
    rcx = v6736;

    // 0x1418df7d8: imul rdx, r10
    rdx = v6776;

    // 0x1418df800: add rax, rsi
    rax = v6833;

    // 0x1418df814: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3916;

    // 0x1418df81b: mov rdi, r13
    rdi = v6866;

    // 0x1418df81e: xor rdi, rsi
    rdi = v6864;

    // 0x1418df825: mov rax, rdi
    rax = v6877;

    // 0x1418df82c: mov rdx, rdi
    rdx = v6877;

    // 0x1418df84b: mov r11, r13
    r11 = v6866;

    // 0x1418df84e: xor r11, r8
    r11 = v6919;

    // 0x1418df855: mov rax, r11
    rax = v6930;

    // 0x1418df85c: mov rdi, r11
    rdi = v6930;

    // 0x1418df882: mov r8, r13
    r8 = v6866;

    // 0x1418df885: xor r8, rsi
    r8 = v6985;

    // 0x1418df88c: mov rax, r8
    rax = v6996;

    // 0x1418df893: mov r11, r8
    r11 = v6996;

    // 0x1418df8d8: mov r8, r13
    r8 = v6866;

    // 0x1418df8db: xor r8, rdi
    r8 = v7081;

    // 0x1418df8e2: mov rax, r8
    rax = v7092;

    // 0x1418df8e9: mov r11, r8
    r11 = v7092;

    // 0x1418df8f4: shr r11, cl
    r11 = v7109;

    // 0x1418df901: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6253;

    // 0x1418df929: mov r9, qword ptr [rbp - 0x50]
    r9 = v3218;

    // 0x1418df92d: mov rsi, r9
    rsi = v7175;

    // 0x1418df930: or rsi, rax
    rsi = v7168;

    // 0x1418df937: mov r11, rax
    r11 = v7168;

    // 0x1418df948: mov rax, qword ptr [rbp - 0xa0]
    rax = v3427;

    // 0x1418df94f: add rax, rcx
    rax = t32;

    // 0x1418df971: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3386;

    // 0x1418df978: add rcx, rsi
    rcx = v7257;

    // 0x1418df98e: mov r15, r12
    r15 = v6545;

    // 0x1418df994: imul rcx, rax
    rcx = v7277;

    // 0x1418df998: mov r12, rax
    r12 = v7289;

    // 0x1418df9a6: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3406;

    // 0x1418df9ba: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2860;

    // 0x1418df9be: xor rcx, rsi
    rcx = v7334;

    // 0x1418df9c5: mov rax, rcx
    rax = v7345;

    // 0x1418df9cc: mov rbx, rcx
    rbx = v7345;

    // 0x1418df9cf: mov r8, rcx
    r8 = v7345;

    // 0x1418df9e4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6519;

    // 0x1418df9e8: add rdi, qword ptr [rcx + rax]
    rdi = v7326;

    // 0x1418dfa12: mov rdi, r13
    rdi = v6866;

    // 0x1418dfa15: xor rdi, rsi
    rdi = v7432;

    // 0x1418dfa1c: mov rax, rdi
    rax = v7443;

    // 0x1418dfa23: mov r10, rdi
    r10 = v7443;

    // 0x1418dfa50: mov rax, r10
    rax = v7487;

    // 0x1418dfa53: sub rax, r8
    rax = v7519;

    // 0x1418dfa6d: mov r13, qword ptr [rbp - 0x58]
    r13 = v3836;

    // 0x1418dfa71: mov r10, r13
    r10 = v7541;

    // 0x1418dfa74: xor r10, r9
    r10 = t33;

    // 0x1418dfa77: imul r10, r9
    r10 = t34;

    // 0x1418dfa7b: mov rsi, r10
    rsi = v7552;

    // 0x1418dfa7e: shr rsi, 0x3c
    rsi = t35;

    // 0x1418dfa89: mov rdi, r10
    rdi = v7552;

    // 0x1418dfa8e: shr rdi, cl
    rdi = t36;

    // 0x1418dfa91: mov ecx, esi
    rcx = t37;

    // 0x1418dfa93: shr rdi, cl
    rdi = t38;

    // 0x1418dfa9a: add r14, r8
    r14 = v7515;

    // 0x1418dfa9d: xor rdi, r10
    rdi = t39;

    // 0x1418dfaa0: imul rdi, r9
    rdi = t40;

    // 0x1418dfaae: mov r10, r13
    r10 = v7541;

    // 0x1418dfab1: xor r10, r8
    r10 = t41;

    // 0x1418dfab4: imul r10, r8
    r10 = t42;

    // 0x1418dfab8: mov rsi, r10
    rsi = v7637;

    // 0x1418dfabb: shr rsi, 0x3c
    rsi = t43;

    // 0x1418dfabf: mov r9, r10
    r9 = v7637;

    // 0x1418dfac4: shr r9, cl
    r9 = t44;

    // 0x1418dfac7: mov ecx, esi
    rcx = t45;

    // 0x1418dfac9: shr r9, cl
    r9 = t46;

    // 0x1418dfacc: xor r9, r10
    r9 = t47;

    // 0x1418dfacf: imul r9, r8
    r9 = t48;

    // 0x1418dfadd: sub r15, r14
    r15 = v7682;

    // 0x1418dfae0: imul r15, r12
    r15 = v7684;

    // 0x1418dfae4: xor rdi, r9
    rdi = t49;

    // 0x1418dfaf3: xor r8, rdi
    r8 = t50;

    // 0x1418dfaf6: setne cl
    rcx = t51;

    // 0x1418dfb07: mov r10, r13
    r10 = v7541;

    // 0x1418dfb0a: xor r10, rdi
    r10 = t52;

    // 0x1418dfb0d: imul r10, rdi
    r10 = t53;

    // 0x1418dfb11: mov rsi, r10
    rsi = v7743;

    // 0x1418dfb14: shr rsi, 0x3c
    rsi = t54;

    // 0x1418dfb18: mov r11, r10
    r11 = v7743;

    // 0x1418dfb1d: shr r11, cl
    r11 = t55;

    // 0x1418dfb20: mov ecx, esi
    rcx = t56;

    // 0x1418dfb22: shr r11, cl
    r11 = t57;

    // 0x1418dfb25: xor r11, r10
    r11 = t58;

    // 0x1418dfb28: imul r11, rdi
    r11 = t59;

    // 0x1418dfb2c: xor r11, r9
    r11 = t60;

    // 0x1418dfb3b: xor rcx, r11
    rcx = t61;

    // 0x1418dfb3e: setne dl
    rdx = t62;

    // 0x1418dfb48: or rcx, r8
    rcx = t63;

    // 0x1418dfb4b: sete bl
    rbx = t64;

    // 0x1418dfb58: mov r8, r13
    r8 = v7541;

    // 0x1418dfb5b: xor r8, rdi
    r8 = t65;

    // 0x1418dfb5e: imul r8, rdi
    r8 = t66;

    // 0x1418dfb62: mov rsi, r8
    rsi = v7844;

    // 0x1418dfb65: shr rsi, 0x3c
    rsi = t67;

    // 0x1418dfb69: mov r10, r8
    r10 = v7844;

    // 0x1418dfb6e: shr r10, cl
    r10 = t68;

    // 0x1418dfb71: mov ecx, esi
    rcx = t69;

    // 0x1418dfb73: shr r10, cl
    r10 = t70;

    // 0x1418dfb76: xor r10, r8
    r10 = t71;

    // 0x1418dfb79: imul r10, rdi
    r10 = t72;

    // 0x1418dfb7d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3302;

    // 0x1418dfb81: and dl, bl
    rdx = t73;

    // 0x1418dfb83: xor r10, r9
    r10 = t74;

    // 0x1418dfb95: setne sil
    rsi = t75;

    // 0x1418dfba5: sete sil
    rsi = t76;

    // 0x1418dfba9: movzx ecx, dl
    rcx = t77;

    // 0x1418dfbac: and esi, ecx
    rsi = t78;

    // 0x1418dfbae: mov rbx, rsi
    rbx = v7944;

    // 0x1418dfbbf: mov rcx, r13
    rcx = v7541;

    // 0x1418dfbc2: xor rcx, rdi
    rcx = t79;

    // 0x1418dfbc5: imul rcx, rdi
    rcx = t80;

    // 0x1418dfbc9: mov rsi, rcx
    rsi = v7975;

    // 0x1418dfbcc: shr rsi, 0x3c
    rsi = t81;

    // 0x1418dfbd0: mov r8, rcx
    r8 = v7975;

    // 0x1418dfbd3: mov rdx, rcx
    rdx = v7975;

    // 0x1418dfbd8: shr r8, cl
    r8 = t82;

    // 0x1418dfbdb: mov ecx, esi
    rcx = t83;

    // 0x1418dfbdd: shr r8, cl
    r8 = t84;

    // 0x1418dfbe0: xor r8, rdx
    r8 = t85;

    // 0x1418dfbe3: imul r8, rdi
    r8 = t86;

    // 0x1418dfbe7: xor r8, r9
    r8 = t87;

    // 0x1418dfbee: mov rax, r8
    rax = v8022;

    // 0x1418dfbf1: sub rax, r14
    rax = v8040;

    // 0x1418dfbf4: sub rax, r15
    rax = t88;

    // 0x1418dfc01: add r12, rax
    r12 = t89;

    // 0x1418dfc0e: mov r13, qword ptr [rbp - 0x60]
    r13 = v4548;

    // 0x1418dfc12: mov r9, r13
    r9 = v8070;

    // 0x1418dfc15: xor r9, rdi
    r9 = v8068;

    // 0x1418dfc1c: mov rax, r9
    rax = v8081;

    // 0x1418dfc23: mov r8, r9
    r8 = v8081;

    // 0x1418dfc26: mov sil, byte ptr [rbp - 1]
    rsi = t90;

    // 0x1418dfc2a: mov ecx, esi
    rcx = t91;

    // 0x1418dfc45: mov r10, r13
    r10 = v8070;

    // 0x1418dfc48: xor r10, rdi
    r10 = v8128;

    // 0x1418dfc4f: mov rax, r10
    rax = v8139;

    // 0x1418dfc56: mov r9, r10
    r9 = v8139;

    // 0x1418dfc59: mov ecx, esi
    rcx = t92;

    // 0x1418dfc84: mov r10, r13
    r10 = v8070;

    // 0x1418dfc87: xor r10, r8
    r10 = v8200;

    // 0x1418dfc8e: mov rax, r10
    rax = v8211;

    // 0x1418dfc95: mov r11, r10
    r11 = v8211;

    // 0x1418dfc98: mov ecx, esi
    rcx = t93;

    // 0x1418dfcb9: mov rdx, r12
    rdx = v8060;

    // 0x1418dfcbc: imul rdx, rbx
    rdx = t94;

    // 0x1418dfcc7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2809;

    // 0x1418dfccb: mov r12, qword ptr [rbp - 0x40]
    r12 = v3463;

    // 0x1418dfcd2: add rdx, r15
    rdx = t95;

    // 0x1418dfcdc: lea r11, [rdx + r14]
    r11 = v8300;

    // 0x1418dfcea: sub r10, r11
    r10 = t96;

    // 0x1418dfcfb: sete bl
    rbx = t97;

    // 0x1418dfd08: mov rax, r13
    rax = v8070;

    // 0x1418dfd0b: xor rax, rdi
    rax = v8357;

    // 0x1418dfd12: mov rdx, rax
    rdx = v8368;

    // 0x1418dfd19: mov r8, rax
    r8 = v8368;

    // 0x1418dfd1c: mov ecx, esi
    rcx = t98;

    // 0x1418dfd30: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6453;

    // 0x1418dfd37: mov r13, qword ptr [rbp - 0x108]
    r13 = v6845;

    // 0x1418dfd49: and bl, r12b
    rbx = t97;

    // 0x1418dfd73: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4548;

    // 0x1418dfd85: xor rdx, rdi
    rdx = v8480;

    // 0x1418dfd8c: mov rax, rdx
    rax = v8489;

    // 0x1418dfd93: mov r8, rdx
    r8 = v8489;

    // 0x1418dfd96: mov r13d, esi
    r13 = t99;

    // 0x1418dfd99: mov ecx, esi
    rcx = t100;

    // 0x1418dfdad: sub r8, r14
    r8 = v8537;

    // 0x1418dfdb3: sub r8, qword ptr [rbp - 0xf8]
    r8 = t101;

    // 0x1418dfdba: sub r8, r10
    r8 = v8560;

    // 0x1418dfdc7: add rdx, r8
    rdx = t102;

    // 0x1418dfdd4: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5322;

    // 0x1418dfddb: xor rcx, rsi
    rcx = v8586;

    // 0x1418dfde2: mov rax, rcx
    rax = v8597;

    // 0x1418dfde9: mov rdi, rcx
    rdi = v8597;

    // 0x1418dfdec: mov r8, rcx
    r8 = v8597;

    // 0x1418dfdef: mov ecx, r13d
    rcx = t99;

    // 0x1418dfe0c: add r11, r10
    r11 = v8319;

    // 0x1418dfe0f: add r11, rdx
    r11 = v8654;

    // 0x1418dfe12: sub rdi, r11
    rdi = t103;

    // 0x1418dfe1f: add rax, rdi
    rax = t104;

    // 0x1418dfe22: mov r11, qword ptr [rbp - 0x98]
    r11 = v5648;

    // 0x1418dfe2d: add r14, qword ptr [rbp - 0xd8]
    r14 = v3797;

    // 0x1418dfe34: add r14, qword ptr [rbp - 0x100]
    r14 = t105;

    // 0x1418dfe3b: add r14, r10
    r14 = v8705;

    // 0x1418dfe3e: add r14, rdx
    r14 = v8713;

    // 0x1418dfe4b: add rcx, r14
    rcx = t106;

    // 0x1418dfe4e: mov rsi, rcx
    rsi = v8731;

    // 0x1418dfe5b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2809;

    // 0x1418dfe86: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3916;

    // 0x1418dfe9b: mov r13, rsi
    r13 = v8739;

    // 0x1418dfe9e: add r13, rax
    r13 = v8820;

    // 0x1418dfea5: mov r8, qword ptr [rbp - 0x148]
    r8 = v3810;

    // 0x1418dfeac: sub r8, r10
    r8 = v8841;

    // 0x1418dfeaf: mov r14, qword ptr [rbp - 0x28]
    r14 = v7179;

    // 0x1418dfeb3: mov rax, r14
    rax = v8851;

    // 0x1418dfeba: add r10, rax
    r10 = v8855;

    // 0x1418dfebd: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3849;

    // 0x1418dfec4: sub rsi, r10
    rsi = v8867;

    // 0x1418dfec7: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8869;

    // 0x1418dfecc: add rax, rsi
    rax = v8877;

    // 0x1418dfecf: sub r8, rax
    r8 = t107;

    // 0x1418dfed2: mov rax, r8
    rax = v8889;

    // 0x1418dfed5: imul rax, qword ptr [rbp - 0x20]
    rax = t108;

    // 0x1418dfeda: sub rbx, r10
    rbx = v8476;

    // 0x1418dfedd: sub rbx, rsi
    rbx = t109;

    // 0x1418dfee0: sub rbx, rax
    rbx = t110;

    // 0x1418dfee8: mov rcx, rdx
    rcx = v8745;

    // 0x1418dfeeb: sub rcx, r10
    rcx = v8931;

    // 0x1418dfeee: sub rcx, rsi
    rcx = t111;

    // 0x1418dfef1: sub rcx, rax
    rcx = t112;

    // 0x1418dfef4: add rax, rbx
    rax = v8899;

    // 0x1418dfef7: sub rcx, rbx
    rcx = v8949;

    // 0x1418dfefa: add rsi, r10
    rsi = v8877;

    // 0x1418dfefd: sub r8, rax
    r8 = t113;

    // 0x1418dff00: add rsi, rax
    rsi = t114;

    // 0x1418dff07: sub rcx, r8
    rcx = v8965;

    // 0x1418dff0a: add rsi, r8
    rsi = v8989;

    // 0x1418dff17: add rcx, rax
    rcx = t115;

    // 0x1418dff1e: add rsi, rcx
    rsi = v9009;

    // 0x1418dff21: mov rax, qword ptr [rbp - 0xd0]
    rax = v2792;

    // 0x1418dff3c: mov r8, qword ptr [rbp - 0x158]
    r8 = v3823;

    // 0x1418dff43: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5832;

    // 0x1418dff47: sub r8, rcx
    r8 = v9073;

    // 0x1418dff4a: mov r10, r14
    r10 = v8851;

    // 0x1418dff51: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x1418dff60: sub rax, r13
    rax = v9091;

    // 0x1418dff66: mov r9, qword ptr [rbp - 0x18]
    r9 = v7289;

    // 0x1418dff6a: imul rsi, r9
    rsi = v9120;

    // 0x1418dff6e: sub r8, r10
    r8 = v9077;

    // 0x1418dff71: sub r8, rsi
    r8 = t116;

    // 0x1418dff74: sub rdx, rcx
    rdx = v8745;

    // 0x1418dff7a: sub rdx, r10
    rdx = v9158;

    // 0x1418dff96: add rax, r11
    rax = v9180;

    // 0x1418dffa2: sub r11, rax
    r11 = v9176;

    // 0x1418dffaf: add rax, r11
    rax = v9213;

    // 0x1418dffb2: imul rax, r9
    rax = v9215;

    // 0x1418dffca: mov rax, qword ptr [rbp - 0x20]
    rax = v7944;

    // 0x1418dffce: imul r15, rax
    r15 = t117;

    // 0x1418dffd2: sub r11, r15
    r11 = t118;

    // 0x1418dffdf: add r14, r11
    r14 = t119;

    // 0x1418dffe2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8331;

    // 0x1418dffea: sub r11, r14
    r11 = v9262;

    // 0x1418dfff7: add rbx, r11
    rbx = t120;

    // 0x1418dfffe: or r12, rdi
    r12 = v9280;

    // 0x1418e0001: mov rdi, r12
    rdi = v9308;

    // 0x1418e0004: or rdi, rax
    rdi = v9256;

    // 0x1418e0007: imul r8, rdi
    r8 = t121;

    // 0x1418e000b: sub rdx, r8
    rdx = t122;

    // 0x1418e0018: add rdx, rax
    rdx = t123;

    // 0x1418e001b: add rsi, r13
    rsi = v9130;

    // 0x1418e001e: add rsi, r8
    rsi = t124;

    // 0x1418e0021: mov r13, qword ptr [rbp - 0x98]
    r13 = v8690;

    // 0x1418e002c: add rsi, rdx
    rsi = v9354;

    // 0x1418e002f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2792;

    // 0x1418e003a: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3875;

    // 0x1418e0041: mov r8, qword ptr [rbp - 0x90]
    r8 = v5936;

    // 0x1418e0048: sub rsi, r8
    rsi = v9389;

    // 0x1418e004b: mov rax, qword ptr [rbp - 0x28]
    rax = v7179;

    // 0x1418e0053: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8763;

    // 0x1418e0057: sub rcx, r8
    rcx = v9407;

    // 0x1418e005a: sub rcx, rax
    rcx = v9409;

    // 0x1418e006a: imul rdx, r9
    rdx = v9427;

    // 0x1418e006e: add rdx, rax
    rdx = v9435;

    // 0x1418e0071: sub rsi, rdx
    rsi = t125;

    // 0x1418e0074: imul rsi, rdi
    rsi = t126;

    // 0x1418e0078: add rsi, rdx
    rsi = t127;

    // 0x1418e007b: add r8, rsi
    r8 = v9459;

    // 0x1418e007e: neg rsi
    rsi = t128;

    // 0x1418e0085: add rsi, r8
    rsi = v9467;

    // 0x1418e008f: mov rax, r10
    rax = v9376;

    // 0x1418e0092: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2796;

    // 0x1418e0099: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6736;

    // 0x1418e009d: sub rsi, r8
    rsi = v9510;

    // 0x1418e00a0: imul rsi, r9
    rsi = v9512;

    // 0x1418e00b5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7944;

    // 0x1418e00b9: imul rdx, rcx
    rdx = t129;

    // 0x1418e00bd: add rdx, rsi
    rdx = t130;

    // 0x1418e00c0: lea rsi, [rdx + r8]
    rsi = v9544;

    // 0x1418e00c4: mov r9, r8
    r9 = v9508;

    // 0x1418e00c7: neg rdx
    rdx = t131;

    // 0x1418e00ca: mov r8, rdx
    r8 = v9556;

    // 0x1418e00cd: sub rdx, r9
    rdx = v9556;

    // 0x1418e00d4: add rsi, r8
    rsi = v9552;

    // 0x1418e00d7: mov r10, qword ptr [rbp - 0x68]
    r10 = v5832;

    // 0x1418e00db: add rdx, r10
    rdx = v9566;

    // 0x1418e00de: sub rdx, r8
    rdx = v9588;

    // 0x1418e00e1: mov r9, r13
    r9 = v9362;

    // 0x1418e00e8: add rdx, rsi
    rdx = v9578;

    // 0x1418e00eb: mov r8, rax
    r8 = v9506;

    // 0x1418e00f5: mov rax, qword ptr [rbp - 0x78]
    rax = v7719;

    // 0x1418e00f9: or rax, qword ptr [rbp - 0xe8]
    rax = v9631;

    // 0x1418e0100: or rax, qword ptr [rbp - 0x120]
    rax = t132;

    // 0x1418e0107: or rax, qword ptr [rbp - 0x118]
    rax = t133;

    // 0x1418e010e: or rax, r12
    rax = v9647;

    // 0x1418e0111: or rax, r13
    rax = v9654;

    // 0x1418e011e: imul rdx, rax
    rdx = t134;

    // 0x1418e012c: add rsi, rdx
    rsi = t135;

    // 0x1418e0148: imul rdx, rax
    rdx = t136;

    // 0x1418e0156: add rsi, rdx
    rsi = t137;

    // 0x1418e0168: or r12, qword ptr [rbp - 0x18]
    r12 = v7289;

    // 0x1418e016c: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3749;

    // 0x1418e0173: mov rax, r10
    rax = v9586;

    // 0x1418e0176: sub rdx, r10
    rdx = v9737;

    // 0x1418e0179: mov r10, qword ptr [rbp - 0x50]
    r10 = v3218;

    // 0x1418e017d: or r12, r10
    r12 = v9730;

    // 0x1418e0180: or r12, rcx
    r12 = t138;

    // 0x1418e0183: mov r13, qword ptr [rbp - 0x30]
    r13 = v7168;

    // 0x1418e0187: or r12, r13
    r12 = v9758;

    // 0x1418e018a: or r12, r9
    r12 = v9767;

    // 0x1418e018d: imul r12, rdx
    r12 = t139;

    // 0x1418e0191: add r12, rax
    r12 = v9781;

    // 0x1418e019b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7214;

    // 0x1418e01a2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7296;

    // 0x1418e01a9: sub rdx, rcx
    rdx = t140;

    // 0x1418e01ac: mov r12, qword ptr [rbp - 0x130]
    r12 = v7233;

    // 0x1418e01b3: sub rdx, r12
    rdx = v9808;

    // 0x1418e01b6: imul rdx, rdi
    rdx = t141;

    // 0x1418e01ba: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7384;

    // 0x1418e01c1: sub rsi, r12
    rsi = v9830;

    // 0x1418e01c4: sub rsi, rdx
    rsi = t142;

    // 0x1418e01d1: add rsi, rax
    rsi = t143;

    // 0x1418e01db: add rax, r12
    rax = v9858;

    // 0x1418e01e1: add rax, rdx
    rax = t144;

    // 0x1418e01e4: mov rdx, rax
    rdx = v9876;

    // 0x1418e01f1: add rax, rdx
    rax = t145;

    // 0x1418e01f8: add rax, rsi
    rax = v9888;

    // 0x1418e0202: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7414;

    // 0x1418e0209: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7487;

    // 0x1418e0221: add rax, rcx
    rax = v9919;

    // 0x1418e0224: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8022;

    // 0x1418e0228: sub rcx, rax
    rcx = t146;

    // 0x1418e0235: add rdx, rcx
    rdx = t147;

    // 0x1418e0238: imul rdx, qword ptr [rbp - 0x20]
    rdx = t148;

    // 0x1418e023d: add rdx, rax
    rdx = t149;

    // 0x1418e024a: sub rax, rdx
    rax = t150;

    // 0x1418e0252: add rdx, qword ptr [rbp - 0xd8]
    rdx = t151;

    // 0x1418e0263: add rsi, rdx
    rsi = t152;

    // 0x1418e0266: add rsi, rax
    rsi = v10009;

    // 0x1418e027e: sub r11, rbx
    r11 = v9286;

    // 0x1418e028b: add rdx, r11
    rdx = t153;

    // 0x1418e0292: add rax, qword ptr [rbp - 0xe0]
    rax = v3862;

    // 0x1418e0299: add rax, qword ptr [rbp - 0x48]
    rax = v10064;

    // 0x1418e02a1: add rax, r15
    rax = t154;

    // 0x1418e02a4: add rax, r14
    rax = v10088;

    // 0x1418e02a7: add rax, rbx
    rax = v10096;

    // 0x1418e02aa: add rax, rdx
    rax = v10104;

    // 0x1418e02b7: add rcx, rax
    rcx = t155;

    // 0x1418e02ba: add rcx, qword ptr [rbp - 0x40]
    rcx = t156;

    // 0x1418e02be: mov r12, r8
    r12 = v9618;

    // 0x1418e02c8: pop rbp
    rbp = v2057;

    // 0x140463503: mov rsp, r12
    rsp = v10138;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9031;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9368;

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
    r9 = v9487;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9610;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9684;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9715;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9785;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9900;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140463513: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee77 = t164;
    *(uint8_t*)0x7fff001fee76 = t165;
    *(uint8_t*)0x7fff001fee75 = t166;
    *(uint8_t*)0x7fff001fee74 = t167;
    *(uint8_t*)0x7fff001fee73 = t168;
    *(uint8_t*)0x7fff001fee72 = t169;
    *(uint8_t*)0x7fff001fee71 = t170;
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
    *(uint8_t*)0x7fff001fee97 = t171;
    *(uint8_t*)0x7fff001fee96 = t172;
    *(uint8_t*)0x7fff001fee95 = t173;
    *(uint8_t*)0x7fff001fee94 = t174;
    *(uint8_t*)0x7fff001fee93 = t175;
    *(uint8_t*)0x7fff001fee92 = t176;
    *(uint8_t*)0x7fff001fee91 = t177;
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
    *(uint8_t*)0x7fff001feecf = t178;
    *(uint8_t*)0x7fff001feece = t179;
    *(uint8_t*)0x7fff001feecd = t180;
    *(uint8_t*)0x7fff001feecc = t181;
    *(uint8_t*)0x7fff001feecb = t182;
    *(uint8_t*)0x7fff001feeca = t183;
    *(uint8_t*)0x7fff001feec9 = t184;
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
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint8_t*)0x7fff001fef2f = t192;
    *(uint8_t*)0x7fff001fef2e = t193;
    *(uint8_t*)0x7fff001fef2d = t194;
    *(uint8_t*)0x7fff001fef2c = t195;
    *(uint8_t*)0x7fff001fef2b = t196;
    *(uint8_t*)0x7fff001fef2a = t197;
    *(uint8_t*)0x7fff001fef29 = t198;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t199;
    *(uint8_t*)0x7fff001fef3e = t200;
    *(uint8_t*)0x7fff001fef3d = t201;
    *(uint8_t*)0x7fff001fef3c = t202;
    *(uint8_t*)0x7fff001fef3b = t203;
    *(uint8_t*)0x7fff001fef3a = t204;
    *(uint8_t*)0x7fff001fef39 = t205;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t206;
    *(uint8_t*)0x7fff001fef46 = t207;
    *(uint8_t*)0x7fff001fef45 = t208;
    *(uint8_t*)0x7fff001fef44 = t209;
    *(uint8_t*)0x7fff001fef43 = t210;
    *(uint8_t*)0x7fff001fef42 = t211;
    *(uint8_t*)0x7fff001fef41 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint8_t*)0x7fff001fef97 = t220;
    *(uint8_t*)0x7fff001fef96 = t221;
    *(uint8_t*)0x7fff001fef95 = t222;
    *(uint8_t*)0x7fff001fef94 = t223;
    *(uint8_t*)0x7fff001fef93 = t224;
    *(uint8_t*)0x7fff001fef92 = t225;
    *(uint8_t*)0x7fff001fef91 = t226;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t227;
    *(uint8_t*)0x7fff001fef9e = t228;
    *(uint8_t*)0x7fff001fef9d = t229;
    *(uint8_t*)0x7fff001fef9c = t230;
    *(uint8_t*)0x7fff001fef9b = t231;
    *(uint8_t*)0x7fff001fef9a = t232;
    *(uint8_t*)0x7fff001fef99 = t233;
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
    *(uint8_t*)0x7fff001fefb7 = t234;
    *(uint8_t*)0x7fff001fefb6 = t235;
    *(uint8_t*)0x7fff001fefb5 = t236;
    *(uint8_t*)0x7fff001fefb4 = t237;
    *(uint8_t*)0x7fff001fefb3 = t238;
    *(uint8_t*)0x7fff001fefb2 = t239;
    *(uint8_t*)0x7fff001fefb1 = t240;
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

    // 0x14040cc39: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14010c7c0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14010c7d1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418deb5c: push rbp
    *(uint8_t*)0x7fff001fee37 = t213;
    *(uint8_t*)0x7fff001fee36 = t214;
    *(uint8_t*)0x7fff001fee35 = t215;
    *(uint8_t*)0x7fff001fee34 = t216;
    *(uint8_t*)0x7fff001fee33 = t217;
    *(uint8_t*)0x7fff001fee32 = t218;
    *(uint8_t*)0x7fff001fee31 = t219;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418deb7a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2796;

    // 0x1418deb9c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x1418deba3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2835;

    // 0x1418dec3b: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v2860;

    // 0x1418dec73: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v2930;

    // 0x1418dece0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x666e2211067d1a7e;

    // 0x1418decf7: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3114;

    // 0x1418decff: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3218;

    // 0x1418ded0f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x29882f64f2a9cc9;

    // 0x1418ded15: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3272;

    // 0x1418ded28: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x29882f64f2a9cca;

    // 0x1418ded2e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3302;

    // 0x1418ded43: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3321;

    // 0x1418ded67: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3386;

    // 0x1418ded75: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3406;

    // 0x1418ded86: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t241;
    *(uint8_t*)0x7fff001fed96 = t242;
    *(uint8_t*)0x7fff001fed95 = t243;
    *(uint8_t*)0x7fff001fed94 = t244;
    *(uint8_t*)0x7fff001fed93 = t245;
    *(uint8_t*)0x7fff001fed92 = t246;
    *(uint8_t*)0x7fff001fed91 = t247;
    *(uint64_t*)0x7fff001fed90 = v3427;

    // 0x1418ded99: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd9ac7bb3e7c184a8;

    // 0x1418dedc5: cmp r12, rdx
    *(bytes<0>*)<sym> = t248;

    // 0x1418dedc8: mov esi, ecx
    *(bytes<0>*)<sym> = t249;

    // 0x1418dedca: adc esi, 0
    *(bytes<0>*)<sym> = t250;

    // 0x1418dede5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3463;

    // 0x1418dedf3: cmp r14, rdx
    *(bytes<0>*)<sym> = t251;

    // 0x1418dedf6: adc ecx, 0
    *(bytes<0>*)<sym> = t252;

    // 0x1418dee10: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2809;

    // 0x1418dee1d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3627;

    // 0x1418dee2e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3670;

    // 0x1418dee36: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v3689;

    // 0x1418dee53: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3734;

    // 0x1418dee5e: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t253;
    *(uint8_t*)0x7fff001fecbe = t254;
    *(uint8_t*)0x7fff001fecbd = t255;
    *(uint8_t*)0x7fff001fecbc = t256;
    *(uint8_t*)0x7fff001fecbb = t257;
    *(uint8_t*)0x7fff001fecba = t258;
    *(uint8_t*)0x7fff001fecb9 = t259;
    *(uint64_t*)0x7fff001fecb8 = v3749;

    // 0x1418dee73: cmp r13, 0x10
    *(bytes<0>*)<sym> = t260;

    // 0x1418dee77: adc ecx, 0
    *(bytes<0>*)<sym> = t261;

    // 0x1418dee7d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x9f;
    *(uint8_t*)0x7fff001fed5e = 0x2a;
    *(uint8_t*)0x7fff001fed5d = 0x5c;
    *(uint8_t*)0x7fff001fed5c = 0x94;
    *(uint8_t*)0x7fff001fed5b = 0x16;
    *(uint8_t*)0x7fff001fed5a = 0x84;
    *(uint8_t*)0x7fff001fed59 = 0x4e;
    *(uint64_t*)0x7fff001fed58 = v3797;

    // 0x1418dee88: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t262;
    *(uint8_t*)0x7fff001fecee = t263;
    *(uint8_t*)0x7fff001feced = t264;
    *(uint8_t*)0x7fff001fecec = t265;
    *(uint8_t*)0x7fff001feceb = t266;
    *(uint8_t*)0x7fff001fecea = t267;
    *(uint8_t*)0x7fff001fece9 = t268;
    *(uint64_t*)0x7fff001fece8 = v3810;

    // 0x1418dee93: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t269;
    *(uint8_t*)0x7fff001fecde = t270;
    *(uint8_t*)0x7fff001fecdd = t271;
    *(uint8_t*)0x7fff001fecdc = t272;
    *(uint8_t*)0x7fff001fecdb = t273;
    *(uint8_t*)0x7fff001fecda = t274;
    *(uint8_t*)0x7fff001fecd9 = t275;
    *(uint64_t*)0x7fff001fecd8 = v3823;

    // 0x1418dee9e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t276;
    *(uint8_t*)0x7fff001fedde = t277;
    *(uint8_t*)0x7fff001feddd = t278;
    *(uint8_t*)0x7fff001feddc = t279;
    *(uint8_t*)0x7fff001feddb = t280;
    *(uint8_t*)0x7fff001fedda = t281;
    *(uint8_t*)0x7fff001fedd9 = t282;
    *(uint64_t*)0x7fff001fedd8 = v3836;

    // 0x1418deea9: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t283;
    *(uint8_t*)0x7fff001fece6 = t284;
    *(uint8_t*)0x7fff001fece5 = t285;
    *(uint8_t*)0x7fff001fece4 = t286;
    *(uint8_t*)0x7fff001fece3 = t287;
    *(uint8_t*)0x7fff001fece2 = t288;
    *(uint8_t*)0x7fff001fece1 = t289;
    *(uint64_t*)0x7fff001fece0 = v3849;

    // 0x1418deeb7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3862;

    // 0x1418deec5: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t290;
    *(uint8_t*)0x7fff001fecd6 = t291;
    *(uint8_t*)0x7fff001fecd5 = t292;
    *(uint8_t*)0x7fff001fecd4 = t293;
    *(uint8_t*)0x7fff001fecd3 = t294;
    *(uint8_t*)0x7fff001fecd2 = t295;
    *(uint8_t*)0x7fff001fecd1 = t296;
    *(uint64_t*)0x7fff001fecd0 = v3875;

    // 0x1418deed3: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3888;

    // 0x1418deee1: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3901;

    // 0x1418deef6: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3916;

    // 0x1418def68: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1418df247: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4548;

    // 0x1418df251: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418df262: cmp dx, ax
    *(bytes<0>*)<sym> = 0x18;

    // 0x1418df274: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418df28d: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418df2a0: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418df2af: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418df2e5: cmp al, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1418df2ed: cmp bl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1418df36c: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5322;

    // 0x1418df38a: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0xac;

    // 0x1418df3ad: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0xe;
    *(uint8_t*)0x7fff001fecfe = 0x92;
    *(uint8_t*)0x7fff001fecfd = 0x49;
    *(uint8_t*)0x7fff001fecfc = 0xb8;
    *(uint8_t*)0x7fff001fecfb = 0xb7;
    *(uint8_t*)0x7fff001fecfa = 0x48;
    *(uint8_t*)0x7fff001fecf9 = 0x56;
    *(uint64_t*)0x7fff001fecf8 = v5417;

    // 0x1418df406: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd5192e0075b46fe0;

    // 0x1418df4ac: cmp rsi, 0x43
    *(bytes<0>*)<sym> = t297;

    // 0x1418df4b0: adc r8d, 0
    *(bytes<0>*)<sym> = t298;

    // 0x1418df4c2: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5832;

    // 0x1418df502: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5936;

    // 0x1418df590: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6078;

    // 0x1418df59e: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v5648;

    // 0x1418df621: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6253;

    // 0x1418df6d0: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x27;
    *(uint8_t*)0x7fff001fed26 = 0xf0;
    *(uint8_t*)0x7fff001fed25 = 0x2e;
    *(uint8_t*)0x7fff001fed24 = 0x39;
    *(uint8_t*)0x7fff001fed23 = 0xa2;
    *(uint8_t*)0x7fff001fed22 = 0x76;
    *(uint8_t*)0x7fff001fed21 = 0x21;
    *(uint64_t*)0x7fff001fed20 = v6453;

    // 0x1418df706: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6519;

    // 0x1418df788: cmp rsi, r8
    *(bytes<0>*)<sym> = v6650;

    // 0x1418df791: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418df796: mov qword ptr [r14 + r11], r15
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v6191;

    // 0x1418df7a7: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xdc;
    *(uint8_t*)0x7fff001fedc6 = 0xb2;
    *(uint8_t*)0x7fff001fedc5 = 0xe7;
    *(uint8_t*)0x7fff001fedc4 = 0xe6;
    *(uint8_t*)0x7fff001fedc3 = 0x11;
    *(uint8_t*)0x7fff001fedc2 = 0xb9;
    *(uint8_t*)0x7fff001fedc1 = 0x76;
    *(uint64_t*)0x7fff001fedc0 = v6736;

    // 0x1418df803: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xdc;
    *(uint8_t*)0x7fff001fed2e = 0xb2;
    *(uint8_t*)0x7fff001fed2d = 0xe7;
    *(uint8_t*)0x7fff001fed2c = 0xe6;
    *(uint8_t*)0x7fff001fed2b = 0x11;
    *(uint8_t*)0x7fff001fed2a = 0xb9;
    *(uint8_t*)0x7fff001fed29 = 0x76;
    *(uint64_t*)0x7fff001fed28 = v6845;

    // 0x1418df905: mov dword ptr [rax + rcx], ebx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x0;

    // 0x1418df91c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4b41113d3af85c78;

    // 0x1418df933: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7179;

    // 0x1418df93a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7168;

    // 0x1418df952: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t299;
    *(uint8_t*)0x7fff001fed96 = t300;
    *(uint8_t*)0x7fff001fed95 = t301;
    *(uint8_t*)0x7fff001fed94 = t302;
    *(uint8_t*)0x7fff001fed93 = t303;
    *(uint8_t*)0x7fff001fed92 = t304;
    *(uint8_t*)0x7fff001fed91 = t305;
    *(uint64_t*)0x7fff001fed90 = v7214;

    // 0x1418df95d: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7233;

    // 0x1418df99b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7289;

    // 0x1418df99f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x1f;
    *(uint8_t*)0x7fff001fed0e = 0x73;
    *(uint8_t*)0x7fff001fed0d = 0x5b;
    *(uint8_t*)0x7fff001fed0c = 0x81;
    *(uint8_t*)0x7fff001fed0b = 0x16;
    *(uint8_t*)0x7fff001fed0a = 0x66;
    *(uint8_t*)0x7fff001fed09 = 0xbf;
    *(uint64_t*)0x7fff001fed08 = v7296;

    // 0x1418df9ec: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xdf;
    *(uint8_t*)0x7fff001fed8e = 0xc2;
    *(uint8_t*)0x7fff001fed8d = 0x53;
    *(uint8_t*)0x7fff001fed8c = 0xf8;
    *(uint8_t*)0x7fff001fed8b = 0xf2;
    *(uint8_t*)0x7fff001fed8a = 0xaa;
    *(uint8_t*)0x7fff001fed89 = 0x73;
    *(uint64_t*)0x7fff001fed88 = v7384;

    // 0x1418dfa01: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0xd6;
    *(uint8_t*)0x7fff001fedae = 0xfd;
    *(uint8_t*)0x7fff001fedad = 0xcb;
    *(uint8_t*)0x7fff001fedac = 0x12;
    *(uint8_t*)0x7fff001fedab = 0x30;
    *(uint8_t*)0x7fff001fedaa = 0x58;
    *(uint8_t*)0x7fff001feda9 = 0x50;
    *(uint64_t*)0x7fff001feda8 = v7414;

    // 0x1418dfa3b: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x2e;
    *(uint8_t*)0x7fff001fedb6 = 0x7a;
    *(uint8_t*)0x7fff001fedb5 = 0x91;
    *(uint8_t*)0x7fff001fedb4 = 0xd8;
    *(uint8_t*)0x7fff001fedb3 = 0xb0;
    *(uint8_t*)0x7fff001fedb2 = 0x60;
    *(uint8_t*)0x7fff001fedb1 = 0xbe;
    *(uint64_t*)0x7fff001fedb0 = v7487;

    // 0x1418dfa91: mov ecx, esi
    *(bytes<0>*)<sym> = t306;

    // 0x1418dfac7: mov ecx, esi
    *(bytes<0>*)<sym> = t307;

    // 0x1418dfaf9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7719;

    // 0x1418dfb20: mov ecx, esi
    *(bytes<0>*)<sym> = t308;

    // 0x1418dfb41: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7811;

    // 0x1418dfb71: mov ecx, esi
    *(bytes<0>*)<sym> = t309;

    // 0x1418dfb92: cmp r10, rcx
    *(bytes<0>*)<sym> = t310;

    // 0x1418dfb99: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7922;

    // 0x1418dfba9: movzx ecx, dl
    *(bytes<0>*)<sym> = t311;
    *(bytes<0>*)<sym> = t312;

    // 0x1418dfbac: and esi, ecx
    *(bytes<0>*)<sym> = t313;

    // 0x1418dfbb1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t314;
    *(uint8_t*)0x7fff001fee16 = t315;
    *(uint8_t*)0x7fff001fee15 = t316;
    *(uint8_t*)0x7fff001fee14 = t317;
    *(uint8_t*)0x7fff001fee13 = t318;
    *(uint8_t*)0x7fff001fee12 = t319;
    *(uint8_t*)0x7fff001fee11 = t320;
    *(uint64_t*)0x7fff001fee10 = v7944;

    // 0x1418dfbdb: mov ecx, esi
    *(bytes<0>*)<sym> = t321;

    // 0x1418dfbea: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t322;
    *(uint8_t*)0x7fff001fedde = t323;
    *(uint8_t*)0x7fff001feddd = t324;
    *(uint8_t*)0x7fff001feddc = t325;
    *(uint8_t*)0x7fff001feddb = t326;
    *(uint8_t*)0x7fff001fedda = t327;
    *(uint8_t*)0x7fff001fedd9 = t328;
    *(uint64_t*)0x7fff001fedd8 = v8022;

    // 0x1418dfc2a: mov ecx, esi
    *(bytes<0>*)<sym> = t329;

    // 0x1418dfc59: mov ecx, esi
    *(bytes<0>*)<sym> = t329;

    // 0x1418dfc98: mov ecx, esi
    *(bytes<0>*)<sym> = t329;

    // 0x1418dfcc0: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t330;
    *(uint8_t*)0x7fff001fed3e = t331;
    *(uint8_t*)0x7fff001fed3d = t332;
    *(uint8_t*)0x7fff001fed3c = t333;
    *(uint8_t*)0x7fff001fed3b = t334;
    *(uint8_t*)0x7fff001fed3a = t335;
    *(uint8_t*)0x7fff001fed39 = t336;
    *(uint64_t*)0x7fff001fed38 = v8274;

    // 0x1418dfcd5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t337;
    *(uint8_t*)0x7fff001fed36 = t338;
    *(uint8_t*)0x7fff001fed35 = t339;
    *(uint8_t*)0x7fff001fed34 = t340;
    *(uint8_t*)0x7fff001fed33 = t341;
    *(uint8_t*)0x7fff001fed32 = t342;
    *(uint8_t*)0x7fff001fed31 = t343;
    *(uint64_t*)0x7fff001fed30 = v8300;

    // 0x1418dfcf0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8331;

    // 0x1418dfd1c: mov ecx, esi
    *(bytes<0>*)<sym> = t329;

    // 0x1418dfd3e: mov qword ptr [rcx + rdx], r13
    *(uint8_t*)0x7fff001ff00f = 0xdc;
    *(uint8_t*)0x7fff001ff00e = 0xb2;
    *(uint8_t*)0x7fff001ff00d = 0xe7;
    *(uint8_t*)0x7fff001ff00c = 0xe6;
    *(uint8_t*)0x7fff001ff00b = 0x11;
    *(uint8_t*)0x7fff001ff00a = 0xb9;
    *(uint8_t*)0x7fff001ff009 = 0x76;
    *(uint64_t*)0x7fff001ff008 = v8406;

    // 0x1418dfd5c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x860a45a01042e3b3;

    // 0x1418dfd96: mov r13d, esi
    *(bytes<0>*)<sym> = t329;

    // 0x1418dfd99: mov ecx, esi
    *(bytes<0>*)<sym> = t329;

    // 0x1418dfe7c: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xf5;
    *(uint8_t*)0x7fff001fedd6 = 0xf0;
    *(uint8_t*)0x7fff001fedd5 = 0xcd;
    *(uint8_t*)0x7fff001fedd4 = 0xad;
    *(uint8_t*)0x7fff001fedd3 = 0x4;
    *(uint8_t*)0x7fff001fedd2 = 0x71;
    *(uint8_t*)0x7fff001fedd1 = 0xec;
    *(uint64_t*)0x7fff001fedd0 = v8763;

    // 0x1418dfe90: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8690;

    // 0x1418dfea1: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t344;
    *(uint8_t*)0x7fff001fedf6 = t345;
    *(uint8_t*)0x7fff001fedf5 = t346;
    *(uint8_t*)0x7fff001fedf4 = t347;
    *(uint8_t*)0x7fff001fedf3 = t348;
    *(uint8_t*)0x7fff001fedf2 = t349;
    *(uint8_t*)0x7fff001fedf1 = t350;
    *(uint64_t*)0x7fff001fedf0 = v8822;

    // 0x1418dff28: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = t344;
    *(uint8_t*)0x7fff001fee46 = t345;
    *(uint8_t*)0x7fff001fee45 = t346;
    *(uint8_t*)0x7fff001fee44 = t347;
    *(uint8_t*)0x7fff001fee43 = t348;
    *(uint8_t*)0x7fff001fee42 = t349;
    *(uint8_t*)0x7fff001fee41 = t350;
    *(uint64_t*)0x7fff001fee40 = v8822;

    // 0x1418dff2b: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
    *(uint64_t*)0x7fff001fee48 = v9031;

    // 0x1418dff55: add qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0xca;
    *(uint8_t*)0x7fff001fed85 = 0x50;
    *(uint8_t*)0x7fff001fed84 = 0x85;
    *(uint8_t*)0x7fff001fed83 = 0xf6;
    *(uint8_t*)0x7fff001fed82 = 0xee;
    *(uint8_t*)0x7fff001fed81 = 0xcc;
    *(uint64_t*)0x7fff001fed80 = 0xca5085f6eecce5;

    // 0x1418dff9e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9190;

    // 0x1418dffb6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x51;
    *(uint8_t*)0x7fff001fedfe = 0xd2;
    *(uint8_t*)0x7fff001fedfd = 0xc9;
    *(uint8_t*)0x7fff001fedfc = 0x15;
    *(uint8_t*)0x7fff001fedfb = 0x11;
    *(uint8_t*)0x7fff001fedfa = 0x7d;
    *(uint8_t*)0x7fff001fedf9 = 0xda;
    *(uint64_t*)0x7fff001fedf8 = v9223;

    // 0x1418e0036: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t358;
    *(uint8_t*)0x7fff001fee76 = t359;
    *(uint8_t*)0x7fff001fee75 = t360;
    *(uint8_t*)0x7fff001fee74 = t361;
    *(uint8_t*)0x7fff001fee73 = t362;
    *(uint8_t*)0x7fff001fee72 = t363;
    *(uint8_t*)0x7fff001fee71 = t364;
    *(uint64_t*)0x7fff001fee70 = v9368;

    // 0x1418e0088: mov qword ptr [r10 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t365;
    *(uint8_t*)0x7fff001fef2e = t366;
    *(uint8_t*)0x7fff001fef2d = t367;
    *(uint8_t*)0x7fff001fef2c = t368;
    *(uint8_t*)0x7fff001fef2b = t369;
    *(uint8_t*)0x7fff001fef2a = t370;
    *(uint8_t*)0x7fff001fef29 = t371;
    *(uint64_t*)0x7fff001fef28 = v9487;

    // 0x1418e00ee: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t372;
    *(uint8_t*)0x7fff001fef36 = t373;
    *(uint8_t*)0x7fff001fef35 = t374;
    *(uint8_t*)0x7fff001fef34 = t375;
    *(uint8_t*)0x7fff001fef33 = t376;
    *(uint8_t*)0x7fff001fef32 = t377;
    *(uint8_t*)0x7fff001fef31 = t378;
    *(uint64_t*)0x7fff001fef30 = v9610;

    // 0x1418e0137: mov qword ptr [r8 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9684;

    // 0x1418e0161: mov qword ptr [r8 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9715;

    // 0x1418e0194: mov qword ptr [r8 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t379;
    *(uint8_t*)0x7fff001fef96 = t380;
    *(uint8_t*)0x7fff001fef95 = t381;
    *(uint8_t*)0x7fff001fef94 = t382;
    *(uint8_t*)0x7fff001fef93 = t383;
    *(uint8_t*)0x7fff001fef92 = t384;
    *(uint8_t*)0x7fff001fef91 = t385;
    *(uint64_t*)0x7fff001fef90 = v9785;

    // 0x1418e01fb: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t386;
    *(uint8_t*)0x7fff001fefb6 = t387;
    *(uint8_t*)0x7fff001fefb5 = t388;
    *(uint8_t*)0x7fff001fefb4 = t389;
    *(uint8_t*)0x7fff001fefb3 = t390;
    *(uint8_t*)0x7fff001fefb2 = t391;
    *(uint8_t*)0x7fff001fefb1 = t392;
    *(uint64_t*)0x7fff001fefb0 = v9900;

    // 0x1418e0269: mov qword ptr [r8 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t393;
    *(uint8_t*)0x7fff001fefde = t394;
    *(uint8_t*)0x7fff001fefdd = t395;
    *(uint8_t*)0x7fff001fefdc = t396;
    *(uint8_t*)0x7fff001fefdb = t397;
    *(uint8_t*)0x7fff001fefda = t398;
    *(uint8_t*)0x7fff001fefd9 = t399;
    *(uint64_t*)0x7fff001fefd8 = v10017;

    // 0x140463506: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x14046350b;

    // 0x140463513: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x140463517;

    // 0xdcb2e7e611b976c2: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t400;
    *(uint8_t*)0xdcb2e7e611b976c2 = t400;

    // 0xdcb2e7e611b976c4: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t401;
    *(uint8_t*)0xdcb2e7e611b976c2 = t401;

    // 0xdcb2e7e611b976c6: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t402;
    *(uint8_t*)0xdcb2e7e611b976c2 = t402;

    // 0xdcb2e7e611b976c8: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t403;
    *(uint8_t*)0xdcb2e7e611b976c2 = t403;

    // 0xdcb2e7e611b976ca: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t404;
    *(uint8_t*)0xdcb2e7e611b976c2 = t404;

    // 0xdcb2e7e611b976cc: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t405;
    *(uint8_t*)0xdcb2e7e611b976c2 = t405;

    // 0xdcb2e7e611b976ce: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t406;
    *(uint8_t*)0xdcb2e7e611b976c2 = t406;

    // 0xdcb2e7e611b976d0: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t407;
    *(uint8_t*)0xdcb2e7e611b976c2 = t407;

    // 0xdcb2e7e611b976d2: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t408;
    *(uint8_t*)0xdcb2e7e611b976c2 = t408;

    // 0xdcb2e7e611b976d4: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t409;
    *(uint8_t*)0xdcb2e7e611b976c2 = t409;

    // 0xdcb2e7e611b976d6: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t410;
    *(uint8_t*)0xdcb2e7e611b976c2 = t410;

    // 0xdcb2e7e611b976d8: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t411;
    *(uint8_t*)0xdcb2e7e611b976c2 = t411;

    // 0xdcb2e7e611b976da: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t412;
    *(uint8_t*)0xdcb2e7e611b976c2 = t412;

    // 0xdcb2e7e611b976dc: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t413;
    *(uint8_t*)0xdcb2e7e611b976c2 = t413;

    // 0xdcb2e7e611b976de: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t414;
    *(uint8_t*)0xdcb2e7e611b976c2 = t414;

    // 0xdcb2e7e611b976e0: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t415;
    *(uint8_t*)0xdcb2e7e611b976c2 = t415;

    // 0xdcb2e7e611b976e2: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t416;
    *(uint8_t*)0xdcb2e7e611b976c2 = t416;

    // 0xdcb2e7e611b976e4: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t417;
    *(uint8_t*)0xdcb2e7e611b976c2 = t417;

    // 0xdcb2e7e611b976e6: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t418;
    *(uint8_t*)0xdcb2e7e611b976c2 = t418;

    // 0xdcb2e7e611b976e8: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t419;
    *(uint8_t*)0xdcb2e7e611b976c2 = t419;

    // 0xdcb2e7e611b976ea: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t420;
    *(uint8_t*)0xdcb2e7e611b976c2 = t420;

    // 0xdcb2e7e611b976ec: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t421;
    *(uint8_t*)0xdcb2e7e611b976c2 = t421;

    // 0xdcb2e7e611b976ee: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t422;
    *(uint8_t*)0xdcb2e7e611b976c2 = t422;

    // 0xdcb2e7e611b976f0: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t423;
    *(uint8_t*)0xdcb2e7e611b976c2 = t423;

    // 0xdcb2e7e611b976f2: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t424;
    *(uint8_t*)0xdcb2e7e611b976c2 = t424;

    // 0xdcb2e7e611b976f4: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t425;
    *(uint8_t*)0xdcb2e7e611b976c2 = t425;

    // 0xdcb2e7e611b976f6: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t426;
    *(uint8_t*)0xdcb2e7e611b976c2 = t426;

    // 0xdcb2e7e611b976f8: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t427;
    *(uint8_t*)0xdcb2e7e611b976c2 = t427;

    // 0xdcb2e7e611b976fa: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t428;
    *(uint8_t*)0xdcb2e7e611b976c2 = t428;

    // 0xdcb2e7e611b976fc: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t429;
    *(uint8_t*)0xdcb2e7e611b976c2 = t429;

    // 0xdcb2e7e611b976fe: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t430;
    *(uint8_t*)0xdcb2e7e611b976c2 = t430;

    // 0xdcb2e7e611b97700: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t431;
    *(uint8_t*)0xdcb2e7e611b976c2 = t431;

    // 0xdcb2e7e611b97702: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t432;
    *(uint8_t*)0xdcb2e7e611b976c2 = t432;

    // 0xdcb2e7e611b97704: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t433;
    *(uint8_t*)0xdcb2e7e611b976c2 = t433;

    // 0xdcb2e7e611b97706: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t434;
    *(uint8_t*)0xdcb2e7e611b976c2 = t434;

    // 0xdcb2e7e611b97708: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t435;
    *(uint8_t*)0xdcb2e7e611b976c2 = t435;

    // 0xdcb2e7e611b9770a: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t436;
    *(uint8_t*)0xdcb2e7e611b976c2 = t436;

    // 0xdcb2e7e611b9770c: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t437;
    *(uint8_t*)0xdcb2e7e611b976c2 = t437;

    // 0xdcb2e7e611b9770e: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t438;
    *(uint8_t*)0xdcb2e7e611b976c2 = t438;

    // 0xdcb2e7e611b97710: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t439;
    *(uint8_t*)0xdcb2e7e611b976c2 = t439;

    // 0xdcb2e7e611b97712: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t440;
    *(uint8_t*)0xdcb2e7e611b976c2 = t440;
```
