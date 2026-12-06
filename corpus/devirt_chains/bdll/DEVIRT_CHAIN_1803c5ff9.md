# Devirtualized pseudocode — chain bdll_1803c5ff9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c5ff9` |
| seed | `0x12b35a9591a2ff86` |
| insns_emulated | `4000` |
| expected_insns | `1098` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8292ba29dc4ff4ef` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1071 |
| raw mem_writes | 6950 |
| stmts after lifting | 8021 |
| constant-only writes before fold | 7019 |
| constant-only writes after fold  | 7019 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 6365 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8292ba29dc4ff4f1
```

## CSE common sub-expressions

```
    t1 = (v3880 - v3927)
    t2 = (v3995 & v3993)
    t3 = (0x8 + v3927)
    t4 = (v4004 & v3993)
    t5 = (v4013 >> 0x22)
    t6 = zext<?>(v4030)
    t7 = (v4031 << 0x22)
    t8 = (v4046 - v2818)
    t9 = (v4065 + v4039)
   t10 = (v4073 - v3943)
   t11 = (v4081 + v3977)
   t12 = (v5615 ^ v5611)
   t13 = (v5617 * v5611)
   t14 = (v5628 >> 0x3c)
   t15 = (v5637 >> 0x20)
   t16 = (v5639 >> (zext<64>(extract<7:0>(v5630)) & 0x3f))
   t17 = (v5655 ^ v5653)
   t18 = (v5657 * v5653)
   t19 = (v5668 >> 0x3c)
   t20 = (v5677 >> 0x20)
   t21 = (v5679 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
   t22 = (v5646 ^ v5624)
   t23 = (v5686 ^ v5664)
   t24 = (v5700 * v5653)
   t25 = (v5693 * v5611)
   t26 = (v5707 ^ v5711)
   t27 = (v5722 ^ v5715)
   t28 = (v5733 ^ v5731)
   t29 = (v5735 * v5731)
   t30 = (v5746 >> 0x3c)
   t31 = (v5755 >> 0x20)
   t32 = (v5757 >> (zext<64>(extract<7:0>(v5748)) & 0x3f))
   t33 = (v5764 ^ v5742)
   t34 = (v5771 * v5731)
   t35 = (v5778 ^ v5711)
   t36 = (v5789 ^ v5782)
   t37 = (v5800 ^ v5798)
   t38 = (v5802 * v5798)
   t39 = (v5813 >> 0x3c)
   t40 = (v5822 >> 0x20)
   t41 = (v5824 >> (zext<64>(extract<7:0>(v5815)) & 0x3f))
   t42 = (v5791 | v5724)
   t43 = (v5831 ^ v5809)
   t44 = (v5845 * v5798)
   t45 = (v5852 ^ v5711)
   t46 = (v5863 ^ v5856)
   t47 = (v5865 | v5838)
   t48 = concat(0x0, ((v5933 == 1) ? 0x1 : 0x0))
   t49 = (v5950 ^ v5948)
   t50 = (v5952 * v5948)
   t51 = (v5963 >> 0x3c)
   t52 = (v5972 >> 0x20)
   t53 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
   t54 = (v5981 ^ v5959)
   t55 = (v5988 * v5948)
   t56 = (v5995 ^ v5711)
   t57 = (v6049 + v6041)
   t58 = (v6121 - v5613)
   t59 = (v6152 - v6123)
   t60 = (v6154 + v6166)
   t61 = (v6197 + v6189)
   t62 = (v6404 - v6461)
   t63 = (v6463 + v6454)
   t64 = (v6490 - v6461)
   t65 = zext<?>(v6782)
   t66 = zext<?>(v6785)
   t67 = (v6786 + v6786)
   t68 = (v6801 + v6119)
   t69 = (v6803 - v6793)
   t70 = (v6821 - v6823)
   t71 = (v6837 & v6373)
   t72 = (v6811 & v6373)
   t73 = (v6855 >> 0x22)
   t74 = (v6119 >> 0x21)
   t75 = zext<?>(v6871)
   t76 = zext<?>(v6874)
   t77 = zext<?>(v6890)
   t78 = zext<?>(v6893)
   t79 = (v6813 & v6839)
   t80 = zext<?>(v6917)
   t81 = zext<?>(v6926)
   t82 = (v6927 << 0x22)
   t83 = (v6935 | v6902)
   t84 = (v6979 & v6780)
   t85 = (v6981 + v6981)
   t86 = (v6971 + v6780)
   t87 = (v6996 - v6988)
   t88 = (v7016 - v7008)
   t89 = (v6998 & v6839)
   t90 = zext<?>(v7062)
   t91 = zext<?>(v7078)
   t92 = (v7000 & v6839)
   t93 = zext<?>(v7102)
   t94 = (v7103 << 0x22)
   t95 = (v7087 - v7111)
   t96 = (v7126 + v7119)
   t97 = (v7148 - v7111)
   t98 = (v7171 + v7163)
   t99 = zext<?>(v7203)
  t100 = zext<?>(v7206)
  t101 = zext<?>(v7214)
  t102 = (v6780 + v7223)
  t103 = (v7225 - v7215)
  t104 = (v7243 - v7245)
  t105 = (v7233 & v6839)
  t106 = zext<?>(v7266)
  t107 = (v7235 & v6839)
  t108 = concat(0x0, (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v7298)
  t110 = zext<?>(v7314)
  t111 = zext<?>(v7323)
  t112 = zext<?>(v7332)
  t113 = (v7333 << 0x22)
  t114 = (v7274 - v7350)
  t115 = (v7358 + v7341)
  t116 = (v7380 - v7387)
  t117 = (v7403 + v7395)
  t118 = (v7465 - v6942)
  t119 = concat(extract<63:8>(v7245), 0x7a)
  t120 = concat(extract<63:8>(v7245), 0x7b)
  t121 = (v7518 + v6942)
  t122 = (v7534 - v7532)
  t123 = (v7565 - v7567)
  t124 = concat(extract<63:8>(v7548), 0x1)
  t125 = (v7705 + v7567)
  t126 = (v7891 - v7884)
  t127 = (v7901 + v7893)
  t128 = (v7911 + v7917)
  t129 = (v8159 - v8157)
  t130 = (v8169 + v8157)
  t131 = (v8292 + v5999)
  t132 = extract<63:56>(v2059)
  t133 = extract<55:48>(v2059)
  t134 = extract<47:40>(v2059)
  t135 = extract<39:32>(v2059)
  t136 = extract<31:24>(v2059)
  t137 = extract<23:16>(v2059)
  t138 = extract<15:8>(v2059)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2056)
  t147 = extract<55:48>(v2056)
  t148 = extract<47:40>(v2056)
  t149 = extract<39:32>(v2056)
  t150 = extract<31:24>(v2056)
  t151 = extract<23:16>(v2056)
  t152 = extract<15:8>(v2056)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2049)
  t161 = extract<55:48>(v2049)
  t162 = extract<47:40>(v2049)
  t163 = extract<39:32>(v2049)
  t164 = extract<31:24>(v2049)
  t165 = extract<23:16>(v2049)
  t166 = extract<15:8>(v2049)
  t167 = extract<63:56>(v2055)
  t168 = extract<55:48>(v2055)
  t169 = extract<47:40>(v2055)
  t170 = extract<39:32>(v2055)
  t171 = extract<31:24>(v2055)
  t172 = extract<23:16>(v2055)
  t173 = extract<15:8>(v2055)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2051)
  t182 = extract<55:48>(v2051)
  t183 = extract<47:40>(v2051)
  t184 = extract<39:32>(v2051)
  t185 = extract<31:24>(v2051)
  t186 = extract<23:16>(v2051)
  t187 = extract<15:8>(v2051)
  t188 = extract<63:56>(v2247)
  t189 = extract<55:48>(v2247)
  t190 = extract<47:40>(v2247)
  t191 = extract<39:32>(v2247)
  t192 = extract<31:24>(v2247)
  t193 = extract<23:16>(v2247)
  t194 = extract<15:8>(v2247)
  t195 = extract<63:56>(v2058)
  t196 = extract<55:48>(v2058)
  t197 = extract<47:40>(v2058)
  t198 = extract<39:32>(v2058)
  t199 = extract<31:24>(v2058)
  t200 = extract<23:16>(v2058)
  t201 = extract<15:8>(v2058)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2891)
  t217 = extract<55:48>(v2891)
  t218 = extract<47:40>(v2891)
  t219 = extract<39:32>(v2891)
  t220 = extract<31:24>(v2891)
  t221 = extract<23:16>(v2891)
  t222 = extract<15:8>(v2891)
  t223 = extract<63:56>(v2981)
  t224 = extract<55:48>(v2981)
  t225 = extract<47:40>(v2981)
  t226 = extract<39:32>(v2981)
  t227 = extract<31:24>(v2981)
  t228 = extract<23:16>(v2981)
  t229 = extract<15:8>(v2981)
  t230 = extract<63:56>(v3011)
  t231 = extract<55:48>(v3011)
  t232 = extract<47:40>(v3011)
  t233 = extract<39:32>(v3011)
  t234 = extract<31:24>(v3011)
  t235 = extract<23:16>(v3011)
  t236 = extract<15:8>(v3011)
  t237 = extract<63:56>(v3024)
  t238 = extract<55:48>(v3024)
  t239 = extract<47:40>(v3024)
  t240 = extract<39:32>(v3024)
  t241 = extract<31:24>(v3024)
  t242 = extract<23:16>(v3024)
  t243 = extract<15:8>(v3024)
  t244 = extract<63:56>(v3037)
  t245 = extract<55:48>(v3037)
  t246 = extract<47:40>(v3037)
  t247 = extract<39:32>(v3037)
  t248 = extract<31:24>(v3037)
  t249 = extract<23:16>(v3037)
  t250 = extract<15:8>(v3037)
  t251 = extract<63:56>(v3050)
  t252 = extract<55:48>(v3050)
  t253 = extract<47:40>(v3050)
  t254 = extract<39:32>(v3050)
  t255 = extract<31:24>(v3050)
  t256 = extract<23:16>(v3050)
  t257 = extract<15:8>(v3050)
  t258 = extract<63:56>(v3063)
  t259 = extract<55:48>(v3063)
  t260 = extract<47:40>(v3063)
  t261 = extract<39:32>(v3063)
  t262 = extract<31:24>(v3063)
  t263 = extract<23:16>(v3063)
  t264 = extract<15:8>(v3063)
  t265 = extract<63:56>(v3076)
  t266 = extract<55:48>(v3076)
  t267 = extract<47:40>(v3076)
  t268 = extract<39:32>(v3076)
  t269 = extract<31:24>(v3076)
  t270 = extract<23:16>(v3076)
  t271 = extract<15:8>(v3076)
  t272 = extract<63:56>(v3102)
  t273 = extract<55:48>(v3102)
  t274 = extract<47:40>(v3102)
  t275 = extract<39:32>(v3102)
  t276 = extract<31:24>(v3102)
  t277 = extract<23:16>(v3102)
  t278 = extract<15:8>(v3102)
  t279 = extract<63:56>(v3115)
  t280 = extract<55:48>(v3115)
  t281 = extract<47:40>(v3115)
  t282 = extract<39:32>(v3115)
  t283 = extract<31:24>(v3115)
  t284 = extract<23:16>(v3115)
  t285 = extract<15:8>(v3115)
  t286 = extract<63:56>(v3141)
  t287 = extract<55:48>(v3141)
  t288 = extract<47:40>(v3141)
  t289 = extract<39:32>(v3141)
  t290 = extract<31:24>(v3141)
  t291 = extract<23:16>(v3141)
  t292 = extract<15:8>(v3141)
  t293 = extract<63:56>(v3505)
  t294 = extract<55:48>(v3505)
  t295 = extract<47:40>(v3505)
  t296 = extract<39:32>(v3505)
  t297 = extract<31:24>(v3505)
  t298 = extract<23:16>(v3505)
  t299 = extract<15:8>(v3505)
  t300 = (v4006 - v3997)
  t301 = (extract<31:0>(v4015) + zext<?>(v4024))
  t302 = extract<63:56>(v5999)
  t303 = extract<55:48>(v5999)
  t304 = extract<47:40>(v5999)
  t305 = extract<39:32>(v5999)
  t306 = extract<31:24>(v5999)
  t307 = extract<23:16>(v5999)
  t308 = extract<15:8>(v5999)
  t309 = extract<63:56>(v6264)
  t310 = extract<55:48>(v6264)
  t311 = extract<47:40>(v6264)
  t312 = extract<39:32>(v6264)
  t313 = extract<31:24>(v6264)
  t314 = extract<23:16>(v6264)
  t315 = extract<15:8>(v6264)
  t316 = extract<63:56>(v6554)
  t317 = extract<55:48>(v6554)
  t318 = extract<47:40>(v6554)
  t319 = extract<39:32>(v6554)
  t320 = extract<31:24>(v6554)
  t321 = extract<23:16>(v6554)
  t322 = extract<15:8>(v6554)
  t323 = extract<31:0>(v6780)
  t324 = (v6782 & 0xfc8e3017)
  t325 = extract<31:0>(v6864)
  t326 = (v6871 & 0x3f1b163b)
  t327 = (v6848 - v6841)
  t328 = extract<31:0>(v6857)
  t329 = (v6890 + zext<?>(v6884))
  t330 = (v6848 - v6902)
  t331 = (v6893 - (v6874 + zext<?>(v6911)))
  t332 = (v6917 + 0x3f8d8b1d)
  t333 = (0x59651b9e & extract<31:0>(v6864))
  t334 = (v7039 - v7032)
  t335 = ((0x2cb28dcf + extract<31:0>(v6857)) + zext<?>(v7072))
  t336 = (v7039 - v7087)
  t337 = (v7078 - (v7062 + zext<?>(v7096)))
  t338 = (v7203 & 0x2c5d817a)
  t339 = (v7206 + v7206)
  t340 = (extract<31:0>(v6864) & 0x1d51d83c)
  t341 = (v7274 - v7259)
  t342 = (extract<31:0>(v7296) | v7266)
  t343 = (v7259 - v7223)
  t344 = (extract<31:0>(v6857) + zext<?>(v7308))
  t345 = (v7314 - v7298)
  t346 = (v7323 + 0xea8ec1e)
  t347 = extract<63:56>(v7599)
  t348 = extract<55:48>(v7599)
  t349 = extract<47:40>(v7599)
  t350 = extract<39:32>(v7599)
  t351 = extract<31:24>(v7599)
  t352 = extract<23:16>(v7599)
  t353 = extract<15:8>(v7599)
  t354 = extract<63:56>(v7612)
  t355 = extract<55:48>(v7612)
  t356 = extract<47:40>(v7612)
  t357 = extract<39:32>(v7612)
  t358 = extract<31:24>(v7612)
  t359 = extract<23:16>(v7612)
  t360 = extract<15:8>(v7612)
  t361 = extract<63:56>(v7195)
  t362 = extract<55:48>(v7195)
  t363 = extract<47:40>(v7195)
  t364 = extract<39:32>(v7195)
  t365 = extract<31:24>(v7195)
  t366 = extract<23:16>(v7195)
  t367 = extract<15:8>(v7195)
  t368 = extract<63:56>(v7457)
  t369 = extract<55:48>(v7457)
  t370 = extract<47:40>(v7457)
  t371 = extract<39:32>(v7457)
  t372 = extract<31:24>(v7457)
  t373 = extract<23:16>(v7457)
  t374 = extract<15:8>(v7457)
  t375 = extract<63:56>(v7530)
  t376 = extract<55:48>(v7530)
  t377 = extract<47:40>(v7530)
  t378 = extract<39:32>(v7530)
  t379 = extract<31:24>(v7530)
  t380 = extract<23:16>(v7530)
  t381 = extract<15:8>(v7530)
  t382 = extract<63:56>(v7548)
  t383 = extract<55:48>(v7548)
  t384 = extract<47:40>(v7548)
  t385 = extract<39:32>(v7548)
  t386 = extract<31:24>(v7548)
  t387 = extract<23:16>(v7548)
  t388 = extract<15:8>(v7548)
  t389 = extract<63:56>(v7709)
  t390 = extract<55:48>(v7709)
  t391 = extract<47:40>(v7709)
  t392 = extract<39:32>(v7709)
  t393 = extract<31:24>(v7709)
  t394 = extract<23:16>(v7709)
  t395 = extract<15:8>(v7709)
  t396 = extract<63:56>(v7863)
  t397 = extract<55:48>(v7863)
  t398 = extract<47:40>(v7863)
  t399 = extract<39:32>(v7863)
  t400 = extract<31:24>(v7863)
  t401 = extract<23:16>(v7863)
  t402 = extract<15:8>(v7863)
  t403 = extract<63:56>(v7925)
  t404 = extract<55:48>(v7925)
  t405 = extract<47:40>(v7925)
  t406 = extract<39:32>(v7925)
  t407 = extract<31:24>(v7925)
  t408 = extract<23:16>(v7925)
  t409 = extract<15:8>(v7925)
  t410 = extract<63:56>(v8173)
  t411 = extract<55:48>(v8173)
  t412 = extract<47:40>(v8173)
  t413 = extract<39:32>(v8173)
  t414 = extract<31:24>(v8173)
  t415 = extract<23:16>(v8173)
  t416 = extract<15:8>(v8173)
  t417 = extract<63:56>(v8549)
  t418 = extract<55:48>(v8549)
  t419 = extract<47:40>(v8549)
  t420 = extract<39:32>(v8549)
  t421 = extract<31:24>(v8549)
  t422 = extract<23:16>(v8549)
  t423 = extract<15:8>(v8549)
  t424 = extract<63:56>(v8565)
  t425 = extract<55:48>(v8565)
  t426 = extract<47:40>(v8565)
  t427 = extract<39:32>(v8565)
  t428 = extract<31:24>(v8565)
  t429 = extract<23:16>(v8565)
  t430 = extract<15:8>(v8565)
  t431 = extract<63:56>(v8523)
  t432 = extract<55:48>(v8523)
  t433 = extract<47:40>(v8523)
  t434 = extract<39:32>(v8523)
  t435 = extract<31:24>(v8523)
  t436 = extract<23:16>(v8523)
  t437 = extract<15:8>(v8523)
  t438 = extract<63:56>(v8579)
  t439 = extract<55:48>(v8579)
  t440 = extract<47:40>(v8579)
  t441 = extract<39:32>(v8579)
  t442 = extract<31:24>(v8579)
  t443 = extract<23:16>(v8579)
  t444 = extract<15:8>(v8579)
  t445 = extract<63:56>(v8557)
  t446 = extract<55:48>(v8557)
  t447 = extract<47:40>(v8557)
  t448 = extract<39:32>(v8557)
  t449 = extract<31:24>(v8557)
  t450 = extract<23:16>(v8557)
  t451 = extract<15:8>(v8557)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18013a93d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18174cbad: mov rbp, rsp
    rbp = v2783;

    // 0x18174cbb7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18174cbc2: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x18174cbca: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x18174cbe9: mov rdx, rcx
    rdx = v2833;

    // 0x18174cc12: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18174cc4b: imul rdi, rdx
    rdi = v2853;

    // 0x18174cc55: mov rdi, r12
    rdi = v2673;

    // 0x18174cc58: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18174cc70: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18174cc7c: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18174cc85: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18174cc94: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x18174cca3: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x18174ccb2: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18174ccc1: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2247;

    // 0x18174ccdc: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x18174cceb: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x18174ccfa: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18174cd06: mov r12, qword ptr [r12 + 0x178]
    r12 = v2057;

    // 0x18174cd0e: mov rax, rdi
    rax = v2979;

    // 0x18174cd2d: mov rdi, qword ptr [rax + 0x198]
    rdi = v2729;

    // 0x18174cd56: mov rdi, rcx
    rdi = v2833;

    // 0x18174cd69: imul r9, rdx
    r9 = v3227;

    // 0x18174cd8e: mov rdi, rcx
    rdi = v2833;

    // 0x18174cda1: imul r9, rdx
    r9 = v3289;

    // 0x18174cdc6: mov rdi, rcx
    rdi = v2833;

    // 0x18174cdd9: imul r9, rdx
    r9 = v3351;

    // 0x18174cdfe: mov rdi, rcx
    rdi = v2833;

    // 0x18174ce11: imul r9, rdx
    r9 = v3413;

    // 0x18174ce36: mov rdi, rcx
    rdi = v2833;

    // 0x18174ce49: imul r9, rdx
    r9 = v3475;

    // 0x18174ce5d: mov rax, qword ptr [rbp - 0x20]
    rax = v2891;

    // 0x18174ce72: mov rdi, rcx
    rdi = v2833;

    // 0x18174ce85: imul r9, rdx
    r9 = v3539;

    // 0x18174ceaa: mov rdi, rcx
    rdi = v2833;

    // 0x18174cebd: imul r9, rdx
    r9 = v3601;

    // 0x18174cee2: mov rdi, rcx
    rdi = v2833;

    // 0x18174cef5: imul r9, rdx
    r9 = v3663;

    // 0x18174cf1a: mov rdi, rcx
    rdi = v2833;

    // 0x18174cf2d: imul r9, rdx
    r9 = v3733;

    // 0x18174cf52: mov rdi, rcx
    rdi = v2833;

    // 0x18174cf8f: imul r9, rdx
    r9 = v3803;

    // 0x18174cfb2: mov r9, r8
    r9 = v3880;

    // 0x18174cfc5: imul r10, rdx
    r10 = v3894;

    // 0x18174cfda: mov r13, qword ptr [rbp - 0x58]
    r13 = v3011;

    // 0x18174cfde: sub r8, r13
    r8 = t1;

    // 0x18174cfe1: imul r8, rdx
    r8 = v3929;

    // 0x18174d014: mov rdi, rcx
    rdi = v3979;

    // 0x18174d025: mov r11, r13
    r11 = v3927;

    // 0x18174d028: and r11, rax
    r11 = t2;

    // 0x18174d02b: lea r9, [r13 + 8]
    r9 = t3;

    // 0x18174d02f: and r9, rax
    r9 = t4;

    // 0x18174d032: mov rbx, r13
    rbx = v3927;

    // 0x18174d035: shr rbx, 0x22
    rbx = t5;

    // 0x18174d03c: adc ebx, 0
    rbx = t6;

    // 0x18174d03f: shl rbx, 0x22
    rbx = t7;

    // 0x18174d043: sub r9, rdi
    r9 = v4006;

    // 0x18174d04a: sub r9, r14
    r9 = t8;

    // 0x18174d04d: add r9, rbx
    r9 = t9;

    // 0x18174d050: sub r9, rsi
    r9 = t10;

    // 0x18174d053: add r9, r10
    r9 = t11;

    // 0x18174d056: mov r12, qword ptr [rbp - 0x18]
    r12 = v2921;

    // 0x18174d05e: sub rcx, r9
    rcx = v3979;

    // 0x18174d061: sub rcx, rdi
    rcx = v4103;

    // 0x18174d067: add rsi, rdi
    rsi = v4119;

    // 0x18174d06a: add rsi, r9
    rsi = v4127;

    // 0x18174d072: add rsi, rcx
    rsi = v4135;

    // 0x18174d075: mov rax, qword ptr [r8 + r13]
    rax = v3821;

    // 0x18174d095: mov rdi, r13
    rdi = v4170;

    // 0x18174d098: xor rdi, rax
    rdi = v4172;

    // 0x18174d09f: mov rcx, rdi
    rcx = v4183;

    // 0x18174d0a6: mov rsi, rdi
    rsi = v4183;

    // 0x18174d0ba: mov r10, r13
    r10 = v4170;

    // 0x18174d0bd: xor r10, r9
    r10 = v4212;

    // 0x18174d0c4: mov rcx, r10
    rcx = v4223;

    // 0x18174d0cb: mov r8, r10
    r8 = v4223;

    // 0x18174d0ed: mov r9, r13
    r9 = v4170;

    // 0x18174d0f0: xor r9, rdi
    r9 = v4274;

    // 0x18174d0f7: mov rcx, r9
    rcx = v4285;

    // 0x18174d0fe: mov rax, r9
    rax = v4285;

    // 0x18174d11c: mov r9, r13
    r9 = v4170;

    // 0x18174d11f: xor r9, rdi
    r9 = v4332;

    // 0x18174d126: mov rcx, r9
    rcx = v4343;

    // 0x18174d12d: mov r10, r9
    r10 = v4343;

    // 0x18174d185: mov r10, r13
    r10 = v4170;

    // 0x18174d188: xor r10, r9
    r10 = v4452;

    // 0x18174d18f: mov rcx, r10
    rcx = v4463;

    // 0x18174d196: mov r11, r10
    r11 = v4463;

    // 0x18174d19d: shr r11, cl
    r11 = v4478;

    // 0x18174d1bd: mov r8, rsi
    r8 = v4527;

    // 0x18174d1ca: mov r11, qword ptr [rbp - 0x80]
    r11 = v3128;

    // 0x18174d1ce: mov r10, r11
    r10 = v4533;

    // 0x18174d1d1: xor r10, r9
    r10 = v4531;

    // 0x18174d1d8: mov rcx, r10
    rcx = v4544;

    // 0x18174d1df: mov rsi, r10
    rsi = v4544;

    // 0x18174d204: mov r9, r11
    r9 = v4533;

    // 0x18174d207: mov r14, r11
    r14 = v4533;

    // 0x18174d20a: xor r9, rdi
    r9 = v4602;

    // 0x18174d211: mov rcx, r9
    rcx = v4615;

    // 0x18174d218: mov r10, r9
    r10 = v4615;

    // 0x18174d243: mov r10, r11
    r10 = v4533;

    // 0x18174d246: xor r10, rdi
    r10 = v4671;

    // 0x18174d24d: mov rcx, r10
    rcx = v4682;

    // 0x18174d254: mov r11, r10
    r11 = v4682;

    // 0x18174d288: sub rdi, rax
    rdi = v4751;

    // 0x18174d2ac: mov r9, r14
    r9 = v4606;

    // 0x18174d2af: xor r9, rdx
    r9 = v4794;

    // 0x18174d2b6: mov rcx, r9
    rcx = v4805;

    // 0x18174d2bd: mov r10, r9
    r10 = v4805;

    // 0x18174d2c4: shr r10, cl
    r10 = v4820;

    // 0x18174d2eb: mov r8, rdx
    r8 = v4868;

    // 0x18174d2fc: mov r9, r14
    r9 = v4606;

    // 0x18174d2ff: xor r9, rdx
    r9 = v4888;

    // 0x18174d306: mov rcx, r9
    rcx = v4899;

    // 0x18174d30d: mov r10, r9
    r10 = v4899;

    // 0x18174d321: add rdi, rax
    rdi = v4738;

    // 0x18174d324: sub r10, rdi
    r10 = v4939;

    // 0x18174d338: mov rcx, rax
    rcx = v4972;

    // 0x18174d33b: add rcx, rdi
    rcx = v4946;

    // 0x18174d35a: sub r14, rcx
    r14 = v5019;

    // 0x18174d35d: mov r15, rcx
    r15 = v4978;

    // 0x18174d36b: mov rdx, r13
    rdx = v4170;

    // 0x18174d372: mov rax, r13
    rax = v4170;

    // 0x18174d38c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4155;

    // 0x18174d390: mov rcx, rsi
    rcx = v5091;

    // 0x18174d393: sub rcx, r13
    rcx = v5093;

    // 0x18174d396: mov rbx, rsi
    rbx = v5091;

    // 0x18174d3cb: mov r9, rbx
    r9 = v5184;

    // 0x18174d3d5: mov rcx, r9
    rcx = v5202;

    // 0x18174d3dc: mov rdx, r9
    rdx = v5202;

    // 0x18174d3f0: mov rdi, rbx
    rdi = v5184;

    // 0x18174d3fa: mov rcx, rdi
    rcx = v5242;

    // 0x18174d401: mov r13, rdi
    r13 = v5242;

    // 0x18174d429: mov rsi, rax
    rsi = v5302;

    // 0x18174d43d: mov rdi, rbx
    rdi = v5184;

    // 0x18174d447: mov rcx, rdi
    rcx = v5333;

    // 0x18174d44e: mov r9, rdi
    r9 = v5333;

    // 0x18174d476: mov rax, rsi
    rax = v5309;

    // 0x18174d48d: mov rdi, rbx
    rdi = v5184;

    // 0x18174d497: mov rcx, rdi
    rcx = v5429;

    // 0x18174d49e: mov r8, rdi
    r8 = v5429;

    // 0x18174d4d7: mov rdi, rbx
    rdi = v5184;

    // 0x18174d4e1: mov rcx, rdi
    rcx = v5516;

    // 0x18174d4e8: mov r8, rdi
    r8 = v5516;

    // 0x18174d507: mov rdx, r15
    rdx = v5029;

    // 0x18174d50a: sub r8, r15
    r8 = v5576;

    // 0x18174d50d: sub r8, r14
    r8 = v5585;

    // 0x18174d527: mov r15, qword ptr [rbp - 0x20]
    r15 = v2891;

    // 0x18174d52b: mov rax, r15
    rax = v5613;

    // 0x18174d52e: xor rax, r12
    rax = t12;

    // 0x18174d531: imul rax, r12
    rax = t13;

    // 0x18174d535: mov rcx, rax
    rcx = v5624;

    // 0x18174d538: shr rcx, 0x3c
    rcx = t14;

    // 0x18174d53c: mov r8, rax
    r8 = v5624;

    // 0x18174d53f: shr r8, 0x20
    r8 = t15;

    // 0x18174d543: shr r8, cl
    r8 = t16;

    // 0x18174d550: mov r9, r15
    r9 = v5613;

    // 0x18174d553: xor r9, rdi
    r9 = t17;

    // 0x18174d556: imul r9, rdi
    r9 = t18;

    // 0x18174d55a: mov rcx, r9
    rcx = v5664;

    // 0x18174d55d: shr rcx, 0x3c
    rcx = t19;

    // 0x18174d561: mov r10, r9
    r10 = v5664;

    // 0x18174d564: shr r10, 0x20
    r10 = t20;

    // 0x18174d568: shr r10, cl
    r10 = t21;

    // 0x18174d56b: xor r8, rax
    r8 = t22;

    // 0x18174d56e: xor r10, r9
    r10 = t23;

    // 0x18174d571: imul r10, rdi
    r10 = t24;

    // 0x18174d575: imul r8, r12
    r8 = t25;

    // 0x18174d579: xor r10, r8
    r10 = t26;

    // 0x18174d586: xor r9, r10
    r9 = t27;

    // 0x18174d593: mov rdi, r15
    rdi = v5613;

    // 0x18174d596: xor rdi, rax
    rdi = t28;

    // 0x18174d599: imul rdi, rax
    rdi = t29;

    // 0x18174d59d: mov rcx, rdi
    rcx = v5742;

    // 0x18174d5a0: shr rcx, 0x3c
    rcx = t30;

    // 0x18174d5a4: mov r10, rdi
    r10 = v5742;

    // 0x18174d5a7: shr r10, 0x20
    r10 = t31;

    // 0x18174d5ab: shr r10, cl
    r10 = t32;

    // 0x18174d5ae: xor r10, rdi
    r10 = t33;

    // 0x18174d5b1: imul r10, rax
    r10 = t34;

    // 0x18174d5b5: xor r10, r8
    r10 = t35;

    // 0x18174d5c2: xor rax, r10
    rax = t36;

    // 0x18174d5cf: mov r10, r15
    r10 = v5613;

    // 0x18174d5d2: xor r10, rdi
    r10 = t37;

    // 0x18174d5d5: imul r10, rdi
    r10 = t38;

    // 0x18174d5d9: mov rcx, r10
    rcx = v5809;

    // 0x18174d5dc: shr rcx, 0x3c
    rcx = t39;

    // 0x18174d5e0: mov r13, r10
    r13 = v5809;

    // 0x18174d5e3: shr r13, 0x20
    r13 = t40;

    // 0x18174d5e7: shr r13, cl
    r13 = t41;

    // 0x18174d5ea: or rax, r9
    rax = t42;

    // 0x18174d5ed: xor r13, r10
    r13 = t43;

    // 0x18174d5f0: imul r13, rdi
    r13 = t44;

    // 0x18174d5f4: xor r13, r8
    r13 = t45;

    // 0x18174d601: xor rcx, r13
    rcx = t46;

    // 0x18174d608: mov r13, qword ptr [rbp - 0x40]
    r13 = v2820;

    // 0x18174d60f: mov r12, qword ptr [rbp - 0x10]
    r12 = v2878;

    // 0x18174d61a: add r9, rdx
    r9 = v5583;

    // 0x18174d61d: mov r11, rdx
    r11 = v5583;

    // 0x18174d62a: sub r10, r9
    r10 = v5901;

    // 0x18174d639: or rcx, rax
    rcx = t47;

    // 0x18174d641: sete al
    rax = t48;

    // 0x18174d647: mov r12, rax
    r12 = v5939;

    // 0x18174d654: mov rax, r15
    rax = v5613;

    // 0x18174d657: xor rax, rdx
    rax = t49;

    // 0x18174d65a: imul rax, rdx
    rax = t50;

    // 0x18174d65e: mov rcx, rax
    rcx = v5959;

    // 0x18174d661: shr rcx, 0x3c
    rcx = t51;

    // 0x18174d665: mov rdi, rax
    rdi = v5959;

    // 0x18174d668: shr rdi, 0x20
    rdi = t52;

    // 0x18174d66c: shr rdi, cl
    rdi = t53;

    // 0x18174d66f: xor rdi, rax
    rdi = t54;

    // 0x18174d672: imul rdi, rdx
    rdi = t55;

    // 0x18174d676: xor rdi, r8
    rdi = t56;

    // 0x18174d680: sub rdi, r11
    rdi = v5999;

    // 0x18174d683: sub rdi, r14
    rdi = v6017;

    // 0x18174d686: sub rdi, rsi
    rdi = v6025;

    // 0x18174d689: sub rdi, r10
    rdi = v6033;

    // 0x18174d696: add rcx, rdi
    rcx = t57;

    // 0x18174d699: add r9, qword ptr [rbp - 0x90]
    r9 = v2805;

    // 0x18174d6a0: add r9, r10
    r9 = v6059;

    // 0x18174d6b8: add rax, rcx
    rax = v6077;

    // 0x18174d6bf: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3024;

    // 0x18174d6c6: mov rax, r9
    rax = v6119;

    // 0x18174d6c9: mov rdx, r15
    rdx = v5613;

    // 0x18174d6cc: sub rax, r15
    rax = t58;

    // 0x18174d6cf: mov r15, qword ptr [rbp - 0x18]
    r15 = v5547;

    // 0x18174d6d3: mov rcx, r15
    rcx = v6133;

    // 0x18174d6d6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5031;

    // 0x18174d6da: or rcx, rsi
    rcx = v6137;

    // 0x18174d6e1: mov r10, qword ptr [rbp - 0x78]
    r10 = v2818;

    // 0x18174d6e5: mov rax, r10
    rax = v6150;

    // 0x18174d6e8: sub rax, rdx
    rax = t59;

    // 0x18174d6eb: mov rdi, rdx
    rdi = v6123;

    // 0x18174d6fb: add rax, rdx
    rax = t60;

    // 0x18174d6fe: add rdi, rcx
    rdi = v6162;

    // 0x18174d701: sub rax, rcx
    rax = v6173;

    // 0x18174d70e: add rcx, rax
    rcx = t61;

    // 0x18174d711: mov rax, r12
    rax = v5946;

    // 0x18174d714: or rax, qword ptr [rbp - 0x68]
    rax = v5911;

    // 0x18174d71c: mov r14, rcx
    r14 = v6216;

    // 0x18174d71f: mov r12, rax
    r12 = v6209;

    // 0x18174d72c: mov r8, rbx
    r8 = v5184;

    // 0x18174d736: mov rcx, r8
    rcx = v6235;

    // 0x18174d73d: mov rdx, r8
    rdx = v6235;

    // 0x18174d747: add r14, rdi
    r14 = v6181;

    // 0x18174d765: mov rcx, rbx
    rcx = v6299;

    // 0x18174d76c: mov rdi, rbx
    rdi = v6299;

    // 0x18174d791: mov r14, rdi
    r14 = v6343;

    // 0x18174d7a1: mov rax, r10
    rax = v6150;

    // 0x18174d7b5: mov rdx, rcx
    rdx = v6363;

    // 0x18174d7c2: mov r8, r10
    r8 = v6150;

    // 0x18174d7de: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2981;

    // 0x18174d7e2: sub rax, rdx
    rax = t62;

    // 0x18174d7e5: add rax, rcx
    rax = t63;

    // 0x18174d809: mov r11, r15
    r11 = v6133;

    // 0x18174d810: sub rdi, rdx
    rdi = t64;

    // 0x18174d813: sub rdi, rax
    rdi = v6515;

    // 0x18174d821: add rdi, rax
    rdi = v6511;

    // 0x18174d824: add rdi, rdx
    rdi = v6461;

    // 0x18174d82b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4868;

    // 0x18174d82f: or rcx, qword ptr [rbp - 0xd0]
    rcx = v4761;

    // 0x18174d836: mov r13, qword ptr [rbp - 0x58]
    r13 = v3011;

    // 0x18174d83a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4170;

    // 0x18174d83e: sub r13, rdi
    r13 = v6582;

    // 0x18174d841: mov rax, r13
    rax = v6586;

    // 0x18174d848: mov r8, rcx
    r8 = v6575;

    // 0x18174d84f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4155;

    // 0x18174d85e: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5105;

    // 0x18174d870: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5063;

    // 0x18174d877: sub rcx, rax
    rcx = v6663;

    // 0x18174d87a: add r10, rcx
    r10 = v6655;

    // 0x18174d87d: mov rdx, rcx
    rdx = v6665;

    // 0x18174d884: add rax, r10
    rax = v6683;

    // 0x18174d887: sub rdx, r10
    rdx = v6681;

    // 0x18174d894: add rcx, rdx
    rcx = v6703;

    // 0x18174d8a4: mov r15, r14
    r15 = v6359;

    // 0x18174d8aa: sub r13, rax
    r13 = v6586;

    // 0x18174d8ad: add rax, rdi
    rax = v6584;

    // 0x18174d8b4: add rax, rcx
    rax = v6748;

    // 0x18174d8b7: sub r13, rcx
    r13 = v6732;

    // 0x18174d8be: add r13, rax
    r13 = v6752;

    // 0x18174d8c1: mov rsi, r9
    rsi = v6119;

    // 0x18174d8c4: mov ecx, esi
    rcx = t65;

    // 0x18174d8c6: and ecx, 0xfc8e3017
    rcx = t66;

    // 0x18174d8cc: add rcx, rcx
    rcx = t67;

    // 0x18174d8d9: add rax, r9
    rax = t68;

    // 0x18174d8dc: mov r11, rax
    r11 = v6803;

    // 0x18174d8df: sub rax, rcx
    rax = t69;

    // 0x18174d8e2: mov r10, r9
    r10 = v6119;

    // 0x18174d8e5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3076;

    // 0x18174d8e9: sub r10, rdi
    r10 = t70;

    // 0x18174d8f0: mov rdx, r9
    rdx = v6119;

    // 0x18174d8f3: mov r12, rbx
    r12 = v6373;

    // 0x18174d8f6: and rdx, rbx
    rdx = t71;

    // 0x18174d8f9: and r11, rbx
    r11 = t72;

    // 0x18174d8fc: mov rbx, r9
    rbx = v6119;

    // 0x18174d8ff: shr rbx, 0x22
    rbx = t73;

    // 0x18174d903: shr r9, 0x21
    r9 = t74;

    // 0x18174d907: mov ecx, r9d
    rcx = t75;

    // 0x18174d90a: and ecx, 0x3f1b163b
    rcx = t76;

    // 0x18174d913: mov r14d, ebx
    r14 = t77;

    // 0x18174d916: adc r14d, 0
    r14 = t78;

    // 0x18174d91a: and rax, r12
    rax = t79;

    // 0x18174d920: sbb r14d, ecx
    r14 = t80;

    // 0x18174d923: add r14d, 0x3f8d8b1d
    r14 = t81;

    // 0x18174d92a: shl r14, 0x22
    r14 = t82;

    // 0x18174d92e: or r14, rax
    r14 = t83;

    // 0x18174d952: mov rcx, rdx
    rcx = v6971;

    // 0x18174d955: and rcx, rsi
    rcx = t84;

    // 0x18174d958: add rcx, rcx
    rcx = t85;

    // 0x18174d95b: lea r8, [rdx + rsi]
    r8 = t86;

    // 0x18174d95f: mov r11, r8
    r11 = v6996;

    // 0x18174d962: sub r8, rcx
    r8 = t87;

    // 0x18174d965: add r10, rdi
    r10 = v6823;

    // 0x18174d968: mov rcx, r14
    rcx = v6942;

    // 0x18174d96b: sub rcx, r10
    rcx = t88;

    // 0x18174d973: mov rdi, rdx
    rdi = v6971;

    // 0x18174d979: and r11, r12
    r11 = t89;

    // 0x18174d97c: mov rax, rdx
    rax = v6971;

    // 0x18174d987: and edx, r9d
    rdx = t90;

    // 0x18174d98d: adc eax, ebx
    rax = t91;

    // 0x18174d98f: and r8, r12
    r8 = t92;

    // 0x18174d995: sbb eax, edx
    rax = t93;

    // 0x18174d997: add rcx, r10
    rcx = v7008;

    // 0x18174d99a: shl rax, 0x22
    rax = t94;

    // 0x18174d99e: sub r8, rcx
    r8 = t95;

    // 0x18174d9a1: add r8, rax
    r8 = t96;

    // 0x18174d9b7: sub rax, rcx
    rax = t97;

    // 0x18174d9ba: sub rax, r8
    rax = v7155;

    // 0x18174d9c7: add rdx, rax
    rdx = t98;

    // 0x18174d9ca: add r8, rcx
    r8 = v7111;

    // 0x18174d9cd: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6222;

    // 0x18174d9d8: add r8, rdx
    r8 = v7181;

    // 0x18174d9db: mov eax, esi
    rax = t99;

    // 0x18174d9dd: and eax, 0x2c5d817a
    rax = t100;

    // 0x18174d9e2: add eax, eax
    rax = t101;

    // 0x18174d9e9: add rsi, rcx
    rsi = t102;

    // 0x18174d9ec: mov rdx, rsi
    rdx = v7225;

    // 0x18174d9ef: sub rsi, rax
    rsi = t103;

    // 0x18174d9f2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3180;

    // 0x18174d9f9: mov r10, qword ptr [rbp - 0x118]
    r10 = v3037;

    // 0x18174da00: sub rdi, r10
    rdi = t104;

    // 0x18174da08: and rdx, r12
    rdx = t105;

    // 0x18174da0b: and r9d, 0x1d51d83c
    r9 = t106;

    // 0x18174da12: and rsi, r12
    rsi = t107;

    // 0x18174da1a: seta al
    rax = t108;

    // 0x18174da1d: or eax, r9d
    rax = t109;

    // 0x18174da23: adc ebx, 0
    rbx = t110;

    // 0x18174da26: sub ebx, eax
    rbx = t111;

    // 0x18174da28: add ebx, 0xea8ec1e
    rbx = t112;

    // 0x18174da2e: shl rbx, 0x22
    rbx = t113;

    // 0x18174da32: mov rcx, r10
    rcx = v7245;

    // 0x18174da35: add rcx, rdi
    rcx = v7348;

    // 0x18174da38: sub rsi, rcx
    rsi = t114;

    // 0x18174da3b: add rsi, rbx
    rsi = t115;

    // 0x18174da50: add rcx, rsi
    rcx = v7350;

    // 0x18174da53: sub rax, rcx
    rax = t116;

    // 0x18174da60: add r9, rax
    r9 = t117;

    // 0x18174da63: add rsi, rdi
    rsi = v7255;

    // 0x18174da66: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5547;

    // 0x18174da6e: add rsi, r9
    rsi = v7423;

    // 0x18174da71: add r9, rcx
    r9 = v7387;

    // 0x18174da77: mov r15, r11
    r15 = v7189;

    // 0x18174da7e: add r9, rsi
    r9 = v7435;

    // 0x18174da81: mov rax, qword ptr [rbp - 0x128]
    rax = v3050;

    // 0x18174da88: sub rax, r14
    rax = t118;

    // 0x18174da8f: mov r10b, byte ptr [rbp - 1]
    r10 = t119;

    // 0x18174da93: or r10b, sil
    r10 = t120;

    // 0x18174da96: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5911;

    // 0x18174daa3: or rcx, qword ptr [rbp - 0x10]
    rcx = v7497;

    // 0x18174daa7: or rcx, rbx
    rcx = v7504;

    // 0x18174daaa: imul rax, rcx
    rax = v7467;

    // 0x18174daae: add rax, r14
    rax = t121;

    // 0x18174dab1: mov rdi, rax
    rdi = v7522;

    // 0x18174dab4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3063;

    // 0x18174dabb: mov rax, qword ptr [rbp - 0xa8]
    rax = v6490;

    // 0x18174dac2: sub rax, rdx
    rax = t122;

    // 0x18174dac9: add rax, rdx
    rax = v7532;

    // 0x18174dacc: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5485;

    // 0x18174dada: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3076;

    // 0x18174dade: mov r11, qword ptr [rbp - 0x48]
    r11 = v4155;

    // 0x18174dae2: sub rdx, r11
    rdx = t123;

    // 0x18174daec: mov r12, qword ptr [rbp - 0x100]
    r12 = v2979;

    // 0x18174daf3: mov r14, qword ptr [rbp - 0x60]
    r14 = v6100;

    // 0x18174dafb: mov r14, qword ptr [rbp - 0xb8]
    r14 = v6264;

    // 0x18174db07: mov r14, qword ptr [rbp - 0x38]
    r14 = v6554;

    // 0x18174db35: setne al
    rax = t124;

    // 0x18174db38: or al, sil
    rax = t124;

    // 0x18174db3b: and al, r10b
    rax = t124;

    // 0x18174db41: or rax, r15
    rax = v7696;

    // 0x18174db44: imul rdx, rax
    rdx = v7569;

    // 0x18174db48: add rdx, r11
    rdx = t125;

    // 0x18174db5d: mov r11, qword ptr [rbp - 0x40]
    r11 = v2820;

    // 0x18174db64: mov r9, qword ptr [rbp - 0x130]
    r9 = v3089;

    // 0x18174db7b: mov r10, qword ptr [rbp - 0x28]
    r10 = v5031;

    // 0x18174db8d: mov r13, qword ptr [rbp - 0x98]
    r13 = v6722;

    // 0x18174db97: lea rdi, [rsi + r9]
    rdi = v7739;

    // 0x18174dbaf: add rdi, r8
    rdi = v7776;

    // 0x18174dbb2: add r8, rsi
    r8 = v7761;

    // 0x18174dbbc: add r8, rdi
    r8 = v7800;

    // 0x18174dbc7: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3102;

    // 0x18174dbce: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4170;

    // 0x18174dbd2: sub rdx, rsi
    rdx = v7847;

    // 0x18174dbd5: imul rdx, rax
    rdx = v7851;

    // 0x18174dbd9: add rdx, rsi
    rdx = v7859;

    // 0x18174dbf1: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3115;

    // 0x18174dbf8: sub rdi, rdx
    rdi = t126;

    // 0x18174dc05: add rsi, rdi
    rsi = t127;

    // 0x18174dc08: imul rsi, rcx
    rsi = v7903;

    // 0x18174dc19: add rsi, rcx
    rsi = t128;

    // 0x18174dc24: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3128;

    // 0x18174dc28: sub rcx, rdx
    rcx = v7917;

    // 0x18174dc2f: add rcx, rdx
    rcx = v7944;

    // 0x18174dc4c: mov r8, qword ptr [rbp - 0x78]
    r8 = v2818;

    // 0x18174dc72: sub r8, rcx
    r8 = v7997;

    // 0x18174dcb9: sub r9, rcx
    r9 = v8099;

    // 0x18174dcbc: add rcx, r8
    rcx = v8106;

    // 0x18174dcbf: sub r9, r8
    r9 = v8110;

    // 0x18174dcc6: add r9, rcx
    r9 = v8118;

    // 0x18174dcd1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3011;

    // 0x18174dcd5: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3141;

    // 0x18174dcdc: sub rdx, rcx
    rdx = t129;

    // 0x18174dcdf: imul rdx, rax
    rdx = v8161;

    // 0x18174dce3: add rdx, rcx
    rdx = t130;

    // 0x18174dcee: mov rax, qword ptr [rbp - 0x50]
    rax = v3076;

    // 0x18174dcf2: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3167;

    // 0x18174dcf9: sub rax, rcx
    rax = v8192;

    // 0x18174dd00: add rax, rcx
    rax = v8194;

    // 0x18174dd0b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2805;

    // 0x18174dd12: mov rax, qword ptr [rbp - 0x110]
    rax = v4408;

    // 0x18174dd1f: mov rdi, rax
    rdi = v8231;

    // 0x18174dd40: add rcx, rax
    rcx = v8261;

    // 0x18174dd55: add rax, qword ptr [rbp - 0xe0]
    rax = t131;

    // 0x18174dd61: mov r9, qword ptr [rbp - 0x88]
    r9 = v2998;

    // 0x18174dd78: add rcx, rax
    rcx = v8318;

    // 0x18174dd8d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4573;

    // 0x18174ddb0: add rcx, rdx
    rcx = v8359;

    // 0x18174ddb8: sub rdx, rcx
    rdx = v8355;

    // 0x18174ddc5: add rsi, rdx
    rsi = v8381;

    // 0x18174ddcc: sub rdx, rsi
    rdx = v8373;

    // 0x18174ddd9: add rdi, rdx
    rdi = v8403;

    // 0x18174dde0: sub rdx, rdi
    rdx = v8395;

    // 0x18174dded: add r8, rdx
    r8 = v8425;

    // 0x18174ddf4: add rax, r9
    rax = v8306;

    // 0x18174ddf7: add rax, rcx
    rax = v8439;

    // 0x18174ddfa: add rax, rsi
    rax = v8447;

    // 0x18174ddfd: add rax, rdi
    rax = v8455;

    // 0x18174de00: add rax, r8
    rax = v8463;

    // 0x18174de1b: pop rbp
    rbp = v2057;

    // 0x1803ba27e: mov rsp, r12
    rsp = v7584;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7599;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7612;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6772;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7195;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7457;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7530;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7548;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7709;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7828;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7863;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7925;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8138;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8173;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8208;

    // 0x18019f203: mov rdi, rcx
    rdi = v8537;

    // 0x18019f210: mov r8, rcx
    r8 = v8537;

    // 0x18019f217: mov r14, r8
    r14 = v8675;

    // 0x18019f21e: mov rcx, r8
    rcx = v8675;

    // 0x18019f228: mov rsi, rdx
    rsi = v8539;

    // 0x18019f22b: xor r14, r8
    r14 = v8697;

    // 0x18019f232: xor r14, rdi
    r14 = v8713;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f2a1: xor r8, rdi
    r8 = v8784;

    // 0x18019f2a4: xor r8, rax
    r8 = v8786;

    // 0x18019f2b1: imul rax, r14
    rax = 0x0;

    // 0x18019f2bc: sub r9, rax
    r9 = v8806;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee7f = t139;
    *(uint8_t*)0x7fff001fee7e = t140;
    *(uint8_t*)0x7fff001fee7d = t141;
    *(uint8_t*)0x7fff001fee7c = t142;
    *(uint8_t*)0x7fff001fee7b = t143;
    *(uint8_t*)0x7fff001fee7a = t144;
    *(uint8_t*)0x7fff001fee79 = t145;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t146;
    *(uint8_t*)0x7fff001fee26 = t147;
    *(uint8_t*)0x7fff001fee25 = t148;
    *(uint8_t*)0x7fff001fee24 = t149;
    *(uint8_t*)0x7fff001fee23 = t150;
    *(uint8_t*)0x7fff001fee22 = t151;
    *(uint8_t*)0x7fff001fee21 = t152;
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
    *(uint8_t*)0x7fff001feebf = t153;
    *(uint8_t*)0x7fff001feebe = t154;
    *(uint8_t*)0x7fff001feebd = t155;
    *(uint8_t*)0x7fff001feebc = t156;
    *(uint8_t*)0x7fff001feebb = t157;
    *(uint8_t*)0x7fff001feeba = t158;
    *(uint8_t*)0x7fff001feeb9 = t159;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t160;
    *(uint8_t*)0x7fff001feec6 = t161;
    *(uint8_t*)0x7fff001feec5 = t162;
    *(uint8_t*)0x7fff001feec4 = t163;
    *(uint8_t*)0x7fff001feec3 = t164;
    *(uint8_t*)0x7fff001feec2 = t165;
    *(uint8_t*)0x7fff001feec1 = t166;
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
    *(uint8_t*)0x7fff001feee7 = t167;
    *(uint8_t*)0x7fff001feee6 = t168;
    *(uint8_t*)0x7fff001feee5 = t169;
    *(uint8_t*)0x7fff001feee4 = t170;
    *(uint8_t*)0x7fff001feee3 = t171;
    *(uint8_t*)0x7fff001feee2 = t172;
    *(uint8_t*)0x7fff001feee1 = t173;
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
    *(uint8_t*)0x7fff001feeff = t174;
    *(uint8_t*)0x7fff001feefe = t175;
    *(uint8_t*)0x7fff001feefd = t176;
    *(uint8_t*)0x7fff001feefc = t177;
    *(uint8_t*)0x7fff001feefb = t178;
    *(uint8_t*)0x7fff001feefa = t179;
    *(uint8_t*)0x7fff001feef9 = t180;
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
    *(uint8_t*)0x7fff001fef0f = t181;
    *(uint8_t*)0x7fff001fef0e = t182;
    *(uint8_t*)0x7fff001fef0d = t183;
    *(uint8_t*)0x7fff001fef0c = t184;
    *(uint8_t*)0x7fff001fef0b = t185;
    *(uint8_t*)0x7fff001fef0a = t186;
    *(uint8_t*)0x7fff001fef09 = t187;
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
    *(uint8_t*)0x7fff001fef37 = t188;
    *(uint8_t*)0x7fff001fef36 = t189;
    *(uint8_t*)0x7fff001fef35 = t190;
    *(uint8_t*)0x7fff001fef34 = t191;
    *(uint8_t*)0x7fff001fef33 = t192;
    *(uint8_t*)0x7fff001fef32 = t193;
    *(uint8_t*)0x7fff001fef31 = t194;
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
    *(uint8_t*)0x7fff001fef67 = t195;
    *(uint8_t*)0x7fff001fef66 = t196;
    *(uint8_t*)0x7fff001fef65 = t197;
    *(uint8_t*)0x7fff001fef64 = t198;
    *(uint8_t*)0x7fff001fef63 = t199;
    *(uint8_t*)0x7fff001fef62 = t200;
    *(uint8_t*)0x7fff001fef61 = t201;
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
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t202;
    *(uint8_t*)0x7fff001fef7e = t203;
    *(uint8_t*)0x7fff001fef7d = t204;
    *(uint8_t*)0x7fff001fef7c = t205;
    *(uint8_t*)0x7fff001fef7b = t206;
    *(uint8_t*)0x7fff001fef7a = t207;
    *(uint8_t*)0x7fff001fef79 = t208;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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
    *(uint8_t*)0x7fff001fefbf = t209;
    *(uint8_t*)0x7fff001fefbe = t210;
    *(uint8_t*)0x7fff001fefbd = t211;
    *(uint8_t*)0x7fff001fefbc = t212;
    *(uint8_t*)0x7fff001fefbb = t213;
    *(uint8_t*)0x7fff001fefba = t214;
    *(uint8_t*)0x7fff001fefb9 = t215;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c6010: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18013a94e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18013a95c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18013a971: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18174cbac: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18174cbbb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x1d;
    *(uint8_t*)0x7fff001feda6 = 0xa0;
    *(uint8_t*)0x7fff001feda5 = 0xf6;
    *(uint8_t*)0x7fff001feda4 = 0xd;
    *(uint8_t*)0x7fff001feda3 = 0x58;
    *(uint8_t*)0x7fff001feda2 = 0x2e;
    *(uint8_t*)0x7fff001feda1 = 0x1d;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x18174cc08: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x7a5e1cedc7385d08;

    // 0x18174cc0e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x18174cc17: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t216;
    *(uint8_t*)0x7fff001fee16 = t217;
    *(uint8_t*)0x7fff001fee15 = t218;
    *(uint8_t*)0x7fff001fee14 = t219;
    *(uint8_t*)0x7fff001fee13 = t220;
    *(uint8_t*)0x7fff001fee12 = t221;
    *(uint8_t*)0x7fff001fee11 = t222;
    *(uint64_t*)0x7fff001fee10 = v2891;

    // 0x18174cc28: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xd2d7a59535eb7ea6;

    // 0x18174cc2f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2921;

    // 0x18174cc3d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xd2d7a59535eb7ea5;

    // 0x18174cc43: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18174cc5d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t223;
    *(uint8_t*)0x7fff001fedfe = t224;
    *(uint8_t*)0x7fff001fedfd = t225;
    *(uint8_t*)0x7fff001fedfc = t226;
    *(uint8_t*)0x7fff001fedfb = t227;
    *(uint8_t*)0x7fff001fedfa = t228;
    *(uint8_t*)0x7fff001fedf9 = t229;
    *(uint64_t*)0x7fff001fedf8 = v2981;

    // 0x18174cc75: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v2998;

    // 0x18174cc81: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t230;
    *(uint8_t*)0x7fff001fedde = t231;
    *(uint8_t*)0x7fff001feddd = t232;
    *(uint8_t*)0x7fff001feddc = t233;
    *(uint8_t*)0x7fff001feddb = t234;
    *(uint8_t*)0x7fff001fedda = t235;
    *(uint8_t*)0x7fff001fedd9 = t236;
    *(uint64_t*)0x7fff001fedd8 = v3011;

    // 0x18174cc8d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t237;
    *(uint8_t*)0x7fff001fed3e = t238;
    *(uint8_t*)0x7fff001fed3d = t239;
    *(uint8_t*)0x7fff001fed3c = t240;
    *(uint8_t*)0x7fff001fed3b = t241;
    *(uint8_t*)0x7fff001fed3a = t242;
    *(uint8_t*)0x7fff001fed39 = t243;
    *(uint64_t*)0x7fff001fed38 = v3024;

    // 0x18174cc9c: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t244;
    *(uint8_t*)0x7fff001fed1e = t245;
    *(uint8_t*)0x7fff001fed1d = t246;
    *(uint8_t*)0x7fff001fed1c = t247;
    *(uint8_t*)0x7fff001fed1b = t248;
    *(uint8_t*)0x7fff001fed1a = t249;
    *(uint8_t*)0x7fff001fed19 = t250;
    *(uint64_t*)0x7fff001fed18 = v3037;

    // 0x18174ccab: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t251;
    *(uint8_t*)0x7fff001fed0e = t252;
    *(uint8_t*)0x7fff001fed0d = t253;
    *(uint8_t*)0x7fff001fed0c = t254;
    *(uint8_t*)0x7fff001fed0b = t255;
    *(uint8_t*)0x7fff001fed0a = t256;
    *(uint8_t*)0x7fff001fed09 = t257;
    *(uint64_t*)0x7fff001fed08 = v3050;

    // 0x18174ccba: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t258;
    *(uint8_t*)0x7fff001fecf6 = t259;
    *(uint8_t*)0x7fff001fecf5 = t260;
    *(uint8_t*)0x7fff001fecf4 = t261;
    *(uint8_t*)0x7fff001fecf3 = t262;
    *(uint8_t*)0x7fff001fecf2 = t263;
    *(uint8_t*)0x7fff001fecf1 = t264;
    *(uint64_t*)0x7fff001fecf0 = v3063;

    // 0x18174ccc9: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t265;
    *(uint8_t*)0x7fff001fede6 = t266;
    *(uint8_t*)0x7fff001fede5 = t267;
    *(uint8_t*)0x7fff001fede4 = t268;
    *(uint8_t*)0x7fff001fede3 = t269;
    *(uint8_t*)0x7fff001fede2 = t270;
    *(uint8_t*)0x7fff001fede1 = t271;
    *(uint64_t*)0x7fff001fede0 = v3076;

    // 0x18174ccd5: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3089;

    // 0x18174cce4: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t272;
    *(uint8_t*)0x7fff001fecfe = t273;
    *(uint8_t*)0x7fff001fecfd = t274;
    *(uint8_t*)0x7fff001fecfc = t275;
    *(uint8_t*)0x7fff001fecfb = t276;
    *(uint8_t*)0x7fff001fecfa = t277;
    *(uint8_t*)0x7fff001fecf9 = t278;
    *(uint64_t*)0x7fff001fecf8 = v3102;

    // 0x18174ccf3: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t279;
    *(uint8_t*)0x7fff001fecee = t280;
    *(uint8_t*)0x7fff001feced = t281;
    *(uint8_t*)0x7fff001fecec = t282;
    *(uint8_t*)0x7fff001feceb = t283;
    *(uint8_t*)0x7fff001fecea = t284;
    *(uint8_t*)0x7fff001fece9 = t285;
    *(uint64_t*)0x7fff001fece8 = v3115;

    // 0x18174cd02: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3128;

    // 0x18174cd11: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2979;

    // 0x18174cd18: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = t286;
    *(uint8_t*)0x7fff001fece6 = t287;
    *(uint8_t*)0x7fff001fece5 = t288;
    *(uint8_t*)0x7fff001fece4 = t289;
    *(uint8_t*)0x7fff001fece3 = t290;
    *(uint8_t*)0x7fff001fece2 = t291;
    *(uint8_t*)0x7fff001fece1 = t292;
    *(uint64_t*)0x7fff001fece0 = v3141;

    // 0x18174cd26: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3167;

    // 0x18174cd34: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x1c;
    *(uint8_t*)0x7fff001fed16 = 0x34;
    *(uint8_t*)0x7fff001fed15 = 0x8f;
    *(uint8_t*)0x7fff001fed14 = 0x38;
    *(uint8_t*)0x7fff001fed13 = 0x60;
    *(uint8_t*)0x7fff001fed12 = 0x13;
    *(uint8_t*)0x7fff001fed11 = 0x66;
    *(uint64_t*)0x7fff001fed10 = v3180;

    // 0x18174cd45: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fecc7 = t244;
    *(uint8_t*)0x7fff001fecc6 = t245;
    *(uint8_t*)0x7fff001fecc5 = t246;
    *(uint8_t*)0x7fff001fecc4 = t247;
    *(uint8_t*)0x7fff001fecc3 = t248;
    *(uint8_t*)0x7fff001fecc2 = t249;
    *(uint8_t*)0x7fff001fecc1 = t250;
    *(uint64_t*)0x7fff001fecc0 = v3037;

    // 0x18174cd7d: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecc7 = t251;
    *(uint8_t*)0x7fff001fecc6 = t252;
    *(uint8_t*)0x7fff001fecc5 = t253;
    *(uint8_t*)0x7fff001fecc4 = t254;
    *(uint8_t*)0x7fff001fecc3 = t255;
    *(uint8_t*)0x7fff001fecc2 = t256;
    *(uint8_t*)0x7fff001fecc1 = t257;
    *(uint64_t*)0x7fff001fecc0 = v3050;

    // 0x18174cdb5: mov qword ptr [rdi + rsi], rbx
    *(uint8_t*)0x7fff001fecc7 = t279;
    *(uint8_t*)0x7fff001fecc6 = t280;
    *(uint8_t*)0x7fff001fecc5 = t281;
    *(uint8_t*)0x7fff001fecc4 = t282;
    *(uint8_t*)0x7fff001fecc3 = t283;
    *(uint8_t*)0x7fff001fecc2 = t284;
    *(uint8_t*)0x7fff001fecc1 = t285;
    *(uint64_t*)0x7fff001fecc0 = v3115;

    // 0x18174cded: mov qword ptr [rdi + rsi], r10
    *(uint64_t*)0x7fff001fecc0 = v3089;

    // 0x18174ce25: mov qword ptr [rdi + rsi], r11
    *(uint8_t*)0x7fff001fecc7 = t272;
    *(uint8_t*)0x7fff001fecc6 = t273;
    *(uint8_t*)0x7fff001fecc5 = t274;
    *(uint8_t*)0x7fff001fecc4 = t275;
    *(uint8_t*)0x7fff001fecc3 = t276;
    *(uint8_t*)0x7fff001fecc2 = t277;
    *(uint8_t*)0x7fff001fecc1 = t278;
    *(uint64_t*)0x7fff001fecc0 = v3102;

    // 0x18174ce61: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecc7 = t293;
    *(uint8_t*)0x7fff001fecc6 = t294;
    *(uint8_t*)0x7fff001fecc5 = t295;
    *(uint8_t*)0x7fff001fecc4 = t296;
    *(uint8_t*)0x7fff001fecc3 = t297;
    *(uint8_t*)0x7fff001fecc2 = t298;
    *(uint8_t*)0x7fff001fecc1 = t299;
    *(uint64_t*)0x7fff001fecc0 = v3505;

    // 0x18174ce99: mov qword ptr [rdi + rsi], r12
    *(uint8_t*)0x7fff001fecc7 = t286;
    *(uint8_t*)0x7fff001fecc6 = t287;
    *(uint8_t*)0x7fff001fecc5 = t288;
    *(uint8_t*)0x7fff001fecc4 = t289;
    *(uint8_t*)0x7fff001fecc3 = t290;
    *(uint8_t*)0x7fff001fecc2 = t291;
    *(uint8_t*)0x7fff001fecc1 = t292;
    *(uint64_t*)0x7fff001fecc0 = v3141;

    // 0x18174ced1: mov qword ptr [rdi + rsi], r13
    *(uint8_t*)0x7fff001fecc7 = t265;
    *(uint8_t*)0x7fff001fecc6 = t266;
    *(uint8_t*)0x7fff001fecc5 = t267;
    *(uint8_t*)0x7fff001fecc4 = t268;
    *(uint8_t*)0x7fff001fecc3 = t269;
    *(uint8_t*)0x7fff001fecc2 = t270;
    *(uint8_t*)0x7fff001fecc1 = t271;
    *(uint64_t*)0x7fff001fecc0 = v3076;

    // 0x18174cf41: movups xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x18174cf93: mov qword ptr [r9 + rdi], r10
    *(uint64_t*)0x7fff001fecc0 = v3840;

    // 0x18174cfd6: mov qword ptr [rsi + r10], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x55;
    *(uint8_t*)0x7fff001fecc6 = 0x22;
    *(uint8_t*)0x7fff001fecc5 = 0x86;
    *(uint8_t*)0x7fff001fecc4 = 0x98;
    *(uint8_t*)0x7fff001fecc3 = 0x9a;
    *(uint8_t*)0x7fff001fecc2 = 0x3a;
    *(uint8_t*)0x7fff001fecc1 = 0xb2;
    *(uint64_t*)0x7fff001fecc0 = v3821;

    // 0x18174cffe: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xf1334b04d2342b4a;

    // 0x18174d039: cmp r9, r11
    *(bytes<0>*)<sym> = t300;

    // 0x18174d03c: adc ebx, 0
    *(bytes<0>*)<sym> = t301;

    // 0x18174d046: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x18174d079: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x55;
    *(uint8_t*)0x7fff001fedee = 0x22;
    *(uint8_t*)0x7fff001feded = 0x86;
    *(uint8_t*)0x7fff001fedec = 0x98;
    *(uint8_t*)0x7fff001fedeb = 0x9a;
    *(uint8_t*)0x7fff001fedea = 0x3a;
    *(uint8_t*)0x7fff001fede9 = 0xb2;
    *(uint64_t*)0x7fff001fede8 = v4155;

    // 0x18174d15e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xee;
    *(uint8_t*)0x7fff001fed26 = 0x14;
    *(uint8_t*)0x7fff001fed25 = 0x61;
    *(uint8_t*)0x7fff001fed24 = 0x8b;
    *(uint8_t*)0x7fff001fed23 = 0x2;
    *(uint8_t*)0x7fff001fed22 = 0xa2;
    *(uint8_t*)0x7fff001fed21 = 0xe2;
    *(uint64_t*)0x7fff001fed20 = v4408;

    // 0x18174d1b6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1f8dd825e7665939;

    // 0x18174d1ec: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4573;

    // 0x18174d28f: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4761;

    // 0x18174d2db: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x74ab903992f833b4;

    // 0x18174d2ee: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4868;

    // 0x18174d33e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x41;
    *(uint8_t*)0x7fff001fedf6 = 0xe6;
    *(uint8_t*)0x7fff001fedf5 = 0xc3;
    *(uint8_t*)0x7fff001fedf4 = 0x36;
    *(uint8_t*)0x7fff001fedf3 = 0xa0;
    *(uint8_t*)0x7fff001fedf2 = 0x38;
    *(uint8_t*)0x7fff001fedf1 = 0x3f;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x18174d347: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x7a;

    // 0x18174d363: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5031;

    // 0x18174d36e: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4170;

    // 0x18174d378: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5063;

    // 0x18174d39d: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x15;
    *(uint8_t*)0x7fff001fed82 = 0x48;
    *(uint8_t*)0x7fff001fed81 = 0xa1;
    *(uint64_t*)0x7fff001fed80 = v5105;

    // 0x18174d3ab: cmp rcx, rax
    *(bytes<0>*)<sym> = v5130;

    // 0x18174d3b1: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18174d42c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x1e;
    *(uint8_t*)0x7fff001fed4e = 0x8a;
    *(uint8_t*)0x7fff001fed4d = 0x31;
    *(uint8_t*)0x7fff001fed4c = 0xa5;
    *(uint8_t*)0x7fff001fed4b = 0x8;
    *(uint8_t*)0x7fff001fed4a = 0x47;
    *(uint8_t*)0x7fff001fed49 = 0xb2;
    *(uint64_t*)0x7fff001fed48 = v5302;

    // 0x18174d46f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x95;
    *(uint8_t*)0x7fff001fed46 = 0x3a;
    *(uint8_t*)0x7fff001fed45 = 0x63;
    *(uint8_t*)0x7fff001fed44 = 0x50;
    *(uint8_t*)0x7fff001fed43 = 0x9b;
    *(uint8_t*)0x7fff001fed42 = 0x9e;
    *(uint8_t*)0x7fff001fed41 = 0x89;
    *(uint64_t*)0x7fff001fed40 = v5382;

    // 0x18174d4c2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xf8;
    *(uint8_t*)0x7fff001fed5e = 0xc9;
    *(uint8_t*)0x7fff001fed5d = 0x21;
    *(uint8_t*)0x7fff001fed5c = 0x18;
    *(uint8_t*)0x7fff001fed5b = 0x18;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0x7e;
    *(uint64_t*)0x7fff001fed58 = v5485;

    // 0x18174d4f9: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5547;

    // 0x18174d631: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5911;

    // 0x18174d679: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t302;
    *(uint8_t*)0x7fff001fed56 = t303;
    *(uint8_t*)0x7fff001fed55 = t304;
    *(uint8_t*)0x7fff001fed54 = t305;
    *(uint8_t*)0x7fff001fed53 = t306;
    *(uint8_t*)0x7fff001fed52 = t307;
    *(uint8_t*)0x7fff001fed51 = t308;
    *(uint64_t*)0x7fff001fed50 = v5999;

    // 0x18174d6b0: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5946;

    // 0x18174d6bb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xb8;
    *(uint8_t*)0x7fff001fedd6 = 0x19;
    *(uint8_t*)0x7fff001fedd5 = 0x1;
    *(uint8_t*)0x7fff001fedd4 = 0xd8;
    *(uint8_t*)0x7fff001fedd3 = 0xc5;
    *(uint8_t*)0x7fff001fedd2 = 0xa0;
    *(uint8_t*)0x7fff001fedd1 = 0x27;
    *(uint64_t*)0x7fff001fedd0 = v6100;

    // 0x18174d74a: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t309;
    *(uint8_t*)0x7fff001fed7e = t310;
    *(uint8_t*)0x7fff001fed7d = t311;
    *(uint8_t*)0x7fff001fed7c = t312;
    *(uint8_t*)0x7fff001fed7b = t313;
    *(uint8_t*)0x7fff001fed7a = t314;
    *(uint8_t*)0x7fff001fed79 = t315;
    *(uint64_t*)0x7fff001fed78 = v6264;

    // 0x18174d7b1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x3;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v6375;

    // 0x18174d7c9: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x1f;
    *(uint64_t*)0x7fff001fed70 = v6413;

    // 0x18174d7d4: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x18174d802: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x9f;
    *(uint8_t*)0x7fff001fed8e = 0x39;
    *(uint8_t*)0x7fff001fed8d = 0xd8;
    *(uint8_t*)0x7fff001fed8c = 0x30;
    *(uint8_t*)0x7fff001fed8b = 0xd1;
    *(uint8_t*)0x7fff001fed8a = 0xc8;
    *(uint8_t*)0x7fff001fed89 = 0x62;
    *(uint64_t*)0x7fff001fed88 = v6490;

    // 0x18174d816: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6222;

    // 0x18174d827: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t316;
    *(uint8_t*)0x7fff001fedfe = t317;
    *(uint8_t*)0x7fff001fedfd = t318;
    *(uint8_t*)0x7fff001fedfc = t319;
    *(uint8_t*)0x7fff001fedfb = t320;
    *(uint8_t*)0x7fff001fedfa = t321;
    *(uint8_t*)0x7fff001fedf9 = t322;
    *(uint64_t*)0x7fff001fedf8 = v6554;

    // 0x18174d84b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6575;

    // 0x18174d85a: cmp rcx, 0x28
    *(bytes<0>*)<sym> = 0x9a3ab2b2;

    // 0x18174d8c4: mov ecx, esi
    *(bytes<0>*)<sym> = t323;

    // 0x18174d8c6: and ecx, 0xfc8e3017
    *(bytes<0>*)<sym> = t324;

    // 0x18174d907: mov ecx, r9d
    *(bytes<0>*)<sym> = t325;

    // 0x18174d90a: and ecx, 0x3f1b163b
    *(bytes<0>*)<sym> = t326;

    // 0x18174d910: cmp r11, rdx
    *(bytes<0>*)<sym> = t327;

    // 0x18174d913: mov r14d, ebx
    *(bytes<0>*)<sym> = t328;

    // 0x18174d916: adc r14d, 0
    *(bytes<0>*)<sym> = t329;

    // 0x18174d91d: cmp r11, rax
    *(bytes<0>*)<sym> = t330;

    // 0x18174d920: sbb r14d, ecx
    *(bytes<0>*)<sym> = t331;

    // 0x18174d923: add r14d, 0x3f8d8b1d
    *(bytes<0>*)<sym> = t332;

    // 0x18174d93b: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x78;
    *(uint8_t*)0x7fff001fed9e = 0x10;
    *(uint8_t*)0x7fff001fed9d = 0xfc;
    *(uint8_t*)0x7fff001fed9c = 0xc6;
    *(uint8_t*)0x7fff001fed9b = 0xc5;
    *(uint8_t*)0x7fff001fed9a = 0x4c;
    *(uint8_t*)0x7fff001fed99 = 0x40;
    *(uint64_t*)0x7fff001fed98 = v6722;

    // 0x18174d987: and edx, r9d
    *(bytes<0>*)<sym> = t333;

    // 0x18174d98a: cmp r11, rdi
    *(bytes<0>*)<sym> = t334;

    // 0x18174d98d: adc eax, ebx
    *(bytes<0>*)<sym> = t335;

    // 0x18174d992: cmp r11, r8
    *(bytes<0>*)<sym> = t336;

    // 0x18174d995: sbb eax, edx
    *(bytes<0>*)<sym> = t337;

    // 0x18174d9db: mov eax, esi
    *(bytes<0>*)<sym> = t323;

    // 0x18174d9dd: and eax, 0x2c5d817a
    *(bytes<0>*)<sym> = t338;

    // 0x18174d9e2: add eax, eax
    *(bytes<0>*)<sym> = t339;

    // 0x18174da0b: and r9d, 0x1d51d83c
    *(bytes<0>*)<sym> = t340;

    // 0x18174da17: cmp rsi, rdx
    *(bytes<0>*)<sym> = t341;

    // 0x18174da1d: or eax, r9d
    *(bytes<0>*)<sym> = t342;

    // 0x18174da20: cmp rdx, rcx
    *(bytes<0>*)<sym> = t343;

    // 0x18174da23: adc ebx, 0
    *(bytes<0>*)<sym> = t344;

    // 0x18174da26: sub ebx, eax
    *(bytes<0>*)<sym> = t345;

    // 0x18174da28: add ebx, 0xea8ec1e
    *(bytes<0>*)<sym> = t346;

    // 0x18174daf7: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0xb8;
    *(uint8_t*)0x7fff001fee46 = 0x19;
    *(uint8_t*)0x7fff001fee45 = 0x1;
    *(uint8_t*)0x7fff001fee44 = 0xd8;
    *(uint8_t*)0x7fff001fee43 = 0xc5;
    *(uint8_t*)0x7fff001fee42 = 0xa0;
    *(uint8_t*)0x7fff001fee41 = 0x27;
    *(uint64_t*)0x7fff001fee40 = v7586;

    // 0x18174db02: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t347;
    *(uint8_t*)0x7fff001fee4e = t348;
    *(uint8_t*)0x7fff001fee4d = t349;
    *(uint8_t*)0x7fff001fee4c = t350;
    *(uint8_t*)0x7fff001fee4b = t351;
    *(uint8_t*)0x7fff001fee4a = t352;
    *(uint8_t*)0x7fff001fee49 = t353;
    *(uint64_t*)0x7fff001fee48 = v7599;

    // 0x18174db0b: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t354;
    *(uint8_t*)0x7fff001fee7e = t355;
    *(uint8_t*)0x7fff001fee7d = t356;
    *(uint8_t*)0x7fff001fee7c = t357;
    *(uint8_t*)0x7fff001fee7b = t358;
    *(uint8_t*)0x7fff001fee7a = t359;
    *(uint8_t*)0x7fff001fee79 = t360;
    *(uint64_t*)0x7fff001fee78 = v7612;

    // 0x18174db10: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6772;

    // 0x18174db15: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t361;
    *(uint8_t*)0x7fff001feec6 = t362;
    *(uint8_t*)0x7fff001feec5 = t363;
    *(uint8_t*)0x7fff001feec4 = t364;
    *(uint8_t*)0x7fff001feec3 = t365;
    *(uint8_t*)0x7fff001feec2 = t366;
    *(uint8_t*)0x7fff001feec1 = t367;
    *(uint64_t*)0x7fff001feec0 = v7195;

    // 0x18174db1d: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t368;
    *(uint8_t*)0x7fff001feee6 = t369;
    *(uint8_t*)0x7fff001feee5 = t370;
    *(uint8_t*)0x7fff001feee4 = t371;
    *(uint8_t*)0x7fff001feee3 = t372;
    *(uint8_t*)0x7fff001feee2 = t373;
    *(uint8_t*)0x7fff001feee1 = t374;
    *(uint64_t*)0x7fff001feee0 = v7457;

    // 0x18174db25: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t375;
    *(uint8_t*)0x7fff001feefe = t376;
    *(uint8_t*)0x7fff001feefd = t377;
    *(uint8_t*)0x7fff001feefc = t378;
    *(uint8_t*)0x7fff001feefb = t379;
    *(uint8_t*)0x7fff001feefa = t380;
    *(uint8_t*)0x7fff001feef9 = t381;
    *(uint64_t*)0x7fff001feef8 = v7530;

    // 0x18174db2d: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t382;
    *(uint8_t*)0x7fff001fef0e = t383;
    *(uint8_t*)0x7fff001fef0d = t384;
    *(uint8_t*)0x7fff001fef0c = t385;
    *(uint8_t*)0x7fff001fef0b = t386;
    *(uint8_t*)0x7fff001fef0a = t387;
    *(uint8_t*)0x7fff001fef09 = t388;
    *(uint64_t*)0x7fff001fef08 = v7548;

    // 0x18174db4b: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t389;
    *(uint8_t*)0x7fff001fef36 = t390;
    *(uint8_t*)0x7fff001fef35 = t391;
    *(uint8_t*)0x7fff001fef34 = t392;
    *(uint8_t*)0x7fff001fef33 = t393;
    *(uint8_t*)0x7fff001fef32 = t394;
    *(uint8_t*)0x7fff001fef31 = t395;
    *(uint64_t*)0x7fff001fef30 = v7709;

    // 0x18174dbbf: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7828;

    // 0x18174dbdc: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
    *(uint64_t*)0x7fff001fef60 = v7863;

    // 0x18174dc1c: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t403;
    *(uint8_t*)0x7fff001fef7e = t404;
    *(uint8_t*)0x7fff001fef7d = t405;
    *(uint8_t*)0x7fff001fef7c = t406;
    *(uint8_t*)0x7fff001fef7b = t407;
    *(uint8_t*)0x7fff001fef7a = t408;
    *(uint8_t*)0x7fff001fef79 = t409;
    *(uint64_t*)0x7fff001fef78 = v7925;

    // 0x18174dc64: cmp r8, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0xfffffffe49bf475c;

    // 0x18174dcc9: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8138;

    // 0x18174dce6: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t410;
    *(uint8_t*)0x7fff001fefbe = t411;
    *(uint8_t*)0x7fff001fefbd = t412;
    *(uint8_t*)0x7fff001fefbc = t413;
    *(uint8_t*)0x7fff001fefbb = t414;
    *(uint8_t*)0x7fff001fefba = t415;
    *(uint8_t*)0x7fff001fefb9 = t416;
    *(uint64_t*)0x7fff001fefb8 = v8173;

    // 0x18174dd03: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v8208;

    // 0x18174dd43: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8273;

    // 0x18174dd7b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8326;

    // 0x1803ba281: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x1803ba286;

    // 0x1803ba28e: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x1803ba293;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t417;
    *(uint8_t*)0x7fff001feff6 = t418;
    *(uint8_t*)0x7fff001feff5 = t419;
    *(uint8_t*)0x7fff001feff4 = t420;
    *(uint8_t*)0x7fff001feff3 = t421;
    *(uint8_t*)0x7fff001feff2 = t422;
    *(uint8_t*)0x7fff001feff1 = t423;
    *(uint64_t*)0x7fff001feff0 = v8549;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t424;
    *(uint8_t*)0x7fff001fefee = t425;
    *(uint8_t*)0x7fff001fefed = t426;
    *(uint8_t*)0x7fff001fefec = t427;
    *(uint8_t*)0x7fff001fefeb = t428;
    *(uint8_t*)0x7fff001fefea = t429;
    *(uint8_t*)0x7fff001fefe9 = t430;
    *(uint64_t*)0x7fff001fefe8 = v8565;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t431;
    *(uint8_t*)0x7fff001fefe6 = t432;
    *(uint8_t*)0x7fff001fefe5 = t433;
    *(uint8_t*)0x7fff001fefe4 = t434;
    *(uint8_t*)0x7fff001fefe3 = t435;
    *(uint8_t*)0x7fff001fefe2 = t436;
    *(uint8_t*)0x7fff001fefe1 = t437;
    *(uint64_t*)0x7fff001fefe0 = v8523;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t438;
    *(uint8_t*)0x7fff001fefde = t439;
    *(uint8_t*)0x7fff001fefdd = t440;
    *(uint8_t*)0x7fff001fefdc = t441;
    *(uint8_t*)0x7fff001fefdb = t442;
    *(uint8_t*)0x7fff001fefda = t443;
    *(uint8_t*)0x7fff001fefd9 = t444;
    *(uint64_t*)0x7fff001fefd8 = v8579;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t445;
    *(uint8_t*)0x7fff001fefd6 = t446;
    *(uint8_t*)0x7fff001fefd5 = t447;
    *(uint8_t*)0x7fff001fefd4 = t448;
    *(uint8_t*)0x7fff001fefd3 = t449;
    *(uint8_t*)0x7fff001fefd2 = t450;
    *(uint8_t*)0x7fff001fefd1 = t451;
    *(uint64_t*)0x7fff001fefd0 = v8557;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x8292ba29dc4ff4ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
