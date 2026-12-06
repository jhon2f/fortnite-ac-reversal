# Devirtualized pseudocode — chain bdll_1803a25d0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a25d0` |
| seed | `0x3b3f76101910d4d5` |
| insns_emulated | `3303` |
| expected_insns | `886` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfcf12340855bc380` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 878 |
| raw mem_writes | 5798 |
| stmts after lifting | 2138 |
| constant-only writes before fold | 1073 |
| constant-only writes after fold  | 1073 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 513 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x56b3ccb247ff5cb4
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xfcf12340855bc382
```

## CSE common sub-expressions

```
    t1 = (v3253 - v3104)
    t2 = (v3314 + v3307)
    t3 = (v3322 - v3176)
    t4 = (v3338 + v3330)
    t5 = (v3348 + v3356)
    t6 = (v3112 - v3240)
    t7 = (v3533 ^ v3531)
    t8 = (v3535 * v3531)
    t9 = (v3546 >> 0x3c)
   t10 = (v3555 >> 0x20)
   t11 = (v3557 >> (zext<64>(extract<7:0>(v3548)) & 0x3f))
   t12 = (v3573 ^ v3571)
   t13 = (v3575 * v3571)
   t14 = (v3586 >> 0x3c)
   t15 = (v3595 >> 0x20)
   t16 = (v3597 >> (zext<64>(extract<7:0>(v3588)) & 0x3f))
   t17 = (v3564 ^ v3542)
   t18 = (v3604 ^ v3582)
   t19 = (v3618 * v3571)
   t20 = (v3611 * v3531)
   t21 = (v3629 ^ v3625)
   t22 = (v3640 + v3633)
   t23 = (v3652 ^ v3650)
   t24 = (v3654 * v3650)
   t25 = (v3665 >> 0x3c)
   t26 = (v3674 >> 0x20)
   t27 = (v3676 >> (zext<64>(extract<7:0>(v3667)) & 0x3f))
   t28 = (v3683 ^ v3661)
   t29 = (v3690 * v3650)
   t30 = (v3697 ^ v3625)
   t31 = (v3708 ^ v3701)
   t32 = (v3719 ^ v3717)
   t33 = (v3732 * v3717)
   t34 = (v3743 >> 0x3c)
   t35 = (v3763 >> 0x20)
   t36 = (v3765 >> (zext<64>(extract<7:0>(v3745)) & 0x3f))
   t37 = (v3772 ^ v3739)
   t38 = (v3779 * v3717)
   t39 = (v3786 ^ v3625)
   t40 = (v3797 ^ v3790)
   t41 = (v3799 | v3710)
   t42 = concat(0x0, ((v3818 == 1) ? 0x1 : 0x0))
   t43 = (v3225 ^ v3822)
   t44 = (v3824 * v3822)
   t45 = (v3835 >> 0x3c)
   t46 = (v3844 >> 0x20)
   t47 = (v3846 >> (zext<64>(extract<7:0>(v3837)) & 0x3f))
   t48 = (v3853 ^ v3831)
   t49 = (v3860 * v3822)
   t50 = (v3867 ^ v3625)
   t51 = concat(0x0, ((v3886 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3892)
   t53 = (v3642 * v3900)
   t54 = (v4034 - v4019)
   t55 = (v4057 + v4019)
   t56 = (v4459 - v4451)
   t57 = (v4469 + v4461)
   t58 = (v4483 ^ v4479)
   t59 = (v4485 * v4479)
   t60 = (v4496 >> 0x3c)
   t61 = (v4505 >> 0x20)
   t62 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
   t63 = (v4514 ^ v4492)
   t64 = (v4535 * v4479)
   t65 = (v4546 ^ v4550)
   t66 = (v4552 * v4550)
   t67 = (v4563 >> 0x3c)
   t68 = (v4572 >> 0x20)
   t69 = (v4574 >> (zext<64>(extract<7:0>(v4565)) & 0x3f))
   t70 = (v4581 ^ v4559)
   t71 = (v4588 * v4550)
   t72 = (v4542 ^ v4595)
   t73 = (v4606 ^ v4599)
   t74 = (v4617 ^ v4615)
   t75 = (v4619 * v4615)
   t76 = (v4630 >> 0x3c)
   t77 = (v4639 >> 0x20)
   t78 = (v4641 >> (zext<64>(extract<7:0>(v4632)) & 0x3f))
   t79 = (v4648 ^ v4626)
   t80 = (v4655 * v4615)
   t81 = (v4662 ^ v4595)
   t82 = (v4675 ^ v4673)
   t83 = (v4679 * v4673)
   t84 = (v4690 >> 0x3c)
   t85 = (v4699 >> 0x20)
   t86 = (v4701 >> (zext<64>(extract<7:0>(v4692)) & 0x3f))
   t87 = (v4715 ^ v4666)
   t88 = (v4717 | v4608)
   t89 = (v4708 ^ v4686)
   t90 = (v4731 * v4673)
   t91 = (v4738 ^ v4595)
   t92 = (v4749 ^ v4742)
   t93 = (v4771 - v4533)
   t94 = (v4751 | v4724)
   t95 = concat(0x0, ((v4810 == 1) ? 0x1 : 0x0))
   t96 = (v4816 ^ v4814)
   t97 = (v4818 * v4814)
   t98 = (v4829 >> 0x3c)
   t99 = (v4838 >> 0x20)
  t100 = (v4840 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
  t101 = (v4847 ^ v4825)
  t102 = (v4854 * v4814)
  t103 = (v4861 ^ v4595)
  t104 = (v4883 - v4533)
  t105 = (v4885 - v4794)
  t106 = (v4914 + v4906)
  t107 = zext<?>(v5028)
  t108 = (v4916 * v5029)
  t109 = (v4794 + v5047)
  t110 = (v5062 + v4893)
  t111 = (v5072 - v5064)
  t112 = (v5397 - v4533)
  t113 = (v5399 - v4794)
  t114 = (v5407 - v5047)
  t115 = (v5415 - v5095)
  t116 = (v5431 + v5423)
  t117 = (v5064 + v3199)
  t118 = (v5441 + v5095)
  t119 = (v5457 + v5449)
  t120 = zext<?>(v5496)
  t121 = zext<?>(v5499)
  t122 = zext<?>(v5509)
  t123 = zext<?>(v5512)
  t124 = zext<?>(v5520)
  t125 = zext<?>(v5529)
  t126 = zext<?>(v5538)
  t127 = zext<?>(v5546)
  t128 = zext<?>(v5555)
  t129 = zext<?>(v5564)
  t130 = zext<?>(v5573)
  t131 = (v5581 >> 0x17)
  t132 = zext<?>(v5590)
  t133 = zext<?>(v5593)
  t134 = (v5601 >> 0x16)
  t135 = zext<?>(v5610)
  t136 = concat(0x0, (((~(v5627) & ~(v5631)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v5643)
  t138 = zext<?>(v5654)
  t139 = zext<?>(v5663)
  t140 = (v5664 << 0x17)
  t141 = (v5574 | v5674)
  t142 = zext<?>(v5688)
  t143 = zext<?>(v5696)
  t144 = (v5704 >> 0x2e)
  t145 = (v5713 >> 0x2d)
  t146 = zext<?>(v5722)
  t147 = concat(0x0, (((~(v5739) & ~(v5743)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5747)
  t149 = zext<?>(v5755)
  t150 = concat(0x0, ((v5776 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5780)
  t152 = zext<?>(v5788)
  t153 = zext<?>(v5796)
  t154 = zext<?>(v5813)
  t155 = zext<?>(v5822)
  t156 = (v5831 & v5681)
  t157 = zext<?>(v5840)
  t158 = (v5841 << 0x2e)
  t159 = (v5833 | v5849)
  t160 = (v5878 | v5029)
  t161 = concat(extract<63:8>(v5756), 0x1)
  t162 = (v5907 & v5905)
  t163 = (v5909 + v5909)
  t164 = (v5494 + v5905)
  t165 = (v5924 - v5916)
  t166 = (v5926 & v5936)
  t167 = (v5928 & v5936)
  t168 = concat(extract<63:8>(v5756), 0x0)
  t169 = (v5975 - v5856)
  t170 = (v5985 * v5977)
  t171 = (v5991 >> 0x27)
  t172 = (v5494 >> 0x26)
  t173 = zext<?>(v6007)
  t174 = concat(0x0, (((~(v6024) & ~(v6028)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v6032)
  t176 = zext<?>(v6048)
  t177 = zext<?>(v6057)
  t178 = zext<?>(v6066)
  t179 = (v6067 << 0x27)
  t180 = (v6075 | v5945)
  t181 = (v6082 - v5856)
  t182 = (v5856 + v5987)
  t183 = (v6089 - v5987)
  t184 = (v5977 - v5987)
  t185 = (v6097 + v6123)
  t186 = (v6113 - v6123)
  t187 = (v6176 - v6178)
  t188 = (v5968 * v6180)
  t189 = (v6168 - v6178)
  t190 = (v6192 - v6188)
  t191 = (v6180 - v6188)
  t192 = (v6188 + v6178)
  t193 = (v6216 + v6224)
  t194 = (v6208 - v6224)
  t195 = (v6256 + v6178)
  t196 = (v6178 - v6174)
  t197 = (v6280 | v3893)
  t198 = (v6307 | v5880)
  t199 = (v6336 * v6266)
  t200 = (v6380 * v6314)
  t201 = (v6388 + v6368)
  t202 = -(v6392)
  t203 = (v6425 + v6400)
  t204 = (v6258 + v6484)
  t205 = zext<?>(v6585)
  t206 = zext<?>(v6624)
  t207 = zext<?>(v6632)
  t208 = zext<?>(v6637)
  t209 = zext<?>(v6646)
  t210 = (0x13cc + v6662)
  t211 = zext<?>(v6666)
  t212 = (v6681 & v6679)
  t213 = (v6679 & v6664)
  t214 = zext<?>(v6697)
  t215 = (v6491 >> 0x20)
  t216 = zext<?>(v6713)
  t217 = zext<?>(v6722)
  t218 = zext<?>(v6740)
  t219 = zext<?>(v6749)
  t220 = zext<?>(v6762)
  t221 = (v6343 + v6662)
  t222 = (v6787 >> 0x20)
  t223 = (v6662 >> 0x2a)
  t224 = zext<?>(v6872)
  t225 = zext<?>(v6882)
  t226 = zext<?>(v6898)
  t227 = zext<?>(v6906)
  t228 = (v6928 + v4865)
  t229 = zext<?>(v6952)
  t230 = zext<?>(v6965)
  t231 = zext<?>(v6968)
  t232 = zext<?>(v6977)
  t233 = zext<?>(v6986)
  t234 = zext<?>(v6997)
  t235 = zext<?>(v7002)
  t236 = (v6936 >> 0x20)
  t237 = zext<?>(v7060)
  t238 = zext<?>(v7069)
  t239 = zext<?>(v7078)
  t240 = zext<?>(v7091)
  t241 = (v7121 * v7123)
  t242 = (v7129 * v7123)
  t243 = (v7135 + v7131)
  t244 = (v7131 - v7145)
  t245 = (v7149 + v7157)
  t246 = (v7173 + v7165)
  t247 = (v7175 * v5880)
  t248 = (v7165 - v7183)
  t249 = (v7195 + v7187)
  t250 = (v7187 - v7205)
  t251 = (v7209 + v7157)
  t252 = (v7125 + v6914)
  t253 = (v7229 + v7145)
  t254 = (v7245 + v7183)
  t255 = (v7253 + v7205)
  t256 = (v7277 + v7269)
  t257 = (v7279 + v6813)
  t258 = (v7471 * v7469)
  t259 = (v7477 >> 0x20)
  t260 = (v7486 >> 0x3c)
  t261 = (v7479 >> (zext<64>(extract<7:0>(v7488)) & 0x3f))
  t262 = (v7495 ^ v7473)
  t263 = (v7504 * v7469)
  t264 = (v7511 ^ v7467)
  t265 = (v7522 * v7515)
  t266 = -(v7524)
  t267 = (v7540 * v7515)
  t268 = -(v7542)
  t269 = (v7558 * v7515)
  t270 = -(v7560)
  t271 = (v7576 * v7515)
  t272 = (v7582 ^ v7467)
  t273 = (v7584 ^ v7578)
  t274 = (v7598 * v7515)
  t275 = (v7604 - v7600)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2050)
  t284 = extract<55:48>(v2050)
  t285 = extract<47:40>(v2050)
  t286 = extract<39:32>(v2050)
  t287 = extract<31:24>(v2050)
  t288 = extract<23:16>(v2050)
  t289 = extract<15:8>(v2050)
  t290 = extract<63:56>(v2056)
  t291 = extract<55:48>(v2056)
  t292 = extract<47:40>(v2056)
  t293 = extract<39:32>(v2056)
  t294 = extract<31:24>(v2056)
  t295 = extract<23:16>(v2056)
  t296 = extract<15:8>(v2056)
  t297 = extract<63:56>(v2048)
  t298 = extract<55:48>(v2048)
  t299 = extract<47:40>(v2048)
  t300 = extract<39:32>(v2048)
  t301 = extract<31:24>(v2048)
  t302 = extract<23:16>(v2048)
  t303 = extract<15:8>(v2048)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v2055)
  t312 = extract<55:48>(v2055)
  t313 = extract<47:40>(v2055)
  t314 = extract<39:32>(v2055)
  t315 = extract<31:24>(v2055)
  t316 = extract<23:16>(v2055)
  t317 = extract<15:8>(v2055)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2247)
  t333 = extract<55:48>(v2247)
  t334 = extract<47:40>(v2247)
  t335 = extract<39:32>(v2247)
  t336 = extract<31:24>(v2247)
  t337 = extract<23:16>(v2247)
  t338 = extract<15:8>(v2247)
  t339 = extract<63:56>(v2058)
  t340 = extract<55:48>(v2058)
  t341 = extract<47:40>(v2058)
  t342 = extract<39:32>(v2058)
  t343 = extract<31:24>(v2058)
  t344 = extract<23:16>(v2058)
  t345 = extract<15:8>(v2058)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2057)
  t354 = extract<55:48>(v2057)
  t355 = extract<47:40>(v2057)
  t356 = extract<39:32>(v2057)
  t357 = extract<31:24>(v2057)
  t358 = extract<23:16>(v2057)
  t359 = extract<15:8>(v2057)
  t360 = extract<63:56>(v3212)
  t361 = extract<55:48>(v3212)
  t362 = extract<47:40>(v3212)
  t363 = extract<39:32>(v3212)
  t364 = extract<31:24>(v3212)
  t365 = extract<23:16>(v3212)
  t366 = extract<15:8>(v3212)
  t367 = extract<63:56>(v3227)
  t368 = extract<55:48>(v3227)
  t369 = extract<47:40>(v3227)
  t370 = extract<39:32>(v3227)
  t371 = extract<31:24>(v3227)
  t372 = extract<23:16>(v3227)
  t373 = extract<15:8>(v3227)
  t374 = extract<63:56>(v3240)
  t375 = extract<55:48>(v3240)
  t376 = extract<47:40>(v3240)
  t377 = extract<39:32>(v3240)
  t378 = extract<31:24>(v3240)
  t379 = extract<23:16>(v3240)
  t380 = extract<15:8>(v3240)
  t381 = extract<63:56>(v3253)
  t382 = extract<55:48>(v3253)
  t383 = extract<47:40>(v3253)
  t384 = extract<39:32>(v3253)
  t385 = extract<31:24>(v3253)
  t386 = extract<23:16>(v3253)
  t387 = extract<15:8>(v3253)
  t388 = extract<63:56>(v3360)
  t389 = extract<55:48>(v3360)
  t390 = extract<47:40>(v3360)
  t391 = extract<39:32>(v3360)
  t392 = extract<31:24>(v3360)
  t393 = extract<23:16>(v3360)
  t394 = extract<15:8>(v3360)
  t395 = extract<63:56>(v3516)
  t396 = extract<55:48>(v3516)
  t397 = extract<47:40>(v3516)
  t398 = extract<39:32>(v3516)
  t399 = extract<31:24>(v3516)
  t400 = extract<23:16>(v3516)
  t401 = extract<15:8>(v3516)
  t402 = extract<63:56>(v3225)
  t403 = extract<55:48>(v3225)
  t404 = extract<47:40>(v3225)
  t405 = extract<39:32>(v3225)
  t406 = extract<31:24>(v3225)
  t407 = extract<23:16>(v3225)
  t408 = extract<15:8>(v3225)
  t409 = (v3871 - v3878)
  t410 = (extract<31:0>(v3890) & extract<31:0>(v3820))
  t411 = extract<63:56>(v3893)
  t412 = extract<55:48>(v3893)
  t413 = extract<47:40>(v3893)
  t414 = extract<39:32>(v3893)
  t415 = extract<31:24>(v3892)
  t416 = extract<23:16>(v3892)
  t417 = extract<15:8>(v3892)
  t418 = extract<63:56>(v4150)
  t419 = extract<55:48>(v4150)
  t420 = extract<47:40>(v4150)
  t421 = extract<39:32>(v4150)
  t422 = extract<31:24>(v4150)
  t423 = extract<23:16>(v4150)
  t424 = extract<15:8>(v4150)
  t425 = extract<63:56>(v4274)
  t426 = extract<55:48>(v4274)
  t427 = extract<47:40>(v4274)
  t428 = extract<39:32>(v4274)
  t429 = extract<31:24>(v4274)
  t430 = extract<23:16>(v4274)
  t431 = extract<15:8>(v4274)
  t432 = extract<63:56>(v4865)
  t433 = extract<55:48>(v4865)
  t434 = extract<47:40>(v4865)
  t435 = extract<39:32>(v4865)
  t436 = extract<31:24>(v4865)
  t437 = extract<23:16>(v4865)
  t438 = extract<15:8>(v4865)
  t439 = extract<63:56>(v4533)
  t440 = extract<55:48>(v4533)
  t441 = extract<47:40>(v4533)
  t442 = extract<39:32>(v4533)
  t443 = extract<31:24>(v4533)
  t444 = extract<23:16>(v4533)
  t445 = extract<15:8>(v4533)
  t446 = (extract<31:0>(v4812) & 0x1)
  t447 = extract<63:56>(v5029)
  t448 = extract<55:48>(v5029)
  t449 = extract<47:40>(v5029)
  t450 = extract<39:32>(v5029)
  t451 = extract<31:24>(v5028)
  t452 = extract<23:16>(v5028)
  t453 = extract<15:8>(v5028)
  t454 = extract<63:56>(v5473)
  t455 = extract<55:48>(v5473)
  t456 = extract<47:40>(v5473)
  t457 = extract<39:32>(v5473)
  t458 = extract<31:24>(v5473)
  t459 = extract<23:16>(v5473)
  t460 = extract<15:8>(v5473)
  t461 = extract<31:0>(v5494)
  t462 = (v5496 & 0x7fffff)
  t463 = (v5509 & 0x448e)
  t464 = (v5512 + v5512)
  t465 = (0x448e + extract<31:0>(v5494))
  t466 = (v5529 & 0x7fffff)
  t467 = -(v5520)
  t468 = (v5546 + extract<31:0>(v5494))
  t469 = (v5555 + 0x448e)
  t470 = (v5564 & 0x7fffff)
  t471 = extract<31:0>(v5583)
  t472 = (v5590 & 0x7fffff)
  t473 = (extract<31:0>(v5603) & 0x5ba5f6)
  t474 = (v5573 - v5538)
  t475 = (v5538 - v5499)
  t476 = ((extract<31:0>(v5583) + 0x6dd2fb) + zext<?>(v5637))
  t477 = (v5643 - v5610)
  t478 = (v5654 - extract<31:0>(v5633))
  t479 = (v5663 & 0x7fffff)
  t480 = (v5643 & 0x7fffff)
  t481 = (extract<31:0>(v5715) & 0x5565)
  t482 = (v5688 - v5696)
  t483 = (v5610 | extract<31:0>(v5633))
  t484 = -(v5747)
  t485 = (v5755 & 0x7fffff)
  t486 = (extract<31:0>(v5778) & extract<31:0>(v5633))
  t487 = (v5780 | extract<31:0>(v5745))
  t488 = (v5788 + v5722)
  t489 = (v5696 - v5593)
  t490 = (extract<31:0>(v5706) + zext<?>(v5807))
  t491 = (v5813 - v5796)
  t492 = (v5822 + 0x22ab2)
  t493 = (extract<31:0>(v6000) & 0x1696b54)
  t494 = (v5945 - v5938)
  t495 = (extract<31:0>(v6030) | v6007)
  t496 = (v5938 - v5905)
  t497 = (extract<31:0>(v5993) + zext<?>(v6042))
  t498 = (v6048 - v6032)
  t499 = (v6057 + 0x1b4b5aa)
  t500 = extract<63:56>(v6149)
  t501 = extract<55:48>(v6149)
  t502 = extract<47:40>(v6149)
  t503 = extract<39:32>(v6149)
  t504 = extract<31:24>(v6149)
  t505 = extract<23:16>(v6149)
  t506 = extract<15:8>(v6149)
  t507 = extract<63:56>(v5880)
  t508 = extract<55:48>(v5880)
  t509 = extract<47:40>(v5880)
  t510 = extract<39:32>(v5880)
  t511 = extract<31:24>(v5880)
  t512 = extract<23:16>(v5880)
  t513 = extract<15:8>(v5880)
  t514 = extract<31:0>((v6491 + v6571))
  t515 = (v5028 | 0x1)
  t516 = (v6585 * v6624)
  t517 = (0xe89927a6 - v6632)
  t518 = (0xd108b0c1 + v6632)
  t519 = (0xee25139 - extract<31:0>(v6664))
  t520 = extract<31:0>(v6664)
  t521 = (extract<31:0>(v6706) - v6697)
  t522 = (v6713 * v6624)
  t523 = (0x7d145708 - v6697)
  t524 = (v6740 - v6722)
  t525 = (v6722 + v6697)
  t526 = (v6690 - v6683)
  t527 = extract<63:56>(v6813)
  t528 = extract<55:48>(v6813)
  t529 = extract<47:40>(v6813)
  t530 = extract<39:32>(v6813)
  t531 = extract<31:24>(v6813)
  t532 = extract<23:16>(v6813)
  t533 = extract<15:8>(v6813)
  t534 = extract<63:56>(v6826)
  t535 = extract<55:48>(v6826)
  t536 = extract<47:40>(v6826)
  t537 = extract<39:32>(v6826)
  t538 = extract<31:24>(v6826)
  t539 = extract<23:16>(v6826)
  t540 = extract<15:8>(v6826)
  t541 = extract<63:56>(v6248)
  t542 = extract<55:48>(v6248)
  t543 = extract<47:40>(v6248)
  t544 = extract<39:32>(v6248)
  t545 = extract<31:24>(v6248)
  t546 = extract<23:16>(v6248)
  t547 = extract<15:8>(v6248)
  t548 = extract<63:56>(v6779)
  t549 = extract<55:48>(v6779)
  t550 = extract<47:40>(v6779)
  t551 = extract<39:32>(v6779)
  t552 = extract<31:24>(v6779)
  t553 = extract<23:16>(v6779)
  t554 = extract<15:8>(v6779)
  t555 = extract<63:56>(v6429)
  t556 = extract<55:48>(v6429)
  t557 = extract<47:40>(v6429)
  t558 = extract<39:32>(v6429)
  t559 = extract<31:24>(v6429)
  t560 = extract<23:16>(v6429)
  t561 = extract<15:8>(v6429)
  t562 = extract<31:0>((0xffffffff9fe4ca89 + v6647))
  t563 = extract<31:24>((0xffffffff9fe4ca89 + v6647))
  t564 = extract<23:16>((0xffffffff9fe4ca89 + v6647))
  t565 = extract<15:8>((0xffffffff9fe4ca89 + v6647))
  t566 = (extract<31:0>(v6796) + zext<?>(v6805))
  t567 = extract<31:24>(v6762)
  t568 = extract<23:16>(v6762)
  t569 = extract<15:8>(v6762)
  t570 = extract<7:0>(v6762)
  t571 = (v6882 << 0xa)
  t572 = (extract<31:0>(v6789) | v6898)
  t573 = (0x8039cafc - v6906)
  t574 = extract<31:0>(v6936)
  t575 = (v6965 - v6906)
  t576 = (v6906 + v6952)
  t577 = (v6968 - v6952)
  t578 = (v6986 * v5028)
  t579 = (v6997 + v6977)
  t580 = extract<31:24>(v7002)
  t581 = extract<23:16>(v7002)
  t582 = extract<15:8>(v7002)
  t583 = (extract<31:0>(v7053) - 0x8039d689)
  t584 = (v7060 - 0x7fc62978)
  t585 = (v7069 * v5028)
  t586 = (v7078 + 0x1)
  t587 = extract<31:24>(v7091)
  t588 = extract<23:16>(v7091)
  t589 = extract<15:8>(v7091)
  t590 = extract<7:0>(v7091)
  t591 = extract<63:56>(v7343)
  t592 = extract<55:48>(v7343)
  t593 = extract<47:40>(v7343)
  t594 = extract<39:32>(v7343)
  t595 = extract<31:24>(v7343)
  t596 = extract<23:16>(v7343)
  t597 = extract<15:8>(v7343)
  t598 = extract<63:56>(v7347)
  t599 = extract<55:48>(v7347)
  t600 = extract<47:40>(v7347)
  t601 = extract<39:32>(v7347)
  t602 = extract<31:24>(v7347)
  t603 = extract<23:16>(v7347)
  t604 = extract<15:8>(v7347)
  t605 = extract<63:56>(v7363)
  t606 = extract<55:48>(v7363)
  t607 = extract<47:40>(v7363)
  t608 = extract<39:32>(v7363)
  t609 = extract<31:24>(v7363)
  t610 = extract<23:16>(v7363)
  t611 = extract<15:8>(v7363)
  t612 = extract<63:56>(v7321)
  t613 = extract<55:48>(v7321)
  t614 = extract<47:40>(v7321)
  t615 = extract<39:32>(v7321)
  t616 = extract<31:24>(v7321)
  t617 = extract<23:16>(v7321)
  t618 = extract<15:8>(v7321)
  t619 = extract<63:56>(v7355)
  t620 = extract<55:48>(v7355)
  t621 = extract<47:40>(v7355)
  t622 = extract<39:32>(v7355)
  t623 = extract<31:24>(v7355)
  t624 = extract<23:16>(v7355)
  t625 = extract<15:8>(v7355)
  t626 = extract<7:0>(v7600)
  t627 = (0x2 * extract<7:0>(v7600))
  t628 = (0x3 * extract<7:0>(v7600))
  t629 = (0x4 * extract<7:0>(v7600))
  t630 = (0x5 * extract<7:0>(v7600))
  t631 = (0x6 * extract<7:0>(v7600))
  t632 = (0x7 * extract<7:0>(v7600))
  t633 = (0x8 * extract<7:0>(v7600))
  t634 = (0x9 * extract<7:0>(v7600))
  t635 = (0xa * extract<7:0>(v7600))
  t636 = (0xb * extract<7:0>(v7600))
  t637 = (0xc * extract<7:0>(v7600))
  t638 = (0xd * extract<7:0>(v7600))
  t639 = (0xe * extract<7:0>(v7600))
  t640 = (0xf * extract<7:0>(v7600))
  t641 = (0x10 * extract<7:0>(v7600))
  t642 = (0x11 * extract<7:0>(v7600))
  t643 = (0x12 * extract<7:0>(v7600))
  t644 = (0x13 * extract<7:0>(v7600))
  t645 = (0x14 * extract<7:0>(v7600))
  t646 = (0x15 * extract<7:0>(v7600))
  t647 = (0x16 * extract<7:0>(v7600))
  t648 = (0x17 * extract<7:0>(v7600))
  t649 = (0x18 * extract<7:0>(v7600))
  t650 = (0x19 * extract<7:0>(v7600))
  t651 = (0x1a * extract<7:0>(v7600))
  t652 = (0x1b * extract<7:0>(v7600))
  t653 = (0x1c * extract<7:0>(v7600))
  t654 = (0x1d * extract<7:0>(v7600))
  t655 = (0x1e * extract<7:0>(v7600))
  t656 = (0x1f * extract<7:0>(v7600))
  t657 = (0x20 * extract<7:0>(v7600))
  t658 = (0x21 * extract<7:0>(v7600))
  t659 = (0x22 * extract<7:0>(v7600))
  t660 = (0x23 * extract<7:0>(v7600))
  t661 = (0x24 * extract<7:0>(v7600))
  t662 = (0x25 * extract<7:0>(v7600))
  t663 = (0x26 * extract<7:0>(v7600))
  t664 = (0x27 * extract<7:0>(v7600))
  t665 = (0x28 * extract<7:0>(v7600))
  t666 = (0x29 * extract<7:0>(v7600))
  t667 = (0x2a * extract<7:0>(v7600))
  t668 = (0x2b * extract<7:0>(v7600))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800f367f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181410d72: mov rbp, rsp
    rbp = v2783;

    // 0x181410d7c: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x181410d84: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x181410dc5: mov r10, rax
    r10 = v2851;

    // 0x181410dc8: mov rbx, rax
    rbx = v2851;

    // 0x181410dce: mov rsi, r10
    rsi = v2857;

    // 0x181410de1: imul rdi, r14
    rdi = v2877;

    // 0x181410df8: mov rdi, r10
    rdi = v2857;

    // 0x181410e0b: imul r8, r14
    r8 = v2926;

    // 0x181410e26: mov r8, r10
    r8 = v2857;

    // 0x181410e39: imul r9, r14
    r9 = v2986;

    // 0x181410e8f: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181410e9e: mov r10, rbx
    r10 = v2855;

    // 0x181410eb8: imul rax, r14
    rax = v3044;

    // 0x181410ed0: imul rcx, r14
    rcx = v3124;

    // 0x181410ee7: mov r14, qword ptr [r12]
    r14 = v2710;

    // 0x181410eef: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181410ef8: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x181410efd: mov r14, qword ptr [r12 + 0x80]
    r14 = v2049;

    // 0x181410f0c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181410f1b: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181410f2a: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x181410f39: mov r14, qword ptr [r12 + 0x198]
    r14 = v2729;

    // 0x181410f63: sub rax, r11
    rax = t1;

    // 0x181410f66: add rax, rdx
    rax = t2;

    // 0x181410f69: sub rax, rcx
    rax = t3;

    // 0x181410f76: add rdx, rax
    rdx = t4;

    // 0x181410f7c: imul rdx, rdi
    rdx = v3340;

    // 0x181410f80: add rcx, rdx
    rcx = t5;

    // 0x181410fa7: imul rax, rdi
    rax = v3406;

    // 0x181410fb6: sub r10, rsi
    r10 = t6;

    // 0x181410fdb: mov r13, r15
    r13 = v2807;

    // 0x181410feb: imul rax, r10
    rax = v3448;

    // 0x181411000: mov rdx, r8
    rdx = v3225;

    // 0x181411003: xor rdx, rdi
    rdx = t7;

    // 0x181411006: imul rdx, rdi
    rdx = t8;

    // 0x18141100a: mov rcx, rdx
    rcx = v3542;

    // 0x18141100d: shr rcx, 0x3c
    rcx = t9;

    // 0x181411011: mov r9, rdx
    r9 = v3542;

    // 0x181411014: shr r9, 0x20
    r9 = t10;

    // 0x181411018: shr r9, cl
    r9 = t11;

    // 0x181411025: mov r14, r8
    r14 = v3225;

    // 0x181411028: xor r14, r11
    r14 = t12;

    // 0x18141102b: imul r14, r11
    r14 = t13;

    // 0x18141102f: mov rcx, r14
    rcx = v3582;

    // 0x181411032: shr rcx, 0x3c
    rcx = t14;

    // 0x181411036: mov rax, r14
    rax = v3582;

    // 0x181411039: shr rax, 0x20
    rax = t15;

    // 0x18141103d: shr rax, cl
    rax = t16;

    // 0x181411040: xor r9, rdx
    r9 = t17;

    // 0x181411043: xor rax, r14
    rax = t18;

    // 0x181411046: imul rax, r11
    rax = t19;

    // 0x18141104a: imul r9, rdi
    r9 = t20;

    // 0x18141104e: xor r9, rax
    r9 = t21;

    // 0x18141105b: add rdi, r9
    rdi = t22;

    // 0x181411068: mov r11, r8
    r11 = v3225;

    // 0x18141106b: xor r11, r9
    r11 = t23;

    // 0x18141106e: imul r11, r9
    r11 = t24;

    // 0x181411072: mov rcx, r11
    rcx = v3661;

    // 0x181411075: shr rcx, 0x3c
    rcx = t25;

    // 0x181411079: mov r14, r11
    r14 = v3661;

    // 0x18141107c: shr r14, 0x20
    r14 = t26;

    // 0x181411080: shr r14, cl
    r14 = t27;

    // 0x181411083: xor r14, r11
    r14 = t28;

    // 0x181411086: imul r14, r9
    r14 = t29;

    // 0x18141108a: xor r14, rax
    r14 = t30;

    // 0x181411097: xor r11, r14
    r11 = t31;

    // 0x1814110a4: mov r14, r8
    r14 = v3225;

    // 0x1814110ab: xor r14, r9
    r14 = t32;

    // 0x1814110ae: imul r14, r9
    r14 = t33;

    // 0x1814110b2: mov rcx, r14
    rcx = v3739;

    // 0x1814110b5: shr rcx, 0x3c
    rcx = t34;

    // 0x1814110c0: mov r12, r14
    r12 = v3739;

    // 0x1814110c3: shr r12, 0x20
    r12 = t35;

    // 0x1814110c7: shr r12, cl
    r12 = t36;

    // 0x1814110ca: xor r12, r14
    r12 = t37;

    // 0x1814110cd: imul r12, r9
    r12 = t38;

    // 0x1814110d1: xor r12, rax
    r12 = t39;

    // 0x1814110de: xor rcx, r12
    rcx = t40;

    // 0x1814110e4: or rcx, r11
    rcx = t41;

    // 0x1814110e7: sete r9b
    r9 = t42;

    // 0x1814110f5: xor r8, r11
    r8 = t43;

    // 0x1814110f8: imul r8, r11
    r8 = t44;

    // 0x1814110fc: mov rcx, r8
    rcx = v3831;

    // 0x1814110ff: shr rcx, 0x3c
    rcx = t45;

    // 0x181411103: mov r12, r8
    r12 = v3831;

    // 0x181411106: shr r12, 0x20
    r12 = t46;

    // 0x18141110a: shr r12, cl
    r12 = t47;

    // 0x18141110d: xor r12, r8
    r12 = t48;

    // 0x181411110: imul r12, r11
    r12 = t49;

    // 0x181411114: xor r12, rax
    r12 = t50;

    // 0x181411129: sete al
    rax = t51;

    // 0x18141112c: and eax, r9d
    rax = t52;

    // 0x18141112f: mov r15, rax
    r15 = v3893;

    // 0x181411143: mov r12, qword ptr [rbp - 0x90]
    r12 = v3279;

    // 0x18141114a: mov r11, r12
    r11 = v3915;

    // 0x181411154: mov rcx, r11
    rcx = v3926;

    // 0x18141115b: mov rdx, r11
    rdx = v3926;

    // 0x181411162: shr rdx, cl
    rdx = v3941;

    // 0x18141116f: mov rax, r12
    rax = v3915;

    // 0x181411172: mov rsi, r12
    rsi = v3915;

    // 0x18141117c: mov rcx, rax
    rcx = v3968;

    // 0x181411183: mov r12, rax
    r12 = v3968;

    // 0x18141119b: imul rdi, r15
    rdi = t53;

    // 0x18141119f: mov r15, qword ptr [rbp - 0x98]
    r15 = v2849;

    // 0x1814111b6: sub r14, rdi
    r14 = t54;

    // 0x1814111c3: imul r14, rax
    r14 = v4036;

    // 0x1814111f3: mov r8, rsi
    r8 = v3959;

    // 0x1814111f6: mov r9, rsi
    r9 = v3959;

    // 0x181411200: mov rcx, r9
    rcx = v4119;

    // 0x181411207: mov r11, r9
    r11 = v4119;

    // 0x18141121b: mov r10, qword ptr [rbp - 0x68]
    r10 = v3212;

    // 0x18141121f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2946;

    // 0x181411260: mov r9, r8
    r9 = v4108;

    // 0x181411263: mov r12, r8
    r12 = v4108;

    // 0x18141126d: mov rcx, r9
    rcx = v4243;

    // 0x181411274: mov r11, r9
    r11 = v4243;

    // 0x181411288: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3240;

    // 0x18141128f: mov r13, qword ptr [rbp - 0x20]
    r13 = v3006;

    // 0x181411297: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3063;

    // 0x18141129b: mov r8, qword ptr [rbp - 0x30]
    r8 = v3143;

    // 0x1814112d3: mov r9, rax
    r9 = v4362;

    // 0x1814112e4: mov rsi, r12
    rsi = v4234;

    // 0x1814112ee: mov rcx, rsi
    rcx = v4393;

    // 0x1814112f5: mov r8, rsi
    r8 = v4393;

    // 0x181411310: add r14, rdi
    r14 = t55;

    // 0x181411313: mov rax, r8
    rax = v4433;

    // 0x181411316: sub rax, r14
    rax = t56;

    // 0x181411323: add r8, rax
    r8 = t57;

    // 0x181411330: mov rdi, r10
    rdi = v4150;

    // 0x181411333: mov rdx, r10
    rdx = v4150;

    // 0x181411336: xor rdx, rax
    rdx = t58;

    // 0x181411339: imul rdx, rax
    rdx = t59;

    // 0x18141133d: mov rcx, rdx
    rcx = v4492;

    // 0x181411340: shr rcx, 0x3c
    rcx = t60;

    // 0x181411344: mov rsi, rdx
    rsi = v4492;

    // 0x181411347: shr rsi, 0x20
    rsi = t61;

    // 0x18141134b: shr rsi, cl
    rsi = t62;

    // 0x181411352: add r8, r14
    r8 = v4451;

    // 0x181411355: mov r10, r8
    r10 = v4525;

    // 0x181411358: xor rsi, rdx
    rsi = t63;

    // 0x18141135b: imul rsi, rax
    rsi = t64;

    // 0x18141135f: mov rdx, rdi
    rdx = v4481;

    // 0x181411362: mov r9, rdi
    r9 = v4481;

    // 0x18141136f: xor rdx, rdi
    rdx = t65;

    // 0x181411372: imul rdx, rdi
    rdx = t66;

    // 0x181411376: mov rcx, rdx
    rcx = v4559;

    // 0x181411379: shr rcx, 0x3c
    rcx = t67;

    // 0x18141137d: mov rax, rdx
    rax = v4559;

    // 0x181411380: shr rax, 0x20
    rax = t68;

    // 0x181411384: shr rax, cl
    rax = t69;

    // 0x181411387: xor rax, rdx
    rax = t70;

    // 0x18141138a: imul rax, rdi
    rax = t71;

    // 0x18141138e: xor rsi, rax
    rsi = t72;

    // 0x18141139b: xor rdx, rsi
    rdx = t73;

    // 0x1814113a8: mov r8, r9
    r8 = v4548;

    // 0x1814113ab: xor r8, rdi
    r8 = t74;

    // 0x1814113ae: imul r8, rdi
    r8 = t75;

    // 0x1814113b2: mov rcx, r8
    rcx = v4626;

    // 0x1814113b5: shr rcx, 0x3c
    rcx = t76;

    // 0x1814113b9: mov rsi, r8
    rsi = v4626;

    // 0x1814113bc: shr rsi, 0x20
    rsi = t77;

    // 0x1814113c0: shr rsi, cl
    rsi = t78;

    // 0x1814113c3: xor rsi, r8
    rsi = t79;

    // 0x1814113c6: imul rsi, rdi
    rsi = t80;

    // 0x1814113ca: xor rsi, rax
    rsi = t81;

    // 0x1814113d7: mov r8, r9
    r8 = v4548;

    // 0x1814113da: mov r14, r9
    r14 = v4548;

    // 0x1814113dd: xor r8, rdi
    r8 = t82;

    // 0x1814113e0: imul r8, rdi
    r8 = t83;

    // 0x1814113e4: mov rcx, r8
    rcx = v4686;

    // 0x1814113e7: shr rcx, 0x3c
    rcx = t84;

    // 0x1814113eb: mov r9, r8
    r9 = v4686;

    // 0x1814113ee: shr r9, 0x20
    r9 = t85;

    // 0x1814113f2: shr r9, cl
    r9 = t86;

    // 0x1814113ff: xor rcx, rsi
    rcx = t87;

    // 0x181411402: or rcx, rdx
    rcx = t88;

    // 0x181411405: xor r9, r8
    r9 = t89;

    // 0x181411408: imul r9, rdi
    r9 = t90;

    // 0x18141140c: xor r9, rax
    r9 = t91;

    // 0x181411419: xor rdx, r9
    rdx = t92;

    // 0x18141141c: mov r9, qword ptr [rbp - 0x70]
    r9 = v2807;

    // 0x181411434: sub r12, r10
    r12 = t93;

    // 0x18141143e: imul r12, rsi
    r12 = v4773;

    // 0x181411445: or rdx, rcx
    rdx = t94;

    // 0x181411448: sete r8b
    r8 = t95;

    // 0x181411456: mov rsi, r14
    rsi = v4677;

    // 0x181411459: xor rsi, rdx
    rsi = t96;

    // 0x18141145c: imul rsi, rdx
    rsi = t97;

    // 0x181411460: mov rcx, rsi
    rcx = v4825;

    // 0x181411463: shr rcx, 0x3c
    rcx = t98;

    // 0x181411467: mov rdi, rsi
    rdi = v4825;

    // 0x18141146a: shr rdi, 0x20
    rdi = t99;

    // 0x18141146e: shr rdi, cl
    rdi = t100;

    // 0x181411471: xor rdi, rsi
    rdi = t101;

    // 0x181411474: imul rdi, rdx
    rdi = t102;

    // 0x181411478: xor rdi, rax
    rdi = t103;

    // 0x181411482: mov rax, rdi
    rax = v4865;

    // 0x181411485: sub rax, r10
    rax = t104;

    // 0x181411488: mov r13, r10
    r13 = v4533;

    // 0x181411492: sub rax, r12
    rax = t105;

    // 0x18141149f: add r10, rax
    r10 = t106;

    // 0x1814114ac: mov r15, qword ptr [rbp - 0x88]
    r15 = v3266;

    // 0x1814114b3: mov rsi, r15
    rsi = v4926;

    // 0x1814114b6: xor rsi, rax
    rsi = v4924;

    // 0x1814114bd: mov rcx, rsi
    rcx = v4937;

    // 0x1814114c4: mov r14, rsi
    r14 = v4937;

    // 0x1814114d8: mov rbx, r15
    rbx = v4926;

    // 0x1814114db: xor rbx, rdi
    rbx = v4966;

    // 0x1814114e2: mov rcx, rbx
    rcx = v4977;

    // 0x1814114e9: mov rdx, rbx
    rdx = v4977;

    // 0x181411501: and r8d, r11d
    r8 = t107;

    // 0x181411508: imul r10, r8
    r10 = t108;

    // 0x18141150c: mov rax, qword ptr [rbp - 0x80]
    rax = v3197;

    // 0x181411515: lea rsi, [r12 + r10]
    rsi = t109;

    // 0x181411519: add rsi, r13
    rsi = t110;

    // 0x181411526: sub r8, rsi
    r8 = t111;

    // 0x181411530: imul r8, rcx
    r8 = v5074;

    // 0x18141155a: mov rbx, r15
    rbx = v4926;

    // 0x18141155d: xor rbx, rdi
    rbx = v5134;

    // 0x181411564: mov rcx, rbx
    rcx = v5145;

    // 0x18141156b: mov r13, rbx
    r13 = v5145;

    // 0x1814115a3: mov rax, r15
    rax = v4926;

    // 0x1814115a6: xor rax, r9
    rax = v5227;

    // 0x1814115ad: mov rcx, rax
    rcx = v5238;

    // 0x1814115b4: mov r13, rax
    r13 = v5238;

    // 0x1814115bb: shr r13, cl
    r13 = v5253;

    // 0x1814115c8: mov r11, qword ptr [rbp - 0x40]
    r11 = v3360;

    // 0x1814115cc: mov r14, qword ptr [rbp - 0x38]
    r14 = v3429;

    // 0x1814115fc: mov r9, rax
    r9 = v5332;

    // 0x181411609: xor r15, rax
    r15 = v5341;

    // 0x181411610: mov rcx, r15
    rcx = v5350;

    // 0x181411617: mov r13, r15
    r13 = v5350;

    // 0x18141162b: mov rax, r13
    rax = v5390;

    // 0x18141162e: sub rax, qword ptr [rbp - 0xc0]
    rax = t112;

    // 0x181411635: sub rax, r12
    rax = t113;

    // 0x181411638: sub rax, r10
    rax = t114;

    // 0x18141163b: sub rax, r8
    rax = t115;

    // 0x181411648: add rdx, rax
    rdx = t116;

    // 0x18141164b: add rsi, qword ptr [rbp - 0x50]
    rsi = t117;

    // 0x18141164f: add rsi, r8
    rsi = t118;

    // 0x18141165c: add rax, rsi
    rax = t119;

    // 0x181411663: mov r12, r9
    r12 = v5339;

    // 0x181411666: add rax, rdx
    rax = v5459;

    // 0x181411672: mov r14, qword ptr [rbp - 0x68]
    r14 = v3212;

    // 0x181411676: mov r10d, r14d
    r10 = t120;

    // 0x181411679: and r10d, edi
    r10 = t121;

    // 0x181411681: mov edx, r14d
    rdx = t122;

    // 0x181411684: and edx, eax
    rdx = t123;

    // 0x181411686: add edx, edx
    rdx = t124;

    // 0x181411688: add eax, r14d
    rax = t125;

    // 0x18141168b: and eax, edi
    rax = t126;

    // 0x18141168d: neg edx
    rdx = t127;

    // 0x18141168f: add edx, r14d
    rdx = t128;

    // 0x181411692: add edx, 0x448e
    rdx = t129;

    // 0x181411698: and edx, edi
    rdx = t130;

    // 0x18141169a: mov rbx, r14
    rbx = v5494;

    // 0x18141169d: shr rbx, 0x17
    rbx = t131;

    // 0x1814116a1: mov esi, ebx
    rsi = t132;

    // 0x1814116a3: and esi, edi
    rsi = t133;

    // 0x1814116a5: mov r8, r14
    r8 = v5494;

    // 0x1814116a8: shr r8, 0x16
    r8 = t134;

    // 0x1814116ac: and r8d, 0x5ba5f6
    r8 = t135;

    // 0x1814116b8: seta r9b
    r9 = t136;

    // 0x1814116bf: adc ebx, 0x6dd2fb
    rbx = t137;

    // 0x1814116c5: mov eax, ebx
    rax = t137;

    // 0x1814116c7: sub eax, r8d
    rax = t138;

    // 0x1814116ca: sub eax, r9d
    rax = t139;

    // 0x1814116cd: mov r10d, eax
    r10 = t139;

    // 0x1814116d0: shl rax, 0x17
    rax = t140;

    // 0x1814116d4: or rdx, rax
    rdx = t141;

    // 0x1814116d7: and r10d, edi
    r10 = t142;

    // 0x1814116da: and ebx, edi
    rbx = t143;

    // 0x1814116dc: mov rdi, r14
    rdi = v5494;

    // 0x1814116df: shr rdi, 0x2e
    rdi = t144;

    // 0x1814116e3: mov rax, r14
    rax = v5494;

    // 0x1814116e6: shr rax, 0x2d
    rax = t145;

    // 0x1814116ea: and eax, 0x5565
    rax = t146;

    // 0x1814116f5: seta r11b
    r11 = t147;

    // 0x1814116f9: or r8d, r9d
    r8 = t148;

    // 0x1814116fc: neg r8d
    r8 = t149;

    // 0x181411709: sete r10b
    r10 = t150;

    // 0x18141170d: and r10d, r9d
    r10 = t151;

    // 0x181411710: or r10d, r11d
    r10 = t152;

    // 0x181411713: add r10d, eax
    r10 = t153;

    // 0x181411718: adc edi, 0
    rdi = t154;

    // 0x18141171b: sub edi, r10d
    rdi = t155;

    // 0x181411728: and rax, rdx
    rax = t156;

    // 0x18141172b: add edi, 0x22ab2
    rdi = t157;

    // 0x181411731: shl rdi, 0x2e
    rdi = t158;

    // 0x181411735: or rax, rdi
    rax = t159;

    // 0x181411738: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4324;

    // 0x181411746: mov r15, qword ptr [rbp - 0x70]
    r15 = v2807;

    // 0x181411750: mov r11, qword ptr [rbp - 0x10]
    r11 = v4781;

    // 0x181411754: or r11, qword ptr [rbp - 0x18]
    r11 = t160;

    // 0x181411765: setne r8b
    r8 = t161;

    // 0x181411773: mov r9, r14
    r9 = v5494;

    // 0x181411776: and r9, rdi
    r9 = t162;

    // 0x181411779: add r9, r9
    r9 = t163;

    // 0x18141177c: lea rdx, [r14 + rdi]
    rdx = t164;

    // 0x181411780: mov r10, rdx
    r10 = v5924;

    // 0x181411783: sub rdx, r9
    rdx = t165;

    // 0x181411790: and r10, r9
    r10 = t166;

    // 0x181411793: and rdx, r9
    rdx = t167;

    // 0x181411796: or r8b, cl
    r8 = t161;

    // 0x181411799: and r8b, sil
    r8 = t168;

    // 0x1814117a0: or rsi, r11
    rsi = v5880;

    // 0x1814117a3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3225;

    // 0x1814117a7: sub rcx, rax
    rcx = t169;

    // 0x1814117aa: mov r9, rsi
    r9 = v5968;

    // 0x1814117ad: imul r9, rcx
    r9 = t170;

    // 0x1814117b1: mov r8, r14
    r8 = v5494;

    // 0x1814117b4: shr r8, 0x27
    r8 = t171;

    // 0x1814117b8: shr r14, 0x26
    r14 = t172;

    // 0x1814117bc: and r14d, 0x1696b54
    r14 = t173;

    // 0x1814117c8: seta bl
    rbx = t174;

    // 0x1814117cb: or ebx, r14d
    rbx = t175;

    // 0x1814117d1: adc r8d, 0
    r8 = t176;

    // 0x1814117d5: sub r8d, ebx
    r8 = t177;

    // 0x1814117d8: add r8d, 0x1b4b5aa
    r8 = t178;

    // 0x1814117df: shl r8, 0x27
    r8 = t179;

    // 0x1814117e3: or r8, rdx
    r8 = t180;

    // 0x1814117e6: sub r8, rax
    r8 = t181;

    // 0x1814117e9: add rax, r9
    rax = t182;

    // 0x1814117ec: sub r8, r9
    r8 = t183;

    // 0x1814117ef: sub rcx, r9
    rcx = t184;

    // 0x1814117f2: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5082;

    // 0x1814117f6: imul r8, rbx
    r8 = v6105;

    // 0x1814117fa: add rax, r8
    rax = t185;

    // 0x1814117fd: sub rcx, r8
    rcx = t186;

    // 0x181411800: mov r9, r12
    r9 = v5471;

    // 0x181411807: add rcx, rax
    rcx = v6127;

    // 0x18141180e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3240;

    // 0x181411815: mov rax, qword ptr [rbp - 0xf8]
    rax = v3516;

    // 0x18141181c: mov rdx, qword ptr [rax + rcx]
    rdx = v4289;

    // 0x181411820: mov rax, qword ptr [rbp - 0xb0]
    rax = v3227;

    // 0x181411827: mov r14, rax
    r14 = v6174;

    // 0x18141182a: mov r8, qword ptr [rbp - 0x100]
    r8 = v3253;

    // 0x181411831: sub r14, r8
    r14 = t187;

    // 0x181411834: imul rsi, r14
    rsi = t188;

    // 0x181411838: sub rcx, r8
    rcx = t189;

    // 0x18141183b: sub rcx, rsi
    rcx = t190;

    // 0x18141183e: sub r14, rsi
    r14 = t191;

    // 0x181411841: add rsi, r8
    rsi = t192;

    // 0x181411844: imul rcx, rbx
    rcx = v6200;

    // 0x181411848: add rsi, rcx
    rsi = t193;

    // 0x18141184b: sub r14, rcx
    r14 = t194;

    // 0x181411852: add r14, rsi
    r14 = v6228;

    // 0x18141185f: add rsi, r8
    rsi = t195;

    // 0x181411862: sub r8, rax
    r8 = t196;

    // 0x181411865: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4044;

    // 0x18141186c: mov rdi, r10
    rdi = v6274;

    // 0x18141186f: mov r12, rbx
    r12 = v6121;

    // 0x181411875: or rdi, qword ptr [rbp - 0xb8]
    rdi = t197;

    // 0x18141187c: mov rbx, r9
    rbx = v6143;

    // 0x181411886: or rdi, r9
    rdi = v6287;

    // 0x181411889: mov rax, r11
    rax = v5880;

    // 0x181411890: or rdi, r11
    rdi = t198;

    // 0x181411893: mov r11, qword ptr [rbp - 0x30]
    r11 = v4362;

    // 0x181411897: or rdi, r11
    rdi = v6327;

    // 0x18141189a: imul rdi, r8
    rdi = t199;

    // 0x18141189e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3266;

    // 0x1814118a5: mov r9, qword ptr [rbp - 0x90]
    r9 = v3279;

    // 0x1814118ac: sub r9, rcx
    r9 = v6349;

    // 0x1814118af: mov r8, r11
    r8 = v6334;

    // 0x1814118b2: or r8, r10
    r8 = v6274;

    // 0x1814118b5: imul r8, r9
    r8 = v6351;

    // 0x1814118b9: sub rdx, rcx
    rdx = v6172;

    // 0x1814118bf: imul rdx, rax
    rdx = t200;

    // 0x1814118c3: add rdx, r8
    rdx = t201;

    // 0x1814118c6: add rcx, rdx
    rcx = v6392;

    // 0x1814118c9: mov r8, rbx
    r8 = v6294;

    // 0x1814118cc: or r8, r12
    r8 = v6278;

    // 0x1814118cf: neg rdx
    rdx = t202;

    // 0x1814118d2: imul rdx, r8
    rdx = v6417;

    // 0x1814118d6: add rdx, rcx
    rdx = t203;

    // 0x1814118e3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3199;

    // 0x18141190f: add rsi, r9
    rsi = t204;

    // 0x181411939: mov r9, r15
    r9 = v5872;

    // 0x181411959: lea r12d, [rsi + rbx]
    r12 = t205;

    // 0x18141195d: sub r12d, r9d
    r12 = t205;

    // 0x181411969: mov r11, qword ptr [rbp - 0x18]
    r11 = v5029;

    // 0x18141196d: mov r15d, r11d
    r15 = t107;

    // 0x181411970: or r15d, ecx
    r15 = t206;

    // 0x181411973: imul r12d, r15d
    r12 = t207;

    // 0x181411977: sub ebx, r12d
    rbx = t208;

    // 0x18141197a: add r9d, r12d
    r9 = t209;

    // 0x181411981: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3227;

    // 0x181411988: lea r11, [r13 + 0x13cc]
    r11 = t210;

    // 0x18141198f: sub r8d, r11d
    r8 = t211;

    // 0x1814119a0: mov rax, r13
    rax = v6662;

    // 0x1814119a3: and rax, r12
    rax = t212;

    // 0x1814119a6: and r12, r11
    r12 = t213;

    // 0x1814119a9: add r8d, r11d
    r8 = t214;

    // 0x1814119ac: shr rsi, 0x20
    rsi = t215;

    // 0x1814119b0: sub esi, r8d
    rsi = t216;

    // 0x1814119b3: imul esi, r15d
    rsi = t217;

    // 0x1814119c3: sub r10d, r8d
    r10 = t218;

    // 0x1814119c6: sub r10d, esi
    r10 = t219;

    // 0x1814119cd: add esi, r8d
    rsi = t220;

    // 0x1814119d0: add esi, r10d
    rsi = t220;

    // 0x1814119d3: add rdi, r13
    rdi = t221;

    // 0x1814119d6: mov r8, r12
    r8 = v6690;

    // 0x1814119d9: shr r8, 0x20
    r8 = t222;

    // 0x1814119dd: shr r13, 0x2a
    r13 = t223;

    // 0x1814119e4: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x1814119eb: mov r15, qword ptr [rbp - 0x40]
    r15 = v5473;

    // 0x1814119f3: mov rax, qword ptr [rbp - 0x48]
    rax = v6149;

    // 0x181411a14: lea eax, [rbx + r9 - 0x601b3577]
    rax = t224;

    // 0x181411a24: adc r13d, 0
    r13 = t225;

    // 0x181411a30: shl r13d, 0xa
    r13 = t226;

    // 0x181411a34: or r8d, r13d
    r8 = t227;

    // 0x181411a37: mov r11, qword ptr [rbp - 0x110]
    r11 = v3091;

    // 0x181411a3e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3199;

    // 0x181411a52: add rax, qword ptr [rbp - 0xe8]
    rax = t228;

    // 0x181411a67: mov r9, rdi
    r9 = v6918;

    // 0x181411a6c: sub edi, r8d
    rdi = t229;

    // 0x181411a6f: imul edi, ecx
    rdi = t229;

    // 0x181411a72: mov ebx, eax
    rbx = t230;

    // 0x181411a74: sub ebx, r8d
    rbx = t231;

    // 0x181411a77: add r8d, edi
    r8 = t232;

    // 0x181411a7a: sub ebx, edi
    rbx = t233;

    // 0x181411a7c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5029;

    // 0x181411a80: imul ebx, edi
    rbx = t234;

    // 0x181411a83: add ebx, r8d
    rbx = t235;

    // 0x181411aa1: shr rax, 0x20
    rax = t236;

    // 0x181411aa5: sub eax, esi
    rax = t237;

    // 0x181411aa7: sub eax, edx
    rax = t238;

    // 0x181411aa9: imul eax, edi
    rax = t239;

    // 0x181411aae: add eax, edx
    rax = t240;

    // 0x181411ace: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3893;

    // 0x181411ad5: imul rax, rcx
    rax = t241;

    // 0x181411ae3: imul rdx, rcx
    rdx = t242;

    // 0x181411af1: add rsi, rdx
    rsi = t243;

    // 0x181411af4: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v7137;

    // 0x181411afc: sub rdx, rsi
    rdx = t244;

    // 0x181411b09: lea r8, [rdx + rdi]
    r8 = t245;

    // 0x181411b12: sub rdx, r8
    rdx = v7149;

    // 0x181411b1f: add r9, rdx
    r9 = t246;

    // 0x181411b22: imul r9, qword ptr [rbp - 0x10]
    r9 = t247;

    // 0x181411b27: sub rdx, r9
    rdx = t248;

    // 0x181411b34: add r10, rdx
    r10 = t249;

    // 0x181411b37: imul r10, qword ptr [rbp - 0x78]
    r10 = v7197;

    // 0x181411b3c: sub rdx, r10
    rdx = t250;

    // 0x181411b3f: add rdx, rdi
    rdx = t251;

    // 0x181411b4a: add rax, r11
    rax = t252;

    // 0x181411b4d: add rax, rsi
    rax = t253;

    // 0x181411b50: add rax, r8
    rax = v7237;

    // 0x181411b53: add rax, r9
    rax = t254;

    // 0x181411b56: add rax, r10
    rax = t255;

    // 0x181411b59: add rax, rdx
    rax = v7261;

    // 0x181411b66: add rdx, rax
    rdx = t256;

    // 0x181411b69: add rdx, r15
    rdx = t257;

    // 0x181411b73: pop rbp
    rbp = v2057;

    // 0x18039fde2: mov rsp, r12
    rsp = v6811;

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
    rcx = v6826;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6248;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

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
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6779;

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
    rax = v6429;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v7335;

    // 0x180198970: mov r8, rcx
    r8 = v7335;

    // 0x180198973: imul r8, rax
    r8 = t258;

    // 0x180198977: mov r14, r8
    r14 = v7473;

    // 0x18019897a: shr r14, 0x20
    r14 = t259;

    // 0x18019897e: mov rcx, r8
    rcx = v7473;

    // 0x180198981: shr rcx, 0x3c
    rcx = t260;

    // 0x180198985: shr r14, cl
    r14 = t261;

    // 0x180198988: mov rsi, rdx
    rsi = v7337;

    // 0x18019898b: xor r14, r8
    r14 = t262;

    // 0x18019898e: imul r14, rax
    r14 = t263;

    // 0x180198992: xor r14, rdi
    r14 = t264;

    // 0x18019899f: imul rax, r14
    rax = t265;

    // 0x1801989aa: neg rax
    rax = t266;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t267;

    // 0x1801989c6: neg rax
    rax = t268;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t269;

    // 0x1801989e2: neg rax
    rax = t270;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t271;

    // 0x180198a01: xor r8, rdi
    r8 = t272;

    // 0x180198a04: xor r8, rax
    r8 = t273;

    // 0x180198a11: imul rax, r14
    rax = t274;

    // 0x180198a1c: sub r9, rax
    r9 = t275;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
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
    *(uint8_t*)0x7fff001fee7f = t283;
    *(uint8_t*)0x7fff001fee7e = t284;
    *(uint8_t*)0x7fff001fee7d = t285;
    *(uint8_t*)0x7fff001fee7c = t286;
    *(uint8_t*)0x7fff001fee7b = t287;
    *(uint8_t*)0x7fff001fee7a = t288;
    *(uint8_t*)0x7fff001fee79 = t289;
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
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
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
    *(uint8_t*)0x7fff001feebf = t297;
    *(uint8_t*)0x7fff001feebe = t298;
    *(uint8_t*)0x7fff001feebd = t299;
    *(uint8_t*)0x7fff001feebc = t300;
    *(uint8_t*)0x7fff001feebb = t301;
    *(uint8_t*)0x7fff001feeba = t302;
    *(uint8_t*)0x7fff001feeb9 = t303;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t304;
    *(uint8_t*)0x7fff001feec6 = t305;
    *(uint8_t*)0x7fff001feec5 = t306;
    *(uint8_t*)0x7fff001feec4 = t307;
    *(uint8_t*)0x7fff001feec3 = t308;
    *(uint8_t*)0x7fff001feec2 = t309;
    *(uint8_t*)0x7fff001feec1 = t310;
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
    *(uint8_t*)0x7fff001feee7 = t311;
    *(uint8_t*)0x7fff001feee6 = t312;
    *(uint8_t*)0x7fff001feee5 = t313;
    *(uint8_t*)0x7fff001feee4 = t314;
    *(uint8_t*)0x7fff001feee3 = t315;
    *(uint8_t*)0x7fff001feee2 = t316;
    *(uint8_t*)0x7fff001feee1 = t317;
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
    *(uint8_t*)0x7fff001feeff = t318;
    *(uint8_t*)0x7fff001feefe = t319;
    *(uint8_t*)0x7fff001feefd = t320;
    *(uint8_t*)0x7fff001feefc = t321;
    *(uint8_t*)0x7fff001feefb = t322;
    *(uint8_t*)0x7fff001feefa = t323;
    *(uint8_t*)0x7fff001feef9 = t324;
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
    *(uint8_t*)0x7fff001fef0f = t325;
    *(uint8_t*)0x7fff001fef0e = t326;
    *(uint8_t*)0x7fff001fef0d = t327;
    *(uint8_t*)0x7fff001fef0c = t328;
    *(uint8_t*)0x7fff001fef0b = t329;
    *(uint8_t*)0x7fff001fef0a = t330;
    *(uint8_t*)0x7fff001fef09 = t331;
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
    *(uint8_t*)0x7fff001fef37 = t332;
    *(uint8_t*)0x7fff001fef36 = t333;
    *(uint8_t*)0x7fff001fef35 = t334;
    *(uint8_t*)0x7fff001fef34 = t335;
    *(uint8_t*)0x7fff001fef33 = t336;
    *(uint8_t*)0x7fff001fef32 = t337;
    *(uint8_t*)0x7fff001fef31 = t338;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t339;
    *(uint8_t*)0x7fff001fef66 = t340;
    *(uint8_t*)0x7fff001fef65 = t341;
    *(uint8_t*)0x7fff001fef64 = t342;
    *(uint8_t*)0x7fff001fef63 = t343;
    *(uint8_t*)0x7fff001fef62 = t344;
    *(uint8_t*)0x7fff001fef61 = t345;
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
    *(uint8_t*)0x7fff001fef7f = t346;
    *(uint8_t*)0x7fff001fef7e = t347;
    *(uint8_t*)0x7fff001fef7d = t348;
    *(uint8_t*)0x7fff001fef7c = t349;
    *(uint8_t*)0x7fff001fef7b = t350;
    *(uint8_t*)0x7fff001fef7a = t351;
    *(uint8_t*)0x7fff001fef79 = t352;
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
    *(uint8_t*)0x7fff001fefbf = t353;
    *(uint8_t*)0x7fff001fefbe = t354;
    *(uint8_t*)0x7fff001fefbd = t355;
    *(uint8_t*)0x7fff001fefbc = t356;
    *(uint8_t*)0x7fff001fefbb = t357;
    *(uint8_t*)0x7fff001fefba = t358;
    *(uint8_t*)0x7fff001fefb9 = t359;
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

    // 0x1803a25e7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800f3690: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800f369e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1800f36b3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181410d71: push rbp
    *(uint8_t*)0x7fff001fee37 = t353;
    *(uint8_t*)0x7fff001fee36 = t354;
    *(uint8_t*)0x7fff001fee35 = t355;
    *(uint8_t*)0x7fff001fee34 = t356;
    *(uint8_t*)0x7fff001fee33 = t357;
    *(uint8_t*)0x7fff001fee32 = t358;
    *(uint8_t*)0x7fff001fee31 = t359;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181410da3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9b16048bdca3fe8f;

    // 0x181410da6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181410db7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9b16048bdca3fe90;

    // 0x181410e15: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2946;

    // 0x181410e43: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xa4;
    *(uint8_t*)0x7fff001fee16 = 0x83;
    *(uint8_t*)0x7fff001fee15 = 0xfd;
    *(uint8_t*)0x7fff001fee14 = 0x89;
    *(uint64_t*)0x7fff001fee10 = v3006;

    // 0x181410e7e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3063;

    // 0x181410e94: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v3091;

    // 0x181410eb1: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2849;

    // 0x181410ebc: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3143;

    // 0x181410ee0: cmp r15, r14
    *(bytes<0>*)<sym> = 0x62a1b744087ca4a;

    // 0x181410eeb: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x53;
    *(uint8_t*)0x7fff001fede6 = 0xc6;
    *(uint8_t*)0x7fff001fede5 = 0x17;
    *(uint8_t*)0x7fff001fede4 = 0x93;
    *(uint8_t*)0x7fff001fede3 = 0x42;
    *(uint8_t*)0x7fff001fede2 = 0x6c;
    *(uint8_t*)0x7fff001fede1 = 0x7b;
    *(uint64_t*)0x7fff001fede0 = v3199;

    // 0x181410ef4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t360;
    *(uint8_t*)0x7fff001fedce = t361;
    *(uint8_t*)0x7fff001fedcd = t362;
    *(uint8_t*)0x7fff001fedcc = t363;
    *(uint8_t*)0x7fff001fedcb = t364;
    *(uint8_t*)0x7fff001fedca = t365;
    *(uint8_t*)0x7fff001fedc9 = t366;
    *(uint64_t*)0x7fff001fedc8 = v3212;

    // 0x181410f05: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t367;
    *(uint8_t*)0x7fff001fed86 = t368;
    *(uint8_t*)0x7fff001fed85 = t369;
    *(uint8_t*)0x7fff001fed84 = t370;
    *(uint8_t*)0x7fff001fed83 = t371;
    *(uint8_t*)0x7fff001fed82 = t372;
    *(uint8_t*)0x7fff001fed81 = t373;
    *(uint64_t*)0x7fff001fed80 = v3227;

    // 0x181410f14: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t374;
    *(uint8_t*)0x7fff001fed8e = t375;
    *(uint8_t*)0x7fff001fed8d = t376;
    *(uint8_t*)0x7fff001fed8c = t377;
    *(uint8_t*)0x7fff001fed8b = t378;
    *(uint8_t*)0x7fff001fed8a = t379;
    *(uint8_t*)0x7fff001fed89 = t380;
    *(uint64_t*)0x7fff001fed88 = v3240;

    // 0x181410f23: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t381;
    *(uint8_t*)0x7fff001fed36 = t382;
    *(uint8_t*)0x7fff001fed35 = t383;
    *(uint8_t*)0x7fff001fed34 = t384;
    *(uint8_t*)0x7fff001fed33 = t385;
    *(uint8_t*)0x7fff001fed32 = t386;
    *(uint8_t*)0x7fff001fed31 = t387;
    *(uint64_t*)0x7fff001fed30 = v3253;

    // 0x181410f32: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3266;

    // 0x181410f41: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x25;
    *(uint8_t*)0x7fff001feda6 = 0x4e;
    *(uint8_t*)0x7fff001feda5 = 0xc5;
    *(uint8_t*)0x7fff001feda4 = 0x16;
    *(uint8_t*)0x7fff001feda3 = 0x5f;
    *(uint8_t*)0x7fff001feda2 = 0xda;
    *(uint8_t*)0x7fff001feda1 = 0x6;
    *(uint64_t*)0x7fff001feda0 = v3279;

    // 0x181410f52: mov qword ptr [r14 + rdx], rax
    *(uint8_t*)0x7fff001fed1f = t381;
    *(uint8_t*)0x7fff001fed1e = t382;
    *(uint8_t*)0x7fff001fed1d = t383;
    *(uint8_t*)0x7fff001fed1c = t384;
    *(uint8_t*)0x7fff001fed1b = t385;
    *(uint8_t*)0x7fff001fed1a = t386;
    *(uint8_t*)0x7fff001fed19 = t387;
    *(uint64_t*)0x7fff001fed18 = v3253;

    // 0x181410f83: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t388;
    *(uint8_t*)0x7fff001fedf6 = t389;
    *(uint8_t*)0x7fff001fedf5 = t390;
    *(uint8_t*)0x7fff001fedf4 = t391;
    *(uint8_t*)0x7fff001fedf3 = t392;
    *(uint8_t*)0x7fff001fedf2 = t393;
    *(uint8_t*)0x7fff001fedf1 = t394;
    *(uint64_t*)0x7fff001fedf0 = v3360;

    // 0x181410fab: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3197;

    // 0x181410fb2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3429;

    // 0x181410fc5: cmp r15, r9
    *(bytes<0>*)<sym> = 0x8b5693de1668ae04;

    // 0x181410fcb: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x181410fd8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8b5693de1668ae03;

    // 0x181410fde: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xdd;
    *(uint8_t*)0x7fff001fedc6 = 0xe0;
    *(uint8_t*)0x7fff001fedc5 = 0x73;
    *(uint8_t*)0x7fff001fedc4 = 0xfc;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0xfb;
    *(uint8_t*)0x7fff001fedc1 = 0xa0;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x181410fef: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t395;
    *(uint8_t*)0x7fff001fed3e = t396;
    *(uint8_t*)0x7fff001fed3d = t397;
    *(uint8_t*)0x7fff001fed3c = t398;
    *(uint8_t*)0x7fff001fed3b = t399;
    *(uint8_t*)0x7fff001fed3a = t400;
    *(uint8_t*)0x7fff001fed39 = t401;
    *(uint64_t*)0x7fff001fed38 = v3516;

    // 0x1814110a7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t402;
    *(uint8_t*)0x7fff001fedee = t403;
    *(uint8_t*)0x7fff001feded = t404;
    *(uint8_t*)0x7fff001fedec = t405;
    *(uint8_t*)0x7fff001fedeb = t406;
    *(uint8_t*)0x7fff001fedea = t407;
    *(uint8_t*)0x7fff001fede9 = t408;
    *(uint64_t*)0x7fff001fede8 = v3225;

    // 0x1814110b9: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x181411121: cmp r12, rax
    *(bytes<0>*)<sym> = t409;

    // 0x18141112c: and eax, r9d
    *(bytes<0>*)<sym> = t410;

    // 0x181411132: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t411;
    *(uint8_t*)0x7fff001fed7e = t412;
    *(uint8_t*)0x7fff001fed7d = t413;
    *(uint8_t*)0x7fff001fed7c = t414;
    *(uint8_t*)0x7fff001fed7b = t415;
    *(uint8_t*)0x7fff001fed7a = t416;
    *(uint8_t*)0x7fff001fed79 = t417;
    *(uint64_t*)0x7fff001fed78 = v3893;

    // 0x1814111bc: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4044;

    // 0x1814111d9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x30;
    *(uint8_t*)0x7fff001fed56 = 0x72;
    *(uint8_t*)0x7fff001fed55 = 0x49;
    *(uint8_t*)0x7fff001fed54 = 0x9;
    *(uint8_t*)0x7fff001fed53 = 0x90;
    *(uint8_t*)0x7fff001fed52 = 0xad;
    *(uint8_t*)0x7fff001fed51 = 0xcc;
    *(uint64_t*)0x7fff001fed50 = v4077;

    // 0x1814111e6: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x181411223: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001fed1f = t418;
    *(uint8_t*)0x7fff001fed1e = t419;
    *(uint8_t*)0x7fff001fed1d = t420;
    *(uint8_t*)0x7fff001fed1c = t421;
    *(uint8_t*)0x7fff001fed1b = t422;
    *(uint8_t*)0x7fff001fed1a = t423;
    *(uint8_t*)0x7fff001fed19 = t424;
    *(uint64_t*)0x7fff001fed18 = v4150;

    // 0x181411246: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x25;
    *(uint8_t*)0x7fff001fed5e = 0x61;
    *(uint8_t*)0x7fff001fed5d = 0x5a;
    *(uint8_t*)0x7fff001fed5c = 0x11;
    *(uint8_t*)0x7fff001fed5b = 0x1f;
    *(uint8_t*)0x7fff001fed5a = 0x16;
    *(uint8_t*)0x7fff001fed59 = 0x75;
    *(uint64_t*)0x7fff001fed58 = v4201;

    // 0x181411253: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x181411293: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001fed1f = t425;
    *(uint8_t*)0x7fff001fed1e = t426;
    *(uint8_t*)0x7fff001fed1d = t427;
    *(uint8_t*)0x7fff001fed1c = t428;
    *(uint8_t*)0x7fff001fed1b = t429;
    *(uint8_t*)0x7fff001fed1a = t430;
    *(uint8_t*)0x7fff001fed19 = t431;
    *(uint64_t*)0x7fff001fed18 = v4274;

    // 0x18141129f: mov qword ptr [r8 + rbx], rcx
    *(uint8_t*)0x7fff001fed1f = 0x60;
    *(uint8_t*)0x7fff001fed1e = 0xb9;
    *(uint8_t*)0x7fff001fed1d = 0x3a;
    *(uint8_t*)0x7fff001fed1c = 0x6b;
    *(uint8_t*)0x7fff001fed1b = 0xbd;
    *(uint8_t*)0x7fff001fed1a = 0x98;
    *(uint8_t*)0x7fff001fed19 = 0xb1;
    *(uint64_t*)0x7fff001fed18 = v4289;

    // 0x1814112ba: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x70;
    *(uint8_t*)0x7fff001fed66 = 0xda;
    *(uint8_t*)0x7fff001fed65 = 0x3a;
    *(uint8_t*)0x7fff001fed64 = 0x9b;
    *(uint8_t*)0x7fff001fed63 = 0x23;
    *(uint8_t*)0x7fff001fed62 = 0x80;
    *(uint8_t*)0x7fff001fed61 = 0xda;
    *(uint64_t*)0x7fff001fed60 = v4324;

    // 0x1814112c9: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1814112d6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4362;

    // 0x181411309: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x47;
    *(uint8_t*)0x7fff001fed46 = 0xbe;
    *(uint8_t*)0x7fff001fed45 = 0xba;
    *(uint8_t*)0x7fff001fed44 = 0xf;
    *(uint8_t*)0x7fff001fed43 = 0x6a;
    *(uint8_t*)0x7fff001fed42 = 0x28;
    *(uint8_t*)0x7fff001fed41 = 0x34;
    *(uint64_t*)0x7fff001fed40 = v4433;

    // 0x18141143a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4781;

    // 0x18141147b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t432;
    *(uint8_t*)0x7fff001fed4e = t433;
    *(uint8_t*)0x7fff001fed4d = t434;
    *(uint8_t*)0x7fff001fed4c = t435;
    *(uint8_t*)0x7fff001fed4b = t436;
    *(uint8_t*)0x7fff001fed4a = t437;
    *(uint8_t*)0x7fff001fed49 = t438;
    *(uint64_t*)0x7fff001fed48 = v4865;

    // 0x18141148b: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t439;
    *(uint8_t*)0x7fff001fed76 = t440;
    *(uint8_t*)0x7fff001fed75 = t441;
    *(uint8_t*)0x7fff001fed74 = t442;
    *(uint8_t*)0x7fff001fed73 = t443;
    *(uint8_t*)0x7fff001fed72 = t444;
    *(uint8_t*)0x7fff001fed71 = t445;
    *(uint64_t*)0x7fff001fed70 = v4533;

    // 0x181411501: and r8d, r11d
    *(bytes<0>*)<sym> = t446;

    // 0x181411504: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t447;
    *(uint8_t*)0x7fff001fee1e = t448;
    *(uint8_t*)0x7fff001fee1d = t449;
    *(uint8_t*)0x7fff001fee1c = t450;
    *(uint8_t*)0x7fff001fee1b = t451;
    *(uint8_t*)0x7fff001fee1a = t452;
    *(uint8_t*)0x7fff001fee19 = t453;
    *(uint64_t*)0x7fff001fee18 = v5029;

    // 0x18141152c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5082;

    // 0x181411543: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x99a33b8ae9e82ff3;

    // 0x18141154d: mov dword ptr [rbp - 0x54], edi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x181411590: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb5b5b3960e34cc3c;

    // 0x1814115d0: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x14d7 = 0x0;
    *(uint8_t*)0x14d6 = 0x0;
    *(uint8_t*)0x14d5 = 0x0;
    *(uint8_t*)0x14d4 = 0x0;
    *(uint8_t*)0x14d3 = 0x0;
    *(uint8_t*)0x14d2 = 0x0;
    *(uint8_t*)0x14d1 = 0x13;
    *(uint64_t*)0x14d0 = v5271;

    // 0x1814115e8: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbfadaa181fbe035;

    // 0x1814115f3: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x181411669: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t454;
    *(uint8_t*)0x7fff001fedf6 = t455;
    *(uint8_t*)0x7fff001fedf5 = t456;
    *(uint8_t*)0x7fff001fedf4 = t457;
    *(uint8_t*)0x7fff001fedf3 = t458;
    *(uint8_t*)0x7fff001fedf2 = t459;
    *(uint8_t*)0x7fff001fedf1 = t460;
    *(uint64_t*)0x7fff001fedf0 = v5473;

    // 0x181411676: mov r10d, r14d
    *(bytes<0>*)<sym> = t461;

    // 0x181411679: and r10d, edi
    *(bytes<0>*)<sym> = t462;

    // 0x181411681: mov edx, r14d
    *(bytes<0>*)<sym> = t461;

    // 0x181411684: and edx, eax
    *(bytes<0>*)<sym> = t463;

    // 0x181411686: add edx, edx
    *(bytes<0>*)<sym> = t464;

    // 0x181411688: add eax, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x18141168b: and eax, edi
    *(bytes<0>*)<sym> = t466;

    // 0x18141168d: neg edx
    *(bytes<0>*)<sym> = t467;

    // 0x18141168f: add edx, r14d
    *(bytes<0>*)<sym> = t468;

    // 0x181411692: add edx, 0x448e
    *(bytes<0>*)<sym> = t469;

    // 0x181411698: and edx, edi
    *(bytes<0>*)<sym> = t470;

    // 0x1814116a1: mov esi, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x1814116a3: and esi, edi
    *(bytes<0>*)<sym> = t472;

    // 0x1814116ac: and r8d, 0x5ba5f6
    *(bytes<0>*)<sym> = t473;

    // 0x1814116b6: cmp edx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x1814116bc: cmp eax, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x1814116bf: adc ebx, 0x6dd2fb
    *(bytes<0>*)<sym> = t476;

    // 0x1814116c7: sub eax, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x1814116ca: sub eax, r9d
    *(bytes<0>*)<sym> = t478;

    // 0x1814116d7: and r10d, edi
    *(bytes<0>*)<sym> = t479;

    // 0x1814116da: and ebx, edi
    *(bytes<0>*)<sym> = t480;

    // 0x1814116ea: and eax, 0x5565
    *(bytes<0>*)<sym> = t481;

    // 0x1814116f2: cmp r10d, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x1814116f9: or r8d, r9d
    *(bytes<0>*)<sym> = t483;

    // 0x1814116fc: neg r8d
    *(bytes<0>*)<sym> = t484;

    // 0x181411702: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t485;

    // 0x18141170d: and r10d, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x181411710: or r10d, r11d
    *(bytes<0>*)<sym> = t487;

    // 0x181411713: add r10d, eax
    *(bytes<0>*)<sym> = t488;

    // 0x181411716: cmp ebx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x181411718: adc edi, 0
    *(bytes<0>*)<sym> = t490;

    // 0x18141171b: sub edi, r10d
    *(bytes<0>*)<sym> = t491;

    // 0x18141172b: add edi, 0x22ab2
    *(bytes<0>*)<sym> = t492;

    // 0x1814117bc: and r14d, 0x1696b54
    *(bytes<0>*)<sym> = t493;

    // 0x1814117c5: cmp rdx, r10
    *(bytes<0>*)<sym> = t494;

    // 0x1814117cb: or ebx, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x1814117ce: cmp r10, rdi
    *(bytes<0>*)<sym> = t496;

    // 0x1814117d1: adc r8d, 0
    *(bytes<0>*)<sym> = t497;

    // 0x1814117d5: sub r8d, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x1814117d8: add r8d, 0x1b4b5aa
    *(bytes<0>*)<sym> = t499;

    // 0x18141180a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t500;
    *(uint8_t*)0x7fff001fedee = t501;
    *(uint8_t*)0x7fff001feded = t502;
    *(uint8_t*)0x7fff001fedec = t503;
    *(uint8_t*)0x7fff001fedeb = t504;
    *(uint8_t*)0x7fff001fedea = t505;
    *(uint8_t*)0x7fff001fede9 = t506;
    *(uint64_t*)0x7fff001fede8 = v6149;

    // 0x18141187f: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6143;

    // 0x18141188c: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t507;
    *(uint8_t*)0x7fff001fee26 = t508;
    *(uint8_t*)0x7fff001fee25 = t509;
    *(uint8_t*)0x7fff001fee24 = t510;
    *(uint8_t*)0x7fff001fee23 = t511;
    *(uint8_t*)0x7fff001fee22 = t512;
    *(uint8_t*)0x7fff001fee21 = t513;
    *(uint64_t*)0x7fff001fee20 = v5880;

    // 0x181411923: mov dword ptr [rbp - 0x20], ebx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x181411959: lea r12d, [rsi + rbx]
    *(bytes<0>*)<sym> = t514;

    // 0x181411970: or r15d, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x181411973: imul r12d, r15d
    *(bytes<0>*)<sym> = t516;

    // 0x181411977: sub ebx, r12d
    *(bytes<0>*)<sym> = t517;

    // 0x18141197a: add r9d, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x18141198f: sub r8d, r11d
    *(bytes<0>*)<sym> = t519;

    // 0x1814119a9: add r8d, r11d
    *(bytes<0>*)<sym> = t520;

    // 0x1814119b0: sub esi, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x1814119b3: imul esi, r15d
    *(bytes<0>*)<sym> = t522;

    // 0x1814119c3: sub r10d, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x1814119c6: sub r10d, esi
    *(bytes<0>*)<sym> = t524;

    // 0x1814119cd: add esi, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x1814119e1: cmp r12, rax
    *(bytes<0>*)<sym> = t526;

    // 0x1814119ef: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t527;
    *(uint8_t*)0x7fff001fee46 = t528;
    *(uint8_t*)0x7fff001fee45 = t529;
    *(uint8_t*)0x7fff001fee44 = t530;
    *(uint8_t*)0x7fff001fee43 = t531;
    *(uint8_t*)0x7fff001fee42 = t532;
    *(uint8_t*)0x7fff001fee41 = t533;
    *(uint64_t*)0x7fff001fee40 = v6813;

    // 0x1814119f7: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t534;
    *(uint8_t*)0x7fff001feebe = t535;
    *(uint8_t*)0x7fff001feebd = t536;
    *(uint8_t*)0x7fff001feebc = t537;
    *(uint8_t*)0x7fff001feebb = t538;
    *(uint8_t*)0x7fff001feeba = t539;
    *(uint8_t*)0x7fff001feeb9 = t540;
    *(uint64_t*)0x7fff001feeb8 = v6826;

    // 0x1814119fc: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t541;
    *(uint8_t*)0x7fff001feec6 = t542;
    *(uint8_t*)0x7fff001feec5 = t543;
    *(uint8_t*)0x7fff001feec4 = t544;
    *(uint8_t*)0x7fff001feec3 = t545;
    *(uint8_t*)0x7fff001feec2 = t546;
    *(uint8_t*)0x7fff001feec1 = t547;
    *(uint64_t*)0x7fff001feec0 = v6248;

    // 0x181411a04: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t548;
    *(uint8_t*)0x7fff001fef66 = t549;
    *(uint8_t*)0x7fff001fef65 = t550;
    *(uint8_t*)0x7fff001fef64 = t551;
    *(uint8_t*)0x7fff001fef63 = t552;
    *(uint8_t*)0x7fff001fef62 = t553;
    *(uint8_t*)0x7fff001fef61 = t554;
    *(uint64_t*)0x7fff001fef60 = v6779;

    // 0x181411a0c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t555;
    *(uint8_t*)0x7fff001fefb6 = t556;
    *(uint8_t*)0x7fff001fefb5 = t557;
    *(uint8_t*)0x7fff001fefb4 = t558;
    *(uint8_t*)0x7fff001fefb3 = t559;
    *(uint8_t*)0x7fff001fefb2 = t560;
    *(uint8_t*)0x7fff001fefb1 = t561;
    *(uint64_t*)0x7fff001fefb0 = v6429;

    // 0x181411a14: lea eax, [rbx + r9 - 0x601b3577]
    *(bytes<0>*)<sym> = t562;

    // 0x181411a1c: mov dword ptr [r12 + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t563;
    *(uint8_t*)0x7fff001fefda = t564;
    *(uint8_t*)0x7fff001fefd9 = t565;
    *(uint32_t*)0x7fff001fefd8 = v6872;

    // 0x181411a24: adc r13d, 0
    *(bytes<0>*)<sym> = t566;

    // 0x181411a28: mov dword ptr [r12 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = t567;
    *(uint8_t*)0x7fff001fefde = t568;
    *(uint8_t*)0x7fff001fefdd = t569;
    *(uint8_t*)0x7fff001fefdc = t570;
    *(uint32_t*)0x7fff001fefdc = v6762;

    // 0x181411a30: shl r13d, 0xa
    *(bytes<0>*)<sym> = t571;

    // 0x181411a34: or r8d, r13d
    *(bytes<0>*)<sym> = t572;

    // 0x181411a6c: sub edi, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x181411a72: mov ebx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x181411a74: sub ebx, r8d
    *(bytes<0>*)<sym> = t575;

    // 0x181411a77: add r8d, edi
    *(bytes<0>*)<sym> = t576;

    // 0x181411a7a: sub ebx, edi
    *(bytes<0>*)<sym> = t577;

    // 0x181411a80: imul ebx, edi
    *(bytes<0>*)<sym> = t578;

    // 0x181411a83: add ebx, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x181411a86: mov dword ptr [r12 + 0x1a0], ebx
    *(uint8_t*)0x7fff001fefe3 = t580;
    *(uint8_t*)0x7fff001fefe2 = t581;
    *(uint8_t*)0x7fff001fefe1 = t582;
    *(uint32_t*)0x7fff001fefe0 = v7002;

    // 0x181411aa5: sub eax, esi
    *(bytes<0>*)<sym> = t583;

    // 0x181411aa7: sub eax, edx
    *(bytes<0>*)<sym> = t584;

    // 0x181411aa9: imul eax, edi
    *(bytes<0>*)<sym> = t585;

    // 0x181411aae: add eax, edx
    *(bytes<0>*)<sym> = t586;

    // 0x181411ab0: mov dword ptr [r12 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = t587;
    *(uint8_t*)0x7fff001fefe6 = t588;
    *(uint8_t*)0x7fff001fefe5 = t589;
    *(uint8_t*)0x7fff001fefe4 = t590;
    *(uint32_t*)0x7fff001fefe4 = v7091;

    // 0x181411abc: mov dword ptr [r12 + 0x1a8], esi
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x18039fde5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xfd;
    *(uint64_t*)0x7fff001fee38 = 0x18039fdea;

    // 0x18039fdf2: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xfd;
    *(uint64_t*)0x7fff001feff8 = 0x18039fdf7;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t591;
    *(uint8_t*)0x7fff001feff6 = t592;
    *(uint8_t*)0x7fff001feff5 = t593;
    *(uint8_t*)0x7fff001feff4 = t594;
    *(uint8_t*)0x7fff001feff3 = t595;
    *(uint8_t*)0x7fff001feff2 = t596;
    *(uint8_t*)0x7fff001feff1 = t597;
    *(uint64_t*)0x7fff001feff0 = v7343;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t598;
    *(uint8_t*)0x7fff001fefee = t599;
    *(uint8_t*)0x7fff001fefed = t600;
    *(uint8_t*)0x7fff001fefec = t601;
    *(uint8_t*)0x7fff001fefeb = t602;
    *(uint8_t*)0x7fff001fefea = t603;
    *(uint8_t*)0x7fff001fefe9 = t604;
    *(uint64_t*)0x7fff001fefe8 = v7347;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t605;
    *(uint8_t*)0x7fff001fefe6 = t606;
    *(uint8_t*)0x7fff001fefe5 = t607;
    *(uint8_t*)0x7fff001fefe4 = t608;
    *(uint8_t*)0x7fff001fefe3 = t609;
    *(uint8_t*)0x7fff001fefe2 = t610;
    *(uint8_t*)0x7fff001fefe1 = t611;
    *(uint64_t*)0x7fff001fefe0 = v7363;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t612;
    *(uint8_t*)0x7fff001fefde = t613;
    *(uint8_t*)0x7fff001fefdd = t614;
    *(uint8_t*)0x7fff001fefdc = t615;
    *(uint8_t*)0x7fff001fefdb = t616;
    *(uint8_t*)0x7fff001fefda = t617;
    *(uint8_t*)0x7fff001fefd9 = t618;
    *(uint64_t*)0x7fff001fefd8 = v7321;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t619;
    *(uint8_t*)0x7fff001fefd6 = t620;
    *(uint8_t*)0x7fff001fefd5 = t621;
    *(uint8_t*)0x7fff001fefd4 = t622;
    *(uint8_t*)0x7fff001fefd3 = t623;
    *(uint8_t*)0x7fff001fefd2 = t624;
    *(uint8_t*)0x7fff001fefd1 = t625;
    *(uint64_t*)0x7fff001fefd0 = v7355;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xfcf12340855bb172: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t626;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t626;

    // 0xfcf12340855bb174: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t627;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t627;

    // 0xfcf12340855bb176: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t628;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t628;

    // 0xfcf12340855bb178: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t629;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t629;

    // 0xfcf12340855bb17a: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t630;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t630;

    // 0xfcf12340855bb17c: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t631;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t631;

    // 0xfcf12340855bb17e: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t632;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t632;

    // 0xfcf12340855bb180: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t633;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t633;

    // 0xfcf12340855bb182: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t634;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t634;

    // 0xfcf12340855bb184: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t635;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t635;

    // 0xfcf12340855bb186: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t636;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t636;

    // 0xfcf12340855bb188: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t637;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t637;

    // 0xfcf12340855bb18a: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t638;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t638;

    // 0xfcf12340855bb18c: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t639;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t639;

    // 0xfcf12340855bb18e: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t640;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t640;

    // 0xfcf12340855bb190: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t641;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t641;

    // 0xfcf12340855bb192: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t642;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t642;

    // 0xfcf12340855bb194: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t643;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t643;

    // 0xfcf12340855bb196: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t644;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t644;

    // 0xfcf12340855bb198: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t645;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t645;

    // 0xfcf12340855bb19a: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t646;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t646;

    // 0xfcf12340855bb19c: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t647;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t647;

    // 0xfcf12340855bb19e: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t648;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t648;

    // 0xfcf12340855bb1a0: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t649;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t649;

    // 0xfcf12340855bb1a2: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t650;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t650;

    // 0xfcf12340855bb1a4: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t651;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t651;

    // 0xfcf12340855bb1a6: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t652;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t652;

    // 0xfcf12340855bb1a8: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t653;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t653;

    // 0xfcf12340855bb1aa: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t654;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t654;

    // 0xfcf12340855bb1ac: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t655;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t655;

    // 0xfcf12340855bb1ae: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t656;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t656;

    // 0xfcf12340855bb1b0: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t657;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t657;

    // 0xfcf12340855bb1b2: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t658;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t658;

    // 0xfcf12340855bb1b4: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t659;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t659;

    // 0xfcf12340855bb1b6: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t660;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t660;

    // 0xfcf12340855bb1b8: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t661;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t661;

    // 0xfcf12340855bb1ba: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t662;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t662;

    // 0xfcf12340855bb1bc: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t663;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t663;

    // 0xfcf12340855bb1be: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t664;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t664;

    // 0xfcf12340855bb1c0: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t665;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t665;

    // 0xfcf12340855bb1c2: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t666;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t666;

    // 0xfcf12340855bb1c4: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t667;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t667;

    // 0xfcf12340855bb1c6: add byte ptr [rax], al
    *(uint8_t*)0x56b3ccb247ff5cb4 = t668;
    *(uint8_t*)0x56b3ccb247ff5cb4 = t668;
```
