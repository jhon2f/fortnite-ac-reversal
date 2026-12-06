# Devirtualized pseudocode — chain driver_140432002

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140432002` |
| seed | `0x50bd16d156b23d4a` |
| insns_emulated | `3654` |
| expected_insns | `1077` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b3d6333f4071fb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 999 |
| raw mem_writes | 6368 |
| stmts after lifting | 2421 |
| constant-only writes before fold | 1239 |
| constant-only writes after fold  | 1239 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 675 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x8b3d6333f405e55
   rcx = 0x1000
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8b3d6333f4071fd
```

## CSE common sub-expressions

```
    t1 = (v3398 ^ v3396)
    t2 = (v3402 * v3396)
    t3 = (v3413 >> 0x3c)
    t4 = (v3422 >> 0x20)
    t5 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
    t6 = (v3431 ^ v3409)
    t7 = (v3438 * v3396)
    t8 = (v3451 ^ v3449)
    t9 = (v3453 * v3449)
   t10 = (v3464 >> 0x3c)
   t11 = (v3473 >> 0x20)
   t12 = (v3475 >> (zext<64>(extract<7:0>(v3466)) & 0x3f))
   t13 = (v3482 ^ v3460)
   t14 = (v3489 * v3449)
   t15 = (v3445 ^ v3496)
   t16 = (v3509 ^ v3507)
   t17 = (v3524 * v3507)
   t18 = (v3535 >> 0x3c)
   t19 = (v3544 >> 0x20)
   t20 = (v3546 >> (zext<64>(extract<7:0>(v3537)) & 0x3f))
   t21 = (v3560 ^ v3500)
   t22 = (v3553 ^ v3531)
   t23 = (v3569 * v3507)
   t24 = (v3576 ^ v3496)
   t25 = (v3598 ^ v3580)
   t26 = (v3600 | v3562)
   t27 = concat(0x15b9b2abb352ed, ((v3658 == 1) ? 0x1 : 0x0))
   t28 = (v3664 ^ v3662)
   t29 = (v3666 * v3662)
   t30 = (v3677 >> 0x3c)
   t31 = (v3686 >> 0x20)
   t32 = (v3688 >> (zext<64>(extract<7:0>(v3679)) & 0x3f))
   t33 = (v3695 ^ v3673)
   t34 = (v3702 * v3662)
   t35 = concat(0x0, (0x1 & ((v3658 == 1) ? 0x1 : 0x0)))
   t36 = (v3709 ^ v3496)
   t37 = (v3727 ^ v3720)
   t38 = concat(0x0, ((v3734 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3741)
   t40 = zext<?>(v3744)
   t41 = (v3767 ^ v3765)
   t42 = (v3771 * v3765)
   t43 = (v3782 >> 0x3c)
   t44 = (v3791 >> 0x20)
   t45 = (v3793 >> (zext<64>(extract<7:0>(v3784)) & 0x3f))
   t46 = (v3820 ^ v3807)
   t47 = (v3822 * v3807)
   t48 = (v3833 >> 0x3c)
   t49 = (v3842 >> 0x20)
   t50 = (v3844 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
   t51 = (v3800 ^ v3778)
   t52 = (v3858 * v3765)
   t53 = (v3851 ^ v3829)
   t54 = (v3869 * v3807)
   t55 = (v3865 ^ v3876)
   t56 = (v3889 ^ v3880)
   t57 = (v3924 ^ v3909)
   t58 = (v3926 * v3909)
   t59 = (v3937 >> 0x3c)
   t60 = (v3946 >> 0x20)
   t61 = (v3948 >> (zext<64>(extract<7:0>(v3939)) & 0x3f))
   t62 = (v3955 ^ v3933)
   t63 = (v3962 * v3909)
   t64 = (v3969 ^ v3887)
   t65 = (v3991 ^ v3973)
   t66 = (v4015 ^ v4013)
   t67 = (v4017 * v4013)
   t68 = (v4028 >> 0x3c)
   t69 = (v4037 >> 0x20)
   t70 = (v4039 >> (zext<64>(extract<7:0>(v4030)) & 0x3f))
   t71 = (v4046 ^ v4024)
   t72 = (v4053 * v4013)
   t73 = (v4060 ^ v3887)
   t74 = (v4071 ^ v4064)
   t75 = (v4102 | v3891)
   t76 = (v4104 | v4073)
   t77 = concat(0x0, ((v4123 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4397)
   t79 = (v4504 | v3635)
   t80 = (v4398 | v4524)
   t81 = (v4561 * v4559)
   t82 = (v4589 * v4574)
   t83 = (v4591 - v4559)
   t84 = (v4625 + v4606)
   t85 = concat(extract<63:8>(v4627), 0x52)
   t86 = (v3729 | v3653)
   t87 = concat(extract<63:8>(v4606), ((v4662 == 0) ? 0x1 : 0x0))
   t88 = concat(extract<63:8>(v4606), (((v4662 == 0) ? 0x1 : 0x0) & 0x52))
   t89 = zext<?>(v4721)
   t90 = (v4722 | v4702)
   t91 = (v4731 * v4724)
   t92 = (v4737 + v4733)
   t93 = (v4739 * v2058)
   t94 = (v5826 ^ v5822)
   t95 = (v5828 * v5822)
   t96 = (v5839 >> 0x3c)
   t97 = (v5848 >> 0x20)
   t98 = (v5850 >> (zext<64>(extract<7:0>(v5841)) & 0x3f))
   t99 = (v5866 ^ v5864)
  t100 = (v5868 * v5864)
  t101 = (v5879 >> 0x3c)
  t102 = (v5888 >> 0x20)
  t103 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
  t104 = (v5857 ^ v5835)
  t105 = (v5904 * v5822)
  t106 = (v5897 ^ v5875)
  t107 = (v5915 * v5864)
  t108 = (v5911 ^ v5922)
  t109 = (v5933 + v5926)
  t110 = (v5945 ^ v5943)
  t111 = (v5947 * v5943)
  t112 = (v5958 >> 0x3c)
  t113 = (v5967 >> 0x20)
  t114 = (v5969 >> (zext<64>(extract<7:0>(v5960)) & 0x3f))
  t115 = (v5976 ^ v5954)
  t116 = (v5983 * v5943)
  t117 = (v5990 ^ v5922)
  t118 = (v6001 ^ v5994)
  t119 = (v6012 ^ v6010)
  t120 = (v6014 * v6010)
  t121 = (v6025 >> 0x3c)
  t122 = (v6034 >> 0x20)
  t123 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
  t124 = (v6043 ^ v6021)
  t125 = (v6050 * v6010)
  t126 = (v6057 ^ v5922)
  t127 = (v6068 ^ v6061)
  t128 = (v6098 * v6100)
  t129 = (v6117 * v6102)
  t130 = (v6119 - v6100)
  t131 = (v6070 | v6003)
  t132 = concat(0x0, ((v6184 == 1) ? 0x1 : 0x0))
  t133 = (v6190 ^ v6188)
  t134 = (v6192 * v6188)
  t135 = (v6203 >> 0x3c)
  t136 = (v6212 >> 0x20)
  t137 = (v6214 >> (zext<64>(extract<7:0>(v6205)) & 0x3f))
  t138 = (v6221 ^ v6199)
  t139 = (v6228 * v6188)
  t140 = (v6235 ^ v5922)
  t141 = concat(0x0, ((v6261 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6265)
  t143 = (v6266 * v5935)
  t144 = (v6277 - v6273)
  t145 = (v6289 ^ v6287)
  t146 = (v6291 * v6287)
  t147 = (v6302 >> 0x3c)
  t148 = (v6311 >> 0x20)
  t149 = (v6313 >> (zext<64>(extract<7:0>(v6304)) & 0x3f))
  t150 = (v6320 ^ v6298)
  t151 = (v6331 * v6287)
  t152 = (v6338 ^ v3496)
  t153 = (v6327 + v6273)
  t154 = (v6368 - v6360)
  t155 = (v6378 + v6370)
  t156 = (v6380 * v3745)
  t157 = (v6388 + v6360)
  t158 = (v6402 + v6400)
  t159 = (v6400 ^ v6412)
  t160 = (v6414 * v6412)
  t161 = (v6425 >> 0x3c)
  t162 = (v6434 >> 0x20)
  t163 = (v6436 >> (zext<64>(extract<7:0>(v6427)) & 0x3f))
  t164 = (v6443 ^ v6421)
  t165 = (v6450 * v6412)
  t166 = (v6457 ^ v3887)
  t167 = (v6468 - v6392)
  t168 = (v6461 - v6392)
  t169 = (v6482 - v6478)
  t170 = (v6538 + v6490)
  t171 = (v6540 * v4398)
  t172 = (v6478 + v6566)
  t173 = (v6570 + v6392)
  t174 = (v6580 - v6392)
  t175 = (v6582 - v6478)
  t176 = (v6590 - v6566)
  t177 = (v6606 - v6572)
  t178 = (v6630 + v6622)
  t179 = (v6572 + v4762)
  t180 = (v6656 + v6648)
  t181 = (v6691 * v6693)
  t182 = (v6699 * v6695)
  t183 = (v6705 * v6695)
  t184 = (v6701 + v6693)
  t185 = (v6742 - v6732)
  t186 = (v6752 - v6732)
  t187 = (v6744 + v6707)
  t188 = (v6796 * v6804)
  t189 = (v6734 + v6806)
  t190 = (v6788 - v6806)
  t191 = (v6707 - v6806)
  t192 = (v6868 * v4574)
  t193 = (v6870 + v5824)
  t194 = (v6404 * v6804)
  t195 = (v6886 - v6882)
  t196 = (v6896 - v6882)
  t197 = (v6874 + v6882)
  t198 = (v6724 - v7314)
  t199 = (v7316 * v4537)
  t200 = -(v7314)
  t201 = (v7342 - v7324)
  t202 = (v7314 + v7372)
  t203 = -(v7372)
  t204 = (v7410 | v3891)
  t205 = concat(extract<63:8>(v7380), 0x0)
  t206 = (v7412 | v3993)
  t207 = concat(extract<63:8>(v7485), ((v7435 == 0) ? 0x1 : 0x0))
  t208 = concat(extract<63:8>(v7485), (((v7435 == 0) ? 0x1 : 0x0) & 0x52))
  t209 = zext<?>(v7526)
  t210 = (v7542 * v7529)
  t211 = (v7550 + v7540)
  t212 = (v7603 + v7622)
  t213 = (v7624 & v7613)
  t214 = (v7622 >> 0x26)
  t215 = zext<?>(v7667)
  t216 = (v7668 << 0x26)
  t217 = (v7676 | v7626)
  t218 = (v7690 * v7683)
  t219 = (v7692 - v7637)
  t220 = (v7727 * v7729)
  t221 = (v7760 - v7758)
  t222 = (v7772 | v7770)
  t223 = (v7774 * v7762)
  t224 = (v7781 + v7758)
  t225 = (v7879 * v6102)
  t226 = (v7885 + v7804)
  t227 = (v7887 * v4537)
  t228 = (v7881 + v4855)
  t229 = (v7907 - v7895)
  t230 = (v7917 - v7895)
  t231 = (v7899 + v7895)
  t232 = (v7978 + v6342)
  t233 = (v7980 * v3745)
  t234 = (v7988 + v7992)
  t235 = (v8002 - v7994)
  t236 = (v8012 + v7994)
  t237 = (v8100 * v7770)
  t238 = (v8108 * v7770)
  t239 = (v8120 + v8116)
  t240 = (v8116 - v8130)
  t241 = (v8142 + v8134)
  t242 = (v8144 * v4398)
  t243 = (v8134 - v8152)
  t244 = (v8164 + v8156)
  t245 = (v8188 + v8186)
  t246 = (v8102 + v4801)
  t247 = (v8202 + v8130)
  t248 = (v8210 + v8152)
  t249 = (v8242 + v8234)
  t250 = (v8244 + v7439)
  t251 = extract<63:56>(v2048)
  t252 = extract<55:48>(v2048)
  t253 = extract<47:40>(v2048)
  t254 = extract<39:32>(v2048)
  t255 = extract<31:24>(v2048)
  t256 = extract<23:16>(v2048)
  t257 = extract<15:8>(v2048)
  t258 = extract<63:56>(v2050)
  t259 = extract<55:48>(v2050)
  t260 = extract<47:40>(v2050)
  t261 = extract<39:32>(v2050)
  t262 = extract<31:24>(v2050)
  t263 = extract<23:16>(v2050)
  t264 = extract<15:8>(v2050)
  t265 = extract<63:56>(v2054)
  t266 = extract<55:48>(v2054)
  t267 = extract<47:40>(v2054)
  t268 = extract<39:32>(v2054)
  t269 = extract<31:24>(v2054)
  t270 = extract<23:16>(v2054)
  t271 = extract<15:8>(v2054)
  t272 = extract<63:56>(v2058)
  t273 = extract<55:48>(v2058)
  t274 = extract<47:40>(v2058)
  t275 = extract<39:32>(v2058)
  t276 = extract<31:24>(v2058)
  t277 = extract<23:16>(v2058)
  t278 = extract<15:8>(v2058)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2053)
  t294 = extract<55:48>(v2053)
  t295 = extract<47:40>(v2053)
  t296 = extract<39:32>(v2053)
  t297 = extract<31:24>(v2053)
  t298 = extract<23:16>(v2053)
  t299 = extract<15:8>(v2053)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2057)
  t308 = extract<55:48>(v2057)
  t309 = extract<47:40>(v2057)
  t310 = extract<39:32>(v2057)
  t311 = extract<31:24>(v2057)
  t312 = extract<23:16>(v2057)
  t313 = extract<15:8>(v2057)
  t314 = extract<63:56>(v2403)
  t315 = extract<55:48>(v2403)
  t316 = extract<47:40>(v2403)
  t317 = extract<39:32>(v2403)
  t318 = extract<31:24>(v2403)
  t319 = extract<23:16>(v2403)
  t320 = extract<15:8>(v2403)
  t321 = extract<63:56>(v2059)
  t322 = extract<55:48>(v2059)
  t323 = extract<47:40>(v2059)
  t324 = extract<39:32>(v2059)
  t325 = extract<31:24>(v2059)
  t326 = extract<23:16>(v2059)
  t327 = extract<15:8>(v2059)
  t328 = extract<63:56>(v2049)
  t329 = extract<55:48>(v2049)
  t330 = extract<47:40>(v2049)
  t331 = extract<39:32>(v2049)
  t332 = extract<31:24>(v2049)
  t333 = extract<23:16>(v2049)
  t334 = extract<15:8>(v2049)
  t335 = extract<63:56>(v3400)
  t336 = extract<55:48>(v3400)
  t337 = extract<47:40>(v3400)
  t338 = extract<39:32>(v3400)
  t339 = extract<31:24>(v3400)
  t340 = extract<23:16>(v3400)
  t341 = extract<15:8>(v3400)
  t342 = extract<63:56>(v3496)
  t343 = extract<55:48>(v3496)
  t344 = extract<47:40>(v3496)
  t345 = extract<39:32>(v3496)
  t346 = extract<31:24>(v3496)
  t347 = extract<23:16>(v3496)
  t348 = extract<15:8>(v3496)
  t349 = (0x1 & ((v3658 == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v3740)
  t351 = (extract<31:0>(v3738) & v3741)
  t352 = extract<63:56>(v3745)
  t353 = extract<55:48>(v3745)
  t354 = extract<47:40>(v3745)
  t355 = extract<39:32>(v3745)
  t356 = extract<31:24>(v3744)
  t357 = extract<23:16>(v3744)
  t358 = extract<15:8>(v3744)
  t359 = extract<63:56>(v3891)
  t360 = extract<55:48>(v3891)
  t361 = extract<47:40>(v3891)
  t362 = extract<39:32>(v3891)
  t363 = extract<31:24>(v3891)
  t364 = extract<23:16>(v3891)
  t365 = extract<15:8>(v3891)
  t366 = extract<63:56>(v3769)
  t367 = extract<55:48>(v3769)
  t368 = extract<47:40>(v3769)
  t369 = extract<39:32>(v3769)
  t370 = extract<31:24>(v3769)
  t371 = extract<23:16>(v3769)
  t372 = extract<15:8>(v3769)
  t373 = extract<63:56>(v3887)
  t374 = extract<55:48>(v3887)
  t375 = extract<47:40>(v3887)
  t376 = extract<39:32>(v3887)
  t377 = extract<31:24>(v3887)
  t378 = extract<23:16>(v3887)
  t379 = extract<15:8>(v3887)
  t380 = extract<63:56>(v3993)
  t381 = extract<55:48>(v3993)
  t382 = extract<47:40>(v3993)
  t383 = extract<39:32>(v3993)
  t384 = extract<31:24>(v3993)
  t385 = extract<23:16>(v3993)
  t386 = extract<15:8>(v3993)
  t387 = extract<63:56>(v4073)
  t388 = extract<55:48>(v4073)
  t389 = extract<47:40>(v4073)
  t390 = extract<39:32>(v4073)
  t391 = extract<31:24>(v4073)
  t392 = extract<23:16>(v4073)
  t393 = extract<15:8>(v4073)
  t394 = (extract<31:0>(v4125) & 0x1)
  t395 = extract<63:56>(v4398)
  t396 = extract<55:48>(v4398)
  t397 = extract<47:40>(v4398)
  t398 = extract<39:32>(v4398)
  t399 = extract<31:24>(v4397)
  t400 = extract<23:16>(v4397)
  t401 = extract<15:8>(v4397)
  t402 = extract<63:56>(v4506)
  t403 = extract<55:48>(v4506)
  t404 = extract<47:40>(v4506)
  t405 = extract<39:32>(v4506)
  t406 = extract<31:24>(v4506)
  t407 = extract<23:16>(v4506)
  t408 = extract<15:8>(v4506)
  t409 = extract<63:56>(v4537)
  t410 = extract<55:48>(v4537)
  t411 = extract<47:40>(v4537)
  t412 = extract<39:32>(v4537)
  t413 = extract<31:24>(v4537)
  t414 = extract<23:16>(v4537)
  t415 = extract<15:8>(v4537)
  t416 = extract<63:56>(v4559)
  t417 = extract<55:48>(v4559)
  t418 = extract<47:40>(v4559)
  t419 = extract<39:32>(v4559)
  t420 = extract<31:24>(v4559)
  t421 = extract<23:16>(v4559)
  t422 = extract<15:8>(v4559)
  t423 = extract<63:56>(v4574)
  t424 = extract<55:48>(v4574)
  t425 = extract<47:40>(v4574)
  t426 = extract<39:32>(v4574)
  t427 = extract<31:24>(v4574)
  t428 = extract<23:16>(v4574)
  t429 = extract<15:8>(v4574)
  t430 = extract<63:56>(v4591)
  t431 = extract<55:48>(v4591)
  t432 = extract<47:40>(v4591)
  t433 = extract<39:32>(v4591)
  t434 = extract<31:24>(v4591)
  t435 = extract<23:16>(v4591)
  t436 = extract<15:8>(v4591)
  t437 = extract<63:56>(v4606)
  t438 = extract<55:48>(v4606)
  t439 = extract<47:40>(v4606)
  t440 = extract<39:32>(v4606)
  t441 = extract<31:24>(v4606)
  t442 = extract<23:16>(v4606)
  t443 = extract<15:8>(v4606)
  t444 = extract<63:56>(v4627)
  t445 = extract<55:48>(v4627)
  t446 = extract<47:40>(v4627)
  t447 = extract<39:32>(v4627)
  t448 = extract<31:24>(v4627)
  t449 = extract<23:16>(v4627)
  t450 = extract<15:8>(v4627)
  t451 = extract<63:56>(v4702)
  t452 = extract<55:48>(v4702)
  t453 = extract<47:40>(v4702)
  t454 = extract<39:32>(v4702)
  t455 = extract<31:24>(v4702)
  t456 = extract<23:16>(v4702)
  t457 = extract<15:8>(v4702)
  t458 = (((v4662 == 0) ? 0x1 : 0x0) & 0x52)
  t459 = zext<?>(v4720)
  t460 = extract<63:56>(v4747)
  t461 = extract<55:48>(v4747)
  t462 = extract<47:40>(v4747)
  t463 = extract<39:32>(v4747)
  t464 = extract<31:24>(v4747)
  t465 = extract<23:16>(v4747)
  t466 = extract<15:8>(v4747)
  t467 = extract<63:56>(v4775)
  t468 = extract<55:48>(v4775)
  t469 = extract<47:40>(v4775)
  t470 = extract<39:32>(v4775)
  t471 = extract<31:24>(v4775)
  t472 = extract<23:16>(v4775)
  t473 = extract<15:8>(v4775)
  t474 = extract<63:56>(v4803)
  t475 = extract<55:48>(v4803)
  t476 = extract<47:40>(v4803)
  t477 = extract<39:32>(v4803)
  t478 = extract<31:24>(v4803)
  t479 = extract<23:16>(v4803)
  t480 = extract<15:8>(v4803)
  t481 = extract<63:56>(v4816)
  t482 = extract<55:48>(v4816)
  t483 = extract<47:40>(v4816)
  t484 = extract<39:32>(v4816)
  t485 = extract<31:24>(v4816)
  t486 = extract<23:16>(v4816)
  t487 = extract<15:8>(v4816)
  t488 = extract<63:56>(v4829)
  t489 = extract<55:48>(v4829)
  t490 = extract<47:40>(v4829)
  t491 = extract<39:32>(v4829)
  t492 = extract<31:24>(v4829)
  t493 = extract<23:16>(v4829)
  t494 = extract<15:8>(v4829)
  t495 = extract<63:56>(v4842)
  t496 = extract<55:48>(v4842)
  t497 = extract<47:40>(v4842)
  t498 = extract<39:32>(v4842)
  t499 = extract<31:24>(v4842)
  t500 = extract<23:16>(v4842)
  t501 = extract<15:8>(v4842)
  t502 = extract<63:56>(v4855)
  t503 = extract<55:48>(v4855)
  t504 = extract<47:40>(v4855)
  t505 = extract<39:32>(v4855)
  t506 = extract<31:24>(v4855)
  t507 = extract<23:16>(v4855)
  t508 = extract<15:8>(v4855)
  t509 = extract<63:56>(v6102)
  t510 = extract<55:48>(v6102)
  t511 = extract<47:40>(v6102)
  t512 = extract<39:32>(v6102)
  t513 = extract<31:24>(v6102)
  t514 = extract<23:16>(v6102)
  t515 = extract<15:8>(v6102)
  t516 = extract<63:56>(v6119)
  t517 = extract<55:48>(v6119)
  t518 = extract<47:40>(v6119)
  t519 = extract<39:32>(v6119)
  t520 = extract<31:24>(v6119)
  t521 = extract<23:16>(v6119)
  t522 = extract<15:8>(v6119)
  t523 = extract<63:56>(v6134)
  t524 = extract<55:48>(v6134)
  t525 = extract<47:40>(v6134)
  t526 = extract<39:32>(v6134)
  t527 = extract<31:24>(v6134)
  t528 = extract<23:16>(v6134)
  t529 = extract<15:8>(v6134)
  t530 = extract<63:56>(v6153)
  t531 = extract<55:48>(v6153)
  t532 = extract<47:40>(v6153)
  t533 = extract<39:32>(v6153)
  t534 = extract<31:24>(v6153)
  t535 = extract<23:16>(v6153)
  t536 = extract<15:8>(v6153)
  t537 = (v6239 - v6246)
  t538 = (extract<31:0>(v6263) & extract<31:0>(v6186))
  t539 = extract<63:56>(v6342)
  t540 = extract<55:48>(v6342)
  t541 = extract<47:40>(v6342)
  t542 = extract<39:32>(v6342)
  t543 = extract<31:24>(v6342)
  t544 = extract<23:16>(v6342)
  t545 = extract<15:8>(v6342)
  t546 = extract<63:56>(v6672)
  t547 = extract<55:48>(v6672)
  t548 = extract<47:40>(v6672)
  t549 = extract<39:32>(v6672)
  t550 = extract<31:24>(v6672)
  t551 = extract<23:16>(v6672)
  t552 = extract<15:8>(v6672)
  t553 = extract<63:56>(v7439)
  t554 = extract<55:48>(v7439)
  t555 = extract<47:40>(v7439)
  t556 = extract<39:32>(v7439)
  t557 = extract<31:24>(v7439)
  t558 = extract<23:16>(v7439)
  t559 = extract<15:8>(v7439)
  t560 = extract<63:56>(v6860)
  t561 = extract<55:48>(v6860)
  t562 = extract<47:40>(v6860)
  t563 = extract<39:32>(v6860)
  t564 = extract<31:24>(v6860)
  t565 = extract<23:16>(v6860)
  t566 = extract<15:8>(v6860)
  t567 = extract<63:56>(v6938)
  t568 = extract<55:48>(v6938)
  t569 = extract<47:40>(v6938)
  t570 = extract<39:32>(v6938)
  t571 = extract<31:24>(v6938)
  t572 = extract<23:16>(v6938)
  t573 = extract<15:8>(v6938)
  t574 = extract<63:56>(v7485)
  t575 = extract<55:48>(v7485)
  t576 = extract<47:40>(v7485)
  t577 = extract<39:32>(v7485)
  t578 = extract<31:24>(v7485)
  t579 = extract<23:16>(v7485)
  t580 = extract<15:8>(v7485)
  t581 = extract<63:56>(v7402)
  t582 = extract<55:48>(v7402)
  t583 = extract<47:40>(v7402)
  t584 = extract<39:32>(v7402)
  t585 = extract<31:24>(v7402)
  t586 = extract<23:16>(v7402)
  t587 = extract<15:8>(v7402)
  t588 = (((v7435 == 0) ? 0x1 : 0x0) & 0x52)
  t589 = zext<?>(v7525)
  t590 = extract<63:56>(v7554)
  t591 = extract<55:48>(v7554)
  t592 = extract<47:40>(v7554)
  t593 = extract<39:32>(v7554)
  t594 = extract<31:24>(v7554)
  t595 = extract<23:16>(v7554)
  t596 = extract<15:8>(v7554)
  t597 = (v7626 - v7615)
  t598 = (extract<31:0>(v7645) + zext<?>(v7661))
  t599 = extract<63:56>(v7708)
  t600 = extract<55:48>(v7708)
  t601 = extract<47:40>(v7708)
  t602 = extract<39:32>(v7708)
  t603 = extract<31:24>(v7708)
  t604 = extract<23:16>(v7708)
  t605 = extract<15:8>(v7708)
  t606 = extract<63:56>(v7739)
  t607 = extract<55:48>(v7739)
  t608 = extract<47:40>(v7739)
  t609 = extract<39:32>(v7739)
  t610 = extract<31:24>(v7739)
  t611 = extract<23:16>(v7739)
  t612 = extract<15:8>(v7739)
  t613 = extract<63:56>(v7785)
  t614 = extract<55:48>(v7785)
  t615 = extract<47:40>(v7785)
  t616 = extract<39:32>(v7785)
  t617 = extract<31:24>(v7785)
  t618 = extract<23:16>(v7785)
  t619 = extract<15:8>(v7785)
  t620 = extract<63:56>(v7860)
  t621 = extract<55:48>(v7860)
  t622 = extract<47:40>(v7860)
  t623 = extract<39:32>(v7860)
  t624 = extract<31:24>(v7860)
  t625 = extract<23:16>(v7860)
  t626 = extract<15:8>(v7860)
  t627 = extract<63:56>(v7959)
  t628 = extract<55:48>(v7959)
  t629 = extract<47:40>(v7959)
  t630 = extract<39:32>(v7959)
  t631 = extract<31:24>(v7959)
  t632 = extract<23:16>(v7959)
  t633 = extract<15:8>(v7959)
  t634 = extract<63:56>(v8026)
  t635 = extract<55:48>(v8026)
  t636 = extract<47:40>(v8026)
  t637 = extract<39:32>(v8026)
  t638 = extract<31:24>(v8026)
  t639 = extract<23:16>(v8026)
  t640 = extract<15:8>(v8026)
  t641 = extract<7:0>(v8318)
  t642 = (0x2 * extract<7:0>(v8318))
  t643 = (0x3 * extract<7:0>(v8318))
  t644 = (0x4 * extract<7:0>(v8318))
  t645 = (0x5 * extract<7:0>(v8318))
  t646 = (0x6 * extract<7:0>(v8318))
  t647 = (0x7 * extract<7:0>(v8318))
  t648 = (0x8 * extract<7:0>(v8318))
  t649 = (0x9 * extract<7:0>(v8318))
  t650 = (0xa * extract<7:0>(v8318))
  t651 = (0xb * extract<7:0>(v8318))
  t652 = (0xc * extract<7:0>(v8318))
  t653 = (0xd * extract<7:0>(v8318))
  t654 = (0xe * extract<7:0>(v8318))
  t655 = (0xf * extract<7:0>(v8318))
  t656 = (0x10 * extract<7:0>(v8318))
  t657 = (0x11 * extract<7:0>(v8318))
  t658 = (0x12 * extract<7:0>(v8318))
  t659 = (0x13 * extract<7:0>(v8318))
  t660 = (0x14 * extract<7:0>(v8318))
  t661 = (0x15 * extract<7:0>(v8318))
  t662 = (0x16 * extract<7:0>(v8318))
  t663 = (0x17 * extract<7:0>(v8318))
  t664 = (0x18 * extract<7:0>(v8318))
  t665 = (0x19 * extract<7:0>(v8318))
  t666 = (0x1a * extract<7:0>(v8318))
  t667 = (0x1b * extract<7:0>(v8318))
  t668 = (0x1c * extract<7:0>(v8318))
  t669 = (0x1d * extract<7:0>(v8318))
  t670 = (0x1e * extract<7:0>(v8318))
  t671 = (0x1f * extract<7:0>(v8318))
  t672 = (0x20 * extract<7:0>(v8318))
  t673 = (0x21 * extract<7:0>(v8318))
  t674 = (0x22 * extract<7:0>(v8318))
  t675 = (0x23 * extract<7:0>(v8318))
  t676 = (0x24 * extract<7:0>(v8318))
  t677 = (0x25 * extract<7:0>(v8318))
  t678 = (0x26 * extract<7:0>(v8318))
  t679 = (0x27 * extract<7:0>(v8318))
  t680 = (0x28 * extract<7:0>(v8318))
  t681 = (0x29 * extract<7:0>(v8318))
  t682 = (0x2a * extract<7:0>(v8318))
  t683 = (0x2b * extract<7:0>(v8318))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14258c43c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f6ba9b: mov rbp, rsp
    rbp = v2783;

    // 0x141f6baa5: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141f6baad: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141f6bab5: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x141f6bad9: mov rcx, rax
    rcx = v2822;

    // 0x141f6badf: mov rdi, rdx
    rdi = v2813;

    // 0x141f6bb1a: mov r8, rdx
    r8 = v2921;

    // 0x141f6bb67: mov r9, r13
    r9 = v2807;

    // 0x141f6bb6a: xor r9, rsi
    r9 = v3016;

    // 0x141f6bb71: mov rcx, r9
    rcx = v3027;

    // 0x141f6bb78: mov rdx, r9
    rdx = v3027;

    // 0x141f6bb7f: shr rdx, cl
    rdx = v3042;

    // 0x141f6bb82: add rdi, rax
    rdi = v3008;

    // 0x141f6bb9a: mov rsi, r13
    rsi = v2807;

    // 0x141f6bb9d: xor rsi, rax
    rsi = v3086;

    // 0x141f6bba4: mov rcx, rsi
    rcx = v3097;

    // 0x141f6bbab: mov rdi, rsi
    rdi = v3097;

    // 0x141f6bbd6: mov rdx, r13
    rdx = v2807;

    // 0x141f6bbd9: xor rdx, rax
    rdx = v3153;

    // 0x141f6bbe0: mov rcx, rdx
    rcx = v3164;

    // 0x141f6bbe7: mov r9, rdx
    r9 = v3164;

    // 0x141f6bc1e: or rcx, rsi
    rcx = v3146;

    // 0x141f6bc2e: mov rsi, r13
    rsi = v2807;

    // 0x141f6bc31: xor rsi, rdx
    rsi = v3271;

    // 0x141f6bc38: mov rcx, rsi
    rcx = v3282;

    // 0x141f6bc3f: mov r10, rsi
    r10 = v3282;

    // 0x141f6bc93: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141f6bca5: mov rbx, rax
    rbx = v3394;

    // 0x141f6bca8: mov rsi, rax
    rsi = v3394;

    // 0x141f6bcab: xor rbx, rdx
    rbx = t1;

    // 0x141f6bcae: imul rbx, rdx
    rbx = t2;

    // 0x141f6bcb2: mov rcx, rbx
    rcx = v3409;

    // 0x141f6bcb5: shr rcx, 0x3c
    rcx = t3;

    // 0x141f6bcb9: mov rax, rbx
    rax = v3409;

    // 0x141f6bcbc: shr rax, 0x20
    rax = t4;

    // 0x141f6bcc0: shr rax, cl
    rax = t5;

    // 0x141f6bcc3: xor rax, rbx
    rax = t6;

    // 0x141f6bcc6: imul rax, rdx
    rax = t7;

    // 0x141f6bcd4: mov rbx, rsi
    rbx = v3400;

    // 0x141f6bcd7: xor rbx, rdx
    rbx = t8;

    // 0x141f6bcda: imul rbx, rdx
    rbx = t9;

    // 0x141f6bcde: mov rcx, rbx
    rcx = v3460;

    // 0x141f6bce1: shr rcx, 0x3c
    rcx = t10;

    // 0x141f6bce5: mov r8, rbx
    r8 = v3460;

    // 0x141f6bce8: shr r8, 0x20
    r8 = t11;

    // 0x141f6bcec: shr r8, cl
    r8 = t12;

    // 0x141f6bcef: xor r8, rbx
    r8 = t13;

    // 0x141f6bcf2: imul r8, rdx
    r8 = t14;

    // 0x141f6bcf6: xor rax, r8
    rax = t15;

    // 0x141f6bd03: mov rbx, rsi
    rbx = v3400;

    // 0x141f6bd06: mov r9, rsi
    r9 = v3400;

    // 0x141f6bd10: xor rbx, rdx
    rbx = t16;

    // 0x141f6bd13: imul rbx, rdx
    rbx = t17;

    // 0x141f6bd17: mov rcx, rbx
    rcx = v3531;

    // 0x141f6bd1a: shr rcx, 0x3c
    rcx = t18;

    // 0x141f6bd1e: mov r14, rbx
    r14 = v3531;

    // 0x141f6bd21: shr r14, 0x20
    r14 = t19;

    // 0x141f6bd25: shr r14, cl
    r14 = t20;

    // 0x141f6bd32: xor rcx, rax
    rcx = t21;

    // 0x141f6bd35: xor r14, rbx
    r14 = t22;

    // 0x141f6bd38: imul r14, rdx
    r14 = t23;

    // 0x141f6bd3c: xor r14, r8
    r14 = t24;

    // 0x141f6bd50: xor rsi, r14
    rsi = t25;

    // 0x141f6bd53: mov rdi, r15
    rdi = v2809;

    // 0x141f6bd6a: or rsi, rcx
    rsi = t26;

    // 0x141f6bd6d: sete dl
    rdx = t27;

    // 0x141f6bd7a: mov r14, r9
    r14 = v3511;

    // 0x141f6bd7d: xor r14, rbx
    r14 = t28;

    // 0x141f6bd80: imul r14, rbx
    r14 = t29;

    // 0x141f6bd84: mov rcx, r14
    rcx = v3673;

    // 0x141f6bd87: shr rcx, 0x3c
    rcx = t30;

    // 0x141f6bd8b: mov r15, r14
    r15 = v3673;

    // 0x141f6bd8e: shr r15, 0x20
    r15 = t31;

    // 0x141f6bd92: shr r15, cl
    r15 = t32;

    // 0x141f6bd95: xor r15, r14
    r15 = t33;

    // 0x141f6bd98: imul r15, rbx
    r15 = t34;

    // 0x141f6bd9c: and r11b, dl
    r11 = t35;

    // 0x141f6bd9f: xor r15, r8
    r15 = t36;

    // 0x141f6bdac: xor r9, r15
    r9 = t37;

    // 0x141f6bdb5: sete r10b
    r10 = t38;

    // 0x141f6bdb9: movzx ecx, r11b
    rcx = t39;

    // 0x141f6bdbd: and r10d, ecx
    r10 = t40;

    // 0x141f6bdc7: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141f6bdd6: mov r14, rax
    r14 = v3763;

    // 0x141f6bdd9: mov r8, rax
    r8 = v3763;

    // 0x141f6bddc: xor r14, rbx
    r14 = t41;

    // 0x141f6bddf: imul r14, rbx
    r14 = t42;

    // 0x141f6bde3: mov rcx, r14
    rcx = v3778;

    // 0x141f6bde6: shr rcx, 0x3c
    rcx = t43;

    // 0x141f6bdea: mov r11, r14
    r11 = v3778;

    // 0x141f6bded: shr r11, 0x20
    r11 = t44;

    // 0x141f6bdf1: shr r11, cl
    r11 = t45;

    // 0x141f6be05: mov r12, rax
    r12 = v3763;

    // 0x141f6be08: xor r12, r15
    r12 = t46;

    // 0x141f6be0b: imul r12, r15
    r12 = t47;

    // 0x141f6be0f: mov rcx, r12
    rcx = v3829;

    // 0x141f6be12: shr rcx, 0x3c
    rcx = t48;

    // 0x141f6be16: mov rax, r12
    rax = v3829;

    // 0x141f6be19: shr rax, 0x20
    rax = t49;

    // 0x141f6be1d: shr rax, cl
    rax = t50;

    // 0x141f6be20: xor r11, r14
    r11 = t51;

    // 0x141f6be23: imul r11, rbx
    r11 = t52;

    // 0x141f6be27: xor rax, r12
    rax = t53;

    // 0x141f6be2a: imul rax, r15
    rax = t54;

    // 0x141f6be2e: xor r11, rax
    r11 = t55;

    // 0x141f6be31: mov r12, rax
    r12 = v3876;

    // 0x141f6be3e: xor rax, r11
    rax = t56;

    // 0x141f6be52: mov r15, r8
    r15 = v3769;

    // 0x141f6be5c: mov rbx, r8
    rbx = v3769;

    // 0x141f6be5f: xor rbx, r11
    rbx = t57;

    // 0x141f6be62: imul rbx, r11
    rbx = t58;

    // 0x141f6be66: mov rcx, rbx
    rcx = v3933;

    // 0x141f6be69: shr rcx, 0x3c
    rcx = t59;

    // 0x141f6be6d: mov r14, rbx
    r14 = v3933;

    // 0x141f6be70: shr r14, 0x20
    r14 = t60;

    // 0x141f6be74: shr r14, cl
    r14 = t61;

    // 0x141f6be77: xor r14, rbx
    r14 = t62;

    // 0x141f6be7a: imul r14, r11
    r14 = t63;

    // 0x141f6be7e: xor r14, r12
    r14 = t64;

    // 0x141f6be92: xor rcx, r14
    rcx = t65;

    // 0x141f6be95: mov r8, rcx
    r8 = v3993;

    // 0x141f6bea9: mov rbx, r15
    rbx = v3911;

    // 0x141f6beac: xor rbx, r11
    rbx = t66;

    // 0x141f6beaf: imul rbx, r11
    rbx = t67;

    // 0x141f6beb3: mov rcx, rbx
    rcx = v4024;

    // 0x141f6beb6: shr rcx, 0x3c
    rcx = t68;

    // 0x141f6beba: mov r14, rbx
    r14 = v4024;

    // 0x141f6bebd: shr r14, 0x20
    r14 = t69;

    // 0x141f6bec1: shr r14, cl
    r14 = t70;

    // 0x141f6bec4: xor r14, rbx
    r14 = t71;

    // 0x141f6bec7: imul r14, r11
    r14 = t72;

    // 0x141f6becb: xor r14, r12
    r14 = t73;

    // 0x141f6bed8: xor rbx, r14
    rbx = t74;

    // 0x141f6bee2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2953;

    // 0x141f6beec: mov rcx, r8
    rcx = v4000;

    // 0x141f6beef: or rcx, rax
    rcx = t75;

    // 0x141f6bef5: or rcx, rbx
    rcx = t76;

    // 0x141f6bef8: sete r8b
    r8 = t77;

    // 0x141f6bf06: mov rax, r13
    rax = v2807;

    // 0x141f6bf09: mov r15, r13
    r15 = v2807;

    // 0x141f6bf0c: xor r15, rbx
    r15 = v4127;

    // 0x141f6bf13: mov rcx, r15
    rcx = v4140;

    // 0x141f6bf1a: mov r14, r15
    r14 = v4140;

    // 0x141f6bf35: mov r15, r13
    r15 = v2807;

    // 0x141f6bf38: xor r15, rbx
    r15 = v4180;

    // 0x141f6bf3f: mov rcx, r15
    rcx = v4191;

    // 0x141f6bf46: mov r12, r15
    r12 = v4191;

    // 0x141f6bf75: xor r13, r12
    r13 = v4247;

    // 0x141f6bf7c: mov rcx, r13
    rcx = v4267;

    // 0x141f6bf83: mov r15, r13
    r15 = v4267;

    // 0x141f6bfa1: xor rax, r12
    rax = v4314;

    // 0x141f6bfa8: mov rcx, rax
    rcx = v4323;

    // 0x141f6bfaf: mov r13, rax
    r13 = v4323;

    // 0x141f6bfda: and r8d, edx
    r8 = t78;

    // 0x141f6bfdd: mov r15, rdx
    r15 = v4091;

    // 0x141f6c00b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2921;

    // 0x141f6c011: mov rbx, rax
    rbx = v4460;

    // 0x141f6c01d: mov r12, qword ptr [rbp - 0x58]
    r12 = v3343;

    // 0x141f6c024: mov r14, rax
    r14 = v4484;

    // 0x141f6c02e: mov rcx, r10
    rcx = v3745;

    // 0x141f6c031: or rcx, qword ptr [rbp - 0x48]
    rcx = t79;

    // 0x141f6c047: or r8, rax
    r8 = t80;

    // 0x141f6c04a: mov r10, r8
    r10 = v4537;

    // 0x141f6c051: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2673;

    // 0x141f6c058: mov rax, qword ptr [rdi + 0x30]
    rax = v2050;

    // 0x141f6c05c: mov r8, rcx
    r8 = v4506;

    // 0x141f6c066: imul r8, rax
    r8 = t81;

    // 0x141f6c07b: imul rcx, r8
    rcx = t82;

    // 0x141f6c086: sub rcx, rax
    rcx = t83;

    // 0x141f6c090: mov rax, qword ptr [rdi + 0x150]
    rax = v2403;

    // 0x141f6c097: add rax, rcx
    rax = t84;

    // 0x141f6c0a1: mov al, byte ptr [rbp - 1]
    rax = t85;

    // 0x141f6c0a7: or al, dl
    rax = t85;

    // 0x141f6c0a9: or r9, rsi
    r9 = t86;

    // 0x141f6c0ac: setne cl
    rcx = t87;

    // 0x141f6c0af: or cl, dl
    rcx = t87;

    // 0x141f6c0b1: and cl, al
    rcx = t88;

    // 0x141f6c0b3: mov rax, rbx
    rax = v4467;

    // 0x141f6c0b6: or rax, r14
    rax = v4491;

    // 0x141f6c0c0: mov rdx, r10
    rdx = v4544;

    // 0x141f6c0c3: or rdx, rax
    rdx = v4700;

    // 0x141f6c0cd: movzx eax, cl
    rax = t89;

    // 0x141f6c0d0: or rax, rdx
    rax = t90;

    // 0x141f6c0dd: imul rcx, rax
    rcx = t91;

    // 0x141f6c0eb: add rax, rcx
    rax = t92;

    // 0x141f6c0ee: imul rax, qword ptr [rdi + 0x88]
    rax = t93;

    // 0x141f6c0fd: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x141f6c107: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x141f6c11d: mov r10, qword ptr [rdi + 0xc0]
    r10 = v2390;

    // 0x141f6c124: mov rax, qword ptr [rdi + 0xe8]
    rax = v2051;

    // 0x141f6c132: mov rax, qword ptr [rdi + 0xf8]
    rax = v2053;

    // 0x141f6c140: mov rax, qword ptr [rdi + 0x100]
    rax = v2055;

    // 0x141f6c14e: mov rax, qword ptr [rdi + 0x120]
    rax = v2057;

    // 0x141f6c15c: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x141f6c16a: mov rax, qword ptr [rdi + 0x198]
    rax = v2729;

    // 0x141f6c182: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3056;

    // 0x141f6c196: mov r14, qword ptr [rbp - 0x70]
    r14 = v2809;

    // 0x141f6c19d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2822;

    // 0x141f6c1b6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2805;

    // 0x141f6c1bd: add rdx, rax
    rdx = v4931;

    // 0x141f6c1d4: mov rax, r8
    rax = v4956;

    // 0x141f6c1de: mov rsi, rax
    rsi = v4971;

    // 0x141f6c1f1: mov rsi, r10
    rsi = v4801;

    // 0x141f6c20b: imul r9, r12
    r9 = v4991;

    // 0x141f6c243: imul r10, r12
    r10 = v5071;

    // 0x141f6c247: mov r11, r12
    r11 = v4482;

    // 0x141f6c251: mov rsi, rdi
    rsi = v4929;

    // 0x141f6c26a: mov r10, rsi
    r10 = v5132;

    // 0x141f6c27a: imul r12, r15
    r12 = v5161;

    // 0x141f6c28b: mov rbx, r14
    rbx = v4896;

    // 0x141f6c29e: imul rsi, r11
    rsi = v5194;

    // 0x141f6c2c1: mov r11, qword ptr [rbp - 0x38]
    r11 = v2807;

    // 0x141f6c2c5: mov r13, r11
    r13 = v5253;

    // 0x141f6c2d9: mov r15, rdi
    r15 = v5278;

    // 0x141f6c2eb: add r15, rax
    r15 = v5291;

    // 0x141f6c2f5: mov r9, r10
    r9 = v5314;

    // 0x141f6c2fc: add r9, r15
    r9 = v5306;

    // 0x141f6c319: mov rsi, r9
    rsi = v5327;

    // 0x141f6c31f: mov rcx, r9
    rcx = v5327;

    // 0x141f6c322: add r9, rax
    r9 = v5351;

    // 0x141f6c325: add rsi, rsi
    rsi = v5355;

    // 0x141f6c328: mov r14, r9
    r14 = v5364;

    // 0x141f6c32b: sub r9, rsi
    r9 = v5364;

    // 0x141f6c353: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2921;

    // 0x141f6c357: mov rax, qword ptr [rbp - 0x18]
    rax = v5033;

    // 0x141f6c363: mov rax, qword ptr [rbp - 0x10]
    rax = v5103;

    // 0x141f6c37a: mov rax, qword ptr [rbp - 0x30]
    rax = v5232;

    // 0x141f6c39c: mov rcx, r8
    rcx = v5344;

    // 0x141f6c3ae: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2807;

    // 0x141f6c42c: mov r13, qword ptr [rbp - 0x70]
    r13 = v2809;

    // 0x141f6c43a: mov r10, rcx
    r10 = v5749;

    // 0x141f6c452: mov r15, rcx
    r15 = v5806;

    // 0x141f6c459: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5445;

    // 0x141f6c461: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5462;

    // 0x141f6c473: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4559;

    // 0x141f6c47a: mov rdi, r14
    rdi = v5824;

    // 0x141f6c47d: xor rdi, rdx
    rdi = t94;

    // 0x141f6c480: imul rdi, rdx
    rdi = t95;

    // 0x141f6c484: mov rcx, rdi
    rcx = v5835;

    // 0x141f6c487: shr rcx, 0x3c
    rcx = t96;

    // 0x141f6c48b: mov rsi, rdi
    rsi = v5835;

    // 0x141f6c48e: shr rsi, 0x20
    rsi = t97;

    // 0x141f6c492: shr rsi, cl
    rsi = t98;

    // 0x141f6c49f: mov r9, r14
    r9 = v5824;

    // 0x141f6c4a2: xor r9, r8
    r9 = t99;

    // 0x141f6c4a5: imul r9, r8
    r9 = t100;

    // 0x141f6c4a9: mov rcx, r9
    rcx = v5875;

    // 0x141f6c4ac: shr rcx, 0x3c
    rcx = t101;

    // 0x141f6c4b0: mov rax, r9
    rax = v5875;

    // 0x141f6c4b3: shr rax, 0x20
    rax = t102;

    // 0x141f6c4b7: shr rax, cl
    rax = t103;

    // 0x141f6c4ba: xor rsi, rdi
    rsi = t104;

    // 0x141f6c4bd: imul rsi, rdx
    rsi = t105;

    // 0x141f6c4c1: xor rax, r9
    rax = t106;

    // 0x141f6c4c4: imul rax, r8
    rax = t107;

    // 0x141f6c4c8: xor rsi, rax
    rsi = t108;

    // 0x141f6c4d5: add rdx, rsi
    rdx = t109;

    // 0x141f6c4e2: mov rdi, r14
    rdi = v5824;

    // 0x141f6c4e5: xor rdi, rsi
    rdi = t110;

    // 0x141f6c4e8: imul rdi, rsi
    rdi = t111;

    // 0x141f6c4ec: mov rcx, rdi
    rcx = v5954;

    // 0x141f6c4ef: shr rcx, 0x3c
    rcx = t112;

    // 0x141f6c4f3: mov r8, rdi
    r8 = v5954;

    // 0x141f6c4f6: shr r8, 0x20
    r8 = t113;

    // 0x141f6c4fa: shr r8, cl
    r8 = t114;

    // 0x141f6c4fd: xor r8, rdi
    r8 = t115;

    // 0x141f6c500: imul r8, rsi
    r8 = t116;

    // 0x141f6c504: xor r8, rax
    r8 = t117;

    // 0x141f6c511: xor rsi, r8
    rsi = t118;

    // 0x141f6c51e: mov r8, r14
    r8 = v5824;

    // 0x141f6c521: xor r8, rdi
    r8 = t119;

    // 0x141f6c524: imul r8, rdi
    r8 = t120;

    // 0x141f6c528: mov rcx, r8
    rcx = v6021;

    // 0x141f6c52b: shr rcx, 0x3c
    rcx = t121;

    // 0x141f6c52f: mov r9, r8
    r9 = v6021;

    // 0x141f6c532: shr r9, 0x20
    r9 = t122;

    // 0x141f6c536: shr r9, cl
    r9 = t123;

    // 0x141f6c539: xor r9, r8
    r9 = t124;

    // 0x141f6c53c: imul r9, rdi
    r9 = t125;

    // 0x141f6c540: xor r9, rax
    r9 = t126;

    // 0x141f6c54d: xor rcx, r9
    rcx = t127;

    // 0x141f6c550: add r15, r10
    r15 = v5783;

    // 0x141f6c557: mov r10, qword ptr [rbp - 0x88]
    r10 = v4506;

    // 0x141f6c55e: mov r9, r10
    r9 = v6096;

    // 0x141f6c561: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4855;

    // 0x141f6c568: imul r9, rdi
    r9 = t128;

    // 0x141f6c57a: imul r8, r9
    r8 = t129;

    // 0x141f6c582: sub r8, rdi
    r8 = t130;

    // 0x141f6c589: add r11, r8
    r11 = v6134;

    // 0x141f6c592: or rcx, rsi
    rcx = t131;

    // 0x141f6c595: sete dil
    rdi = t132;

    // 0x141f6c5a3: mov r8, r14
    r8 = v5824;

    // 0x141f6c5a6: xor r8, rsi
    r8 = t133;

    // 0x141f6c5a9: imul r8, rsi
    r8 = t134;

    // 0x141f6c5ad: mov rcx, r8
    rcx = v6199;

    // 0x141f6c5b0: shr rcx, 0x3c
    rcx = t135;

    // 0x141f6c5b4: mov r9, r8
    r9 = v6199;

    // 0x141f6c5b7: shr r9, 0x20
    r9 = t136;

    // 0x141f6c5bb: shr r9, cl
    r9 = t137;

    // 0x141f6c5be: xor r9, r8
    r9 = t138;

    // 0x141f6c5c1: imul r9, rsi
    r9 = t139;

    // 0x141f6c5c5: xor r9, rax
    r9 = t140;

    // 0x141f6c5d7: sete al
    rax = t141;

    // 0x141f6c5da: and eax, edi
    rax = t142;

    // 0x141f6c5dc: imul rax, rdx
    rax = t143;

    // 0x141f6c5ea: sub rdx, rax
    rdx = t144;

    // 0x141f6c5f7: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3400;

    // 0x141f6c5fe: xor rdi, rsi
    rdi = t145;

    // 0x141f6c601: imul rdi, rsi
    rdi = t146;

    // 0x141f6c605: mov rcx, rdi
    rcx = v6298;

    // 0x141f6c608: shr rcx, 0x3c
    rcx = t147;

    // 0x141f6c60c: mov r8, rdi
    r8 = v6298;

    // 0x141f6c60f: shr r8, 0x20
    r8 = t148;

    // 0x141f6c613: shr r8, cl
    r8 = t149;

    // 0x141f6c616: imul rdx, qword ptr [rbp - 0x48]
    rdx = v6279;

    // 0x141f6c61b: xor r8, rdi
    r8 = t150;

    // 0x141f6c61e: imul r8, rsi
    r8 = t151;

    // 0x141f6c622: xor r8, qword ptr [rbp - 0xf0]
    r8 = t152;

    // 0x141f6c62d: add rdx, rax
    rdx = t153;

    // 0x141f6c630: mov rcx, r8
    rcx = v6342;

    // 0x141f6c633: sub rcx, rdx
    rcx = t154;

    // 0x141f6c640: add rax, rcx
    rax = t155;

    // 0x141f6c643: imul rax, qword ptr [rbp - 0xb8]
    rax = t156;

    // 0x141f6c64b: add rax, rdx
    rax = t157;

    // 0x141f6c64e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3769;

    // 0x141f6c655: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4606;

    // 0x141f6c65c: add r9, rdx
    r9 = t158;

    // 0x141f6c669: xor rdx, rsi
    rdx = t159;

    // 0x141f6c66c: imul rdx, rsi
    rdx = t160;

    // 0x141f6c670: mov rcx, rdx
    rcx = v6421;

    // 0x141f6c673: shr rcx, 0x3c
    rcx = t161;

    // 0x141f6c677: mov rdi, rdx
    rdi = v6421;

    // 0x141f6c67a: shr rdi, 0x20
    rdi = t162;

    // 0x141f6c67e: shr rdi, cl
    rdi = t163;

    // 0x141f6c681: xor rdi, rdx
    rdi = t164;

    // 0x141f6c684: imul rdi, rsi
    rdi = t165;

    // 0x141f6c688: xor rdi, qword ptr [rbp - 0x118]
    rdi = t166;

    // 0x141f6c699: sub rdx, rax
    rdx = t167;

    // 0x141f6c69c: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v6470;

    // 0x141f6c6a4: sub rdi, rax
    rdi = t168;

    // 0x141f6c6a7: sub rdi, rdx
    rdi = t169;

    // 0x141f6c6b4: mov r8, qword ptr [rbp - 0x38]
    r8 = v2807;

    // 0x141f6c6b8: xor r8, rsi
    r8 = v6498;

    // 0x141f6c6bf: mov rcx, r8
    rcx = v6509;

    // 0x141f6c6c6: mov r15, r8
    r15 = v6509;

    // 0x141f6c6da: add rcx, rdi
    rcx = t170;

    // 0x141f6c6e8: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t171;

    // 0x141f6c6f0: lea rsi, [rdx + rcx]
    rsi = t172;

    // 0x141f6c6f4: add rsi, rax
    rsi = t173;

    // 0x141f6c6f7: mov rdi, r15
    rdi = v6559;

    // 0x141f6c6fa: sub rdi, rax
    rdi = t174;

    // 0x141f6c6fd: sub rdi, rdx
    rdi = t175;

    // 0x141f6c700: sub rdi, rcx
    rdi = t176;

    // 0x141f6c70d: sub rax, rsi
    rax = t177;

    // 0x141f6c710: mov r12, qword ptr [rbp - 0x98]
    r12 = v4460;

    // 0x141f6c71b: sub rdi, rax
    rdi = v6598;

    // 0x141f6c728: add rcx, rdi
    rcx = t178;

    // 0x141f6c72b: add rsi, qword ptr [rbp - 0xb0]
    rsi = t179;

    // 0x141f6c732: add rsi, rax
    rsi = v6640;

    // 0x141f6c73f: add rax, rsi
    rax = t180;

    // 0x141f6c742: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4484;

    // 0x141f6c74d: add rax, rcx
    rax = v6658;

    // 0x141f6c754: mov rcx, r10
    rcx = v6096;

    // 0x141f6c757: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4775;

    // 0x141f6c75e: imul rcx, rdx
    rcx = t181;

    // 0x141f6c76c: imul rax, rcx
    rax = t182;

    // 0x141f6c77a: imul r10, rcx
    r10 = t183;

    // 0x141f6c788: mov r8, r13
    r8 = v5758;

    // 0x141f6c79b: mov rcx, rdx
    rcx = v6693;

    // 0x141f6c79e: add rax, rdx
    rax = t184;

    // 0x141f6c7a1: mov rdx, r11
    rdx = v6724;

    // 0x141f6c7a4: sub rdx, rcx
    rdx = t185;

    // 0x141f6c7a7: mov rdi, r10
    rdi = v6707;

    // 0x141f6c7aa: sub rdi, rcx
    rdi = t186;

    // 0x141f6c7b6: mov r8, rbx
    r8 = v5816;

    // 0x141f6c7bc: add rdi, r8
    rdi = v6754;

    // 0x141f6c7bf: add rdx, r10
    rdx = t187;

    // 0x141f6c7c2: mov r8, qword ptr [rbp - 0x78]
    r8 = v4537;

    // 0x141f6c7c6: imul rdx, r8
    rdx = t188;

    // 0x141f6c7ca: add rax, rdx
    rax = t189;

    // 0x141f6c7cd: sub rdi, rdx
    rdi = t190;

    // 0x141f6c7d0: sub r10, rdx
    r10 = t191;

    // 0x141f6c7d7: add rax, rdi
    rax = v6810;

    // 0x141f6c7da: sub r10, rdi
    r10 = v6826;

    // 0x141f6c7dd: mov rdx, rsi
    rdx = v6666;

    // 0x141f6c7e4: add r10, rax
    r10 = v6838;

    // 0x141f6c7f1: imul rdi, qword ptr [rbp - 0x100]
    rdi = t192;

    // 0x141f6c7f9: add rdi, r14
    rdi = t193;

    // 0x141f6c7fc: imul r9, r8
    r9 = t194;

    // 0x141f6c800: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4627;

    // 0x141f6c807: sub rsi, r9
    rsi = t195;

    // 0x141f6c80a: mov rax, qword ptr [rbp - 0x110]
    rax = v4591;

    // 0x141f6c811: sub rax, r9
    rax = t196;

    // 0x141f6c814: add rdi, r9
    rdi = t197;

    // 0x141f6c81b: sub rax, rsi
    rax = v6898;

    // 0x141f6c81e: add rdi, rsi
    rdi = v6906;

    // 0x141f6c825: add rdi, rax
    rdi = v6926;

    // 0x141f6c832: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4788;

    // 0x141f6c839: mov rcx, r14
    rcx = v6948;

    // 0x141f6c84f: mov r9, r14
    r9 = v6948;

    // 0x141f6c871: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2807;

    // 0x141f6c875: mov r12, rsi
    r12 = v7020;

    // 0x141f6c878: xor r12, r13
    r12 = v7018;

    // 0x141f6c87f: mov rcx, r12
    rcx = v7031;

    // 0x141f6c886: mov rax, r12
    rax = v7031;

    // 0x141f6c8a4: xor rsi, r12
    rsi = v7079;

    // 0x141f6c8ab: mov rcx, rsi
    rcx = v7088;

    // 0x141f6c8b2: mov r8, rsi
    r8 = v7088;

    // 0x141f6c8e0: mov r13, qword ptr [rbp - 0x98]
    r13 = v4460;

    // 0x141f6c8eb: mov rcx, r14
    rcx = v6948;

    // 0x141f6c8ee: add rdx, r14
    rdx = v6948;

    // 0x141f6c8f1: mov rax, r12
    rax = v7146;

    // 0x141f6c911: mov rax, qword ptr [rbp - 0x30]
    rax = v5500;

    // 0x141f6c915: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5479;

    // 0x141f6c919: mov r9, qword ptr [rbp - 0x58]
    r9 = v6077;

    // 0x141f6c939: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4484;

    // 0x141f6c944: add rcx, rdx
    rcx = v7162;

    // 0x141f6c947: mov rax, rbx
    rax = v5816;

    // 0x141f6c95e: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4803;

    // 0x141f6c965: sub r11, rdx
    r11 = t198;

    // 0x141f6c968: imul r11, qword ptr [rbp - 0x78]
    r11 = t199;

    // 0x141f6c974: sub rbx, rdx
    rbx = t200;

    // 0x141f6c977: sub rbx, r11
    rbx = t201;

    // 0x141f6c97a: add rbx, rax
    rbx = v7350;

    // 0x141f6c981: mov r14, r13
    r14 = v7154;

    // 0x141f6c984: add rbx, r11
    rbx = v7324;

    // 0x141f6c987: add rdx, rbx
    rdx = t202;

    // 0x141f6c98a: neg rbx
    rbx = t203;

    // 0x141f6c991: mov r13, rsi
    r13 = v7264;

    // 0x141f6c994: add rbx, rdx
    rbx = v7380;

    // 0x141f6c997: mov rax, qword ptr [rbp - 0x170]
    rax = v4073;

    // 0x141f6c99e: or rax, qword ptr [rbp - 0x178]
    rax = t204;

    // 0x141f6c9a5: mov dl, byte ptr [rbp - 2]
    rdx = t205;

    // 0x141f6c9af: or rax, qword ptr [rbp - 0x188]
    rax = t206;

    // 0x141f6c9b6: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x141f6c9bd: mov r11, qword ptr [rbp - 0x68]
    r11 = v6672;

    // 0x141f6c9d4: mov rax, qword ptr [rbp - 0x130]
    rax = v4747;

    // 0x141f6c9eb: setne al
    rax = t207;

    // 0x141f6c9ee: or al, dl
    rax = t207;

    // 0x141f6c9f0: and al, r9b
    rax = t208;

    // 0x141f6c9f3: movzx eax, al
    rax = t209;

    // 0x141f6c9f6: or rax, qword ptr [rbp - 0x138]
    rax = v7527;

    // 0x141f6c9fd: mov r9, qword ptr [rbp - 0x38]
    r9 = v2807;

    // 0x141f6ca01: mov rcx, r9
    rcx = v7536;

    // 0x141f6ca04: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5749;

    // 0x141f6ca0b: imul rcx, rax
    rcx = t210;

    // 0x141f6ca0f: add rcx, rdx
    rcx = t211;

    // 0x141f6ca4f: mov rcx, rdx
    rcx = v7603;

    // 0x141f6ca5f: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4816;

    // 0x141f6ca66: lea rsi, [rdx + rdi]
    rsi = t212;

    // 0x141f6ca6a: and rsi, r8
    rsi = t213;

    // 0x141f6ca71: add rax, rdi
    rax = v7622;

    // 0x141f6ca74: shr rdi, 0x26
    rdi = t214;

    // 0x141f6ca7f: adc edx, edi
    rdx = t215;

    // 0x141f6ca81: shl rdx, 0x26
    rdx = t216;

    // 0x141f6ca85: or rdx, rsi
    rdx = t217;

    // 0x141f6ca92: imul rcx, rdx
    rcx = t218;

    // 0x141f6ca96: sub rcx, rax
    rcx = t219;

    // 0x141f6ca9d: add rcx, rax
    rcx = v7637;

    // 0x141f6cab2: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4829;

    // 0x141f6cab9: imul rax, rcx
    rax = t220;

    // 0x141f6cac1: add rax, rcx
    rax = v7729;

    // 0x141f6cacc: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4868;

    // 0x141f6cad3: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4842;

    // 0x141f6cada: sub rdx, rcx
    rdx = t221;

    // 0x141f6cadd: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4506;

    // 0x141f6cae4: mov rax, qword ptr [rbp - 0x160]
    rax = v4702;

    // 0x141f6caeb: or rax, rsi
    rax = t222;

    // 0x141f6caee: imul rax, rdx
    rax = t223;

    // 0x141f6caf2: add rax, rcx
    rax = t224;

    // 0x141f6cafd: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3400;

    // 0x141f6cb04: mov rax, rdx
    rax = v7804;

    // 0x141f6cb07: sub rax, r9
    rax = v7806;

    // 0x141f6cb17: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4434;

    // 0x141f6cb20: or rdi, qword ptr [rbp - 0x190]
    rdi = v2891;

    // 0x141f6cb27: or rdi, r13
    rdi = v7842;

    // 0x141f6cb2a: imul rdi, rax
    rdi = v7808;

    // 0x141f6cb2e: add rdi, r9
    rdi = v7856;

    // 0x141f6cb43: imul rax, qword ptr [rbp - 0x40]
    rax = t225;

    // 0x141f6cb48: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6134;

    // 0x141f6cb4c: add rdi, rdx
    rdi = t226;

    // 0x141f6cb4f: imul rdi, qword ptr [rbp - 0x78]
    rdi = t227;

    // 0x141f6cb54: add rax, qword ptr [rbp - 0x90]
    rax = t228;

    // 0x141f6cb5b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6153;

    // 0x141f6cb5f: sub rcx, rdi
    rcx = t229;

    // 0x141f6cb62: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6119;

    // 0x141f6cb66: sub rdx, rdi
    rdx = t230;

    // 0x141f6cb69: add rax, rdi
    rax = t231;

    // 0x141f6cb70: sub rdx, rcx
    rdx = v7919;

    // 0x141f6cb73: add rax, rcx
    rax = v7927;

    // 0x141f6cb7a: add rax, rdx
    rax = v7947;

    // 0x141f6cb8f: add rax, qword ptr [rbp - 0x48]
    rax = t232;

    // 0x141f6cb93: imul rax, qword ptr [rbp - 0xb8]
    rax = t233;

    // 0x141f6cb9b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4762;

    // 0x141f6cba2: add rax, rdi
    rax = t234;

    // 0x141f6cbaf: sub rcx, rax
    rcx = t235;

    // 0x141f6cbbc: add rdx, rax
    rdx = t236;

    // 0x141f6cbc3: add rdx, rcx
    rdx = v8014;

    // 0x141f6cc14: imul rax, rsi
    rax = t237;

    // 0x141f6cc29: imul rdi, rsi
    rdi = t238;

    // 0x141f6cc37: add rcx, rdi
    rcx = t239;

    // 0x141f6cc3a: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v8122;

    // 0x141f6cc42: sub rdi, rcx
    rdi = t240;

    // 0x141f6cc4f: add rdx, rdi
    rdx = t241;

    // 0x141f6cc52: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t242;

    // 0x141f6cc5a: sub rdi, rdx
    rdi = t243;

    // 0x141f6cc67: add rsi, rdi
    rsi = t244;

    // 0x141f6cc6e: sub rdi, rsi
    rdi = v8156;

    // 0x141f6cc71: mov r9, rdi
    r9 = v8178;

    // 0x141f6cc7e: add rdi, r9
    rdi = t245;

    // 0x141f6cc85: add rax, qword ptr [rbp - 0x50]
    rax = t246;

    // 0x141f6cc89: add rax, rcx
    rax = t247;

    // 0x141f6cc8c: add rax, rdx
    rax = t248;

    // 0x141f6cc8f: add rax, rsi
    rax = v8218;

    // 0x141f6cc92: add rax, rdi
    rax = v8226;

    // 0x141f6cc9f: add rcx, rax
    rcx = t249;

    // 0x141f6cca2: add rcx, r11
    rcx = t250;

    // 0x141f6ccac: pop rbp
    rbp = v2057;

    // 0x1403ff213: mov rsp, r12
    rsp = v7437;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6860;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6938;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7270;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7485;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7402;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7554;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7708;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7739;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7785;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7860;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7959;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ff223: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t251;
    *(uint8_t*)0x7fff001fee4e = t252;
    *(uint8_t*)0x7fff001fee4d = t253;
    *(uint8_t*)0x7fff001fee4c = t254;
    *(uint8_t*)0x7fff001fee4b = t255;
    *(uint8_t*)0x7fff001fee4a = t256;
    *(uint8_t*)0x7fff001fee49 = t257;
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
    *(uint8_t*)0x7fff001fee77 = t258;
    *(uint8_t*)0x7fff001fee76 = t259;
    *(uint8_t*)0x7fff001fee75 = t260;
    *(uint8_t*)0x7fff001fee74 = t261;
    *(uint8_t*)0x7fff001fee73 = t262;
    *(uint8_t*)0x7fff001fee72 = t263;
    *(uint8_t*)0x7fff001fee71 = t264;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t265;
    *(uint8_t*)0x7fff001fee96 = t266;
    *(uint8_t*)0x7fff001fee95 = t267;
    *(uint8_t*)0x7fff001fee94 = t268;
    *(uint8_t*)0x7fff001fee93 = t269;
    *(uint8_t*)0x7fff001fee92 = t270;
    *(uint8_t*)0x7fff001fee91 = t271;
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
    *(uint8_t*)0x7fff001feecf = t272;
    *(uint8_t*)0x7fff001feece = t273;
    *(uint8_t*)0x7fff001feecd = t274;
    *(uint8_t*)0x7fff001feecc = t275;
    *(uint8_t*)0x7fff001feecb = t276;
    *(uint8_t*)0x7fff001feeca = t277;
    *(uint8_t*)0x7fff001feec9 = t278;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001fef2f = t286;
    *(uint8_t*)0x7fff001fef2e = t287;
    *(uint8_t*)0x7fff001fef2d = t288;
    *(uint8_t*)0x7fff001fef2c = t289;
    *(uint8_t*)0x7fff001fef2b = t290;
    *(uint8_t*)0x7fff001fef2a = t291;
    *(uint8_t*)0x7fff001fef29 = t292;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t293;
    *(uint8_t*)0x7fff001fef3e = t294;
    *(uint8_t*)0x7fff001fef3d = t295;
    *(uint8_t*)0x7fff001fef3c = t296;
    *(uint8_t*)0x7fff001fef3b = t297;
    *(uint8_t*)0x7fff001fef3a = t298;
    *(uint8_t*)0x7fff001fef39 = t299;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t300;
    *(uint8_t*)0x7fff001fef46 = t301;
    *(uint8_t*)0x7fff001fef45 = t302;
    *(uint8_t*)0x7fff001fef44 = t303;
    *(uint8_t*)0x7fff001fef43 = t304;
    *(uint8_t*)0x7fff001fef42 = t305;
    *(uint8_t*)0x7fff001fef41 = t306;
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
    *(uint8_t*)0x7fff001fef67 = t307;
    *(uint8_t*)0x7fff001fef66 = t308;
    *(uint8_t*)0x7fff001fef65 = t309;
    *(uint8_t*)0x7fff001fef64 = t310;
    *(uint8_t*)0x7fff001fef63 = t311;
    *(uint8_t*)0x7fff001fef62 = t312;
    *(uint8_t*)0x7fff001fef61 = t313;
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
    *(uint8_t*)0x7fff001fef97 = t314;
    *(uint8_t*)0x7fff001fef96 = t315;
    *(uint8_t*)0x7fff001fef95 = t316;
    *(uint8_t*)0x7fff001fef94 = t317;
    *(uint8_t*)0x7fff001fef93 = t318;
    *(uint8_t*)0x7fff001fef92 = t319;
    *(uint8_t*)0x7fff001fef91 = t320;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t321;
    *(uint8_t*)0x7fff001fef9e = t322;
    *(uint8_t*)0x7fff001fef9d = t323;
    *(uint8_t*)0x7fff001fef9c = t324;
    *(uint8_t*)0x7fff001fef9b = t325;
    *(uint8_t*)0x7fff001fef9a = t326;
    *(uint8_t*)0x7fff001fef99 = t327;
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
    *(uint8_t*)0x7fff001fefb7 = t328;
    *(uint8_t*)0x7fff001fefb6 = t329;
    *(uint8_t*)0x7fff001fefb5 = t330;
    *(uint8_t*)0x7fff001fefb4 = t331;
    *(uint8_t*)0x7fff001fefb3 = t332;
    *(uint8_t*)0x7fff001fefb2 = t333;
    *(uint8_t*)0x7fff001fefb1 = t334;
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

    // 0x140432019: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14258c44d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14258c45b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14258c470: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141f6ba9a: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f6bad1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x141f6bad5: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141f6bafb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd84eef2414acadab;

    // 0x141f6bb01: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2891;

    // 0x141f6bb14: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd84eef2414acadac;

    // 0x141f6bb1d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2921;

    // 0x141f6bb2d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x32058c670034b0;

    // 0x141f6bb33: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2953;

    // 0x141f6bb41: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x32058c670034af;

    // 0x141f6bb47: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141f6bb52: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2991;

    // 0x141f6bb85: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3056;

    // 0x141f6bbfb: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3133;

    // 0x141f6bc19: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x80000000;

    // 0x141f6bc5d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f6bc6a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3343;

    // 0x141f6bc78: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5c430525f17f5a21;

    // 0x141f6bc8c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5c430525f17f5a22;

    // 0x141f6bd09: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t335;
    *(uint8_t*)0x7fff001fed66 = t336;
    *(uint8_t*)0x7fff001fed65 = t337;
    *(uint8_t*)0x7fff001fed64 = t338;
    *(uint8_t*)0x7fff001fed63 = t339;
    *(uint8_t*)0x7fff001fed62 = t340;
    *(uint8_t*)0x7fff001fed61 = t341;
    *(uint64_t*)0x7fff001fed60 = v3400;

    // 0x141f6bd3f: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t342;
    *(uint8_t*)0x7fff001fed46 = t343;
    *(uint8_t*)0x7fff001fed45 = t344;
    *(uint8_t*)0x7fff001fed44 = t345;
    *(uint8_t*)0x7fff001fed43 = t346;
    *(uint8_t*)0x7fff001fed42 = t347;
    *(uint8_t*)0x7fff001fed41 = t348;
    *(uint64_t*)0x7fff001fed40 = v3496;

    // 0x141f6bd5a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x52;

    // 0x141f6bd5f: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x97;
    *(uint8_t*)0x7fff001fedc6 = 0x4e;
    *(uint8_t*)0x7fff001fedc5 = 0x9b;
    *(uint8_t*)0x7fff001fedc4 = 0x27;
    *(uint8_t*)0x7fff001fedc3 = 0xe;
    *(uint8_t*)0x7fff001fedc2 = 0xa0;
    *(uint8_t*)0x7fff001fedc1 = 0x9b;
    *(uint64_t*)0x7fff001fedc0 = v2809;

    // 0x141f6bd66: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3635;

    // 0x141f6bdb9: movzx ecx, r11b
    *(bytes<0>*)<sym> = t349;
    *(bytes<0>*)<sym> = t350;

    // 0x141f6bdbd: and r10d, ecx
    *(bytes<0>*)<sym> = t351;

    // 0x141f6bdc0: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t352;
    *(uint8_t*)0x7fff001fed7e = t353;
    *(uint8_t*)0x7fff001fed7d = t354;
    *(uint8_t*)0x7fff001fed7c = t355;
    *(uint8_t*)0x7fff001fed7b = t356;
    *(uint8_t*)0x7fff001fed7a = t357;
    *(uint8_t*)0x7fff001fed79 = t358;
    *(uint64_t*)0x7fff001fed78 = v3745;

    // 0x141f6bdfe: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141f6be41: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t359;
    *(uint8_t*)0x7fff001fecbe = t360;
    *(uint8_t*)0x7fff001fecbd = t361;
    *(uint8_t*)0x7fff001fecbc = t362;
    *(uint8_t*)0x7fff001fecbb = t363;
    *(uint8_t*)0x7fff001fecba = t364;
    *(uint8_t*)0x7fff001fecb9 = t365;
    *(uint64_t*)0x7fff001fecb8 = v3891;

    // 0x141f6be55: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t366;
    *(uint8_t*)0x7fff001fed16 = t367;
    *(uint8_t*)0x7fff001fed15 = t368;
    *(uint8_t*)0x7fff001fed14 = t369;
    *(uint8_t*)0x7fff001fed13 = t370;
    *(uint8_t*)0x7fff001fed12 = t371;
    *(uint8_t*)0x7fff001fed11 = t372;
    *(uint64_t*)0x7fff001fed10 = v3769;

    // 0x141f6be81: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t373;
    *(uint8_t*)0x7fff001fed1e = t374;
    *(uint8_t*)0x7fff001fed1d = t375;
    *(uint8_t*)0x7fff001fed1c = t376;
    *(uint8_t*)0x7fff001fed1b = t377;
    *(uint8_t*)0x7fff001fed1a = t378;
    *(uint8_t*)0x7fff001fed19 = t379;
    *(uint64_t*)0x7fff001fed18 = v3887;

    // 0x141f6be98: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t380;
    *(uint8_t*)0x7fff001fecae = t381;
    *(uint8_t*)0x7fff001fecad = t382;
    *(uint8_t*)0x7fff001fecac = t383;
    *(uint8_t*)0x7fff001fecab = t384;
    *(uint8_t*)0x7fff001fecaa = t385;
    *(uint8_t*)0x7fff001feca9 = t386;
    *(uint64_t*)0x7fff001feca8 = v3993;

    // 0x141f6bedb: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = t387;
    *(uint8_t*)0x7fff001fecc6 = t388;
    *(uint8_t*)0x7fff001fecc5 = t389;
    *(uint8_t*)0x7fff001fecc4 = t390;
    *(uint8_t*)0x7fff001fecc3 = t391;
    *(uint8_t*)0x7fff001fecc2 = t392;
    *(uint8_t*)0x7fff001fecc1 = t393;
    *(uint64_t*)0x7fff001fecc0 = v4073;

    // 0x141f6bf71: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x141f6bfc9: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0x7b;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0x93;
    *(uint8_t*)0x7fff001feccb = 0x93;
    *(uint8_t*)0x7fff001fecca = 0xfd;
    *(uint8_t*)0x7fff001fecc9 = 0xef;
    *(uint64_t*)0x7fff001fecc8 = v4361;

    // 0x141f6bfda: and r8d, edx
    *(bytes<0>*)<sym> = t394;

    // 0x141f6bfe0: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t395;
    *(uint8_t*)0x7fff001fed6e = t396;
    *(uint8_t*)0x7fff001fed6d = t397;
    *(uint8_t*)0x7fff001fed6c = t398;
    *(uint8_t*)0x7fff001fed6b = t399;
    *(uint8_t*)0x7fff001fed6a = t400;
    *(uint8_t*)0x7fff001fed69 = t401;
    *(uint64_t*)0x7fff001fed68 = v4398;

    // 0x141f6bff9: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4434;

    // 0x141f6c014: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4460;

    // 0x141f6c027: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4484;

    // 0x141f6c035: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t402;
    *(uint8_t*)0x7fff001fedae = t403;
    *(uint8_t*)0x7fff001fedad = t404;
    *(uint8_t*)0x7fff001fedac = t405;
    *(uint8_t*)0x7fff001fedab = t406;
    *(uint8_t*)0x7fff001fedaa = t407;
    *(uint8_t*)0x7fff001feda9 = t408;
    *(uint64_t*)0x7fff001feda8 = v4506;

    // 0x141f6c040: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4524;

    // 0x141f6c04d: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t409;
    *(uint8_t*)0x7fff001fedbe = t410;
    *(uint8_t*)0x7fff001fedbd = t411;
    *(uint8_t*)0x7fff001fedbc = t412;
    *(uint8_t*)0x7fff001fedbb = t413;
    *(uint8_t*)0x7fff001fedba = t414;
    *(uint8_t*)0x7fff001fedb9 = t415;
    *(uint64_t*)0x7fff001fedb8 = v4537;

    // 0x141f6c05f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t416;
    *(uint8_t*)0x7fff001fed5e = t417;
    *(uint8_t*)0x7fff001fed5d = t418;
    *(uint8_t*)0x7fff001fed5c = t419;
    *(uint8_t*)0x7fff001fed5b = t420;
    *(uint8_t*)0x7fff001fed5a = t421;
    *(uint8_t*)0x7fff001fed59 = t422;
    *(uint64_t*)0x7fff001fed58 = v4559;

    // 0x141f6c06a: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t423;
    *(uint8_t*)0x7fff001fed36 = t424;
    *(uint8_t*)0x7fff001fed35 = t425;
    *(uint8_t*)0x7fff001fed34 = t426;
    *(uint8_t*)0x7fff001fed33 = t427;
    *(uint8_t*)0x7fff001fed32 = t428;
    *(uint8_t*)0x7fff001fed31 = t429;
    *(uint64_t*)0x7fff001fed30 = v4574;

    // 0x141f6c07f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t430;
    *(uint8_t*)0x7fff001fed26 = t431;
    *(uint8_t*)0x7fff001fed25 = t432;
    *(uint8_t*)0x7fff001fed24 = t433;
    *(uint8_t*)0x7fff001fed23 = t434;
    *(uint8_t*)0x7fff001fed22 = t435;
    *(uint8_t*)0x7fff001fed21 = t436;
    *(uint64_t*)0x7fff001fed20 = v4591;

    // 0x141f6c089: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t437;
    *(uint8_t*)0x7fff001fed56 = t438;
    *(uint8_t*)0x7fff001fed55 = t439;
    *(uint8_t*)0x7fff001fed54 = t440;
    *(uint8_t*)0x7fff001fed53 = t441;
    *(uint8_t*)0x7fff001fed52 = t442;
    *(uint8_t*)0x7fff001fed51 = t443;
    *(uint64_t*)0x7fff001fed50 = v4606;

    // 0x141f6c09a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t444;
    *(uint8_t*)0x7fff001fed2e = t445;
    *(uint8_t*)0x7fff001fed2d = t446;
    *(uint8_t*)0x7fff001fed2c = t447;
    *(uint8_t*)0x7fff001fed2b = t448;
    *(uint8_t*)0x7fff001fed2a = t449;
    *(uint8_t*)0x7fff001fed29 = t450;
    *(uint64_t*)0x7fff001fed28 = v4627;

    // 0x141f6c0b9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4682;

    // 0x141f6c0c6: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t451;
    *(uint8_t*)0x7fff001fecd6 = t452;
    *(uint8_t*)0x7fff001fecd5 = t453;
    *(uint8_t*)0x7fff001fecd4 = t454;
    *(uint8_t*)0x7fff001fecd3 = t455;
    *(uint8_t*)0x7fff001fecd2 = t456;
    *(uint8_t*)0x7fff001fecd1 = t457;
    *(uint64_t*)0x7fff001fecd0 = v4702;

    // 0x141f6c0cd: movzx eax, cl
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x141f6c0f6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t460;
    *(uint8_t*)0x7fff001fed06 = t461;
    *(uint8_t*)0x7fff001fed05 = t462;
    *(uint8_t*)0x7fff001fed04 = t463;
    *(uint8_t*)0x7fff001fed03 = t464;
    *(uint8_t*)0x7fff001fed02 = t465;
    *(uint8_t*)0x7fff001fed01 = t466;
    *(uint64_t*)0x7fff001fed00 = v4747;

    // 0x141f6c100: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x38;
    *(uint8_t*)0x7fff001fed86 = 0x7d;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0xb5;
    *(uint8_t*)0x7fff001fed83 = 0xa1;
    *(uint8_t*)0x7fff001fed82 = 0x28;
    *(uint8_t*)0x7fff001fed81 = 0x4c;
    *(uint64_t*)0x7fff001fed80 = v4762;

    // 0x141f6c10b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t467;
    *(uint8_t*)0x7fff001fed4e = t468;
    *(uint8_t*)0x7fff001fed4d = t469;
    *(uint8_t*)0x7fff001fed4c = t470;
    *(uint8_t*)0x7fff001fed4b = t471;
    *(uint8_t*)0x7fff001fed4a = t472;
    *(uint8_t*)0x7fff001fed49 = t473;
    *(uint64_t*)0x7fff001fed48 = v4775;

    // 0x141f6c116: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v4788;

    // 0x141f6c12b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t474;
    *(uint8_t*)0x7fff001fed0e = t475;
    *(uint8_t*)0x7fff001fed0d = t476;
    *(uint8_t*)0x7fff001fed0c = t477;
    *(uint8_t*)0x7fff001fed0b = t478;
    *(uint8_t*)0x7fff001fed0a = t479;
    *(uint8_t*)0x7fff001fed09 = t480;
    *(uint64_t*)0x7fff001fed08 = v4803;

    // 0x141f6c139: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t481;
    *(uint8_t*)0x7fff001fecf6 = t482;
    *(uint8_t*)0x7fff001fecf5 = t483;
    *(uint8_t*)0x7fff001fecf4 = t484;
    *(uint8_t*)0x7fff001fecf3 = t485;
    *(uint8_t*)0x7fff001fecf2 = t486;
    *(uint8_t*)0x7fff001fecf1 = t487;
    *(uint64_t*)0x7fff001fecf0 = v4816;

    // 0x141f6c147: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t488;
    *(uint8_t*)0x7fff001fecee = t489;
    *(uint8_t*)0x7fff001feced = t490;
    *(uint8_t*)0x7fff001fecec = t491;
    *(uint8_t*)0x7fff001feceb = t492;
    *(uint8_t*)0x7fff001fecea = t493;
    *(uint8_t*)0x7fff001fece9 = t494;
    *(uint64_t*)0x7fff001fece8 = v4829;

    // 0x141f6c155: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t495;
    *(uint8_t*)0x7fff001fecde = t496;
    *(uint8_t*)0x7fff001fecdd = t497;
    *(uint8_t*)0x7fff001fecdc = t498;
    *(uint8_t*)0x7fff001fecdb = t499;
    *(uint8_t*)0x7fff001fecda = t500;
    *(uint8_t*)0x7fff001fecd9 = t501;
    *(uint64_t*)0x7fff001fecd8 = v4842;

    // 0x141f6c163: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t502;
    *(uint8_t*)0x7fff001feda6 = t503;
    *(uint8_t*)0x7fff001feda5 = t504;
    *(uint8_t*)0x7fff001feda4 = t505;
    *(uint8_t*)0x7fff001feda3 = t506;
    *(uint8_t*)0x7fff001feda2 = t507;
    *(uint8_t*)0x7fff001feda1 = t508;
    *(uint64_t*)0x7fff001feda0 = v4855;

    // 0x141f6c171: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x64;
    *(uint8_t*)0x7fff001fece6 = 0x69;
    *(uint8_t*)0x7fff001fece5 = 0xfc;
    *(uint8_t*)0x7fff001fece4 = 0x62;
    *(uint8_t*)0x7fff001fece3 = 0x66;
    *(uint8_t*)0x7fff001fece2 = 0xa4;
    *(uint8_t*)0x7fff001fece1 = 0xad;
    *(uint64_t*)0x7fff001fece0 = v4868;

    // 0x141f6c189: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001ff02b = 0x80;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x80000000;

    // 0x141f6c1d7: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v4801;

    // 0x141f6c212: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5033;

    // 0x141f6c24d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5103;

    // 0x141f6c2b8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5232;

    // 0x141f6c2e7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5291;

    // 0x141f6c33b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5392;

    // 0x141f6c35f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5445;

    // 0x141f6c36b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5462;

    // 0x141f6c376: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v5479;

    // 0x141f6c382: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5500;

    // 0x141f6c388: cmp r9, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f6c398: mov dword ptr [r12 + rdx], esi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x2;
    *(uint8_t*)0x7fff001ff020 = 0x4;
    *(uint32_t*)0x7fff001ff020 = 0x204;

    // 0x141f6c3d0: cmp qword ptr [rbp - 0x20], r15
    *(bytes<0>*)<sym> = v5291;

    // 0x141f6c3f3: cmp r8, r15
    *(bytes<0>*)<sym> = v5344;

    // 0x141f6c40d: cmp r14, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v5410;

    // 0x141f6c43d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x8;
    *(uint8_t*)0x7fff001fee16 = 0xb3;
    *(uint8_t*)0x7fff001fee15 = 0xd6;
    *(uint8_t*)0x7fff001fee14 = 0x33;
    *(uint8_t*)0x7fff001fee13 = 0x3f;
    *(uint8_t*)0x7fff001fee12 = 0x40;
    *(uint8_t*)0x7fff001fee11 = 0x5e;
    *(uint64_t*)0x7fff001fee10 = v5749;

    // 0x141f6c553: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x8;
    *(uint8_t*)0x7fff001fedde = 0xb3;
    *(uint8_t*)0x7fff001feddd = 0xd6;
    *(uint8_t*)0x7fff001feddc = 0x33;
    *(uint8_t*)0x7fff001feddb = 0x3f;
    *(uint8_t*)0x7fff001fedda = 0x40;
    *(uint8_t*)0x7fff001fedd9 = 0x5e;
    *(uint64_t*)0x7fff001fedd8 = v6077;

    // 0x141f6c56c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t509;
    *(uint8_t*)0x7fff001fedf6 = t510;
    *(uint8_t*)0x7fff001fedf5 = t511;
    *(uint8_t*)0x7fff001fedf4 = t512;
    *(uint8_t*)0x7fff001fedf3 = t513;
    *(uint8_t*)0x7fff001fedf2 = t514;
    *(uint8_t*)0x7fff001fedf1 = t515;
    *(uint64_t*)0x7fff001fedf0 = v6102;

    // 0x141f6c57e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t516;
    *(uint8_t*)0x7fff001fee1e = t517;
    *(uint8_t*)0x7fff001fee1d = t518;
    *(uint8_t*)0x7fff001fee1c = t519;
    *(uint8_t*)0x7fff001fee1b = t520;
    *(uint8_t*)0x7fff001fee1a = t521;
    *(uint8_t*)0x7fff001fee19 = t522;
    *(uint64_t*)0x7fff001fee18 = v6119;

    // 0x141f6c585: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t523;
    *(uint8_t*)0x7fff001fee0e = t524;
    *(uint8_t*)0x7fff001fee0d = t525;
    *(uint8_t*)0x7fff001fee0c = t526;
    *(uint8_t*)0x7fff001fee0b = t527;
    *(uint8_t*)0x7fff001fee0a = t528;
    *(uint8_t*)0x7fff001fee09 = t529;
    *(uint64_t*)0x7fff001fee08 = v6134;

    // 0x141f6c58c: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t530;
    *(uint8_t*)0x7fff001fee26 = t531;
    *(uint8_t*)0x7fff001fee25 = t532;
    *(uint8_t*)0x7fff001fee24 = t533;
    *(uint8_t*)0x7fff001fee23 = t534;
    *(uint8_t*)0x7fff001fee22 = t535;
    *(uint8_t*)0x7fff001fee21 = t536;
    *(uint64_t*)0x7fff001fee20 = v6153;

    // 0x141f6c5d4: cmp r9, rcx
    *(bytes<0>*)<sym> = t537;

    // 0x141f6c5da: and eax, edi
    *(bytes<0>*)<sym> = t538;

    // 0x141f6c629: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t539;
    *(uint8_t*)0x7fff001fedee = t540;
    *(uint8_t*)0x7fff001feded = t541;
    *(uint8_t*)0x7fff001fedec = t542;
    *(uint8_t*)0x7fff001fedeb = t543;
    *(uint8_t*)0x7fff001fedea = t544;
    *(uint8_t*)0x7fff001fede9 = t545;
    *(uint64_t*)0x7fff001fede8 = v6342;

    // 0x141f6c750: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t546;
    *(uint8_t*)0x7fff001fedce = t547;
    *(uint8_t*)0x7fff001fedcd = t548;
    *(uint8_t*)0x7fff001fedcc = t549;
    *(uint8_t*)0x7fff001fedcb = t550;
    *(uint8_t*)0x7fff001fedca = t551;
    *(uint8_t*)0x7fff001fedc9 = t552;
    *(uint64_t*)0x7fff001fedc8 = v6672;

    // 0x141f6c856: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff7;

    // 0x141f6c90b: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xffffffc000000400;

    // 0x141f6c91d: mov qword ptr [rax + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0x8;
    *(uint8_t*)0x7fff001ff00e = 0xb3;
    *(uint8_t*)0x7fff001ff00d = 0xd6;
    *(uint8_t*)0x7fff001ff00c = 0x33;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0x40;
    *(uint8_t*)0x7fff001ff009 = 0x5e;
    *(uint64_t*)0x7fff001ff008 = v7223;

    // 0x141f6c9c1: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t553;
    *(uint8_t*)0x7fff001fee46 = t554;
    *(uint8_t*)0x7fff001fee45 = t555;
    *(uint8_t*)0x7fff001fee44 = t556;
    *(uint8_t*)0x7fff001fee43 = t557;
    *(uint8_t*)0x7fff001fee42 = t558;
    *(uint8_t*)0x7fff001fee41 = t559;
    *(uint64_t*)0x7fff001fee40 = v7439;

    // 0x141f6c9c5: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t560;
    *(uint8_t*)0x7fff001fee4e = t561;
    *(uint8_t*)0x7fff001fee4d = t562;
    *(uint8_t*)0x7fff001fee4c = t563;
    *(uint8_t*)0x7fff001fee4b = t564;
    *(uint8_t*)0x7fff001fee4a = t565;
    *(uint8_t*)0x7fff001fee49 = t566;
    *(uint64_t*)0x7fff001fee48 = v6860;

    // 0x141f6c9ca: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t567;
    *(uint8_t*)0x7fff001fee76 = t568;
    *(uint8_t*)0x7fff001fee75 = t569;
    *(uint8_t*)0x7fff001fee74 = t570;
    *(uint8_t*)0x7fff001fee73 = t571;
    *(uint8_t*)0x7fff001fee72 = t572;
    *(uint8_t*)0x7fff001fee71 = t573;
    *(uint64_t*)0x7fff001fee70 = v6938;

    // 0x141f6c9cf: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7270;

    // 0x141f6c9db: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t574;
    *(uint8_t*)0x7fff001feece = t575;
    *(uint8_t*)0x7fff001feecd = t576;
    *(uint8_t*)0x7fff001feecc = t577;
    *(uint8_t*)0x7fff001feecb = t578;
    *(uint8_t*)0x7fff001feeca = t579;
    *(uint8_t*)0x7fff001feec9 = t580;
    *(uint64_t*)0x7fff001feec8 = v7485;

    // 0x141f6c9e3: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t581;
    *(uint8_t*)0x7fff001fef2e = t582;
    *(uint8_t*)0x7fff001fef2d = t583;
    *(uint8_t*)0x7fff001fef2c = t584;
    *(uint8_t*)0x7fff001fef2b = t585;
    *(uint8_t*)0x7fff001fef2a = t586;
    *(uint8_t*)0x7fff001fef29 = t587;
    *(uint64_t*)0x7fff001fef28 = v7402;

    // 0x141f6c9f3: movzx eax, al
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x141f6ca12: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t590;
    *(uint8_t*)0x7fff001fef36 = t591;
    *(uint8_t*)0x7fff001fef35 = t592;
    *(uint8_t*)0x7fff001fef34 = t593;
    *(uint8_t*)0x7fff001fef33 = t594;
    *(uint8_t*)0x7fff001fef32 = t595;
    *(uint8_t*)0x7fff001fef31 = t596;
    *(uint64_t*)0x7fff001fef30 = v7554;

    // 0x141f6ca7c: cmp rsi, rcx
    *(bytes<0>*)<sym> = t597;

    // 0x141f6ca7f: adc edx, edi
    *(bytes<0>*)<sym> = t598;

    // 0x141f6caa0: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t599;
    *(uint8_t*)0x7fff001fef3e = t600;
    *(uint8_t*)0x7fff001fef3d = t601;
    *(uint8_t*)0x7fff001fef3c = t602;
    *(uint8_t*)0x7fff001fef3b = t603;
    *(uint8_t*)0x7fff001fef3a = t604;
    *(uint8_t*)0x7fff001fef39 = t605;
    *(uint64_t*)0x7fff001fef38 = v7708;

    // 0x141f6cac4: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t606;
    *(uint8_t*)0x7fff001fef46 = t607;
    *(uint8_t*)0x7fff001fef45 = t608;
    *(uint8_t*)0x7fff001fef44 = t609;
    *(uint8_t*)0x7fff001fef43 = t610;
    *(uint8_t*)0x7fff001fef42 = t611;
    *(uint8_t*)0x7fff001fef41 = t612;
    *(uint64_t*)0x7fff001fef40 = v7739;

    // 0x141f6caf5: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t613;
    *(uint8_t*)0x7fff001fef66 = t614;
    *(uint8_t*)0x7fff001fef65 = t615;
    *(uint8_t*)0x7fff001fef64 = t616;
    *(uint8_t*)0x7fff001fef63 = t617;
    *(uint8_t*)0x7fff001fef62 = t618;
    *(uint8_t*)0x7fff001fef61 = t619;
    *(uint64_t*)0x7fff001fef60 = v7785;

    // 0x141f6cb0c: cmp qword ptr [rbp - 0x168], 0
    *(bytes<0>*)<sym> = v4361;

    // 0x141f6cb31: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t620;
    *(uint8_t*)0x7fff001fef9e = t621;
    *(uint8_t*)0x7fff001fef9d = t622;
    *(uint8_t*)0x7fff001fef9c = t623;
    *(uint8_t*)0x7fff001fef9b = t624;
    *(uint8_t*)0x7fff001fef9a = t625;
    *(uint8_t*)0x7fff001fef99 = t626;
    *(uint64_t*)0x7fff001fef98 = v7860;

    // 0x141f6cb7d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t627;
    *(uint8_t*)0x7fff001fefb6 = t628;
    *(uint8_t*)0x7fff001fefb5 = t629;
    *(uint8_t*)0x7fff001fefb4 = t630;
    *(uint8_t*)0x7fff001fefb3 = t631;
    *(uint8_t*)0x7fff001fefb2 = t632;
    *(uint8_t*)0x7fff001fefb1 = t633;
    *(uint64_t*)0x7fff001fefb0 = v7959;

    // 0x141f6cbc6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t634;
    *(uint8_t*)0x7fff001fefde = t635;
    *(uint8_t*)0x7fff001fefdd = t636;
    *(uint8_t*)0x7fff001fefdc = t637;
    *(uint8_t*)0x7fff001fefdb = t638;
    *(uint8_t*)0x7fff001fefda = t639;
    *(uint8_t*)0x7fff001fefd9 = t640;
    *(uint64_t*)0x7fff001fefd8 = v8026;

    // 0x141f6cbd8: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x47;
    *(uint8_t*)0x7fff001fefe6 = 0x7a;
    *(uint8_t*)0x7fff001fefe5 = 0xca;
    *(uint8_t*)0x7fff001fefe4 = 0xc5;
    *(uint8_t*)0x7fff001fefe3 = 0xf5;
    *(uint8_t*)0x7fff001fefe2 = 0x7b;
    *(uint8_t*)0x7fff001fefe1 = 0xd7;
    *(uint64_t*)0x7fff001fefe0 = v8045;

    // 0x141f6cbea: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xb0;
    *(uint8_t*)0x7fff001fefee = 0xa0;
    *(uint8_t*)0x7fff001fefed = 0xc5;
    *(uint8_t*)0x7fff001fefec = 0x9e;
    *(uint8_t*)0x7fff001fefeb = 0x62;
    *(uint8_t*)0x7fff001fefea = 0x49;
    *(uint8_t*)0x7fff001fefe9 = 0xd8;
    *(uint64_t*)0x7fff001fefe8 = v8058;

    // 0x141f6cc02: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x36;
    *(uint8_t*)0x7fff001feff6 = 0x7a;
    *(uint8_t*)0x7fff001feff5 = 0x35;
    *(uint8_t*)0x7fff001feff4 = 0x68;
    *(uint8_t*)0x7fff001feff3 = 0x55;
    *(uint8_t*)0x7fff001feff2 = 0xc7;
    *(uint8_t*)0x7fff001feff1 = 0x58;
    *(uint64_t*)0x7fff001feff0 = v8081;

    // 0x1403ff216: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x1403ff21b;

    // 0x1403ff223: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x1403ff227;

    // 0x8b3d6333f405e55: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t641;
    *(uint8_t*)0x8b3d6333f405e55 = t641;

    // 0x8b3d6333f405e57: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t642;
    *(uint8_t*)0x8b3d6333f405e55 = t642;

    // 0x8b3d6333f405e59: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t643;
    *(uint8_t*)0x8b3d6333f405e55 = t643;

    // 0x8b3d6333f405e5b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t644;
    *(uint8_t*)0x8b3d6333f405e55 = t644;

    // 0x8b3d6333f405e5d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t645;
    *(uint8_t*)0x8b3d6333f405e55 = t645;

    // 0x8b3d6333f405e5f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t646;
    *(uint8_t*)0x8b3d6333f405e55 = t646;

    // 0x8b3d6333f405e61: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t647;
    *(uint8_t*)0x8b3d6333f405e55 = t647;

    // 0x8b3d6333f405e63: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t648;
    *(uint8_t*)0x8b3d6333f405e55 = t648;

    // 0x8b3d6333f405e65: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t649;
    *(uint8_t*)0x8b3d6333f405e55 = t649;

    // 0x8b3d6333f405e67: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t650;
    *(uint8_t*)0x8b3d6333f405e55 = t650;

    // 0x8b3d6333f405e69: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t651;
    *(uint8_t*)0x8b3d6333f405e55 = t651;

    // 0x8b3d6333f405e6b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t652;
    *(uint8_t*)0x8b3d6333f405e55 = t652;

    // 0x8b3d6333f405e6d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t653;
    *(uint8_t*)0x8b3d6333f405e55 = t653;

    // 0x8b3d6333f405e6f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t654;
    *(uint8_t*)0x8b3d6333f405e55 = t654;

    // 0x8b3d6333f405e71: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t655;
    *(uint8_t*)0x8b3d6333f405e55 = t655;

    // 0x8b3d6333f405e73: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t656;
    *(uint8_t*)0x8b3d6333f405e55 = t656;

    // 0x8b3d6333f405e75: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t657;
    *(uint8_t*)0x8b3d6333f405e55 = t657;

    // 0x8b3d6333f405e77: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t658;
    *(uint8_t*)0x8b3d6333f405e55 = t658;

    // 0x8b3d6333f405e79: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t659;
    *(uint8_t*)0x8b3d6333f405e55 = t659;

    // 0x8b3d6333f405e7b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t660;
    *(uint8_t*)0x8b3d6333f405e55 = t660;

    // 0x8b3d6333f405e7d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t661;
    *(uint8_t*)0x8b3d6333f405e55 = t661;

    // 0x8b3d6333f405e7f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t662;
    *(uint8_t*)0x8b3d6333f405e55 = t662;

    // 0x8b3d6333f405e81: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t663;
    *(uint8_t*)0x8b3d6333f405e55 = t663;

    // 0x8b3d6333f405e83: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t664;
    *(uint8_t*)0x8b3d6333f405e55 = t664;

    // 0x8b3d6333f405e85: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t665;
    *(uint8_t*)0x8b3d6333f405e55 = t665;

    // 0x8b3d6333f405e87: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t666;
    *(uint8_t*)0x8b3d6333f405e55 = t666;

    // 0x8b3d6333f405e89: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t667;
    *(uint8_t*)0x8b3d6333f405e55 = t667;

    // 0x8b3d6333f405e8b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t668;
    *(uint8_t*)0x8b3d6333f405e55 = t668;

    // 0x8b3d6333f405e8d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t669;
    *(uint8_t*)0x8b3d6333f405e55 = t669;

    // 0x8b3d6333f405e8f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t670;
    *(uint8_t*)0x8b3d6333f405e55 = t670;

    // 0x8b3d6333f405e91: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t671;
    *(uint8_t*)0x8b3d6333f405e55 = t671;

    // 0x8b3d6333f405e93: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t672;
    *(uint8_t*)0x8b3d6333f405e55 = t672;

    // 0x8b3d6333f405e95: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t673;
    *(uint8_t*)0x8b3d6333f405e55 = t673;

    // 0x8b3d6333f405e97: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t674;
    *(uint8_t*)0x8b3d6333f405e55 = t674;

    // 0x8b3d6333f405e99: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t675;
    *(uint8_t*)0x8b3d6333f405e55 = t675;

    // 0x8b3d6333f405e9b: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t676;
    *(uint8_t*)0x8b3d6333f405e55 = t676;

    // 0x8b3d6333f405e9d: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t677;
    *(uint8_t*)0x8b3d6333f405e55 = t677;

    // 0x8b3d6333f405e9f: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t678;
    *(uint8_t*)0x8b3d6333f405e55 = t678;

    // 0x8b3d6333f405ea1: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t679;
    *(uint8_t*)0x8b3d6333f405e55 = t679;

    // 0x8b3d6333f405ea3: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t680;
    *(uint8_t*)0x8b3d6333f405e55 = t680;

    // 0x8b3d6333f405ea5: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t681;
    *(uint8_t*)0x8b3d6333f405e55 = t681;

    // 0x8b3d6333f405ea7: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t682;
    *(uint8_t*)0x8b3d6333f405e55 = t682;

    // 0x8b3d6333f405ea9: add byte ptr [rax], al
    *(uint8_t*)0x8b3d6333f405e55 = t683;
    *(uint8_t*)0x8b3d6333f405e55 = t683;
```
