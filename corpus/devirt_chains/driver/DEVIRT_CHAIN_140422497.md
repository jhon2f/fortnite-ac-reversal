# Devirtualized pseudocode — chain driver_140422497

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140422497` |
| seed | `0x3174cd225d6208f5` |
| insns_emulated | `3527` |
| expected_insns | `869` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafe165` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 825 |
| raw mem_writes | 6302 |
| stmts after lifting | 2019 |
| constant-only writes before fold | 1176 |
| constant-only writes after fold  | 1176 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 553 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xaf80689b3eafffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafe167
```

## CSE common sub-expressions

```
    t1 = (v2882 - v2807)
    t2 = (v2892 + v2884)
    t3 = (v2894 - v2813)
    t4 = (v2884 + v2794)
    t5 = (v2933 - v2813)
    t6 = (v2941 - v2910)
    t7 = (v2813 + v2807)
    t8 = (v2963 + v2910)
    t9 = (v3381 ^ v3379)
   t10 = (v3383 * v3379)
   t11 = (v3394 >> 0x3c)
   t12 = (v3403 >> 0x20)
   t13 = (v3405 >> (zext<64>(extract<7:0>(v3396)) & 0x3f))
   t14 = (v3421 ^ v3419)
   t15 = (v3423 * v3419)
   t16 = (v3434 >> 0x3c)
   t17 = (v3443 >> 0x20)
   t18 = (v3445 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
   t19 = (v3412 ^ v3390)
   t20 = (v3459 * v3379)
   t21 = (v3452 ^ v3430)
   t22 = (v3470 * v3419)
   t23 = (v3466 ^ v3477)
   t24 = (v3488 ^ v3481)
   t25 = (v3499 ^ v3497)
   t26 = (v3501 * v3497)
   t27 = (v3512 >> 0x3c)
   t28 = (v3521 >> 0x20)
   t29 = (v3523 >> (zext<64>(extract<7:0>(v3514)) & 0x3f))
   t30 = (v3530 ^ v3508)
   t31 = (v3537 * v3497)
   t32 = (v3544 ^ v3477)
   t33 = (v3568 ^ v3548)
   t34 = (v3570 | v3490)
   t35 = concat(extract<63:8>(v3477), ((v3613 == 1) ? 0x1 : 0x0))
   t36 = (v3619 ^ v3617)
   t37 = (v3621 * v3617)
   t38 = (v3632 >> 0x3c)
   t39 = (v3641 >> 0x20)
   t40 = (v3643 >> (zext<64>(extract<7:0>(v3634)) & 0x3f))
   t41 = (v3650 ^ v3628)
   t42 = (v3657 * v3617)
   t43 = concat(extract<63:8>(v3477), (((v3613 == 1) ? 0x1 : 0x0) & 0x1))
   t44 = (v3664 ^ v3555)
   t45 = concat(0x0, ((v3690 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3697)
   t47 = zext<?>(v3700)
   t48 = (v3721 ^ v3719)
   t49 = (v3723 * v3719)
   t50 = (v3734 >> 0x3c)
   t51 = (v3743 >> 0x20)
   t52 = (v3745 >> (zext<64>(extract<7:0>(v3736)) & 0x3f))
   t53 = (v3752 ^ v3730)
   t54 = (v3768 ^ v3766)
   t55 = (v3770 * v3766)
   t56 = (v3781 >> 0x3c)
   t57 = (v3792 >> 0x20)
   t58 = (v3794 >> (zext<64>(extract<7:0>(v3783)) & 0x3f))
   t59 = (v3759 * v3719)
   t60 = (v3801 ^ v3777)
   t61 = (v3812 * v3766)
   t62 = (v3808 ^ v3819)
   t63 = (v3832 ^ v3830)
   t64 = (v3834 * v3830)
   t65 = (v3845 >> 0x3c)
   t66 = (v3854 >> 0x20)
   t67 = (v3856 >> (zext<64>(extract<7:0>(v3847)) & 0x3f))
   t68 = (v3870 ^ v3823)
   t69 = (v3863 ^ v3841)
   t70 = (v3879 * v3830)
   t71 = (v3886 ^ v3819)
   t72 = (v3897 ^ v3890)
   t73 = (v3899 | v3872)
   t74 = concat(extract<63:8>(v3928), ((v3933 == 1) ? 0x1 : 0x0))
   t75 = (v3939 ^ v3937)
   t76 = (v3941 * v3937)
   t77 = (v3952 >> 0x3c)
   t78 = (v3961 >> 0x20)
   t79 = (v3963 >> (zext<64>(extract<7:0>(v3954)) & 0x3f))
   t80 = (v3970 ^ v3948)
   t81 = (v3977 * v3937)
   t82 = concat(extract<63:8>(v3928), 0x0)
   t83 = (v3984 ^ v3819)
   t84 = concat(0x0, ((v4010 == 1) ? 0x1 : 0x0))
   t85 = (v4092 | v4054)
   t86 = (v4099 | v4106)
   t87 = (v4126 * v4119)
   t88 = (v4132 + v4128)
   t89 = (v4969 * v2794)
   t90 = (v5444 ^ v5442)
   t91 = (v5446 * v5442)
   t92 = (v5457 >> 0x3c)
   t93 = (v5466 >> 0x20)
   t94 = (v5468 >> (zext<64>(extract<7:0>(v5459)) & 0x3f))
   t95 = (v5475 ^ v5453)
   t96 = (v5507 * v5442)
   t97 = (v5514 ^ v3477)
   t98 = (v5518 - v5499)
   t99 = (v5541 - v5537)
  t100 = (v5557 + v5549)
  t101 = (v3377 ^ v5567)
  t102 = (v5569 * v5567)
  t103 = (v5580 >> 0x3c)
  t104 = (v5589 >> 0x20)
  t105 = (v5591 >> (zext<64>(extract<7:0>(v5582)) & 0x3f))
  t106 = (v5598 ^ v5576)
  t107 = (v5605 * v5567)
  t108 = (v5612 ^ v3819)
  t109 = (v5559 * v5623)
  t110 = (v5537 + v5625)
  t111 = (v5629 + v5499)
  t112 = (v5616 - v5499)
  t113 = (v5639 - v5537)
  t114 = (v5647 - v5625)
  t115 = (v5663 - v5631)
  t116 = (v5687 + v5679)
  t117 = (v5631 + v4548)
  t118 = (v5713 + v5705)
  t119 = (v5750 * v4561)
  t120 = zext<?>(v5756)
  t121 = (v5752 - v5757)
  t122 = (v4561 - v5773)
  t123 = (v5828 - v5773)
  t124 = (v5835 - v5822)
  t125 = (v5851 + v5843)
  t126 = (v5801 - v5822)
  t127 = (v5822 + v5773)
  t128 = (v5623 | v5535)
  t129 = (v5853 * v5877)
  t130 = (v5861 - v5895)
  t131 = (v5869 + v5895)
  t132 = (v6097 * v6099)
  t133 = (v6099 - v6090)
  t134 = (v6101 - v6090)
  t135 = (v6127 + v6151)
  t136 = (v6143 - v6151)
  t137 = (v6268 | v6259)
  t138 = (v6163 * v6270)
  t139 = (v6277 + v6155)
  t140 = (v6358 * v6365)
  t141 = (v6373 * v6371)
  t142 = (v6375 + v4976)
  t143 = (v6387 * v6365)
  t144 = (v6367 * v6401)
  t145 = (v6365 * v6371)
  t146 = (v6393 + v6403)
  t147 = (v6407 + v6403)
  t148 = (v6470 * v6472)
  t149 = (v6474 + v6480)
  t150 = (v6480 + v6472)
  t151 = (v6515 | v6266)
  t152 = (v6535 * v6522)
  t153 = (v6553 + v6561)
  t154 = (v6676 * v5877)
  t155 = -(v6684)
  t156 = (v6751 | v6522)
  t157 = (v6753 | v6744)
  t158 = (v6769 * v6767)
  t159 = (v6775 + v6771)
  t160 = (v6777 * v4591)
  t161 = (v6800 * v6802)
  t162 = (v6814 * v6810)
  t163 = (v6816 + v6804)
  t164 = (v6828 * v6802)
  t165 = (v6834 * v6810)
  t166 = (v6836 + v6830)
  t167 = (v6840 * v6270)
  t168 = (v6848 + v6820)
  t169 = (v7003 * v3701)
  t170 = (v6993 - v7011)
  t171 = (v7023 + v7015)
  t172 = (v7045 + v7037)
  t173 = (v7083 + v7011)
  t174 = (v7115 + v7107)
  t175 = (v7117 + v5729)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2058)
  t198 = extract<55:48>(v2058)
  t199 = extract<47:40>(v2058)
  t200 = extract<39:32>(v2058)
  t201 = extract<31:24>(v2058)
  t202 = extract<23:16>(v2058)
  t203 = extract<15:8>(v2058)
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2055)
  t226 = extract<55:48>(v2055)
  t227 = extract<47:40>(v2055)
  t228 = extract<39:32>(v2055)
  t229 = extract<31:24>(v2055)
  t230 = extract<23:16>(v2055)
  t231 = extract<15:8>(v2055)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2403)
  t240 = extract<55:48>(v2403)
  t241 = extract<47:40>(v2403)
  t242 = extract<39:32>(v2403)
  t243 = extract<31:24>(v2403)
  t244 = extract<23:16>(v2403)
  t245 = extract<15:8>(v2403)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v2794)
  t261 = extract<55:48>(v2794)
  t262 = extract<47:40>(v2794)
  t263 = extract<39:32>(v2794)
  t264 = extract<31:24>(v2794)
  t265 = extract<23:16>(v2794)
  t266 = extract<15:8>(v2794)
  t267 = extract<63:56>(v3477)
  t268 = extract<55:48>(v3477)
  t269 = extract<47:40>(v3477)
  t270 = extract<39:32>(v3477)
  t271 = extract<31:24>(v3477)
  t272 = extract<23:16>(v3477)
  t273 = extract<15:8>(v3477)
  t274 = (v3675 - v3682)
  t275 = (((v3613 == 1) ? 0x1 : 0x0) & 0x1)
  t276 = zext<?>(v3696)
  t277 = (extract<31:0>(v3694) & v3697)
  t278 = extract<63:56>(v3701)
  t279 = extract<55:48>(v3701)
  t280 = extract<47:40>(v3701)
  t281 = extract<39:32>(v3701)
  t282 = extract<31:24>(v3700)
  t283 = extract<23:16>(v3700)
  t284 = extract<15:8>(v3700)
  t285 = (v3995 - v4002)
  t286 = extract<63:56>(v4054)
  t287 = extract<55:48>(v4054)
  t288 = extract<47:40>(v4054)
  t289 = extract<39:32>(v4054)
  t290 = extract<63:56>(v4563)
  t291 = extract<55:48>(v4563)
  t292 = extract<47:40>(v4563)
  t293 = extract<39:32>(v4563)
  t294 = extract<31:24>(v4563)
  t295 = extract<23:16>(v4563)
  t296 = extract<15:8>(v4563)
  t297 = extract<63:56>(v4578)
  t298 = extract<55:48>(v4578)
  t299 = extract<47:40>(v4578)
  t300 = extract<39:32>(v4578)
  t301 = extract<31:24>(v4578)
  t302 = extract<23:16>(v4578)
  t303 = extract<15:8>(v4578)
  t304 = extract<63:56>(v4591)
  t305 = extract<55:48>(v4591)
  t306 = extract<47:40>(v4591)
  t307 = extract<39:32>(v4591)
  t308 = extract<31:24>(v4591)
  t309 = extract<23:16>(v4591)
  t310 = extract<15:8>(v4591)
  t311 = extract<63:56>(v4604)
  t312 = extract<55:48>(v4604)
  t313 = extract<47:40>(v4604)
  t314 = extract<39:32>(v4604)
  t315 = extract<31:24>(v4604)
  t316 = extract<23:16>(v4604)
  t317 = extract<15:8>(v4604)
  t318 = extract<63:56>(v4976)
  t319 = extract<55:48>(v4976)
  t320 = extract<47:40>(v4976)
  t321 = extract<39:32>(v4976)
  t322 = extract<31:24>(v4976)
  t323 = extract<23:16>(v4976)
  t324 = extract<15:8>(v4976)
  t325 = extract<7:0>(v4980)
  t326 = extract<63:56>(v5729)
  t327 = extract<55:48>(v5729)
  t328 = extract<47:40>(v5729)
  t329 = extract<39:32>(v5729)
  t330 = extract<31:24>(v5729)
  t331 = extract<23:16>(v5729)
  t332 = extract<15:8>(v5729)
  t333 = extract<31:0>(v4578)
  t334 = extract<63:56>(v5877)
  t335 = extract<55:48>(v5877)
  t336 = extract<47:40>(v5877)
  t337 = extract<39:32>(v5877)
  t338 = extract<31:24>(v5877)
  t339 = extract<23:16>(v5877)
  t340 = extract<15:8>(v5877)
  t341 = extract<63:56>(v5737)
  t342 = extract<55:48>(v5737)
  t343 = extract<47:40>(v5737)
  t344 = extract<39:32>(v5737)
  t345 = extract<31:24>(v5737)
  t346 = extract<23:16>(v5737)
  t347 = extract<15:8>(v5737)
  t348 = extract<63:56>(v5939)
  t349 = extract<55:48>(v5939)
  t350 = extract<47:40>(v5939)
  t351 = extract<39:32>(v5939)
  t352 = extract<31:24>(v5939)
  t353 = extract<23:16>(v5939)
  t354 = extract<15:8>(v5939)
  t355 = extract<63:56>(v6281)
  t356 = extract<55:48>(v6281)
  t357 = extract<47:40>(v6281)
  t358 = extract<39:32>(v6281)
  t359 = extract<31:24>(v6281)
  t360 = extract<23:16>(v6281)
  t361 = extract<15:8>(v6281)
  t362 = extract<63:56>(v6451)
  t363 = extract<55:48>(v6451)
  t364 = extract<47:40>(v6451)
  t365 = extract<39:32>(v6451)
  t366 = extract<31:24>(v6451)
  t367 = extract<23:16>(v6451)
  t368 = extract<15:8>(v6451)
  t369 = extract<63:56>(v6565)
  t370 = extract<55:48>(v6565)
  t371 = extract<47:40>(v6565)
  t372 = extract<39:32>(v6565)
  t373 = extract<31:24>(v6565)
  t374 = extract<23:16>(v6565)
  t375 = extract<15:8>(v6565)
  t376 = extract<63:56>(v6708)
  t377 = extract<55:48>(v6708)
  t378 = extract<47:40>(v6708)
  t379 = extract<39:32>(v6708)
  t380 = extract<31:24>(v6708)
  t381 = extract<23:16>(v6708)
  t382 = extract<15:8>(v6708)
  t383 = extract<63:56>(v6785)
  t384 = extract<55:48>(v6785)
  t385 = extract<47:40>(v6785)
  t386 = extract<39:32>(v6785)
  t387 = extract<31:24>(v6785)
  t388 = extract<23:16>(v6785)
  t389 = extract<15:8>(v6785)
  t390 = extract<63:56>(v6852)
  t391 = extract<55:48>(v6852)
  t392 = extract<47:40>(v6852)
  t393 = extract<39:32>(v6852)
  t394 = extract<31:24>(v6852)
  t395 = extract<23:16>(v6852)
  t396 = extract<15:8>(v6852)
  t397 = extract<7:0>(v7191)
  t398 = (0x2 * extract<7:0>(v7191))
  t399 = (0x3 * extract<7:0>(v7191))
  t400 = (0x4 * extract<7:0>(v7191))
  t401 = (0x5 * extract<7:0>(v7191))
  t402 = (0x6 * extract<7:0>(v7191))
  t403 = (0x7 * extract<7:0>(v7191))
  t404 = (0x8 * extract<7:0>(v7191))
  t405 = (0x9 * extract<7:0>(v7191))
  t406 = (0xa * extract<7:0>(v7191))
  t407 = (0xb * extract<7:0>(v7191))
  t408 = (0xc * extract<7:0>(v7191))
  t409 = (0xd * extract<7:0>(v7191))
  t410 = (0xe * extract<7:0>(v7191))
  t411 = (0xf * extract<7:0>(v7191))
  t412 = (0x10 * extract<7:0>(v7191))
  t413 = (0x11 * extract<7:0>(v7191))
  t414 = (0x12 * extract<7:0>(v7191))
  t415 = (0x13 * extract<7:0>(v7191))
  t416 = (0x14 * extract<7:0>(v7191))
  t417 = (0x15 * extract<7:0>(v7191))
  t418 = (0x16 * extract<7:0>(v7191))
  t419 = (0x17 * extract<7:0>(v7191))
  t420 = (0x18 * extract<7:0>(v7191))
  t421 = (0x19 * extract<7:0>(v7191))
  t422 = (0x1a * extract<7:0>(v7191))
  t423 = (0x1b * extract<7:0>(v7191))
  t424 = (0x1c * extract<7:0>(v7191))
  t425 = (0x1d * extract<7:0>(v7191))
  t426 = (0x1e * extract<7:0>(v7191))
  t427 = (0x1f * extract<7:0>(v7191))
  t428 = (0x20 * extract<7:0>(v7191))
  t429 = (0x21 * extract<7:0>(v7191))
  t430 = (0x22 * extract<7:0>(v7191))
  t431 = (0x23 * extract<7:0>(v7191))
  t432 = (0x24 * extract<7:0>(v7191))
  t433 = (0x25 * extract<7:0>(v7191))
  t434 = (0x26 * extract<7:0>(v7191))
  t435 = (0x27 * extract<7:0>(v7191))
  t436 = (0x28 * extract<7:0>(v7191))
  t437 = (0x29 * extract<7:0>(v7191))
  t438 = (0x2a * extract<7:0>(v7191))
  t439 = (0x2b * extract<7:0>(v7191))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cfb22a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413eb75f: mov rbp, rsp
    rbp = v2770;

    // 0x1413eb76e: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1413eb77d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1413eb785: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1413eb7c4: mov rax, rsi
    rax = v2867;

    // 0x1413eb7d5: sub rdx, rcx
    rdx = t1;

    // 0x1413eb7df: add rsi, rdx
    rsi = t2;

    // 0x1413eb7e2: sub rsi, r14
    rsi = t3;

    // 0x1413eb7e5: imul rsi, rax
    rsi = v2902;

    // 0x1413eb7fb: add rdx, r8
    rdx = t4;

    // 0x1413eb7fe: sub rdx, r14
    rdx = t5;

    // 0x1413eb801: sub rdx, rsi
    rdx = t6;

    // 0x1413eb808: mov r15, rax
    r15 = v2931;

    // 0x1413eb80b: add r14, rcx
    r14 = t7;

    // 0x1413eb80e: add r14, rsi
    r14 = t8;

    // 0x1413eb811: add r14, rdx
    r14 = v2971;

    // 0x1413eb823: mov rax, r9
    rax = v2809;

    // 0x1413eb829: mov r8, rdx
    r8 = v3006;

    // 0x1413eb836: mov rdi, r10
    rdi = v2792;

    // 0x1413eb840: mov rcx, rdi
    rcx = v3021;

    // 0x1413eb847: mov rdx, rdi
    rdx = v3021;

    // 0x1413eb85e: mov r9, r10
    r9 = v2792;

    // 0x1413eb868: mov rcx, r9
    rcx = v3068;

    // 0x1413eb86f: mov r11, r9
    r11 = v3068;

    // 0x1413eb8b2: mov rsi, r10
    rsi = v2792;

    // 0x1413eb8bc: mov rcx, rsi
    rcx = v3181;

    // 0x1413eb8c3: mov rdi, rsi
    rdi = v3181;

    // 0x1413eb902: mov rsi, r10
    rsi = v2792;

    // 0x1413eb90c: mov rcx, rsi
    rcx = v3290;

    // 0x1413eb913: mov rdi, rsi
    rdi = v3290;

    // 0x1413eb944: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1413eb956: mov rdi, r10
    rdi = v3377;

    // 0x1413eb959: xor rdi, rsi
    rdi = t9;

    // 0x1413eb95c: imul rdi, rsi
    rdi = t10;

    // 0x1413eb960: mov rcx, rdi
    rcx = v3390;

    // 0x1413eb963: shr rcx, 0x3c
    rcx = t11;

    // 0x1413eb967: mov rdx, rdi
    rdx = v3390;

    // 0x1413eb96a: shr rdx, 0x20
    rdx = t12;

    // 0x1413eb96e: shr rdx, cl
    rdx = t13;

    // 0x1413eb97b: mov r11, r10
    r11 = v3377;

    // 0x1413eb97e: xor r11, r9
    r11 = t14;

    // 0x1413eb981: imul r11, r9
    r11 = t15;

    // 0x1413eb985: mov rcx, r11
    rcx = v3430;

    // 0x1413eb988: shr rcx, 0x3c
    rcx = t16;

    // 0x1413eb98c: mov rbx, r11
    rbx = v3430;

    // 0x1413eb98f: shr rbx, 0x20
    rbx = t17;

    // 0x1413eb993: shr rbx, cl
    rbx = t18;

    // 0x1413eb996: xor rdx, rdi
    rdx = t19;

    // 0x1413eb999: imul rdx, rsi
    rdx = t20;

    // 0x1413eb99d: xor rbx, r11
    rbx = t21;

    // 0x1413eb9a0: imul rbx, r9
    rbx = t22;

    // 0x1413eb9a4: xor rdx, rbx
    rdx = t23;

    // 0x1413eb9b1: xor rsi, rdx
    rsi = t24;

    // 0x1413eb9be: mov rdi, r10
    rdi = v3377;

    // 0x1413eb9c1: xor rdi, rdx
    rdi = t25;

    // 0x1413eb9c4: imul rdi, rdx
    rdi = t26;

    // 0x1413eb9c8: mov rcx, rdi
    rcx = v3508;

    // 0x1413eb9cb: shr rcx, 0x3c
    rcx = t27;

    // 0x1413eb9cf: mov r9, rdi
    r9 = v3508;

    // 0x1413eb9d2: shr r9, 0x20
    r9 = t28;

    // 0x1413eb9d6: shr r9, cl
    r9 = t29;

    // 0x1413eb9d9: xor r9, rdi
    r9 = t30;

    // 0x1413eb9dc: imul r9, rdx
    r9 = t31;

    // 0x1413eb9e0: xor r9, rbx
    r9 = t32;

    // 0x1413eb9e3: mov r11, rbx
    r11 = v3477;

    // 0x1413eb9f7: xor rcx, r9
    rcx = t33;

    // 0x1413eba07: or rcx, rsi
    rcx = t34;

    // 0x1413eba0a: sete bl
    rbx = t35;

    // 0x1413eba17: mov rdi, r10
    rdi = v3377;

    // 0x1413eba1a: xor rdi, rsi
    rdi = t36;

    // 0x1413eba1d: imul rdi, rsi
    rdi = t37;

    // 0x1413eba21: mov rcx, rdi
    rcx = v3628;

    // 0x1413eba24: shr rcx, 0x3c
    rcx = t38;

    // 0x1413eba28: mov r9, rdi
    r9 = v3628;

    // 0x1413eba2b: shr r9, 0x20
    r9 = t39;

    // 0x1413eba2f: shr r9, cl
    r9 = t40;

    // 0x1413eba32: xor r9, rdi
    r9 = t41;

    // 0x1413eba35: imul r9, rsi
    r9 = t42;

    // 0x1413eba39: and bl, r8b
    rbx = t43;

    // 0x1413eba3c: xor r9, r11
    r9 = t44;

    // 0x1413eba52: sete r13b
    r13 = t45;

    // 0x1413eba56: movzx ecx, bl
    rcx = t46;

    // 0x1413eba59: and r13d, ecx
    r13 = t47;

    // 0x1413eba6a: mov rdi, r10
    rdi = v3377;

    // 0x1413eba6d: xor rdi, r9
    rdi = t48;

    // 0x1413eba70: imul rdi, r9
    rdi = t49;

    // 0x1413eba74: mov rcx, rdi
    rcx = v3730;

    // 0x1413eba77: shr rcx, 0x3c
    rcx = t50;

    // 0x1413eba7b: mov rsi, rdi
    rsi = v3730;

    // 0x1413eba7e: shr rsi, 0x20
    rsi = t51;

    // 0x1413eba82: shr rsi, cl
    rsi = t52;

    // 0x1413eba85: xor rsi, rdi
    rsi = t53;

    // 0x1413eba92: mov rbx, r10
    rbx = v3377;

    // 0x1413eba95: xor rbx, r11
    rbx = t54;

    // 0x1413eba98: imul rbx, r11
    rbx = t55;

    // 0x1413eba9c: mov rcx, rbx
    rcx = v3777;

    // 0x1413eba9f: shr rcx, 0x3c
    rcx = t56;

    // 0x1413ebaa3: mov r8, r12
    r8 = v2673;

    // 0x1413ebaa6: mov r12, rbx
    r12 = v3777;

    // 0x1413ebaa9: shr r12, 0x20
    r12 = t57;

    // 0x1413ebaad: shr r12, cl
    r12 = t58;

    // 0x1413ebab0: imul rsi, r9
    rsi = t59;

    // 0x1413ebab4: xor r12, rbx
    r12 = t60;

    // 0x1413ebab7: imul r12, r11
    r12 = t61;

    // 0x1413ebabb: xor rsi, r12
    rsi = t62;

    // 0x1413ebac8: mov r11, r10
    r11 = v3377;

    // 0x1413ebacb: xor r11, r9
    r11 = t63;

    // 0x1413ebace: imul r11, r9
    r11 = t64;

    // 0x1413ebad2: mov rcx, r11
    rcx = v3841;

    // 0x1413ebad5: shr rcx, 0x3c
    rcx = t65;

    // 0x1413ebad9: mov rbx, r11
    rbx = v3841;

    // 0x1413ebadc: shr rbx, 0x20
    rbx = t66;

    // 0x1413ebae0: shr rbx, cl
    rbx = t67;

    // 0x1413ebaed: xor rcx, rsi
    rcx = t68;

    // 0x1413ebaf0: xor rbx, r11
    rbx = t69;

    // 0x1413ebaf3: imul rbx, r9
    rbx = t70;

    // 0x1413ebaf7: xor rbx, r12
    rbx = t71;

    // 0x1413ebb04: xor rsi, rbx
    rsi = t72;

    // 0x1413ebb09: mov rax, r15
    rax = v2961;

    // 0x1413ebb12: or rsi, rcx
    rsi = t73;

    // 0x1413ebb15: sete sil
    rsi = t74;

    // 0x1413ebb23: mov r11, r10
    r11 = v3377;

    // 0x1413ebb26: xor r11, r9
    r11 = t75;

    // 0x1413ebb29: imul r11, r9
    r11 = t76;

    // 0x1413ebb2d: mov rcx, r11
    rcx = v3948;

    // 0x1413ebb30: shr rcx, 0x3c
    rcx = t77;

    // 0x1413ebb34: mov r15, r11
    r15 = v3948;

    // 0x1413ebb37: shr r15, 0x20
    r15 = t78;

    // 0x1413ebb3b: shr r15, cl
    r15 = t79;

    // 0x1413ebb3e: xor r15, r11
    r15 = t80;

    // 0x1413ebb41: imul r15, r9
    r15 = t81;

    // 0x1413ebb45: and sil, al
    rsi = t82;

    // 0x1413ebb48: xor r15, r12
    r15 = t83;

    // 0x1413ebb5d: sete dil
    rdi = t84;

    // 0x1413ebb6b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3146;

    // 0x1413ebb79: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3266;

    // 0x1413ebb83: or r13, rdi
    r13 = v3701;

    // 0x1413ebb8d: or rsi, qword ptr [rbp - 0x60]
    rsi = v4047;

    // 0x1413ebb98: or rsi, rax
    rsi = v4072;

    // 0x1413ebb9b: or rsi, r13
    rsi = t85;

    // 0x1413ebba8: or rsi, rax
    rsi = t86;

    // 0x1413ebbb5: imul rcx, rsi
    rcx = t87;

    // 0x1413ebbc3: add rdx, rcx
    rdx = t88;

    // 0x1413ebbc6: mov r15, rdx
    r15 = v4134;

    // 0x1413ebbd3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3004;

    // 0x1413ebbda: mov r13, r8
    r13 = v3790;

    // 0x1413ebbdd: mov rdx, qword ptr [r8 + 0xa8]
    rdx = v2315;

    // 0x1413ebbfe: mov rsi, rcx
    rsi = v4179;

    // 0x1413ebc01: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4187;

    // 0x1413ebc13: mov r8, rdi
    r8 = v4146;

    // 0x1413ebc29: imul r11, qword ptr [rbp - 8]
    r11 = v4222;

    // 0x1413ebc42: add rbx, rcx
    rbx = v4270;

    // 0x1413ebc45: mov rdi, qword ptr [r13 + 0xf0]
    rdi = v2406;

    // 0x1413ebc4c: mov rsi, rdi
    rsi = v4286;

    // 0x1413ebc5d: mov rax, rsi
    rax = v4290;

    // 0x1413ebc63: mov rcx, rax
    rcx = v4301;

    // 0x1413ebc81: mov rax, rdi
    rax = v4286;

    // 0x1413ebcb9: add rax, rcx
    rax = v4306;

    // 0x1413ebcc9: lea rcx, [rax + r15]
    rcx = v4414;

    // 0x1413ebcd0: add r15, r15
    r15 = v4418;

    // 0x1413ebcd3: mov r11, rcx
    r11 = v4416;

    // 0x1413ebcd6: sub rcx, r15
    rcx = v4416;

    // 0x1413ebcdc: mov r15, rax
    r15 = v4398;

    // 0x1413ebce6: mov rdx, rax
    rdx = v4398;

    // 0x1413ebd0b: mov rax, r13
    rax = v4155;

    // 0x1413ebd15: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x1413ebd1d: mov r13, qword ptr [r13 + 8]
    r13 = v2048;

    // 0x1413ebd21: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x1413ebd29: mov r11, qword ptr [rax + 0xc0]
    r11 = v2390;

    // 0x1413ebd30: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x1413ebd3e: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x1413ebd4c: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x1413ebd87: mov rcx, r15
    rcx = v4652;

    // 0x1413ebda7: mov rsi, qword ptr [rbp - 8]
    rsi = v3008;

    // 0x1413ebdab: imul rdx, rsi
    rdx = v4690;

    // 0x1413ebdca: mov r15, r8
    r15 = v4202;

    // 0x1413ebdf1: mov rax, rsi
    rax = v4708;

    // 0x1413ebdf4: or rax, qword ptr [rbp - 0x60]
    rax = v4785;

    // 0x1413ebdf8: imul rax, rcx
    rax = v4777;

    // 0x1413ebe0c: mov r8, r14
    r8 = v4619;

    // 0x1413ebe0f: xor r8, rdx
    r8 = v4814;

    // 0x1413ebe16: mov rcx, r8
    rcx = v4825;

    // 0x1413ebe1d: mov rsi, r8
    rsi = v4825;

    // 0x1413ebe34: mov r9, r14
    r9 = v4619;

    // 0x1413ebe37: xor r9, r8
    r9 = v4861;

    // 0x1413ebe3e: mov rcx, r9
    rcx = v4872;

    // 0x1413ebe45: mov rax, r9
    rax = v4872;

    // 0x1413ebe64: mov r8, r14
    r8 = v4619;

    // 0x1413ebe67: xor r8, rdx
    r8 = v4916;

    // 0x1413ebe6e: mov rcx, r8
    rcx = v4927;

    // 0x1413ebe75: mov r9, r8
    r9 = v4927;

    // 0x1413ebe93: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t89;

    // 0x1413ebe9b: mov r11, rcx
    r11 = v4976;

    // 0x1413ebee2: mov rax, r14
    rax = v4619;

    // 0x1413ebee5: mov rdx, r14
    rdx = v4619;

    // 0x1413ebeec: xor rax, r9
    rax = v5057;

    // 0x1413ebef3: mov rcx, rax
    rcx = v5081;

    // 0x1413ebefa: mov r14, rax
    r14 = v5081;

    // 0x1413ebf47: xor rdx, rax
    rdx = v5179;

    // 0x1413ebf4e: mov rcx, rdx
    rcx = v5188;

    // 0x1413ebf55: mov r9, rdx
    r9 = v5188;

    // 0x1413ebf90: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3248;

    // 0x1413ebf9f: mov rax, qword ptr [rbp - 0x10]
    rax = v2867;

    // 0x1413ebfaf: sub rsi, rdi
    rsi = v5311;

    // 0x1413ebfb2: imul rsi, rbx
    rsi = v5313;

    // 0x1413ebfc4: mov r11, rcx
    r11 = v5336;

    // 0x1413ebfd1: mov r8, qword ptr [rbp - 0x40]
    r8 = v2792;

    // 0x1413ebfdc: mov rcx, r8
    rcx = v5356;

    // 0x1413ebfe3: mov r9, r8
    r9 = v5356;

    // 0x1413ebffc: add rsi, rdi
    rsi = v5321;

    // 0x1413ebfff: mov rax, r9
    rax = v5396;

    // 0x1413ec01c: mov r8, r10
    r8 = v3377;

    // 0x1413ec01f: xor r8, rax
    r8 = t90;

    // 0x1413ec022: imul r8, rax
    r8 = t91;

    // 0x1413ec026: mov rcx, r8
    rcx = v5453;

    // 0x1413ec029: shr rcx, 0x3c
    rcx = t92;

    // 0x1413ec02d: mov r9, r8
    r9 = v5453;

    // 0x1413ec030: shr r9, 0x20
    r9 = t93;

    // 0x1413ec034: shr r9, cl
    r9 = t94;

    // 0x1413ec03b: mov rdi, r11
    rdi = v5343;

    // 0x1413ec042: add rdx, rsi
    rdx = v5414;

    // 0x1413ec045: xor r9, r8
    r9 = t95;

    // 0x1413ec048: imul r9, rax
    r9 = t96;

    // 0x1413ec04c: xor r9, qword ptr [rbp - 0xc0]
    r9 = t97;

    // 0x1413ec060: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4106;

    // 0x1413ec067: imul rsi, r14
    rsi = v5527;

    // 0x1413ec06b: sub r9, rdx
    r9 = t98;

    // 0x1413ec06e: sub r9, rsi
    r9 = t99;

    // 0x1413ec07b: add r8, r9
    r8 = t100;

    // 0x1413ec088: xor r10, rax
    r10 = t101;

    // 0x1413ec08b: imul r10, rax
    r10 = t102;

    // 0x1413ec08f: mov rcx, r10
    rcx = v5576;

    // 0x1413ec092: shr rcx, 0x3c
    rcx = t103;

    // 0x1413ec096: mov r9, r10
    r9 = v5576;

    // 0x1413ec099: shr r9, 0x20
    r9 = t104;

    // 0x1413ec09d: shr r9, cl
    r9 = t105;

    // 0x1413ec0a0: xor r9, r10
    r9 = t106;

    // 0x1413ec0a3: imul r9, rax
    r9 = t107;

    // 0x1413ec0a7: xor r9, r12
    r9 = t108;

    // 0x1413ec0aa: mov r10, qword ptr [rbp - 0x78]
    r10 = v3701;

    // 0x1413ec0ae: imul r8, r10
    r8 = t109;

    // 0x1413ec0b2: lea rax, [rsi + r8]
    rax = t110;

    // 0x1413ec0b6: add rax, rdx
    rax = t111;

    // 0x1413ec0b9: sub r9, rdx
    r9 = t112;

    // 0x1413ec0bc: sub r9, rsi
    r9 = t113;

    // 0x1413ec0bf: sub r9, r8
    r9 = t114;

    // 0x1413ec0cc: sub rcx, rax
    rcx = t115;

    // 0x1413ec0cf: mov r11, qword ptr [rbp - 0x80]
    r11 = v4079;

    // 0x1413ec0d7: sub r9, rcx
    r9 = v5655;

    // 0x1413ec0e4: add rdx, r9
    rdx = t116;

    // 0x1413ec0e7: add rax, qword ptr [rbp - 0x18]
    rax = t117;

    // 0x1413ec0eb: add rax, rcx
    rax = v5697;

    // 0x1413ec0f8: add rcx, rax
    rcx = t118;

    // 0x1413ec0fb: mov r8, qword ptr [rbp - 0x58]
    r8 = v4018;

    // 0x1413ec103: add rcx, rdx
    rcx = v5715;

    // 0x1413ec106: mov r12, rcx
    r12 = v5729;

    // 0x1413ec117: imul rcx, r13
    rcx = t119;

    // 0x1413ec11b: mov eax, dword ptr [rbp - 0x88]
    rax = t120;

    // 0x1413ec121: sub rcx, rax
    rcx = t121;

    // 0x1413ec124: mov r15, qword ptr [rbp - 0x68]
    r15 = v5269;

    // 0x1413ec12c: add rcx, rax
    rcx = v5757;

    // 0x1413ec12f: mov r9, rdi
    r9 = v5486;

    // 0x1413ec132: or r9, rbx
    r9 = v5304;

    // 0x1413ec13c: sub r13, rcx
    r13 = t122;

    // 0x1413ec13f: mov rdx, r9
    rdx = v5783;

    // 0x1413ec146: imul rdx, r13
    rdx = v5801;

    // 0x1413ec158: sub rax, rcx
    rax = t123;

    // 0x1413ec15b: sub rax, rdx
    rax = t124;

    // 0x1413ec168: add rsi, rax
    rsi = t125;

    // 0x1413ec16b: sub r13, rdx
    r13 = t126;

    // 0x1413ec16e: add rdx, rcx
    rdx = t127;

    // 0x1413ec171: or r10, r14
    r10 = t128;

    // 0x1413ec178: imul rsi, r10
    rsi = t129;

    // 0x1413ec17c: sub r13, rsi
    r13 = t130;

    // 0x1413ec17f: add rdx, rsi
    rdx = t131;

    // 0x1413ec182: or r8, r11
    r8 = v5673;

    // 0x1413ec189: mov r10, r11
    r10 = v5673;

    // 0x1413ec190: add rdx, r13
    rdx = v5907;

    // 0x1413ec193: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4155;

    // 0x1413ec1ab: mov r8, qword ptr [rbp - 0x70]
    r8 = v4619;

    // 0x1413ec1b2: add rax, rax
    rax = v5975;

    // 0x1413ec1bf: lea rcx, [r8 + rdx]
    rcx = v5990;

    // 0x1413ec1c3: mov rsi, rcx
    rsi = v5992;

    // 0x1413ec1c6: sub rcx, rax
    rcx = v5992;

    // 0x1413ec1d6: mov rax, r8
    rax = v5973;

    // 0x1413ec20d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4563;

    // 0x1413ec211: imul rcx, rdx
    rcx = t132;

    // 0x1413ec215: sub rdx, rax
    rdx = t133;

    // 0x1413ec218: mov rsi, rdx
    rsi = v6105;

    // 0x1413ec21f: sub rcx, rax
    rcx = t134;

    // 0x1413ec222: add rax, rsi
    rax = v6090;

    // 0x1413ec225: sub rcx, rsi
    rcx = v6119;

    // 0x1413ec228: sub rdx, rsi
    rdx = v6105;

    // 0x1413ec22b: imul rcx, r9
    rcx = v6135;

    // 0x1413ec22f: add rax, rcx
    rax = t135;

    // 0x1413ec232: sub rdx, rcx
    rdx = t136;

    // 0x1413ec24d: add rcx, r8
    rcx = v6177;

    // 0x1413ec250: imul rcx, rbx
    rcx = v6179;

    // 0x1413ec271: sub r8, rcx
    r8 = v6202;

    // 0x1413ec281: mov rdi, r14
    rdi = v5535;

    // 0x1413ec284: imul r13, r14
    r13 = v6245;

    // 0x1413ec288: or rdi, r10
    rdi = v6253;

    // 0x1413ec28b: mov r14, qword ptr [rbp - 0x130]
    r14 = v4054;

    // 0x1413ec292: mov r15, r14
    r15 = v6266;

    // 0x1413ec295: or r15, rdi
    r15 = t137;

    // 0x1413ec298: imul rdx, r15
    rdx = t138;

    // 0x1413ec29c: add rdx, rax
    rdx = t139;

    // 0x1413ec2a3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3146;

    // 0x1413ec2ba: mov rax, qword ptr [rbp - 0x50]
    rax = v3004;

    // 0x1413ec2c6: mov rax, qword ptr [rbp - 0x60]
    rax = v2837;

    // 0x1413ec2cd: mov r9, qword ptr [rbp - 0x98]
    r9 = v3266;

    // 0x1413ec2e1: or rsi, qword ptr [rbp - 0x10]
    rsi = v5877;

    // 0x1413ec2e5: mov rax, qword ptr [rbp - 0xa8]
    rax = v2794;

    // 0x1413ec2ec: imul rsi, rax
    rsi = t140;

    // 0x1413ec2fa: mov r12, rsi
    r12 = v6367;

    // 0x1413ec2fd: imul r12, r9
    r12 = t141;

    // 0x1413ec301: add r12, qword ptr [rbp - 0xd8]
    r12 = t142;

    // 0x1413ec30c: imul rcx, rax
    rcx = t143;

    // 0x1413ec310: add rcx, qword ptr [rbp - 0x70]
    rcx = v6389;

    // 0x1413ec31e: imul rsi, rbx
    rsi = t144;

    // 0x1413ec322: imul rax, r9
    rax = t145;

    // 0x1413ec326: add rcx, rsi
    rcx = t146;

    // 0x1413ec329: add rax, rsi
    rax = t147;

    // 0x1413ec330: add r12, rcx
    r12 = v6379;

    // 0x1413ec333: sub rax, rcx
    rax = v6419;

    // 0x1413ec33b: add rax, r12
    rax = v6431;

    // 0x1413ec34f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4578;

    // 0x1413ec356: imul rax, rcx
    rax = t148;

    // 0x1413ec367: add rax, rsi
    rax = t149;

    // 0x1413ec36a: add rsi, rcx
    rsi = t150;

    // 0x1413ec36d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5304;

    // 0x1413ec377: mov rbx, qword ptr [rbp - 8]
    rbx = v5343;

    // 0x1413ec37b: or rdi, rbx
    rdi = v6506;

    // 0x1413ec37e: or rdi, r14
    rdi = t151;

    // 0x1413ec381: mov r14, qword ptr [rbp - 0x68]
    r14 = v5269;

    // 0x1413ec389: sub rsi, rax
    rsi = v6496;

    // 0x1413ec38c: add rax, rdx
    rax = v6313;

    // 0x1413ec39c: imul rsi, rdi
    rsi = t152;

    // 0x1413ec3a0: add rdx, rsi
    rdx = t153;

    // 0x1413ec3aa: mov r9, r11
    r9 = v5947;

    // 0x1413ec3ad: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4993;

    // 0x1413ec3b4: mov rax, qword ptr [rbp - 0x18]
    rax = v4548;

    // 0x1413ec3c9: imul rdx, rcx
    rdx = v6594;

    // 0x1413ec3d0: mov rax, qword ptr [rbp - 0x48]
    rax = v5396;

    // 0x1413ec3e4: mov rax, rbx
    rax = v6513;

    // 0x1413ec3eb: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4286;

    // 0x1413ec412: add rbx, rcx
    rbx = v6640;

    // 0x1413ec415: mov rax, r12
    rax = v6654;

    // 0x1413ec418: sub rax, rcx
    rax = v6666;

    // 0x1413ec41b: add rax, qword ptr [rbp - 0x100]
    rax = v4652;

    // 0x1413ec422: imul rax, qword ptr [rbp - 0x10]
    rax = t154;

    // 0x1413ec427: add rbx, rax
    rbx = v6684;

    // 0x1413ec42a: sub r12, rax
    r12 = t155;

    // 0x1413ec432: add r12, rbx
    r12 = v6688;

    // 0x1413ec43c: mov rax, qword ptr [rbp - 0x128]
    rax = v4374;

    // 0x1413ec44a: mov r12, r9
    r12 = v6584;

    // 0x1413ec44d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5252;

    // 0x1413ec45b: mov rax, qword ptr [rbp - 0xe8]
    rax = v5150;

    // 0x1413ec462: or rax, rdi
    rax = t156;

    // 0x1413ec465: or rax, rcx
    rax = t157;

    // 0x1413ec468: mov rcx, rax
    rcx = v6760;

    // 0x1413ec475: imul rax, rcx
    rax = t158;

    // 0x1413ec483: add rcx, rax
    rcx = t159;

    // 0x1413ec486: imul rcx, qword ptr [rbp - 0x108]
    rcx = t160;

    // 0x1413ec49f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4604;

    // 0x1413ec4a6: imul rax, rdi
    rax = t161;

    // 0x1413ec4aa: mov r9, qword ptr [rbp - 0x30]
    r9 = v5783;

    // 0x1413ec4ae: imul r9, rdi
    r9 = v6802;

    // 0x1413ec4bc: imul rcx, r9
    rcx = t162;

    // 0x1413ec4c0: add rcx, rax
    rcx = t163;

    // 0x1413ec4cd: imul rax, rdi
    rax = t164;

    // 0x1413ec4db: imul rbx, r9
    rbx = t165;

    // 0x1413ec4df: add rbx, rax
    rbx = t166;

    // 0x1413ec4e2: imul rbx, r15
    rbx = t167;

    // 0x1413ec4e6: add rbx, rcx
    rbx = t168;

    // 0x1413ec4f1: add r11, rsi
    r11 = v6606;

    // 0x1413ec504: add rdx, rsi
    rdx = v6889;

    // 0x1413ec514: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4079;

    // 0x1413ec51c: add rcx, rax
    rcx = v6907;

    // 0x1413ec57f: imul rcx, qword ptr [rbp - 0x78]
    rcx = t169;

    // 0x1413ec584: sub r8, rcx
    r8 = t170;

    // 0x1413ec591: add rdx, r8
    rdx = t171;

    // 0x1413ec598: sub r8, rdx
    r8 = v7015;

    // 0x1413ec5a5: add rsi, r8
    rsi = t172;

    // 0x1413ec5ad: add rax, qword ptr [rbp - 0x118]
    rax = v4576;

    // 0x1413ec5b8: add rax, qword ptr [rbp - 0x20]
    rax = v7067;

    // 0x1413ec5bf: add rax, rcx
    rax = t173;

    // 0x1413ec5c2: add rax, rdx
    rax = v7091;

    // 0x1413ec5c5: add rax, rsi
    rax = v7099;

    // 0x1413ec5d2: add rcx, rax
    rcx = t174;

    // 0x1413ec5d5: add rcx, qword ptr [rbp - 0x40]
    rcx = t175;

    // 0x1413ec5e0: pop rbp
    rbp = v2057;

    // 0x140433494: mov rsp, r12
    rsp = v6740;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5939;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6281;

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
    rsi = v6451;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6565;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6708;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6727;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6785;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6852;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404334a4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee77 = t183;
    *(uint8_t*)0x7fff001fee76 = t184;
    *(uint8_t*)0x7fff001fee75 = t185;
    *(uint8_t*)0x7fff001fee74 = t186;
    *(uint8_t*)0x7fff001fee73 = t187;
    *(uint8_t*)0x7fff001fee72 = t188;
    *(uint8_t*)0x7fff001fee71 = t189;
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
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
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
    *(uint8_t*)0x7fff001feecf = t197;
    *(uint8_t*)0x7fff001feece = t198;
    *(uint8_t*)0x7fff001feecd = t199;
    *(uint8_t*)0x7fff001feecc = t200;
    *(uint8_t*)0x7fff001feecb = t201;
    *(uint8_t*)0x7fff001feeca = t202;
    *(uint8_t*)0x7fff001feec9 = t203;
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
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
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
    *(uint8_t*)0x7fff001fef2f = t211;
    *(uint8_t*)0x7fff001fef2e = t212;
    *(uint8_t*)0x7fff001fef2d = t213;
    *(uint8_t*)0x7fff001fef2c = t214;
    *(uint8_t*)0x7fff001fef2b = t215;
    *(uint8_t*)0x7fff001fef2a = t216;
    *(uint8_t*)0x7fff001fef29 = t217;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t218;
    *(uint8_t*)0x7fff001fef3e = t219;
    *(uint8_t*)0x7fff001fef3d = t220;
    *(uint8_t*)0x7fff001fef3c = t221;
    *(uint8_t*)0x7fff001fef3b = t222;
    *(uint8_t*)0x7fff001fef3a = t223;
    *(uint8_t*)0x7fff001fef39 = t224;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t225;
    *(uint8_t*)0x7fff001fef46 = t226;
    *(uint8_t*)0x7fff001fef45 = t227;
    *(uint8_t*)0x7fff001fef44 = t228;
    *(uint8_t*)0x7fff001fef43 = t229;
    *(uint8_t*)0x7fff001fef42 = t230;
    *(uint8_t*)0x7fff001fef41 = t231;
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
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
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
    *(uint8_t*)0x7fff001fef97 = t239;
    *(uint8_t*)0x7fff001fef96 = t240;
    *(uint8_t*)0x7fff001fef95 = t241;
    *(uint8_t*)0x7fff001fef94 = t242;
    *(uint8_t*)0x7fff001fef93 = t243;
    *(uint8_t*)0x7fff001fef92 = t244;
    *(uint8_t*)0x7fff001fef91 = t245;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t246;
    *(uint8_t*)0x7fff001fef9e = t247;
    *(uint8_t*)0x7fff001fef9d = t248;
    *(uint8_t*)0x7fff001fef9c = t249;
    *(uint8_t*)0x7fff001fef9b = t250;
    *(uint8_t*)0x7fff001fef9a = t251;
    *(uint8_t*)0x7fff001fef99 = t252;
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
    *(uint8_t*)0x7fff001fefb7 = t253;
    *(uint8_t*)0x7fff001fefb6 = t254;
    *(uint8_t*)0x7fff001fefb5 = t255;
    *(uint8_t*)0x7fff001fefb4 = t256;
    *(uint8_t*)0x7fff001fefb3 = t257;
    *(uint8_t*)0x7fff001fefb2 = t258;
    *(uint8_t*)0x7fff001fefb1 = t259;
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

    // 0x1404224ae: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cfb23b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cfb24c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413eb75e: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413eb776: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t260;
    *(uint8_t*)0x7fff001fed8e = t261;
    *(uint8_t*)0x7fff001fed8d = t262;
    *(uint8_t*)0x7fff001fed8c = t263;
    *(uint8_t*)0x7fff001fed8b = t264;
    *(uint8_t*)0x7fff001fed8a = t265;
    *(uint8_t*)0x7fff001fed89 = t266;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x1413eb7a6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5bd0f538f52a745b;

    // 0x1413eb7ad: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2837;

    // 0x1413eb7bd: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5bd0f538f52a745c;

    // 0x1413eb7c7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x1413eb7f5: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xda92b53758360bb4;

    // 0x1413eb820: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3081068f64ddde2;

    // 0x1413eb896: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3128;

    // 0x1413eb89d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3146;

    // 0x1413eb8ae: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1413eb8d7: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3108;

    // 0x1413eb8ea: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3248;

    // 0x1413eb8f1: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3266;

    // 0x1413eb936: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3346;

    // 0x1413eb93d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3364;

    // 0x1413eb9e6: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t267;
    *(uint8_t*)0x7fff001fed76 = t268;
    *(uint8_t*)0x7fff001fed75 = t269;
    *(uint8_t*)0x7fff001fed74 = t270;
    *(uint8_t*)0x7fff001fed73 = t271;
    *(uint8_t*)0x7fff001fed72 = t272;
    *(uint8_t*)0x7fff001fed71 = t273;
    *(uint64_t*)0x7fff001fed70 = v3477;

    // 0x1413eb9fc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xa4;
    *(uint8_t*)0x7fff001fede6 = 0x70;
    *(uint8_t*)0x7fff001fede5 = 0x54;
    *(uint8_t*)0x7fff001fede4 = 0x64;
    *(uint8_t*)0x7fff001fede3 = 0xf6;
    *(uint8_t*)0x7fff001fede2 = 0x55;
    *(uint8_t*)0x7fff001fede1 = 0x1;
    *(uint64_t*)0x7fff001fede0 = v3004;

    // 0x1413eba00: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3008;

    // 0x1413eba49: cmp r9, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x1413eba56: movzx ecx, bl
    *(bytes<0>*)<sym> = t275;
    *(bytes<0>*)<sym> = t276;

    // 0x1413eba59: and r13d, ecx
    *(bytes<0>*)<sym> = t277;

    // 0x1413eba5c: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t278;
    *(uint8_t*)0x7fff001fedbe = t279;
    *(uint8_t*)0x7fff001fedbd = t280;
    *(uint8_t*)0x7fff001fedbc = t281;
    *(uint8_t*)0x7fff001fedbb = t282;
    *(uint8_t*)0x7fff001fedba = t283;
    *(uint8_t*)0x7fff001fedb9 = t284;
    *(uint64_t*)0x7fff001fedb8 = v3701;

    // 0x1413ebb0c: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2961;

    // 0x1413ebb55: cmp r15, rcx
    *(bytes<0>*)<sym> = t285;

    // 0x1413ebb67: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4018;

    // 0x1413ebb86: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t286;
    *(uint8_t*)0x7fff001fed06 = t287;
    *(uint8_t*)0x7fff001fed05 = t288;
    *(uint8_t*)0x7fff001fed04 = t289;
    *(uint8_t*)0x7fff001fed03 = t282;
    *(uint8_t*)0x7fff001fed02 = t283;
    *(uint8_t*)0x7fff001fed01 = t284;
    *(uint64_t*)0x7fff001fed00 = v4054;

    // 0x1413ebb94: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4079;

    // 0x1413ebba1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4106;

    // 0x1413ebc7a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4286;

    // 0x1413ebca5: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4374;

    // 0x1413ebcfe: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ebd08: cmp r11, rdx
    *(bytes<0>*)<sym> = v4475;

    // 0x1413ebd0e: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v4155;

    // 0x1413ebd19: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x6b;
    *(uint8_t*)0x7fff001fee1e = 0x13;
    *(uint8_t*)0x7fff001fee1d = 0x8f;
    *(uint8_t*)0x7fff001fee1c = 0x7f;
    *(uint8_t*)0x7fff001fee1b = 0x59;
    *(uint8_t*)0x7fff001fee1a = 0x33;
    *(uint8_t*)0x7fff001fee19 = 0xfb;
    *(uint64_t*)0x7fff001fee18 = v4548;

    // 0x1413ebd25: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t290;
    *(uint8_t*)0x7fff001fee16 = t291;
    *(uint8_t*)0x7fff001fee15 = t292;
    *(uint8_t*)0x7fff001fee14 = t293;
    *(uint8_t*)0x7fff001fee13 = t294;
    *(uint8_t*)0x7fff001fee12 = t295;
    *(uint8_t*)0x7fff001fee11 = t296;
    *(uint64_t*)0x7fff001fee10 = v4563;

    // 0x1413ebd37: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t297;
    *(uint8_t*)0x7fff001fedae = t298;
    *(uint8_t*)0x7fff001fedad = t299;
    *(uint8_t*)0x7fff001fedac = t300;
    *(uint8_t*)0x7fff001fedab = t301;
    *(uint8_t*)0x7fff001fedaa = t302;
    *(uint8_t*)0x7fff001feda9 = t303;
    *(uint64_t*)0x7fff001feda8 = v4578;

    // 0x1413ebd45: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t304;
    *(uint8_t*)0x7fff001fed2e = t305;
    *(uint8_t*)0x7fff001fed2d = t306;
    *(uint8_t*)0x7fff001fed2c = t307;
    *(uint8_t*)0x7fff001fed2b = t308;
    *(uint8_t*)0x7fff001fed2a = t309;
    *(uint8_t*)0x7fff001fed29 = t310;
    *(uint64_t*)0x7fff001fed28 = v4591;

    // 0x1413ebd53: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t311;
    *(uint8_t*)0x7fff001fed26 = t312;
    *(uint8_t*)0x7fff001fed25 = t313;
    *(uint8_t*)0x7fff001fed24 = t314;
    *(uint8_t*)0x7fff001fed23 = t315;
    *(uint8_t*)0x7fff001fed22 = t316;
    *(uint8_t*)0x7fff001fed21 = t317;
    *(uint64_t*)0x7fff001fed20 = v4604;

    // 0x1413ebd7d: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0xaf;
    *(uint8_t*)0x7fff001fed36 = 0x80;
    *(uint8_t*)0x7fff001fed35 = 0x68;
    *(uint8_t*)0x7fff001fed34 = 0x9b;
    *(uint8_t*)0x7fff001fed33 = 0x3e;
    *(uint8_t*)0x7fff001fed32 = 0xaf;
    *(uint8_t*)0x7fff001fed31 = 0xcd;
    *(uint64_t*)0x7fff001fed30 = v4652;

    // 0x1413ebdbc: mov qword ptr [rdx + rbx], rcx
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v4714;

    // 0x1413ebdd0: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v4576;

    // 0x1413ebe9e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t318;
    *(uint8_t*)0x7fff001fed5e = t319;
    *(uint8_t*)0x7fff001fed5d = t320;
    *(uint8_t*)0x7fff001fed5c = t321;
    *(uint8_t*)0x7fff001fed5b = t322;
    *(uint8_t*)0x7fff001fed5a = t323;
    *(uint8_t*)0x7fff001fed59 = t324;
    *(uint64_t*)0x7fff001fed58 = v4976;

    // 0x1413ebea8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xc;
    *(uint8_t*)0x7fff001fed46 = 0x47;
    *(uint8_t*)0x7fff001fed45 = 0x3d;
    *(uint8_t*)0x7fff001fed44 = 0xed;
    *(uint8_t*)0x7fff001fed43 = 0xb8;
    *(uint8_t*)0x7fff001fed42 = 0xb2;
    *(uint8_t*)0x7fff001fed41 = 0x61;
    *(uint64_t*)0x7fff001fed40 = v4993;

    // 0x1413ebed1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5044;

    // 0x1413ebee8: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4619;

    // 0x1413ebf0e: mov byte ptr [rcx + rbx], r11b
    *(uint8_t*)0x7fff001fed80 = t325;
    *(uint8_t*)0x7fff001fed80 = t325;

    // 0x1413ebf2e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5150;

    // 0x1413ebf75: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb201015651da8318;

    // 0x1413ebf7b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5252;

    // 0x1413ebf8c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5269;

    // 0x1413ebff8: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x53;
    *(uint8_t*)0x7fff001fedee = 0xcd;
    *(uint8_t*)0x7fff001feded = 0x18;
    *(uint8_t*)0x7fff001fedec = 0xab;
    *(uint8_t*)0x7fff001fedeb = 0x79;
    *(uint8_t*)0x7fff001fedea = 0x38;
    *(uint8_t*)0x7fff001fede9 = 0x1e;
    *(uint64_t*)0x7fff001fede8 = v5396;

    // 0x1413ec03e: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5343;

    // 0x1413ec109: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t326;
    *(uint8_t*)0x7fff001fedf6 = t327;
    *(uint8_t*)0x7fff001fedf5 = t328;
    *(uint8_t*)0x7fff001fedf4 = t329;
    *(uint8_t*)0x7fff001fedf3 = t330;
    *(uint8_t*)0x7fff001fedf2 = t331;
    *(uint8_t*)0x7fff001fedf1 = t332;
    *(uint64_t*)0x7fff001fedf0 = v5729;

    // 0x1413ec11b: mov eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t333;

    // 0x1413ec135: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5304;

    // 0x1413ec142: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5783;

    // 0x1413ec174: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
    *(uint64_t*)0x7fff001fee20 = v5877;

    // 0x1413ec185: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5915;

    // 0x1413ec19a: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = t341;
    *(uint8_t*)0x7fff001fee46 = t342;
    *(uint8_t*)0x7fff001fee45 = t343;
    *(uint8_t*)0x7fff001fee44 = t344;
    *(uint8_t*)0x7fff001fee43 = t345;
    *(uint8_t*)0x7fff001fee42 = t346;
    *(uint8_t*)0x7fff001fee41 = t347;
    *(uint64_t*)0x7fff001fee40 = v5737;

    // 0x1413ec19d: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t348;
    *(uint8_t*)0x7fff001fee4e = t349;
    *(uint8_t*)0x7fff001fee4d = t350;
    *(uint8_t*)0x7fff001fee4c = t351;
    *(uint8_t*)0x7fff001fee4b = t352;
    *(uint8_t*)0x7fff001fee4a = t353;
    *(uint8_t*)0x7fff001fee49 = t354;
    *(uint64_t*)0x7fff001fee48 = v5939;

    // 0x1413ec1e8: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ec1f1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ec254: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xa9;
    *(uint8_t*)0x7fff001fee0e = 0x92;
    *(uint8_t*)0x7fff001fee0d = 0x6e;
    *(uint8_t*)0x7fff001fee0c = 0xaa;
    *(uint8_t*)0x7fff001fee0b = 0x18;
    *(uint8_t*)0x7fff001fee0a = 0x4;
    *(uint8_t*)0x7fff001fee09 = 0x69;
    *(uint64_t*)0x7fff001fee08 = v6187;

    // 0x1413ec26d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6220;

    // 0x1413ec29f: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t355;
    *(uint8_t*)0x7fff001fee76 = t356;
    *(uint8_t*)0x7fff001fee75 = t357;
    *(uint8_t*)0x7fff001fee74 = t358;
    *(uint8_t*)0x7fff001fee73 = t359;
    *(uint8_t*)0x7fff001fee72 = t360;
    *(uint8_t*)0x7fff001fee71 = t361;
    *(uint64_t*)0x7fff001fee70 = v6281;

    // 0x1413ec33e: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t362;
    *(uint8_t*)0x7fff001feece = t363;
    *(uint8_t*)0x7fff001feecd = t364;
    *(uint8_t*)0x7fff001feecc = t365;
    *(uint8_t*)0x7fff001feecb = t366;
    *(uint8_t*)0x7fff001feeca = t367;
    *(uint8_t*)0x7fff001feec9 = t368;
    *(uint64_t*)0x7fff001feec8 = v6451;

    // 0x1413ec3a3: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v6565;

    // 0x1413ec435: mov qword ptr [r9 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t376;
    *(uint8_t*)0x7fff001fef36 = t377;
    *(uint8_t*)0x7fff001fef35 = t378;
    *(uint8_t*)0x7fff001fef34 = t379;
    *(uint8_t*)0x7fff001fef33 = t380;
    *(uint8_t*)0x7fff001fef32 = t381;
    *(uint8_t*)0x7fff001fef31 = t382;
    *(uint64_t*)0x7fff001fef30 = v6708;

    // 0x1413ec443: mov qword ptr [r9 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6727;

    // 0x1413ec48e: mov qword ptr [r9 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v6785;

    // 0x1413ec4e9: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
    *(uint64_t*)0x7fff001fefb0 = v6852;

    // 0x1413ec51f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x2a;
    *(uint8_t*)0x7fff001fefde = 0x6;
    *(uint8_t*)0x7fff001fefdd = 0x90;
    *(uint8_t*)0x7fff001fefdc = 0x64;
    *(uint8_t*)0x7fff001fefdb = 0xa2;
    *(uint8_t*)0x7fff001fefda = 0x3c;
    *(uint8_t*)0x7fff001fefd9 = 0x28;
    *(uint64_t*)0x7fff001fefd8 = v6921;

    // 0x1413ec531: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xf7;
    *(uint8_t*)0x7fff001fefe6 = 0x6e;
    *(uint8_t*)0x7fff001fefe5 = 0xd6;
    *(uint8_t*)0x7fff001fefe4 = 0x64;
    *(uint8_t*)0x7fff001fefe3 = 0x19;
    *(uint8_t*)0x7fff001fefe2 = 0x44;
    *(uint8_t*)0x7fff001fefe1 = 0x84;
    *(uint64_t*)0x7fff001fefe0 = v6940;

    // 0x1413ec543: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x25;
    *(uint8_t*)0x7fff001fefee = 0xd3;
    *(uint8_t*)0x7fff001fefed = 0xf1;
    *(uint8_t*)0x7fff001fefec = 0xd9;
    *(uint8_t*)0x7fff001fefeb = 0x68;
    *(uint8_t*)0x7fff001fefea = 0xb5;
    *(uint8_t*)0x7fff001fefe9 = 0x24;
    *(uint64_t*)0x7fff001fefe8 = v6953;

    // 0x1413ec559: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x65;
    *(uint8_t*)0x7fff001feff6 = 0x9;
    *(uint8_t*)0x7fff001feff5 = 0xf3;
    *(uint8_t*)0x7fff001feff4 = 0x1b;
    *(uint8_t*)0x7fff001feff3 = 0x61;
    *(uint8_t*)0x7fff001feff2 = 0x83;
    *(uint8_t*)0x7fff001feff1 = 0x3e;
    *(uint64_t*)0x7fff001feff0 = v6968;

    // 0x140433497: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x14043349c;

    // 0x1404334a4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x1404334a8;

    // 0xaf80689b3eafcd1d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t397;
    *(uint8_t*)0xaf80689b3eafcd1d = t397;

    // 0xaf80689b3eafcd1f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t398;
    *(uint8_t*)0xaf80689b3eafcd1d = t398;

    // 0xaf80689b3eafcd21: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t399;
    *(uint8_t*)0xaf80689b3eafcd1d = t399;

    // 0xaf80689b3eafcd23: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t400;
    *(uint8_t*)0xaf80689b3eafcd1d = t400;

    // 0xaf80689b3eafcd25: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t401;
    *(uint8_t*)0xaf80689b3eafcd1d = t401;

    // 0xaf80689b3eafcd27: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t402;
    *(uint8_t*)0xaf80689b3eafcd1d = t402;

    // 0xaf80689b3eafcd29: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t403;
    *(uint8_t*)0xaf80689b3eafcd1d = t403;

    // 0xaf80689b3eafcd2b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t404;
    *(uint8_t*)0xaf80689b3eafcd1d = t404;

    // 0xaf80689b3eafcd2d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t405;
    *(uint8_t*)0xaf80689b3eafcd1d = t405;

    // 0xaf80689b3eafcd2f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t406;
    *(uint8_t*)0xaf80689b3eafcd1d = t406;

    // 0xaf80689b3eafcd31: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t407;
    *(uint8_t*)0xaf80689b3eafcd1d = t407;

    // 0xaf80689b3eafcd33: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t408;
    *(uint8_t*)0xaf80689b3eafcd1d = t408;

    // 0xaf80689b3eafcd35: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t409;
    *(uint8_t*)0xaf80689b3eafcd1d = t409;

    // 0xaf80689b3eafcd37: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t410;
    *(uint8_t*)0xaf80689b3eafcd1d = t410;

    // 0xaf80689b3eafcd39: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t411;
    *(uint8_t*)0xaf80689b3eafcd1d = t411;

    // 0xaf80689b3eafcd3b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t412;
    *(uint8_t*)0xaf80689b3eafcd1d = t412;

    // 0xaf80689b3eafcd3d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t413;
    *(uint8_t*)0xaf80689b3eafcd1d = t413;

    // 0xaf80689b3eafcd3f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t414;
    *(uint8_t*)0xaf80689b3eafcd1d = t414;

    // 0xaf80689b3eafcd41: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t415;
    *(uint8_t*)0xaf80689b3eafcd1d = t415;

    // 0xaf80689b3eafcd43: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t416;
    *(uint8_t*)0xaf80689b3eafcd1d = t416;

    // 0xaf80689b3eafcd45: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t417;
    *(uint8_t*)0xaf80689b3eafcd1d = t417;

    // 0xaf80689b3eafcd47: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t418;
    *(uint8_t*)0xaf80689b3eafcd1d = t418;

    // 0xaf80689b3eafcd49: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t419;
    *(uint8_t*)0xaf80689b3eafcd1d = t419;

    // 0xaf80689b3eafcd4b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t420;
    *(uint8_t*)0xaf80689b3eafcd1d = t420;

    // 0xaf80689b3eafcd4d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t421;
    *(uint8_t*)0xaf80689b3eafcd1d = t421;

    // 0xaf80689b3eafcd4f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t422;
    *(uint8_t*)0xaf80689b3eafcd1d = t422;

    // 0xaf80689b3eafcd51: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t423;
    *(uint8_t*)0xaf80689b3eafcd1d = t423;

    // 0xaf80689b3eafcd53: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t424;
    *(uint8_t*)0xaf80689b3eafcd1d = t424;

    // 0xaf80689b3eafcd55: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t425;
    *(uint8_t*)0xaf80689b3eafcd1d = t425;

    // 0xaf80689b3eafcd57: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t426;
    *(uint8_t*)0xaf80689b3eafcd1d = t426;

    // 0xaf80689b3eafcd59: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t427;
    *(uint8_t*)0xaf80689b3eafcd1d = t427;

    // 0xaf80689b3eafcd5b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t428;
    *(uint8_t*)0xaf80689b3eafcd1d = t428;

    // 0xaf80689b3eafcd5d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t429;
    *(uint8_t*)0xaf80689b3eafcd1d = t429;

    // 0xaf80689b3eafcd5f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t430;
    *(uint8_t*)0xaf80689b3eafcd1d = t430;

    // 0xaf80689b3eafcd61: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t431;
    *(uint8_t*)0xaf80689b3eafcd1d = t431;

    // 0xaf80689b3eafcd63: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t432;
    *(uint8_t*)0xaf80689b3eafcd1d = t432;

    // 0xaf80689b3eafcd65: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t433;
    *(uint8_t*)0xaf80689b3eafcd1d = t433;

    // 0xaf80689b3eafcd67: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t434;
    *(uint8_t*)0xaf80689b3eafcd1d = t434;

    // 0xaf80689b3eafcd69: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t435;
    *(uint8_t*)0xaf80689b3eafcd1d = t435;

    // 0xaf80689b3eafcd6b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t436;
    *(uint8_t*)0xaf80689b3eafcd1d = t436;

    // 0xaf80689b3eafcd6d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t437;
    *(uint8_t*)0xaf80689b3eafcd1d = t437;

    // 0xaf80689b3eafcd6f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t438;
    *(uint8_t*)0xaf80689b3eafcd1d = t438;

    // 0xaf80689b3eafcd71: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t439;
    *(uint8_t*)0xaf80689b3eafcd1d = t439;
```
