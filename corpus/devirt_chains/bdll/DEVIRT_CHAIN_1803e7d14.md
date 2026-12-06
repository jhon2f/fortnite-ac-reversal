# Devirtualized pseudocode — chain bdll_1803e7d14

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e7d14` |
| seed | `0xc0b452e92280f14b` |
| insns_emulated | `1516` |
| expected_insns | `1288` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1382 |
| raw mem_writes | 1449 |
| stmts after lifting | 2831 |
| constant-only writes before fold | 1750 |
| constant-only writes after fold  | 1750 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 1050 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x21a7efb0532f8e2e
   r13 = 0x3f800000
   rsp = 0x7fff001fef20
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3262 - v3020)
    t2 = (v3272 - v3255)
    t3 = (v3295 + v3287)
    t4 = (v3255 + v3020)
    t5 = (v3358 - v3351)
    t6 = (v3368 + v3360)
    t7 = (v3351 + v3020)
    t8 = (v3418 + v3020)
    t9 = (v3420 + v3411)
   t10 = (v3428 - v2848)
   t11 = (v3496 + v2848)
   t12 = (v3510 * v2955)
   t13 = zext<?>(v3518)
   t14 = zext<?>(v3521)
   t15 = zext<?>(v3529)
   t16 = zext<?>(v3532)
   t17 = (v3575 >> 0x1b)
   t18 = zext<?>(v3597)
   t19 = zext<?>(v3600)
   t20 = zext<?>(v3648)
   t21 = (v3649 << 0x1b)
   t22 = (v3533 | v3659)
   t23 = (v3577 >> 0x36)
   t24 = zext<?>(v3689)
   t25 = zext<?>(v3698)
   t26 = (v3753 << 0x36)
   t27 = (v3666 & v3768)
   t28 = (v3770 | v3761)
   t29 = (v3788 ^ v3786)
   t30 = (v3790 * v3786)
   t31 = (v3801 >> 0x3c)
   t32 = (v3827 >> 0x34)
   t33 = zext<?>(v3838)
   t34 = (v3831 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
   t35 = (v3841 ^ v3797)
   t36 = (v3857 ^ v3855)
   t37 = (v3859 * v3855)
   t38 = (v3870 >> 0x3c)
   t39 = (v3879 >> 0x34)
   t40 = zext<?>(v3892)
   t41 = (v3885 >> (zext<64>(extract<7:0>(v3872)) & 0x3f))
   t42 = (v3848 * v3786)
   t43 = (v3895 ^ v3866)
   t44 = (v3906 * v3855)
   t45 = (v3917 - v3500)
   t46 = (v3927 - v3784)
   t47 = (v3902 ^ v3913)
   t48 = concat(0x0, ((v3961 == 1) ? 0x1 : 0x0))
   t49 = (v3967 ^ v3965)
   t50 = (v3982 * v3965)
   t51 = (v3993 >> 0x3c)
   t52 = (v4002 >> 0x34)
   t53 = zext<?>(v4019)
   t54 = (v4012 >> (zext<64>(extract<7:0>(v3995)) & 0x3f))
   t55 = (v4022 ^ v3989)
   t56 = (v4029 * v3965)
   t57 = (v4036 ^ v3944)
   t58 = concat(0x0, ((v4066 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4072)
   t60 = (v4091 ^ v4089)
   t61 = (v4093 * v4089)
   t62 = (v4104 >> 0x3c)
   t63 = (v4113 >> 0x34)
   t64 = zext<?>(v4124)
   t65 = (v4117 >> (zext<64>(extract<7:0>(v4106)) & 0x3f))
   t66 = (v4127 ^ v4100)
   t67 = (v4134 * v4089)
   t68 = (v4141 ^ v3944)
   t69 = concat(0x0, ((v4160 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4175)
   t71 = (v3929 * v4176)
   t72 = (v4183 + v3919)
   t73 = (v4318 - v4276)
   t74 = (v4320 - v4312)
   t75 = (v4336 + v4328)
   t76 = (v4276 + v4346)
   t77 = (v4348 + v4312)
   t78 = (v4467 - v4460)
   t79 = (v4477 + v4469)
   t80 = (v4460 + v4346)
   t81 = (v4493 + v4489)
   t82 = (v4577 - v4537)
   t83 = (v4579 - v4571)
   t84 = (v4595 + v4587)
   t85 = (v4537 + v4501)
   t86 = (v4605 + v4571)
   t87 = (v4763 * v2955)
   t88 = (v4765 + v2782)
   t89 = (v4777 + 0xfffffffffffffeb0)
   t90 = (v4785 - v4769)
   t91 = (v4801 + v4793)
   t92 = (v4803 * v4176)
   t93 = (v4815 - v4726)
   t94 = (v4817 + v4769)
   t95 = (v4825 - v4833)
   t96 = (v4845 + v4837)
   t97 = (v4847 + v4811)
   t98 = (v4896 - v4889)
   t99 = (v4906 + v4898)
  t100 = (v4933 + v5292)
  t101 = (v5417 >> 0x2b)
  t102 = (v5393 + v5292)
  t103 = (v5419 - v5426)
  t104 = (v5442 + v5434)
  t105 = (v5452 + v5426)
  t106 = (v5454 + v5506)
  t107 = (v7042 ^ v7038)
  t108 = (v7044 * v7038)
  t109 = (v7055 >> 0x3c)
  t110 = (v7064 >> 0x34)
  t111 = zext<?>(v7075)
  t112 = (v7068 >> (zext<64>(extract<7:0>(v7057)) & 0x3f))
  t113 = (v7097 ^ v7095)
  t114 = (v7099 * v7095)
  t115 = (v7110 >> 0x3c)
  t116 = (v7119 >> 0x34)
  t117 = zext<?>(v7130)
  t118 = (v7123 >> (zext<64>(extract<7:0>(v7112)) & 0x3f))
  t119 = (v7078 ^ v7051)
  t120 = (v7140 * v7038)
  t121 = (v7133 ^ v7106)
  t122 = (v7151 * v7095)
  t123 = (v7147 ^ v7158)
  t124 = (v7171 ^ v7169)
  t125 = (v7173 * v7169)
  t126 = (v7184 >> 0x3c)
  t127 = (v7193 >> 0x34)
  t128 = zext<?>(v7204)
  t129 = (v7197 >> (zext<64>(extract<7:0>(v7186)) & 0x3f))
  t130 = (v7214 ^ v7162)
  t131 = (v7207 ^ v7180)
  t132 = (v7223 * v7169)
  t133 = (v7230 ^ v7158)
  t134 = (v7241 ^ v7234)
  t135 = (v7243 | v7216)
  t136 = (v7259 ^ v7257)
  t137 = (v7261 * v7257)
  t138 = (v7272 >> 0x3c)
  t139 = (v7281 >> 0x34)
  t140 = zext<?>(v7292)
  t141 = (v7285 >> (zext<64>(extract<7:0>(v7274)) & 0x3f))
  t142 = (v7295 ^ v7268)
  t143 = (v7302 * v7257)
  t144 = (v7309 ^ v7158)
  t145 = (v7320 ^ v7313)
  t146 = (v7322 | v7250)
  t147 = concat(0x0, ((v7340 == 0) ? 0x1 : 0x0))
  t148 = (v7364 ^ v7362)
  t149 = (v7366 * v7362)
  t150 = (v7377 >> 0x3c)
  t151 = (v7386 >> 0x34)
  t152 = zext<?>(v7399)
  t153 = (v7392 >> (zext<64>(extract<7:0>(v7379)) & 0x3f))
  t154 = (v7402 ^ v7388)
  t155 = (v7416 * v7362)
  t156 = (v7423 ^ v3944)
  t157 = (v7434 - v6784)
  t158 = (v7460 + v7452)
  t159 = (v7691 - v7698)
  t160 = (v7708 + v7700)
  t161 = (v7737 - v7735)
  t162 = (v7735 + v7731)
  t163 = (v7739 - v7731)
  t164 = (v7797 & v3428)
  t165 = (v7948 * v7805)
  t166 = (v7805 - v7954)
  t167 = (v7964 + v7954)
  t168 = (v7950 - v7968)
  t169 = (v7982 * v7954)
  t170 = (v7984 - v7988)
  t171 = (v7988 + v7954)
  t172 = (v7944 - v8012)
  t173 = (v8028 + v8020)
  t174 = (v8038 * v7954)
  t175 = (v8040 - v7988)
  t176 = (v8125 - v8127)
  t177 = (v8137 + v8129)
  t178 = (v8180 - v3449)
  t179 = (v8190 + v8182)
  t180 = (v8234 - v8227)
  t181 = (v8244 + v8236)
  t182 = (v8351 - v8344)
  t183 = (v8361 + v8353)
  t184 = (v8404 * v3020)
  t185 = (v8410 + v8406)
  t186 = (v8788 + v8780)
  t187 = (v9254 * v9252)
  t188 = (v9260 >> 0x20)
  t189 = (v9269 >> 0x3c)
  t190 = (v9262 >> (zext<64>(extract<7:0>(v9271)) & 0x3f))
  t191 = (v9278 ^ v9256)
  t192 = (v9287 * v9252)
  t193 = (v9294 ^ v9250)
  t194 = (v9285 << 0x2b)
  t195 = (v9305 | v9104)
  t196 = (v9333 * v9298)
  t197 = (v9339 ^ v9335)
  t198 = (v9246 << (zext<64>(extract<7:0>(v9341)) & 0x3f))
  t199 = (v9371 * v9298)
  t200 = (v9377 ^ v9250)
  t201 = (v9379 ^ v9373)
  t202 = (v9393 * v9298)
  t203 = (v9399 - v9395)
  t204 = (v9459 * v9457)
  t205 = (v9465 >> 0x20)
  t206 = (v9474 >> 0x3c)
  t207 = (v9467 >> (zext<64>(extract<7:0>(v9476)) & 0x3f))
  t208 = (v9461 ^ v9483)
  t209 = (v9498 * v9457)
  t210 = (v9505 ^ v9455)
  t211 = (v9522 * v9509)
  t212 = (v9528 ^ v9524)
  t213 = (v9518 * v9509)
  t214 = (v9455 ^ v9516)
  t215 = (v9550 ^ v9546)
  t216 = (v9520 * v9509)
  t217 = (v9568 - v9564)
  t218 = (v9681 * v9679)
  t219 = (v9687 >> 0x20)
  t220 = (v9696 >> 0x3c)
  t221 = (v9689 >> (zext<64>(extract<7:0>(v9698)) & 0x3f))
  t222 = (v9705 ^ v9683)
  t223 = (v9712 * v9679)
  t224 = (v9719 ^ v9677)
  t225 = (v9730 * v9723)
  t226 = -(v9732)
  t227 = (v9748 * v9723)
  t228 = -(v9750)
  t229 = (v9766 * v9723)
  t230 = -(v9768)
  t231 = (v9784 * v9723)
  t232 = -(v9786)
  t233 = (v9802 * v9723)
  t234 = (v9808 ^ v9677)
  t235 = (v9810 ^ v9804)
  t236 = (v9824 * v9723)
  t237 = (v9830 - v9826)
  t238 = (v9894 * v9892)
  t239 = (v9900 >> 0x20)
  t240 = (v9909 >> 0x3c)
  t241 = (v9902 >> (zext<64>(extract<7:0>(v9911)) & 0x3f))
  t242 = (v9918 ^ v9896)
  t243 = (v9925 * v9892)
  t244 = (v9932 ^ v9817)
  t245 = (v9943 * v9936)
  t246 = (v9949 ^ v9945)
  t247 = (v9958 * v9936)
  t248 = (v9964 ^ v9960)
  t249 = (v9973 * v9936)
  t250 = (v9979 ^ v9975)
  t251 = extract<63:56>(v2059)
  t252 = extract<55:48>(v2059)
  t253 = extract<47:40>(v2059)
  t254 = extract<39:32>(v2059)
  t255 = extract<31:24>(v2059)
  t256 = extract<23:16>(v2059)
  t257 = extract<15:8>(v2059)
  t258 = extract<63:56>(v2050)
  t259 = extract<55:48>(v2050)
  t260 = extract<47:40>(v2050)
  t261 = extract<39:32>(v2050)
  t262 = extract<31:24>(v2050)
  t263 = extract<23:16>(v2050)
  t264 = extract<15:8>(v2050)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2049)
  t280 = extract<55:48>(v2049)
  t281 = extract<47:40>(v2049)
  t282 = extract<39:32>(v2049)
  t283 = extract<31:24>(v2049)
  t284 = extract<23:16>(v2049)
  t285 = extract<15:8>(v2049)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2247)
  t308 = extract<55:48>(v2247)
  t309 = extract<47:40>(v2247)
  t310 = extract<39:32>(v2247)
  t311 = extract<31:24>(v2247)
  t312 = extract<23:16>(v2247)
  t313 = extract<15:8>(v2247)
  t314 = extract<63:56>(v2058)
  t315 = extract<55:48>(v2058)
  t316 = extract<47:40>(v2058)
  t317 = extract<39:32>(v2058)
  t318 = extract<31:24>(v2058)
  t319 = extract<23:16>(v2058)
  t320 = extract<15:8>(v2058)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2805)
  t336 = extract<55:48>(v2805)
  t337 = extract<47:40>(v2805)
  t338 = extract<39:32>(v2805)
  t339 = extract<31:24>(v2805)
  t340 = extract<23:16>(v2805)
  t341 = extract<15:8>(v2805)
  t342 = extract<63:56>(v2831)
  t343 = extract<55:48>(v2831)
  t344 = extract<47:40>(v2831)
  t345 = extract<39:32>(v2831)
  t346 = extract<31:24>(v2831)
  t347 = extract<23:16>(v2831)
  t348 = extract<15:8>(v2831)
  t349 = extract<63:56>(v2955)
  t350 = extract<55:48>(v2955)
  t351 = extract<47:40>(v2955)
  t352 = extract<39:32>(v2955)
  t353 = extract<31:24>(v2955)
  t354 = extract<23:16>(v2955)
  t355 = extract<15:8>(v2955)
  t356 = extract<63:56>(v2968)
  t357 = extract<55:48>(v2968)
  t358 = extract<47:40>(v2968)
  t359 = extract<39:32>(v2968)
  t360 = extract<31:24>(v2968)
  t361 = extract<23:16>(v2968)
  t362 = extract<15:8>(v2968)
  t363 = extract<63:56>(v2981)
  t364 = extract<55:48>(v2981)
  t365 = extract<47:40>(v2981)
  t366 = extract<39:32>(v2981)
  t367 = extract<31:24>(v2981)
  t368 = extract<23:16>(v2981)
  t369 = extract<15:8>(v2981)
  t370 = extract<63:56>(v3007)
  t371 = extract<55:48>(v3007)
  t372 = extract<47:40>(v3007)
  t373 = extract<39:32>(v3007)
  t374 = extract<31:24>(v3007)
  t375 = extract<23:16>(v3007)
  t376 = extract<15:8>(v3007)
  t377 = extract<63:56>(v3035)
  t378 = extract<55:48>(v3035)
  t379 = extract<47:40>(v3035)
  t380 = extract<39:32>(v3035)
  t381 = extract<31:24>(v3035)
  t382 = extract<23:16>(v3035)
  t383 = extract<15:8>(v3035)
  t384 = extract<63:56>(v3264)
  t385 = extract<55:48>(v3264)
  t386 = extract<47:40>(v3264)
  t387 = extract<39:32>(v3264)
  t388 = extract<31:24>(v3264)
  t389 = extract<23:16>(v3264)
  t390 = extract<15:8>(v3264)
  t391 = extract<63:56>(v3020)
  t392 = extract<55:48>(v3020)
  t393 = extract<47:40>(v3020)
  t394 = extract<39:32>(v3020)
  t395 = extract<31:24>(v3020)
  t396 = extract<23:16>(v3020)
  t397 = extract<15:8>(v3020)
  t398 = extract<63:56>(v3428)
  t399 = extract<55:48>(v3428)
  t400 = extract<47:40>(v3428)
  t401 = extract<39:32>(v3428)
  t402 = extract<31:24>(v3428)
  t403 = extract<23:16>(v3428)
  t404 = extract<15:8>(v3428)
  t405 = extract<31:0>(v3512)
  t406 = (v3518 & 0x7ffffff)
  t407 = (v3529 & 0x7ffffff)
  t408 = extract<63:56>(v3512)
  t409 = extract<55:48>(v3512)
  t410 = extract<47:40>(v3512)
  t411 = extract<39:32>(v3512)
  t412 = extract<31:24>(v3512)
  t413 = extract<23:16>(v3512)
  t414 = extract<15:8>(v3512)
  t415 = extract<31:0>(v3590)
  t416 = (v3597 & 0x7ffffff)
  t417 = extract<31:0>(v3682)
  t418 = (v3648 & 0x7ffffff)
  t419 = extract<31:0>(v3803)
  t420 = extract<31:0>(v3872)
  t421 = (v3937 - v3946)
  t422 = extract<63:56>(v3784)
  t423 = extract<55:48>(v3784)
  t424 = extract<47:40>(v3784)
  t425 = extract<39:32>(v3784)
  t426 = extract<31:24>(v3784)
  t427 = extract<23:16>(v3784)
  t428 = extract<15:8>(v3784)
  t429 = extract<31:0>(v3995)
  t430 = extract<63:56>(v3944)
  t431 = extract<55:48>(v3944)
  t432 = extract<47:40>(v3944)
  t433 = extract<39:32>(v3944)
  t434 = extract<31:24>(v3944)
  t435 = extract<23:16>(v3944)
  t436 = extract<15:8>(v3944)
  t437 = (v4040 - v4058)
  t438 = (extract<31:0>(v4070) & extract<31:0>(v3963))
  t439 = extract<31:24>(v4072)
  t440 = extract<23:16>(v4072)
  t441 = extract<15:8>(v4072)
  t442 = extract<7:0>(v4072)
  t443 = extract<31:0>(v4106)
  t444 = (v4145 - v4152)
  t445 = ((v4160 == 1) ? 0x1 : 0x0)
  t446 = extract<31:0>(v4164)
  t447 = (v4072 & extract<31:0>(v4164))
  t448 = extract<63:56>(v5294)
  t449 = extract<55:48>(v5294)
  t450 = extract<47:40>(v5294)
  t451 = extract<39:32>(v5294)
  t452 = extract<31:24>(v5294)
  t453 = extract<23:16>(v5294)
  t454 = extract<15:8>(v5294)
  t455 = extract<63:56>(v5510)
  t456 = extract<55:48>(v5510)
  t457 = extract<47:40>(v5510)
  t458 = extract<39:32>(v5510)
  t459 = extract<31:24>(v5510)
  t460 = extract<23:16>(v5510)
  t461 = extract<15:8>(v5510)
  t462 = extract<31:0>(v7057)
  t463 = extract<31:0>(v7112)
  t464 = extract<31:0>(v7186)
  t465 = extract<31:0>(v7274)
  t466 = extract<31:0>(v7379)
  t467 = extract<63:56>(v7767)
  t468 = extract<55:48>(v7767)
  t469 = extract<47:40>(v7767)
  t470 = extract<39:32>(v7767)
  t471 = extract<31:24>(v7767)
  t472 = extract<23:16>(v7767)
  t473 = extract<15:8>(v7767)
  t474 = extract<63:56>(v8104)
  t475 = extract<55:48>(v8104)
  t476 = extract<47:40>(v8104)
  t477 = extract<39:32>(v8104)
  t478 = extract<31:24>(v8104)
  t479 = extract<23:16>(v8104)
  t480 = extract<15:8>(v8104)
  t481 = extract<63:56>(v9130)
  t482 = extract<55:48>(v9130)
  t483 = extract<47:40>(v9130)
  t484 = extract<39:32>(v9130)
  t485 = extract<31:24>(v9130)
  t486 = extract<23:16>(v9130)
  t487 = extract<15:8>(v9130)
  t488 = extract<63:56>(v9088)
  t489 = extract<55:48>(v9088)
  t490 = extract<47:40>(v9088)
  t491 = extract<39:32>(v9088)
  t492 = extract<31:24>(v9088)
  t493 = extract<23:16>(v9088)
  t494 = extract<15:8>(v9088)
  t495 = extract<63:56>(v9122)
  t496 = extract<55:48>(v9122)
  t497 = extract<47:40>(v9122)
  t498 = extract<39:32>(v9122)
  t499 = extract<31:24>(v9122)
  t500 = extract<23:16>(v9122)
  t501 = extract<15:8>(v9122)
  t502 = extract<63:56>(v9364)
  t503 = extract<55:48>(v9364)
  t504 = extract<47:40>(v9364)
  t505 = extract<39:32>(v9364)
  t506 = extract<31:24>(v9364)
  t507 = extract<23:16>(v9364)
  t508 = extract<15:8>(v9364)
  t509 = (v9409 - v9530)
  t510 = extract<63:56>(v9312)
  t511 = extract<55:48>(v9312)
  t512 = extract<47:40>(v9312)
  t513 = extract<39:32>(v9312)
  t514 = extract<31:24>(v9312)
  t515 = extract<23:16>(v9312)
  t516 = extract<15:8>(v9312)
  t517 = extract<63:56>(v9298)
  t518 = extract<55:48>(v9298)
  t519 = extract<47:40>(v9298)
  t520 = extract<39:32>(v9298)
  t521 = extract<31:24>(v9298)
  t522 = extract<23:16>(v9298)
  t523 = extract<15:8>(v9298)
  t524 = extract<63:56>(v9588)
  t525 = extract<55:48>(v9588)
  t526 = extract<47:40>(v9588)
  t527 = extract<39:32>(v9588)
  t528 = extract<31:24>(v9588)
  t529 = extract<23:16>(v9588)
  t530 = extract<15:8>(v9588)
  t531 = extract<63:56>(v9250)
  t532 = extract<55:48>(v9250)
  t533 = extract<47:40>(v9250)
  t534 = extract<39:32>(v9250)
  t535 = extract<31:24>(v9250)
  t536 = extract<23:16>(v9250)
  t537 = extract<15:8>(v9250)
  t538 = extract<63:56>(v9675)
  t539 = extract<55:48>(v9675)
  t540 = extract<47:40>(v9675)
  t541 = extract<39:32>(v9675)
  t542 = extract<31:24>(v9675)
  t543 = extract<23:16>(v9675)
  t544 = extract<15:8>(v9675)
  t545 = extract<63:56>(v9677)
  t546 = extract<55:48>(v9677)
  t547 = extract<47:40>(v9677)
  t548 = extract<39:32>(v9677)
  t549 = extract<31:24>(v9677)
  t550 = extract<23:16>(v9677)
  t551 = extract<15:8>(v9677)
  t552 = (v9966 & v9951)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180cdf9b9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18164ef32: mov rbp, rsp
    rbp = v2770;

    // 0x18164ef3c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18164ef47: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18164ef53: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18164ef5f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18164ef6b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18164ef73: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18164ef82: mov rax, r11
    rax = v2848;

    // 0x18164ef85: sub rax, rdx
    rax = v2850;

    // 0x18164ef9b: mov rdi, rsi
    rdi = v2877;

    // 0x18164efb5: mov rbx, rsi
    rbx = v2909;

    // 0x18164efd9: mov r10, rcx
    r10 = v2947;

    // 0x18164efdc: mov r9, qword ptr [r12 + 0x80]
    r9 = v2049;

    // 0x18164efeb: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18164effa: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18164f009: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18164f015: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18164f024: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18164f03b: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18164f086: mov rdi, rdx
    rdi = v2844;

    // 0x18164f097: mov r8, rdx
    r8 = v3146;

    // 0x18164f09e: or rax, r8
    rax = v3113;

    // 0x18164f0a1: mov r8, rdi
    r8 = v3120;

    // 0x18164f0ca: or rdx, rax
    rdx = v3205;

    // 0x18164f0cd: mov rax, r11
    rax = v2848;

    // 0x18164f0e8: mov rdx, r11
    rdx = v2848;

    // 0x18164f0eb: sub rdx, rsi
    rdx = t1;

    // 0x18164f0ee: mov rcx, rdx
    rcx = v3264;

    // 0x18164f0f1: mov r8, rdx
    r8 = v3264;

    // 0x18164f0f8: sub rcx, rax
    rcx = t2;

    // 0x18164f105: add rdx, rcx
    rdx = t3;

    // 0x18164f110: add rax, rsi
    rax = t4;

    // 0x18164f113: add rax, rdx
    rax = v3320;

    // 0x18164f131: mov rax, r8
    rax = v3274;

    // 0x18164f134: sub rax, rcx
    rax = t5;

    // 0x18164f141: add rdx, rax
    rdx = t6;

    // 0x18164f148: add rcx, rsi
    rcx = t7;

    // 0x18164f14f: add rcx, rdx
    rcx = v3382;

    // 0x18164f169: add r15, rsi
    r15 = t8;

    // 0x18164f16c: add r15, rax
    r15 = t9;

    // 0x18164f19e: sub r15, r11
    r15 = t10;

    // 0x18164f1a1: imul r15, rbx
    r15 = v3488;

    // 0x18164f1a5: add r15, r11
    r15 = t11;

    // 0x18164f1b6: imul r8, r9
    r8 = t12;

    // 0x18164f1bf: mov r9d, r8d
    r9 = t13;

    // 0x18164f1c2: and r9d, edx
    r9 = t14;

    // 0x18164f1c5: lea eax, [rdi + r8]
    rax = t15;

    // 0x18164f1c9: and eax, edx
    rax = t16;

    // 0x18164f1d0: mov rdx, rdi
    rdx = v3120;

    // 0x18164f1d3: mov r11, rdi
    r11 = v3120;

    // 0x18164f1e5: mov r12, r8
    r12 = v3512;

    // 0x18164f1e8: mov rdi, r8
    rdi = v3512;

    // 0x18164f1ef: shr r12, 0x1b
    r12 = t17;

    // 0x18164f1f3: mov r8d, r12d
    r8 = t18;

    // 0x18164f1f6: and r8d, esi
    r8 = t19;

    // 0x18164f217: add r12d, edx
    r12 = t20;

    // 0x18164f21a: mov ecx, r12d
    rcx = t20;

    // 0x18164f21d: shl r12, 0x1b
    r12 = t21;

    // 0x18164f221: or rax, r12
    rax = t22;

    // 0x18164f224: mov r9, r11
    r9 = v3544;

    // 0x18164f22b: shr rdi, 0x36
    rdi = t23;

    // 0x18164f22f: add edi, r9d
    rdi = t24;

    // 0x18164f232: and ecx, ebx
    rcx = t25;

    // 0x18164f24e: add ecx, edi
    rcx = t24;

    // 0x18164f250: shl rcx, 0x36
    rcx = t26;

    // 0x18164f25e: and rax, rdx
    rax = t27;

    // 0x18164f261: or rax, rcx
    rax = t28;

    // 0x18164f264: mov rsi, rax
    rsi = v3777;

    // 0x18164f271: mov r9, rax
    r9 = v3777;

    // 0x18164f274: xor r9, r8
    r9 = t29;

    // 0x18164f277: imul r9, r8
    r9 = t30;

    // 0x18164f27b: mov rdx, r9
    rdx = v3797;

    // 0x18164f27e: shr rdx, 0x3c
    rdx = t31;

    // 0x18164f28b: mov rax, r9
    rax = v3797;

    // 0x18164f290: shr rax, cl
    rax = t32;

    // 0x18164f293: mov ecx, edx
    rcx = t33;

    // 0x18164f295: shr rax, cl
    rax = t34;

    // 0x18164f298: xor rax, r9
    rax = t35;

    // 0x18164f2a5: mov r12, rsi
    r12 = v3784;

    // 0x18164f2a8: xor r12, r10
    r12 = t36;

    // 0x18164f2ab: imul r12, r10
    r12 = t37;

    // 0x18164f2af: mov rdx, r12
    rdx = v3866;

    // 0x18164f2b2: shr rdx, 0x3c
    rdx = t38;

    // 0x18164f2b6: mov rdi, r12
    rdi = v3866;

    // 0x18164f2be: shr rdi, cl
    rdi = t39;

    // 0x18164f2c1: mov ecx, edx
    rcx = t40;

    // 0x18164f2c3: shr rdi, cl
    rdi = t41;

    // 0x18164f2c6: imul rax, r8
    rax = t42;

    // 0x18164f2ca: xor rdi, r12
    rdi = t43;

    // 0x18164f2cd: imul rdi, r10
    rdi = t44;

    // 0x18164f2d1: mov r14, rsi
    r14 = v3784;

    // 0x18164f2d4: sub r14, r15
    r14 = t45;

    // 0x18164f2de: sub r8, rsi
    r8 = t46;

    // 0x18164f2e1: xor rax, rdi
    rax = t47;

    // 0x18164f2e4: mov rbx, rdi
    rbx = v3913;

    // 0x18164f2f7: sete r12b
    r12 = t48;

    // 0x18164f305: mov rax, rsi
    rax = v3784;

    // 0x18164f308: mov rdi, rsi
    rdi = v3784;

    // 0x18164f30f: xor rax, r11
    rax = t49;

    // 0x18164f312: imul rax, r11
    rax = t50;

    // 0x18164f316: mov rsi, rax
    rsi = v3989;

    // 0x18164f319: shr rsi, 0x3c
    rsi = t51;

    // 0x18164f31d: mov rdx, rax
    rdx = v3989;

    // 0x18164f32a: shr rdx, cl
    rdx = t52;

    // 0x18164f32d: mov ecx, esi
    rcx = t53;

    // 0x18164f32f: shr rdx, cl
    rdx = t54;

    // 0x18164f332: xor rdx, rax
    rdx = t55;

    // 0x18164f335: imul rdx, r11
    rdx = t56;

    // 0x18164f339: xor rdx, rbx
    rdx = t57;

    // 0x18164f355: sete al
    rax = t58;

    // 0x18164f358: and eax, r12d
    rax = t59;

    // 0x18164f35b: mov r9d, eax
    r9 = t59;

    // 0x18164f36b: mov rsi, rdi
    rsi = v3969;

    // 0x18164f36e: xor rsi, rax
    rsi = t60;

    // 0x18164f371: imul rsi, rax
    rsi = t61;

    // 0x18164f375: mov rdx, rsi
    rdx = v4100;

    // 0x18164f378: shr rdx, 0x3c
    rdx = t62;

    // 0x18164f37c: mov rdi, rsi
    rdi = v4100;

    // 0x18164f382: shr rdi, cl
    rdi = t63;

    // 0x18164f385: mov ecx, edx
    rcx = t64;

    // 0x18164f387: shr rdi, cl
    rdi = t65;

    // 0x18164f38a: xor rdi, rsi
    rdi = t66;

    // 0x18164f38d: imul rdi, rax
    rdi = t67;

    // 0x18164f391: xor rdi, rbx
    rdi = t68;

    // 0x18164f3a6: sete al
    rax = t69;

    // 0x18164f3ac: mov ecx, r9d
    rcx = t59;

    // 0x18164f3af: and ecx, eax
    rcx = t70;

    // 0x18164f3b1: imul r8, rcx
    r8 = t71;

    // 0x18164f3b5: add r8, r14
    r8 = t72;

    // 0x18164f3b8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2877;

    // 0x18164f3c0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3087;

    // 0x18164f3c4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3061;

    // 0x18164f3c8: sub rsi, rdi
    rsi = v4201;

    // 0x18164f3cb: mov rax, qword ptr [rbp - 0x40]
    rax = v3048;

    // 0x18164f3cf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3074;

    // 0x18164f3d3: sbb rdx, rax
    rdx = v4215;

    // 0x18164f3de: add rsi, rdi
    rsi = v4203;

    // 0x18164f422: mov r9, qword ptr [rbp - 0x18]
    r9 = v2909;

    // 0x18164f426: imul rsi, r9
    rsi = v4302;

    // 0x18164f42a: mov r10, qword ptr [rbp - 0x48]
    r10 = v3264;

    // 0x18164f42e: mov rdx, r10
    rdx = v4316;

    // 0x18164f431: sub rdx, rax
    rdx = t73;

    // 0x18164f434: sub rdx, rsi
    rdx = t74;

    // 0x18164f441: add rdi, rdx
    rdi = t75;

    // 0x18164f444: mov r8, qword ptr [rbp - 0x70]
    r8 = v3020;

    // 0x18164f448: add rax, r8
    rax = t76;

    // 0x18164f44b: add rax, rsi
    rax = t77;

    // 0x18164f452: add rax, rdi
    rax = v4356;

    // 0x18164f493: imul rdi, r9
    rdi = v4415;

    // 0x18164f4b5: mov rdx, r10
    rdx = v4316;

    // 0x18164f4b8: sub rdx, rax
    rdx = t78;

    // 0x18164f4c5: add rsi, rdx
    rsi = t79;

    // 0x18164f4c8: mov rdi, r9
    rdi = v4310;

    // 0x18164f4cb: imul rsi, r9
    rsi = v4479;

    // 0x18164f4cf: add rax, r8
    rax = t80;

    // 0x18164f4d2: mov r9, r8
    r9 = v4346;

    // 0x18164f4d5: add rax, rsi
    rax = t81;

    // 0x18164f51f: imul rsi, rdi
    rsi = v4563;

    // 0x18164f523: mov r8, rdi
    r8 = v4487;

    // 0x18164f526: mov rdx, r10
    rdx = v4316;

    // 0x18164f529: sub rdx, rax
    rdx = t82;

    // 0x18164f52c: sub rdx, rsi
    rdx = t83;

    // 0x18164f539: add rdi, rdx
    rdi = t84;

    // 0x18164f53c: add rax, r9
    rax = t85;

    // 0x18164f53f: add rax, rsi
    rax = t86;

    // 0x18164f546: add rax, rdi
    rax = v4613;

    // 0x18164f587: imul rdi, r8
    rdi = v4672;

    // 0x18164f58b: mov r9, r8
    r9 = v4575;

    // 0x18164f5e1: imul rsi, qword ptr [rbp - 0x98]
    rsi = t87;

    // 0x18164f5ed: add rsi, rbp
    rsi = t88;

    // 0x18164f5f0: add rsi, -0x150
    rsi = t89;

    // 0x18164f5f7: sub rsi, rdx
    rsi = t90;

    // 0x18164f604: add r8, rsi
    r8 = t91;

    // 0x18164f607: imul r8, rcx
    r8 = t92;

    // 0x18164f60b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3512;

    // 0x18164f60f: sub rcx, rax
    rcx = t93;

    // 0x18164f612: add rcx, rdx
    rcx = t94;

    // 0x18164f615: imul rdi, r9
    rdi = v4746;

    // 0x18164f619: sub rcx, rdi
    rcx = t95;

    // 0x18164f626: add rsi, rcx
    rsi = t96;

    // 0x18164f629: add rsi, r8
    rsi = t97;

    // 0x18164f651: mov rax, r10
    rax = v4316;

    // 0x18164f654: sub rax, rcx
    rax = t98;

    // 0x18164f661: add rsi, rax
    rsi = t99;

    // 0x18164f684: mov r9, r8
    r9 = v4885;

    // 0x18164f68e: mov rsi, r9
    rsi = v4952;

    // 0x18164f69e: mov r11, r9
    r11 = v4952;

    // 0x18164f6bc: mov r9, r8
    r9 = v4885;

    // 0x18164f6c6: mov rsi, r9
    rsi = v5024;

    // 0x18164f6cd: mov r10, r9
    r10 = v5024;

    // 0x18164f6fb: mov r9, r8
    r9 = v4885;

    // 0x18164f705: mov rsi, r9
    rsi = v5095;

    // 0x18164f70c: mov r10, r9
    r10 = v5095;

    // 0x18164f75f: mov r14, r8
    r14 = v4885;

    // 0x18164f769: mov rsi, r14
    rsi = v5209;

    // 0x18164f770: mov r15, r14
    r15 = v5209;

    // 0x18164f7a3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3020;

    // 0x18164f7a7: lea r9, [rax + rsi]
    r9 = t100;

    // 0x18164f7ba: lea rcx, [rdx + rdi]
    rcx = v5172;

    // 0x18164f7be: sub rax, rdx
    rax = v5315;

    // 0x18164f7c1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2909;

    // 0x18164f7c5: imul rax, rdi
    rax = v5329;

    // 0x18164f7f7: mov rax, qword ptr [rbp - 0x90]
    rax = v3428;

    // 0x18164f7fe: shr rax, cl
    rax = t101;

    // 0x18164f801: add rdx, rsi
    rdx = t102;

    // 0x18164f804: sub rax, rdx
    rax = t103;

    // 0x18164f811: add r9, rax
    r9 = t104;

    // 0x18164f81e: add r14, rdx
    r14 = t105;

    // 0x18164f82b: mov rsi, r8
    rsi = v4885;

    // 0x18164f835: mov rax, rsi
    rax = v5473;

    // 0x18164f83c: mov rdx, rsi
    rdx = v5473;

    // 0x18164f849: imul r9, rdi
    r9 = v5444;

    // 0x18164f84d: add r14, r9
    r14 = t106;

    // 0x18164f864: mov r9, r8
    r9 = v4885;

    // 0x18164f86e: mov rsi, r9
    rsi = v5547;

    // 0x18164f875: mov r11, r9
    r11 = v5547;

    // 0x18164f8a0: mov r9, r8
    r9 = v4885;

    // 0x18164f8aa: mov rsi, r9
    rsi = v5612;

    // 0x18164f8b1: mov rdx, r9
    rdx = v5612;

    // 0x18164f8df: mov r10, r8
    r10 = v4885;

    // 0x18164f8e9: mov rsi, r10
    rsi = v5683;

    // 0x18164f8f0: mov r11, r10
    r11 = v5683;

    // 0x18164f932: mov r9, r8
    r9 = v4885;

    // 0x18164f940: mov rsi, r9
    rsi = v5789;

    // 0x18164f947: mov r10, r9
    r10 = v5789;

    // 0x18164f954: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4916;

    // 0x18164f958: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5294;

    // 0x18164f97c: mov r10, rcx
    r10 = v5868;

    // 0x18164f990: mov rsi, r8
    rsi = v5881;

    // 0x18164f997: mov r9, r8
    r9 = v5881;

    // 0x18164f9a4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5353;

    // 0x18164f9af: mov rbx, r10
    rbx = v5927;

    // 0x18164f9c0: mov r11, r9
    r11 = v5958;

    // 0x18164f9cd: mov r10, qword ptr [rbp - 0x68]
    r10 = v3120;

    // 0x18164f9d1: mov r8, r10
    r8 = v5969;

    // 0x18164f9d4: xor r8, rax
    r8 = v5967;

    // 0x18164f9db: mov rsi, r8
    rsi = v5980;

    // 0x18164f9e2: mov r15, qword ptr [rbp - 0x60]
    r15 = v2846;

    // 0x18164f9ef: mov rdi, r8
    rdi = v5980;

    // 0x18164fa0d: mov r9, r10
    r9 = v5969;

    // 0x18164fa10: xor r9, r8
    r9 = v6043;

    // 0x18164fa17: mov rsi, r9
    rsi = v6054;

    // 0x18164fa1e: mov rax, r9
    rax = v6054;

    // 0x18164fa42: mov r12, rcx
    r12 = v6107;

    // 0x18164fa56: mov r8, r10
    r8 = v5969;

    // 0x18164fa59: xor r8, rdi
    r8 = v6127;

    // 0x18164fa60: mov rsi, r8
    rsi = v6138;

    // 0x18164fa67: mov r9, r8
    r9 = v6138;

    // 0x18164fa8b: mov r8, rcx
    r8 = v6191;

    // 0x18164fa95: sub r11, r13
    r11 = v5965;

    // 0x18164fab0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2909;

    // 0x18164facf: sub rdi, r9
    rdi = v6279;

    // 0x18164fad9: imul rdi, rcx
    rdi = v6281;

    // 0x18164fadd: mov rcx, r12
    rcx = v6114;

    // 0x18164faf3: mov r11, r10
    r11 = v5969;

    // 0x18164faf6: mov r9, r10
    r9 = v5969;

    // 0x18164faf9: xor r9, r8
    r9 = v6324;

    // 0x18164fb00: mov rsi, r9
    rsi = v6337;

    // 0x18164fb07: mov r10, r9
    r10 = v6337;

    // 0x18164fb40: mov r10, rsi
    r10 = v6414;

    // 0x18164fb54: mov r9, r11
    r9 = v6326;

    // 0x18164fb57: xor r9, r8
    r9 = v6434;

    // 0x18164fb5e: mov rsi, r9
    rsi = v6445;

    // 0x18164fb65: mov r11, r9
    r11 = v6445;

    // 0x18164fb7c: sub r11, r13
    r11 = v6489;

    // 0x18164fb86: mov rcx, r11
    rcx = v6496;

    // 0x18164fb89: sub rcx, r14
    rcx = v6515;

    // 0x18164fbaa: mov r12, qword ptr [rbp - 0x40]
    r12 = v4885;

    // 0x18164fbae: mov rsi, r12
    rsi = v6549;

    // 0x18164fbb8: mov rdx, rsi
    rdx = v6560;

    // 0x18164fbbf: mov r8, rsi
    r8 = v6560;

    // 0x18164fbcf: add rax, rdi
    rax = v6302;

    // 0x18164fbd2: mov r13, rax
    r13 = v6595;

    // 0x18164fbdf: mov r10, r12
    r10 = v6549;

    // 0x18164fbe9: mov rdx, r10
    rdx = v6616;

    // 0x18164fbf0: mov rax, r10
    rax = v6616;

    // 0x18164fbfa: shr rax, cl
    rax = v6633;

    // 0x18164fc18: mov rdi, r12
    rdi = v6549;

    // 0x18164fc22: mov rdx, rdi
    rdx = v6689;

    // 0x18164fc29: mov r10, rdi
    r10 = v6689;

    // 0x18164fc5d: mov r9, qword ptr [rbp - 0x38]
    r9 = v2877;

    // 0x18164fc64: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6255;

    // 0x18164fc68: mov r11, r13
    r11 = v6603;

    // 0x18164fc72: add rdi, r13
    rdi = v6603;

    // 0x18164fca3: mov r8, r12
    r8 = v6549;

    // 0x18164fcad: mov rdx, r8
    rdx = v6850;

    // 0x18164fcb4: mov r10, r8
    r10 = v6850;

    // 0x18164fcf7: mov rdi, r12
    rdi = v6549;

    // 0x18164fd01: mov rdx, rdi
    rdx = v6953;

    // 0x18164fd08: mov r15, rdi
    r15 = v6953;

    // 0x18164fd1f: sub r15, qword ptr [rbp - 0x30]
    r15 = v6997;

    // 0x18164fd23: mov rsi, r15
    rsi = v7004;

    // 0x18164fd29: sub rsi, r14
    rsi = v7014;

    // 0x18164fd2c: sub rsi, r13
    rsi = v7022;

    // 0x18164fd39: mov r12, qword ptr [rbp - 0x100]
    r12 = v2805;

    // 0x18164fd40: mov rdx, r12
    rdx = v7040;

    // 0x18164fd43: xor rdx, r9
    rdx = t107;

    // 0x18164fd46: imul rdx, r9
    rdx = t108;

    // 0x18164fd4a: mov rax, rdx
    rax = v7051;

    // 0x18164fd4d: shr rax, 0x3c
    rax = t109;

    // 0x18164fd51: mov r8, rdx
    r8 = v7051;

    // 0x18164fd56: shr r8, cl
    r8 = t110;

    // 0x18164fd59: mov ecx, eax
    rcx = t111;

    // 0x18164fd5b: shr r8, cl
    r8 = t112;

    // 0x18164fd75: mov rsi, r12
    rsi = v7040;

    // 0x18164fd78: xor rsi, r10
    rsi = t113;

    // 0x18164fd7b: imul rsi, r10
    rsi = t114;

    // 0x18164fd7f: mov r11, rsi
    r11 = v7106;

    // 0x18164fd82: shr r11, 0x3c
    r11 = t115;

    // 0x18164fd86: mov rdi, rsi
    rdi = v7106;

    // 0x18164fd8b: shr rdi, cl
    rdi = t116;

    // 0x18164fd8e: mov ecx, r11d
    rcx = t117;

    // 0x18164fd91: shr rdi, cl
    rdi = t118;

    // 0x18164fd94: xor r8, rdx
    r8 = t119;

    // 0x18164fd97: imul r8, r9
    r8 = t120;

    // 0x18164fd9b: xor rdi, rsi
    rdi = t121;

    // 0x18164fd9e: imul rdi, r10
    rdi = t122;

    // 0x18164fda2: xor r8, rdi
    r8 = t123;

    // 0x18164fdaf: mov r9, r12
    r9 = v7040;

    // 0x18164fdb2: xor r9, rsi
    r9 = t124;

    // 0x18164fdb5: imul r9, rsi
    r9 = t125;

    // 0x18164fdb9: mov rdx, r9
    rdx = v7180;

    // 0x18164fdbc: shr rdx, 0x3c
    rdx = t126;

    // 0x18164fdc0: mov r10, r9
    r10 = v7180;

    // 0x18164fdc5: shr r10, cl
    r10 = t127;

    // 0x18164fdc8: mov ecx, edx
    rcx = t128;

    // 0x18164fdca: shr r10, cl
    r10 = t129;

    // 0x18164fdd7: xor rcx, r8
    rcx = t130;

    // 0x18164fdda: xor r10, r9
    r10 = t131;

    // 0x18164fddd: imul r10, rsi
    r10 = t132;

    // 0x18164fde1: xor r10, rdi
    r10 = t133;

    // 0x18164fdee: xor rsi, r10
    rsi = t134;

    // 0x18164fdf1: or rsi, rcx
    rsi = t135;

    // 0x18164fdfe: mov r9, r12
    r9 = v7040;

    // 0x18164fe01: xor r9, r8
    r9 = t136;

    // 0x18164fe04: imul r9, r8
    r9 = t137;

    // 0x18164fe08: mov rdx, r9
    rdx = v7268;

    // 0x18164fe0b: shr rdx, 0x3c
    rdx = t138;

    // 0x18164fe0f: mov r10, r9
    r10 = v7268;

    // 0x18164fe14: shr r10, cl
    r10 = t139;

    // 0x18164fe17: mov ecx, edx
    rcx = t140;

    // 0x18164fe19: shr r10, cl
    r10 = t141;

    // 0x18164fe1c: xor r10, r9
    r10 = t142;

    // 0x18164fe1f: imul r10, r8
    r10 = t143;

    // 0x18164fe23: xor r10, rdi
    r10 = t144;

    // 0x18164fe30: xor rcx, r10
    rcx = t145;

    // 0x18164fe33: mov r8, qword ptr [rbp - 0x18]
    r8 = v6924;

    // 0x18164fe3b: or rcx, rsi
    rcx = t146;

    // 0x18164fe43: setne cl
    rcx = t147;

    // 0x18164fe4c: mov r10, rcx
    r10 = v7353;

    // 0x18164fe59: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3784;

    // 0x18164fe5d: xor rcx, rsi
    rcx = t148;

    // 0x18164fe60: imul rcx, rsi
    rcx = t149;

    // 0x18164fe64: mov rdx, rcx
    rdx = v7373;

    // 0x18164fe67: shr rdx, 0x3c
    rdx = t150;

    // 0x18164fe6b: mov rdi, rcx
    rdi = v7373;

    // 0x18164fe6e: mov r9, rcx
    r9 = v7373;

    // 0x18164fe73: shr rdi, cl
    rdi = t151;

    // 0x18164fe76: mov ecx, edx
    rcx = t152;

    // 0x18164fe78: shr rdi, cl
    rdi = t153;

    // 0x18164fe7f: xor rdi, r9
    rdi = t154;

    // 0x18164fe82: imul rdi, rsi
    rdi = t155;

    // 0x18164fe86: xor rdi, qword ptr [rbp - 0xe8]
    rdi = t156;

    // 0x18164fe8d: mov rcx, rdi
    rcx = v7427;

    // 0x18164fe90: sub rcx, qword ptr [rbp - 0x10]
    rcx = t157;

    // 0x18164fe94: sub rcx, r13
    rcx = v7436;

    // 0x18164fe97: sub rcx, rax
    rcx = v7444;

    // 0x18164fea4: add rdx, rcx
    rdx = t158;

    // 0x18164fea7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x18164feae: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5747;

    // 0x18164feb2: add rcx, rsi
    rcx = v7470;

    // 0x18164feb9: add r14, rcx
    r14 = v7474;

    // 0x18164fec3: add r14, r13
    r14 = v7501;

    // 0x18164fec6: add r14, rax
    r14 = v7509;

    // 0x18164fede: add rax, rdx
    rax = v7527;

    // 0x18164fee1: mov r9, rax
    r9 = v7550;

    // 0x18164fee8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6390;

    // 0x18164fef6: mov rax, qword ptr [rbp - 0x60]
    rax = v2846;

    // 0x18164fefe: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3120;

    // 0x18164ff02: sub r12, rsi
    r12 = v7040;

    // 0x18164ff18: mov r11, qword ptr [rbp - 0x88]
    r11 = v2673;

    // 0x18164ff22: mov rcx, r10
    rcx = v7409;

    // 0x18164ff25: or rcx, qword ptr [rbp - 0x48]
    rcx = v6813;

    // 0x18164ff29: or rcx, r8
    rcx = v7329;

    // 0x18164ff2f: or rbx, rcx
    rbx = v7650;

    // 0x18164ff36: add r12, rsi
    r12 = v7586;

    // 0x18164ff4a: mov r10, qword ptr [rbp - 0x110]
    r10 = v2831;

    // 0x18164ff51: sub rdx, r10
    rdx = t159;

    // 0x18164ff5e: add r9, rdx
    r9 = t160;

    // 0x18164ff61: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6414;

    // 0x18164ff68: mov rsi, r13
    rsi = v7718;

    // 0x18164ff6b: mov r8, qword ptr [rbp - 0x20]
    r8 = v6289;

    // 0x18164ff6f: or rsi, r8
    rsi = v7722;

    // 0x18164ff72: imul r9, rsi
    r9 = v7710;

    // 0x18164ff76: mov rdx, r10
    rdx = v7698;

    // 0x18164ff79: mov r10, qword ptr [rbp - 0x80]
    r10 = v3512;

    // 0x18164ff7d: sub r10, rdx
    r10 = t161;

    // 0x18164ff80: add rdx, r9
    rdx = t162;

    // 0x18164ff83: sub r10, r9
    r10 = t163;

    // 0x18164ff8a: add r10, rdx
    r10 = v7747;

    // 0x18164ffab: and r14, qword ptr [rbp - 0x90]
    r14 = t164;

    // 0x18164ffbc: mov r12, qword ptr [rbp - 0x40]
    r12 = v4885;

    // 0x18164ffc0: mov r11, r12
    r11 = v7814;

    // 0x18164ffca: mov rdx, r11
    rdx = v7825;

    // 0x18164ffd1: mov r9, r11
    r9 = v7825;

    // 0x18164fff2: mov r11, r12
    r11 = v7814;

    // 0x18164fffc: mov rdx, r11
    rdx = v7882;

    // 0x181650003: mov r12, r11
    r12 = v7882;

    // 0x18165003f: imul rcx, r14
    rcx = t165;

    // 0x181650043: mov r11, qword ptr [rbp - 0x98]
    r11 = v2955;

    // 0x18165004a: sub r14, r11
    r14 = t166;

    // 0x18165004d: imul r14, r8
    r14 = v7956;

    // 0x181650051: lea rdx, [r14 + r11]
    rdx = t167;

    // 0x181650055: sub rcx, rdx
    rcx = t168;

    // 0x181650066: imul r12, r11
    r12 = t169;

    // 0x18165006a: add r14, rcx
    r14 = v7964;

    // 0x18165006d: sub r12, r14
    r12 = t170;

    // 0x181650070: mov rax, qword ptr [rbp - 0x48]
    rax = v6813;

    // 0x181650078: lea r10, [r14 + r11]
    r10 = t171;

    // 0x18165007c: add r10, r12
    r10 = v8010;

    // 0x18165007f: sub r9, r10
    r9 = t172;

    // 0x18165008c: add r10, r9
    r10 = t173;

    // 0x181650099: imul r9, r11
    r9 = t174;

    // 0x18165009d: sub r9, r14
    r9 = t175;

    // 0x1816500a0: add rcx, rdx
    rcx = v7968;

    // 0x1816500a3: sub r9, r12
    r9 = v8044;

    // 0x1816500a6: add rcx, r12
    rcx = v8052;

    // 0x1816500a9: mov r11, qword ptr [rbp - 0x18]
    r11 = v6924;

    // 0x1816500b1: sub r9, r10
    r9 = v8060;

    // 0x1816500b4: add rcx, r10
    rcx = v8068;

    // 0x1816500b7: mov r8, qword ptr [rbp - 0x58]
    r8 = v7409;

    // 0x1816500bf: add rcx, r9
    rcx = v8090;

    // 0x1816500c2: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x1816500d1: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2968;

    // 0x1816500d8: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4387;

    // 0x1816500df: sub rdx, r9
    rdx = t176;

    // 0x1816500ec: add rcx, rdx
    rcx = t177;

    // 0x181650100: add rdx, rcx
    rdx = v8149;

    // 0x18165010b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2981;

    // 0x181650112: sub rdx, qword ptr [rbp - 0x118]
    rdx = t178;

    // 0x181650123: add rcx, rdx
    rcx = t179;

    // 0x18165012a: add rcx, qword ptr [rbp - 0x108]
    rcx = v3469;

    // 0x181650143: mov r10, qword ptr [rbp - 0x60]
    r10 = v2846;

    // 0x18165014a: mov r9, qword ptr [rbp - 0x130]
    r9 = v3007;

    // 0x181650151: sub r9, rcx
    r9 = t180;

    // 0x18165015e: add rdx, r9
    rdx = t181;

    // 0x181650172: add r9, rdx
    r9 = v8256;

    // 0x18165017d: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3022;

    // 0x181650184: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4644;

    // 0x1816501ac: add rdx, rcx
    rdx = v8311;

    // 0x1816501c4: mov r9, qword ptr [rbp - 0x140]
    r9 = v3035;

    // 0x1816501cb: sub r9, rcx
    r9 = t182;

    // 0x1816501d8: add rdx, r9
    rdx = t183;

    // 0x1816501ec: add r9, rdx
    r9 = v8377;

    // 0x181650201: imul rcx, qword ptr [rbp - 0x70]
    rcx = t184;

    // 0x181650210: add rdx, rcx
    rdx = t185;

    // 0x181650218: mov r9, qword ptr [rbp - 0x68]
    r9 = v3120;

    // 0x18165021c: sub r9, rdx
    r9 = v8424;

    // 0x181650229: add rcx, r9
    rcx = v8434;

    // 0x18165022c: or rsi, rax
    rsi = v7724;

    // 0x18165022f: mov r14, rax
    r14 = v8004;

    // 0x181650232: mov rax, qword ptr [rbp - 0x28]
    rax = v5927;

    // 0x181650236: or rsi, rax
    rsi = v8444;

    // 0x181650239: or rsi, r11
    rsi = v8455;

    // 0x18165023c: or rsi, r8
    rsi = v8462;

    // 0x18165023f: imul rsi, rcx
    rsi = v8436;

    // 0x18165024d: add rcx, rdx
    rcx = v8480;

    // 0x181650270: mov rax, qword ptr [rbp - 0xd8]
    rax = v6496;

    // 0x181650277: sub rax, rdx
    rax = v8523;

    // 0x181650287: mov r10, qword ptr [rbp - 0x40]
    r10 = v4885;

    // 0x18165029a: mov r9, r10
    r9 = v8543;

    // 0x18165029d: mov r11, r10
    r11 = v8543;

    // 0x1816502af: mov r10, r9
    r10 = v8588;

    // 0x1816502b6: or rsi, r10
    rsi = v8549;

    // 0x1816502de: add rcx, rdx
    rcx = v8519;

    // 0x1816502e1: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2792;

    // 0x1816502e8: sub rsi, rcx
    rsi = v8652;

    // 0x1816502f2: add rsi, r10
    rsi = v8677;

    // 0x1816502f5: mov rax, qword ptr [rbp - 0x30]
    rax = v5747;

    // 0x1816502f9: sub rsi, rax
    rsi = v8692;

    // 0x18165030d: sub r15, rcx
    r15 = v7004;

    // 0x181650310: sub r15, rdx
    r15 = v8724;

    // 0x181650320: sub rdi, rcx
    rdi = v7427;

    // 0x181650323: sub rdi, rax
    rdi = v8750;

    // 0x181650326: mov rax, qword ptr [rbp - 0x18]
    rax = v6924;

    // 0x18165032e: sub rdi, rdx
    rdi = v8758;

    // 0x181650331: sub rdi, rsi
    rdi = v8772;

    // 0x18165033e: add r9, rdi
    r9 = t186;

    // 0x181650341: add rcx, qword ptr [rbp - 0x10]
    rcx = v7474;

    // 0x181650345: add rcx, rdx
    rcx = v8798;

    // 0x181650348: add rcx, rsi
    rcx = v8806;

    // 0x18165035c: add rdx, r9
    rdx = v8824;

    // 0x181650367: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2818;

    // 0x18165036e: mov rdx, r11
    rdx = v8667;

    // 0x181650393: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5927;

    // 0x1816503b3: add rsi, rdx
    rsi = v8902;

    // 0x1816503b6: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8904;

    // 0x1816503d0: sub rdx, r9
    rdx = v8916;

    // 0x1816503e4: sub rdx, r10
    rdx = v8932;

    // 0x1816503f8: sub rdx, r11
    rdx = v8954;

    // 0x181650402: add rcx, rbx
    rcx = v8855;

    // 0x181650408: add rcx, r9
    rcx = v9004;

    // 0x18165040b: add rcx, r10
    rcx = v9012;

    // 0x18165040e: add rcx, r11
    rcx = v9020;

    // 0x181650411: add rcx, rdx
    rcx = v9028;

    // 0x18165042c: pop rbp
    rbp = v2057;

    // 0x18039ed02: mov rsp, r12
    rsp = v8112;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7670;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7767;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8104;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8161;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8204;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8268;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8323;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8385;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8490;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180044589: mov rdi, r9
    rdi = v9116;

    // 0x18004458c: mov rsi, r8
    rsi = v9094;

    // 0x18004458f: mov rbx, rcx
    rbx = v9102;

    // 0x18004459c: mov r8, rcx
    r8 = v9102;

    // 0x18004459f: imul r8, rax
    r8 = t187;

    // 0x1800445a3: mov r12, r8
    r12 = v9256;

    // 0x1800445a6: shr r12, 0x20
    r12 = t188;

    // 0x1800445aa: mov rcx, r8
    rcx = v9256;

    // 0x1800445ad: shr rcx, 0x3c
    rcx = t189;

    // 0x1800445b1: shr r12, cl
    r12 = t190;

    // 0x1800445b4: mov r15, qword ptr [rsp + 0x80]
    r15 = v5510;

    // 0x1800445bc: xor r12, r8
    r12 = t191;

    // 0x1800445bf: imul r12, rax
    r12 = t192;

    // 0x1800445c3: xor r12, rbx
    r12 = t193;

    // 0x1800445c6: shl r15, 0x2b
    r15 = t194;

    // 0x1800445ca: or r15, rdx
    r15 = t195;

    // 0x1800445d4: mov r8, rdx
    r8 = v9321;

    // 0x1800445d7: sub r8, rax
    r8 = v9323;

    // 0x1800445e4: imul r9, r12
    r9 = t196;

    // 0x1800445f2: xor rcx, r9
    rcx = t197;

    // 0x180044601: shl rdi, cl
    rdi = t198;

    // 0x18004460e: imul rax, r12
    rax = t199;

    // 0x18004461c: xor rcx, rbx
    rcx = t200;

    // 0x18004461f: xor rcx, rax
    rcx = t201;

    // 0x18004462c: imul rax, r12
    rax = t202;

    // 0x180044637: sub r8, rax
    r8 = t203;

    // 0x18004463a: mov rdx, rdi
    rdx = v9364;

    // 0x180005711: mov rax, rcx
    rax = v9386;

    // 0x18000571e: mov rsi, rcx
    rsi = v9386;

    // 0x180005721: imul rsi, r8
    rsi = t204;

    // 0x180005725: mov r9, rsi
    r9 = v9461;

    // 0x180005728: shr r9, 0x20
    r9 = t205;

    // 0x18000572c: mov rcx, rsi
    rcx = v9461;

    // 0x18000572f: shr rcx, 0x3c
    rcx = t206;

    // 0x180005733: shr r9, cl
    r9 = t207;

    // 0x18000573f: xor rsi, r9
    rsi = t208;

    // 0x180005742: imul rsi, r8
    rsi = t209;

    // 0x180005746: xor rsi, rax
    rsi = t210;

    // 0x180005771: imul r10, rsi
    r10 = t211;

    // 0x18000577f: xor r11, r10
    r11 = t212;

    // 0x1800057f6: imul r8, rsi
    r8 = t213;

    // 0x1800057fa: xor rax, r9
    rax = t214;

    // 0x1800057fd: xor rax, r8
    rax = t215;

    // 0x180005800: imul rcx, rsi
    rcx = t216;

    // 0x18000580b: sub r8, rcx
    r8 = t217;

    // 0x18000580e: mov rcx, rax
    rcx = v9557;

    // 0x180005815: pop rdi
    rdi = v9364;

    // 0x180005816: pop rsi
    rsi = v9248;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9409;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9578;

    // 0x180185aad: mov rdx, rcx
    rdx = v9578;

    // 0x180185ab0: imul rdx, rax
    rdx = t218;

    // 0x180185ab4: mov r15, rdx
    r15 = v9683;

    // 0x180185ab7: shr r15, 0x20
    r15 = t219;

    // 0x180185abb: mov rcx, rdx
    rcx = v9683;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t220;

    // 0x180185ac2: shr r15, cl
    r15 = t221;

    // 0x180185ac5: xor r15, rdx
    r15 = t222;

    // 0x180185ac8: imul r15, rax
    r15 = t223;

    // 0x180185acc: xor r15, rbx
    r15 = t224;

    // 0x180185ad9: imul rax, r15
    rax = t225;

    // 0x180185ae4: neg rax
    rax = t226;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t227;

    // 0x180185b00: neg rax
    rax = t228;

    // 0x180185b11: imul rax, r15
    rax = t229;

    // 0x180185b1c: neg rax
    rax = t230;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t231;

    // 0x180185b38: neg rax
    rax = t232;

    // 0x180185b49: imul rax, r15
    rax = t233;

    // 0x180185b57: xor r8, rbx
    r8 = t234;

    // 0x180185b5a: xor r8, rax
    r8 = t235;

    // 0x180185b67: imul rax, r15
    rax = t236;

    // 0x180185b72: sub r9, rax
    r9 = t237;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef20;

    // 0x18000fb79: mov r11, rdx
    r11 = v9800;

    // 0x18000fb7c: mov r9, rcx
    r9 = v9764;

    // 0x18000fb89: mov rdx, r8
    rdx = v9817;

    // 0x18000fb8c: imul rdx, rax
    rdx = t238;

    // 0x18000fb90: mov r10, rdx
    r10 = v9896;

    // 0x18000fb93: shr r10, 0x20
    r10 = t239;

    // 0x18000fb97: mov rcx, rdx
    rcx = v9896;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t240;

    // 0x18000fb9e: shr r10, cl
    r10 = t241;

    // 0x18000fba1: xor r10, rdx
    r10 = t242;

    // 0x18000fba4: imul r10, rax
    r10 = t243;

    // 0x18000fba8: xor r10, r8
    r10 = t244;

    // 0x18000fbb5: imul rax, r10
    rax = t245;

    // 0x18000fbc3: xor rcx, rax
    rcx = t246;

    // 0x18000fbd0: imul rax, r10
    rax = t247;

    // 0x18000fbde: xor r8, rax
    r8 = t248;

    // 0x18000fbeb: imul rax, r10
    rax = t249;

    // 0x18000fbf9: xor rsi, rax
    rsi = t250;

    // 0x18000fbfc: mov r10, rcx
    r10 = v9951;

    // 0x18000fc04: mov rax, r10
    rax = v9988;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t251;
    *(uint8_t*)0x7fff001fee4e = t252;
    *(uint8_t*)0x7fff001fee4d = t253;
    *(uint8_t*)0x7fff001fee4c = t254;
    *(uint8_t*)0x7fff001fee4b = t255;
    *(uint8_t*)0x7fff001fee4a = t256;
    *(uint8_t*)0x7fff001fee49 = t257;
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
    *(uint8_t*)0x7fff001fee7f = t258;
    *(uint8_t*)0x7fff001fee7e = t259;
    *(uint8_t*)0x7fff001fee7d = t260;
    *(uint8_t*)0x7fff001fee7c = t261;
    *(uint8_t*)0x7fff001fee7b = t262;
    *(uint8_t*)0x7fff001fee7a = t263;
    *(uint8_t*)0x7fff001fee79 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001feebf = t272;
    *(uint8_t*)0x7fff001feebe = t273;
    *(uint8_t*)0x7fff001feebd = t274;
    *(uint8_t*)0x7fff001feebc = t275;
    *(uint8_t*)0x7fff001feebb = t276;
    *(uint8_t*)0x7fff001feeba = t277;
    *(uint8_t*)0x7fff001feeb9 = t278;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t279;
    *(uint8_t*)0x7fff001feec6 = t280;
    *(uint8_t*)0x7fff001feec5 = t281;
    *(uint8_t*)0x7fff001feec4 = t282;
    *(uint8_t*)0x7fff001feec3 = t283;
    *(uint8_t*)0x7fff001feec2 = t284;
    *(uint8_t*)0x7fff001feec1 = t285;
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
    *(uint8_t*)0x7fff001feee7 = t286;
    *(uint8_t*)0x7fff001feee6 = t287;
    *(uint8_t*)0x7fff001feee5 = t288;
    *(uint8_t*)0x7fff001feee4 = t289;
    *(uint8_t*)0x7fff001feee3 = t290;
    *(uint8_t*)0x7fff001feee2 = t291;
    *(uint8_t*)0x7fff001feee1 = t292;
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
    *(uint8_t*)0x7fff001feeff = t293;
    *(uint8_t*)0x7fff001feefe = t294;
    *(uint8_t*)0x7fff001feefd = t295;
    *(uint8_t*)0x7fff001feefc = t296;
    *(uint8_t*)0x7fff001feefb = t297;
    *(uint8_t*)0x7fff001feefa = t298;
    *(uint8_t*)0x7fff001feef9 = t299;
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
    *(uint8_t*)0x7fff001fef0f = t300;
    *(uint8_t*)0x7fff001fef0e = t301;
    *(uint8_t*)0x7fff001fef0d = t302;
    *(uint8_t*)0x7fff001fef0c = t303;
    *(uint8_t*)0x7fff001fef0b = t304;
    *(uint8_t*)0x7fff001fef0a = t305;
    *(uint8_t*)0x7fff001fef09 = t306;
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t307;
    *(uint8_t*)0x7fff001fef36 = t308;
    *(uint8_t*)0x7fff001fef35 = t309;
    *(uint8_t*)0x7fff001fef34 = t310;
    *(uint8_t*)0x7fff001fef33 = t311;
    *(uint8_t*)0x7fff001fef32 = t312;
    *(uint8_t*)0x7fff001fef31 = t313;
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
    *(uint8_t*)0x7fff001fef67 = t314;
    *(uint8_t*)0x7fff001fef66 = t315;
    *(uint8_t*)0x7fff001fef65 = t316;
    *(uint8_t*)0x7fff001fef64 = t317;
    *(uint8_t*)0x7fff001fef63 = t318;
    *(uint8_t*)0x7fff001fef62 = t319;
    *(uint8_t*)0x7fff001fef61 = t320;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t321;
    *(uint8_t*)0x7fff001fef7e = t322;
    *(uint8_t*)0x7fff001fef7d = t323;
    *(uint8_t*)0x7fff001fef7c = t324;
    *(uint8_t*)0x7fff001fef7b = t325;
    *(uint8_t*)0x7fff001fef7a = t326;
    *(uint8_t*)0x7fff001fef79 = t327;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t328;
    *(uint8_t*)0x7fff001fefbe = t329;
    *(uint8_t*)0x7fff001fefbd = t330;
    *(uint8_t*)0x7fff001fefbc = t331;
    *(uint8_t*)0x7fff001fefbb = t332;
    *(uint8_t*)0x7fff001fefba = t333;
    *(uint8_t*)0x7fff001fefb9 = t334;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e7d2b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180cdf9ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180cdf9db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18164ef31: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18164ef40: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xdf;
    *(uint8_t*)0x7fff001fed8e = 0xf2;
    *(uint8_t*)0x7fff001fed8d = 0xb8;
    *(uint8_t*)0x7fff001fed8c = 0xc;
    *(uint8_t*)0x7fff001fed8b = 0x1c;
    *(uint8_t*)0x7fff001fed8a = 0xa7;
    *(uint8_t*)0x7fff001fed89 = 0x48;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x18164ef4c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t335;
    *(uint8_t*)0x7fff001fed36 = t336;
    *(uint8_t*)0x7fff001fed35 = t337;
    *(uint8_t*)0x7fff001fed34 = t338;
    *(uint8_t*)0x7fff001fed33 = t339;
    *(uint8_t*)0x7fff001fed32 = t340;
    *(uint8_t*)0x7fff001fed31 = t341;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x18164ef58: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x18164ef64: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t342;
    *(uint8_t*)0x7fff001fed26 = t343;
    *(uint8_t*)0x7fff001fed25 = t344;
    *(uint8_t*)0x7fff001fed24 = t345;
    *(uint8_t*)0x7fff001fed23 = t346;
    *(uint8_t*)0x7fff001fed22 = t347;
    *(uint8_t*)0x7fff001fed21 = t348;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x18164ef94: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfaff854dfbdc8adc;

    // 0x18164ef9e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2877;

    // 0x18164efae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6262df747d0f49e;

    // 0x18164efb8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2909;

    // 0x18164efc6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6262df747d0f49d;

    // 0x18164efcc: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18164efe4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t349;
    *(uint8_t*)0x7fff001fed9e = t350;
    *(uint8_t*)0x7fff001fed9d = t351;
    *(uint8_t*)0x7fff001fed9c = t352;
    *(uint8_t*)0x7fff001fed9b = t353;
    *(uint8_t*)0x7fff001fed9a = t354;
    *(uint8_t*)0x7fff001fed99 = t355;
    *(uint64_t*)0x7fff001fed98 = v2955;

    // 0x18164eff3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t356;
    *(uint8_t*)0x7fff001fed16 = t357;
    *(uint8_t*)0x7fff001fed15 = t358;
    *(uint8_t*)0x7fff001fed14 = t359;
    *(uint8_t*)0x7fff001fed13 = t360;
    *(uint8_t*)0x7fff001fed12 = t361;
    *(uint8_t*)0x7fff001fed11 = t362;
    *(uint64_t*)0x7fff001fed10 = v2968;

    // 0x18164f002: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t363;
    *(uint8_t*)0x7fff001fed0e = t364;
    *(uint8_t*)0x7fff001fed0d = t365;
    *(uint8_t*)0x7fff001fed0c = t366;
    *(uint8_t*)0x7fff001fed0b = t367;
    *(uint8_t*)0x7fff001fed0a = t368;
    *(uint8_t*)0x7fff001fed09 = t369;
    *(uint64_t*)0x7fff001fed08 = v2981;

    // 0x18164f011: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2994;

    // 0x18164f01d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t370;
    *(uint8_t*)0x7fff001fed06 = t371;
    *(uint8_t*)0x7fff001fed05 = t372;
    *(uint8_t*)0x7fff001fed04 = t373;
    *(uint8_t*)0x7fff001fed03 = t374;
    *(uint8_t*)0x7fff001fed02 = t375;
    *(uint8_t*)0x7fff001fed01 = t376;
    *(uint64_t*)0x7fff001fed00 = v3007;

    // 0x18164f034: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3022;

    // 0x18164f043: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t377;
    *(uint8_t*)0x7fff001fecf6 = t378;
    *(uint8_t*)0x7fff001fecf5 = t379;
    *(uint8_t*)0x7fff001fecf4 = t380;
    *(uint8_t*)0x7fff001fecf3 = t381;
    *(uint8_t*)0x7fff001fecf2 = t382;
    *(uint8_t*)0x7fff001fecf1 = t383;
    *(uint64_t*)0x7fff001fecf0 = v3035;

    // 0x18164f052: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3048;

    // 0x18164f05e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3061;

    // 0x18164f06a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3074;

    // 0x18164f076: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3087;

    // 0x18164f07a: mov qword ptr [rax + rdx], rdx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2844;

    // 0x18164f08f: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18164f0a8: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18164f0d7: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v3120;

    // 0x18164f0f4: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t384;
    *(uint8_t*)0x7fff001fedee = t385;
    *(uint8_t*)0x7fff001feded = t386;
    *(uint8_t*)0x7fff001fedec = t387;
    *(uint8_t*)0x7fff001fedeb = t388;
    *(uint8_t*)0x7fff001fedea = t389;
    *(uint8_t*)0x7fff001fede9 = t390;
    *(uint64_t*)0x7fff001fede8 = v3264;

    // 0x18164f10c: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2953;

    // 0x18164f120: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint64_t*)0x28 = v3120;

    // 0x18164f14b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t391;
    *(uint8_t*)0x7fff001fedc6 = t392;
    *(uint8_t*)0x7fff001fedc5 = t393;
    *(uint8_t*)0x7fff001fedc4 = t394;
    *(uint8_t*)0x7fff001fedc3 = t395;
    *(uint8_t*)0x7fff001fedc2 = t396;
    *(uint8_t*)0x7fff001fedc1 = t397;
    *(uint64_t*)0x7fff001fedc0 = v3020;

    // 0x18164f16f: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t398;
    *(uint8_t*)0x7fff001feda6 = t399;
    *(uint8_t*)0x7fff001feda5 = t400;
    *(uint8_t*)0x7fff001feda4 = t401;
    *(uint8_t*)0x7fff001feda3 = t402;
    *(uint8_t*)0x7fff001feda2 = t403;
    *(uint8_t*)0x7fff001feda1 = t404;
    *(uint64_t*)0x7fff001feda0 = v3428;

    // 0x18164f183: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xcb;
    *(uint8_t*)0x7fff001fed1e = 0x49;
    *(uint8_t*)0x7fff001fed1d = 0x6c;
    *(uint8_t*)0x7fff001fed1c = 0x4d;
    *(uint8_t*)0x7fff001fed1b = 0x88;
    *(uint8_t*)0x7fff001fed1a = 0x39;
    *(uint8_t*)0x7fff001fed19 = 0x7e;
    *(uint64_t*)0x7fff001fed18 = v3449;

    // 0x18164f197: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3469;

    // 0x18164f1bf: mov r9d, r8d
    *(bytes<0>*)<sym> = t405;

    // 0x18164f1c2: and r9d, edx
    *(bytes<0>*)<sym> = t406;

    // 0x18164f1c5: lea eax, [rdi + r8]
    *(bytes<0>*)<sym> = t405;

    // 0x18164f1c9: and eax, edx
    *(bytes<0>*)<sym> = t407;

    // 0x18164f1d6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3120;

    // 0x18164f1de: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x18164f1eb: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t408;
    *(uint8_t*)0x7fff001fedb6 = t409;
    *(uint8_t*)0x7fff001fedb5 = t410;
    *(uint8_t*)0x7fff001fedb4 = t411;
    *(uint8_t*)0x7fff001fedb3 = t412;
    *(uint8_t*)0x7fff001fedb2 = t413;
    *(uint8_t*)0x7fff001fedb1 = t414;
    *(uint64_t*)0x7fff001fedb0 = v3512;

    // 0x18164f1f3: mov r8d, r12d
    *(bytes<0>*)<sym> = t415;

    // 0x18164f1f6: and r8d, esi
    *(bytes<0>*)<sym> = t416;

    // 0x18164f200: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18164f211: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint64_t*)0x48 = v3469;

    // 0x18164f217: add r12d, edx
    *(bytes<0>*)<sym> = t415;

    // 0x18164f22f: add edi, r9d
    *(bytes<0>*)<sym> = t417;

    // 0x18164f232: and ecx, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x18164f237: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18164f240: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18164f293: mov ecx, edx
    *(bytes<0>*)<sym> = t419;

    // 0x18164f2c1: mov ecx, edx
    *(bytes<0>*)<sym> = t420;

    // 0x18164f2f4: cmp rax, rcx
    *(bytes<0>*)<sym> = t421;

    // 0x18164f30b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t422;
    *(uint8_t*)0x7fff001fedde = t423;
    *(uint8_t*)0x7fff001feddd = t424;
    *(uint8_t*)0x7fff001feddc = t425;
    *(uint8_t*)0x7fff001feddb = t426;
    *(uint8_t*)0x7fff001fedda = t427;
    *(uint8_t*)0x7fff001fedd9 = t428;
    *(uint64_t*)0x7fff001fedd8 = v3784;

    // 0x18164f326: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x34;

    // 0x18164f32d: mov ecx, esi
    *(bytes<0>*)<sym> = t429;

    // 0x18164f33c: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t430;
    *(uint8_t*)0x7fff001fed4e = t431;
    *(uint8_t*)0x7fff001fed4d = t432;
    *(uint8_t*)0x7fff001fed4c = t433;
    *(uint8_t*)0x7fff001fed4b = t434;
    *(uint8_t*)0x7fff001fed4a = t435;
    *(uint8_t*)0x7fff001fed49 = t436;
    *(uint64_t*)0x7fff001fed48 = v3944;

    // 0x18164f34d: cmp rdx, rax
    *(bytes<0>*)<sym> = t437;

    // 0x18164f358: and eax, r12d
    *(bytes<0>*)<sym> = t438;

    // 0x18164f35e: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t439;
    *(uint8_t*)0x7fff001fedba = t440;
    *(uint8_t*)0x7fff001fedb9 = t441;
    *(uint8_t*)0x7fff001fedb8 = t442;
    *(uint32_t*)0x7fff001fedb8 = v4072;

    // 0x18164f385: mov ecx, edx
    *(bytes<0>*)<sym> = t443;

    // 0x18164f39e: cmp rdi, rax
    *(bytes<0>*)<sym> = t444;

    // 0x18164f3a9: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t445;
    *(uint32_t*)0x7fff001fedbc = t446;

    // 0x18164f3af: and ecx, eax
    *(bytes<0>*)<sym> = t447;

    // 0x18164f3f2: movdqu xmmword ptr [r8 + r15], xmm1
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint8_t*)0x40 = 0x0;
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint128_t*)0x38 = 0x0;

    // 0x18164f46f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xf9;
    *(uint8_t*)0x7fff001fed3e = 0x8d;
    *(uint8_t*)0x7fff001fed3d = 0xfc;
    *(uint8_t*)0x7fff001fed3c = 0x80;
    *(uint8_t*)0x7fff001fed3b = 0xca;
    *(uint8_t*)0x7fff001fed3a = 0xb1;
    *(uint8_t*)0x7fff001fed39 = 0x56;
    *(uint64_t*)0x7fff001fed38 = v4387;

    // 0x18164f4a4: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint64_t*)0x50 = v4437;

    // 0x18164f4f1: mov word ptr [rsi + rax], dx
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint8_t*)0x7fff001fecd0 = 0x84;
    *(uint16_t*)0x7fff001fecd0 = 0xb684;

    // 0x18164f563: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x1e;
    *(uint8_t*)0x7fff001fed46 = 0x98;
    *(uint8_t*)0x7fff001fed45 = 0xb1;
    *(uint8_t*)0x7fff001fed44 = 0xb5;
    *(uint8_t*)0x7fff001fed43 = 0x2f;
    *(uint8_t*)0x7fff001fed42 = 0xf0;
    *(uint8_t*)0x7fff001fed41 = 0x92;
    *(uint64_t*)0x7fff001fed40 = v4644;

    // 0x18164f59b: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint64_t*)0x58 = v4696;

    // 0x18164f669: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4916;

    // 0x18164f791: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5ebc3b521fdf844f;

    // 0x18164f79f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5274;

    // 0x18164f7ab: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t448;
    *(uint8_t*)0x7fff001fee16 = t449;
    *(uint8_t*)0x7fff001fee15 = t450;
    *(uint8_t*)0x7fff001fee14 = t451;
    *(uint8_t*)0x7fff001fee13 = t452;
    *(uint8_t*)0x7fff001fee12 = t453;
    *(uint8_t*)0x7fff001fee11 = t454;
    *(uint64_t*)0x7fff001fee10 = v5294;

    // 0x18164f7d6: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5353;

    // 0x18164f7e7: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x6b;
    *(uint8_t*)0x7fff001fedd6 = 0xcb;
    *(uint8_t*)0x7fff001fedd5 = 0x9a;
    *(uint8_t*)0x7fff001fedd4 = 0xe9;
    *(uint8_t*)0x7fff001fedd3 = 0xcc;
    *(uint8_t*)0x7fff001fedd2 = 0x26;
    *(uint8_t*)0x7fff001fedd1 = 0x51;
    *(uint64_t*)0x7fff001fedd0 = v2846;

    // 0x18164f935: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v4885;

    // 0x18164f95c: mov dword ptr [rcx + rsi], r12d
    *(uint8_t*)0x23 = 0x3f;
    *(uint8_t*)0x22 = 0x80;
    *(uint8_t*)0x21 = 0x0;
    *(uint8_t*)0x20 = 0x0;
    *(uint32_t*)0x20 = 0x3f800000;

    // 0x18164f976: cmp r10, rax
    *(bytes<0>*)<sym> = 0x822f8476dfffe2fd;

    // 0x18164f9a8: mov qword ptr [r15 + rcx], r14
    *(uint8_t*)0x7fff001ff027 = t455;
    *(uint8_t*)0x7fff001ff026 = t456;
    *(uint8_t*)0x7fff001ff025 = t457;
    *(uint8_t*)0x7fff001ff024 = t458;
    *(uint8_t*)0x7fff001ff023 = t459;
    *(uint8_t*)0x7fff001ff022 = t460;
    *(uint8_t*)0x7fff001ff021 = t461;
    *(uint64_t*)0x7fff001ff020 = v5510;

    // 0x18164f9b2: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5927;

    // 0x18164fa45: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xe3;
    *(uint8_t*)0x7fff001fed6e = 0x5;
    *(uint8_t*)0x7fff001fed6d = 0x76;
    *(uint8_t*)0x7fff001fed6c = 0x7d;
    *(uint8_t*)0x7fff001fed6b = 0x38;
    *(uint8_t*)0x7fff001fed6a = 0x2c;
    *(uint8_t*)0x7fff001fed69 = 0x8b;
    *(uint64_t*)0x7fff001fed68 = v6107;

    // 0x18164fa8e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x4e;
    *(uint8_t*)0x7fff001fed66 = 0x4f;
    *(uint8_t*)0x7fff001fed65 = 0x32;
    *(uint8_t*)0x7fff001fed64 = 0x54;
    *(uint8_t*)0x7fff001fed63 = 0xac;
    *(uint8_t*)0x7fff001fed62 = 0xdf;
    *(uint8_t*)0x7fff001fed61 = 0x93;
    *(uint64_t*)0x7fff001fed60 = v6191;

    // 0x18164fa98: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xec;
    *(uint8_t*)0x7fff001fed56 = 0xe0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0xaa;
    *(uint8_t*)0x7fff001fed53 = 0x61;
    *(uint8_t*)0x7fff001fed52 = 0x26;
    *(uint8_t*)0x7fff001fed51 = 0x64;
    *(uint64_t*)0x7fff001fed50 = v6211;

    // 0x18164fabd: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6255;

    // 0x18164fac1: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5747;

    // 0x18164fad5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6289;

    // 0x18164fb2b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x81;
    *(uint8_t*)0x7fff001fed76 = 0x19;
    *(uint8_t*)0x7fff001fed75 = 0x52;
    *(uint8_t*)0x7fff001fed74 = 0x3c;
    *(uint8_t*)0x7fff001fed73 = 0xfa;
    *(uint8_t*)0x7fff001fed72 = 0xd8;
    *(uint8_t*)0x7fff001fed71 = 0x6;
    *(uint64_t*)0x7fff001fed70 = v6390;

    // 0x18164fb43: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6414;

    // 0x18164fb7f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xfc;
    *(uint8_t*)0x7fff001fed5e = 0x81;
    *(uint8_t*)0x7fff001fed5d = 0xf0;
    *(uint8_t*)0x7fff001fed5c = 0xf5;
    *(uint8_t*)0x7fff001fed5b = 0x3a;
    *(uint8_t*)0x7fff001fed5a = 0x7e;
    *(uint8_t*)0x7fff001fed59 = 0x8b;
    *(uint64_t*)0x7fff001fed58 = v6496;

    // 0x18164fc6b: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x7f;
    *(uint8_t*)0x7fff001fed86 = 0x62;
    *(uint8_t*)0x7fff001fed85 = 0x1b;
    *(uint8_t*)0x7fff001fed84 = 0xcc;
    *(uint8_t*)0x7fff001fed83 = 0x65;
    *(uint8_t*)0x7fff001fed82 = 0x9c;
    *(uint8_t*)0x7fff001fed81 = 0x95;
    *(uint64_t*)0x7fff001fed80 = v6603;

    // 0x18164fc75: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6784;

    // 0x18164fc8a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6813;

    // 0x18164fcd8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa97a516fc043447d;

    // 0x18164fce9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6924;

    // 0x18164fd59: mov ecx, eax
    *(bytes<0>*)<sym> = t462;

    // 0x18164fd8e: mov ecx, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x18164fdc8: mov ecx, edx
    *(bytes<0>*)<sym> = t464;

    // 0x18164fe17: mov ecx, edx
    *(bytes<0>*)<sym> = t465;

    // 0x18164fe76: mov ecx, edx
    *(bytes<0>*)<sym> = t466;

    // 0x18164feb5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xdf;
    *(uint8_t*)0x7fff001fee26 = 0xf2;
    *(uint8_t*)0x7fff001fee25 = 0xb8;
    *(uint8_t*)0x7fff001fee24 = 0xc;
    *(uint8_t*)0x7fff001fee23 = 0x1c;
    *(uint8_t*)0x7fff001fee22 = 0xa7;
    *(uint8_t*)0x7fff001fee21 = 0x48;
    *(uint64_t*)0x7fff001fee20 = v7474;

    // 0x18164fed6: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7409;

    // 0x18164fee4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x42;
    *(uint8_t*)0x7fff001fedfe = 0xa5;
    *(uint8_t*)0x7fff001fedfd = 0x95;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0xf3;
    *(uint8_t*)0x7fff001fedfa = 0x88;
    *(uint8_t*)0x7fff001fedf9 = 0x6d;
    *(uint64_t*)0x7fff001fedf8 = v7550;

    // 0x18164ff1f: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fee47 = 0x42;
    *(uint8_t*)0x7fff001fee46 = 0xa5;
    *(uint8_t*)0x7fff001fee45 = 0x95;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0xf3;
    *(uint8_t*)0x7fff001fee42 = 0x88;
    *(uint8_t*)0x7fff001fee41 = 0x6d;
    *(uint64_t*)0x7fff001fee40 = v7558;

    // 0x18164ff39: mov qword ptr [r11 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7670;

    // 0x18164ff8d: mov qword ptr [r11 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t467;
    *(uint8_t*)0x7fff001feebe = t468;
    *(uint8_t*)0x7fff001feebd = t469;
    *(uint8_t*)0x7fff001feebc = t470;
    *(uint8_t*)0x7fff001feebb = t471;
    *(uint8_t*)0x7fff001feeba = t472;
    *(uint8_t*)0x7fff001feeb9 = t473;
    *(uint64_t*)0x7fff001feeb8 = v7767;

    // 0x1816500c9: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t474;
    *(uint8_t*)0x7fff001feec6 = t475;
    *(uint8_t*)0x7fff001feec5 = t476;
    *(uint8_t*)0x7fff001feec4 = t477;
    *(uint8_t*)0x7fff001feec3 = t478;
    *(uint8_t*)0x7fff001feec2 = t479;
    *(uint8_t*)0x7fff001feec1 = t480;
    *(uint64_t*)0x7fff001feec0 = v8104;

    // 0x181650103: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v8161;

    // 0x181650131: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8204;

    // 0x181650175: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v8268;

    // 0x1816501af: mov qword ptr [r12 + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v8323;

    // 0x1816501ef: mov qword ptr [r12 + 0x138], r9
    *(uint64_t*)0x7fff001fef78 = v8385;

    // 0x181650253: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8490;

    // 0x1816502a6: cmp esi, 8
    *(bytes<0>*)<sym> = 0xb684;

    // 0x1816502c0: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165035f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8836;

    // 0x181650381: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8869;

    // 0x18039ed05: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = 0x18039ed0a;

    // 0x18039ed12: call 0x18004457c
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xed;
    *(uint64_t*)0x7fff001feff8 = 0x18039ed17;

    // 0x18004457c: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v9110;

    // 0x18004457e: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v9114;

    // 0x180044580: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v9124;

    // 0x180044582: push rsi
    *(uint8_t*)0x7fff001fefdf = t481;
    *(uint8_t*)0x7fff001fefde = t482;
    *(uint8_t*)0x7fff001fefdd = t483;
    *(uint8_t*)0x7fff001fefdc = t484;
    *(uint8_t*)0x7fff001fefdb = t485;
    *(uint8_t*)0x7fff001fefda = t486;
    *(uint8_t*)0x7fff001fefd9 = t487;
    *(uint64_t*)0x7fff001fefd8 = v9130;

    // 0x180044583: push rdi
    *(uint8_t*)0x7fff001fefd7 = t488;
    *(uint8_t*)0x7fff001fefd6 = t489;
    *(uint8_t*)0x7fff001fefd5 = t490;
    *(uint8_t*)0x7fff001fefd4 = t491;
    *(uint8_t*)0x7fff001fefd3 = t492;
    *(uint8_t*)0x7fff001fefd2 = t493;
    *(uint8_t*)0x7fff001fefd1 = t494;
    *(uint64_t*)0x7fff001fefd0 = v9088;

    // 0x180044584: push rbx
    *(uint8_t*)0x7fff001fefcf = t495;
    *(uint8_t*)0x7fff001fefce = t496;
    *(uint8_t*)0x7fff001fefcd = t497;
    *(uint8_t*)0x7fff001fefcc = t498;
    *(uint8_t*)0x7fff001fefcb = t499;
    *(uint8_t*)0x7fff001fefca = t500;
    *(uint8_t*)0x7fff001fefc9 = t501;
    *(uint64_t*)0x7fff001fefc8 = v9122;

    // 0x1800445f8: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x18004463d: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x4;
    *(uint8_t*)0x7fff001fef99 = 0x46;
    *(uint64_t*)0x7fff001fef98 = 0x180044640;

    // 0x18000570b: push rsi
    *(uint64_t*)0x7fff001fef90 = v9248;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fef8f = t502;
    *(uint8_t*)0x7fff001fef8e = t503;
    *(uint8_t*)0x7fff001fef8d = t504;
    *(uint8_t*)0x7fff001fef8c = t505;
    *(uint8_t*)0x7fff001fef8b = t506;
    *(uint8_t*)0x7fff001fef8a = t507;
    *(uint8_t*)0x7fff001fef89 = t508;
    *(uint64_t*)0x7fff001fef88 = v9364;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v9409;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t509;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef97 = t510;
    *(uint8_t*)0x7fff001fef96 = t511;
    *(uint8_t*)0x7fff001fef95 = t512;
    *(uint8_t*)0x7fff001fef94 = t513;
    *(uint8_t*)0x7fff001fef93 = t514;
    *(uint8_t*)0x7fff001fef92 = t515;
    *(uint8_t*)0x7fff001fef91 = t516;
    *(uint64_t*)0x7fff001fef90 = v9312;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v9114;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef87 = t517;
    *(uint8_t*)0x7fff001fef86 = t518;
    *(uint8_t*)0x7fff001fef85 = t519;
    *(uint8_t*)0x7fff001fef84 = t520;
    *(uint8_t*)0x7fff001fef83 = t521;
    *(uint8_t*)0x7fff001fef82 = t522;
    *(uint8_t*)0x7fff001fef81 = t523;
    *(uint64_t*)0x7fff001fef80 = v9298;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v9591;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef77 = t524;
    *(uint8_t*)0x7fff001fef76 = t525;
    *(uint8_t*)0x7fff001fef75 = t526;
    *(uint8_t*)0x7fff001fef74 = t527;
    *(uint8_t*)0x7fff001fef73 = t528;
    *(uint8_t*)0x7fff001fef72 = t529;
    *(uint8_t*)0x7fff001fef71 = t530;
    *(uint64_t*)0x7fff001fef70 = v9588;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef6f = t531;
    *(uint8_t*)0x7fff001fef6e = t532;
    *(uint8_t*)0x7fff001fef6d = t533;
    *(uint8_t*)0x7fff001fef6c = t534;
    *(uint8_t*)0x7fff001fef6b = t535;
    *(uint8_t*)0x7fff001fef6a = t536;
    *(uint8_t*)0x7fff001fef69 = t537;
    *(uint64_t*)0x7fff001fef68 = v9250;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x18;
    *(uint8_t*)0x7fff001fef39 = 0x5b;
    *(uint64_t*)0x7fff001fef38 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef37 = t538;
    *(uint8_t*)0x7fff001fef36 = t539;
    *(uint8_t*)0x7fff001fef35 = t540;
    *(uint8_t*)0x7fff001fef34 = t541;
    *(uint8_t*)0x7fff001fef33 = t542;
    *(uint8_t*)0x7fff001fef32 = t543;
    *(uint8_t*)0x7fff001fef31 = t544;
    *(uint64_t*)0x7fff001fef30 = v9675;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9746;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef27 = t545;
    *(uint8_t*)0x7fff001fef26 = t546;
    *(uint8_t*)0x7fff001fef25 = t547;
    *(uint8_t*)0x7fff001fef24 = t548;
    *(uint8_t*)0x7fff001fef23 = t549;
    *(uint8_t*)0x7fff001fef22 = t550;
    *(uint8_t*)0x7fff001fef21 = t551;
    *(uint64_t*)0x7fff001fef20 = v9677;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t552;
```
