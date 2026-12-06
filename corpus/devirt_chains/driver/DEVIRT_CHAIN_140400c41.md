# Devirtualized pseudocode — chain driver_140400c41

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140400c41` |
| seed | `0xd404e037d10e07b4` |
| insns_emulated | `3625` |
| expected_insns | `955` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x688606a062fdbdbe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 931 |
| raw mem_writes | 6347 |
| stmts after lifting | 2204 |
| constant-only writes before fold | 1101 |
| constant-only writes after fold  | 1101 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 555 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x9e17a9998b1fc430
   rcx = 0x6c6f1967e0bbae76
   rdx = 0x688606a062fda998
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x688606a062fdbdc0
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
   t53 = (v4314 + v4306)
   t54 = (v4510 + v4502)
   t55 = (v4873 ^ v4871)
   t56 = (v4875 * v4871)
   t57 = (v4886 >> 0x3c)
   t58 = (v4895 >> 0x20)
   t59 = (v4897 >> (zext<64>(extract<7:0>(v4888)) & 0x3f))
   t60 = (v4911 - v4502)
   t61 = (v4904 ^ v4882)
   t62 = (v4921 * v4871)
   t63 = (v4934 ^ v4932)
   t64 = (v4936 * v4932)
   t65 = (v4947 >> 0x3c)
   t66 = (v4956 >> 0x20)
   t67 = (v4958 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
   t68 = (v4965 ^ v4943)
   t69 = (v4972 * v4932)
   t70 = (v4928 ^ v4979)
   t71 = (v4992 ^ v4990)
   t72 = (v4994 * v4990)
   t73 = (v5005 >> 0x3c)
   t74 = (v5014 >> 0x20)
   t75 = (v5016 >> (zext<64>(extract<7:0>(v5007)) & 0x3f))
   t76 = (v5030 ^ v4983)
   t77 = (v5023 ^ v5001)
   t78 = (v5039 * v4990)
   t79 = (v5046 ^ v4979)
   t80 = (v5057 ^ v5050)
   t81 = (v5059 | v5032)
   t82 = concat(extract<63:8>(v5116), ((v5121 == 1) ? 0x1 : 0x0))
   t83 = concat(extract<63:8>(v5116), 0x0)
   t84 = (v5145 ^ v5132)
   t85 = (v5147 * v5132)
   t86 = (v5158 >> 0x3c)
   t87 = (v5167 >> 0x20)
   t88 = (v5169 >> (zext<64>(extract<7:0>(v5160)) & 0x3f))
   t89 = (v5176 ^ v5154)
   t90 = (v5183 * v5132)
   t91 = (v5190 ^ v4979)
   t92 = concat(0x0, ((v5209 == 1) ? 0x1 : 0x0))
   t93 = (v4869 ^ v5237)
   t94 = (v5239 * v5237)
   t95 = (v5250 >> 0x3c)
   t96 = (v5259 >> 0x20)
   t97 = (v5261 >> (zext<64>(extract<7:0>(v5252)) & 0x3f))
   t98 = (v5268 ^ v5246)
   t99 = (v5275 * v5237)
  t100 = (v5282 ^ v4979)
  t101 = (v5286 - v3871)
  t102 = (v5325 + v5317)
  t103 = (v5343 + v5335)
  t104 = zext<?>(v5380)
  t105 = zext<?>(v5383)
  t106 = zext<?>(v5391)
  t107 = zext<?>(v5394)
  t108 = zext<?>(v5402)
  t109 = zext<?>(v5411)
  t110 = zext<?>(v5414)
  t111 = zext<?>(v5422)
  t112 = zext<?>(v5431)
  t113 = zext<?>(v5434)
  t114 = zext<?>(v5443)
  t115 = (v5451 >> 0x1a)
  t116 = zext<?>(v5460)
  t117 = zext<?>(v5463)
  t118 = (v5471 >> 0x19)
  t119 = zext<?>(v5480)
  t120 = concat(0x0, (((~(v5497) & ~(v5501)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v5513)
  t122 = zext<?>(v5524)
  t123 = zext<?>(v5533)
  t124 = (v5534 << 0x1a)
  t125 = (v5444 | v5544)
  t126 = zext<?>(v5558)
  t127 = zext<?>(v5566)
  t128 = (v5574 >> 0x34)
  t129 = (v5583 >> 0x33)
  t130 = zext<?>(v5592)
  t131 = zext<?>(v5607)
  t132 = concat(0x0, ((v5614 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5618)
  t134 = concat(0x0, (((~(v5635) & ~(v5639)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5643)
  t136 = zext<?>(v5651)
  t137 = concat(extract<63:16>(v5576), (extract<15:0>(v5576) + zext<?>(v5662)))
  t138 = zext<?>(v5788)
  t139 = (v5797 & v5551)
  t140 = zext<?>(v5806)
  t141 = (v5807 << 0x34)
  t142 = (v5799 | v5815)
  t143 = (v5829 & v5378)
  t144 = (v5831 + v5831)
  t145 = (v5378 + v5846)
  t146 = (v5850 - v5838)
  t147 = (v5860 >> 0x23)
  t148 = (v5378 >> 0x22)
  t149 = zext<?>(v5876)
  t150 = zext<?>(v5884)
  t151 = (v5670 - v5822)
  t152 = (v5915 | v3722)
  t153 = (v5926 & v5924)
  t154 = (v5848 & v5924)
  t155 = zext<?>(v5952)
  t156 = (v5852 - 0x1)
  t157 = (v5961 & v5924)
  t158 = concat(0x0, ((v5988 == 0) ? 0x1 : 0x0))
  t159 = zext<?>(v6000)
  t160 = zext<?>(v6026)
  t161 = zext<?>(v6040)
  t162 = zext<?>(v6049)
  t163 = zext<?>(v6078)
  t164 = zext<?>(v6093)
  t165 = (v6094 << 0x23)
  t166 = (v6102 | v6057)
  t167 = (v6116 - v5907)
  t168 = (v6118 * v5917)
  t169 = (v5893 - v6167)
  t170 = -(v5907)
  t171 = (v5907 + v6126)
  t172 = (v6183 - v6126)
  t173 = (v6193 - v6126)
  t174 = (v6329 - v6331)
  t175 = (v6333 * v5917)
  t176 = (v6331 + v6341)
  t177 = -(v6345)
  t178 = -(v6367)
  t179 = (v6611 - v6603)
  t180 = (v6651 | v3539)
  t181 = (v6653 | v3577)
  t182 = concat(extract<63:8>(v6687), ((v6685 == 0) ? 0x1 : 0x0))
  t183 = concat(extract<63:8>(v6687), (((v6685 == 0) ? 0x1 : 0x0) & 0xfc))
  t184 = (v6788 * v3849)
  t185 = (v6778 - v6796)
  t186 = (v6846 + v6838)
  t187 = (v6881 + v6873)
  t188 = zext<?>(v6914)
  t189 = (v6931 - v6109)
  t190 = (v6933 * v6924)
  t191 = (v6941 + v6109)
  t192 = (v7099 - v7106)
  t193 = (v7116 + v7108)
  t194 = (v7118 * v5917)
  t195 = (v7132 - v7106)
  t196 = (v7139 - v7126)
  t197 = (v7155 + v7147)
  t198 = (v7187 << 0x23)
  t199 = (v7189 + v5935)
  t200 = (v7236 - v7213)
  t201 = (v7238 + v7223)
  t202 = (v7196 >> 0x2c)
  t203 = (v7284 - v7269)
  t204 = (v7286 * v6924)
  t205 = (v7294 + v7269)
  t206 = (v7319 - v7317)
  t207 = (v7269 - v7343)
  t208 = (v7362 * v5917)
  t209 = -(v7343)
  t210 = (v7376 - v7370)
  t211 = (v7321 - v7396)
  t212 = (v7179 - v7343)
  t213 = (v7412 + v7223)
  t214 = (v7420 - v7370)
  t215 = (v7483 + v7169)
  t216 = -(v7169)
  t217 = (v7561 * v6924)
  t218 = (v7605 + v7370)
  t219 = (v7660 + v7652)
  t220 = (v7682 + v6796)
  t221 = (v7722 + v7714)
  t222 = (v7724 + v5357)
  t223 = (v7822 << 0x2c)
  t224 = (v7876 | v7878)
  t225 = (v7894 * v7892)
  t226 = (v7900 >> 0x20)
  t227 = (v7909 >> 0x3c)
  t228 = (v7902 >> (zext<64>(extract<7:0>(v7911)) & 0x3f))
  t229 = (v7918 ^ v7896)
  t230 = (v7925 * v7892)
  t231 = (v7932 ^ v7885)
  t232 = concat(extract<63:8>(v7816), 0x0)
  t233 = (v7947 * v7936)
  t234 = (v7953 ^ v7885)
  t235 = (v7955 ^ v7949)
  t236 = (v7969 * v7936)
  t237 = (v7975 - v7971)
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2403)
  t302 = extract<55:48>(v2403)
  t303 = extract<47:40>(v2403)
  t304 = extract<39:32>(v2403)
  t305 = extract<31:24>(v2403)
  t306 = extract<23:16>(v2403)
  t307 = extract<15:8>(v2403)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<63:56>(v3539)
  t323 = extract<55:48>(v3539)
  t324 = extract<47:40>(v3539)
  t325 = extract<39:32>(v3539)
  t326 = extract<31:24>(v3539)
  t327 = extract<23:16>(v3539)
  t328 = extract<15:8>(v3539)
  t329 = extract<63:56>(v3577)
  t330 = extract<55:48>(v3577)
  t331 = extract<47:40>(v3577)
  t332 = extract<39:32>(v3577)
  t333 = extract<31:24>(v3577)
  t334 = extract<23:16>(v3577)
  t335 = extract<15:8>(v3577)
  t336 = extract<63:56>(v3499)
  t337 = extract<55:48>(v3499)
  t338 = extract<47:40>(v3499)
  t339 = extract<39:32>(v3499)
  t340 = extract<31:24>(v3499)
  t341 = extract<23:16>(v3499)
  t342 = extract<15:8>(v3499)
  t343 = extract<63:56>(v3668)
  t344 = extract<55:48>(v3668)
  t345 = extract<47:40>(v3668)
  t346 = extract<39:32>(v3668)
  t347 = extract<31:24>(v3668)
  t348 = extract<23:16>(v3668)
  t349 = extract<15:8>(v3668)
  t350 = (extract<31:0>(v3762) & 0x1)
  t351 = extract<63:56>(v3849)
  t352 = extract<55:48>(v3849)
  t353 = extract<47:40>(v3849)
  t354 = extract<39:32>(v3849)
  t355 = extract<31:24>(v3848)
  t356 = extract<23:16>(v3848)
  t357 = extract<15:8>(v3848)
  t358 = extract<63:56>(v4512)
  t359 = extract<55:48>(v4512)
  t360 = extract<47:40>(v4512)
  t361 = extract<39:32>(v4512)
  t362 = extract<31:24>(v4512)
  t363 = extract<23:16>(v4512)
  t364 = extract<15:8>(v4512)
  t365 = extract<63:56>(v4869)
  t366 = extract<55:48>(v4869)
  t367 = extract<47:40>(v4869)
  t368 = extract<39:32>(v4869)
  t369 = extract<31:24>(v4869)
  t370 = extract<23:16>(v4869)
  t371 = extract<15:8>(v4869)
  t372 = (v5194 - v5201)
  t373 = extract<63:56>(v5357)
  t374 = extract<55:48>(v5357)
  t375 = extract<47:40>(v5357)
  t376 = extract<39:32>(v5357)
  t377 = extract<31:24>(v5357)
  t378 = extract<23:16>(v5357)
  t379 = extract<15:8>(v5357)
  t380 = extract<31:0>(v5378)
  t381 = (v5380 & 0x3ffffff)
  t382 = (v5391 & 0x12c9353)
  t383 = (v5394 + v5394)
  t384 = extract<31:0>((0x32c9353 + v5378))
  t385 = (v5411 & 0x3ffffff)
  t386 = -(v5402)
  t387 = extract<31:0>((v5378 + v5423))
  t388 = (v5431 + 0x32c9353)
  t389 = (v5434 & 0x3ffffff)
  t390 = extract<31:0>(v5453)
  t391 = (v5460 & 0x3ffffff)
  t392 = (extract<31:0>(v5473) & 0x40fdbd)
  t393 = (v5443 - v5414)
  t394 = (v5414 - v5383)
  t395 = ((extract<31:0>(v5453) + 0x2207ede) + zext<?>(v5507))
  t396 = (v5513 - v5480)
  t397 = (v5524 - extract<31:0>(v5503))
  t398 = (v5533 & 0x3ffffff)
  t399 = (v5513 & 0x3ffffff)
  t400 = (extract<31:0>(v5585) & 0x29d)
  t401 = (v5480 + extract<31:0>(v5503))
  t402 = (extract<31:0>(v5616) & extract<31:0>(v5503))
  t403 = (v5558 - v5566)
  t404 = (extract<31:0>(v5641) | v5618)
  t405 = (v5643 + v5592)
  t406 = (v5566 - v5463)
  t407 = extract<63:56>(v5672)
  t408 = extract<55:48>(v5672)
  t409 = extract<47:40>(v5672)
  t410 = extract<39:32>(v5672)
  t411 = extract<31:24>(v5672)
  t412 = extract<23:16>(v5672)
  t413 = extract<15:8>(v5672)
  t414 = extract<63:56>(v5685)
  t415 = extract<55:48>(v5685)
  t416 = extract<47:40>(v5685)
  t417 = extract<39:32>(v5685)
  t418 = extract<31:24>(v5685)
  t419 = extract<23:16>(v5685)
  t420 = extract<15:8>(v5685)
  t421 = extract<63:56>(v5698)
  t422 = extract<55:48>(v5698)
  t423 = extract<47:40>(v5698)
  t424 = extract<39:32>(v5698)
  t425 = extract<31:24>(v5698)
  t426 = extract<23:16>(v5698)
  t427 = extract<15:8>(v5698)
  t428 = extract<63:56>(v5711)
  t429 = extract<55:48>(v5711)
  t430 = extract<47:40>(v5711)
  t431 = extract<39:32>(v5711)
  t432 = extract<31:24>(v5711)
  t433 = extract<23:16>(v5711)
  t434 = extract<15:8>(v5711)
  t435 = extract<63:56>(v5724)
  t436 = extract<55:48>(v5724)
  t437 = extract<47:40>(v5724)
  t438 = extract<39:32>(v5724)
  t439 = extract<31:24>(v5724)
  t440 = extract<23:16>(v5724)
  t441 = extract<15:8>(v5724)
  t442 = extract<63:56>(v5737)
  t443 = extract<55:48>(v5737)
  t444 = extract<47:40>(v5737)
  t445 = extract<39:32>(v5737)
  t446 = extract<31:24>(v5737)
  t447 = extract<23:16>(v5737)
  t448 = extract<15:8>(v5737)
  t449 = extract<63:56>(v5750)
  t450 = extract<55:48>(v5750)
  t451 = extract<47:40>(v5750)
  t452 = extract<39:32>(v5750)
  t453 = extract<31:24>(v5750)
  t454 = extract<23:16>(v5750)
  t455 = extract<15:8>(v5750)
  t456 = (extract<31:0>(v5780) - v5651)
  t457 = (v5788 + 0x94e)
  t458 = (extract<31:0>(v5869) & 0x164a7797)
  t459 = (extract<31:0>(v5862) - v5876)
  t460 = (v5937 - v5846)
  t461 = (v5884 + zext<?>(v5946))
  t462 = (v5968 - v5924)
  t463 = (v5937 - v5935)
  t464 = (v5952 - zext<?>(v5994))
  t465 = extract<31:0>((0x1b253bcb + v6001))
  t466 = extract<63:56>(v6027)
  t467 = extract<55:48>(v6027)
  t468 = extract<47:40>(v6027)
  t469 = extract<39:32>(v6027)
  t470 = extract<31:24>((0x1b253bcb + v6001))
  t471 = extract<23:16>((0x1b253bcb + v6001))
  t472 = extract<15:8>((0x1b253bcb + v6001))
  t473 = (v6000 + extract<31:0>(v5990))
  t474 = (v6026 | 0x1ff)
  t475 = extract<63:56>(v5935)
  t476 = extract<55:48>(v5935)
  t477 = extract<47:40>(v5935)
  t478 = extract<39:32>(v5935)
  t479 = extract<31:24>(v5935)
  t480 = extract<23:16>(v5935)
  t481 = extract<15:8>(v5935)
  t482 = (v5968 - v5935)
  t483 = (v6040 - (v6049 + zext<?>(v6072)))
  t484 = (v6078 + 0x1b253dca)
  t485 = extract<63:56>(v5917)
  t486 = extract<55:48>(v5917)
  t487 = extract<47:40>(v5917)
  t488 = extract<39:32>(v5917)
  t489 = extract<31:24>(v5917)
  t490 = extract<23:16>(v5917)
  t491 = extract<15:8>(v5917)
  t492 = extract<63:56>(v6687)
  t493 = extract<55:48>(v6687)
  t494 = extract<47:40>(v6687)
  t495 = extract<39:32>(v6687)
  t496 = extract<31:24>(v6687)
  t497 = extract<23:16>(v6687)
  t498 = extract<15:8>(v6687)
  t499 = extract<63:56>(v6295)
  t500 = extract<55:48>(v6295)
  t501 = extract<47:40>(v6295)
  t502 = extract<39:32>(v6295)
  t503 = extract<31:24>(v6295)
  t504 = extract<23:16>(v6295)
  t505 = extract<15:8>(v6295)
  t506 = extract<63:56>(v6643)
  t507 = extract<55:48>(v6643)
  t508 = extract<47:40>(v6643)
  t509 = extract<39:32>(v6643)
  t510 = extract<31:24>(v6643)
  t511 = extract<23:16>(v6643)
  t512 = extract<15:8>(v6643)
  t513 = extract<63:56>(v6796)
  t514 = extract<55:48>(v6796)
  t515 = extract<47:40>(v6796)
  t516 = extract<39:32>(v6796)
  t517 = extract<31:24>(v6796)
  t518 = extract<23:16>(v6796)
  t519 = extract<15:8>(v6796)
  t520 = (((v6685 == 0) ? 0x1 : 0x0) & 0xfc)
  t521 = zext<?>(v6913)
  t522 = extract<63:56>(v6945)
  t523 = extract<55:48>(v6945)
  t524 = extract<47:40>(v6945)
  t525 = extract<39:32>(v6945)
  t526 = extract<31:24>(v6945)
  t527 = extract<23:16>(v6945)
  t528 = extract<15:8>(v6945)
  t529 = extract<63:56>(v7043)
  t530 = extract<55:48>(v7043)
  t531 = extract<47:40>(v7043)
  t532 = extract<39:32>(v7043)
  t533 = extract<31:24>(v7043)
  t534 = extract<23:16>(v7043)
  t535 = extract<15:8>(v7043)
  t536 = extract<63:56>(v7298)
  t537 = extract<55:48>(v7298)
  t538 = extract<47:40>(v7298)
  t539 = extract<39:32>(v7298)
  t540 = extract<31:24>(v7298)
  t541 = extract<23:16>(v7298)
  t542 = extract<15:8>(v7298)
  t543 = extract<63:56>(v7343)
  t544 = extract<55:48>(v7343)
  t545 = extract<47:40>(v7343)
  t546 = extract<39:32>(v7343)
  t547 = extract<31:24>(v7343)
  t548 = extract<23:16>(v7343)
  t549 = extract<15:8>(v7343)
  t550 = extract<63:56>(v7505)
  t551 = extract<55:48>(v7505)
  t552 = extract<47:40>(v7505)
  t553 = extract<39:32>(v7505)
  t554 = extract<31:24>(v7505)
  t555 = extract<23:16>(v7505)
  t556 = extract<15:8>(v7505)
  t557 = extract<63:56>(v7540)
  t558 = extract<55:48>(v7540)
  t559 = extract<47:40>(v7540)
  t560 = extract<39:32>(v7540)
  t561 = extract<31:24>(v7540)
  t562 = extract<23:16>(v7540)
  t563 = extract<15:8>(v7540)
  t564 = extract<63:56>(v7573)
  t565 = extract<55:48>(v7573)
  t566 = extract<47:40>(v7573)
  t567 = extract<39:32>(v7573)
  t568 = extract<31:24>(v7573)
  t569 = extract<23:16>(v7573)
  t570 = extract<15:8>(v7573)
  t571 = extract<63:56>(v7592)
  t572 = extract<55:48>(v7592)
  t573 = extract<47:40>(v7592)
  t574 = extract<39:32>(v7592)
  t575 = extract<31:24>(v7592)
  t576 = extract<23:16>(v7592)
  t577 = extract<15:8>(v7592)
  t578 = extract<63:56>(v7631)
  t579 = extract<55:48>(v7631)
  t580 = extract<47:40>(v7631)
  t581 = extract<39:32>(v7631)
  t582 = extract<31:24>(v7631)
  t583 = extract<23:16>(v7631)
  t584 = extract<15:8>(v7631)
  t585 = extract<63:56>(v7786)
  t586 = extract<55:48>(v7786)
  t587 = extract<47:40>(v7786)
  t588 = extract<39:32>(v7786)
  t589 = extract<31:24>(v7786)
  t590 = extract<23:16>(v7786)
  t591 = extract<15:8>(v7786)
  t592 = extract<63:56>(v7816)
  t593 = extract<55:48>(v7816)
  t594 = extract<47:40>(v7816)
  t595 = extract<39:32>(v7816)
  t596 = extract<31:24>(v7816)
  t597 = extract<23:16>(v7816)
  t598 = extract<15:8>(v7816)
  t599 = extract<7:0>(v7971)
  t600 = (0x2 * extract<7:0>(v7971))
  t601 = (0x3 * extract<7:0>(v7971))
  t602 = (0x4 * extract<7:0>(v7971))
  t603 = (0x5 * extract<7:0>(v7971))
  t604 = (0x6 * extract<7:0>(v7971))
  t605 = (0x7 * extract<7:0>(v7971))
  t606 = (0x8 * extract<7:0>(v7971))
  t607 = (0x9 * extract<7:0>(v7971))
  t608 = (0xa * extract<7:0>(v7971))
  t609 = (0xb * extract<7:0>(v7971))
  t610 = (0xc * extract<7:0>(v7971))
  t611 = (0xd * extract<7:0>(v7971))
  t612 = (0xe * extract<7:0>(v7971))
  t613 = (0xf * extract<7:0>(v7971))
  t614 = (0x10 * extract<7:0>(v7971))
  t615 = (0x11 * extract<7:0>(v7971))
  t616 = (0x12 * extract<7:0>(v7971))
  t617 = (0x13 * extract<7:0>(v7971))
  t618 = (0x14 * extract<7:0>(v7971))
  t619 = (0x15 * extract<7:0>(v7971))
  t620 = (0x16 * extract<7:0>(v7971))
  t621 = (0x17 * extract<7:0>(v7971))
  t622 = (0x18 * extract<7:0>(v7971))
  t623 = (0x19 * extract<7:0>(v7971))
  t624 = (0x1a * extract<7:0>(v7971))
  t625 = (0x1b * extract<7:0>(v7971))
  t626 = (0x1c * extract<7:0>(v7971))
  t627 = (0x1d * extract<7:0>(v7971))
  t628 = (0x1e * extract<7:0>(v7971))
  t629 = (0x1f * extract<7:0>(v7971))
  t630 = (0x20 * extract<7:0>(v7971))
  t631 = (0x21 * extract<7:0>(v7971))
  t632 = (0x22 * extract<7:0>(v7971))
  t633 = (0x23 * extract<7:0>(v7971))
  t634 = (0x24 * extract<7:0>(v7971))
  t635 = (0x25 * extract<7:0>(v7971))
  t636 = (0x26 * extract<7:0>(v7971))
  t637 = (0x27 * extract<7:0>(v7971))
  t638 = (0x28 * extract<7:0>(v7971))
  t639 = (0x29 * extract<7:0>(v7971))
  t640 = (0x2a * extract<7:0>(v7971))
  t641 = (0x2b * extract<7:0>(v7971))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c3ca45: mov rax, qword ptr [r12]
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
    r11 = v2895;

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
    rbx = v4285;

    // 0x140caa826: add r15, rbx
    r15 = t53;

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

    // 0x140caa8ac: add r11, r10
    r11 = v4410;

    // 0x140caa8b6: sub rax, r10
    rax = v4447;

    // 0x140caa8ce: add r13, r14
    r13 = v3871;

    // 0x140caa8d1: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x140caa8d4: add rax, r13
    rax = t54;

    // 0x140caa8db: mov r10, qword ptr [rbp - 0x28]
    r10 = v2835;

    // 0x140caa925: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3021;

    // 0x140caa929: imul r11, rdx
    r11 = v4590;

    // 0x140caa961: sub rax, rcx
    rax = v4652;

    // 0x140caa974: add r11, rcx
    r11 = v4678;

    // 0x140caa97b: add r11, rbx
    r11 = v4686;

    // 0x140caa9a8: imul rax, rdx
    rax = v4734;

    // 0x140caa9e0: sub rcx, rbx
    rcx = v4794;

    // 0x140caa9f3: add rax, rbx
    rax = v4820;

    // 0x140caaa07: add rcx, rsi
    rcx = v4838;

    // 0x140caaa11: mov rdi, qword ptr [rdi + 0x158]
    rdi = v2059;

    // 0x140caaa22: mov r12, rdi
    r12 = v4869;

    // 0x140caaa25: xor r12, rbx
    r12 = t55;

    // 0x140caaa28: imul r12, rbx
    r12 = t56;

    // 0x140caaa2c: mov rcx, r12
    rcx = v4882;

    // 0x140caaa2f: shr rcx, 0x3c
    rcx = t57;

    // 0x140caaa33: mov rdx, r12
    rdx = v4882;

    // 0x140caaa36: shr rdx, 0x20
    rdx = t58;

    // 0x140caaa3a: shr rdx, cl
    rdx = t59;

    // 0x140caaa47: sub rsi, r13
    rsi = t60;

    // 0x140caaa4a: xor rdx, r12
    rdx = t61;

    // 0x140caaa4d: imul rdx, rbx
    rdx = t62;

    // 0x140caaa5b: mov r13, rdi
    r13 = v4869;

    // 0x140caaa5e: xor r13, rbx
    r13 = t63;

    // 0x140caaa61: imul r13, rbx
    r13 = t64;

    // 0x140caaa65: mov rcx, r13
    rcx = v4943;

    // 0x140caaa68: shr rcx, 0x3c
    rcx = t65;

    // 0x140caaa6c: mov r12, r13
    r12 = v4943;

    // 0x140caaa6f: shr r12, 0x20
    r12 = t66;

    // 0x140caaa73: shr r12, cl
    r12 = t67;

    // 0x140caaa76: xor r12, r13
    r12 = t68;

    // 0x140caaa79: imul r12, rbx
    r12 = t69;

    // 0x140caaa7d: xor rdx, r12
    rdx = t70;

    // 0x140caaa8a: mov rax, rdi
    rax = v4869;

    // 0x140caaa8d: xor rax, rbx
    rax = t71;

    // 0x140caaa90: imul rax, rbx
    rax = t72;

    // 0x140caaa94: mov rcx, rax
    rcx = v5001;

    // 0x140caaa97: shr rcx, 0x3c
    rcx = t73;

    // 0x140caaa9b: mov r13, rax
    r13 = v5001;

    // 0x140caaa9e: shr r13, 0x20
    r13 = t74;

    // 0x140caaaa2: shr r13, cl
    r13 = t75;

    // 0x140caaaaf: xor rcx, rdx
    rcx = t76;

    // 0x140caaab2: xor r13, rax
    r13 = t77;

    // 0x140caaab5: imul r13, rbx
    r13 = t78;

    // 0x140caaab9: xor r13, r12
    r13 = t79;

    // 0x140caaac6: xor rax, r13
    rax = t80;

    // 0x140caaaea: or rax, rcx
    rax = t81;

    // 0x140caaaed: sete al
    rax = t82;

    // 0x140caaaf0: and al, r10b
    rax = t83;

    // 0x140caab01: mov r8, rdi
    r8 = v4869;

    // 0x140caab04: xor r8, rdx
    r8 = t84;

    // 0x140caab07: imul r8, rdx
    r8 = t85;

    // 0x140caab0b: mov rcx, r8
    rcx = v5154;

    // 0x140caab0e: shr rcx, 0x3c
    rcx = t86;

    // 0x140caab12: mov rbx, r8
    rbx = v5154;

    // 0x140caab15: shr rbx, 0x20
    rbx = t87;

    // 0x140caab19: shr rbx, cl
    rbx = t88;

    // 0x140caab1c: xor rbx, r8
    rbx = t89;

    // 0x140caab1f: imul rbx, rdx
    rbx = t90;

    // 0x140caab23: xor rbx, r12
    rbx = t91;

    // 0x140caab38: sete cl
    rcx = t92;

    // 0x140caab40: mov r10, rcx
    r10 = v5217;

    // 0x140caab51: xor rdi, rax
    rdi = t93;

    // 0x140caab54: imul rdi, rax
    rdi = t94;

    // 0x140caab58: mov rcx, rdi
    rcx = v5246;

    // 0x140caab5b: shr rcx, 0x3c
    rcx = t95;

    // 0x140caab5f: mov r8, rdi
    r8 = v5246;

    // 0x140caab62: shr r8, 0x20
    r8 = t96;

    // 0x140caab66: shr r8, cl
    r8 = t97;

    // 0x140caab69: xor r8, rdi
    r8 = t98;

    // 0x140caab6c: imul r8, rax
    r8 = t99;

    // 0x140caab70: xor r8, r12
    r8 = t100;

    // 0x140caab73: sub r8, r14
    r8 = t101;

    // 0x140caab76: sub r8, qword ptr [rbp - 0x48]
    r8 = v5293;

    // 0x140caab7a: sub r8, r15
    r8 = v5301;

    // 0x140caab7d: sub r8, rsi
    r8 = v5309;

    // 0x140caab8a: add rax, r8
    rax = t102;

    // 0x140caab8d: add rsi, qword ptr [rbp - 0x18]
    rsi = v4512;

    // 0x140caab9b: add rcx, rsi
    rcx = t103;

    // 0x140caaba2: add rcx, rax
    rcx = v5345;

    // 0x140caabaf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3499;

    // 0x140caabb3: mov r10d, edi
    r10 = t104;

    // 0x140caabb6: and r10d, r9d
    r10 = t105;

    // 0x140caabb9: mov eax, edi
    rax = t106;

    // 0x140caabbb: and eax, 0x12c9353
    rax = t107;

    // 0x140caabc0: add eax, eax
    rax = t108;

    // 0x140caabc2: lea edx, [rdi + 0x32c9353]
    rdx = t109;

    // 0x140caabc8: and edx, r9d
    rdx = t110;

    // 0x140caabcb: neg eax
    rax = t111;

    // 0x140caabcd: lea ecx, [rdi + rax]
    rcx = t112;

    // 0x140caabd0: add ecx, 0x32c9353
    rcx = t113;

    // 0x140caabd6: and ecx, r9d
    rcx = t114;

    // 0x140caabd9: mov rsi, rdi
    rsi = v5378;

    // 0x140caabdc: shr rsi, 0x1a
    rsi = t115;

    // 0x140caabe0: mov r8d, esi
    r8 = t116;

    // 0x140caabe3: and r8d, r9d
    r8 = t117;

    // 0x140caabe6: mov rax, rdi
    rax = v5378;

    // 0x140caabe9: shr rax, 0x19
    rax = t118;

    // 0x140caabed: and eax, 0x40fdbd
    rax = t119;

    // 0x140caabf6: seta bl
    rbx = t120;

    // 0x140caabfc: adc esi, 0x2207ede
    rsi = t121;

    // 0x140caac02: mov edx, esi
    rdx = t121;

    // 0x140caac04: sub edx, eax
    rdx = t122;

    // 0x140caac06: sub edx, ebx
    rdx = t123;

    // 0x140caac08: mov r14d, edx
    r14 = t123;

    // 0x140caac0b: shl rdx, 0x1a
    rdx = t124;

    // 0x140caac0f: or rcx, rdx
    rcx = t125;

    // 0x140caac12: and r14d, r9d
    r14 = t126;

    // 0x140caac15: and esi, r9d
    rsi = t127;

    // 0x140caac18: mov r10, rdi
    r10 = v5378;

    // 0x140caac1b: shr r10, 0x34
    r10 = t128;

    // 0x140caac1f: mov rdx, rdi
    rdx = v5378;

    // 0x140caac22: shr rdx, 0x33
    rdx = t129;

    // 0x140caac26: and edx, 0x29d
    rdx = t130;

    // 0x140caac2f: add eax, ebx
    rax = t131;

    // 0x140caac31: sete r9b
    r9 = t132;

    // 0x140caac35: and r9d, ebx
    r9 = t133;

    // 0x140caac3d: seta al
    rax = t134;

    // 0x140caac40: or eax, r9d
    rax = t135;

    // 0x140caac43: add eax, edx
    rax = t136;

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
    r10 = t137;

    // 0x140caacc4: sub r10d, eax
    r10 = t138;

    // 0x140caacd1: and r15, rcx
    r15 = t139;

    // 0x140caacd4: add r10d, 0x94e
    r10 = t140;

    // 0x140caacdb: shl r10, 0x34
    r10 = t141;

    // 0x140caacdf: or r15, r10
    r15 = t142;

    // 0x140caacec: and rdx, rdi
    rdx = t143;

    // 0x140caacef: add rdx, rdx
    rdx = t144;

    // 0x140caacfc: lea rax, [rdi + r10]
    rax = t145;

    // 0x140caad00: mov rcx, rax
    rcx = v5848;

    // 0x140caad03: sub rcx, rdx
    rcx = t146;

    // 0x140caad06: mov r12, rdi
    r12 = v5378;

    // 0x140caad09: shr r12, 0x23
    r12 = t147;

    // 0x140caad0d: shr rdi, 0x22
    rdi = t148;

    // 0x140caad11: and edi, 0x164a7797
    rdi = t149;

    // 0x140caad17: sub r12d, edi
    r12 = t150;

    // 0x140caad1a: sub r9, r15
    r9 = t151;

    // 0x140caad1d: mov rsi, r9
    rsi = v5893;

    // 0x140caad28: add r15, rsi
    r15 = v5822;

    // 0x140caad2b: mov r14, qword ptr [rbp - 0x50]
    r14 = v3849;

    // 0x140caad2f: or r14, qword ptr [rbp - 0x58]
    r14 = t152;

    // 0x140caad3d: mov rdx, rcx
    rdx = v5852;

    // 0x140caad40: and rdx, r8
    rdx = t153;

    // 0x140caad43: mov r13, rdx
    r13 = v5928;

    // 0x140caad46: and rax, r8
    rax = t154;

    // 0x140caad4c: adc r12d, 0
    r12 = t155;

    // 0x140caad50: dec rcx
    rcx = t156;

    // 0x140caad53: and rcx, r8
    rcx = t157;

    // 0x140caad5b: setne dl
    rdx = t158;

    // 0x140caad61: sbb r12d, 0
    r12 = t159;

    // 0x140caad6f: mov r10, qword ptr [rbp - 0x68]
    r10 = v4365;

    // 0x140caad7b: lea eax, [r12 + 0x1b253bcb]
    rax = t160;

    // 0x140caad8a: add r12d, edx
    r12 = t161;

    // 0x140caad8d: or eax, 0x1ff
    rax = t162;

    // 0x140caad92: mov rdx, r13
    rdx = v5935;

    // 0x140caad9f: sbb r12d, eax
    r12 = t163;

    // 0x140caada2: mov rax, qword ptr [rbp - 0xc8]
    rax = v4459;

    // 0x140caada9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4533;

    // 0x140caadb4: add r12d, 0x1b253dca
    r12 = t164;

    // 0x140caadbb: shl r12, 0x23
    r12 = t165;

    // 0x140caadbf: or r12, rdx
    r12 = t166;

    // 0x140caadc2: mov rax, r12
    rax = v6109;

    // 0x140caadc5: sub rax, r15
    rax = t167;

    // 0x140caadc8: imul rax, r14
    rax = t168;

    // 0x140caadd0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2807;

    // 0x140caaddd: mov rdx, rbx
    rdx = v5767;

    // 0x140caade3: add rsi, rax
    rsi = v6126;

    // 0x140caade6: sub r9, rsi
    r9 = t169;

    // 0x140caade9: sub rdx, r15
    rdx = t170;

    // 0x140caadec: mov rsi, r13
    rsi = v6091;

    // 0x140caadef: sub rsi, r15
    rsi = t170;

    // 0x140caadf2: lea rcx, [r15 + rax]
    rcx = t171;

    // 0x140caadf6: sub rdx, rax
    rdx = t172;

    // 0x140caadf9: sub rsi, rax
    rsi = t173;

    // 0x140caadfc: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4085;

    // 0x140caae07: add rcx, rdx
    rcx = v6201;

    // 0x140caae0a: sub r9, rdx
    r9 = v6175;

    // 0x140caae0d: sub rsi, rdx
    rsi = v6211;

    // 0x140caae10: mov r15, qword ptr [rbp - 0x78]
    r15 = v4207;

    // 0x140caae18: add rcx, r9
    rcx = v6225;

    // 0x140caae1b: sub rsi, r9
    rsi = v6241;

    // 0x140caae1e: mov rax, qword ptr [rbp - 0x28]
    rax = v5217;

    // 0x140caae22: or rax, qword ptr [rbp - 0x10]
    rax = v5099;

    // 0x140caae2e: add rsi, rcx
    rsi = v6255;

    // 0x140caae31: mov r10, qword ptr [rbp - 0x80]
    r10 = v3921;

    // 0x140caae35: mov rcx, r10
    rcx = v6303;

    // 0x140caae46: mov rax, rcx
    rax = v6307;

    // 0x140caae4c: mov r9, rax
    r9 = v6318;

    // 0x140caae56: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5711;

    // 0x140caae5a: mov rax, qword ptr [rbp - 0xb0]
    rax = v5672;

    // 0x140caae61: sub rcx, rax
    rcx = t174;

    // 0x140caae64: imul rcx, r14
    rcx = t175;

    // 0x140caae68: add rax, rcx
    rax = t176;

    // 0x140caae6b: sub r13, rax
    r13 = t177;

    // 0x140caae6e: mov r14, rax
    r14 = v6345;

    // 0x140caae75: add rcx, r13
    rcx = v6341;

    // 0x140caae78: neg rcx
    rcx = t178;

    // 0x140caae8c: mov rax, r8
    rax = v6387;

    // 0x140caae92: add rax, r9
    rax = v6323;

    // 0x140caaea1: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4850;

    // 0x140caaebb: add rdi, rax
    rdi = v6443;

    // 0x140caaebe: add r9, r9
    r9 = v6436;

    // 0x140caaec1: mov r10, rdi
    r10 = v6445;

    // 0x140caaec4: sub rdi, r9
    rdi = v6445;

    // 0x140caaeca: mov r9, rax
    r9 = v6403;

    // 0x140caaede: mov r11, rax
    r11 = v6403;

    // 0x140caaf15: add r13, r14
    r13 = v6361;

    // 0x140caaf18: mov rax, r9
    rax = v6596;

    // 0x140caaf1b: sub rax, r13
    rax = t179;

    // 0x140caaf1e: sub rax, rcx
    rax = v6613;

    // 0x140caaf21: add r13, rcx
    r13 = v6603;

    // 0x140caaf24: mov r8, qword ptr [rbp - 0x38]
    r8 = v6273;

    // 0x140caaf2c: add r13, rax
    r13 = v6629;

    // 0x140caaf2f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3668;

    // 0x140caaf36: or rdx, qword ptr [rbp - 0x110]
    rdx = t180;

    // 0x140caaf4b: or rdx, qword ptr [rbp - 0x118]
    rdx = t181;

    // 0x140caaf52: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5357;

    // 0x140caaf56: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2673;

    // 0x140caaf65: setne dl
    rdx = t182;

    // 0x140caaf68: or dl, bl
    rdx = t182;

    // 0x140caaf6a: and dl, cl
    rdx = t183;

    // 0x140caaf6c: or rax, qword ptr [rbp - 0x70]
    rax = v2895;

    // 0x140caaf8c: add rcx, r15
    rcx = v6753;

    // 0x140caaf8f: imul rcx, qword ptr [rbp - 0x58]
    rcx = v6755;

    // 0x140caafa8: imul r11, qword ptr [rbp - 0x50]
    r11 = t184;

    // 0x140caafb1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5099;

    // 0x140caafb5: mov r10, qword ptr [rbp - 0x78]
    r10 = v4207;

    // 0x140caafb9: or rcx, r10
    rcx = v6813;

    // 0x140caafbc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5217;

    // 0x140caafc0: or rax, rsi
    rax = v6740;

    // 0x140caafc3: or rax, rcx
    rax = v6824;

    // 0x140caafc6: sub r15, r11
    r15 = t185;

    // 0x140caafd3: add rbx, r15
    rbx = t186;

    // 0x140caafd6: mov r11, qword ptr [rbp - 0x88]
    r11 = v4085;

    // 0x140caafe5: sub r15, rbx
    r15 = v6838;

    // 0x140caaff2: add rbx, r15
    rbx = t187;

    // 0x140caaffd: or rcx, r11
    rcx = v6856;

    // 0x140cab000: movzx r13d, dl
    r13 = t188;

    // 0x140cab004: or r13, rsi
    r13 = v6915;

    // 0x140cab007: or r13, rcx
    r13 = v6917;

    // 0x140cab00a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5685;

    // 0x140cab011: sub rcx, r12
    rcx = t189;

    // 0x140cab014: imul rcx, r13
    rcx = t190;

    // 0x140cab018: add rcx, r12
    rcx = t191;

    // 0x140cab029: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5767;

    // 0x140cab047: or rcx, rdx
    rcx = v7015;

    // 0x140cab04a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5698;

    // 0x140cab051: sub rdx, rcx
    rdx = v7029;

    // 0x140cab054: imul rax, rdx
    rax = v7031;

    // 0x140cab058: add rax, rcx
    rax = v7039;

    // 0x140cab062: mov rax, qword ptr [rbp - 0x80]
    rax = v3921;

    // 0x140cab066: sub r9, rax
    r9 = v6596;

    // 0x140cab06d: add r9, rax
    r9 = v7062;

    // 0x140cab081: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2807;

    // 0x140cab08b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5711;

    // 0x140cab08f: sub rax, rdx
    rax = t192;

    // 0x140cab09c: add rcx, rax
    rcx = t193;

    // 0x140cab09f: imul rcx, qword ptr [rbp - 0x40]
    rcx = t194;

    // 0x140cab0b1: sub rax, rdx
    rax = t195;

    // 0x140cab0b4: sub rax, rcx
    rax = t196;

    // 0x140cab0c1: add r8, rax
    r8 = t197;

    // 0x140cab0c8: add r8, rcx
    r8 = v7126;

    // 0x140cab0dc: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6027;

    // 0x140cab0e3: shl r14, 0x23
    r14 = t198;

    // 0x140cab0e7: add r14, qword ptr [rbp - 0xd8]
    r14 = t199;

    // 0x140cab0ee: mov rbx, r10
    rbx = v6813;

    // 0x140cab0f1: or rbx, r11
    rbx = v6856;

    // 0x140cab0f4: mov rax, qword ptr [rbp - 0x98]
    rax = v5724;

    // 0x140cab109: mov rcx, rdi
    rcx = v7097;

    // 0x140cab11d: mov rdi, rsi
    rdi = v7179;

    // 0x140cab120: sub rdi, rax
    rdi = t200;

    // 0x140cab123: add rdi, r11
    rdi = t201;

    // 0x140cab12c: shr r14, cl
    r14 = t202;

    // 0x140cab12f: add rdi, rdx
    rdi = v7246;

    // 0x140cab132: mov rax, qword ptr [rbp - 0x30]
    rax = v4869;

    // 0x140cab136: sub rax, r14
    rax = t203;

    // 0x140cab139: imul rax, r13
    rax = t204;

    // 0x140cab13d: add rax, r14
    rax = t205;

    // 0x140cab144: mov r12, qword ptr [rbp - 0x20]
    r12 = v5737;

    // 0x140cab148: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5750;

    // 0x140cab14f: sub r10, r12
    r10 = t206;

    // 0x140cab15c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3364;

    // 0x140cab16b: mov r9, r12
    r9 = v7317;

    // 0x140cab16e: add r12, rcx
    r12 = v7317;

    // 0x140cab175: sub r14, r12
    r14 = t207;

    // 0x140cab178: imul r14, qword ptr [rbp - 0x40]
    r14 = t208;

    // 0x140cab17d: mov rax, qword ptr [rbp - 0x68]
    rax = v6013;

    // 0x140cab181: sub rax, r12
    rax = t209;

    // 0x140cab184: sub rax, r14
    rax = t210;

    // 0x140cab18f: add rcx, r14
    rcx = v7370;

    // 0x140cab192: sub r10, rcx
    r10 = t211;

    // 0x140cab195: sub rsi, r12
    rsi = t212;

    // 0x140cab198: add rsi, r11
    rsi = t213;

    // 0x140cab19b: mov r12, qword ptr [rbp - 0x38]
    r12 = v6273;

    // 0x140cab1a3: sub r10, rax
    r10 = v7404;

    // 0x140cab1a6: mov r11, qword ptr [rbp - 0x78]
    r11 = v4207;

    // 0x140cab1ae: sub rsi, r14
    rsi = t214;

    // 0x140cab1b1: sub rsi, rax
    rsi = v7448;

    // 0x140cab1b4: sub rsi, r10
    rsi = v7456;

    // 0x140cab1bb: or r12, r11
    r12 = v7442;

    // 0x140cab1be: mov r11, qword ptr [rbp - 0x18]
    r11 = v5711;

    // 0x140cab1c2: add r11, r8
    r11 = t215;

    // 0x140cab1c5: neg r8
    r8 = t216;

    // 0x140cab1cc: add r8, r11
    r8 = v7485;

    // 0x140cab1cf: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x140cab1e9: add rcx, qword ptr [rbp - 0x98]
    rcx = v5724;

    // 0x140cab1f0: add rdi, rcx
    rdi = v7532;

    // 0x140cab1fe: sub r9, rcx
    r9 = v7341;

    // 0x140cab201: imul r9, r13
    r9 = t217;

    // 0x140cab205: add r9, rcx
    r9 = v7569;

    // 0x140cab210: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7298;

    // 0x140cab21c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7343;

    // 0x140cab220: add rcx, r14
    rcx = t218;

    // 0x140cab223: add rcx, rax
    rcx = v7607;

    // 0x140cab226: add rcx, r10
    rcx = v7615;

    // 0x140cab229: add rsi, rcx
    rsi = v7623;

    // 0x140cab234: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6891;

    // 0x140cab238: sub r15, rcx
    r15 = v6873;

    // 0x140cab245: add rax, r15
    rax = t219;

    // 0x140cab24d: add rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x140cab258: add rdx, qword ptr [rbp - 0x50]
    rdx = t220;

    // 0x140cab25c: add rdx, qword ptr [rbp - 0x10]
    rdx = v7690;

    // 0x140cab260: add rdx, rcx
    rdx = v7698;

    // 0x140cab263: add rdx, rax
    rdx = v7706;

    // 0x140cab270: add rax, rdx
    rax = t221;

    // 0x140cab273: add rax, qword ptr [rbp - 0x48]
    rax = t222;

    // 0x140cab27e: pop rbp
    rbp = v2057;

    // 0x1403b1602: mov rsp, r12
    rsp = v7513;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6295;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6643;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6945;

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
    r9 = v7043;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7076;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7505;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7540;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7573;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7592;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7631;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401def6e: mov rax, rcx
    rax = v7766;

    // 0x1401def71: shl rdx, 0x2c
    rdx = t223;

    // 0x1401def75: or rax, rdx
    rax = t224;

    // 0x1401def82: mov r9, rax
    r9 = v7885;

    // 0x1401def85: imul r9, rdx
    r9 = t225;

    // 0x1401def89: mov r10, r9
    r10 = v7896;

    // 0x1401def8c: shr r10, 0x20
    r10 = t226;

    // 0x1401def90: mov rcx, r9
    rcx = v7896;

    // 0x1401def93: shr rcx, 0x3c
    rcx = t227;

    // 0x1401def97: shr r10, cl
    r10 = t228;

    // 0x1401def9a: xor r10, r9
    r10 = t229;

    // 0x1401def9d: imul r10, rdx
    r10 = t230;

    // 0x1401defa1: xor r10, rax
    r10 = t231;

    // 0x1401defa4: mov bl, byte ptr [r8 + 8]
    rbx = t232;

    // 0x1401defa8: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1401defbb: imul rdx, r10
    rdx = t233;

    // 0x1401defc9: xor rcx, rax
    rcx = t234;

    // 0x1401defcc: xor rcx, rdx
    rcx = t235;

    // 0x1401defd9: imul rax, r10
    rax = t236;

    // 0x1401defe4: sub rdx, rax
    rdx = t237;

    // 0x1401defe7: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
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
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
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
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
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
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001fef2f = t273;
    *(uint8_t*)0x7fff001fef2e = t274;
    *(uint8_t*)0x7fff001fef2d = t275;
    *(uint8_t*)0x7fff001fef2c = t276;
    *(uint8_t*)0x7fff001fef2b = t277;
    *(uint8_t*)0x7fff001fef2a = t278;
    *(uint8_t*)0x7fff001fef29 = t279;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t280;
    *(uint8_t*)0x7fff001fef3e = t281;
    *(uint8_t*)0x7fff001fef3d = t282;
    *(uint8_t*)0x7fff001fef3c = t283;
    *(uint8_t*)0x7fff001fef3b = t284;
    *(uint8_t*)0x7fff001fef3a = t285;
    *(uint8_t*)0x7fff001fef39 = t286;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t287;
    *(uint8_t*)0x7fff001fef46 = t288;
    *(uint8_t*)0x7fff001fef45 = t289;
    *(uint8_t*)0x7fff001fef44 = t290;
    *(uint8_t*)0x7fff001fef43 = t291;
    *(uint8_t*)0x7fff001fef42 = t292;
    *(uint8_t*)0x7fff001fef41 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef97 = t301;
    *(uint8_t*)0x7fff001fef96 = t302;
    *(uint8_t*)0x7fff001fef95 = t303;
    *(uint8_t*)0x7fff001fef94 = t304;
    *(uint8_t*)0x7fff001fef93 = t305;
    *(uint8_t*)0x7fff001fef92 = t306;
    *(uint8_t*)0x7fff001fef91 = t307;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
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
    *(uint8_t*)0x7fff001fefb7 = t315;
    *(uint8_t*)0x7fff001fefb6 = t316;
    *(uint8_t*)0x7fff001fefb5 = t317;
    *(uint8_t*)0x7fff001fefb4 = t318;
    *(uint8_t*)0x7fff001fefb3 = t319;
    *(uint8_t*)0x7fff001fefb2 = t320;
    *(uint8_t*)0x7fff001fefb1 = t321;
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

    // 0x140400c58: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c3ca56: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c3ca67: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9a;
    *(uint8_t*)0x7fff001fefde = 0xf4;
    *(uint8_t*)0x7fff001fefdd = 0x76;
    *(uint8_t*)0x7fff001fefdc = 0x3f;
    *(uint8_t*)0x7fff001fefdb = 0x58;
    *(uint8_t*)0x7fff001fefda = 0x1;
    *(uint8_t*)0x7fff001fefd9 = 0x7e;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140caa31e: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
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
    *(bytes<0>*)<sym> = 0xa51cf9df19783152;

    // 0x140caa367: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x140caa377: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf78d932b6a925ab2;

    // 0x140caa37e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2865;

    // 0x140caa38f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf78d932b6a925ab1;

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
    *(bytes<0>*)<sym> = 0x54eda4c08d845394;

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
    *(uint8_t*)0x7fff001fed27 = t322;
    *(uint8_t*)0x7fff001fed26 = t323;
    *(uint8_t*)0x7fff001fed25 = t324;
    *(uint8_t*)0x7fff001fed24 = t325;
    *(uint8_t*)0x7fff001fed23 = t326;
    *(uint8_t*)0x7fff001fed22 = t327;
    *(uint8_t*)0x7fff001fed21 = t328;
    *(uint64_t*)0x7fff001fed20 = v3539;

    // 0x140caa5dd: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t329;
    *(uint8_t*)0x7fff001fed1e = t330;
    *(uint8_t*)0x7fff001fed1d = t331;
    *(uint8_t*)0x7fff001fed1c = t332;
    *(uint8_t*)0x7fff001fed1b = t333;
    *(uint8_t*)0x7fff001fed1a = t334;
    *(uint8_t*)0x7fff001fed19 = t335;
    *(uint64_t*)0x7fff001fed18 = v3577;

    // 0x140caa5f1: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t336;
    *(uint8_t*)0x7fff001fedfe = t337;
    *(uint8_t*)0x7fff001fedfd = t338;
    *(uint8_t*)0x7fff001fedfc = t339;
    *(uint8_t*)0x7fff001fedfb = t340;
    *(uint8_t*)0x7fff001fedfa = t341;
    *(uint8_t*)0x7fff001fedf9 = t342;
    *(uint64_t*)0x7fff001fedf8 = v3499;

    // 0x140caa627: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t343;
    *(uint8_t*)0x7fff001fed2e = t344;
    *(uint8_t*)0x7fff001fed2d = t345;
    *(uint8_t*)0x7fff001fed2c = t346;
    *(uint8_t*)0x7fff001fed2b = t347;
    *(uint8_t*)0x7fff001fed2a = t348;
    *(uint8_t*)0x7fff001fed29 = t349;
    *(uint64_t*)0x7fff001fed28 = v3668;

    // 0x140caa632: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3021;

    // 0x140caa64c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3722;

    // 0x140caa6a5: and esi, r12d
    *(bytes<0>*)<sym> = t350;

    // 0x140caa6a8: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t351;
    *(uint8_t*)0x7fff001fede6 = t352;
    *(uint8_t*)0x7fff001fede5 = t353;
    *(uint8_t*)0x7fff001fede4 = t354;
    *(uint8_t*)0x7fff001fede3 = t355;
    *(uint8_t*)0x7fff001fede2 = t356;
    *(uint8_t*)0x7fff001fede1 = t357;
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
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xed;
    *(uint64_t*)0x7fff001fed68 = v4459;

    // 0x140caa8d7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t358;
    *(uint8_t*)0x7fff001fee1e = t359;
    *(uint8_t*)0x7fff001fee1d = t360;
    *(uint8_t*)0x7fff001fee1c = t361;
    *(uint8_t*)0x7fff001fee1b = t362;
    *(uint8_t*)0x7fff001fee1a = t363;
    *(uint8_t*)0x7fff001fee19 = t364;
    *(uint64_t*)0x7fff001fee18 = v4512;

    // 0x140caa8e3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4533;

    // 0x140caa901: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x54eda4c08d845393;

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
    *(uint8_t*)0x7fff001fed97 = 0x9a;
    *(uint8_t*)0x7fff001fed96 = 0xf4;
    *(uint8_t*)0x7fff001fed95 = 0x76;
    *(uint8_t*)0x7fff001fed94 = 0x3f;
    *(uint8_t*)0x7fff001fed93 = 0x58;
    *(uint8_t*)0x7fff001fed92 = 0x1;
    *(uint8_t*)0x7fff001fed91 = 0x7e;
    *(uint64_t*)0x7fff001fed90 = v2807;

    // 0x140caaad6: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xfc;

    // 0x140caaae2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5099;

    // 0x140caaafd: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t365;
    *(uint8_t*)0x7fff001fee06 = t366;
    *(uint8_t*)0x7fff001fee05 = t367;
    *(uint8_t*)0x7fff001fee04 = t368;
    *(uint8_t*)0x7fff001fee03 = t369;
    *(uint8_t*)0x7fff001fee02 = t370;
    *(uint8_t*)0x7fff001fee01 = t371;
    *(uint64_t*)0x7fff001fee00 = v4869;

    // 0x140caab30: cmp rbx, rcx
    *(bytes<0>*)<sym> = t372;

    // 0x140caab43: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5217;

    // 0x140caaba5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t373;
    *(uint8_t*)0x7fff001fedee = t374;
    *(uint8_t*)0x7fff001feded = t375;
    *(uint8_t*)0x7fff001fedec = t376;
    *(uint8_t*)0x7fff001fedeb = t377;
    *(uint8_t*)0x7fff001fedea = t378;
    *(uint8_t*)0x7fff001fede9 = t379;
    *(uint64_t*)0x7fff001fede8 = v5357;

    // 0x140caabb3: mov r10d, edi
    *(bytes<0>*)<sym> = t380;

    // 0x140caabb6: and r10d, r9d
    *(bytes<0>*)<sym> = t381;

    // 0x140caabb9: mov eax, edi
    *(bytes<0>*)<sym> = t380;

    // 0x140caabbb: and eax, 0x12c9353
    *(bytes<0>*)<sym> = t382;

    // 0x140caabc0: add eax, eax
    *(bytes<0>*)<sym> = t383;

    // 0x140caabc2: lea edx, [rdi + 0x32c9353]
    *(bytes<0>*)<sym> = t384;

    // 0x140caabc8: and edx, r9d
    *(bytes<0>*)<sym> = t385;

    // 0x140caabcb: neg eax
    *(bytes<0>*)<sym> = t386;

    // 0x140caabcd: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t387;

    // 0x140caabd0: add ecx, 0x32c9353
    *(bytes<0>*)<sym> = t388;

    // 0x140caabd6: and ecx, r9d
    *(bytes<0>*)<sym> = t389;

    // 0x140caabe0: mov r8d, esi
    *(bytes<0>*)<sym> = t390;

    // 0x140caabe3: and r8d, r9d
    *(bytes<0>*)<sym> = t391;

    // 0x140caabed: and eax, 0x40fdbd
    *(bytes<0>*)<sym> = t392;

    // 0x140caabf4: cmp ecx, edx
    *(bytes<0>*)<sym> = t393;

    // 0x140caabf9: cmp edx, r10d
    *(bytes<0>*)<sym> = t394;

    // 0x140caabfc: adc esi, 0x2207ede
    *(bytes<0>*)<sym> = t395;

    // 0x140caac04: sub edx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x140caac06: sub edx, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x140caac12: and r14d, r9d
    *(bytes<0>*)<sym> = t398;

    // 0x140caac15: and esi, r9d
    *(bytes<0>*)<sym> = t399;

    // 0x140caac26: and edx, 0x29d
    *(bytes<0>*)<sym> = t400;

    // 0x140caac2f: add eax, ebx
    *(bytes<0>*)<sym> = t401;

    // 0x140caac35: and r9d, ebx
    *(bytes<0>*)<sym> = t402;

    // 0x140caac3a: cmp r14d, esi
    *(bytes<0>*)<sym> = t403;

    // 0x140caac40: or eax, r9d
    *(bytes<0>*)<sym> = t404;

    // 0x140caac43: add eax, edx
    *(bytes<0>*)<sym> = t405;

    // 0x140caac45: cmp esi, r8d
    *(bytes<0>*)<sym> = t406;

    // 0x140caac54: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t407;
    *(uint8_t*)0x7fff001fed86 = t408;
    *(uint8_t*)0x7fff001fed85 = t409;
    *(uint8_t*)0x7fff001fed84 = t410;
    *(uint8_t*)0x7fff001fed83 = t411;
    *(uint8_t*)0x7fff001fed82 = t412;
    *(uint8_t*)0x7fff001fed81 = t413;
    *(uint64_t*)0x7fff001fed80 = v5672;

    // 0x140caac5f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t414;
    *(uint8_t*)0x7fff001fed4e = t415;
    *(uint8_t*)0x7fff001fed4d = t416;
    *(uint8_t*)0x7fff001fed4c = t417;
    *(uint8_t*)0x7fff001fed4b = t418;
    *(uint8_t*)0x7fff001fed4a = t419;
    *(uint8_t*)0x7fff001fed49 = t420;
    *(uint64_t*)0x7fff001fed48 = v5685;

    // 0x140caac6d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t421;
    *(uint8_t*)0x7fff001fed46 = t422;
    *(uint8_t*)0x7fff001fed45 = t423;
    *(uint8_t*)0x7fff001fed44 = t424;
    *(uint8_t*)0x7fff001fed43 = t425;
    *(uint8_t*)0x7fff001fed42 = t426;
    *(uint8_t*)0x7fff001fed41 = t427;
    *(uint64_t*)0x7fff001fed40 = v5698;

    // 0x140caac7b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t428;
    *(uint8_t*)0x7fff001fee1e = t429;
    *(uint8_t*)0x7fff001fee1d = t430;
    *(uint8_t*)0x7fff001fee1c = t431;
    *(uint8_t*)0x7fff001fee1b = t432;
    *(uint8_t*)0x7fff001fee1a = t433;
    *(uint8_t*)0x7fff001fee19 = t434;
    *(uint64_t*)0x7fff001fee18 = v5711;

    // 0x140caac86: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t435;
    *(uint8_t*)0x7fff001fed9e = t436;
    *(uint8_t*)0x7fff001fed9d = t437;
    *(uint8_t*)0x7fff001fed9c = t438;
    *(uint8_t*)0x7fff001fed9b = t439;
    *(uint8_t*)0x7fff001fed9a = t440;
    *(uint8_t*)0x7fff001fed99 = t441;
    *(uint64_t*)0x7fff001fed98 = v5724;

    // 0x140caac94: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t442;
    *(uint8_t*)0x7fff001fee16 = t443;
    *(uint8_t*)0x7fff001fee15 = t444;
    *(uint8_t*)0x7fff001fee14 = t445;
    *(uint8_t*)0x7fff001fee13 = t446;
    *(uint8_t*)0x7fff001fee12 = t447;
    *(uint8_t*)0x7fff001fee11 = t448;
    *(uint64_t*)0x7fff001fee10 = v5737;

    // 0x140caac9f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t449;
    *(uint8_t*)0x7fff001fed3e = t450;
    *(uint8_t*)0x7fff001fed3d = t451;
    *(uint8_t*)0x7fff001fed3c = t452;
    *(uint8_t*)0x7fff001fed3b = t453;
    *(uint8_t*)0x7fff001fed3a = t454;
    *(uint8_t*)0x7fff001fed39 = t455;
    *(uint64_t*)0x7fff001fed38 = v5750;

    // 0x140caacb8: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5767;

    // 0x140caacc4: sub r10d, eax
    *(bytes<0>*)<sym> = t456;

    // 0x140caacd4: add r10d, 0x94e
    *(bytes<0>*)<sym> = t457;

    // 0x140caad11: and edi, 0x164a7797
    *(bytes<0>*)<sym> = t458;

    // 0x140caad17: sub r12d, edi
    *(bytes<0>*)<sym> = t459;

    // 0x140caad49: cmp rax, r10
    *(bytes<0>*)<sym> = t460;

    // 0x140caad4c: adc r12d, 0
    *(bytes<0>*)<sym> = t461;

    // 0x140caad58: cmp rcx, r8
    *(bytes<0>*)<sym> = t462;

    // 0x140caad5e: cmp rax, r13
    *(bytes<0>*)<sym> = t463;

    // 0x140caad61: sbb r12d, 0
    *(bytes<0>*)<sym> = t464;

    // 0x140caad77: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6013;

    // 0x140caad7b: lea eax, [r12 + 0x1b253bcb]
    *(bytes<0>*)<sym> = t465;

    // 0x140caad83: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t466;
    *(uint8_t*)0x7fff001fed56 = t467;
    *(uint8_t*)0x7fff001fed55 = t468;
    *(uint8_t*)0x7fff001fed54 = t469;
    *(uint8_t*)0x7fff001fed53 = t470;
    *(uint8_t*)0x7fff001fed52 = t471;
    *(uint8_t*)0x7fff001fed51 = t472;
    *(uint64_t*)0x7fff001fed50 = v6027;

    // 0x140caad8a: add r12d, edx
    *(bytes<0>*)<sym> = t473;

    // 0x140caad8d: or eax, 0x1ff
    *(bytes<0>*)<sym> = t474;

    // 0x140caad95: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t475;
    *(uint8_t*)0x7fff001fed5e = t476;
    *(uint8_t*)0x7fff001fed5d = t477;
    *(uint8_t*)0x7fff001fed5c = t478;
    *(uint8_t*)0x7fff001fed5b = t479;
    *(uint8_t*)0x7fff001fed5a = t480;
    *(uint8_t*)0x7fff001fed59 = t481;
    *(uint64_t*)0x7fff001fed58 = v5935;

    // 0x140caad9c: cmp rcx, r13
    *(bytes<0>*)<sym> = t482;

    // 0x140caad9f: sbb r12d, eax
    *(bytes<0>*)<sym> = t483;

    // 0x140caadb4: add r12d, 0x1b253dca
    *(bytes<0>*)<sym> = t484;

    // 0x140caadcc: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t485;
    *(uint8_t*)0x7fff001fedf6 = t486;
    *(uint8_t*)0x7fff001fedf5 = t487;
    *(uint8_t*)0x7fff001fedf4 = t488;
    *(uint8_t*)0x7fff001fedf3 = t489;
    *(uint8_t*)0x7fff001fedf2 = t490;
    *(uint8_t*)0x7fff001fedf1 = t491;
    *(uint64_t*)0x7fff001fedf0 = v5917;

    // 0x140caae26: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6273;

    // 0x140caaea8: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xef;
    *(uint64_t*)0x7fff001ff008 = v6421;

    // 0x140caaef5: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140caaefd: cmp r10, r11
    *(bytes<0>*)<sym> = v6505;

    // 0x140caaf5a: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t492;
    *(uint8_t*)0x7fff001fee46 = t493;
    *(uint8_t*)0x7fff001fee45 = t494;
    *(uint8_t*)0x7fff001fee44 = t495;
    *(uint8_t*)0x7fff001fee43 = t496;
    *(uint8_t*)0x7fff001fee42 = t497;
    *(uint8_t*)0x7fff001fee41 = t498;
    *(uint64_t*)0x7fff001fee40 = v6687;

    // 0x140caaf5d: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t499;
    *(uint8_t*)0x7fff001fee4e = t500;
    *(uint8_t*)0x7fff001fee4d = t501;
    *(uint8_t*)0x7fff001fee4c = t502;
    *(uint8_t*)0x7fff001fee4b = t503;
    *(uint8_t*)0x7fff001fee4a = t504;
    *(uint8_t*)0x7fff001fee49 = t505;
    *(uint64_t*)0x7fff001fee48 = v6295;

    // 0x140caaf61: mov qword ptr [rdi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t506;
    *(uint8_t*)0x7fff001fee76 = t507;
    *(uint8_t*)0x7fff001fee75 = t508;
    *(uint8_t*)0x7fff001fee74 = t509;
    *(uint8_t*)0x7fff001fee73 = t510;
    *(uint8_t*)0x7fff001fee72 = t511;
    *(uint8_t*)0x7fff001fee71 = t512;
    *(uint64_t*)0x7fff001fee70 = v6643;

    // 0x140caaf94: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x7c;
    *(uint8_t*)0x7fff001fedde = 0xa2;
    *(uint8_t*)0x7fff001feddd = 0x82;
    *(uint8_t*)0x7fff001feddc = 0x58;
    *(uint8_t*)0x7fff001feddb = 0x97;
    *(uint8_t*)0x7fff001fedda = 0x6a;
    *(uint8_t*)0x7fff001fedd9 = 0xa1;
    *(uint64_t*)0x7fff001fedd8 = v6763;

    // 0x140caafad: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t513;
    *(uint8_t*)0x7fff001fede6 = t514;
    *(uint8_t*)0x7fff001fede5 = t515;
    *(uint8_t*)0x7fff001fede4 = t516;
    *(uint8_t*)0x7fff001fede3 = t517;
    *(uint8_t*)0x7fff001fede2 = t518;
    *(uint8_t*)0x7fff001fede1 = t519;
    *(uint64_t*)0x7fff001fede0 = v6796;

    // 0x140caafe1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6858;

    // 0x140caaff9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6891;

    // 0x140cab000: movzx r13d, dl
    *(bytes<0>*)<sym> = t520;
    *(bytes<0>*)<sym> = t521;

    // 0x140cab01b: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t522;
    *(uint8_t*)0x7fff001fee96 = t523;
    *(uint8_t*)0x7fff001fee95 = t524;
    *(uint8_t*)0x7fff001fee94 = t525;
    *(uint8_t*)0x7fff001fee93 = t526;
    *(uint8_t*)0x7fff001fee92 = t527;
    *(uint8_t*)0x7fff001fee91 = t528;
    *(uint64_t*)0x7fff001fee90 = v6945;

    // 0x140cab05b: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t529;
    *(uint8_t*)0x7fff001fef2e = t530;
    *(uint8_t*)0x7fff001fef2d = t531;
    *(uint8_t*)0x7fff001fef2c = t532;
    *(uint8_t*)0x7fff001fef2b = t533;
    *(uint8_t*)0x7fff001fef2a = t534;
    *(uint8_t*)0x7fff001fef29 = t535;
    *(uint64_t*)0x7fff001fef28 = v7043;

    // 0x140cab070: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7076;

    // 0x140cab140: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t536;
    *(uint8_t*)0x7fff001fee06 = t537;
    *(uint8_t*)0x7fff001fee05 = t538;
    *(uint8_t*)0x7fff001fee04 = t539;
    *(uint8_t*)0x7fff001fee03 = t540;
    *(uint8_t*)0x7fff001fee02 = t541;
    *(uint8_t*)0x7fff001fee01 = t542;
    *(uint64_t*)0x7fff001fee00 = v7298;

    // 0x140cab171: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t543;
    *(uint8_t*)0x7fff001fee16 = t544;
    *(uint8_t*)0x7fff001fee15 = t545;
    *(uint8_t*)0x7fff001fee14 = t546;
    *(uint8_t*)0x7fff001fee13 = t547;
    *(uint8_t*)0x7fff001fee12 = t548;
    *(uint8_t*)0x7fff001fee11 = t549;
    *(uint64_t*)0x7fff001fee10 = v7343;

    // 0x140cab1d3: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t550;
    *(uint8_t*)0x7fff001fef46 = t551;
    *(uint8_t*)0x7fff001fef45 = t552;
    *(uint8_t*)0x7fff001fef44 = t553;
    *(uint8_t*)0x7fff001fef43 = t554;
    *(uint8_t*)0x7fff001fef42 = t555;
    *(uint8_t*)0x7fff001fef41 = t556;
    *(uint64_t*)0x7fff001fef40 = v7505;

    // 0x140cab1f3: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t557;
    *(uint8_t*)0x7fff001fef66 = t558;
    *(uint8_t*)0x7fff001fef65 = t559;
    *(uint8_t*)0x7fff001fef64 = t560;
    *(uint8_t*)0x7fff001fef63 = t561;
    *(uint8_t*)0x7fff001fef62 = t562;
    *(uint8_t*)0x7fff001fef61 = t563;
    *(uint64_t*)0x7fff001fef60 = v7540;

    // 0x140cab208: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t564;
    *(uint8_t*)0x7fff001fef96 = t565;
    *(uint8_t*)0x7fff001fef95 = t566;
    *(uint8_t*)0x7fff001fef94 = t567;
    *(uint8_t*)0x7fff001fef93 = t568;
    *(uint8_t*)0x7fff001fef92 = t569;
    *(uint8_t*)0x7fff001fef91 = t570;
    *(uint64_t*)0x7fff001fef90 = v7573;

    // 0x140cab214: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t571;
    *(uint8_t*)0x7fff001fef9e = t572;
    *(uint8_t*)0x7fff001fef9d = t573;
    *(uint8_t*)0x7fff001fef9c = t574;
    *(uint8_t*)0x7fff001fef9b = t575;
    *(uint8_t*)0x7fff001fef9a = t576;
    *(uint8_t*)0x7fff001fef99 = t577;
    *(uint64_t*)0x7fff001fef98 = v7592;

    // 0x140cab22c: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t578;
    *(uint8_t*)0x7fff001fefb6 = t579;
    *(uint8_t*)0x7fff001fefb5 = t580;
    *(uint8_t*)0x7fff001fefb4 = t581;
    *(uint8_t*)0x7fff001fefb3 = t582;
    *(uint8_t*)0x7fff001fefb2 = t583;
    *(uint8_t*)0x7fff001fefb1 = t584;
    *(uint64_t*)0x7fff001fefb0 = v7631;

    // 0x1403b1605: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x1403b160a;

    // 0x1403b1612: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x1403b1616;

    // 0x1401def68: push rsi
    *(uint8_t*)0x7fff001feff7 = t585;
    *(uint8_t*)0x7fff001feff6 = t586;
    *(uint8_t*)0x7fff001feff5 = t587;
    *(uint8_t*)0x7fff001feff4 = t588;
    *(uint8_t*)0x7fff001feff3 = t589;
    *(uint8_t*)0x7fff001feff2 = t590;
    *(uint8_t*)0x7fff001feff1 = t591;
    *(uint64_t*)0x7fff001feff0 = v7786;

    // 0x1401def69: push rbx
    *(uint8_t*)0x7fff001fefef = t592;
    *(uint8_t*)0x7fff001fefee = t593;
    *(uint8_t*)0x7fff001fefed = t594;
    *(uint8_t*)0x7fff001fefec = t595;
    *(uint8_t*)0x7fff001fefeb = t596;
    *(uint8_t*)0x7fff001fefea = t597;
    *(uint8_t*)0x7fff001fefe9 = t598;
    *(uint64_t*)0x7fff001fefe8 = v7816;

    // 0x1401defe7: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1d;
    *(uint8_t*)0x7fff001fefb9 = 0xef;
    *(uint64_t*)0x7fff001fefb8 = 0x1401defe9;

    // 0x688606a062fda998: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t599;
    *(uint8_t*)0x9e17a9998b1fc430 = t599;

    // 0x688606a062fda99a: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t600;
    *(uint8_t*)0x9e17a9998b1fc430 = t600;

    // 0x688606a062fda99c: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t601;
    *(uint8_t*)0x9e17a9998b1fc430 = t601;

    // 0x688606a062fda99e: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t602;
    *(uint8_t*)0x9e17a9998b1fc430 = t602;

    // 0x688606a062fda9a0: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t603;
    *(uint8_t*)0x9e17a9998b1fc430 = t603;

    // 0x688606a062fda9a2: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t604;
    *(uint8_t*)0x9e17a9998b1fc430 = t604;

    // 0x688606a062fda9a4: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t605;
    *(uint8_t*)0x9e17a9998b1fc430 = t605;

    // 0x688606a062fda9a6: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t606;
    *(uint8_t*)0x9e17a9998b1fc430 = t606;

    // 0x688606a062fda9a8: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t607;
    *(uint8_t*)0x9e17a9998b1fc430 = t607;

    // 0x688606a062fda9aa: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t608;
    *(uint8_t*)0x9e17a9998b1fc430 = t608;

    // 0x688606a062fda9ac: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t609;
    *(uint8_t*)0x9e17a9998b1fc430 = t609;

    // 0x688606a062fda9ae: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t610;
    *(uint8_t*)0x9e17a9998b1fc430 = t610;

    // 0x688606a062fda9b0: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t611;
    *(uint8_t*)0x9e17a9998b1fc430 = t611;

    // 0x688606a062fda9b2: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t612;
    *(uint8_t*)0x9e17a9998b1fc430 = t612;

    // 0x688606a062fda9b4: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t613;
    *(uint8_t*)0x9e17a9998b1fc430 = t613;

    // 0x688606a062fda9b6: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t614;
    *(uint8_t*)0x9e17a9998b1fc430 = t614;

    // 0x688606a062fda9b8: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t615;
    *(uint8_t*)0x9e17a9998b1fc430 = t615;

    // 0x688606a062fda9ba: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t616;
    *(uint8_t*)0x9e17a9998b1fc430 = t616;

    // 0x688606a062fda9bc: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t617;
    *(uint8_t*)0x9e17a9998b1fc430 = t617;

    // 0x688606a062fda9be: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t618;
    *(uint8_t*)0x9e17a9998b1fc430 = t618;

    // 0x688606a062fda9c0: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t619;
    *(uint8_t*)0x9e17a9998b1fc430 = t619;

    // 0x688606a062fda9c2: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t620;
    *(uint8_t*)0x9e17a9998b1fc430 = t620;

    // 0x688606a062fda9c4: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t621;
    *(uint8_t*)0x9e17a9998b1fc430 = t621;

    // 0x688606a062fda9c6: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t622;
    *(uint8_t*)0x9e17a9998b1fc430 = t622;

    // 0x688606a062fda9c8: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t623;
    *(uint8_t*)0x9e17a9998b1fc430 = t623;

    // 0x688606a062fda9ca: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t624;
    *(uint8_t*)0x9e17a9998b1fc430 = t624;

    // 0x688606a062fda9cc: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t625;
    *(uint8_t*)0x9e17a9998b1fc430 = t625;

    // 0x688606a062fda9ce: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t626;
    *(uint8_t*)0x9e17a9998b1fc430 = t626;

    // 0x688606a062fda9d0: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t627;
    *(uint8_t*)0x9e17a9998b1fc430 = t627;

    // 0x688606a062fda9d2: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t628;
    *(uint8_t*)0x9e17a9998b1fc430 = t628;

    // 0x688606a062fda9d4: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t629;
    *(uint8_t*)0x9e17a9998b1fc430 = t629;

    // 0x688606a062fda9d6: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t630;
    *(uint8_t*)0x9e17a9998b1fc430 = t630;

    // 0x688606a062fda9d8: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t631;
    *(uint8_t*)0x9e17a9998b1fc430 = t631;

    // 0x688606a062fda9da: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t632;
    *(uint8_t*)0x9e17a9998b1fc430 = t632;

    // 0x688606a062fda9dc: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t633;
    *(uint8_t*)0x9e17a9998b1fc430 = t633;

    // 0x688606a062fda9de: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t634;
    *(uint8_t*)0x9e17a9998b1fc430 = t634;

    // 0x688606a062fda9e0: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t635;
    *(uint8_t*)0x9e17a9998b1fc430 = t635;

    // 0x688606a062fda9e2: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t636;
    *(uint8_t*)0x9e17a9998b1fc430 = t636;

    // 0x688606a062fda9e4: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t637;
    *(uint8_t*)0x9e17a9998b1fc430 = t637;

    // 0x688606a062fda9e6: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t638;
    *(uint8_t*)0x9e17a9998b1fc430 = t638;

    // 0x688606a062fda9e8: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t639;
    *(uint8_t*)0x9e17a9998b1fc430 = t639;

    // 0x688606a062fda9ea: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t640;
    *(uint8_t*)0x9e17a9998b1fc430 = t640;

    // 0x688606a062fda9ec: add byte ptr [rax], al
    *(uint8_t*)0x9e17a9998b1fc430 = t641;
    *(uint8_t*)0x9e17a9998b1fc430 = t641;
```
