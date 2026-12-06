# Devirtualized pseudocode — chain bdll_1803b8bd7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b8bd7` |
| seed | `0xd911f96629f49a3e` |
| insns_emulated | `3443` |
| expected_insns | `3032` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa36cdd447d3d0937` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 889 |
| raw mem_writes | 5943 |
| stmts after lifting | 1998 |
| constant-only writes before fold | 1092 |
| constant-only writes after fold  | 1092 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 581 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.16 |

## Final register state (meta.final_regs)

```
   rax = 0xa36cdd447d3cf601
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xc1146f44b99cef47
   rsp = 0x7fff001fef68
   rip = 0xa36cdd447d3d0939
```

## CSE common sub-expressions

```
    t1 = (v3381 ^ v3379)
    t2 = (v3383 * v3379)
    t3 = (v3394 >> 0x3c)
    t4 = (v3403 >> 0x20)
    t5 = (v3405 >> (zext<64>(extract<7:0>(v3396)) & 0x3f))
    t6 = (v3421 ^ v3419)
    t7 = (v3423 * v3419)
    t8 = (v3434 >> 0x3c)
    t9 = (v3443 >> 0x20)
   t10 = (v3445 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
   t11 = (v3412 ^ v3390)
   t12 = (v3459 * v3379)
   t13 = (v3452 ^ v3430)
   t14 = (v3470 * v3419)
   t15 = (v3477 ^ v3466)
   t16 = (v3488 ^ v3481)
   t17 = (v3499 ^ v3497)
   t18 = (v3501 * v3497)
   t19 = (v3512 >> 0x3c)
   t20 = (v3521 >> 0x20)
   t21 = (v3523 >> (zext<64>(extract<7:0>(v3514)) & 0x3f))
   t22 = (v3530 ^ v3508)
   t23 = (v3537 * v3497)
   t24 = (v3544 ^ v3466)
   t25 = (v3555 ^ v3548)
   t26 = -(v3583)
   t27 = (v3619 + v3598)
   t28 = (v3557 | v3490)
   t29 = concat(0x0, ((v3671 == 1) ? 0x1 : 0x0))
   t30 = (v3677 ^ v3675)
   t31 = (v3679 * v3675)
   t32 = (v3690 >> 0x3c)
   t33 = (v3699 >> 0x20)
   t34 = (v3701 >> (zext<64>(extract<7:0>(v3692)) & 0x3f))
   t35 = (v3708 ^ v3686)
   t36 = (v3715 * v3675)
   t37 = (v3722 ^ v3466)
   t38 = concat(0x0, ((v3741 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3747)
   t40 = (v3377 ^ v3768)
   t41 = (v3770 * v3768)
   t42 = (v3781 >> 0x3c)
   t43 = (v3790 >> 0x20)
   t44 = (v3792 >> (zext<64>(extract<7:0>(v3783)) & 0x3f))
   t45 = (v3799 ^ v3777)
   t46 = (v3806 * v3768)
   t47 = (v3813 ^ v3466)
   t48 = (v3835 - v3655)
   t49 = (v3845 + v3837)
   t50 = (v3847 * v3755)
   t51 = (v3855 + v3655)
   t52 = (v3894 ^ v3892)
   t53 = (v3896 * v3892)
   t54 = (v3907 >> 0x3c)
   t55 = (v3916 >> 0x20)
   t56 = (v3918 >> (zext<64>(extract<7:0>(v3909)) & 0x3f))
   t57 = (v3925 ^ v3903)
   t58 = (v3941 ^ v3939)
   t59 = (v3943 * v3939)
   t60 = (v3954 >> 0x3c)
   t61 = (v3963 >> 0x20)
   t62 = (v3965 >> (zext<64>(extract<7:0>(v3956)) & 0x3f))
   t63 = (v3932 * v3892)
   t64 = (v3972 ^ v3950)
   t65 = (v3983 * v3939)
   t66 = (v3979 ^ v3990)
   t67 = (v4003 ^ v4001)
   t68 = (v4005 * v4001)
   t69 = (v4016 >> 0x3c)
   t70 = (v4025 >> 0x20)
   t71 = (v4027 >> (zext<64>(extract<7:0>(v4018)) & 0x3f))
   t72 = (v4041 ^ v3994)
   t73 = (v4034 ^ v4012)
   t74 = (v4050 * v4001)
   t75 = (v4057 ^ v3990)
   t76 = (v4068 ^ v4061)
   t77 = (v4070 | v4043)
   t78 = (v4086 ^ v4084)
   t79 = (v4088 * v4084)
   t80 = (v4099 >> 0x3c)
   t81 = (v4108 >> 0x20)
   t82 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
   t83 = (v4117 ^ v4095)
   t84 = (v4124 * v4084)
   t85 = (v4131 ^ v3990)
   t86 = (v4142 ^ v4135)
   t87 = (v4171 - v3880)
   t88 = (v4144 | v4077)
   t89 = concat(0x0, ((v4197 == 1) ? 0x1 : 0x0))
   t90 = (v3888 ^ v4201)
   t91 = (v4203 * v4201)
   t92 = (v4214 >> 0x3c)
   t93 = (v4223 >> 0x20)
   t94 = (v4225 >> (zext<64>(extract<7:0>(v4216)) & 0x3f))
   t95 = (v4232 ^ v4210)
   t96 = (v4239 * v4201)
   t97 = (v4246 ^ v3990)
   t98 = (v4268 - v3880)
   t99 = (v4286 + v4278)
  t100 = (v4693 - v3880)
  t101 = (v4719 + v4711)
  t102 = (v4862 - v4814)
  t103 = (v5209 - v3880)
  t104 = (v5256 + v5248)
  t105 = (v3880 + v4729)
  t106 = (v5298 + v5290)
  t107 = (v5374 * v3621)
  t108 = (v5337 + v5392)
  t109 = (v5713 - v5392)
  t110 = (v5715 + v5706)
  t111 = (v5723 + v5749)
  t112 = (v5764 - v5392)
  t113 = (v5938 & v4768)
  t114 = (v5940 + v5940)
  t115 = (v5930 + v4768)
  t116 = (v5955 - v5947)
  t117 = (v5967 >> 0x22)
  t118 = zext<?>(v5985)
  t119 = (v5995 & v5993)
  t120 = (v5957 & v5993)
  t121 = (v6011 >> 0x23)
  t122 = zext<?>(v6037)
  t123 = (v5959 & v5993)
  t124 = zext<?>(v6061)
  t125 = (v6062 << 0x23)
  t126 = (v6096 | v6046)
  t127 = (v6191 - v6103)
  t128 = (v6201 * v6139)
  t129 = -(v6103)
  t130 = (v6215 - v6203)
  t131 = (v6193 - v6203)
  t132 = (v6203 + v6103)
  t133 = (v4768 - v6103)
  t134 = (v6139 * v6294)
  t135 = (v6302 + v6103)
  t136 = (v6306 - v6302)
  t137 = (v6294 - v6302)
  t138 = (v6465 * v6502)
  t139 = (v6509 + v6457)
  t140 = (v6532 + v3817)
  t141 = (v6534 * v6484)
  t142 = (v6664 - v6660)
  t143 = (v6653 - v6660)
  t144 = (v6688 - v6686)
  t145 = (v6704 + v6696)
  t146 = (v6660 + v6686)
  t147 = (v6734 + v6726)
  t148 = (v6779 * v6772)
  t149 = (v6781 + v6785)
  t150 = (v6785 - v6795)
  t151 = (v6797 + v4675)
  t152 = (v6813 + v6805)
  t153 = (v6795 + v6686)
  t154 = (v6831 + v6823)
  t155 = (v6866 * v6772)
  t156 = (v6872 + v6868)
  t157 = (v6894 + v6886)
  t158 = (v6916 + v6908)
  t159 = (v6945 + v6937)
  t160 = (v6991 + v6983)
  t161 = (v6993 + v5312)
  t162 = (v7237 * v7235)
  t163 = (v7243 >> 0x20)
  t164 = (v7252 >> 0x3c)
  t165 = (v7245 >> (zext<64>(extract<7:0>(v7254)) & 0x3f))
  t166 = (v7261 ^ v7239)
  t167 = (v7272 * v7235)
  t168 = (v7281 ^ v7219)
  t169 = (v7279 * v7285)
  t170 = (v7270 ^ v7219)
  t171 = (v7315 ^ v7311)
  t172 = (v7268 * v7285)
  t173 = (v7227 ^ v7219)
  t174 = (v7333 ^ v7329)
  t175 = (v7225 * v7285)
  t176 = (v7347 ^ v7223)
  t177 = (v7233 * v7285)
  t178 = -(v7358)
  t179 = (v7374 * v7285)
  t180 = -(v7376)
  t181 = (v7392 * v7285)
  t182 = -(v7394)
  t183 = (v7231 * v7285)
  t184 = -(v7410)
  t185 = (v7229 * v7285)
  t186 = (v7430 - v7426)
  t187 = extract<63:56>(v2059)
  t188 = extract<55:48>(v2059)
  t189 = extract<47:40>(v2059)
  t190 = extract<39:32>(v2059)
  t191 = extract<31:24>(v2059)
  t192 = extract<23:16>(v2059)
  t193 = extract<15:8>(v2059)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2049)
  t216 = extract<55:48>(v2049)
  t217 = extract<47:40>(v2049)
  t218 = extract<39:32>(v2049)
  t219 = extract<31:24>(v2049)
  t220 = extract<23:16>(v2049)
  t221 = extract<15:8>(v2049)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2247)
  t244 = extract<55:48>(v2247)
  t245 = extract<47:40>(v2247)
  t246 = extract<39:32>(v2247)
  t247 = extract<31:24>(v2247)
  t248 = extract<23:16>(v2247)
  t249 = extract<15:8>(v2247)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v3583)
  t272 = extract<55:48>(v3583)
  t273 = extract<47:40>(v3583)
  t274 = extract<39:32>(v3583)
  t275 = extract<31:24>(v3583)
  t276 = extract<23:16>(v3583)
  t277 = extract<15:8>(v3583)
  t278 = extract<63:56>(v3598)
  t279 = extract<55:48>(v3598)
  t280 = extract<47:40>(v3598)
  t281 = extract<39:32>(v3598)
  t282 = extract<31:24>(v3598)
  t283 = extract<23:16>(v3598)
  t284 = extract<15:8>(v3598)
  t285 = extract<63:56>(v3621)
  t286 = extract<55:48>(v3621)
  t287 = extract<47:40>(v3621)
  t288 = extract<39:32>(v3621)
  t289 = extract<31:24>(v3621)
  t290 = extract<23:16>(v3621)
  t291 = extract<15:8>(v3621)
  t292 = (v3726 - v3733)
  t293 = (extract<31:0>(v3745) & extract<31:0>(v3673))
  t294 = extract<63:56>(v3748)
  t295 = extract<55:48>(v3748)
  t296 = extract<47:40>(v3748)
  t297 = extract<39:32>(v3748)
  t298 = extract<31:24>(v3747)
  t299 = extract<23:16>(v3747)
  t300 = extract<15:8>(v3747)
  t301 = extract<63:56>(v3817)
  t302 = extract<55:48>(v3817)
  t303 = extract<47:40>(v3817)
  t304 = extract<39:32>(v3817)
  t305 = extract<31:24>(v3817)
  t306 = extract<23:16>(v3817)
  t307 = extract<15:8>(v3817)
  t308 = extract<63:56>(v4250)
  t309 = extract<55:48>(v4250)
  t310 = extract<47:40>(v4250)
  t311 = extract<39:32>(v4250)
  t312 = extract<31:24>(v4250)
  t313 = extract<23:16>(v4250)
  t314 = extract<15:8>(v4250)
  t315 = extract<63:56>(v4755)
  t316 = extract<55:48>(v4755)
  t317 = extract<47:40>(v4755)
  t318 = extract<39:32>(v4755)
  t319 = extract<31:24>(v4755)
  t320 = extract<23:16>(v4755)
  t321 = extract<15:8>(v4755)
  t322 = extract<63:56>(v5312)
  t323 = extract<55:48>(v5312)
  t324 = extract<47:40>(v5312)
  t325 = extract<39:32>(v5312)
  t326 = extract<31:24>(v5312)
  t327 = extract<23:16>(v5312)
  t328 = extract<15:8>(v5312)
  t329 = extract<63:56>(v5374)
  t330 = extract<55:48>(v5374)
  t331 = extract<47:40>(v5374)
  t332 = extract<39:32>(v5374)
  t333 = (extract<31:0>(v5969) & 0x327ec446)
  t334 = (v6004 - v5997)
  t335 = ((0x193f6223 + extract<31:0>(v6013)) + zext<?>(v6031))
  t336 = (v6004 - v6046)
  t337 = (v6037 - (v5985 + zext<?>(v6055)))
  t338 = extract<63:56>(v6072)
  t339 = extract<55:48>(v6072)
  t340 = extract<47:40>(v6072)
  t341 = extract<39:32>(v6072)
  t342 = extract<31:24>(v6072)
  t343 = extract<23:16>(v6072)
  t344 = extract<15:8>(v6072)
  t345 = extract<63:56>(v5808)
  t346 = extract<55:48>(v5808)
  t347 = extract<47:40>(v5808)
  t348 = extract<39:32>(v5808)
  t349 = extract<31:24>(v5808)
  t350 = extract<23:16>(v5808)
  t351 = extract<15:8>(v5808)
  t352 = extract<63:56>(v6275)
  t353 = extract<55:48>(v6275)
  t354 = extract<47:40>(v6275)
  t355 = extract<39:32>(v6275)
  t356 = extract<31:24>(v6275)
  t357 = extract<23:16>(v6275)
  t358 = extract<15:8>(v6275)
  t359 = extract<63:56>(v6356)
  t360 = extract<55:48>(v6356)
  t361 = extract<47:40>(v6356)
  t362 = extract<39:32>(v6356)
  t363 = extract<31:24>(v6356)
  t364 = extract<23:16>(v6356)
  t365 = extract<15:8>(v6356)
  t366 = extract<63:56>(v6513)
  t367 = extract<55:48>(v6513)
  t368 = extract<47:40>(v6513)
  t369 = extract<39:32>(v6513)
  t370 = extract<31:24>(v6513)
  t371 = extract<23:16>(v6513)
  t372 = extract<15:8>(v6513)
  t373 = extract<63:56>(v6744)
  t374 = extract<55:48>(v6744)
  t375 = extract<47:40>(v6744)
  t376 = extract<39:32>(v6744)
  t377 = extract<31:24>(v6744)
  t378 = extract<23:16>(v6744)
  t379 = extract<15:8>(v6744)
  t380 = extract<63:56>(v6847)
  t381 = extract<55:48>(v6847)
  t382 = extract<47:40>(v6847)
  t383 = extract<39:32>(v6847)
  t384 = extract<31:24>(v6847)
  t385 = extract<23:16>(v6847)
  t386 = extract<15:8>(v6847)
  t387 = extract<63:56>(v7059)
  t388 = extract<55:48>(v7059)
  t389 = extract<47:40>(v7059)
  t390 = extract<39:32>(v7059)
  t391 = extract<31:24>(v7059)
  t392 = extract<23:16>(v7059)
  t393 = extract<15:8>(v7059)
  t394 = extract<63:56>(v7063)
  t395 = extract<55:48>(v7063)
  t396 = extract<47:40>(v7063)
  t397 = extract<39:32>(v7063)
  t398 = extract<31:24>(v7063)
  t399 = extract<23:16>(v7063)
  t400 = extract<15:8>(v7063)
  t401 = extract<63:56>(v7083)
  t402 = extract<55:48>(v7083)
  t403 = extract<47:40>(v7083)
  t404 = extract<39:32>(v7083)
  t405 = extract<31:24>(v7083)
  t406 = extract<23:16>(v7083)
  t407 = extract<15:8>(v7083)
  t408 = extract<63:56>(v7079)
  t409 = extract<55:48>(v7079)
  t410 = extract<47:40>(v7079)
  t411 = extract<39:32>(v7079)
  t412 = extract<31:24>(v7079)
  t413 = extract<23:16>(v7079)
  t414 = extract<15:8>(v7079)
  t415 = extract<63:56>(v7037)
  t416 = extract<55:48>(v7037)
  t417 = extract<47:40>(v7037)
  t418 = extract<39:32>(v7037)
  t419 = extract<31:24>(v7037)
  t420 = extract<23:16>(v7037)
  t421 = extract<15:8>(v7037)
  t422 = extract<63:56>(v7093)
  t423 = extract<55:48>(v7093)
  t424 = extract<47:40>(v7093)
  t425 = extract<39:32>(v7093)
  t426 = extract<31:24>(v7093)
  t427 = extract<23:16>(v7093)
  t428 = extract<15:8>(v7093)
  t429 = extract<63:56>(v7071)
  t430 = extract<55:48>(v7071)
  t431 = extract<47:40>(v7071)
  t432 = extract<39:32>(v7071)
  t433 = extract<31:24>(v7071)
  t434 = extract<23:16>(v7071)
  t435 = extract<15:8>(v7071)
  t436 = extract<63:56>(v7221)
  t437 = extract<55:48>(v7221)
  t438 = extract<47:40>(v7221)
  t439 = extract<39:32>(v7221)
  t440 = extract<31:24>(v7221)
  t441 = extract<23:16>(v7221)
  t442 = extract<15:8>(v7221)
  t443 = extract<7:0>(v7432)
  t444 = (0x2 * extract<7:0>(v7432))
  t445 = (0x3 * extract<7:0>(v7432))
  t446 = (0x4 * extract<7:0>(v7432))
  t447 = (0x5 * extract<7:0>(v7432))
  t448 = (0x6 * extract<7:0>(v7432))
  t449 = (0x7 * extract<7:0>(v7432))
  t450 = (0x8 * extract<7:0>(v7432))
  t451 = (0x9 * extract<7:0>(v7432))
  t452 = (0xa * extract<7:0>(v7432))
  t453 = (0xb * extract<7:0>(v7432))
  t454 = (0xc * extract<7:0>(v7432))
  t455 = (0xd * extract<7:0>(v7432))
  t456 = (0xe * extract<7:0>(v7432))
  t457 = (0xf * extract<7:0>(v7432))
  t458 = (0x10 * extract<7:0>(v7432))
  t459 = (0x11 * extract<7:0>(v7432))
  t460 = (0x12 * extract<7:0>(v7432))
  t461 = (0x13 * extract<7:0>(v7432))
  t462 = (0x14 * extract<7:0>(v7432))
  t463 = (0x15 * extract<7:0>(v7432))
  t464 = (0x16 * extract<7:0>(v7432))
  t465 = (0x17 * extract<7:0>(v7432))
  t466 = (0x18 * extract<7:0>(v7432))
  t467 = (0x19 * extract<7:0>(v7432))
  t468 = (0x1a * extract<7:0>(v7432))
  t469 = (0x1b * extract<7:0>(v7432))
  t470 = (0x1c * extract<7:0>(v7432))
  t471 = (0x1d * extract<7:0>(v7432))
  t472 = (0x1e * extract<7:0>(v7432))
  t473 = (0x1f * extract<7:0>(v7432))
  t474 = (0x20 * extract<7:0>(v7432))
  t475 = (0x21 * extract<7:0>(v7432))
  t476 = (0x22 * extract<7:0>(v7432))
  t477 = (0x23 * extract<7:0>(v7432))
  t478 = (0x24 * extract<7:0>(v7432))
  t479 = (0x25 * extract<7:0>(v7432))
  t480 = (0x26 * extract<7:0>(v7432))
  t481 = (0x27 * extract<7:0>(v7432))
  t482 = (0x28 * extract<7:0>(v7432))
  t483 = (0x29 * extract<7:0>(v7432))
  t484 = (0x2a * extract<7:0>(v7432))
  t485 = (0x2b * extract<7:0>(v7432))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814a70e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180069152: mov rbp, rsp
    rbp = v2770;

    // 0x180069160: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180069168: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180069177: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1800691cc: mov r15, rsi
    r15 = v2893;

    // 0x1800691db: mov rdx, rcx
    rdx = v2903;

    // 0x1800691de: mov r13, rcx
    r13 = v2903;

    // 0x1800691e1: xor rdx, rdi
    rdx = v2905;

    // 0x1800691e8: mov rcx, rdx
    rcx = v2918;

    // 0x1800691ef: mov rsi, rdx
    rsi = v2918;

    // 0x180069206: mov r10, r13
    r10 = v2909;

    // 0x180069209: xor r10, r8
    r10 = v2954;

    // 0x180069210: mov rcx, r10
    rcx = v2965;

    // 0x180069217: mov rdx, r10
    rdx = v2965;

    // 0x180069236: mov r10, r13
    r10 = v2909;

    // 0x180069239: xor r10, r8
    r10 = v3009;

    // 0x180069240: mov rcx, r10
    rcx = v3020;

    // 0x180069247: mov rdi, r10
    rdi = v3020;

    // 0x18006925e: mov r11, r13
    r11 = v2909;

    // 0x180069261: xor r11, r10
    r11 = v3056;

    // 0x180069268: mov rcx, r11
    rcx = v3067;

    // 0x18006926f: mov rbx, r11
    rbx = v3067;

    // 0x1800692f0: or rdi, rcx
    rdi = v3206;

    // 0x180069313: mov rdi, r13
    rdi = v2909;

    // 0x180069316: xor rdi, rax
    rdi = v3295;

    // 0x18006931d: mov rcx, rdi
    rcx = v3306;

    // 0x180069324: mov r8, rdi
    r8 = v3306;

    // 0x18006933b: mov r9, rcx
    r9 = v3337;

    // 0x180069355: mov r14, qword ptr [rbp - 0x40]
    r14 = v2673;

    // 0x180069359: mov rax, qword ptr [r14 + 0x120]
    rax = v2058;

    // 0x18006936a: mov r8, rax
    r8 = v3377;

    // 0x18006936d: xor r8, rsi
    r8 = t1;

    // 0x180069370: imul r8, rsi
    r8 = t2;

    // 0x180069374: mov rcx, r8
    rcx = v3390;

    // 0x180069377: shr rcx, 0x3c
    rcx = t3;

    // 0x18006937b: mov rdx, r8
    rdx = v3390;

    // 0x18006937e: shr rdx, 0x20
    rdx = t4;

    // 0x180069382: shr rdx, cl
    rdx = t5;

    // 0x18006938f: mov r11, rax
    r11 = v3377;

    // 0x180069392: xor r11, r10
    r11 = t6;

    // 0x180069395: imul r11, r10
    r11 = t7;

    // 0x180069399: mov rcx, r11
    rcx = v3430;

    // 0x18006939c: shr rcx, 0x3c
    rcx = t8;

    // 0x1800693a0: mov rbx, r11
    rbx = v3430;

    // 0x1800693a3: shr rbx, 0x20
    rbx = t9;

    // 0x1800693a7: shr rbx, cl
    rbx = t10;

    // 0x1800693aa: xor rdx, r8
    rdx = t11;

    // 0x1800693ad: imul rdx, rsi
    rdx = t12;

    // 0x1800693b1: xor rbx, r11
    rbx = t13;

    // 0x1800693b4: imul rbx, r10
    rbx = t14;

    // 0x1800693b8: xor rbx, rdx
    rbx = t15;

    // 0x1800693c5: xor rsi, rbx
    rsi = t16;

    // 0x1800693d2: mov r10, rax
    r10 = v3377;

    // 0x1800693d5: xor r10, r8
    r10 = t17;

    // 0x1800693d8: imul r10, r8
    r10 = t18;

    // 0x1800693dc: mov rcx, r10
    rcx = v3508;

    // 0x1800693df: shr rcx, 0x3c
    rcx = t19;

    // 0x1800693e3: mov r11, r10
    r11 = v3508;

    // 0x1800693e6: shr r11, 0x20
    r11 = t20;

    // 0x1800693ea: shr r11, cl
    r11 = t21;

    // 0x1800693ed: xor r11, r10
    r11 = t22;

    // 0x1800693f0: imul r11, r8
    r11 = t23;

    // 0x1800693f4: xor r11, rdx
    r11 = t24;

    // 0x180069401: xor rcx, r11
    rcx = t25;

    // 0x180069412: lea r10, [r8 + rax]
    r10 = v3377;

    // 0x18006941d: imul r10, r15
    r10 = v3570;

    // 0x180069425: sub r8, r10
    r8 = t26;

    // 0x18006942f: mov r11, r14
    r11 = v3375;

    // 0x180069432: mov r10, qword ptr [r14 + 0x78]
    r10 = v2048;

    // 0x180069436: add r10, r8
    r10 = t27;

    // 0x180069448: imul rdi, r15
    rdi = v3367;

    // 0x18006944e: or rcx, rsi
    rcx = t28;

    // 0x180069451: sete bl
    rbx = t29;

    // 0x18006945e: mov r8, rax
    r8 = v3377;

    // 0x180069461: xor r8, rsi
    r8 = t30;

    // 0x180069464: imul r8, rsi
    r8 = t31;

    // 0x180069468: mov rcx, r8
    rcx = v3686;

    // 0x18006946b: shr rcx, 0x3c
    rcx = t32;

    // 0x18006946f: mov r10, r8
    r10 = v3686;

    // 0x180069472: shr r10, 0x20
    r10 = t33;

    // 0x180069476: shr r10, cl
    r10 = t34;

    // 0x180069479: xor r10, r8
    r10 = t35;

    // 0x18006947c: imul r10, rsi
    r10 = t36;

    // 0x180069480: xor r10, rdx
    r10 = t37;

    // 0x180069495: sete cl
    rcx = t38;

    // 0x180069498: and ecx, ebx
    rcx = t39;

    // 0x18006949a: mov r8, rcx
    r8 = v3748;

    // 0x1800694ab: xor rax, rsi
    rax = t40;

    // 0x1800694ae: imul rax, rsi
    rax = t41;

    // 0x1800694b2: mov rcx, rax
    rcx = v3777;

    // 0x1800694b5: shr rcx, 0x3c
    rcx = t42;

    // 0x1800694b9: mov r9, rax
    r9 = v3777;

    // 0x1800694bc: shr r9, 0x20
    r9 = t43;

    // 0x1800694c0: shr r9, cl
    r9 = t44;

    // 0x1800694c3: xor r9, rax
    r9 = t45;

    // 0x1800694c6: imul r9, rsi
    r9 = t46;

    // 0x1800694ca: xor r9, rdx
    r9 = t47;

    // 0x1800694d4: mov rax, r9
    rax = v3817;

    // 0x1800694d7: sub rax, rdi
    rax = t48;

    // 0x1800694e4: add r12, rax
    r12 = t49;

    // 0x1800694e7: imul r12, r8
    r12 = t50;

    // 0x1800694f8: mov r14, qword ptr [rbp - 0x30]
    r14 = v2818;

    // 0x180069503: add r12, rdi
    r12 = t51;

    // 0x180069506: mov rax, qword ptr [r11 + 8]
    rax = v2059;

    // 0x18006950a: mov rsi, r11
    rsi = v3617;

    // 0x180069517: mov rdi, rax
    rdi = v3888;

    // 0x18006951a: xor rdi, r10
    rdi = t52;

    // 0x18006951d: imul rdi, r10
    rdi = t53;

    // 0x180069521: mov rcx, rdi
    rcx = v3903;

    // 0x180069524: shr rcx, 0x3c
    rcx = t54;

    // 0x180069528: mov r8, rdi
    r8 = v3903;

    // 0x18006952b: shr r8, 0x20
    r8 = t55;

    // 0x18006952f: shr r8, cl
    r8 = t56;

    // 0x180069532: xor r8, rdi
    r8 = t57;

    // 0x18006953f: mov rbx, rax
    rbx = v3888;

    // 0x180069542: xor rbx, r11
    rbx = t58;

    // 0x180069545: imul rbx, r11
    rbx = t59;

    // 0x180069549: mov rcx, rbx
    rcx = v3950;

    // 0x18006954c: shr rcx, 0x3c
    rcx = t60;

    // 0x180069550: mov rdi, rbx
    rdi = v3950;

    // 0x180069553: shr rdi, 0x20
    rdi = t61;

    // 0x180069557: shr rdi, cl
    rdi = t62;

    // 0x18006955a: imul r8, r10
    r8 = t63;

    // 0x18006955e: xor rdi, rbx
    rdi = t64;

    // 0x180069561: imul rdi, r11
    rdi = t65;

    // 0x180069565: xor r8, rdi
    r8 = t66;

    // 0x180069572: mov r11, rax
    r11 = v3888;

    // 0x180069575: xor r11, r10
    r11 = t67;

    // 0x180069578: imul r11, r10
    r11 = t68;

    // 0x18006957c: mov rcx, r11
    rcx = v4012;

    // 0x18006957f: shr rcx, 0x3c
    rcx = t69;

    // 0x180069583: mov rbx, r11
    rbx = v4012;

    // 0x180069586: shr rbx, 0x20
    rbx = t70;

    // 0x18006958a: shr rbx, cl
    rbx = t71;

    // 0x180069597: xor rcx, r8
    rcx = t72;

    // 0x18006959a: xor rbx, r11
    rbx = t73;

    // 0x18006959d: imul rbx, r10
    rbx = t74;

    // 0x1800695a1: xor rbx, rdi
    rbx = t75;

    // 0x1800695ae: xor r8, rbx
    r8 = t76;

    // 0x1800695b1: or r8, rcx
    r8 = t77;

    // 0x1800695be: mov r11, rax
    r11 = v3888;

    // 0x1800695c1: xor r11, r10
    r11 = t78;

    // 0x1800695c4: imul r11, r10
    r11 = t79;

    // 0x1800695c8: mov rcx, r11
    rcx = v4095;

    // 0x1800695cb: shr rcx, 0x3c
    rcx = t80;

    // 0x1800695cf: mov rbx, r11
    rbx = v4095;

    // 0x1800695d2: shr rbx, 0x20
    rbx = t81;

    // 0x1800695d6: shr rbx, cl
    rbx = t82;

    // 0x1800695d9: xor rbx, r11
    rbx = t83;

    // 0x1800695dc: imul rbx, r10
    rbx = t84;

    // 0x1800695e0: xor rbx, rdi
    rbx = t85;

    // 0x1800695ed: xor rcx, rbx
    rcx = t86;

    // 0x180069604: sub rbx, r12
    rbx = t87;

    // 0x18006960d: or rcx, r8
    rcx = t88;

    // 0x180069610: sete dl
    rdx = t89;

    // 0x18006961d: xor rax, r8
    rax = t90;

    // 0x180069620: imul rax, r8
    rax = t91;

    // 0x180069624: mov rcx, rax
    rcx = v4210;

    // 0x180069627: shr rcx, 0x3c
    rcx = t92;

    // 0x18006962b: mov r10, rax
    r10 = v4210;

    // 0x18006962e: shr r10, 0x20
    r10 = t93;

    // 0x180069632: shr r10, cl
    r10 = t94;

    // 0x180069635: xor r10, rax
    r10 = t95;

    // 0x180069638: imul r10, r8
    r10 = t96;

    // 0x18006963c: xor r10, rdi
    r10 = t97;

    // 0x180069646: mov rax, r10
    rax = v4250;

    // 0x180069649: sub rax, r12
    rax = t98;

    // 0x18006964c: sub rax, rbx
    rax = v4270;

    // 0x180069659: add r8, rax
    r8 = t99;

    // 0x180069666: mov r10, r13
    r10 = v2909;

    // 0x180069669: xor r10, rdi
    r10 = v4296;

    // 0x180069670: mov rcx, r10
    rcx = v4307;

    // 0x180069677: mov rax, r10
    rax = v4307;

    // 0x18006968b: mov r14, r13
    r14 = v2909;

    // 0x18006968e: xor r14, r11
    r14 = v4336;

    // 0x180069695: mov rcx, r14
    rcx = v4347;

    // 0x18006969c: mov r15, r14
    r15 = v4347;

    // 0x1800696ce: mov r11, r13
    r11 = v2909;

    // 0x1800696d1: xor r11, r10
    r11 = v4414;

    // 0x1800696d8: mov rcx, r11
    rcx = v4425;

    // 0x1800696df: mov r14, r11
    r14 = v4425;

    // 0x18006970b: or rcx, rdi
    rcx = v4407;

    // 0x18006971c: mov r11, r13
    r11 = v2909;

    // 0x180069723: xor r11, r10
    r11 = v4512;

    // 0x18006972a: mov rcx, r11
    rcx = v4534;

    // 0x180069731: mov r14, r11
    r14 = v4534;

    // 0x180069763: mov r9, rdx
    r9 = v4604;

    // 0x180069774: mov rdi, r13
    rdi = v2909;

    // 0x180069777: xor rdi, rdx
    rdi = v4624;

    // 0x18006977e: mov rcx, rdi
    rcx = v4635;

    // 0x180069785: mov r10, rdi
    r10 = v4635;

    // 0x1800697a0: mov rax, r10
    rax = v4675;

    // 0x1800697a3: sub rax, r12
    rax = t100;

    // 0x1800697a6: sub rax, rbx
    rax = v4695;

    // 0x1800697a9: sub rax, r8
    rax = v4703;

    // 0x1800697b6: add r13, rax
    r13 = t101;

    // 0x1800697b9: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1800697c0: mov rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x1800697cb: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x1800697d9: mov r15, qword ptr [rsi + 0xa0]
    r15 = v2055;

    // 0x1800697f2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3111;

    // 0x180069806: add rax, r12
    rax = v3880;

    // 0x180069809: add rax, r13
    rax = v4806;

    // 0x180069816: mov r10, r14
    r10 = v4787;

    // 0x180069819: xor r10, r9
    r10 = v4822;

    // 0x180069820: mov rcx, r10
    rcx = v4833;

    // 0x180069827: mov rdi, r10
    rdi = v4833;

    // 0x18006983b: sub rsi, rax
    rsi = t102;

    // 0x18006984f: mov r10, r14
    r10 = v4787;

    // 0x180069852: xor r10, r9
    r10 = v4883;

    // 0x180069859: mov rcx, r10
    rcx = v4894;

    // 0x180069860: mov rax, r10
    rax = v4894;

    // 0x18006988b: mov r10, r14
    r10 = v4787;

    // 0x18006988e: xor r10, rdi
    r10 = v4950;

    // 0x180069895: mov rcx, r10
    rcx = v4961;

    // 0x18006989c: mov r11, r10
    r11 = v4961;

    // 0x1800698bd: mov r10, qword ptr [rbp - 0x18]
    r10 = v2851;

    // 0x1800698e8: mov r10, r14
    r10 = v4787;

    // 0x1800698eb: xor r10, r9
    r10 = v5061;

    // 0x1800698f2: mov rcx, r10
    rcx = v5072;

    // 0x1800698f9: mov r11, r10
    r11 = v5072;

    // 0x180069929: mov r10, r14
    r10 = v4787;

    // 0x18006992c: xor r10, r9
    r10 = v5138;

    // 0x180069933: mov rcx, r10
    rcx = v5149;

    // 0x18006993a: mov r11, r10
    r11 = v5149;

    // 0x18006995b: sub r11, r12
    r11 = t103;

    // 0x18006995e: sub r11, rbx
    r11 = v5216;

    // 0x180069961: sub r11, r8
    r11 = v5224;

    // 0x180069964: sub r11, r13
    r11 = v5232;

    // 0x180069967: sub r11, rsi
    r11 = v5240;

    // 0x180069974: add rax, r11
    rax = t104;

    // 0x180069977: add r12, qword ptr [rbp - 0x50]
    r12 = t105;

    // 0x18006997b: add r12, qword ptr [rbp - 0x10]
    r12 = v5266;

    // 0x18006997f: add r12, r13
    r12 = v5274;

    // 0x180069982: add r12, rsi
    r12 = v5282;

    // 0x18006998f: add rcx, r12
    rcx = t106;

    // 0x180069996: add rcx, rax
    rcx = v5300;

    // 0x1800699ac: add r8, qword ptr [rbp - 0x20]
    r8 = v3583;

    // 0x1800699b0: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3748;

    // 0x1800699b4: or rbx, qword ptr [rbp - 0x68]
    rbx = v5345;

    // 0x1800699b8: mov rax, qword ptr [rbp - 0x60]
    rax = v4604;

    // 0x1800699bc: or rax, qword ptr [rbp - 0x70]
    rax = v4481;

    // 0x1800699c4: or rbx, rax
    rbx = v5347;

    // 0x1800699cb: imul rbx, qword ptr [rbp - 0x58]
    rbx = t107;

    // 0x1800699d0: add r8, rbx
    r8 = t108;

    // 0x1800699f8: mov r9, r14
    r9 = v4787;

    // 0x1800699ff: mov r13, r14
    r13 = v4787;

    // 0x180069a3d: mov r10, r14
    r10 = v4787;

    // 0x180069a44: mov r11, r14
    r11 = v4787;

    // 0x180069a7f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3640;

    // 0x180069aa2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3598;

    // 0x180069aa9: sub rdx, rbx
    rdx = t109;

    // 0x180069aac: add rdx, rax
    rdx = t110;

    // 0x180069abe: add rdx, rax
    rdx = t111;

    // 0x180069ac1: mov rax, qword ptr [rbp - 0x58]
    rax = v3621;

    // 0x180069ac5: sub rax, rbx
    rax = t112;

    // 0x180069acd: add r8, rdx
    r8 = v5396;

    // 0x180069ad0: sub rax, rdx
    rax = v5766;

    // 0x180069ad3: mov r12, qword ptr [rbp - 0x88]
    r12 = v5180;

    // 0x180069ade: add rax, r8
    rax = v5778;

    // 0x180069ae1: mov rbx, rax
    rbx = v5800;

    // 0x180069aee: mov r8, qword ptr [rbp - 0x28]
    r8 = v2909;

    // 0x180069af2: mov rsi, r8
    rsi = v5812;

    // 0x180069af5: xor rsi, rax
    rsi = v5810;

    // 0x180069afc: mov rcx, rsi
    rcx = v5823;

    // 0x180069b03: mov rdx, rsi
    rdx = v5823;

    // 0x180069b17: xor r8, rdi
    r8 = v5852;

    // 0x180069b1e: mov rcx, r8
    rcx = v5861;

    // 0x180069b25: mov r9, r8
    r9 = v5861;

    // 0x180069b5a: mov rsi, rcx
    rsi = v5930;

    // 0x180069b5d: and rsi, r15
    rsi = t113;

    // 0x180069b60: add rsi, rsi
    rsi = t114;

    // 0x180069b63: lea rax, [rcx + r15]
    rax = t115;

    // 0x180069b67: mov rdx, rax
    rdx = v5955;

    // 0x180069b6a: sub rax, rsi
    rax = t116;

    // 0x180069b6d: mov rsi, r15
    rsi = v4768;

    // 0x180069b70: shr rsi, 0x22
    rsi = t117;

    // 0x180069b74: mov rdi, rcx
    rdi = v5930;

    // 0x180069b7b: and esi, edi
    rsi = t118;

    // 0x180069b87: mov r9, r15
    r9 = v4768;

    // 0x180069b8a: and r9, rdi
    r9 = t119;

    // 0x180069b8d: and rdx, rdi
    rdx = t120;

    // 0x180069b90: mov r10, r15
    r10 = v4768;

    // 0x180069b93: shr r10, 0x23
    r10 = t121;

    // 0x180069b97: mov r8, rcx
    r8 = v5930;

    // 0x180069ba1: adc r8d, r10d
    r8 = t122;

    // 0x180069ba4: and rax, rdi
    rax = t123;

    // 0x180069baa: sbb r8d, esi
    r8 = t124;

    // 0x180069bad: mov r11, qword ptr [rbp - 0x40]
    r11 = v2673;

    // 0x180069bb1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5312;

    // 0x180069bbc: shl r8, 0x23
    r8 = t125;

    // 0x180069bc0: or r8, rax
    r8 = t126;

    // 0x180069bc3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3213;

    // 0x180069bc7: or rsi, qword ptr [rbp - 0xd8]
    rsi = v3242;

    // 0x180069bd2: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3182;

    // 0x180069bd9: or rsi, rbx
    rsi = v6130;

    // 0x180069bdc: or rsi, qword ptr [rbp - 0x18]
    rsi = v5374;

    // 0x180069be0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2818;

    // 0x180069beb: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4770;

    // 0x180069bf2: sub rdx, r13
    rdx = v6159;

    // 0x180069bfb: mov r10, r12
    r10 = v5794;

    // 0x180069bfe: or rax, r12
    rax = v6171;

    // 0x180069c01: imul rax, rdx
    rax = v6161;

    // 0x180069c05: mov r9, qword ptr [rbp - 0x98]
    r9 = v4755;

    // 0x180069c0c: sub r9, r8
    r9 = t127;

    // 0x180069c0f: mov rdx, r9
    rdx = v6193;

    // 0x180069c12: imul rdx, rsi
    rdx = t128;

    // 0x180069c16: add rax, r13
    rax = v6187;

    // 0x180069c19: sub r13, r8
    r13 = t129;

    // 0x180069c1c: sub r13, rdx
    r13 = t130;

    // 0x180069c1f: sub r9, rdx
    r9 = t131;

    // 0x180069c22: add rdx, r8
    rdx = t132;

    // 0x180069c25: mov r12, qword ptr [rbp - 0x48]
    r12 = v5028;

    // 0x180069c2d: add rdx, r13
    rdx = v6239;

    // 0x180069c30: sub r9, r13
    r9 = v6231;

    // 0x180069c33: mov r13, r10
    r13 = v6178;

    // 0x180069c3a: add r9, rdx
    r9 = v6253;

    // 0x180069c44: sub r15, r8
    r15 = t133;

    // 0x180069c47: imul rsi, r15
    rsi = t134;

    // 0x180069c4b: sub r14, r8
    r14 = t129;

    // 0x180069c4e: lea rdx, [rsi + r8]
    rdx = t135;

    // 0x180069c52: sub r14, rsi
    r14 = t136;

    // 0x180069c55: sub r15, rsi
    r15 = t137;

    // 0x180069c5c: add rdx, r14
    rdx = v6314;

    // 0x180069c5f: sub r15, r14
    r15 = v6324;

    // 0x180069c66: add r15, rdx
    r15 = v6336;

    // 0x180069c77: mov rax, rdi
    rax = v6146;

    // 0x180069c7e: mov rdx, rax
    rdx = v6395;

    // 0x180069c81: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2805;

    // 0x180069c88: mov rax, rdi
    rax = v6405;

    // 0x180069c94: or rsi, rax
    rsi = v6416;

    // 0x180069ca1: imul rax, rsi
    rax = v6425;

    // 0x180069caf: imul rdx, rsi
    rdx = v6431;

    // 0x180069cb6: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v6437;

    // 0x180069cbe: add rdx, rdi
    rdx = v6433;

    // 0x180069cc7: mov rcx, r12
    rcx = v6247;

    // 0x180069cca: mov r15, qword ptr [rbp - 0x68]
    r15 = v4153;

    // 0x180069cce: or rcx, r15
    rcx = v6475;

    // 0x180069cd1: mov r14, qword ptr [rbp - 0x78]
    r14 = v3748;

    // 0x180069cd5: or rcx, r14
    rcx = v6484;

    // 0x180069cd8: mov r10, qword ptr [rbp - 0x20]
    r10 = v5356;

    // 0x180069cdc: or rcx, r10
    rcx = v6486;

    // 0x180069cdf: or rcx, r13
    rcx = v6495;

    // 0x180069ce2: imul rdx, rcx
    rdx = t138;

    // 0x180069ce6: add rdx, rax
    rdx = t139;

    // 0x180069cfa: add rax, qword ptr [rbp - 0xc8]
    rax = t140;

    // 0x180069d0b: mov r9, qword ptr [rbp - 0x28]
    r9 = v2909;

    // 0x180069d0f: mov rdi, r9
    rdi = v6544;

    // 0x180069d12: xor rdi, rdx
    rdi = v6542;

    // 0x180069d19: mov rcx, rdi
    rcx = v6555;

    // 0x180069d20: mov rsi, rdi
    rsi = v6555;

    // 0x180069d37: xor r9, rdi
    r9 = v6591;

    // 0x180069d3e: mov rcx, r9
    rcx = v6600;

    // 0x180069d45: mov r8, r9
    r8 = v6600;

    // 0x180069d6a: imul rax, r14
    rax = t141;

    // 0x180069d78: sub rdx, rax
    rdx = t142;

    // 0x180069d7f: sub rcx, rax
    rcx = t143;

    // 0x180069d82: mov r9, qword ptr [rbp - 0x50]
    r9 = v4729;

    // 0x180069d86: sub rcx, rdx
    rcx = v6678;

    // 0x180069d89: sub rcx, r9
    rcx = t144;

    // 0x180069d96: add rsi, rcx
    rsi = t145;

    // 0x180069d9d: add rax, r9
    rax = t146;

    // 0x180069da0: add rax, rdx
    rax = v6718;

    // 0x180069dad: add rcx, rax
    rcx = t147;

    // 0x180069db0: add rcx, rsi
    rcx = v6736;

    // 0x180069dba: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6112;

    // 0x180069dbe: or rsi, r14
    rsi = v6484;

    // 0x180069dc1: or rsi, rbx
    rsi = v6765;

    // 0x180069dce: imul rax, rsi
    rax = t148;

    // 0x180069dd2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4742;

    // 0x180069dd9: add rax, rcx
    rax = t149;

    // 0x180069ddc: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4250;

    // 0x180069de3: sub rcx, r8
    rcx = t150;

    // 0x180069de6: add rcx, qword ptr [rbp - 0xb8]
    rcx = t151;

    // 0x180069df7: add rdx, rcx
    rdx = t152;

    // 0x180069dfa: add r8, r9
    r8 = t153;

    // 0x180069e07: add rcx, r8
    rcx = t154;

    // 0x180069e0a: mov r8, qword ptr [rbp - 0x60]
    r8 = v4604;

    // 0x180069e12: add rcx, rdx
    rcx = v6833;

    // 0x180069e26: imul rcx, rsi
    rcx = t155;

    // 0x180069e34: add rdx, rcx
    rdx = t156;

    // 0x180069e3b: sub rcx, rdx
    rcx = v6868;

    // 0x180069e48: add rsi, rcx
    rsi = t157;

    // 0x180069e50: sub rcx, rsi
    rcx = v6886;

    // 0x180069e5d: add rdi, rcx
    rdi = t158;

    // 0x180069e64: or r13, r12
    r13 = v6247;

    // 0x180069e67: sub rcx, rdi
    rcx = v6908;

    // 0x180069e74: add r8, rcx
    r8 = t159;

    // 0x180069e7b: add rax, rdx
    rax = v6787;

    // 0x180069e7e: add rax, rsi
    rax = v6959;

    // 0x180069e81: add rax, rdi
    rax = v6967;

    // 0x180069e84: add rax, r8
    rax = v6975;

    // 0x180069e91: add rcx, rax
    rcx = t160;

    // 0x180069e94: add rcx, qword ptr [rbp - 0x10]
    rcx = t161;

    // 0x180069e98: mov r12, r11
    r12 = v6070;

    // 0x180069ea2: pop rbp
    rbp = v2057;

    // 0x18040ab2e: mov rsp, r12
    rsp = v7009;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5808;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6275;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6356;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6207;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v6513;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v7053;

    // 0x180185c2c: mov r8, rcx
    r8 = v7051;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v7219;

    // 0x180185c78: imul rax, rdx
    rax = t162;

    // 0x180185c7c: mov rbp, rax
    rbp = v7239;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t163;

    // 0x180185c83: mov rcx, rax
    rcx = v7239;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t164;

    // 0x180185c8a: shr rbp, cl
    rbp = t165;

    // 0x180185ca1: xor rbp, rax
    rbp = t166;

    // 0x180185cae: imul rbp, rdx
    rbp = t167;

    // 0x180185cb2: xor rbp, r15
    rbp = t168;

    // 0x180185e2a: imul rax, rbp
    rax = t169;

    // 0x180185e2e: xor r14, r15
    r14 = t170;

    // 0x180185e31: xor r14, rax
    r14 = t171;

    // 0x180185e34: imul rsi, rbp
    rsi = t172;

    // 0x180185e38: xor rbx, r15
    rbx = t173;

    // 0x180185e3b: xor rbx, rsi
    rbx = t174;

    // 0x180185e3e: imul rdi, rbp
    rdi = t175;

    // 0x180185e42: xor rdi, r10
    rdi = t176;

    // 0x180185e45: imul r12, rbp
    r12 = t177;

    // 0x180185e50: neg r12
    r12 = t178;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t179;

    // 0x180185e6c: neg rax
    rax = t180;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t181;

    // 0x180185e88: neg rax
    rax = t182;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t183;

    // 0x180185e9a: neg r13
    r13 = t184;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t185;

    // 0x180185eac: sub rax, r9
    rax = t186;

    // 0x180185eaf: mov r8, r14
    r8 = v7322;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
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
    *(uint8_t*)0x7fff001fee7f = t194;
    *(uint8_t*)0x7fff001fee7e = t195;
    *(uint8_t*)0x7fff001fee7d = t196;
    *(uint8_t*)0x7fff001fee7c = t197;
    *(uint8_t*)0x7fff001fee7b = t198;
    *(uint8_t*)0x7fff001fee7a = t199;
    *(uint8_t*)0x7fff001fee79 = t200;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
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
    *(uint8_t*)0x7fff001feebf = t208;
    *(uint8_t*)0x7fff001feebe = t209;
    *(uint8_t*)0x7fff001feebd = t210;
    *(uint8_t*)0x7fff001feebc = t211;
    *(uint8_t*)0x7fff001feebb = t212;
    *(uint8_t*)0x7fff001feeba = t213;
    *(uint8_t*)0x7fff001feeb9 = t214;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t215;
    *(uint8_t*)0x7fff001feec6 = t216;
    *(uint8_t*)0x7fff001feec5 = t217;
    *(uint8_t*)0x7fff001feec4 = t218;
    *(uint8_t*)0x7fff001feec3 = t219;
    *(uint8_t*)0x7fff001feec2 = t220;
    *(uint8_t*)0x7fff001feec1 = t221;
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
    *(uint8_t*)0x7fff001feee7 = t222;
    *(uint8_t*)0x7fff001feee6 = t223;
    *(uint8_t*)0x7fff001feee5 = t224;
    *(uint8_t*)0x7fff001feee4 = t225;
    *(uint8_t*)0x7fff001feee3 = t226;
    *(uint8_t*)0x7fff001feee2 = t227;
    *(uint8_t*)0x7fff001feee1 = t228;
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
    *(uint8_t*)0x7fff001feeff = t229;
    *(uint8_t*)0x7fff001feefe = t230;
    *(uint8_t*)0x7fff001feefd = t231;
    *(uint8_t*)0x7fff001feefc = t232;
    *(uint8_t*)0x7fff001feefb = t233;
    *(uint8_t*)0x7fff001feefa = t234;
    *(uint8_t*)0x7fff001feef9 = t235;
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
    *(uint8_t*)0x7fff001fef0f = t236;
    *(uint8_t*)0x7fff001fef0e = t237;
    *(uint8_t*)0x7fff001fef0d = t238;
    *(uint8_t*)0x7fff001fef0c = t239;
    *(uint8_t*)0x7fff001fef0b = t240;
    *(uint8_t*)0x7fff001fef0a = t241;
    *(uint8_t*)0x7fff001fef09 = t242;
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
    *(uint8_t*)0x7fff001fef37 = t243;
    *(uint8_t*)0x7fff001fef36 = t244;
    *(uint8_t*)0x7fff001fef35 = t245;
    *(uint8_t*)0x7fff001fef34 = t246;
    *(uint8_t*)0x7fff001fef33 = t247;
    *(uint8_t*)0x7fff001fef32 = t248;
    *(uint8_t*)0x7fff001fef31 = t249;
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
    *(uint8_t*)0x7fff001fef67 = t250;
    *(uint8_t*)0x7fff001fef66 = t251;
    *(uint8_t*)0x7fff001fef65 = t252;
    *(uint8_t*)0x7fff001fef64 = t253;
    *(uint8_t*)0x7fff001fef63 = t254;
    *(uint8_t*)0x7fff001fef62 = t255;
    *(uint8_t*)0x7fff001fef61 = t256;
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
    *(uint8_t*)0x7fff001fef7f = t257;
    *(uint8_t*)0x7fff001fef7e = t258;
    *(uint8_t*)0x7fff001fef7d = t259;
    *(uint8_t*)0x7fff001fef7c = t260;
    *(uint8_t*)0x7fff001fef7b = t261;
    *(uint8_t*)0x7fff001fef7a = t262;
    *(uint8_t*)0x7fff001fef79 = t263;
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
    *(uint8_t*)0x7fff001fefbf = t264;
    *(uint8_t*)0x7fff001fefbe = t265;
    *(uint8_t*)0x7fff001fefbd = t266;
    *(uint8_t*)0x7fff001fefbc = t267;
    *(uint8_t*)0x7fff001fefbb = t268;
    *(uint8_t*)0x7fff001fefba = t269;
    *(uint8_t*)0x7fff001fefb9 = t270;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b8bee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814a70f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814a710a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180069151: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18006915c: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x180069170: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x180069189: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7c16f8b645ab7e67;

    // 0x18006918c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18006919d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7c16f8b645ab7e68;

    // 0x1800691b8: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x32;
    *(uint8_t*)0x7fff001fee06 = 0xf6;
    *(uint8_t*)0x7fff001fee05 = 0xa9;
    *(uint8_t*)0x7fff001fee04 = 0xe5;
    *(uint8_t*)0x7fff001fee03 = 0xa0;
    *(uint8_t*)0x7fff001fee02 = 0xea;
    *(uint8_t*)0x7fff001fee01 = 0x16;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x180069288: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3111;

    // 0x18006928c: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2851;

    // 0x1800692a9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800692b0: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3182;

    // 0x1800692cf: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3213;

    // 0x1800692e7: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3242;

    // 0x180069416: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3271;

    // 0x180069421: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t271;
    *(uint8_t*)0x7fff001fee16 = t272;
    *(uint8_t*)0x7fff001fee15 = t273;
    *(uint8_t*)0x7fff001fee14 = t274;
    *(uint8_t*)0x7fff001fee13 = t275;
    *(uint8_t*)0x7fff001fee12 = t276;
    *(uint8_t*)0x7fff001fee11 = t277;
    *(uint64_t*)0x7fff001fee10 = v3583;

    // 0x180069428: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t278;
    *(uint8_t*)0x7fff001fed8e = t279;
    *(uint8_t*)0x7fff001fed8d = t280;
    *(uint8_t*)0x7fff001fed8c = t281;
    *(uint8_t*)0x7fff001fed8b = t282;
    *(uint8_t*)0x7fff001fed8a = t283;
    *(uint8_t*)0x7fff001fed89 = t284;
    *(uint64_t*)0x7fff001fed88 = v3598;

    // 0x180069439: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t285;
    *(uint8_t*)0x7fff001fedde = t286;
    *(uint8_t*)0x7fff001feddd = t287;
    *(uint8_t*)0x7fff001feddc = t288;
    *(uint8_t*)0x7fff001feddb = t289;
    *(uint8_t*)0x7fff001fedda = t290;
    *(uint8_t*)0x7fff001fedd9 = t291;
    *(uint64_t*)0x7fff001fedd8 = v3621;

    // 0x180069441: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3640;

    // 0x18006948d: cmp r10, rcx
    *(bytes<0>*)<sym> = t292;

    // 0x180069498: and ecx, ebx
    *(bytes<0>*)<sym> = t293;

    // 0x18006949d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t294;
    *(uint8_t*)0x7fff001fedbe = t295;
    *(uint8_t*)0x7fff001fedbd = t296;
    *(uint8_t*)0x7fff001fedbc = t297;
    *(uint8_t*)0x7fff001fedbb = t298;
    *(uint8_t*)0x7fff001fedba = t299;
    *(uint8_t*)0x7fff001fedb9 = t300;
    *(uint64_t*)0x7fff001fedb8 = v3748;

    // 0x1800694cd: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t301;
    *(uint8_t*)0x7fff001fed6e = t302;
    *(uint8_t*)0x7fff001fed6d = t303;
    *(uint8_t*)0x7fff001fed6c = t304;
    *(uint8_t*)0x7fff001fed6b = t305;
    *(uint8_t*)0x7fff001fed6a = t306;
    *(uint8_t*)0x7fff001fed69 = t307;
    *(uint64_t*)0x7fff001fed68 = v3817;

    // 0x1800694fc: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc469b5cebd8edb1e;

    // 0x1800695f6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4153;

    // 0x18006963f: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t308;
    *(uint8_t*)0x7fff001fed76 = t309;
    *(uint8_t*)0x7fff001fed75 = t310;
    *(uint8_t*)0x7fff001fed74 = t311;
    *(uint8_t*)0x7fff001fed73 = t312;
    *(uint8_t*)0x7fff001fed72 = t313;
    *(uint8_t*)0x7fff001fed71 = t314;
    *(uint64_t*)0x7fff001fed70 = v4250;

    // 0x180069703: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4481;

    // 0x18006971f: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2909;

    // 0x180069752: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180069766: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4604;

    // 0x180069799: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x61;
    *(uint8_t*)0x7fff001fed7e = 0xb6;
    *(uint8_t*)0x7fff001fed7d = 0xbc;
    *(uint8_t*)0x7fff001fed7c = 0x7b;
    *(uint8_t*)0x7fff001fed7b = 0x17;
    *(uint8_t*)0x7fff001fed7a = 0xc0;
    *(uint8_t*)0x7fff001fed79 = 0xaf;
    *(uint64_t*)0x7fff001fed78 = v4675;

    // 0x1800697bc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xf7;
    *(uint8_t*)0x7fff001fede6 = 0xf0;
    *(uint8_t*)0x7fff001fede5 = 0x10;
    *(uint8_t*)0x7fff001fede4 = 0xd8;
    *(uint8_t*)0x7fff001fede3 = 0x6a;
    *(uint8_t*)0x7fff001fede2 = 0xc7;
    *(uint8_t*)0x7fff001fede1 = 0xbb;
    *(uint64_t*)0x7fff001fede0 = v4729;

    // 0x1800697c4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v4742;

    // 0x1800697d2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t315;
    *(uint8_t*)0x7fff001fed9e = t316;
    *(uint8_t*)0x7fff001fed9d = t317;
    *(uint8_t*)0x7fff001fed9c = t318;
    *(uint8_t*)0x7fff001fed9b = t319;
    *(uint8_t*)0x7fff001fed9a = t320;
    *(uint8_t*)0x7fff001fed99 = t321;
    *(uint64_t*)0x7fff001fed98 = v4755;

    // 0x1800697e7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v4770;

    // 0x180069802: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4793;

    // 0x1800698cc: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5028;

    // 0x180069919: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x98ce0532ef82f9e3;

    // 0x18006994a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5180;

    // 0x180069999: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
    *(uint64_t*)0x7fff001fee20 = v5312;

    // 0x1800699c0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5356;

    // 0x1800699c7: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t329;
    *(uint8_t*)0x7fff001fee1e = t330;
    *(uint8_t*)0x7fff001fee1d = t331;
    *(uint8_t*)0x7fff001fee1c = t332;
    *(uint8_t*)0x7fff001fee1b = t298;
    *(uint8_t*)0x7fff001fee1a = t299;
    *(uint8_t*)0x7fff001fee19 = t300;
    *(uint64_t*)0x7fff001fee18 = v5374;

    // 0x180069a0f: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180069a16: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180069a4f: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180069a5d: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180069a6d: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180069a79: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180069b7b: and esi, edi
    *(bytes<0>*)<sym> = t333;

    // 0x180069b9e: cmp rdx, r9
    *(bytes<0>*)<sym> = t334;

    // 0x180069ba1: adc r8d, r10d
    *(bytes<0>*)<sym> = t335;

    // 0x180069ba7: cmp rdx, rax
    *(bytes<0>*)<sym> = t336;

    // 0x180069baa: sbb r8d, esi
    *(bytes<0>*)<sym> = t337;

    // 0x180069bb5: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t338;
    *(uint8_t*)0x7fff001fee46 = t339;
    *(uint8_t*)0x7fff001fee45 = t340;
    *(uint8_t*)0x7fff001fee44 = t341;
    *(uint8_t*)0x7fff001fee43 = t342;
    *(uint8_t*)0x7fff001fee42 = t343;
    *(uint8_t*)0x7fff001fee41 = t344;
    *(uint64_t*)0x7fff001fee40 = v6072;

    // 0x180069bb8: mov qword ptr [r11 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t345;
    *(uint8_t*)0x7fff001feebe = t346;
    *(uint8_t*)0x7fff001feebd = t347;
    *(uint8_t*)0x7fff001feebc = t348;
    *(uint8_t*)0x7fff001feebb = t349;
    *(uint8_t*)0x7fff001feeba = t350;
    *(uint8_t*)0x7fff001feeb9 = t351;
    *(uint64_t*)0x7fff001feeb8 = v5808;

    // 0x180069bce: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6112;

    // 0x180069c3d: mov qword ptr [r11 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t352;
    *(uint8_t*)0x7fff001feec6 = t353;
    *(uint8_t*)0x7fff001feec5 = t354;
    *(uint8_t*)0x7fff001feec4 = t355;
    *(uint8_t*)0x7fff001feec3 = t356;
    *(uint8_t*)0x7fff001feec2 = t357;
    *(uint8_t*)0x7fff001feec1 = t358;
    *(uint64_t*)0x7fff001feec0 = v6275;

    // 0x180069c69: mov qword ptr [r11 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t359;
    *(uint8_t*)0x7fff001feee6 = t360;
    *(uint8_t*)0x7fff001feee5 = t361;
    *(uint8_t*)0x7fff001feee4 = t362;
    *(uint8_t*)0x7fff001feee3 = t363;
    *(uint8_t*)0x7fff001feee2 = t364;
    *(uint8_t*)0x7fff001feee1 = t365;
    *(uint64_t*)0x7fff001feee0 = v6356;

    // 0x180069c70: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6207;

    // 0x180069ce9: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t366;
    *(uint8_t*)0x7fff001fefb6 = t367;
    *(uint8_t*)0x7fff001fefb5 = t368;
    *(uint8_t*)0x7fff001fefb4 = t369;
    *(uint8_t*)0x7fff001fefb3 = t370;
    *(uint8_t*)0x7fff001fefb2 = t371;
    *(uint8_t*)0x7fff001fefb1 = t372;
    *(uint64_t*)0x7fff001fefb0 = v6513;

    // 0x180069db3: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t373;
    *(uint8_t*)0x7fff001fefde = t374;
    *(uint8_t*)0x7fff001fefdd = t375;
    *(uint8_t*)0x7fff001fefdc = t376;
    *(uint8_t*)0x7fff001fefdb = t377;
    *(uint8_t*)0x7fff001fefda = t378;
    *(uint8_t*)0x7fff001fefd9 = t379;
    *(uint64_t*)0x7fff001fefd8 = v6744;

    // 0x180069e15: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t380;
    *(uint8_t*)0x7fff001fefe6 = t381;
    *(uint8_t*)0x7fff001fefe5 = t382;
    *(uint8_t*)0x7fff001fefe4 = t383;
    *(uint8_t*)0x7fff001fefe3 = t384;
    *(uint8_t*)0x7fff001fefe2 = t385;
    *(uint8_t*)0x7fff001fefe1 = t386;
    *(uint64_t*)0x7fff001fefe0 = v6847;

    // 0x18040ab31: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x18040ab36;

    // 0x18040ab3e: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x18040ab43;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t387;
    *(uint8_t*)0x7fff001feff6 = t388;
    *(uint8_t*)0x7fff001feff5 = t389;
    *(uint8_t*)0x7fff001feff4 = t390;
    *(uint8_t*)0x7fff001feff3 = t391;
    *(uint8_t*)0x7fff001feff2 = t392;
    *(uint8_t*)0x7fff001feff1 = t393;
    *(uint64_t*)0x7fff001feff0 = v7059;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t394;
    *(uint8_t*)0x7fff001fefee = t395;
    *(uint8_t*)0x7fff001fefed = t396;
    *(uint8_t*)0x7fff001fefec = t397;
    *(uint8_t*)0x7fff001fefeb = t398;
    *(uint8_t*)0x7fff001fefea = t399;
    *(uint8_t*)0x7fff001fefe9 = t400;
    *(uint64_t*)0x7fff001fefe8 = v7063;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t401;
    *(uint8_t*)0x7fff001fefe6 = t402;
    *(uint8_t*)0x7fff001fefe5 = t403;
    *(uint8_t*)0x7fff001fefe4 = t404;
    *(uint8_t*)0x7fff001fefe3 = t405;
    *(uint8_t*)0x7fff001fefe2 = t406;
    *(uint8_t*)0x7fff001fefe1 = t407;
    *(uint64_t*)0x7fff001fefe0 = v7083;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7073;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t408;
    *(uint8_t*)0x7fff001fefd6 = t409;
    *(uint8_t*)0x7fff001fefd5 = t410;
    *(uint8_t*)0x7fff001fefd4 = t411;
    *(uint8_t*)0x7fff001fefd3 = t412;
    *(uint8_t*)0x7fff001fefd2 = t413;
    *(uint8_t*)0x7fff001fefd1 = t414;
    *(uint64_t*)0x7fff001fefd0 = v7079;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t415;
    *(uint8_t*)0x7fff001fefce = t416;
    *(uint8_t*)0x7fff001fefcd = t417;
    *(uint8_t*)0x7fff001fefcc = t418;
    *(uint8_t*)0x7fff001fefcb = t419;
    *(uint8_t*)0x7fff001fefca = t420;
    *(uint8_t*)0x7fff001fefc9 = t421;
    *(uint64_t*)0x7fff001fefc8 = v7037;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t422;
    *(uint8_t*)0x7fff001fefc6 = t423;
    *(uint8_t*)0x7fff001fefc5 = t424;
    *(uint8_t*)0x7fff001fefc4 = t425;
    *(uint8_t*)0x7fff001fefc3 = t426;
    *(uint8_t*)0x7fff001fefc2 = t427;
    *(uint8_t*)0x7fff001fefc1 = t428;
    *(uint64_t*)0x7fff001fefc0 = v7093;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t429;
    *(uint8_t*)0x7fff001fefbe = t430;
    *(uint8_t*)0x7fff001fefbd = t431;
    *(uint8_t*)0x7fff001fefbc = t432;
    *(uint8_t*)0x7fff001fefbb = t433;
    *(uint8_t*)0x7fff001fefba = t434;
    *(uint8_t*)0x7fff001fefb9 = t435;
    *(uint64_t*)0x7fff001fefb8 = v7071;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v7221;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t436;
    *(uint8_t*)0x7fff001fef9e = t437;
    *(uint8_t*)0x7fff001fef9d = t438;
    *(uint8_t*)0x7fff001fef9c = t439;
    *(uint8_t*)0x7fff001fef9b = t440;
    *(uint8_t*)0x7fff001fef9a = t441;
    *(uint8_t*)0x7fff001fef99 = t442;
    *(uint64_t*)0x7fff001fef98 = v7221;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa36cdd447d3cf601: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t443;
    *(uint8_t*)0xa36cdd447d3cf601 = t443;

    // 0xa36cdd447d3cf603: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t444;
    *(uint8_t*)0xa36cdd447d3cf601 = t444;

    // 0xa36cdd447d3cf605: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t445;
    *(uint8_t*)0xa36cdd447d3cf601 = t445;

    // 0xa36cdd447d3cf607: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t446;
    *(uint8_t*)0xa36cdd447d3cf601 = t446;

    // 0xa36cdd447d3cf609: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t447;
    *(uint8_t*)0xa36cdd447d3cf601 = t447;

    // 0xa36cdd447d3cf60b: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t448;
    *(uint8_t*)0xa36cdd447d3cf601 = t448;

    // 0xa36cdd447d3cf60d: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t449;
    *(uint8_t*)0xa36cdd447d3cf601 = t449;

    // 0xa36cdd447d3cf60f: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t450;
    *(uint8_t*)0xa36cdd447d3cf601 = t450;

    // 0xa36cdd447d3cf611: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t451;
    *(uint8_t*)0xa36cdd447d3cf601 = t451;

    // 0xa36cdd447d3cf613: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t452;
    *(uint8_t*)0xa36cdd447d3cf601 = t452;

    // 0xa36cdd447d3cf615: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t453;
    *(uint8_t*)0xa36cdd447d3cf601 = t453;

    // 0xa36cdd447d3cf617: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t454;
    *(uint8_t*)0xa36cdd447d3cf601 = t454;

    // 0xa36cdd447d3cf619: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t455;
    *(uint8_t*)0xa36cdd447d3cf601 = t455;

    // 0xa36cdd447d3cf61b: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t456;
    *(uint8_t*)0xa36cdd447d3cf601 = t456;

    // 0xa36cdd447d3cf61d: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t457;
    *(uint8_t*)0xa36cdd447d3cf601 = t457;

    // 0xa36cdd447d3cf61f: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t458;
    *(uint8_t*)0xa36cdd447d3cf601 = t458;

    // 0xa36cdd447d3cf621: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t459;
    *(uint8_t*)0xa36cdd447d3cf601 = t459;

    // 0xa36cdd447d3cf623: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t460;
    *(uint8_t*)0xa36cdd447d3cf601 = t460;

    // 0xa36cdd447d3cf625: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t461;
    *(uint8_t*)0xa36cdd447d3cf601 = t461;

    // 0xa36cdd447d3cf627: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t462;
    *(uint8_t*)0xa36cdd447d3cf601 = t462;

    // 0xa36cdd447d3cf629: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t463;
    *(uint8_t*)0xa36cdd447d3cf601 = t463;

    // 0xa36cdd447d3cf62b: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t464;
    *(uint8_t*)0xa36cdd447d3cf601 = t464;

    // 0xa36cdd447d3cf62d: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t465;
    *(uint8_t*)0xa36cdd447d3cf601 = t465;

    // 0xa36cdd447d3cf62f: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t466;
    *(uint8_t*)0xa36cdd447d3cf601 = t466;

    // 0xa36cdd447d3cf631: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t467;
    *(uint8_t*)0xa36cdd447d3cf601 = t467;

    // 0xa36cdd447d3cf633: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t468;
    *(uint8_t*)0xa36cdd447d3cf601 = t468;

    // 0xa36cdd447d3cf635: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t469;
    *(uint8_t*)0xa36cdd447d3cf601 = t469;

    // 0xa36cdd447d3cf637: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t470;
    *(uint8_t*)0xa36cdd447d3cf601 = t470;

    // 0xa36cdd447d3cf639: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t471;
    *(uint8_t*)0xa36cdd447d3cf601 = t471;

    // 0xa36cdd447d3cf63b: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t472;
    *(uint8_t*)0xa36cdd447d3cf601 = t472;

    // 0xa36cdd447d3cf63d: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t473;
    *(uint8_t*)0xa36cdd447d3cf601 = t473;

    // 0xa36cdd447d3cf63f: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t474;
    *(uint8_t*)0xa36cdd447d3cf601 = t474;

    // 0xa36cdd447d3cf641: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t475;
    *(uint8_t*)0xa36cdd447d3cf601 = t475;

    // 0xa36cdd447d3cf643: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t476;
    *(uint8_t*)0xa36cdd447d3cf601 = t476;

    // 0xa36cdd447d3cf645: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t477;
    *(uint8_t*)0xa36cdd447d3cf601 = t477;

    // 0xa36cdd447d3cf647: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t478;
    *(uint8_t*)0xa36cdd447d3cf601 = t478;

    // 0xa36cdd447d3cf649: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t479;
    *(uint8_t*)0xa36cdd447d3cf601 = t479;

    // 0xa36cdd447d3cf64b: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t480;
    *(uint8_t*)0xa36cdd447d3cf601 = t480;

    // 0xa36cdd447d3cf64d: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t481;
    *(uint8_t*)0xa36cdd447d3cf601 = t481;

    // 0xa36cdd447d3cf64f: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t482;
    *(uint8_t*)0xa36cdd447d3cf601 = t482;

    // 0xa36cdd447d3cf651: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t483;
    *(uint8_t*)0xa36cdd447d3cf601 = t483;

    // 0xa36cdd447d3cf653: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t484;
    *(uint8_t*)0xa36cdd447d3cf601 = t484;

    // 0xa36cdd447d3cf655: add byte ptr [rax], al
    *(uint8_t*)0xa36cdd447d3cf601 = t485;
    *(uint8_t*)0xa36cdd447d3cf601 = t485;
```
