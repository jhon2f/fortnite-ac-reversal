# Devirtualized pseudocode — chain driver_1403aef25

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aef25` |
| seed | `0xb2c3f3044db882ae` |
| insns_emulated | `3336` |
| expected_insns | `955` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3e4e7b5be2d16ad8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 932 |
| raw mem_writes | 5795 |
| stmts after lifting | 2235 |
| constant-only writes before fold | 1036 |
| constant-only writes after fold  | 1036 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 536 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.92 |

## Final register state (meta.final_regs)

```
   rax = 0x3e4e7b5be2d158f8
   rcx = 0x909a2d48724c3e38
   rdx = 0x9b64fffc71006ba0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x3e4e7b5be2d16ada
```

## CSE common sub-expressions

```
    t1 = (v3386 ^ v3384)
    t2 = (v3390 * v3384)
    t3 = (v3401 >> 0x3c)
    t4 = (v3410 >> 0x20)
    t5 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
    t6 = (v3419 ^ v3397)
    t7 = (v3435 ^ v3433)
    t8 = (v3437 * v3433)
    t9 = (v3448 >> 0x3c)
   t10 = (v3457 >> 0x20)
   t11 = (v3459 >> (zext<64>(extract<7:0>(v3450)) & 0x3f))
   t12 = (v3426 * v3384)
   t13 = (v3466 ^ v3444)
   t14 = (v3477 * v3433)
   t15 = (v3473 ^ v3484)
   t16 = (v3497 ^ v3495)
   t17 = (v3501 * v3495)
   t18 = (v3512 >> 0x3c)
   t19 = (v3521 >> 0x20)
   t20 = (v3523 >> (zext<64>(extract<7:0>(v3514)) & 0x3f))
   t21 = (v3537 ^ v3488)
   t22 = (v3530 ^ v3508)
   t23 = (v3557 * v3495)
   t24 = (v3564 ^ v3484)
   t25 = (v3575 ^ v3568)
   t26 = (v3599 ^ v3597)
   t27 = (v3612 * v3597)
   t28 = (v3623 >> 0x3c)
   t29 = (v3632 >> 0x20)
   t30 = (v3634 >> (zext<64>(extract<7:0>(v3625)) & 0x3f))
   t31 = (v3641 ^ v3619)
   t32 = (v3648 * v3597)
   t33 = (v3655 ^ v3484)
   t34 = (v3666 ^ v3659)
   t35 = (v3739 | v3539)
   t36 = (v3741 | v3675)
   t37 = concat(0x0, ((v3760 == 1) ? 0x1 : 0x0))
   t38 = (v3766 ^ v3764)
   t39 = (v3768 * v3764)
   t40 = (v3779 >> 0x3c)
   t41 = (v3788 >> 0x20)
   t42 = (v3790 >> (zext<64>(extract<7:0>(v3781)) & 0x3f))
   t43 = (v3797 ^ v3775)
   t44 = (v3804 * v3764)
   t45 = (v3811 ^ v3484)
   t46 = (v3815 - v3822)
   t47 = (v3838 + v3830)
   t48 = zext<?>(v3848)
   t49 = (v3840 * v3849)
   t50 = (v3867 + v3822)
   t51 = (v4075 - v3871)
   t52 = (v4278 - v3871)
   t53 = (v4285 - v4102)
   t54 = (v4314 + v4306)
   t55 = (v4500 + v3871)
   t56 = (v4510 + v4502)
   t57 = (v4873 ^ v4871)
   t58 = (v4875 * v4871)
   t59 = (v4886 >> 0x3c)
   t60 = (v4895 >> 0x20)
   t61 = (v4897 >> (zext<64>(extract<7:0>(v4888)) & 0x3f))
   t62 = (v4911 - v4502)
   t63 = (v4904 ^ v4882)
   t64 = (v4921 * v4871)
   t65 = (v4934 ^ v4932)
   t66 = (v4936 * v4932)
   t67 = (v4947 >> 0x3c)
   t68 = (v4956 >> 0x20)
   t69 = (v4958 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
   t70 = (v4965 ^ v4943)
   t71 = (v4972 * v4932)
   t72 = (v4928 ^ v4979)
   t73 = (v4992 ^ v4990)
   t74 = (v4994 * v4990)
   t75 = (v5005 >> 0x3c)
   t76 = (v5014 >> 0x20)
   t77 = (v5016 >> (zext<64>(extract<7:0>(v5007)) & 0x3f))
   t78 = (v5030 ^ v4983)
   t79 = (v5023 ^ v5001)
   t80 = (v5039 * v4990)
   t81 = (v5046 ^ v4979)
   t82 = (v5057 ^ v5050)
   t83 = (v5059 | v5032)
   t84 = concat(extract<63:8>(v5116), ((v5121 == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v5116), (((v5121 == 1) ? 0x1 : 0x0) & 0x1))
   t86 = (v5145 ^ v5132)
   t87 = (v5147 * v5132)
   t88 = (v5158 >> 0x3c)
   t89 = (v5167 >> 0x20)
   t90 = (v5169 >> (zext<64>(extract<7:0>(v5160)) & 0x3f))
   t91 = (v5176 ^ v5154)
   t92 = (v5183 * v5132)
   t93 = (v5190 ^ v4979)
   t94 = concat(0x0, ((v5209 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v5216)
   t96 = zext<?>(v5219)
   t97 = (v4869 ^ v5240)
   t98 = (v5242 * v5240)
   t99 = (v5253 >> 0x3c)
  t100 = (v5262 >> 0x20)
  t101 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
  t102 = (v5271 ^ v5249)
  t103 = (v5278 * v5240)
  t104 = (v5285 ^ v4979)
  t105 = (v5289 - v3871)
  t106 = (v5296 - v4102)
  t107 = (v5312 - v5112)
  t108 = (v5328 + v5320)
  t109 = (v5112 + v4512)
  t110 = (v5346 + v5338)
  t111 = (v5330 * v5227)
  t112 = (v5348 + v5356)
  t113 = zext<?>(v5383)
  t114 = zext<?>(v5386)
  t115 = zext<?>(v5394)
  t116 = zext<?>(v5397)
  t117 = zext<?>(v5405)
  t118 = zext<?>(v5414)
  t119 = zext<?>(v5417)
  t120 = zext<?>(v5425)
  t121 = zext<?>(v5434)
  t122 = zext<?>(v5437)
  t123 = zext<?>(v5446)
  t124 = (v5454 >> 0x1a)
  t125 = zext<?>(v5463)
  t126 = zext<?>(v5466)
  t127 = (v5474 >> 0x19)
  t128 = zext<?>(v5483)
  t129 = concat(0x0, (((~(v5500) & ~(v5504)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5516)
  t131 = zext<?>(v5527)
  t132 = zext<?>(v5536)
  t133 = (v5537 << 0x1a)
  t134 = (v5447 | v5547)
  t135 = zext<?>(v5561)
  t136 = zext<?>(v5569)
  t137 = (v5577 >> 0x34)
  t138 = (v5586 >> 0x33)
  t139 = zext<?>(v5595)
  t140 = zext<?>(v5610)
  t141 = concat(0x0, ((v5617 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v5621)
  t143 = concat(0x0, (((~(v5638) & ~(v5642)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5646)
  t145 = zext<?>(v5654)
  t146 = concat(extract<63:16>(v5579), (extract<15:0>(v5579) + zext<?>(v5665)))
  t147 = zext<?>(v5791)
  t148 = (v5800 & v5554)
  t149 = zext<?>(v5809)
  t150 = (v5810 << 0x34)
  t151 = (v5802 | v5818)
  t152 = (v5832 & v5381)
  t153 = (v5834 + v5834)
  t154 = (v5381 + v5849)
  t155 = (v5853 - v5841)
  t156 = (v5863 >> 0x23)
  t157 = (v5381 >> 0x22)
  t158 = zext<?>(v5879)
  t159 = zext<?>(v5887)
  t160 = (v5673 - v5825)
  t161 = (v5918 | v3722)
  t162 = (v5929 & v5927)
  t163 = (v5851 & v5927)
  t164 = zext<?>(v5955)
  t165 = (v5855 - 0x1)
  t166 = (v5964 & v5927)
  t167 = concat(0x0, ((v5991 == 0) ? 0x1 : 0x0))
  t168 = zext<?>(v6003)
  t169 = zext<?>(v6029)
  t170 = zext<?>(v6043)
  t171 = zext<?>(v6052)
  t172 = zext<?>(v6081)
  t173 = zext<?>(v6096)
  t174 = (v6097 << 0x23)
  t175 = (v6105 | v6060)
  t176 = (v6119 - v5910)
  t177 = (v6121 * v5920)
  t178 = (v5896 - v6170)
  t179 = -(v5910)
  t180 = (v5910 + v6129)
  t181 = (v6186 - v6129)
  t182 = (v6196 - v6129)
  t183 = (v6204 + v6224)
  t184 = (v6178 - v6224)
  t185 = (v6214 - v6224)
  t186 = (v6274 | v5099)
  t187 = (v6266 * v6276)
  t188 = (v6294 + v6258)
  t189 = (v6332 - v6334)
  t190 = (v6336 * v5920)
  t191 = (v6334 + v6344)
  t192 = -(v6348)
  t193 = (v6344 + v6366)
  t194 = -(v6370)
  t195 = (v6366 + v6364)
  t196 = (v6614 - v6606)
  t197 = (v6624 * v6640)
  t198 = (v6632 + v6642)
  t199 = (v6654 | v3539)
  t200 = (v6656 | v3577)
  t201 = concat(extract<63:8>(v6690), ((v6688 == 0) ? 0x1 : 0x0))
  t202 = concat(extract<63:8>(v6690), (((v6688 == 0) ? 0x1 : 0x0) & 0x22))
  t203 = (v6791 * v3849)
  t204 = (v6827 | v6818)
  t205 = (v6781 - v6799)
  t206 = (v6849 + v6841)
  t207 = (v6841 - v6861)
  t208 = (v6884 + v6876)
  t209 = zext<?>(v6917)
  t210 = (v6918 | v6825)
  t211 = (v6920 | v6909)
  t212 = (v6934 - v6112)
  t213 = (v6936 * v6927)
  t214 = (v6944 + v6112)
  t215 = (v6834 * v7034)
  t216 = (v7067 * v6640)
  t217 = (v7102 - v7109)
  t218 = (v7119 + v7111)
  t219 = (v7121 * v5920)
  t220 = (v7135 - v7109)
  t221 = (v7142 - v7129)
  t222 = (v7158 + v7150)
  t223 = (v7168 + v7129)
  t224 = (v7190 << 0x23)
  t225 = (v7192 + v5938)
  t226 = (v7233 * v7218)
  t227 = (v7239 - v7216)
  t228 = (v7241 + v7226)
  t229 = (v7199 >> 0xe)
  t230 = (v7249 + v7235)
  t231 = (v7287 - v7272)
  t232 = (v7289 * v6927)
  t233 = (v7297 + v7272)
  t234 = (v7322 - v7320)
  t235 = (v7272 - v7346)
  t236 = (v7365 * v5920)
  t237 = -(v7346)
  t238 = (v7379 - v7373)
  t239 = (v7324 - v7399)
  t240 = (v7182 - v7346)
  t241 = (v7415 + v7226)
  t242 = (v7279 * v7431)
  t243 = (v7407 - v7395)
  t244 = (v7423 - v7373)
  t245 = (v7451 - v7395)
  t246 = (v7467 * v7431)
  t247 = (v7486 + v7172)
  t248 = -(v7172)
  t249 = (v7496 * v7479)
  t250 = (v7504 + v7488)
  t251 = (v7529 * v7218)
  t252 = (v7531 + v5727)
  t253 = (v7433 + v7535)
  t254 = (v7564 * v6927)
  t255 = (v7608 + v7373)
  t256 = (v7610 + v7395)
  t257 = (v7475 + v7626)
  t258 = (v6876 - v7653)
  t259 = (v7663 + v7655)
  t260 = (v7665 * v5220)
  t261 = (v7685 + v6799)
  t262 = (v7693 + v6861)
  t263 = (v7701 + v7653)
  t264 = (v7709 + v7673)
  t265 = (v7725 + v7717)
  t266 = (v7727 + v5360)
  t267 = (v7911 * v7909)
  t268 = (v7917 >> 0x20)
  t269 = (v7926 >> 0x3c)
  t270 = (v7919 >> (zext<64>(extract<7:0>(v7928)) & 0x3f))
  t271 = (v7935 ^ v7913)
  t272 = (v7942 * v7909)
  t273 = (v7949 ^ v7905)
  t274 = (v7973 * v7953)
  t275 = (v7979 ^ v7905)
  t276 = (v7981 ^ v7975)
  t277 = (v7953 * v7907)
  t278 = (v7999 - v7995)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2403)
  t343 = extract<55:48>(v2403)
  t344 = extract<47:40>(v2403)
  t345 = extract<39:32>(v2403)
  t346 = extract<31:24>(v2403)
  t347 = extract<23:16>(v2403)
  t348 = extract<15:8>(v2403)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v3539)
  t364 = extract<55:48>(v3539)
  t365 = extract<47:40>(v3539)
  t366 = extract<39:32>(v3539)
  t367 = extract<31:24>(v3539)
  t368 = extract<23:16>(v3539)
  t369 = extract<15:8>(v3539)
  t370 = extract<63:56>(v3577)
  t371 = extract<55:48>(v3577)
  t372 = extract<47:40>(v3577)
  t373 = extract<39:32>(v3577)
  t374 = extract<31:24>(v3577)
  t375 = extract<23:16>(v3577)
  t376 = extract<15:8>(v3577)
  t377 = extract<63:56>(v3499)
  t378 = extract<55:48>(v3499)
  t379 = extract<47:40>(v3499)
  t380 = extract<39:32>(v3499)
  t381 = extract<31:24>(v3499)
  t382 = extract<23:16>(v3499)
  t383 = extract<15:8>(v3499)
  t384 = extract<63:56>(v3668)
  t385 = extract<55:48>(v3668)
  t386 = extract<47:40>(v3668)
  t387 = extract<39:32>(v3668)
  t388 = extract<31:24>(v3668)
  t389 = extract<23:16>(v3668)
  t390 = extract<15:8>(v3668)
  t391 = (extract<31:0>(v3762) & 0x1)
  t392 = extract<63:56>(v3849)
  t393 = extract<55:48>(v3849)
  t394 = extract<47:40>(v3849)
  t395 = extract<39:32>(v3849)
  t396 = extract<31:24>(v3848)
  t397 = extract<23:16>(v3848)
  t398 = extract<15:8>(v3848)
  t399 = extract<63:56>(v4102)
  t400 = extract<55:48>(v4102)
  t401 = extract<47:40>(v4102)
  t402 = extract<39:32>(v4102)
  t403 = extract<31:24>(v4102)
  t404 = extract<23:16>(v4102)
  t405 = extract<15:8>(v4102)
  t406 = extract<63:56>(v4512)
  t407 = extract<55:48>(v4512)
  t408 = extract<47:40>(v4512)
  t409 = extract<39:32>(v4512)
  t410 = extract<31:24>(v4512)
  t411 = extract<23:16>(v4512)
  t412 = extract<15:8>(v4512)
  t413 = extract<63:56>(v4869)
  t414 = extract<55:48>(v4869)
  t415 = extract<47:40>(v4869)
  t416 = extract<39:32>(v4869)
  t417 = extract<31:24>(v4869)
  t418 = extract<23:16>(v4869)
  t419 = extract<15:8>(v4869)
  t420 = (v5194 - v5201)
  t421 = (((v5121 == 1) ? 0x1 : 0x0) & 0x1)
  t422 = zext<?>(v5215)
  t423 = (extract<31:0>(v5213) & v5216)
  t424 = extract<63:56>(v5220)
  t425 = extract<55:48>(v5220)
  t426 = extract<47:40>(v5220)
  t427 = extract<39:32>(v5220)
  t428 = extract<31:24>(v5219)
  t429 = extract<23:16>(v5219)
  t430 = extract<15:8>(v5219)
  t431 = extract<63:56>(v5360)
  t432 = extract<55:48>(v5360)
  t433 = extract<47:40>(v5360)
  t434 = extract<39:32>(v5360)
  t435 = extract<31:24>(v5360)
  t436 = extract<23:16>(v5360)
  t437 = extract<15:8>(v5360)
  t438 = extract<31:0>(v5381)
  t439 = (v5383 & 0x3ffffff)
  t440 = (v5394 & 0x12c9353)
  t441 = (v5397 + v5397)
  t442 = extract<31:0>((0x32c9353 + v5381))
  t443 = (v5414 & 0x3ffffff)
  t444 = -(v5405)
  t445 = extract<31:0>((v5381 + v5426))
  t446 = (v5434 + 0x32c9353)
  t447 = (v5437 & 0x3ffffff)
  t448 = extract<31:0>(v5456)
  t449 = (v5463 & 0x3ffffff)
  t450 = (extract<31:0>(v5476) & 0x40fdbd)
  t451 = (v5446 - v5417)
  t452 = (v5417 - v5386)
  t453 = ((extract<31:0>(v5456) + 0x2207ede) + zext<?>(v5510))
  t454 = (v5516 - v5483)
  t455 = (v5527 - extract<31:0>(v5506))
  t456 = (v5536 & 0x3ffffff)
  t457 = (v5516 & 0x3ffffff)
  t458 = (extract<31:0>(v5588) & 0x29d)
  t459 = (v5483 + extract<31:0>(v5506))
  t460 = (extract<31:0>(v5619) & extract<31:0>(v5506))
  t461 = (v5561 - v5569)
  t462 = (extract<31:0>(v5644) | v5621)
  t463 = (v5646 + v5595)
  t464 = (v5569 - v5466)
  t465 = extract<63:56>(v5675)
  t466 = extract<55:48>(v5675)
  t467 = extract<47:40>(v5675)
  t468 = extract<39:32>(v5675)
  t469 = extract<31:24>(v5675)
  t470 = extract<23:16>(v5675)
  t471 = extract<15:8>(v5675)
  t472 = extract<63:56>(v5688)
  t473 = extract<55:48>(v5688)
  t474 = extract<47:40>(v5688)
  t475 = extract<39:32>(v5688)
  t476 = extract<31:24>(v5688)
  t477 = extract<23:16>(v5688)
  t478 = extract<15:8>(v5688)
  t479 = extract<63:56>(v5701)
  t480 = extract<55:48>(v5701)
  t481 = extract<47:40>(v5701)
  t482 = extract<39:32>(v5701)
  t483 = extract<31:24>(v5701)
  t484 = extract<23:16>(v5701)
  t485 = extract<15:8>(v5701)
  t486 = extract<63:56>(v5714)
  t487 = extract<55:48>(v5714)
  t488 = extract<47:40>(v5714)
  t489 = extract<39:32>(v5714)
  t490 = extract<31:24>(v5714)
  t491 = extract<23:16>(v5714)
  t492 = extract<15:8>(v5714)
  t493 = extract<63:56>(v5727)
  t494 = extract<55:48>(v5727)
  t495 = extract<47:40>(v5727)
  t496 = extract<39:32>(v5727)
  t497 = extract<31:24>(v5727)
  t498 = extract<23:16>(v5727)
  t499 = extract<15:8>(v5727)
  t500 = extract<63:56>(v5740)
  t501 = extract<55:48>(v5740)
  t502 = extract<47:40>(v5740)
  t503 = extract<39:32>(v5740)
  t504 = extract<31:24>(v5740)
  t505 = extract<23:16>(v5740)
  t506 = extract<15:8>(v5740)
  t507 = extract<63:56>(v5753)
  t508 = extract<55:48>(v5753)
  t509 = extract<47:40>(v5753)
  t510 = extract<39:32>(v5753)
  t511 = extract<31:24>(v5753)
  t512 = extract<23:16>(v5753)
  t513 = extract<15:8>(v5753)
  t514 = (extract<31:0>(v5783) - v5654)
  t515 = (v5791 + 0x94e)
  t516 = (extract<31:0>(v5872) & 0x164a7797)
  t517 = (extract<31:0>(v5865) - v5879)
  t518 = (v5940 - v5849)
  t519 = (v5887 + zext<?>(v5949))
  t520 = (v5971 - v5927)
  t521 = (v5940 - v5938)
  t522 = (v5955 - zext<?>(v5997))
  t523 = extract<31:0>((0x1b253bcb + v6004))
  t524 = extract<63:56>(v6030)
  t525 = extract<55:48>(v6030)
  t526 = extract<47:40>(v6030)
  t527 = extract<39:32>(v6030)
  t528 = extract<31:24>((0x1b253bcb + v6004))
  t529 = extract<23:16>((0x1b253bcb + v6004))
  t530 = extract<15:8>((0x1b253bcb + v6004))
  t531 = (v6003 + extract<31:0>(v5993))
  t532 = (v6029 | 0x1ff)
  t533 = extract<63:56>(v5938)
  t534 = extract<55:48>(v5938)
  t535 = extract<47:40>(v5938)
  t536 = extract<39:32>(v5938)
  t537 = extract<31:24>(v5938)
  t538 = extract<23:16>(v5938)
  t539 = extract<15:8>(v5938)
  t540 = (v5971 - v5938)
  t541 = (v6043 - (v6052 + zext<?>(v6075)))
  t542 = (v6081 + 0x1b253dca)
  t543 = extract<63:56>(v5920)
  t544 = extract<55:48>(v5920)
  t545 = extract<47:40>(v5920)
  t546 = extract<39:32>(v5920)
  t547 = extract<31:24>(v5920)
  t548 = extract<23:16>(v5920)
  t549 = extract<15:8>(v5920)
  t550 = extract<63:56>(v6276)
  t551 = extract<55:48>(v6276)
  t552 = extract<47:40>(v6276)
  t553 = extract<39:32>(v6276)
  t554 = extract<31:24>(v6276)
  t555 = extract<23:16>(v6276)
  t556 = extract<15:8>(v6276)
  t557 = extract<63:56>(v6690)
  t558 = extract<55:48>(v6690)
  t559 = extract<47:40>(v6690)
  t560 = extract<39:32>(v6690)
  t561 = extract<31:24>(v6690)
  t562 = extract<23:16>(v6690)
  t563 = extract<15:8>(v6690)
  t564 = extract<63:56>(v6298)
  t565 = extract<55:48>(v6298)
  t566 = extract<47:40>(v6298)
  t567 = extract<39:32>(v6298)
  t568 = extract<31:24>(v6298)
  t569 = extract<23:16>(v6298)
  t570 = extract<15:8>(v6298)
  t571 = extract<63:56>(v6646)
  t572 = extract<55:48>(v6646)
  t573 = extract<47:40>(v6646)
  t574 = extract<39:32>(v6646)
  t575 = extract<31:24>(v6646)
  t576 = extract<23:16>(v6646)
  t577 = extract<15:8>(v6646)
  t578 = extract<63:56>(v6799)
  t579 = extract<55:48>(v6799)
  t580 = extract<47:40>(v6799)
  t581 = extract<39:32>(v6799)
  t582 = extract<31:24>(v6799)
  t583 = extract<23:16>(v6799)
  t584 = extract<15:8>(v6799)
  t585 = extract<63:56>(v6861)
  t586 = extract<55:48>(v6861)
  t587 = extract<47:40>(v6861)
  t588 = extract<39:32>(v6861)
  t589 = extract<31:24>(v6861)
  t590 = extract<23:16>(v6861)
  t591 = extract<15:8>(v6861)
  t592 = extract<63:56>(v6894)
  t593 = extract<55:48>(v6894)
  t594 = extract<47:40>(v6894)
  t595 = extract<39:32>(v6894)
  t596 = extract<31:24>(v6894)
  t597 = extract<23:16>(v6894)
  t598 = extract<15:8>(v6894)
  t599 = (((v6688 == 0) ? 0x1 : 0x0) & 0x22)
  t600 = zext<?>(v6916)
  t601 = extract<63:56>(v6948)
  t602 = extract<55:48>(v6948)
  t603 = extract<47:40>(v6948)
  t604 = extract<39:32>(v6948)
  t605 = extract<31:24>(v6948)
  t606 = extract<23:16>(v6948)
  t607 = extract<15:8>(v6948)
  t608 = extract<63:56>(v7046)
  t609 = extract<55:48>(v7046)
  t610 = extract<47:40>(v7046)
  t611 = extract<39:32>(v7046)
  t612 = extract<31:24>(v7046)
  t613 = extract<23:16>(v7046)
  t614 = extract<15:8>(v7046)
  t615 = extract<63:56>(v7079)
  t616 = extract<55:48>(v7079)
  t617 = extract<47:40>(v7079)
  t618 = extract<39:32>(v7079)
  t619 = extract<31:24>(v7079)
  t620 = extract<23:16>(v7079)
  t621 = extract<15:8>(v7079)
  t622 = extract<63:56>(v7301)
  t623 = extract<55:48>(v7301)
  t624 = extract<47:40>(v7301)
  t625 = extract<39:32>(v7301)
  t626 = extract<31:24>(v7301)
  t627 = extract<23:16>(v7301)
  t628 = extract<15:8>(v7301)
  t629 = extract<63:56>(v7346)
  t630 = extract<55:48>(v7346)
  t631 = extract<47:40>(v7346)
  t632 = extract<39:32>(v7346)
  t633 = extract<31:24>(v7346)
  t634 = extract<23:16>(v7346)
  t635 = extract<15:8>(v7346)
  t636 = extract<63:56>(v7508)
  t637 = extract<55:48>(v7508)
  t638 = extract<47:40>(v7508)
  t639 = extract<39:32>(v7508)
  t640 = extract<31:24>(v7508)
  t641 = extract<23:16>(v7508)
  t642 = extract<15:8>(v7508)
  t643 = extract<63:56>(v7543)
  t644 = extract<55:48>(v7543)
  t645 = extract<47:40>(v7543)
  t646 = extract<39:32>(v7543)
  t647 = extract<31:24>(v7543)
  t648 = extract<23:16>(v7543)
  t649 = extract<15:8>(v7543)
  t650 = extract<63:56>(v7576)
  t651 = extract<55:48>(v7576)
  t652 = extract<47:40>(v7576)
  t653 = extract<39:32>(v7576)
  t654 = extract<31:24>(v7576)
  t655 = extract<23:16>(v7576)
  t656 = extract<15:8>(v7576)
  t657 = extract<63:56>(v7595)
  t658 = extract<55:48>(v7595)
  t659 = extract<47:40>(v7595)
  t660 = extract<39:32>(v7595)
  t661 = extract<31:24>(v7595)
  t662 = extract<23:16>(v7595)
  t663 = extract<15:8>(v7595)
  t664 = extract<63:56>(v7634)
  t665 = extract<55:48>(v7634)
  t666 = extract<47:40>(v7634)
  t667 = extract<39:32>(v7634)
  t668 = extract<31:24>(v7634)
  t669 = extract<23:16>(v7634)
  t670 = extract<15:8>(v7634)
  t671 = extract<63:56>(v7781)
  t672 = extract<55:48>(v7781)
  t673 = extract<47:40>(v7781)
  t674 = extract<39:32>(v7781)
  t675 = extract<31:24>(v7781)
  t676 = extract<23:16>(v7781)
  t677 = extract<15:8>(v7781)
  t678 = extract<63:56>(v7789)
  t679 = extract<55:48>(v7789)
  t680 = extract<47:40>(v7789)
  t681 = extract<39:32>(v7789)
  t682 = extract<31:24>(v7789)
  t683 = extract<23:16>(v7789)
  t684 = extract<15:8>(v7789)
  t685 = extract<63:56>(v7821)
  t686 = extract<55:48>(v7821)
  t687 = extract<47:40>(v7821)
  t688 = extract<39:32>(v7821)
  t689 = extract<31:24>(v7821)
  t690 = extract<23:16>(v7821)
  t691 = extract<15:8>(v7821)
  t692 = extract<63:56>(v7819)
  t693 = extract<55:48>(v7819)
  t694 = extract<47:40>(v7819)
  t695 = extract<39:32>(v7819)
  t696 = extract<31:24>(v7819)
  t697 = extract<23:16>(v7819)
  t698 = extract<15:8>(v7819)
  t699 = extract<63:56>(v7775)
  t700 = extract<55:48>(v7775)
  t701 = extract<47:40>(v7775)
  t702 = extract<39:32>(v7775)
  t703 = extract<31:24>(v7775)
  t704 = extract<23:16>(v7775)
  t705 = extract<15:8>(v7775)
  t706 = extract<7:0>(v8001)
  t707 = (0x2 * extract<7:0>(v8001))
  t708 = (0x3 * extract<7:0>(v8001))
  t709 = (0x4 * extract<7:0>(v8001))
  t710 = (0x5 * extract<7:0>(v8001))
  t711 = (0x6 * extract<7:0>(v8001))
  t712 = (0x7 * extract<7:0>(v8001))
  t713 = (0x8 * extract<7:0>(v8001))
  t714 = (0x9 * extract<7:0>(v8001))
  t715 = (0xa * extract<7:0>(v8001))
  t716 = (0xb * extract<7:0>(v8001))
  t717 = (0xc * extract<7:0>(v8001))
  t718 = (0xd * extract<7:0>(v8001))
  t719 = (0xe * extract<7:0>(v8001))
  t720 = (0xf * extract<7:0>(v8001))
  t721 = (0x10 * extract<7:0>(v8001))
  t722 = (0x11 * extract<7:0>(v8001))
  t723 = (0x12 * extract<7:0>(v8001))
  t724 = (0x13 * extract<7:0>(v8001))
  t725 = (0x14 * extract<7:0>(v8001))
  t726 = (0x15 * extract<7:0>(v8001))
  t727 = (0x16 * extract<7:0>(v8001))
  t728 = (0x17 * extract<7:0>(v8001))
  t729 = (0x18 * extract<7:0>(v8001))
  t730 = (0x19 * extract<7:0>(v8001))
  t731 = (0x1a * extract<7:0>(v8001))
  t732 = (0x1b * extract<7:0>(v8001))
  t733 = (0x1c * extract<7:0>(v8001))
  t734 = (0x1d * extract<7:0>(v8001))
  t735 = (0x1e * extract<7:0>(v8001))
  t736 = (0x1f * extract<7:0>(v8001))
  t737 = (0x20 * extract<7:0>(v8001))
  t738 = (0x21 * extract<7:0>(v8001))
  t739 = (0x22 * extract<7:0>(v8001))
  t740 = (0x23 * extract<7:0>(v8001))
  t741 = (0x24 * extract<7:0>(v8001))
  t742 = (0x25 * extract<7:0>(v8001))
  t743 = (0x26 * extract<7:0>(v8001))
  t744 = (0x27 * extract<7:0>(v8001))
  t745 = (0x28 * extract<7:0>(v8001))
  t746 = (0x29 * extract<7:0>(v8001))
  t747 = (0x2a * extract<7:0>(v8001))
  t748 = (0x2b * extract<7:0>(v8001))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140079345: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140caa31f: mov rbp, rsp
    rbp = v2770;

    // 0x140caa329: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140caa338: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140caa340: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140caa39a: or r11, rcx
    r11 = v2835;

    // 0x140caa39d: mov rdi, r11
    rdi = v2908;

    // 0x140caa3ae: mov rax, r11
    rax = v2930;

    // 0x140caa3c1: imul rcx, rdi
    rcx = v2950;

    // 0x140caa3d9: mov r15, r12
    r15 = v2673;

    // 0x140caa3e8: mov r12, rcx
    r12 = v3019;

    // 0x140caa3f5: mov rdi, r13
    rdi = v2805;

    // 0x140caa3f8: xor rdi, rdx
    rdi = v3023;

    // 0x140caa3ff: mov rcx, rdi
    rcx = v3034;

    // 0x140caa406: mov rax, rdi
    rax = v3034;

    // 0x140caa41a: mov rbx, r13
    rbx = v2805;

    // 0x140caa41d: xor rbx, r9
    rbx = v3063;

    // 0x140caa424: mov rcx, rbx
    rcx = v3074;

    // 0x140caa42b: mov r14, rbx
    r14 = v3074;

    // 0x140caa45d: mov r9, r13
    r9 = v2805;

    // 0x140caa460: xor r9, rdi
    r9 = v3142;

    // 0x140caa467: mov rcx, r9
    rcx = v3153;

    // 0x140caa46e: mov rbx, r9
    rbx = v3153;

    // 0x140caa499: mov rbx, r13
    rbx = v2805;

    // 0x140caa49c: xor rbx, rdi
    rbx = v3209;

    // 0x140caa4a3: mov rcx, rbx
    rcx = v3220;

    // 0x140caa4aa: mov r14, rbx
    r14 = v3220;

    // 0x140caa4de: mov rbx, r13
    rbx = v2805;

    // 0x140caa4e1: xor rbx, r9
    rbx = v3292;

    // 0x140caa4e8: mov rcx, rbx
    rcx = v3303;

    // 0x140caa4ef: mov r14, rbx
    r14 = v3303;

    // 0x140caa522: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x140caa533: mov rax, rcx
    rax = v3382;

    // 0x140caa536: mov rdx, rcx
    rdx = v3382;

    // 0x140caa539: xor rax, rbx
    rax = t1;

    // 0x140caa53c: imul rax, rbx
    rax = t2;

    // 0x140caa540: mov rcx, rax
    rcx = v3397;

    // 0x140caa543: shr rcx, 0x3c
    rcx = t3;

    // 0x140caa547: mov r9, rax
    r9 = v3397;

    // 0x140caa54a: shr r9, 0x20
    r9 = t4;

    // 0x140caa54e: shr r9, cl
    r9 = t5;

    // 0x140caa551: xor r9, rax
    r9 = t6;

    // 0x140caa55e: mov r15, rdx
    r15 = v3388;

    // 0x140caa561: xor r15, r14
    r15 = t7;

    // 0x140caa564: imul r15, r14
    r15 = t8;

    // 0x140caa568: mov rcx, r15
    rcx = v3444;

    // 0x140caa56b: shr rcx, 0x3c
    rcx = t9;

    // 0x140caa56f: mov rax, r15
    rax = v3444;

    // 0x140caa572: shr rax, 0x20
    rax = t10;

    // 0x140caa576: shr rax, cl
    rax = t11;

    // 0x140caa579: imul r9, rbx
    r9 = t12;

    // 0x140caa57d: xor rax, r15
    rax = t13;

    // 0x140caa580: imul rax, r14
    rax = t14;

    // 0x140caa584: xor r9, rax
    r9 = t15;

    // 0x140caa591: mov r14, rdx
    r14 = v3388;

    // 0x140caa594: mov rdi, rdx
    rdi = v3388;

    // 0x140caa597: xor r14, rbx
    r14 = t16;

    // 0x140caa59a: imul r14, rbx
    r14 = t17;

    // 0x140caa59e: mov rcx, r14
    rcx = v3508;

    // 0x140caa5a1: shr rcx, 0x3c
    rcx = t18;

    // 0x140caa5a5: mov r15, r14
    r15 = v3508;

    // 0x140caa5a8: shr r15, 0x20
    r15 = t19;

    // 0x140caa5ac: shr r15, cl
    r15 = t20;

    // 0x140caa5b9: xor rdx, r9
    rdx = t21;

    // 0x140caa5c3: xor r15, r14
    r15 = t22;

    // 0x140caa5c6: imul r15, rbx
    r15 = t23;

    // 0x140caa5ca: xor r15, rax
    r15 = t24;

    // 0x140caa5d7: xor rcx, r15
    rcx = t25;

    // 0x140caa5da: mov r15, rcx
    r15 = v3577;

    // 0x140caa5ee: mov rbx, rdi
    rbx = v3499;

    // 0x140caa5f5: xor rbx, r9
    rbx = t26;

    // 0x140caa5f8: imul rbx, r9
    rbx = t27;

    // 0x140caa5fc: mov rcx, rbx
    rcx = v3619;

    // 0x140caa5ff: shr rcx, 0x3c
    rcx = t28;

    // 0x140caa603: mov r14, rbx
    r14 = v3619;

    // 0x140caa606: shr r14, 0x20
    r14 = t29;

    // 0x140caa60a: shr r14, cl
    r14 = t30;

    // 0x140caa60d: xor r14, rbx
    r14 = t31;

    // 0x140caa610: imul r14, r9
    r14 = t32;

    // 0x140caa614: xor r14, rax
    r14 = t33;

    // 0x140caa621: xor rcx, r14
    rcx = t34;

    // 0x140caa624: mov rbx, rcx
    rbx = v3668;

    // 0x140caa646: sub r9, r10
    r9 = v3712;

    // 0x140caa650: imul r9, rcx
    r9 = v3714;

    // 0x140caa654: mov rcx, r15
    rcx = v3584;

    // 0x140caa657: or rcx, rdx
    rcx = t35;

    // 0x140caa65c: or rcx, rbx
    rcx = t36;

    // 0x140caa65f: sete sil
    rsi = t37;

    // 0x140caa66d: mov r14, rdi
    r14 = v3499;

    // 0x140caa670: xor r14, rbx
    r14 = t38;

    // 0x140caa673: imul r14, rbx
    r14 = t39;

    // 0x140caa677: mov rcx, r14
    rcx = v3775;

    // 0x140caa67a: shr rcx, 0x3c
    rcx = t40;

    // 0x140caa67e: mov r15, r14
    r15 = v3775;

    // 0x140caa681: shr r15, 0x20
    r15 = t41;

    // 0x140caa685: shr r15, cl
    r15 = t42;

    // 0x140caa688: xor r15, r14
    r15 = t43;

    // 0x140caa68b: imul r15, rbx
    r15 = t44;

    // 0x140caa68f: xor r15, rax
    r15 = t45;

    // 0x140caa692: add r9, r10
    r9 = v3735;

    // 0x140caa695: sub r15, r9
    r15 = t46;

    // 0x140caa6a2: add r14, r15
    r14 = t47;

    // 0x140caa6a5: and esi, r12d
    rsi = t48;

    // 0x140caa6ac: imul r14, rsi
    r14 = t49;

    // 0x140caa6b0: add r14, r9
    r14 = t50;

    // 0x140caa6bd: mov rbx, r13
    rbx = v2805;

    // 0x140caa6c0: xor rbx, r9
    rbx = v3879;

    // 0x140caa6c7: mov rcx, rbx
    rcx = v3890;

    // 0x140caa6ce: mov rdx, rbx
    rdx = v3890;

    // 0x140caa6e2: mov rsi, r13
    rsi = v2805;

    // 0x140caa6e5: xor r13, r15
    r13 = v3919;

    // 0x140caa6ec: mov rcx, r13
    rcx = v3930;

    // 0x140caa6f3: mov rax, r13
    rax = v3930;

    // 0x140caa725: mov rbx, rsi
    rbx = v3921;

    // 0x140caa728: xor rbx, rdx
    rbx = v3997;

    // 0x140caa72f: mov rcx, rbx
    rcx = v4008;

    // 0x140caa736: mov r15, rbx
    r15 = v4008;

    // 0x140caa75a: mov r12, qword ptr [rbp - 0x20]
    r12 = v2865;

    // 0x140caa76b: sub rdi, r14
    rdi = t51;

    // 0x140caa778: imul rdi, rdx
    rdi = v4077;

    // 0x140caa77c: mov r10, rdi
    r10 = v4098;

    // 0x140caa78f: mov rbx, rsi
    rbx = v3921;

    // 0x140caa792: mov rdi, rsi
    rdi = v3921;

    // 0x140caa799: xor rbx, r9
    rbx = v4113;

    // 0x140caa7a0: mov rcx, rbx
    rcx = v4137;

    // 0x140caa7a7: mov r13, rbx
    r13 = v4137;

    // 0x140caa7d9: mov r13, rsi
    r13 = v4207;

    // 0x140caa7ea: mov r9, rdi
    r9 = v4117;

    // 0x140caa7ed: xor r9, rdx
    r9 = v4227;

    // 0x140caa7f4: mov rcx, r9
    rcx = v4238;

    // 0x140caa7fb: mov rbx, r9
    rbx = v4238;

    // 0x140caa80f: sub rbx, r14
    rbx = t52;

    // 0x140caa812: mov rdx, r10
    rdx = v4102;

    // 0x140caa819: sub rbx, r10
    rbx = t53;

    // 0x140caa826: add r15, rbx
    r15 = t54;

    // 0x140caa846: imul rax, qword ptr [rbp - 0x30]
    rax = v4343;

    // 0x140caa84b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2792;

    // 0x140caa869: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2673;

    // 0x140caa86d: mov rsi, qword ptr [rdi + 0xa8]
    rsi = v2315;

    // 0x140caa874: mov rcx, rsi
    rcx = v4395;

    // 0x140caa8a8: imul r10, r12
    r10 = v4430;

    // 0x140caa8ca: lea r13, [rdx + r15]
    r13 = v4293;

    // 0x140caa8ce: add r13, r14
    r13 = t55;

    // 0x140caa8d1: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x140caa8d4: add rax, r13
    rax = t56;

    // 0x140caa8db: mov r10, qword ptr [rbp - 0x28]
    r10 = v2835;

    // 0x140caa8df: imul rcx, r10
    rcx = v4488;

    // 0x140caa925: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3021;

    // 0x140caa929: imul r11, rdx
    r11 = v4590;

    // 0x140caa94d: imul rcx, r12
    rcx = v4631;

    // 0x140caa977: imul rbx, r10
    rbx = v4670;

    // 0x140caa9a8: imul rax, rdx
    rax = v4734;

    // 0x140caa9cc: imul rbx, r12
    rbx = v4773;

    // 0x140caaa03: imul rsi, r10
    rsi = v4812;

    // 0x140caaa11: mov rdi, qword ptr [rdi + 0x158]
    rdi = v2059;

    // 0x140caaa22: mov r12, rdi
    r12 = v4869;

    // 0x140caaa25: xor r12, rbx
    r12 = t57;

    // 0x140caaa28: imul r12, rbx
    r12 = t58;

    // 0x140caaa2c: mov rcx, r12
    rcx = v4882;

    // 0x140caaa2f: shr rcx, 0x3c
    rcx = t59;

    // 0x140caaa33: mov rdx, r12
    rdx = v4882;

    // 0x140caaa36: shr rdx, 0x20
    rdx = t60;

    // 0x140caaa3a: shr rdx, cl
    rdx = t61;

    // 0x140caaa47: sub rsi, r13
    rsi = t62;

    // 0x140caaa4a: xor rdx, r12
    rdx = t63;

    // 0x140caaa4d: imul rdx, rbx
    rdx = t64;

    // 0x140caaa5b: mov r13, rdi
    r13 = v4869;

    // 0x140caaa5e: xor r13, rbx
    r13 = t65;

    // 0x140caaa61: imul r13, rbx
    r13 = t66;

    // 0x140caaa65: mov rcx, r13
    rcx = v4943;

    // 0x140caaa68: shr rcx, 0x3c
    rcx = t67;

    // 0x140caaa6c: mov r12, r13
    r12 = v4943;

    // 0x140caaa6f: shr r12, 0x20
    r12 = t68;

    // 0x140caaa73: shr r12, cl
    r12 = t69;

    // 0x140caaa76: xor r12, r13
    r12 = t70;

    // 0x140caaa79: imul r12, rbx
    r12 = t71;

    // 0x140caaa7d: xor rdx, r12
    rdx = t72;

    // 0x140caaa8a: mov rax, rdi
    rax = v4869;

    // 0x140caaa8d: xor rax, rbx
    rax = t73;

    // 0x140caaa90: imul rax, rbx
    rax = t74;

    // 0x140caaa94: mov rcx, rax
    rcx = v5001;

    // 0x140caaa97: shr rcx, 0x3c
    rcx = t75;

    // 0x140caaa9b: mov r13, rax
    r13 = v5001;

    // 0x140caaa9e: shr r13, 0x20
    r13 = t76;

    // 0x140caaaa2: shr r13, cl
    r13 = t77;

    // 0x140caaaaf: xor rcx, rdx
    rcx = t78;

    // 0x140caaab2: xor r13, rax
    r13 = t79;

    // 0x140caaab5: imul r13, rbx
    r13 = t80;

    // 0x140caaab9: xor r13, r12
    r13 = t81;

    // 0x140caaac6: xor rax, r13
    rax = t82;

    // 0x140caaae6: imul rsi, rdx
    rsi = v4913;

    // 0x140caaaea: or rax, rcx
    rax = t83;

    // 0x140caaaed: sete al
    rax = t84;

    // 0x140caaaf0: and al, r10b
    rax = t85;

    // 0x140caab01: mov r8, rdi
    r8 = v4869;

    // 0x140caab04: xor r8, rdx
    r8 = t86;

    // 0x140caab07: imul r8, rdx
    r8 = t87;

    // 0x140caab0b: mov rcx, r8
    rcx = v5154;

    // 0x140caab0e: shr rcx, 0x3c
    rcx = t88;

    // 0x140caab12: mov rbx, r8
    rbx = v5154;

    // 0x140caab15: shr rbx, 0x20
    rbx = t89;

    // 0x140caab19: shr rbx, cl
    rbx = t90;

    // 0x140caab1c: xor rbx, r8
    rbx = t91;

    // 0x140caab1f: imul rbx, rdx
    rbx = t92;

    // 0x140caab23: xor rbx, r12
    rbx = t93;

    // 0x140caab38: sete cl
    rcx = t94;

    // 0x140caab3b: movzx eax, al
    rax = t95;

    // 0x140caab3e: and ecx, eax
    rcx = t96;

    // 0x140caab40: mov r10, rcx
    r10 = v5220;

    // 0x140caab51: xor rdi, rax
    rdi = t97;

    // 0x140caab54: imul rdi, rax
    rdi = t98;

    // 0x140caab58: mov rcx, rdi
    rcx = v5249;

    // 0x140caab5b: shr rcx, 0x3c
    rcx = t99;

    // 0x140caab5f: mov r8, rdi
    r8 = v5249;

    // 0x140caab62: shr r8, 0x20
    r8 = t100;

    // 0x140caab66: shr r8, cl
    r8 = t101;

    // 0x140caab69: xor r8, rdi
    r8 = t102;

    // 0x140caab6c: imul r8, rax
    r8 = t103;

    // 0x140caab70: xor r8, r12
    r8 = t104;

    // 0x140caab73: sub r8, r14
    r8 = t105;

    // 0x140caab76: sub r8, qword ptr [rbp - 0x48]
    r8 = t106;

    // 0x140caab7a: sub r8, r15
    r8 = v5304;

    // 0x140caab7d: sub r8, rsi
    r8 = t107;

    // 0x140caab8a: add rax, r8
    rax = t108;

    // 0x140caab8d: add rsi, qword ptr [rbp - 0x18]
    rsi = t109;

    // 0x140caab9b: add rcx, rsi
    rcx = t110;

    // 0x140caab9e: imul rax, r10
    rax = t111;

    // 0x140caaba2: add rcx, rax
    rcx = t112;

    // 0x140caabaf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3499;

    // 0x140caabb3: mov r10d, edi
    r10 = t113;

    // 0x140caabb6: and r10d, r9d
    r10 = t114;

    // 0x140caabb9: mov eax, edi
    rax = t115;

    // 0x140caabbb: and eax, 0x12c9353
    rax = t116;

    // 0x140caabc0: add eax, eax
    rax = t117;

    // 0x140caabc2: lea edx, [rdi + 0x32c9353]
    rdx = t118;

    // 0x140caabc8: and edx, r9d
    rdx = t119;

    // 0x140caabcb: neg eax
    rax = t120;

    // 0x140caabcd: lea ecx, [rdi + rax]
    rcx = t121;

    // 0x140caabd0: add ecx, 0x32c9353
    rcx = t122;

    // 0x140caabd6: and ecx, r9d
    rcx = t123;

    // 0x140caabd9: mov rsi, rdi
    rsi = v5381;

    // 0x140caabdc: shr rsi, 0x1a
    rsi = t124;

    // 0x140caabe0: mov r8d, esi
    r8 = t125;

    // 0x140caabe3: and r8d, r9d
    r8 = t126;

    // 0x140caabe6: mov rax, rdi
    rax = v5381;

    // 0x140caabe9: shr rax, 0x19
    rax = t127;

    // 0x140caabed: and eax, 0x40fdbd
    rax = t128;

    // 0x140caabf6: seta bl
    rbx = t129;

    // 0x140caabfc: adc esi, 0x2207ede
    rsi = t130;

    // 0x140caac02: mov edx, esi
    rdx = t130;

    // 0x140caac04: sub edx, eax
    rdx = t131;

    // 0x140caac06: sub edx, ebx
    rdx = t132;

    // 0x140caac08: mov r14d, edx
    r14 = t132;

    // 0x140caac0b: shl rdx, 0x1a
    rdx = t133;

    // 0x140caac0f: or rcx, rdx
    rcx = t134;

    // 0x140caac12: and r14d, r9d
    r14 = t135;

    // 0x140caac15: and esi, r9d
    rsi = t136;

    // 0x140caac18: mov r10, rdi
    r10 = v5381;

    // 0x140caac1b: shr r10, 0x34
    r10 = t137;

    // 0x140caac1f: mov rdx, rdi
    rdx = v5381;

    // 0x140caac22: shr rdx, 0x33
    rdx = t138;

    // 0x140caac26: and edx, 0x29d
    rdx = t139;

    // 0x140caac2f: add eax, ebx
    rax = t140;

    // 0x140caac31: sete r9b
    r9 = t141;

    // 0x140caac35: and r9d, ebx
    r9 = t142;

    // 0x140caac3d: seta al
    rax = t143;

    // 0x140caac40: or eax, r9d
    rax = t144;

    // 0x140caac43: add eax, edx
    rax = t145;

    // 0x140caac48: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2673;

    // 0x140caac4c: mov r9, qword ptr [rdx + 8]
    r9 = v2048;

    // 0x140caac50: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x140caac5b: mov rsi, qword ptr [rdx + 0x50]
    rsi = v2054;

    // 0x140caac66: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x140caac74: mov rsi, qword ptr [rdx + 0x100]
    rsi = v2055;

    // 0x140caac7f: mov rsi, qword ptr [rdx + 0x120]
    rsi = v2057;

    // 0x140caac8d: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x140caac98: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x140caacb0: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2970;

    // 0x140caacbf: adc r10w, 0
    r10 = t146;

    // 0x140caacc4: sub r10d, eax
    r10 = t147;

    // 0x140caacd1: and r15, rcx
    r15 = t148;

    // 0x140caacd4: add r10d, 0x94e
    r10 = t149;

    // 0x140caacdb: shl r10, 0x34
    r10 = t150;

    // 0x140caacdf: or r15, r10
    r15 = t151;

    // 0x140caacec: and rdx, rdi
    rdx = t152;

    // 0x140caacef: add rdx, rdx
    rdx = t153;

    // 0x140caacfc: lea rax, [rdi + r10]
    rax = t154;

    // 0x140caad00: mov rcx, rax
    rcx = v5851;

    // 0x140caad03: sub rcx, rdx
    rcx = t155;

    // 0x140caad06: mov r12, rdi
    r12 = v5381;

    // 0x140caad09: shr r12, 0x23
    r12 = t156;

    // 0x140caad0d: shr rdi, 0x22
    rdi = t157;

    // 0x140caad11: and edi, 0x164a7797
    rdi = t158;

    // 0x140caad17: sub r12d, edi
    r12 = t159;

    // 0x140caad1a: sub r9, r15
    r9 = t160;

    // 0x140caad1d: mov rsi, r9
    rsi = v5896;

    // 0x140caad28: add r15, rsi
    r15 = v5825;

    // 0x140caad2b: mov r14, qword ptr [rbp - 0x50]
    r14 = v3849;

    // 0x140caad2f: or r14, qword ptr [rbp - 0x58]
    r14 = t161;

    // 0x140caad3d: mov rdx, rcx
    rdx = v5855;

    // 0x140caad40: and rdx, r8
    rdx = t162;

    // 0x140caad43: mov r13, rdx
    r13 = v5931;

    // 0x140caad46: and rax, r8
    rax = t163;

    // 0x140caad4c: adc r12d, 0
    r12 = t164;

    // 0x140caad50: dec rcx
    rcx = t165;

    // 0x140caad53: and rcx, r8
    rcx = t166;

    // 0x140caad5b: setne dl
    rdx = t167;

    // 0x140caad61: sbb r12d, 0
    r12 = t168;

    // 0x140caad6f: mov r10, qword ptr [rbp - 0x68]
    r10 = v4365;

    // 0x140caad7b: lea eax, [r12 + 0x1b253bcb]
    rax = t169;

    // 0x140caad8a: add r12d, edx
    r12 = t170;

    // 0x140caad8d: or eax, 0x1ff
    rax = t171;

    // 0x140caad92: mov rdx, r13
    rdx = v5938;

    // 0x140caad9f: sbb r12d, eax
    r12 = t172;

    // 0x140caada2: mov rax, qword ptr [rbp - 0xc8]
    rax = v4459;

    // 0x140caada9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4533;

    // 0x140caadb4: add r12d, 0x1b253dca
    r12 = t173;

    // 0x140caadbb: shl r12, 0x23
    r12 = t174;

    // 0x140caadbf: or r12, rdx
    r12 = t175;

    // 0x140caadc2: mov rax, r12
    rax = v6112;

    // 0x140caadc5: sub rax, r15
    rax = t176;

    // 0x140caadc8: imul rax, r14
    rax = t177;

    // 0x140caadd0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2807;

    // 0x140caaddd: mov rdx, rbx
    rdx = v5770;

    // 0x140caade3: add rsi, rax
    rsi = v6129;

    // 0x140caade6: sub r9, rsi
    r9 = t178;

    // 0x140caade9: sub rdx, r15
    rdx = t179;

    // 0x140caadec: mov rsi, r13
    rsi = v6094;

    // 0x140caadef: sub rsi, r15
    rsi = t179;

    // 0x140caadf2: lea rcx, [r15 + rax]
    rcx = t180;

    // 0x140caadf6: sub rdx, rax
    rdx = t181;

    // 0x140caadf9: sub rsi, rax
    rsi = t182;

    // 0x140caadfc: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4085;

    // 0x140caae03: imul rdx, rdi
    rdx = v6206;

    // 0x140caae07: add rcx, rdx
    rcx = t183;

    // 0x140caae0a: sub r9, rdx
    r9 = t184;

    // 0x140caae0d: sub rsi, rdx
    rsi = t185;

    // 0x140caae10: mov r15, qword ptr [rbp - 0x78]
    r15 = v4207;

    // 0x140caae18: add rcx, r9
    rcx = v6228;

    // 0x140caae1b: sub rsi, r9
    rsi = v6244;

    // 0x140caae1e: mov rax, qword ptr [rbp - 0x28]
    rax = v5220;

    // 0x140caae22: or rax, qword ptr [rbp - 0x10]
    rax = t186;

    // 0x140caae2a: imul rsi, rax
    rsi = t187;

    // 0x140caae2e: add rsi, rcx
    rsi = t188;

    // 0x140caae31: mov r10, qword ptr [rbp - 0x80]
    r10 = v3921;

    // 0x140caae35: mov rcx, r10
    rcx = v6306;

    // 0x140caae46: mov rax, rcx
    rax = v6310;

    // 0x140caae4c: mov r9, rax
    r9 = v6321;

    // 0x140caae56: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5714;

    // 0x140caae5a: mov rax, qword ptr [rbp - 0xb0]
    rax = v5675;

    // 0x140caae61: sub rcx, rax
    rcx = t189;

    // 0x140caae64: imul rcx, r14
    rcx = t190;

    // 0x140caae68: add rax, rcx
    rax = t191;

    // 0x140caae6b: sub r13, rax
    r13 = t192;

    // 0x140caae6e: mov r14, rax
    r14 = v6348;

    // 0x140caae71: imul r13, rdi
    r13 = v6356;

    // 0x140caae75: add rcx, r13
    rcx = t193;

    // 0x140caae78: neg rcx
    rcx = t194;

    // 0x140caae8c: mov rax, r8
    rax = v6390;

    // 0x140caae92: add rax, r9
    rax = v6326;

    // 0x140caaea1: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4850;

    // 0x140caaebb: add rdi, rax
    rdi = v6446;

    // 0x140caaebe: add r9, r9
    r9 = v6439;

    // 0x140caaec1: mov r10, rdi
    r10 = v6448;

    // 0x140caaec4: sub rdi, r9
    rdi = v6448;

    // 0x140caaeca: mov r9, rax
    r9 = v6406;

    // 0x140caaede: mov r11, rax
    r11 = v6406;

    // 0x140caaf15: add r13, r14
    r13 = t195;

    // 0x140caaf18: mov rax, r9
    rax = v6599;

    // 0x140caaf1b: sub rax, r13
    rax = t196;

    // 0x140caaf1e: sub rax, rcx
    rax = v6616;

    // 0x140caaf21: add r13, rcx
    r13 = v6606;

    // 0x140caaf24: mov r8, qword ptr [rbp - 0x38]
    r8 = v6276;

    // 0x140caaf28: imul rax, r8
    rax = t197;

    // 0x140caaf2c: add r13, rax
    r13 = t198;

    // 0x140caaf2f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3668;

    // 0x140caaf36: or rdx, qword ptr [rbp - 0x110]
    rdx = t199;

    // 0x140caaf4b: or rdx, qword ptr [rbp - 0x118]
    rdx = t200;

    // 0x140caaf52: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5360;

    // 0x140caaf56: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2673;

    // 0x140caaf65: setne dl
    rdx = t201;

    // 0x140caaf68: or dl, bl
    rdx = t201;

    // 0x140caaf6a: and dl, cl
    rdx = t202;

    // 0x140caaf6c: or rax, qword ptr [rbp - 0x70]
    rax = v2895;

    // 0x140caaf8c: add rcx, r15
    rcx = v6756;

    // 0x140caaf8f: imul rcx, qword ptr [rbp - 0x58]
    rcx = v6758;

    // 0x140caafa8: imul r11, qword ptr [rbp - 0x50]
    r11 = t203;

    // 0x140caafb1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5099;

    // 0x140caafb5: mov r10, qword ptr [rbp - 0x78]
    r10 = v4207;

    // 0x140caafb9: or rcx, r10
    rcx = v6814;

    // 0x140caafbc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5220;

    // 0x140caafc0: or rax, rsi
    rax = v6825;

    // 0x140caafc3: or rax, rcx
    rax = t204;

    // 0x140caafc6: sub r15, r11
    r15 = t205;

    // 0x140caafd3: add rbx, r15
    rbx = t206;

    // 0x140caafd6: mov r11, qword ptr [rbp - 0x88]
    r11 = v4085;

    // 0x140caafdd: imul rbx, r11
    rbx = v6851;

    // 0x140caafe5: sub r15, rbx
    r15 = t207;

    // 0x140caaff2: add rbx, r15
    rbx = t208;

    // 0x140caaff5: imul rbx, rcx
    rbx = v6886;

    // 0x140cab000: movzx r13d, dl
    r13 = t209;

    // 0x140cab004: or r13, rsi
    r13 = t210;

    // 0x140cab007: or r13, rcx
    r13 = t211;

    // 0x140cab00a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5688;

    // 0x140cab011: sub rcx, r12
    rcx = t212;

    // 0x140cab014: imul rcx, r13
    rcx = t213;

    // 0x140cab018: add rcx, r12
    rcx = t214;

    // 0x140cab029: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5770;

    // 0x140cab047: or rcx, rdx
    rcx = v7018;

    // 0x140cab04a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5701;

    // 0x140cab051: sub rdx, rcx
    rdx = v7032;

    // 0x140cab054: imul rax, rdx
    rax = t215;

    // 0x140cab058: add rax, rcx
    rax = v7042;

    // 0x140cab062: mov rax, qword ptr [rbp - 0x80]
    rax = v3921;

    // 0x140cab066: sub r9, rax
    r9 = v6599;

    // 0x140cab069: imul r9, r8
    r9 = t216;

    // 0x140cab06d: add r9, rax
    r9 = v7075;

    // 0x140cab081: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2807;

    // 0x140cab08b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5714;

    // 0x140cab08f: sub rax, rdx
    rax = t217;

    // 0x140cab09c: add rcx, rax
    rcx = t218;

    // 0x140cab09f: imul rcx, qword ptr [rbp - 0x40]
    rcx = t219;

    // 0x140cab0b1: sub rax, rdx
    rax = t220;

    // 0x140cab0b4: sub rax, rcx
    rax = t221;

    // 0x140cab0c1: add r8, rax
    r8 = t222;

    // 0x140cab0c4: imul r8, r11
    r8 = v7160;

    // 0x140cab0c8: add r8, rcx
    r8 = t223;

    // 0x140cab0dc: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6030;

    // 0x140cab0e3: shl r14, 0x23
    r14 = t224;

    // 0x140cab0e7: add r14, qword ptr [rbp - 0xd8]
    r14 = t225;

    // 0x140cab0ee: mov rbx, r10
    rbx = v6816;

    // 0x140cab0f1: or rbx, r11
    rbx = v6859;

    // 0x140cab0f4: mov rax, qword ptr [rbp - 0x98]
    rax = v5727;

    // 0x140cab0fb: imul rbx, rax
    rbx = v7216;

    // 0x140cab109: mov rcx, rdi
    rcx = v7100;

    // 0x140cab119: imul rdx, rbx
    rdx = t226;

    // 0x140cab11d: mov rdi, rsi
    rdi = v7182;

    // 0x140cab120: sub rdi, rax
    rdi = t227;

    // 0x140cab123: add rdi, r11
    rdi = t228;

    // 0x140cab12c: shr r14, cl
    r14 = t229;

    // 0x140cab12f: add rdi, rdx
    rdi = t230;

    // 0x140cab132: mov rax, qword ptr [rbp - 0x30]
    rax = v4869;

    // 0x140cab136: sub rax, r14
    rax = t231;

    // 0x140cab139: imul rax, r13
    rax = t232;

    // 0x140cab13d: add rax, r14
    rax = t233;

    // 0x140cab144: mov r12, qword ptr [rbp - 0x20]
    r12 = v5740;

    // 0x140cab148: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5753;

    // 0x140cab14f: sub r10, r12
    r10 = t234;

    // 0x140cab15c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3364;

    // 0x140cab16b: mov r9, r12
    r9 = v7320;

    // 0x140cab16e: add r12, rcx
    r12 = v7320;

    // 0x140cab175: sub r14, r12
    r14 = t235;

    // 0x140cab178: imul r14, qword ptr [rbp - 0x40]
    r14 = t236;

    // 0x140cab17d: mov rax, qword ptr [rbp - 0x68]
    rax = v6016;

    // 0x140cab181: sub rax, r12
    rax = t237;

    // 0x140cab184: sub rax, r14
    rax = t238;

    // 0x140cab187: imul rax, qword ptr [rbp - 0x88]
    rax = v7387;

    // 0x140cab18f: add rcx, r14
    rcx = v7373;

    // 0x140cab192: sub r10, rcx
    r10 = t239;

    // 0x140cab195: sub rsi, r12
    rsi = t240;

    // 0x140cab198: add rsi, r11
    rsi = t241;

    // 0x140cab19b: mov r12, qword ptr [rbp - 0x38]
    r12 = v6276;

    // 0x140cab19f: imul rdi, r12
    rdi = t242;

    // 0x140cab1a3: sub r10, rax
    r10 = t243;

    // 0x140cab1a6: mov r11, qword ptr [rbp - 0x78]
    r11 = v4207;

    // 0x140cab1ae: sub rsi, r14
    rsi = t244;

    // 0x140cab1b1: sub rsi, rax
    rsi = t245;

    // 0x140cab1b4: sub rsi, r10
    rsi = v7459;

    // 0x140cab1b7: imul rsi, r12
    rsi = t246;

    // 0x140cab1bb: or r12, r11
    r12 = v7431;

    // 0x140cab1be: mov r11, qword ptr [rbp - 0x18]
    r11 = v5714;

    // 0x140cab1c2: add r11, r8
    r11 = t247;

    // 0x140cab1c5: neg r8
    r8 = t248;

    // 0x140cab1c8: imul r8, r12
    r8 = t249;

    // 0x140cab1cc: add r8, r11
    r8 = t250;

    // 0x140cab1cf: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x140cab1e5: imul rcx, rbx
    rcx = t251;

    // 0x140cab1e9: add rcx, qword ptr [rbp - 0x98]
    rcx = t252;

    // 0x140cab1f0: add rdi, rcx
    rdi = t253;

    // 0x140cab1fe: sub r9, rcx
    r9 = v7344;

    // 0x140cab201: imul r9, r13
    r9 = t254;

    // 0x140cab205: add r9, rcx
    r9 = v7572;

    // 0x140cab210: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7301;

    // 0x140cab21c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7346;

    // 0x140cab220: add rcx, r14
    rcx = t255;

    // 0x140cab223: add rcx, rax
    rcx = t256;

    // 0x140cab226: add rcx, r10
    rcx = v7618;

    // 0x140cab229: add rsi, rcx
    rsi = t257;

    // 0x140cab234: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6894;

    // 0x140cab238: sub r15, rcx
    r15 = t258;

    // 0x140cab245: add rax, r15
    rax = t259;

    // 0x140cab248: imul rax, qword ptr [rbp - 0x28]
    rax = t260;

    // 0x140cab24d: add rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x140cab258: add rdx, qword ptr [rbp - 0x50]
    rdx = t261;

    // 0x140cab25c: add rdx, qword ptr [rbp - 0x10]
    rdx = t262;

    // 0x140cab260: add rdx, rcx
    rdx = t263;

    // 0x140cab263: add rdx, rax
    rdx = t264;

    // 0x140cab270: add rax, rdx
    rax = t265;

    // 0x140cab273: add rax, qword ptr [rbp - 0x48]
    rax = t266;

    // 0x140cab27e: pop rbp
    rbp = v2057;

    // 0x14043df07: mov rsp, r12
    rsp = v7516;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6298;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6646;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6948;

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
    r9 = v7046;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7079;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7508;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7543;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7576;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7595;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7634;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401df007: mov rsi, rdx
    rsi = v7825;

    // 0x1401df00a: mov rax, rcx
    rax = v7769;

    // 0x1401df00d: movabs rdx, 0x9b64fffc71006ba0
    rdx = 0x9b64fffc71006ba0;

    // 0x1401df017: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1401df021: mov r10, rcx
    r10 = v7769;

    // 0x1401df024: imul r10, r9
    r10 = t267;

    // 0x1401df028: mov rbx, r10
    rbx = v7913;

    // 0x1401df02b: shr rbx, 0x20
    rbx = t268;

    // 0x1401df02f: mov rcx, r10
    rcx = v7913;

    // 0x1401df032: shr rcx, 0x3c
    rcx = t269;

    // 0x1401df036: shr rbx, cl
    rbx = t270;

    // 0x1401df039: xor rbx, r10
    rbx = t271;

    // 0x1401df03c: imul rbx, r9
    rbx = t272;

    // 0x1401df040: xor rbx, rax
    rbx = t273;

    // 0x1401df046: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1401df059: imul rcx, rbx
    rcx = t274;

    // 0x1401df067: xor rdi, rax
    rdi = t275;

    // 0x1401df06a: xor rdi, rcx
    rdi = t276;

    // 0x1401df06d: imul rbx, rdx
    rbx = t277;

    // 0x1401df078: sub rax, rbx
    rax = t278;

    // 0x1401df07b: mov rcx, rdi
    rcx = v7988;

    // 0x1401df07e: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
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
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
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
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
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
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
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
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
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

    // 0x1403aef3c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140079356: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140079367: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140caa31e: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140caa331: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x140caa361: cmp r8, rax
    *(bytes<0>*)<sym> = 0x79f9717f775078;

    // 0x140caa367: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x140caa377: cmp r8, rax
    *(bytes<0>*)<sym> = 0x52ea92bdd09179d8;

    // 0x140caa37e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2865;

    // 0x140caa38f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x52ea92bdd09179d7;

    // 0x140caa396: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2895;

    // 0x140caa3a0: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2908;

    // 0x140caa3cb: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2970;

    // 0x140caa3dc: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140caa3e2: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb04aa452f38372ba;

    // 0x140caa50d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe81c7472b584c509;

    // 0x140caa51b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3364;

    // 0x140caa5bc: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t363;
    *(uint8_t*)0x7fff001fed26 = t364;
    *(uint8_t*)0x7fff001fed25 = t365;
    *(uint8_t*)0x7fff001fed24 = t366;
    *(uint8_t*)0x7fff001fed23 = t367;
    *(uint8_t*)0x7fff001fed22 = t368;
    *(uint8_t*)0x7fff001fed21 = t369;
    *(uint64_t*)0x7fff001fed20 = v3539;

    // 0x140caa5dd: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t370;
    *(uint8_t*)0x7fff001fed1e = t371;
    *(uint8_t*)0x7fff001fed1d = t372;
    *(uint8_t*)0x7fff001fed1c = t373;
    *(uint8_t*)0x7fff001fed1b = t374;
    *(uint8_t*)0x7fff001fed1a = t375;
    *(uint8_t*)0x7fff001fed19 = t376;
    *(uint64_t*)0x7fff001fed18 = v3577;

    // 0x140caa5f1: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t377;
    *(uint8_t*)0x7fff001fedfe = t378;
    *(uint8_t*)0x7fff001fedfd = t379;
    *(uint8_t*)0x7fff001fedfc = t380;
    *(uint8_t*)0x7fff001fedfb = t381;
    *(uint8_t*)0x7fff001fedfa = t382;
    *(uint8_t*)0x7fff001fedf9 = t383;
    *(uint64_t*)0x7fff001fedf8 = v3499;

    // 0x140caa627: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t384;
    *(uint8_t*)0x7fff001fed2e = t385;
    *(uint8_t*)0x7fff001fed2d = t386;
    *(uint8_t*)0x7fff001fed2c = t387;
    *(uint8_t*)0x7fff001fed2b = t388;
    *(uint8_t*)0x7fff001fed2a = t389;
    *(uint8_t*)0x7fff001fed29 = t390;
    *(uint64_t*)0x7fff001fed28 = v3668;

    // 0x140caa632: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3021;

    // 0x140caa64c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3722;

    // 0x140caa6a5: and esi, r12d
    *(bytes<0>*)<sym> = t391;

    // 0x140caa6a8: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t392;
    *(uint8_t*)0x7fff001fede6 = t393;
    *(uint8_t*)0x7fff001fede5 = t394;
    *(uint8_t*)0x7fff001fede4 = t395;
    *(uint8_t*)0x7fff001fede3 = t396;
    *(uint8_t*)0x7fff001fede2 = t397;
    *(uint8_t*)0x7fff001fede1 = t398;
    *(uint64_t*)0x7fff001fede0 = v3849;

    // 0x140caa771: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4085;

    // 0x140caa795: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3921;

    // 0x140caa7c8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdc2936bf627080c8;

    // 0x140caa7dc: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4207;

    // 0x140caa815: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t399;
    *(uint8_t*)0x7fff001fedee = t400;
    *(uint8_t*)0x7fff001feded = t401;
    *(uint8_t*)0x7fff001fedec = t402;
    *(uint8_t*)0x7fff001fedeb = t403;
    *(uint8_t*)0x7fff001fedea = t404;
    *(uint8_t*)0x7fff001fede9 = t405;
    *(uint64_t*)0x7fff001fede8 = v4102;

    // 0x140caa858: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4365;

    // 0x140caa877: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v4395;

    // 0x140caa8af: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xfa;
    *(uint8_t*)0x7fff001fed6e = 0x16;
    *(uint8_t*)0x7fff001fed6d = 0x41;
    *(uint8_t*)0x7fff001fed6c = 0x90;
    *(uint8_t*)0x7fff001fed6b = 0x91;
    *(uint8_t*)0x7fff001fed6a = 0x88;
    *(uint8_t*)0x7fff001fed69 = 0xb4;
    *(uint64_t*)0x7fff001fed68 = v4459;

    // 0x140caa8d7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t406;
    *(uint8_t*)0x7fff001fee1e = t407;
    *(uint8_t*)0x7fff001fee1d = t408;
    *(uint8_t*)0x7fff001fee1c = t409;
    *(uint8_t*)0x7fff001fee1b = t410;
    *(uint8_t*)0x7fff001fee1a = t411;
    *(uint8_t*)0x7fff001fee19 = t412;
    *(uint64_t*)0x7fff001fee18 = v4512;

    // 0x140caa8e3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5;
    *(uint8_t*)0x7fff001fed76 = 0xea;
    *(uint8_t*)0x7fff001fed75 = 0x3e;
    *(uint8_t*)0x7fff001fed74 = 0x6e;
    *(uint8_t*)0x7fff001fed73 = 0x6e;
    *(uint8_t*)0x7fff001fed72 = 0x97;
    *(uint8_t*)0x7fff001fed71 = 0x3b;
    *(uint64_t*)0x7fff001fed70 = v4533;

    // 0x140caa901: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb04aa452f38372b9;

    // 0x140caa904: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140caaa0a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x1d;
    *(uint8_t*)0x7fff001fed61 = 0xef;
    *(uint64_t*)0x7fff001fed60 = v4850;

    // 0x140caaac9: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xf6;
    *(uint8_t*)0x7fff001fed96 = 0x51;
    *(uint8_t*)0x7fff001fed95 = 0x75;
    *(uint8_t*)0x7fff001fed94 = 0xd1;
    *(uint8_t*)0x7fff001fed93 = 0xbe;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x9e;
    *(uint64_t*)0x7fff001fed90 = v2807;

    // 0x140caaad6: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x22;

    // 0x140caaae2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5099;

    // 0x140caaafd: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t413;
    *(uint8_t*)0x7fff001fee06 = t414;
    *(uint8_t*)0x7fff001fee05 = t415;
    *(uint8_t*)0x7fff001fee04 = t416;
    *(uint8_t*)0x7fff001fee03 = t417;
    *(uint8_t*)0x7fff001fee02 = t418;
    *(uint8_t*)0x7fff001fee01 = t419;
    *(uint64_t*)0x7fff001fee00 = v4869;

    // 0x140caab30: cmp rbx, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x140caab3b: movzx eax, al
    *(bytes<0>*)<sym> = t421;
    *(bytes<0>*)<sym> = t422;

    // 0x140caab3e: and ecx, eax
    *(bytes<0>*)<sym> = t423;

    // 0x140caab43: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t424;
    *(uint8_t*)0x7fff001fee0e = t425;
    *(uint8_t*)0x7fff001fee0d = t426;
    *(uint8_t*)0x7fff001fee0c = t427;
    *(uint8_t*)0x7fff001fee0b = t428;
    *(uint8_t*)0x7fff001fee0a = t429;
    *(uint8_t*)0x7fff001fee09 = t430;
    *(uint64_t*)0x7fff001fee08 = v5220;

    // 0x140caaba5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t431;
    *(uint8_t*)0x7fff001fedee = t432;
    *(uint8_t*)0x7fff001feded = t433;
    *(uint8_t*)0x7fff001fedec = t434;
    *(uint8_t*)0x7fff001fedeb = t435;
    *(uint8_t*)0x7fff001fedea = t436;
    *(uint8_t*)0x7fff001fede9 = t437;
    *(uint64_t*)0x7fff001fede8 = v5360;

    // 0x140caabb3: mov r10d, edi
    *(bytes<0>*)<sym> = t438;

    // 0x140caabb6: and r10d, r9d
    *(bytes<0>*)<sym> = t439;

    // 0x140caabb9: mov eax, edi
    *(bytes<0>*)<sym> = t438;

    // 0x140caabbb: and eax, 0x12c9353
    *(bytes<0>*)<sym> = t440;

    // 0x140caabc0: add eax, eax
    *(bytes<0>*)<sym> = t441;

    // 0x140caabc2: lea edx, [rdi + 0x32c9353]
    *(bytes<0>*)<sym> = t442;

    // 0x140caabc8: and edx, r9d
    *(bytes<0>*)<sym> = t443;

    // 0x140caabcb: neg eax
    *(bytes<0>*)<sym> = t444;

    // 0x140caabcd: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t445;

    // 0x140caabd0: add ecx, 0x32c9353
    *(bytes<0>*)<sym> = t446;

    // 0x140caabd6: and ecx, r9d
    *(bytes<0>*)<sym> = t447;

    // 0x140caabe0: mov r8d, esi
    *(bytes<0>*)<sym> = t448;

    // 0x140caabe3: and r8d, r9d
    *(bytes<0>*)<sym> = t449;

    // 0x140caabed: and eax, 0x40fdbd
    *(bytes<0>*)<sym> = t450;

    // 0x140caabf4: cmp ecx, edx
    *(bytes<0>*)<sym> = t451;

    // 0x140caabf9: cmp edx, r10d
    *(bytes<0>*)<sym> = t452;

    // 0x140caabfc: adc esi, 0x2207ede
    *(bytes<0>*)<sym> = t453;

    // 0x140caac04: sub edx, eax
    *(bytes<0>*)<sym> = t454;

    // 0x140caac06: sub edx, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x140caac12: and r14d, r9d
    *(bytes<0>*)<sym> = t456;

    // 0x140caac15: and esi, r9d
    *(bytes<0>*)<sym> = t457;

    // 0x140caac26: and edx, 0x29d
    *(bytes<0>*)<sym> = t458;

    // 0x140caac2f: add eax, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x140caac35: and r9d, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x140caac3a: cmp r14d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x140caac40: or eax, r9d
    *(bytes<0>*)<sym> = t462;

    // 0x140caac43: add eax, edx
    *(bytes<0>*)<sym> = t463;

    // 0x140caac45: cmp esi, r8d
    *(bytes<0>*)<sym> = t464;

    // 0x140caac54: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t465;
    *(uint8_t*)0x7fff001fed86 = t466;
    *(uint8_t*)0x7fff001fed85 = t467;
    *(uint8_t*)0x7fff001fed84 = t468;
    *(uint8_t*)0x7fff001fed83 = t469;
    *(uint8_t*)0x7fff001fed82 = t470;
    *(uint8_t*)0x7fff001fed81 = t471;
    *(uint64_t*)0x7fff001fed80 = v5675;

    // 0x140caac5f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t472;
    *(uint8_t*)0x7fff001fed4e = t473;
    *(uint8_t*)0x7fff001fed4d = t474;
    *(uint8_t*)0x7fff001fed4c = t475;
    *(uint8_t*)0x7fff001fed4b = t476;
    *(uint8_t*)0x7fff001fed4a = t477;
    *(uint8_t*)0x7fff001fed49 = t478;
    *(uint64_t*)0x7fff001fed48 = v5688;

    // 0x140caac6d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t479;
    *(uint8_t*)0x7fff001fed46 = t480;
    *(uint8_t*)0x7fff001fed45 = t481;
    *(uint8_t*)0x7fff001fed44 = t482;
    *(uint8_t*)0x7fff001fed43 = t483;
    *(uint8_t*)0x7fff001fed42 = t484;
    *(uint8_t*)0x7fff001fed41 = t485;
    *(uint64_t*)0x7fff001fed40 = v5701;

    // 0x140caac7b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t486;
    *(uint8_t*)0x7fff001fee1e = t487;
    *(uint8_t*)0x7fff001fee1d = t488;
    *(uint8_t*)0x7fff001fee1c = t489;
    *(uint8_t*)0x7fff001fee1b = t490;
    *(uint8_t*)0x7fff001fee1a = t491;
    *(uint8_t*)0x7fff001fee19 = t492;
    *(uint64_t*)0x7fff001fee18 = v5714;

    // 0x140caac86: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t493;
    *(uint8_t*)0x7fff001fed9e = t494;
    *(uint8_t*)0x7fff001fed9d = t495;
    *(uint8_t*)0x7fff001fed9c = t496;
    *(uint8_t*)0x7fff001fed9b = t497;
    *(uint8_t*)0x7fff001fed9a = t498;
    *(uint8_t*)0x7fff001fed99 = t499;
    *(uint64_t*)0x7fff001fed98 = v5727;

    // 0x140caac94: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t500;
    *(uint8_t*)0x7fff001fee16 = t501;
    *(uint8_t*)0x7fff001fee15 = t502;
    *(uint8_t*)0x7fff001fee14 = t503;
    *(uint8_t*)0x7fff001fee13 = t504;
    *(uint8_t*)0x7fff001fee12 = t505;
    *(uint8_t*)0x7fff001fee11 = t506;
    *(uint64_t*)0x7fff001fee10 = v5740;

    // 0x140caac9f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t507;
    *(uint8_t*)0x7fff001fed3e = t508;
    *(uint8_t*)0x7fff001fed3d = t509;
    *(uint8_t*)0x7fff001fed3c = t510;
    *(uint8_t*)0x7fff001fed3b = t511;
    *(uint8_t*)0x7fff001fed3a = t512;
    *(uint8_t*)0x7fff001fed39 = t513;
    *(uint64_t*)0x7fff001fed38 = v5753;

    // 0x140caacb8: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5770;

    // 0x140caacc4: sub r10d, eax
    *(bytes<0>*)<sym> = t514;

    // 0x140caacd4: add r10d, 0x94e
    *(bytes<0>*)<sym> = t515;

    // 0x140caad11: and edi, 0x164a7797
    *(bytes<0>*)<sym> = t516;

    // 0x140caad17: sub r12d, edi
    *(bytes<0>*)<sym> = t517;

    // 0x140caad49: cmp rax, r10
    *(bytes<0>*)<sym> = t518;

    // 0x140caad4c: adc r12d, 0
    *(bytes<0>*)<sym> = t519;

    // 0x140caad58: cmp rcx, r8
    *(bytes<0>*)<sym> = t520;

    // 0x140caad5e: cmp rax, r13
    *(bytes<0>*)<sym> = t521;

    // 0x140caad61: sbb r12d, 0
    *(bytes<0>*)<sym> = t522;

    // 0x140caad77: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6016;

    // 0x140caad7b: lea eax, [r12 + 0x1b253bcb]
    *(bytes<0>*)<sym> = t523;

    // 0x140caad83: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t524;
    *(uint8_t*)0x7fff001fed56 = t525;
    *(uint8_t*)0x7fff001fed55 = t526;
    *(uint8_t*)0x7fff001fed54 = t527;
    *(uint8_t*)0x7fff001fed53 = t528;
    *(uint8_t*)0x7fff001fed52 = t529;
    *(uint8_t*)0x7fff001fed51 = t530;
    *(uint64_t*)0x7fff001fed50 = v6030;

    // 0x140caad8a: add r12d, edx
    *(bytes<0>*)<sym> = t531;

    // 0x140caad8d: or eax, 0x1ff
    *(bytes<0>*)<sym> = t532;

    // 0x140caad95: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t533;
    *(uint8_t*)0x7fff001fed5e = t534;
    *(uint8_t*)0x7fff001fed5d = t535;
    *(uint8_t*)0x7fff001fed5c = t536;
    *(uint8_t*)0x7fff001fed5b = t537;
    *(uint8_t*)0x7fff001fed5a = t538;
    *(uint8_t*)0x7fff001fed59 = t539;
    *(uint64_t*)0x7fff001fed58 = v5938;

    // 0x140caad9c: cmp rcx, r13
    *(bytes<0>*)<sym> = t540;

    // 0x140caad9f: sbb r12d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x140caadb4: add r12d, 0x1b253dca
    *(bytes<0>*)<sym> = t542;

    // 0x140caadcc: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t543;
    *(uint8_t*)0x7fff001fedf6 = t544;
    *(uint8_t*)0x7fff001fedf5 = t545;
    *(uint8_t*)0x7fff001fedf4 = t546;
    *(uint8_t*)0x7fff001fedf3 = t547;
    *(uint8_t*)0x7fff001fedf2 = t548;
    *(uint8_t*)0x7fff001fedf1 = t549;
    *(uint64_t*)0x7fff001fedf0 = v5920;

    // 0x140caae26: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t550;
    *(uint8_t*)0x7fff001fedfe = t551;
    *(uint8_t*)0x7fff001fedfd = t552;
    *(uint8_t*)0x7fff001fedfc = t553;
    *(uint8_t*)0x7fff001fedfb = t554;
    *(uint8_t*)0x7fff001fedfa = t555;
    *(uint8_t*)0x7fff001fedf9 = t556;
    *(uint64_t*)0x7fff001fedf8 = v6276;

    // 0x140caaea8: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xef;
    *(uint64_t*)0x7fff001ff008 = v6424;

    // 0x140caaef5: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140caaefd: cmp r10, r11
    *(bytes<0>*)<sym> = v6508;

    // 0x140caaf5a: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t557;
    *(uint8_t*)0x7fff001fee46 = t558;
    *(uint8_t*)0x7fff001fee45 = t559;
    *(uint8_t*)0x7fff001fee44 = t560;
    *(uint8_t*)0x7fff001fee43 = t561;
    *(uint8_t*)0x7fff001fee42 = t562;
    *(uint8_t*)0x7fff001fee41 = t563;
    *(uint64_t*)0x7fff001fee40 = v6690;

    // 0x140caaf5d: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t564;
    *(uint8_t*)0x7fff001fee4e = t565;
    *(uint8_t*)0x7fff001fee4d = t566;
    *(uint8_t*)0x7fff001fee4c = t567;
    *(uint8_t*)0x7fff001fee4b = t568;
    *(uint8_t*)0x7fff001fee4a = t569;
    *(uint8_t*)0x7fff001fee49 = t570;
    *(uint64_t*)0x7fff001fee48 = v6298;

    // 0x140caaf61: mov qword ptr [rdi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t571;
    *(uint8_t*)0x7fff001fee76 = t572;
    *(uint8_t*)0x7fff001fee75 = t573;
    *(uint8_t*)0x7fff001fee74 = t574;
    *(uint8_t*)0x7fff001fee73 = t575;
    *(uint8_t*)0x7fff001fee72 = t576;
    *(uint8_t*)0x7fff001fee71 = t577;
    *(uint64_t*)0x7fff001fee70 = v6646;

    // 0x140caaf94: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x7c;
    *(uint8_t*)0x7fff001fedde = 0xa2;
    *(uint8_t*)0x7fff001feddd = 0x82;
    *(uint8_t*)0x7fff001feddc = 0x58;
    *(uint8_t*)0x7fff001feddb = 0x97;
    *(uint8_t*)0x7fff001fedda = 0x6a;
    *(uint8_t*)0x7fff001fedd9 = 0xa1;
    *(uint64_t*)0x7fff001fedd8 = v6766;

    // 0x140caafad: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t578;
    *(uint8_t*)0x7fff001fede6 = t579;
    *(uint8_t*)0x7fff001fede5 = t580;
    *(uint8_t*)0x7fff001fede4 = t581;
    *(uint8_t*)0x7fff001fede3 = t582;
    *(uint8_t*)0x7fff001fede2 = t583;
    *(uint8_t*)0x7fff001fede1 = t584;
    *(uint64_t*)0x7fff001fede0 = v6799;

    // 0x140caafe1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t585;
    *(uint8_t*)0x7fff001fee26 = t586;
    *(uint8_t*)0x7fff001fee25 = t587;
    *(uint8_t*)0x7fff001fee24 = t588;
    *(uint8_t*)0x7fff001fee23 = t589;
    *(uint8_t*)0x7fff001fee22 = t590;
    *(uint8_t*)0x7fff001fee21 = t591;
    *(uint64_t*)0x7fff001fee20 = v6861;

    // 0x140caaff9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t592;
    *(uint8_t*)0x7fff001fedc6 = t593;
    *(uint8_t*)0x7fff001fedc5 = t594;
    *(uint8_t*)0x7fff001fedc4 = t595;
    *(uint8_t*)0x7fff001fedc3 = t596;
    *(uint8_t*)0x7fff001fedc2 = t597;
    *(uint8_t*)0x7fff001fedc1 = t598;
    *(uint64_t*)0x7fff001fedc0 = v6894;

    // 0x140cab000: movzx r13d, dl
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x140cab01b: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t601;
    *(uint8_t*)0x7fff001fee96 = t602;
    *(uint8_t*)0x7fff001fee95 = t603;
    *(uint8_t*)0x7fff001fee94 = t604;
    *(uint8_t*)0x7fff001fee93 = t605;
    *(uint8_t*)0x7fff001fee92 = t606;
    *(uint8_t*)0x7fff001fee91 = t607;
    *(uint64_t*)0x7fff001fee90 = v6948;

    // 0x140cab05b: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t608;
    *(uint8_t*)0x7fff001fef2e = t609;
    *(uint8_t*)0x7fff001fef2d = t610;
    *(uint8_t*)0x7fff001fef2c = t611;
    *(uint8_t*)0x7fff001fef2b = t612;
    *(uint8_t*)0x7fff001fef2a = t613;
    *(uint8_t*)0x7fff001fef29 = t614;
    *(uint64_t*)0x7fff001fef28 = v7046;

    // 0x140cab070: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t615;
    *(uint8_t*)0x7fff001fef36 = t616;
    *(uint8_t*)0x7fff001fef35 = t617;
    *(uint8_t*)0x7fff001fef34 = t618;
    *(uint8_t*)0x7fff001fef33 = t619;
    *(uint8_t*)0x7fff001fef32 = t620;
    *(uint8_t*)0x7fff001fef31 = t621;
    *(uint64_t*)0x7fff001fef30 = v7079;

    // 0x140cab140: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t622;
    *(uint8_t*)0x7fff001fee06 = t623;
    *(uint8_t*)0x7fff001fee05 = t624;
    *(uint8_t*)0x7fff001fee04 = t625;
    *(uint8_t*)0x7fff001fee03 = t626;
    *(uint8_t*)0x7fff001fee02 = t627;
    *(uint8_t*)0x7fff001fee01 = t628;
    *(uint64_t*)0x7fff001fee00 = v7301;

    // 0x140cab171: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t629;
    *(uint8_t*)0x7fff001fee16 = t630;
    *(uint8_t*)0x7fff001fee15 = t631;
    *(uint8_t*)0x7fff001fee14 = t632;
    *(uint8_t*)0x7fff001fee13 = t633;
    *(uint8_t*)0x7fff001fee12 = t634;
    *(uint8_t*)0x7fff001fee11 = t635;
    *(uint64_t*)0x7fff001fee10 = v7346;

    // 0x140cab1d3: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t636;
    *(uint8_t*)0x7fff001fef46 = t637;
    *(uint8_t*)0x7fff001fef45 = t638;
    *(uint8_t*)0x7fff001fef44 = t639;
    *(uint8_t*)0x7fff001fef43 = t640;
    *(uint8_t*)0x7fff001fef42 = t641;
    *(uint8_t*)0x7fff001fef41 = t642;
    *(uint64_t*)0x7fff001fef40 = v7508;

    // 0x140cab1f3: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t643;
    *(uint8_t*)0x7fff001fef66 = t644;
    *(uint8_t*)0x7fff001fef65 = t645;
    *(uint8_t*)0x7fff001fef64 = t646;
    *(uint8_t*)0x7fff001fef63 = t647;
    *(uint8_t*)0x7fff001fef62 = t648;
    *(uint8_t*)0x7fff001fef61 = t649;
    *(uint64_t*)0x7fff001fef60 = v7543;

    // 0x140cab208: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t650;
    *(uint8_t*)0x7fff001fef96 = t651;
    *(uint8_t*)0x7fff001fef95 = t652;
    *(uint8_t*)0x7fff001fef94 = t653;
    *(uint8_t*)0x7fff001fef93 = t654;
    *(uint8_t*)0x7fff001fef92 = t655;
    *(uint8_t*)0x7fff001fef91 = t656;
    *(uint64_t*)0x7fff001fef90 = v7576;

    // 0x140cab214: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t657;
    *(uint8_t*)0x7fff001fef9e = t658;
    *(uint8_t*)0x7fff001fef9d = t659;
    *(uint8_t*)0x7fff001fef9c = t660;
    *(uint8_t*)0x7fff001fef9b = t661;
    *(uint8_t*)0x7fff001fef9a = t662;
    *(uint8_t*)0x7fff001fef99 = t663;
    *(uint64_t*)0x7fff001fef98 = v7595;

    // 0x140cab22c: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t664;
    *(uint8_t*)0x7fff001fefb6 = t665;
    *(uint8_t*)0x7fff001fefb5 = t666;
    *(uint8_t*)0x7fff001fefb4 = t667;
    *(uint8_t*)0x7fff001fefb3 = t668;
    *(uint8_t*)0x7fff001fefb2 = t669;
    *(uint8_t*)0x7fff001fefb1 = t670;
    *(uint64_t*)0x7fff001fefb0 = v7634;

    // 0x14043df0a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x14043df0f;

    // 0x14043df17: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x14043df1b;

    // 0x1401deffe: push r14
    *(uint8_t*)0x7fff001feff7 = t671;
    *(uint8_t*)0x7fff001feff6 = t672;
    *(uint8_t*)0x7fff001feff5 = t673;
    *(uint8_t*)0x7fff001feff4 = t674;
    *(uint8_t*)0x7fff001feff3 = t675;
    *(uint8_t*)0x7fff001feff2 = t676;
    *(uint8_t*)0x7fff001feff1 = t677;
    *(uint64_t*)0x7fff001feff0 = v7781;

    // 0x1401df000: push rsi
    *(uint8_t*)0x7fff001fefef = t678;
    *(uint8_t*)0x7fff001fefee = t679;
    *(uint8_t*)0x7fff001fefed = t680;
    *(uint8_t*)0x7fff001fefec = t681;
    *(uint8_t*)0x7fff001fefeb = t682;
    *(uint8_t*)0x7fff001fefea = t683;
    *(uint8_t*)0x7fff001fefe9 = t684;
    *(uint64_t*)0x7fff001fefe8 = v7789;

    // 0x1401df001: push rdi
    *(uint8_t*)0x7fff001fefe7 = t685;
    *(uint8_t*)0x7fff001fefe6 = t686;
    *(uint8_t*)0x7fff001fefe5 = t687;
    *(uint8_t*)0x7fff001fefe4 = t688;
    *(uint8_t*)0x7fff001fefe3 = t689;
    *(uint8_t*)0x7fff001fefe2 = t690;
    *(uint8_t*)0x7fff001fefe1 = t691;
    *(uint64_t*)0x7fff001fefe0 = v7821;

    // 0x1401df002: push rbx
    *(uint8_t*)0x7fff001fefdf = t692;
    *(uint8_t*)0x7fff001fefde = t693;
    *(uint8_t*)0x7fff001fefdd = t694;
    *(uint8_t*)0x7fff001fefdc = t695;
    *(uint8_t*)0x7fff001fefdb = t696;
    *(uint8_t*)0x7fff001fefda = t697;
    *(uint8_t*)0x7fff001fefd9 = t698;
    *(uint64_t*)0x7fff001fefd8 = v7819;

    // 0x1401df043: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff05f = t699;
    *(uint8_t*)0x7fff001ff05e = t700;
    *(uint8_t*)0x7fff001ff05d = t701;
    *(uint8_t*)0x7fff001ff05c = t702;
    *(uint8_t*)0x7fff001ff05b = t703;
    *(uint8_t*)0x7fff001ff05a = t704;
    *(uint8_t*)0x7fff001ff059 = t705;
    *(uint64_t*)0x7fff001ff058 = v7775;

    // 0x1401df07e: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1d;
    *(uint8_t*)0x7fff001fefa9 = 0xf0;
    *(uint64_t*)0x7fff001fefa8 = 0x1401df080;

    // 0x3e4e7b5be2d158f8: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t706;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t706;

    // 0x3e4e7b5be2d158fa: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t707;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t707;

    // 0x3e4e7b5be2d158fc: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t708;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t708;

    // 0x3e4e7b5be2d158fe: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t709;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t709;

    // 0x3e4e7b5be2d15900: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t710;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t710;

    // 0x3e4e7b5be2d15902: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t711;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t711;

    // 0x3e4e7b5be2d15904: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t712;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t712;

    // 0x3e4e7b5be2d15906: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t713;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t713;

    // 0x3e4e7b5be2d15908: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t714;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t714;

    // 0x3e4e7b5be2d1590a: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t715;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t715;

    // 0x3e4e7b5be2d1590c: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t716;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t716;

    // 0x3e4e7b5be2d1590e: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t717;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t717;

    // 0x3e4e7b5be2d15910: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t718;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t718;

    // 0x3e4e7b5be2d15912: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t719;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t719;

    // 0x3e4e7b5be2d15914: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t720;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t720;

    // 0x3e4e7b5be2d15916: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t721;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t721;

    // 0x3e4e7b5be2d15918: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t722;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t722;

    // 0x3e4e7b5be2d1591a: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t723;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t723;

    // 0x3e4e7b5be2d1591c: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t724;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t724;

    // 0x3e4e7b5be2d1591e: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t725;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t725;

    // 0x3e4e7b5be2d15920: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t726;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t726;

    // 0x3e4e7b5be2d15922: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t727;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t727;

    // 0x3e4e7b5be2d15924: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t728;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t728;

    // 0x3e4e7b5be2d15926: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t729;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t729;

    // 0x3e4e7b5be2d15928: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t730;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t730;

    // 0x3e4e7b5be2d1592a: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t731;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t731;

    // 0x3e4e7b5be2d1592c: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t732;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t732;

    // 0x3e4e7b5be2d1592e: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t733;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t733;

    // 0x3e4e7b5be2d15930: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t734;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t734;

    // 0x3e4e7b5be2d15932: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t735;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t735;

    // 0x3e4e7b5be2d15934: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t736;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t736;

    // 0x3e4e7b5be2d15936: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t737;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t737;

    // 0x3e4e7b5be2d15938: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t738;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t738;

    // 0x3e4e7b5be2d1593a: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t739;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t739;

    // 0x3e4e7b5be2d1593c: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t740;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t740;

    // 0x3e4e7b5be2d1593e: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t741;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t741;

    // 0x3e4e7b5be2d15940: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t742;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t742;

    // 0x3e4e7b5be2d15942: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t743;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t743;

    // 0x3e4e7b5be2d15944: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t744;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t744;

    // 0x3e4e7b5be2d15946: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t745;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t745;

    // 0x3e4e7b5be2d15948: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t746;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t746;

    // 0x3e4e7b5be2d1594a: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t747;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t747;

    // 0x3e4e7b5be2d1594c: add byte ptr [rax], al
    *(uint8_t*)0x3e4e7b5be2d158f8 = t748;
    *(uint8_t*)0x3e4e7b5be2d158f8 = t748;
```
