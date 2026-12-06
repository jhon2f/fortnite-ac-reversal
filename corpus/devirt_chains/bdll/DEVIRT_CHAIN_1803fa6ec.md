# Devirtualized pseudocode — chain bdll_1803fa6ec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fa6ec` |
| seed | `0x9443a87c5fe2e758` |
| insns_emulated | `3652` |
| expected_insns | `918` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe2f0be4fd4bbe756` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 923 |
| raw mem_writes | 6370 |
| stmts after lifting | 2131 |
| constant-only writes before fold | 1049 |
| constant-only writes after fold  | 1049 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 548 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x245ade9467edc39a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xe2f0be4fd4bbe758
```

## CSE common sub-expressions

```
    t1 = (v3451 ^ v3449)
    t2 = (v3453 * v3449)
    t3 = (v3464 >> 0x3c)
    t4 = (v3473 >> 0x20)
    t5 = (v3475 >> (zext<64>(extract<7:0>(v3466)) & 0x3f))
    t6 = (v3491 ^ v3489)
    t7 = (v3493 * v3489)
    t8 = (v3504 >> 0x3c)
    t9 = (v3513 >> 0x20)
   t10 = (v3515 >> (zext<64>(extract<7:0>(v3506)) & 0x3f))
   t11 = (v3482 ^ v3460)
   t12 = (v3529 * v3449)
   t13 = (v3522 ^ v3500)
   t14 = (v3540 * v3489)
   t15 = (v3555 ^ v3553)
   t16 = (v3557 * v3553)
   t17 = (v3568 >> 0x3c)
   t18 = (v3577 >> 0x20)
   t19 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t20 = (v3586 ^ v3564)
   t21 = (v3593 * v3553)
   t22 = (v3600 ^ v3536)
   t23 = (v3613 ^ v3611)
   t24 = (v3626 * v3611)
   t25 = (v3637 >> 0x3c)
   t26 = (v3646 >> 0x20)
   t27 = (v3648 >> (zext<64>(extract<7:0>(v3639)) & 0x3f))
   t28 = (v3662 ^ v3604)
   t29 = (v3655 ^ v3633)
   t30 = (v3671 * v3611)
   t31 = (v3678 ^ v3536)
   t32 = (v3689 ^ v3682)
   t33 = (v3551 ^ v3536)
   t34 = (v3716 + v3698)
   t35 = (v3691 | v3664)
   t36 = concat(0x0, ((v3738 == 1) ? 0x1 : 0x0))
   t37 = (v3744 ^ v3742)
   t38 = (v3746 * v3742)
   t39 = (v3757 >> 0x3c)
   t40 = (v3766 >> 0x20)
   t41 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t42 = (v3775 ^ v3753)
   t43 = (v3782 * v3742)
   t44 = (v3789 ^ v3536)
   t45 = concat(0x0, ((v3815 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3984)
   t47 = (v3718 * v3992)
   t48 = (v4180 - v4152)
   t49 = (v4182 + 0x37d46)
   t50 = (v4198 + v4152)
   t51 = (v4402 - v4394)
   t52 = (v4412 + v4404)
   t53 = (v4523 - v4515)
   t54 = (v4535 ^ v4533)
   t55 = (v4537 * v4533)
   t56 = (v4548 >> 0x3c)
   t57 = (v4557 >> 0x20)
   t58 = (v4559 >> (zext<64>(extract<7:0>(v4550)) & 0x3f))
   t59 = (v4573 + v4525)
   t60 = (v4566 ^ v4544)
   t61 = (v4583 * v4533)
   t62 = (v4596 ^ v4594)
   t63 = (v4598 * v4594)
   t64 = (v4609 >> 0x3c)
   t65 = (v4618 >> 0x20)
   t66 = (v4620 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
   t67 = (v4627 ^ v4605)
   t68 = (v4634 * v4594)
   t69 = (v4641 ^ v4590)
   t70 = (v4652 ^ v4645)
   t71 = (v4663 ^ v4661)
   t72 = (v4665 * v4661)
   t73 = (v4676 >> 0x3c)
   t74 = (v4685 >> 0x20)
   t75 = (v4687 >> (zext<64>(extract<7:0>(v4678)) & 0x3f))
   t76 = (v4694 ^ v4672)
   t77 = (v4701 * v4661)
   t78 = (v4708 ^ v4590)
   t79 = (v4719 ^ v4712)
   t80 = (v4745 - v4743)
   t81 = (v4721 | v4654)
   t82 = concat(extract<63:8>(v4654), ((v4777 == 1) ? 0x1 : 0x0))
   t83 = (v4783 ^ v4781)
   t84 = (v4785 * v4781)
   t85 = (v4796 >> 0x3c)
   t86 = (v4805 >> 0x20)
   t87 = (v4807 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
   t88 = (v4814 ^ v4792)
   t89 = (v4821 * v4781)
   t90 = concat(extract<63:8>(v4654), (((v4777 == 1) ? 0x1 : 0x0) & 0x1))
   t91 = (v4828 ^ v4590)
   t92 = concat(0x0, ((v4861 == 1) ? 0x1 : 0x0))
   t93 = (v4869 ^ v4867)
   t94 = (v4871 * v4867)
   t95 = (v4882 >> 0x3c)
   t96 = (v4891 >> 0x20)
   t97 = (v4893 >> (zext<64>(extract<7:0>(v4884)) & 0x3f))
   t98 = zext<?>(v4908)
   t99 = zext<?>(v4911)
  t100 = (v4900 ^ v4878)
  t101 = (v4921 * v4867)
  t102 = (v4928 ^ v4590)
  t103 = (v4932 - v4515)
  t104 = (v4947 - v4768)
  t105 = (v5003 + v4955)
  t106 = (v5005 * v4919)
  t107 = (v5341 - v4515)
  t108 = (v5351 - v4768)
  t109 = (v5359 - v5158)
  t110 = (v5375 + v5367)
  t111 = (v4743 + v3830)
  t112 = (v5385 + v4768)
  t113 = (v5393 + v5158)
  t114 = (v5409 + v5401)
  t115 = (v5486 * v5512)
  t116 = (v5553 * v3869)
  t117 = (v5555 - v5559)
  t118 = (v5591 | v5571)
  t119 = (v5561 * v5598)
  t120 = (v5616 + v5559)
  t121 = zext<?>(v5630)
  t122 = zext<?>(v5633)
  t123 = zext<?>(v5641)
  t124 = zext<?>(v5644)
  t125 = zext<?>(v5652)
  t126 = zext<?>(v5661)
  t127 = zext<?>(v5664)
  t128 = zext<?>(v5675)
  t129 = zext<?>(v5684)
  t130 = (v5692 >> 0x19)
  t131 = zext<?>(v5701)
  t132 = zext<?>(v5704)
  t133 = (v5712 >> 0x18)
  t134 = zext<?>(v5721)
  t135 = zext<?>(v5729)
  t136 = zext<?>(v5738)
  t137 = zext<?>(v5754)
  t138 = zext<?>(v5765)
  t139 = zext<?>(v5787)
  t140 = zext<?>(v5796)
  t141 = zext<?>(v5805)
  t142 = zext<?>(v5814)
  t143 = concat(0x0, ((v5835 == 0) ? 0x1 : 0x0))
  t144 = concat(0x0, (((~(v5861) & ~(v5865)) == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0))
  t146 = (v5899 >> 0x32)
  t147 = (v3934 >> 0x31)
  t148 = zext<?>(v5915)
  t149 = zext<?>(v5923)
  t150 = zext<?>(v5934)
  t151 = zext<?>(v5945)
  t152 = zext<?>(v5954)
  t153 = zext<?>(v5957)
  t154 = zext<?>(v5960)
  t155 = zext<?>(v5971)
  t156 = (v5961 << 0x19)
  t157 = (v5979 | v5884)
  t158 = zext<?>(v5993)
  t159 = concat(extract<63:16>(v5924), (extract<15:0>(v5923) + zext<?>(v6003)))
  t160 = zext<?>(v6017)
  t161 = zext<?>(v6028)
  t162 = zext<?>(v6036)
  t163 = zext<?>(v6045)
  t164 = concat(0x0, ((v6066 == 0) ? 0x1 : 0x0))
  t165 = concat(0x0, ((v6083 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6087)
  t167 = zext<?>(v6095)
  t168 = zext<?>(v6103)
  t169 = zext<?>(v6112)
  t170 = concat(0x0, (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6144)
  t172 = concat(0x0, ((v6151 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v6155)
  t174 = zext<?>(v6163)
  t175 = concat(extract<63:8>(v6194), (((~(v6173) & ~(v6177)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v6209)
  t177 = concat(0x0, ((((~(v5861) & ~(v5865)) == 1) ? 0x1 : 0x0) | (((~(v6173) & ~(v6177)) == 1) ? 0x1 : 0x0)))
  t178 = zext<?>(v6226)
  t179 = zext<?>(v6229)
  t180 = zext<?>(v6234)
  t181 = zext<?>(v6242)
  t182 = zext<?>(v6251)
  t183 = zext<?>(v6260)
  t184 = zext<?>(v6269)
  t185 = (v6270 << 0x32)
  t186 = (v5986 & v6285)
  t187 = (v6287 - v5620)
  t188 = (v6294 + v6278)
  t189 = (v6316 - v5620)
  t190 = (v5620 + v6312)
  t191 = (v6318 - v6312)
  t192 = (v6334 * v6342)
  t193 = (v6344 + v6326)
  t194 = (v6104 << 0x19)
  t195 = (v6367 + v5685)
  t196 = (v6374 & v6285)
  t197 = (v6230 << 0x32)
  t198 = (v6382 | v6389)
  t199 = (v6405 - v6403)
  t200 = (v6415 * v6407)
  t201 = (v6403 + v6417)
  t202 = (v6407 - v6417)
  t203 = (v6396 >> 0x39)
  t204 = (v6463 - v6421)
  t205 = (v6470 + v6480)
  t206 = (v6429 - v6480)
  t207 = (v6492 * v6342)
  t208 = (v6500 + v6484)
  t209 = (v6523 - v6441)
  t210 = (v6533 + v6525)
  t211 = (v6535 * v5512)
  t212 = (v6549 + v6543)
  t213 = (v6578 * v6580)
  t214 = (v6588 * v6582)
  t215 = (v6594 * v6582)
  t216 = (v6590 + v6580)
  t217 = (v6610 - v6600)
  t218 = (v6758 + v6612)
  t219 = (v6762 - v6634)
  t220 = (v6778 + v6770)
  t221 = (v6602 + v6634)
  t222 = (v6596 - v6634)
  t223 = (v6342 | v6310)
  t224 = (v6818 * v6826)
  t225 = (v6833 + v6810)
  t226 = (v6856 | v6858)
  t227 = (v6867 | v6826)
  t228 = (v6897 * v6887)
  t229 = (v6927 - v6929)
  t230 = (v6939 + v6929)
  t231 = (v6951 - v6943)
  t232 = (v6961 + v6953)
  t233 = (v6975 - v6943)
  t234 = (v6993 + v6985)
  t235 = (v7118 - v6943)
  t236 = (v7143 - v7141)
  t237 = (v7159 + v7151)
  t238 = (v6943 + v7141)
  t239 = (v7193 + v7185)
  t240 = (v7267 * v7269)
  t241 = (v7269 * v7275)
  t242 = (v7281 + v7277)
  t243 = (v7277 - v7291)
  t244 = (v7303 + v7295)
  t245 = (v7305 * v4919)
  t246 = (v7295 - v7313)
  t247 = (v7327 + v7325)
  t248 = (v7271 + v7228)
  t249 = (v7341 + v7291)
  t250 = (v7349 + v7313)
  t251 = (v7373 + v7365)
  t252 = (v7375 + v5434)
  t253 = (v7575 << 0x39)
  t254 = (v7577 | v7431)
  t255 = (v7593 * v7591)
  t256 = (v7599 >> 0x20)
  t257 = (v7608 >> 0x3c)
  t258 = (v7601 >> (zext<64>(extract<7:0>(v7610)) & 0x3f))
  t259 = (v7617 ^ v7595)
  t260 = (v7624 * v7591)
  t261 = (v7631 ^ v7584)
  t262 = (v7662 * v7635)
  t263 = -(v7664)
  t264 = (v7680 * v7635)
  t265 = -(v7682)
  t266 = (v7698 * v7635)
  t267 = -(v7700)
  t268 = (v7716 * v7635)
  t269 = (v7722 ^ v7584)
  t270 = (v7724 ^ v7718)
  t271 = (v7738 * v7635)
  t272 = (v7744 - v7740)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2056)
  t288 = extract<55:48>(v2056)
  t289 = extract<47:40>(v2056)
  t290 = extract<39:32>(v2056)
  t291 = extract<31:24>(v2056)
  t292 = extract<23:16>(v2056)
  t293 = extract<15:8>(v2056)
  t294 = extract<63:56>(v2048)
  t295 = extract<55:48>(v2048)
  t296 = extract<47:40>(v2048)
  t297 = extract<39:32>(v2048)
  t298 = extract<31:24>(v2048)
  t299 = extract<23:16>(v2048)
  t300 = extract<15:8>(v2048)
  t301 = extract<63:56>(v2049)
  t302 = extract<55:48>(v2049)
  t303 = extract<47:40>(v2049)
  t304 = extract<39:32>(v2049)
  t305 = extract<31:24>(v2049)
  t306 = extract<23:16>(v2049)
  t307 = extract<15:8>(v2049)
  t308 = extract<63:56>(v2055)
  t309 = extract<55:48>(v2055)
  t310 = extract<47:40>(v2055)
  t311 = extract<39:32>(v2055)
  t312 = extract<31:24>(v2055)
  t313 = extract<23:16>(v2055)
  t314 = extract<15:8>(v2055)
  t315 = extract<63:56>(v2054)
  t316 = extract<55:48>(v2054)
  t317 = extract<47:40>(v2054)
  t318 = extract<39:32>(v2054)
  t319 = extract<31:24>(v2054)
  t320 = extract<23:16>(v2054)
  t321 = extract<15:8>(v2054)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2247)
  t330 = extract<55:48>(v2247)
  t331 = extract<47:40>(v2247)
  t332 = extract<39:32>(v2247)
  t333 = extract<31:24>(v2247)
  t334 = extract<23:16>(v2247)
  t335 = extract<15:8>(v2247)
  t336 = extract<63:56>(v2058)
  t337 = extract<55:48>(v2058)
  t338 = extract<47:40>(v2058)
  t339 = extract<39:32>(v2058)
  t340 = extract<31:24>(v2058)
  t341 = extract<23:16>(v2058)
  t342 = extract<15:8>(v2058)
  t343 = extract<63:56>(v2053)
  t344 = extract<55:48>(v2053)
  t345 = extract<47:40>(v2053)
  t346 = extract<39:32>(v2053)
  t347 = extract<31:24>(v2053)
  t348 = extract<23:16>(v2053)
  t349 = extract<15:8>(v2053)
  t350 = extract<63:56>(v2057)
  t351 = extract<55:48>(v2057)
  t352 = extract<47:40>(v2057)
  t353 = extract<39:32>(v2057)
  t354 = extract<31:24>(v2057)
  t355 = extract<23:16>(v2057)
  t356 = extract<15:8>(v2057)
  t357 = extract<63:56>(v2865)
  t358 = extract<55:48>(v2865)
  t359 = extract<47:40>(v2865)
  t360 = extract<39:32>(v2865)
  t361 = extract<31:24>(v2865)
  t362 = extract<23:16>(v2865)
  t363 = extract<15:8>(v2865)
  t364 = extract<63:56>(v3698)
  t365 = extract<55:48>(v3698)
  t366 = extract<47:40>(v3698)
  t367 = extract<39:32>(v3698)
  t368 = extract<31:24>(v3698)
  t369 = extract<23:16>(v3698)
  t370 = extract<15:8>(v3698)
  t371 = (v3793 - v3800)
  t372 = extract<63:56>(v3843)
  t373 = extract<55:48>(v3843)
  t374 = extract<47:40>(v3843)
  t375 = extract<39:32>(v3843)
  t376 = extract<31:24>(v3843)
  t377 = extract<23:16>(v3843)
  t378 = extract<15:8>(v3843)
  t379 = extract<63:56>(v3869)
  t380 = extract<55:48>(v3869)
  t381 = extract<47:40>(v3869)
  t382 = extract<39:32>(v3869)
  t383 = extract<31:24>(v3869)
  t384 = extract<23:16>(v3869)
  t385 = extract<15:8>(v3869)
  t386 = extract<63:56>(v3882)
  t387 = extract<55:48>(v3882)
  t388 = extract<47:40>(v3882)
  t389 = extract<39:32>(v3882)
  t390 = extract<31:24>(v3882)
  t391 = extract<23:16>(v3882)
  t392 = extract<15:8>(v3882)
  t393 = extract<63:56>(v3895)
  t394 = extract<55:48>(v3895)
  t395 = extract<47:40>(v3895)
  t396 = extract<39:32>(v3895)
  t397 = extract<31:24>(v3895)
  t398 = extract<23:16>(v3895)
  t399 = extract<15:8>(v3895)
  t400 = extract<63:56>(v3908)
  t401 = extract<55:48>(v3908)
  t402 = extract<47:40>(v3908)
  t403 = extract<39:32>(v3908)
  t404 = extract<31:24>(v3908)
  t405 = extract<23:16>(v3908)
  t406 = extract<15:8>(v3908)
  t407 = (extract<31:0>(v3942) & extract<31:0>(v3740))
  t408 = extract<63:56>(v3985)
  t409 = extract<55:48>(v3985)
  t410 = extract<47:40>(v3985)
  t411 = extract<39:32>(v3985)
  t412 = extract<31:24>(v3984)
  t413 = extract<23:16>(v3984)
  t414 = extract<15:8>(v3984)
  t415 = (v4839 - v4846)
  t416 = (((v4777 == 1) ? 0x1 : 0x0) & 0x1)
  t417 = zext<?>(v4907)
  t418 = (extract<31:0>(v4865) & v4908)
  t419 = extract<63:56>(v4919)
  t420 = extract<55:48>(v4919)
  t421 = extract<47:40>(v4919)
  t422 = extract<39:32>(v4919)
  t423 = extract<31:24>(v4911)
  t424 = extract<23:16>(v4911)
  t425 = extract<15:8>(v4911)
  t426 = extract<63:56>(v5434)
  t427 = extract<55:48>(v5434)
  t428 = extract<47:40>(v5434)
  t429 = extract<39:32>(v5434)
  t430 = extract<31:24>(v5434)
  t431 = extract<23:16>(v5434)
  t432 = extract<15:8>(v5434)
  t433 = extract<63:56>(v5494)
  t434 = extract<55:48>(v5494)
  t435 = extract<47:40>(v5494)
  t436 = extract<39:32>(v5494)
  t437 = extract<63:56>(v5512)
  t438 = extract<55:48>(v5512)
  t439 = extract<47:40>(v5512)
  t440 = extract<39:32>(v5512)
  t441 = extract<63:56>(v5534)
  t442 = extract<55:48>(v5534)
  t443 = extract<47:40>(v5534)
  t444 = extract<39:32>(v5534)
  t445 = extract<31:24>(v5534)
  t446 = extract<23:16>(v5534)
  t447 = extract<15:8>(v5534)
  t448 = extract<63:56>(v5598)
  t449 = extract<55:48>(v5598)
  t450 = extract<47:40>(v5598)
  t451 = extract<39:32>(v5598)
  t452 = extract<31:24>(v5598)
  t453 = extract<23:16>(v5598)
  t454 = extract<15:8>(v5598)
  t455 = extract<31:0>(v3934)
  t456 = (v5630 & 0x1ffffff)
  t457 = (v5641 & 0x7f951b01)
  t458 = (v5644 + v5644)
  t459 = (v5661 - v5652)
  t460 = (v5664 + 0x1951b01)
  t461 = (v5675 & 0x1ffffff)
  t462 = extract<31:0>(v5694)
  t463 = (v5701 & 0x1ffffff)
  t464 = (extract<31:0>(v5714) & 0x149b01)
  t465 = (0x1951b01 + extract<31:0>(v3934))
  t466 = (v5729 & 0x1ffffff)
  t467 = (v5738 - v5633)
  t468 = (extract<31:0>(v5694) + zext<?>(v5748))
  t469 = (v5754 - v5721)
  t470 = extract<63:56>(v5766)
  t471 = extract<55:48>(v5766)
  t472 = extract<47:40>(v5766)
  t473 = extract<39:32>(v5766)
  t474 = extract<31:24>(v5765)
  t475 = extract<23:16>(v5765)
  t476 = extract<15:8>(v5765)
  t477 = -(v5652)
  t478 = (v5787 + extract<31:0>(v3934))
  t479 = (v5796 + 0x1951b00)
  t480 = (v5805 & 0x1ffffff)
  t481 = (v5814 - 0x1ffffff)
  t482 = (v5684 - v5814)
  t483 = (v5684 - v5738)
  t484 = extract<63:56>(v5685)
  t485 = extract<55:48>(v5685)
  t486 = extract<47:40>(v5685)
  t487 = extract<39:32>(v5685)
  t488 = extract<31:24>(v5684)
  t489 = extract<23:16>(v5684)
  t490 = extract<15:8>(v5684)
  t491 = (extract<31:0>(v5908) & 0x3f32)
  t492 = (extract<31:0>(v5901) - v5915)
  t493 = (v5754 + 0xa4d80)
  t494 = (0xa4d80 - extract<31:0>(v5897))
  t495 = extract<31:0>((v5839 + v5774))
  t496 = extract<31:0>((v5946 + v5955))
  t497 = (v5957 - extract<31:0>(v5867))
  t498 = (v5960 & 0x1ffffff)
  t499 = (v5934 & 0x1ffffff)
  t500 = (v5993 - v5704)
  t501 = (v5954 - extract<31:0>(v5897))
  t502 = (v6017 & 0x1ffffff)
  t503 = (v6017 + 0xa4d7f)
  t504 = (v6036 & 0x1ffffff)
  t505 = (v6045 - 0x1ffffff)
  t506 = (v6028 - 0x1f5b280)
  t507 = (extract<31:0>(v6085) & concat(v5846, v5847, v5848, v5849))
  t508 = (v6087 | extract<31:0>(v6068))
  t509 = (v5945 + v5765)
  t510 = (0x1ffffff & v6103)
  t511 = (v6112 - v5993)
  t512 = (v5721 + extract<31:0>(v5897))
  t513 = (extract<31:0>(v6153) & extract<31:0>(v5897))
  t514 = (v6155 | extract<31:0>(v6135))
  t515 = (v5971 - v6045)
  t516 = extract<63:56>(v6181)
  t517 = extract<55:48>(v6181)
  t518 = extract<47:40>(v6181)
  t519 = extract<39:32>(v6181)
  t520 = extract<31:24>(v6181)
  t521 = extract<23:16>(v6181)
  t522 = extract<15:8>(v6181)
  t523 = extract<63:56>(v6194)
  t524 = extract<55:48>(v6194)
  t525 = extract<47:40>(v6194)
  t526 = extract<39:32>(v6194)
  t527 = extract<31:24>(v6194)
  t528 = extract<23:16>(v6194)
  t529 = extract<15:8>(v6194)
  t530 = (extract<31:0>(v6009) - v6163)
  t531 = ((((~(v5861) & ~(v5865)) == 1) ? 0x1 : 0x0) | (((~(v6173) & ~(v6177)) == 1) ? 0x1 : 0x0))
  t532 = zext<?>(v6225)
  t533 = extract<31:0>((0x3f99 + v6210))
  t534 = (v6229 | 0x7f)
  t535 = (v6234 + v6226)
  t536 = (v6209 + v6095)
  t537 = (v6251 - v6242)
  t538 = (v6260 + 0x18)
  t539 = extract<63:56>(v6348)
  t540 = extract<55:48>(v6348)
  t541 = extract<47:40>(v6348)
  t542 = extract<39:32>(v6348)
  t543 = extract<31:24>(v6348)
  t544 = extract<23:16>(v6348)
  t545 = extract<15:8>(v6348)
  t546 = extract<63:56>(v6504)
  t547 = extract<55:48>(v6504)
  t548 = extract<47:40>(v6504)
  t549 = extract<39:32>(v6504)
  t550 = extract<31:24>(v6504)
  t551 = extract<23:16>(v6504)
  t552 = extract<15:8>(v6504)
  t553 = extract<63:56>(v6557)
  t554 = extract<55:48>(v6557)
  t555 = extract<47:40>(v6557)
  t556 = extract<39:32>(v6557)
  t557 = extract<31:24>(v6557)
  t558 = extract<23:16>(v6557)
  t559 = extract<15:8>(v6557)
  t560 = extract<63:56>(v6837)
  t561 = extract<55:48>(v6837)
  t562 = extract<47:40>(v6837)
  t563 = extract<39:32>(v6837)
  t564 = extract<31:24>(v6837)
  t565 = extract<23:16>(v6837)
  t566 = extract<15:8>(v6837)
  t567 = extract<63:56>(v6908)
  t568 = extract<55:48>(v6908)
  t569 = extract<47:40>(v6908)
  t570 = extract<39:32>(v6908)
  t571 = extract<31:24>(v6908)
  t572 = extract<23:16>(v6908)
  t573 = extract<15:8>(v6908)
  t574 = extract<63:56>(v7209)
  t575 = extract<55:48>(v7209)
  t576 = extract<47:40>(v7209)
  t577 = extract<39:32>(v7209)
  t578 = extract<31:24>(v7209)
  t579 = extract<23:16>(v7209)
  t580 = extract<15:8>(v7209)
  t581 = extract<63:56>(v7439)
  t582 = extract<55:48>(v7439)
  t583 = extract<47:40>(v7439)
  t584 = extract<39:32>(v7439)
  t585 = extract<31:24>(v7439)
  t586 = extract<23:16>(v7439)
  t587 = extract<15:8>(v7439)
  t588 = extract<63:56>(v7443)
  t589 = extract<55:48>(v7443)
  t590 = extract<47:40>(v7443)
  t591 = extract<39:32>(v7443)
  t592 = extract<31:24>(v7443)
  t593 = extract<23:16>(v7443)
  t594 = extract<15:8>(v7443)
  t595 = extract<63:56>(v7459)
  t596 = extract<55:48>(v7459)
  t597 = extract<47:40>(v7459)
  t598 = extract<39:32>(v7459)
  t599 = extract<31:24>(v7459)
  t600 = extract<23:16>(v7459)
  t601 = extract<15:8>(v7459)
  t602 = extract<63:56>(v7417)
  t603 = extract<55:48>(v7417)
  t604 = extract<47:40>(v7417)
  t605 = extract<39:32>(v7417)
  t606 = extract<31:24>(v7417)
  t607 = extract<23:16>(v7417)
  t608 = extract<15:8>(v7417)
  t609 = extract<63:56>(v7473)
  t610 = extract<55:48>(v7473)
  t611 = extract<47:40>(v7473)
  t612 = extract<39:32>(v7473)
  t613 = extract<31:24>(v7473)
  t614 = extract<23:16>(v7473)
  t615 = extract<15:8>(v7473)
  t616 = extract<63:56>(v7451)
  t617 = extract<55:48>(v7451)
  t618 = extract<47:40>(v7451)
  t619 = extract<39:32>(v7451)
  t620 = extract<31:24>(v7451)
  t621 = extract<23:16>(v7451)
  t622 = extract<15:8>(v7451)
  t623 = extract<7:0>(v7740)
  t624 = (0x2 * extract<7:0>(v7740))
  t625 = (0x3 * extract<7:0>(v7740))
  t626 = (0x4 * extract<7:0>(v7740))
  t627 = (0x5 * extract<7:0>(v7740))
  t628 = (0x6 * extract<7:0>(v7740))
  t629 = (0x7 * extract<7:0>(v7740))
  t630 = (0x8 * extract<7:0>(v7740))
  t631 = (0x9 * extract<7:0>(v7740))
  t632 = (0xa * extract<7:0>(v7740))
  t633 = (0xb * extract<7:0>(v7740))
  t634 = (0xc * extract<7:0>(v7740))
  t635 = (0xd * extract<7:0>(v7740))
  t636 = (0xe * extract<7:0>(v7740))
  t637 = (0xf * extract<7:0>(v7740))
  t638 = (0x10 * extract<7:0>(v7740))
  t639 = (0x11 * extract<7:0>(v7740))
  t640 = (0x12 * extract<7:0>(v7740))
  t641 = (0x13 * extract<7:0>(v7740))
  t642 = (0x14 * extract<7:0>(v7740))
  t643 = (0x15 * extract<7:0>(v7740))
  t644 = (0x16 * extract<7:0>(v7740))
  t645 = (0x17 * extract<7:0>(v7740))
  t646 = (0x18 * extract<7:0>(v7740))
  t647 = (0x19 * extract<7:0>(v7740))
  t648 = (0x1a * extract<7:0>(v7740))
  t649 = (0x1b * extract<7:0>(v7740))
  t650 = (0x1c * extract<7:0>(v7740))
  t651 = (0x1d * extract<7:0>(v7740))
  t652 = (0x1e * extract<7:0>(v7740))
  t653 = (0x1f * extract<7:0>(v7740))
  t654 = (0x20 * extract<7:0>(v7740))
  t655 = (0x21 * extract<7:0>(v7740))
  t656 = (0x22 * extract<7:0>(v7740))
  t657 = (0x23 * extract<7:0>(v7740))
  t658 = (0x24 * extract<7:0>(v7740))
  t659 = (0x25 * extract<7:0>(v7740))
  t660 = (0x26 * extract<7:0>(v7740))
  t661 = (0x27 * extract<7:0>(v7740))
  t662 = (0x28 * extract<7:0>(v7740))
  t663 = (0x29 * extract<7:0>(v7740))
  t664 = (0x2a * extract<7:0>(v7740))
  t665 = (0x2b * extract<7:0>(v7740))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181699db0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812ef9a3: mov rbp, rsp
    rbp = v2783;

    // 0x1812ef9ad: mov r13, r12
    r13 = v2673;

    // 0x1812ef9b0: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x1812ef9c6: mov rsi, rdi
    rsi = v2807;

    // 0x1812ef9c9: mov r8, rdi
    r8 = v2807;

    // 0x1812ef9d9: mov r15, qword ptr [r12 + 0x178]
    r15 = v2057;

    // 0x1812ef9ec: mov rsi, r8
    rsi = v2831;

    // 0x1812ef9fc: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x1812efa1a: mov rdx, r8
    rdx = v2831;

    // 0x1812efa41: mov r10, r8
    r10 = v2831;

    // 0x1812efa44: mov rdi, r8
    rdi = v2831;

    // 0x1812efa4e: mov rcx, rdi
    rcx = v3014;

    // 0x1812efa55: mov rdx, rdi
    rdx = v3014;

    // 0x1812efa69: mov r9, r10
    r9 = v3003;

    // 0x1812efa73: mov rcx, r9
    rcx = v3054;

    // 0x1812efa7a: mov rax, r9
    rax = v3054;

    // 0x1812efab0: mov rdi, r10
    rdi = v3003;

    // 0x1812efaba: mov rcx, rdi
    rcx = v3143;

    // 0x1812efac1: mov r8, rdi
    r8 = v3143;

    // 0x1812efaf8: mov rdi, r10
    rdi = v3003;

    // 0x1812efb02: mov rcx, rdi
    rcx = v3237;

    // 0x1812efb09: mov r8, rdi
    r8 = v3237;

    // 0x1812efb10: shr r8, cl
    r8 = v3252;

    // 0x1812efba4: sub r9, rsi
    r9 = v3429;

    // 0x1812efba7: imul r9, rcx
    r9 = v3437;

    // 0x1812efbb5: mov r10, r15
    r10 = v2865;

    // 0x1812efbb8: xor r10, rdi
    r10 = t1;

    // 0x1812efbbb: imul r10, rdi
    r10 = t2;

    // 0x1812efbbf: mov rcx, r10
    rcx = v3460;

    // 0x1812efbc2: shr rcx, 0x3c
    rcx = t3;

    // 0x1812efbc6: mov r8, r10
    r8 = v3460;

    // 0x1812efbc9: shr r8, 0x20
    r8 = t4;

    // 0x1812efbcd: shr r8, cl
    r8 = t5;

    // 0x1812efbda: mov rax, r15
    rax = v2865;

    // 0x1812efbdd: xor rax, r11
    rax = t6;

    // 0x1812efbe0: imul rax, r11
    rax = t7;

    // 0x1812efbe4: mov rcx, rax
    rcx = v3500;

    // 0x1812efbe7: shr rcx, 0x3c
    rcx = t8;

    // 0x1812efbeb: mov r14, rax
    r14 = v3500;

    // 0x1812efbee: shr r14, 0x20
    r14 = t9;

    // 0x1812efbf2: shr r14, cl
    r14 = t10;

    // 0x1812efbf5: xor r8, r10
    r8 = t11;

    // 0x1812efbf8: imul r8, rdi
    r8 = t12;

    // 0x1812efbfc: xor r14, rax
    r14 = t13;

    // 0x1812efbff: imul r14, r11
    r14 = t14;

    // 0x1812efc03: mov rax, r14
    rax = v3547;

    // 0x1812efc10: mov r11, r15
    r11 = v2865;

    // 0x1812efc13: xor r11, r10
    r11 = t15;

    // 0x1812efc16: imul r11, r10
    r11 = t16;

    // 0x1812efc1a: mov rcx, r11
    rcx = v3564;

    // 0x1812efc1d: shr rcx, 0x3c
    rcx = t17;

    // 0x1812efc21: mov rdi, r11
    rdi = v3564;

    // 0x1812efc24: shr rdi, 0x20
    rdi = t18;

    // 0x1812efc28: shr rdi, cl
    rdi = t19;

    // 0x1812efc2b: xor rdi, r11
    rdi = t20;

    // 0x1812efc2e: imul rdi, r10
    rdi = t21;

    // 0x1812efc32: xor rdi, r8
    rdi = t22;

    // 0x1812efc3f: mov r11, r15
    r11 = v2865;

    // 0x1812efc49: xor r11, r10
    r11 = t23;

    // 0x1812efc4c: imul r11, r10
    r11 = t24;

    // 0x1812efc50: mov rcx, r11
    rcx = v3633;

    // 0x1812efc53: shr rcx, 0x3c
    rcx = t25;

    // 0x1812efc57: mov r14, r11
    r14 = v3633;

    // 0x1812efc5a: shr r14, 0x20
    r14 = t26;

    // 0x1812efc5e: shr r14, cl
    r14 = t27;

    // 0x1812efc6b: xor rcx, rdi
    rcx = t28;

    // 0x1812efc6e: xor r14, r11
    r14 = t29;

    // 0x1812efc71: imul r14, r10
    r14 = t30;

    // 0x1812efc75: xor r14, r8
    r14 = t31;

    // 0x1812efc82: xor r10, r14
    r10 = t32;

    // 0x1812efc85: xor rax, r8
    rax = t33;

    // 0x1812efc99: add rdx, rax
    rdx = t34;

    // 0x1812efc9f: or r10, rcx
    r10 = t35;

    // 0x1812efca2: sete r11b
    r11 = t36;

    // 0x1812efcb0: mov r14, r15
    r14 = v2865;

    // 0x1812efcb3: xor r14, r10
    r14 = t37;

    // 0x1812efcb6: imul r14, r10
    r14 = t38;

    // 0x1812efcba: mov rcx, r14
    rcx = v3753;

    // 0x1812efcbd: shr rcx, 0x3c
    rcx = t39;

    // 0x1812efcc1: mov r15, r14
    r15 = v3753;

    // 0x1812efcc4: shr r15, 0x20
    r15 = t40;

    // 0x1812efcc8: shr r15, cl
    r15 = t41;

    // 0x1812efccb: xor r15, r14
    r15 = t42;

    // 0x1812efcce: imul r15, r10
    r15 = t43;

    // 0x1812efcd2: xor r15, r8
    r15 = t44;

    // 0x1812efce5: lea rax, [rsi + r12]
    rax = v2994;

    // 0x1812efcf0: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1812efcf8: mov rcx, qword ptr [r13 + 8]
    rcx = v2059;

    // 0x1812efd00: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x1812efd0b: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x1812efd13: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x1812efd21: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v2055;

    // 0x1812efd2f: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2247;

    // 0x1812efd48: mov r10, qword ptr [r13 + 0x120]
    r10 = v2058;

    // 0x1812efd4f: mov r12, qword ptr [r13 + 0x170]
    r12 = v2411;

    // 0x1812efd5a: sete r8b
    r8 = t45;

    // 0x1812efd5e: mov r9, r8
    r9 = v3940;

    // 0x1812efd6b: mov r8, r15
    r8 = v3938;

    // 0x1812efd6e: xor r8, rax
    r8 = v3944;

    // 0x1812efd75: mov rcx, r8
    rcx = v3955;

    // 0x1812efd7c: mov rsi, r8
    rsi = v3955;

    // 0x1812efd86: and r9d, r11d
    r9 = t46;

    // 0x1812efd89: mov r14, r9
    r14 = v3985;

    // 0x1812efda1: mov r9, r15
    r9 = v3938;

    // 0x1812efda4: xor r9, r8
    r9 = v4016;

    // 0x1812efdab: mov rcx, r9
    rcx = v4027;

    // 0x1812efdb2: mov rax, r9
    rax = v4027;

    // 0x1812efddd: mov r9, r15
    r9 = v3938;

    // 0x1812efde0: mov rdi, r15
    rdi = v3938;

    // 0x1812efde3: xor r9, rsi
    r9 = v4083;

    // 0x1812efdea: mov rcx, r9
    rcx = v4096;

    // 0x1812efdf1: mov r11, r9
    r11 = v4096;

    // 0x1812efe12: imul rdx, r14
    rdx = t47;

    // 0x1812efe16: mov r15, qword ptr [rbp - 0x28]
    r15 = v2924;

    // 0x1812efe31: sub rsi, rdx
    rsi = t48;

    // 0x1812efe34: add rsi, 0x37d46
    rsi = t49;

    // 0x1812efe3b: imul rsi, r9
    rsi = v4190;

    // 0x1812efe50: mov r11, rdi
    r11 = v4087;

    // 0x1812efe53: mov r13, rdi
    r13 = v4087;

    // 0x1812efe5d: xor r11, r9
    r11 = v4211;

    // 0x1812efe64: mov rcx, r11
    rcx = v4235;

    // 0x1812efe6b: mov r14, r11
    r14 = v4235;

    // 0x1812efead: mov r9, r13
    r9 = v4215;

    // 0x1812efeb0: xor r9, r8
    r9 = v4325;

    // 0x1812efeb7: mov rcx, r9
    rcx = v4336;

    // 0x1812efebe: mov r11, r9
    r11 = v4336;

    // 0x1812efed9: add rsi, rdx
    rsi = t50;

    // 0x1812efedc: mov rax, r11
    rax = v4376;

    // 0x1812efedf: sub rax, rsi
    rax = t51;

    // 0x1812efeec: add r14, rax
    r14 = t52;

    // 0x1812efeef: mov r9, qword ptr [rbp - 0x18]
    r9 = v3298;

    // 0x1812eff04: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3003;

    // 0x1812eff0f: mov rcx, rdx
    rcx = v4453;

    // 0x1812eff16: mov r8, rdx
    r8 = v4453;

    // 0x1812eff33: add r14, rsi
    r14 = v4394;

    // 0x1812eff36: mov rax, r8
    rax = v4493;

    // 0x1812eff39: sub rax, r14
    rax = t53;

    // 0x1812eff46: mov rsi, r10
    rsi = v3934;

    // 0x1812eff49: xor rsi, rdx
    rsi = t54;

    // 0x1812eff4c: imul rsi, rdx
    rsi = t55;

    // 0x1812eff50: mov rcx, rsi
    rcx = v4544;

    // 0x1812eff53: shr rcx, 0x3c
    rcx = t56;

    // 0x1812eff57: mov rdi, rsi
    rdi = v4544;

    // 0x1812eff5a: shr rdi, 0x20
    rdi = t57;

    // 0x1812eff5e: shr rdi, cl
    rdi = t58;

    // 0x1812eff6b: add rbx, rax
    rbx = t59;

    // 0x1812eff6e: xor rdi, rsi
    rdi = t60;

    // 0x1812eff71: imul rdi, rdx
    rdi = t61;

    // 0x1812eff7f: mov rdx, r10
    rdx = v3934;

    // 0x1812eff82: xor rdx, rax
    rdx = t62;

    // 0x1812eff85: imul rdx, rax
    rdx = t63;

    // 0x1812eff89: mov rcx, rdx
    rcx = v4605;

    // 0x1812eff8c: shr rcx, 0x3c
    rcx = t64;

    // 0x1812eff90: mov r8, rdx
    r8 = v4605;

    // 0x1812eff93: shr r8, 0x20
    r8 = t65;

    // 0x1812eff97: shr r8, cl
    r8 = t66;

    // 0x1812eff9a: xor r8, rdx
    r8 = t67;

    // 0x1812eff9d: imul r8, rax
    r8 = t68;

    // 0x1812effa1: xor r8, rdi
    r8 = t69;

    // 0x1812effae: xor rsi, r8
    rsi = t70;

    // 0x1812effbb: mov rdx, r10
    rdx = v3934;

    // 0x1812effbe: xor rdx, rax
    rdx = t71;

    // 0x1812effc1: imul rdx, rax
    rdx = t72;

    // 0x1812effc5: mov rcx, rdx
    rcx = v4672;

    // 0x1812effc8: shr rcx, 0x3c
    rcx = t73;

    // 0x1812effcc: mov r8, rdx
    r8 = v4672;

    // 0x1812effcf: shr r8, 0x20
    r8 = t74;

    // 0x1812effd3: shr r8, cl
    r8 = t75;

    // 0x1812effd6: xor r8, rdx
    r8 = t76;

    // 0x1812effd9: imul r8, rax
    r8 = t77;

    // 0x1812effdd: xor r8, rdi
    r8 = t78;

    // 0x1812effea: xor rcx, r8
    rcx = t79;

    // 0x1812efffb: lea rax, [r14 + rbx]
    rax = v4515;

    // 0x1812f0009: sub rdx, rax
    rdx = t80;

    // 0x1812f0017: imul rdx, r8
    rdx = v4747;

    // 0x1812f001b: or rcx, rsi
    rcx = t81;

    // 0x1812f001e: sete sil
    rsi = t82;

    // 0x1812f002c: mov r9, r10
    r9 = v3934;

    // 0x1812f002f: xor r9, r8
    r9 = t83;

    // 0x1812f0032: imul r9, r8
    r9 = t84;

    // 0x1812f0036: mov rcx, r9
    rcx = v4792;

    // 0x1812f0039: shr rcx, 0x3c
    rcx = t85;

    // 0x1812f003d: mov r11, r9
    r11 = v4792;

    // 0x1812f0040: shr r11, 0x20
    r11 = t86;

    // 0x1812f0044: shr r11, cl
    r11 = t87;

    // 0x1812f0047: xor r11, r9
    r11 = t88;

    // 0x1812f004a: imul r11, r8
    r11 = t89;

    // 0x1812f004e: and sil, r15b
    rsi = t90;

    // 0x1812f0051: xor r11, rdi
    r11 = t91;

    // 0x1812f0064: sete r8b
    r8 = t92;

    // 0x1812f0068: mov r15, r8
    r15 = v4863;

    // 0x1812f0075: mov r11, r10
    r11 = v3934;

    // 0x1812f0078: xor r11, r8
    r11 = t93;

    // 0x1812f007b: imul r11, r8
    r11 = t94;

    // 0x1812f007f: mov rcx, r11
    rcx = v4878;

    // 0x1812f0082: shr rcx, 0x3c
    rcx = t95;

    // 0x1812f0086: mov r9, r11
    r9 = v4878;

    // 0x1812f0089: shr r9, 0x20
    r9 = t96;

    // 0x1812f008d: shr r9, cl
    r9 = t97;

    // 0x1812f0090: movzx ecx, sil
    rcx = t98;

    // 0x1812f0094: and r15d, ecx
    r15 = t99;

    // 0x1812f0097: mov r13, r15
    r13 = v4912;

    // 0x1812f009a: xor r9, r11
    r9 = t100;

    // 0x1812f009d: imul r9, r8
    r9 = t101;

    // 0x1812f00a1: xor r9, rdi
    r9 = t102;

    // 0x1812f00a4: sub r9, r14
    r9 = t103;

    // 0x1812f00a7: sub r9, rbx
    r9 = v4939;

    // 0x1812f00aa: sub r9, rdx
    r9 = t104;

    // 0x1812f00b7: mov r11, r12
    r11 = v3936;

    // 0x1812f00ba: xor r11, rsi
    r11 = v4963;

    // 0x1812f00c1: mov rcx, r11
    rcx = v4974;

    // 0x1812f00c8: mov r8, r11
    r8 = v4974;

    // 0x1812f00dc: add rdi, r9
    rdi = t105;

    // 0x1812f00f0: mov r9, r12
    r9 = v3936;

    // 0x1812f00f3: xor r9, rsi
    r9 = v5024;

    // 0x1812f00fa: mov rcx, r9
    rcx = v5035;

    // 0x1812f0101: mov r11, r9
    r11 = v5035;

    // 0x1812f012c: mov r11, r12
    r11 = v3936;

    // 0x1812f012f: xor r11, r9
    r11 = v5091;

    // 0x1812f0136: mov rcx, r11
    rcx = v5102;

    // 0x1812f013d: mov r15, r11
    r15 = v5102;

    // 0x1812f015e: imul rdi, r13
    rdi = t106;

    // 0x1812f017a: mov r11, r12
    r11 = v3936;

    // 0x1812f017d: xor r11, r9
    r11 = v5182;

    // 0x1812f0184: mov rcx, r11
    rcx = v5193;

    // 0x1812f018b: mov r15, r11
    r15 = v5193;

    // 0x1812f01c1: mov r11, r9
    r11 = v5263;

    // 0x1812f01ce: mov r9, r12
    r9 = v3936;

    // 0x1812f01d1: xor r9, rsi
    r9 = v5272;

    // 0x1812f01d8: mov rcx, r9
    rcx = v5283;

    // 0x1812f01df: mov r15, r9
    r15 = v5283;

    // 0x1812f01fa: mov rcx, r15
    rcx = v5323;

    // 0x1812f01fd: sub rcx, r14
    rcx = t107;

    // 0x1812f0200: sub rcx, rbx
    rcx = v5343;

    // 0x1812f0203: sub rcx, rdx
    rcx = t108;

    // 0x1812f0206: sub rcx, rdi
    rcx = t109;

    // 0x1812f0213: add rsi, rcx
    rsi = t110;

    // 0x1812f0216: add rax, qword ptr [rbp - 0x60]
    rax = t111;

    // 0x1812f021a: add rax, rdx
    rax = t112;

    // 0x1812f021d: add rax, rdi
    rax = t113;

    // 0x1812f022a: add rcx, rax
    rcx = t114;

    // 0x1812f0238: add rcx, rsi
    rcx = v5411;

    // 0x1812f023f: mov rax, qword ptr [rbp - 0x28]
    rax = v2924;

    // 0x1812f024b: or rcx, qword ptr [rbp - 0x10]
    rcx = v3358;

    // 0x1812f0256: mov rax, qword ptr [rbp - 0x30]
    rax = v3843;

    // 0x1812f025a: sub rax, r12
    rax = v5484;

    // 0x1812f025d: or r11, r13
    r11 = v4919;

    // 0x1812f0267: or rcx, r11
    rcx = v5494;

    // 0x1812f0271: imul rax, rcx
    rax = t115;

    // 0x1812f0275: add rax, r12
    rax = v5530;

    // 0x1812f0286: imul r11, qword ptr [rbp - 0x50]
    r11 = t116;

    // 0x1812f028b: mov rax, qword ptr [rbp - 0x38]
    rax = v3908;

    // 0x1812f028f: sub r11, rax
    r11 = t117;

    // 0x1812f0292: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4307;

    // 0x1812f0296: or rdx, qword ptr [rbp - 0x58]
    rdx = v4167;

    // 0x1812f02a1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3985;

    // 0x1812f02a5: or rcx, qword ptr [rbp - 0x18]
    rcx = v5589;

    // 0x1812f02a9: or rcx, rdx
    rcx = t118;

    // 0x1812f02b0: imul r11, rcx
    r11 = t119;

    // 0x1812f02b4: add r11, rax
    r11 = t120;

    // 0x1812f02bd: mov edx, r10d
    rdx = t121;

    // 0x1812f02c0: and edx, r8d
    rdx = t122;

    // 0x1812f02c3: mov ecx, r10d
    rcx = t123;

    // 0x1812f02c6: and ecx, 0x7f951b01
    rcx = t124;

    // 0x1812f02cc: add ecx, ecx
    rcx = t125;

    // 0x1812f02ce: mov esi, r10d
    rsi = t126;

    // 0x1812f02d1: sub esi, ecx
    rsi = t127;

    // 0x1812f02d8: add esi, eax
    rsi = t128;

    // 0x1812f02da: and esi, r8d
    rsi = t129;

    // 0x1812f02dd: mov r13, r10
    r13 = v3934;

    // 0x1812f02e0: shr r13, 0x19
    r13 = t130;

    // 0x1812f02e4: mov ebx, r13d
    rbx = t131;

    // 0x1812f02e7: and ebx, r8d
    rbx = t132;

    // 0x1812f02ea: mov r14, r10
    r14 = v3934;

    // 0x1812f02ed: shr r14, 0x18
    r14 = t133;

    // 0x1812f02f1: and r14d, 0x149b01
    r14 = t134;

    // 0x1812f02f8: add eax, r10d
    rax = t135;

    // 0x1812f02fb: and eax, r8d
    rax = t136;

    // 0x1812f0300: adc r13d, 0
    r13 = t137;

    // 0x1812f0304: mov edx, r13d
    rdx = t137;

    // 0x1812f0307: sub edx, r14d
    rdx = t138;

    // 0x1812f030a: mov rdi, rdx
    rdi = v5766;

    // 0x1812f0311: neg ecx
    rcx = t139;

    // 0x1812f0313: add ecx, r10d
    rcx = t140;

    // 0x1812f0316: add ecx, 0x1951b00
    rcx = t141;

    // 0x1812f031c: and ecx, r8d
    rcx = t142;

    // 0x1812f0324: setne dl
    rdx = t143;

    // 0x1812f0327: mov r12, rdx
    r12 = v5837;

    // 0x1812f0333: seta r15b
    r15 = t144;

    // 0x1812f033c: mov rdx, rsi
    rdx = v5685;

    // 0x1812f0343: seta r9b
    r9 = t145;

    // 0x1812f0347: mov rsi, r10
    rsi = v3934;

    // 0x1812f034a: shr rsi, 0x32
    rsi = t146;

    // 0x1812f034e: shr r10, 0x31
    r10 = t147;

    // 0x1812f0352: and r10d, 0x3f32
    r10 = t148;

    // 0x1812f0359: sub esi, r10d
    rsi = t149;

    // 0x1812f0361: add r13d, eax
    r13 = t150;

    // 0x1812f036a: sub r10d, r9d
    r10 = t151;

    // 0x1812f036d: lea ecx, [r12 + rdi]
    rcx = t152;

    // 0x1812f0371: lea eax, [r10 + rcx]
    rax = t153;

    // 0x1812f0375: sub eax, r15d
    rax = t154;

    // 0x1812f0378: mov r12d, eax
    r12 = t154;

    // 0x1812f037b: and r12d, r8d
    r12 = t155;

    // 0x1812f037e: shl rax, 0x19
    rax = t156;

    // 0x1812f0382: or rax, rdx
    rax = t157;

    // 0x1812f0385: and r13d, r8d
    r13 = t158;

    // 0x1812f038b: adc si, 0
    rsi = t159;

    // 0x1812f038f: sub ecx, r9d
    rcx = t160;

    // 0x1812f0392: mov edi, ecx
    rdi = t160;

    // 0x1812f0394: and edi, r8d
    rdi = t161;

    // 0x1812f0397: add ecx, 0xa4d7f
    rcx = t162;

    // 0x1812f039d: and ecx, r8d
    rcx = t163;

    // 0x1812f03a5: setne bl
    rbx = t164;

    // 0x1812f03b0: sete dl
    rdx = t165;

    // 0x1812f03b3: and edx, dword ptr [rbp - 0x70]
    rdx = t166;

    // 0x1812f03b6: or edx, ebx
    rdx = t167;

    // 0x1812f03b8: add r10d, dword ptr [rbp - 0x78]
    r10 = t168;

    // 0x1812f03bc: and r8d, r10d
    r8 = t169;

    // 0x1812f03c4: seta dil
    rdi = t170;

    // 0x1812f03ca: add r14d, r9d
    r14 = t171;

    // 0x1812f03cd: sete bl
    rbx = t172;

    // 0x1812f03d0: and ebx, r9d
    rbx = t173;

    // 0x1812f03d3: or ebx, edi
    rbx = t174;

    // 0x1812f03d8: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2805;

    // 0x1812f03df: mov rcx, qword ptr [rbp - 8]
    rcx = v5434;

    // 0x1812f03e7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5534;

    // 0x1812f03f0: seta cl
    rcx = t175;

    // 0x1812f03f3: sub esi, ebx
    rsi = t176;

    // 0x1812f03f5: or r15b, cl
    r15 = t177;

    // 0x1812f03f8: movzx edi, r15b
    rdi = t178;

    // 0x1812f03fc: lea ecx, [rsi + 0x3f99]
    rcx = t179;

    // 0x1812f0402: mov ebx, ecx
    rbx = t179;

    // 0x1812f0404: or ebx, 0x7f
    rbx = t180;

    // 0x1812f0407: add ebx, edi
    rbx = t181;

    // 0x1812f0409: add esi, edx
    rsi = t182;

    // 0x1812f040b: sub esi, ebx
    rsi = t183;

    // 0x1812f040d: add esi, 0x18
    rsi = t184;

    // 0x1812f0410: shl rsi, 0x32
    rsi = t185;

    // 0x1812f041e: and rax, rdx
    rax = t186;

    // 0x1812f0421: sub rax, r11
    rax = t187;

    // 0x1812f0424: add rax, rsi
    rax = t188;

    // 0x1812f0427: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4755;

    // 0x1812f042e: imul rax, r13
    rax = v6302;

    // 0x1812f0432: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3869;

    // 0x1812f0436: sub rsi, r11
    rsi = t189;

    // 0x1812f0439: add r11, rax
    r11 = t190;

    // 0x1812f043c: sub rsi, rax
    rsi = t191;

    // 0x1812f043f: mov r15, qword ptr [rbp - 0x88]
    r15 = v5494;

    // 0x1812f0446: imul rsi, r15
    rsi = t192;

    // 0x1812f044a: add rsi, r11
    rsi = t193;

    // 0x1812f0452: shl r10, 0x19
    r10 = t194;

    // 0x1812f0456: add r10, qword ptr [rbp - 0x80]
    r10 = t195;

    // 0x1812f045a: and r10, rdx
    r10 = t196;

    // 0x1812f045d: shl rcx, 0x32
    rcx = t197;

    // 0x1812f0461: or r10, rcx
    r10 = t198;

    // 0x1812f0464: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2865;

    // 0x1812f046b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3882;

    // 0x1812f0472: sub rsi, rdx
    rsi = t199;

    // 0x1812f0475: mov rax, qword ptr [rbp - 0x10]
    rax = v5598;

    // 0x1812f0479: imul rax, rsi
    rax = t200;

    // 0x1812f047d: add rdx, rax
    rdx = t201;

    // 0x1812f0480: sub rsi, rax
    rsi = t202;

    // 0x1812f048d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2924;

    // 0x1812f049a: shr r10, cl
    r10 = t203;

    // 0x1812f049d: mov rcx, rdx
    rcx = v6421;

    // 0x1812f04a0: sub r10, rdx
    r10 = t204;

    // 0x1812f04a3: imul r10, r13
    r10 = v6472;

    // 0x1812f04a7: add rcx, r10
    rcx = t205;

    // 0x1812f04aa: sub rsi, r10
    rsi = t206;

    // 0x1812f04ad: imul rsi, r15
    rsi = t207;

    // 0x1812f04b1: add rsi, rcx
    rsi = t208;

    // 0x1812f04bc: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3895;

    // 0x1812f04c3: sub rdx, rax
    rdx = t209;

    // 0x1812f04d0: add rcx, rdx
    rcx = t210;

    // 0x1812f04d3: imul rcx, qword ptr [rbp - 0x90]
    rcx = t211;

    // 0x1812f04e8: add rdx, rcx
    rdx = t212;

    // 0x1812f04f3: mov r14, qword ptr [rbp - 0x40]
    r14 = v3985;

    // 0x1812f04f7: mov rcx, r14
    rcx = v6576;

    // 0x1812f04fa: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3908;

    // 0x1812f04fe: imul rcx, rdi
    rcx = t213;

    // 0x1812f0510: imul rax, rcx
    rax = t214;

    // 0x1812f051e: imul rdx, rcx
    rdx = t215;

    // 0x1812f0522: mov rcx, rdi
    rcx = v6580;

    // 0x1812f0525: add rax, rdi
    rax = t216;

    // 0x1812f0528: mov rdi, rdx
    rdi = v6596;

    // 0x1812f052b: sub rdi, rcx
    rdi = t217;

    // 0x1812f052e: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4087;

    // 0x1812f0539: add rbx, rdi
    rbx = v6612;

    // 0x1812f053c: imul rbx, qword ptr [rbp - 0x98]
    rbx = v6626;

    // 0x1812f054e: mov r11, qword ptr [rbp - 0x68]
    r11 = v3003;

    // 0x1812f0552: mov r9, r11
    r9 = v6640;

    // 0x1812f055c: mov rcx, r9
    rcx = v6651;

    // 0x1812f0563: mov r10, r9
    r10 = v6651;

    // 0x1812f057e: mov r9, r11
    r9 = v6640;

    // 0x1812f0588: mov rcx, r9
    rcx = v6702;

    // 0x1812f058b: mov r11, r9
    r11 = v6702;

    // 0x1812f05b4: add rcx, rdi
    rcx = t218;

    // 0x1812f05b7: sub rcx, rbx
    rcx = t219;

    // 0x1812f05c4: add rsi, rcx
    rsi = t220;

    // 0x1812f05c7: add rax, rbx
    rax = t221;

    // 0x1812f05ca: sub rdx, rbx
    rdx = t222;

    // 0x1812f05cd: mov r10, qword ptr [rbp - 0x18]
    r10 = v4424;

    // 0x1812f05d5: add rax, rsi
    rax = v6788;

    // 0x1812f05d8: sub rdx, rsi
    rdx = v6796;

    // 0x1812f05db: or r15, r13
    r15 = t223;

    // 0x1812f05de: imul rdx, r15
    rdx = t224;

    // 0x1812f05e2: add rdx, rax
    rdx = t225;

    // 0x1812f05ed: mov rcx, r14
    rcx = v6576;

    // 0x1812f05f0: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4167;

    // 0x1812f05f4: or rcx, rsi
    rcx = t226;

    // 0x1812f05f7: or rcx, r10
    rcx = v6860;

    // 0x1812f05fa: or rcx, r15
    rcx = t227;

    // 0x1812f05fd: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3936;

    // 0x1812f0607: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3921;

    // 0x1812f060e: sub rdx, rax
    rdx = v6885;

    // 0x1812f0611: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4307;

    // 0x1812f0615: or rcx, rdi
    rcx = v6874;

    // 0x1812f0618: imul rcx, rdx
    rcx = t228;

    // 0x1812f061c: add rcx, rax
    rcx = v6904;

    // 0x1812f0631: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3698;

    // 0x1812f0638: sub rax, rcx
    rax = t229;

    // 0x1812f063b: imul rax, rsi
    rax = v6931;

    // 0x1812f063f: add rax, rcx
    rax = t230;

    // 0x1812f0642: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4376;

    // 0x1812f0649: sub rcx, rax
    rcx = t231;

    // 0x1812f0656: add rdx, rcx
    rdx = t232;

    // 0x1812f065d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4493;

    // 0x1812f0661: sub rcx, rax
    rcx = t233;

    // 0x1812f0664: sub rcx, rdx
    rcx = v6977;

    // 0x1812f0671: add rsi, rcx
    rsi = t234;

    // 0x1812f067e: mov r9, r8
    r9 = v6881;

    // 0x1812f0681: mov rbx, r8
    rbx = v6881;

    // 0x1812f0684: xor r9, rdi
    r9 = v7003;

    // 0x1812f068b: mov rcx, r9
    rcx = v7016;

    // 0x1812f0692: mov r8, r9
    r8 = v7016;

    // 0x1812f06aa: xor rbx, r10
    rbx = v7049;

    // 0x1812f06b1: mov rcx, rbx
    rcx = v7058;

    // 0x1812f06b8: mov r11, rbx
    r11 = v7058;

    // 0x1812f06e0: sub rcx, rax
    rcx = t235;

    // 0x1812f06e3: sub rcx, rdx
    rcx = v7125;

    // 0x1812f06e6: mov r8, qword ptr [rbp - 0x60]
    r8 = v3830;

    // 0x1812f06ea: sub rcx, rsi
    rcx = v7133;

    // 0x1812f06ed: sub rcx, r8
    rcx = t236;

    // 0x1812f06fa: add rdi, rcx
    rdi = t237;

    // 0x1812f06fd: add rax, r8
    rax = t238;

    // 0x1812f0700: add rax, rdx
    rax = v7169;

    // 0x1812f0703: add rax, rsi
    rax = v7177;

    // 0x1812f0710: add rcx, rax
    rcx = t239;

    // 0x1812f0713: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5270;

    // 0x1812f071e: add rcx, rdi
    rcx = v7195;

    // 0x1812f0729: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3856;

    // 0x1812f0759: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5598;

    // 0x1812f075d: imul rax, rsi
    rax = t240;

    // 0x1812f076b: imul rsi, rcx
    rsi = t241;

    // 0x1812f0779: add rcx, rsi
    rcx = t242;

    // 0x1812f077c: imul rcx, r13
    rcx = v7283;

    // 0x1812f0780: sub rsi, rcx
    rsi = t243;

    // 0x1812f078d: add rdx, rsi
    rdx = t244;

    // 0x1812f0790: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t245;

    // 0x1812f0798: sub rsi, rdx
    rsi = t246;

    // 0x1812f079b: mov r8, rsi
    r8 = v7317;

    // 0x1812f07a8: add rsi, r8
    rsi = t247;

    // 0x1812f07af: add rax, rdi
    rax = t248;

    // 0x1812f07b2: add rax, rcx
    rax = t249;

    // 0x1812f07b5: add rax, rdx
    rax = t250;

    // 0x1812f07b8: add rax, rsi
    rax = v7357;

    // 0x1812f07c5: add rcx, rax
    rcx = t251;

    // 0x1812f07c8: add rcx, qword ptr [rbp - 8]
    rcx = t252;

    // 0x1812f07d3: pop rbp
    rbp = v2057;

    // 0x180394958: mov rsp, r12
    rsp = v6179;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6194;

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
    rcx = v6348;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6504;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6557;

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
    rbx = v6837;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6908;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019d836: mov rbx, rdx
    rbx = v7433;

    // 0x18019d839: shl rbx, 0x39
    rbx = t253;

    // 0x18019d83d: or rbx, rcx
    rbx = t254;

    // 0x18019d84a: mov rdx, rbx
    rdx = v7584;

    // 0x18019d84d: imul rdx, rax
    rdx = t255;

    // 0x18019d851: mov r15, rdx
    r15 = v7595;

    // 0x18019d854: shr r15, 0x20
    r15 = t256;

    // 0x18019d858: mov rcx, rdx
    rcx = v7595;

    // 0x18019d85b: shr rcx, 0x3c
    rcx = t257;

    // 0x18019d85f: shr r15, cl
    r15 = t258;

    // 0x18019d862: xor r15, rdx
    r15 = t259;

    // 0x18019d865: imul r15, rax
    r15 = t260;

    // 0x18019d869: xor r15, rbx
    r15 = t261;

    // 0x18019d86c: xor esi, esi
    rsi = 0x0;

    // 0x18019d86e: lea rdi, [rsp + 0x20]
    rdi = 0x7fff001fefc0;

    // 0x18019d880: imul rax, r15
    rax = t262;

    // 0x18019d88b: neg rax
    rax = t263;

    // 0x18019d88e: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019d89c: imul rax, r15
    rax = t264;

    // 0x18019d8a7: neg rax
    rax = t265;

    // 0x18019d8aa: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x18019d8b8: imul rax, r15
    rax = t266;

    // 0x18019d8c3: neg rax
    rax = t267;

    // 0x18019d8c6: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019d8d4: imul rax, r15
    rax = t268;

    // 0x18019d8e2: xor r8, rbx
    r8 = t269;

    // 0x18019d8e5: xor r8, rax
    r8 = t270;

    // 0x18019d8f2: imul rax, r15
    rax = t271;

    // 0x18019d8fd: sub r9, rax
    r9 = t272;

    // 0x18019d900: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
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
    *(uint8_t*)0x7fff001fee7f = t280;
    *(uint8_t*)0x7fff001fee7e = t281;
    *(uint8_t*)0x7fff001fee7d = t282;
    *(uint8_t*)0x7fff001fee7c = t283;
    *(uint8_t*)0x7fff001fee7b = t284;
    *(uint8_t*)0x7fff001fee7a = t285;
    *(uint8_t*)0x7fff001fee79 = t286;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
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
    *(uint8_t*)0x7fff001feebf = t294;
    *(uint8_t*)0x7fff001feebe = t295;
    *(uint8_t*)0x7fff001feebd = t296;
    *(uint8_t*)0x7fff001feebc = t297;
    *(uint8_t*)0x7fff001feebb = t298;
    *(uint8_t*)0x7fff001feeba = t299;
    *(uint8_t*)0x7fff001feeb9 = t300;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t301;
    *(uint8_t*)0x7fff001feec6 = t302;
    *(uint8_t*)0x7fff001feec5 = t303;
    *(uint8_t*)0x7fff001feec4 = t304;
    *(uint8_t*)0x7fff001feec3 = t305;
    *(uint8_t*)0x7fff001feec2 = t306;
    *(uint8_t*)0x7fff001feec1 = t307;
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
    *(uint8_t*)0x7fff001feee7 = t308;
    *(uint8_t*)0x7fff001feee6 = t309;
    *(uint8_t*)0x7fff001feee5 = t310;
    *(uint8_t*)0x7fff001feee4 = t311;
    *(uint8_t*)0x7fff001feee3 = t312;
    *(uint8_t*)0x7fff001feee2 = t313;
    *(uint8_t*)0x7fff001feee1 = t314;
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
    *(uint8_t*)0x7fff001feeff = t315;
    *(uint8_t*)0x7fff001feefe = t316;
    *(uint8_t*)0x7fff001feefd = t317;
    *(uint8_t*)0x7fff001feefc = t318;
    *(uint8_t*)0x7fff001feefb = t319;
    *(uint8_t*)0x7fff001feefa = t320;
    *(uint8_t*)0x7fff001feef9 = t321;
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
    *(uint8_t*)0x7fff001fef0f = t322;
    *(uint8_t*)0x7fff001fef0e = t323;
    *(uint8_t*)0x7fff001fef0d = t324;
    *(uint8_t*)0x7fff001fef0c = t325;
    *(uint8_t*)0x7fff001fef0b = t326;
    *(uint8_t*)0x7fff001fef0a = t327;
    *(uint8_t*)0x7fff001fef09 = t328;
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
    *(uint8_t*)0x7fff001fef37 = t329;
    *(uint8_t*)0x7fff001fef36 = t330;
    *(uint8_t*)0x7fff001fef35 = t331;
    *(uint8_t*)0x7fff001fef34 = t332;
    *(uint8_t*)0x7fff001fef33 = t333;
    *(uint8_t*)0x7fff001fef32 = t334;
    *(uint8_t*)0x7fff001fef31 = t335;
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
    *(uint8_t*)0x7fff001fef67 = t336;
    *(uint8_t*)0x7fff001fef66 = t337;
    *(uint8_t*)0x7fff001fef65 = t338;
    *(uint8_t*)0x7fff001fef64 = t339;
    *(uint8_t*)0x7fff001fef63 = t340;
    *(uint8_t*)0x7fff001fef62 = t341;
    *(uint8_t*)0x7fff001fef61 = t342;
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
    *(uint8_t*)0x7fff001fef7f = t343;
    *(uint8_t*)0x7fff001fef7e = t344;
    *(uint8_t*)0x7fff001fef7d = t345;
    *(uint8_t*)0x7fff001fef7c = t346;
    *(uint8_t*)0x7fff001fef7b = t347;
    *(uint8_t*)0x7fff001fef7a = t348;
    *(uint8_t*)0x7fff001fef79 = t349;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t350;
    *(uint8_t*)0x7fff001fefbe = t351;
    *(uint8_t*)0x7fff001fefbd = t352;
    *(uint8_t*)0x7fff001fefbc = t353;
    *(uint8_t*)0x7fff001fefbb = t354;
    *(uint8_t*)0x7fff001fefba = t355;
    *(uint8_t*)0x7fff001fefb9 = t356;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fa703: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181699dc1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181699dcf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181699de4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1812ef9a2: push rbp
    *(uint8_t*)0x7fff001fee37 = t350;
    *(uint8_t*)0x7fff001fee36 = t351;
    *(uint8_t*)0x7fff001fee35 = t352;
    *(uint8_t*)0x7fff001fee34 = t353;
    *(uint8_t*)0x7fff001fee33 = t354;
    *(uint8_t*)0x7fff001fee32 = t355;
    *(uint8_t*)0x7fff001fee31 = t356;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812ef9d4: cmp edx, eax
    *(bytes<0>*)<sym> = 0x68;

    // 0x1812ef9f7: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812efa21: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812efaac: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xba;
    *(uint8_t*)0x7fff001fedce = 0x3b;
    *(uint8_t*)0x7fff001fedcd = 0x5f;
    *(uint8_t*)0x7fff001fedcc = 0x97;
    *(uint8_t*)0x7fff001fedcb = 0xea;
    *(uint8_t*)0x7fff001fedca = 0xc9;
    *(uint8_t*)0x7fff001fedc9 = 0x8d;
    *(uint64_t*)0x7fff001fedc8 = v3003;

    // 0x1812efad5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3101;

    // 0x1812efb27: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbad743a4f66469de;

    // 0x1812efb34: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3298;

    // 0x1812efb52: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0xc8;
    *(uint8_t*)0x7fff001fee0e = 0x1e;
    *(uint8_t*)0x7fff001fee0d = 0xab;
    *(uint8_t*)0x7fff001fee0c = 0x7f;
    *(uint8_t*)0x7fff001fee0b = 0x71;
    *(uint8_t*)0x7fff001fee0a = 0xdc;
    *(uint8_t*)0x7fff001fee09 = 0xa5;
    *(uint64_t*)0x7fff001fee08 = v2924;

    // 0x1812efb56: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d05360b329b2d69;

    // 0x1812efb5c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3358;

    // 0x1812efb6a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d05360b329b2d6a;

    // 0x1812efb7f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb356165f9bb4c13a;

    // 0x1812efb8f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb356165f9bb4c139;

    // 0x1812efc42: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t357;
    *(uint8_t*)0x7fff001fed4e = t358;
    *(uint8_t*)0x7fff001fed4d = t359;
    *(uint8_t*)0x7fff001fed4c = t360;
    *(uint8_t*)0x7fff001fed4b = t361;
    *(uint8_t*)0x7fff001fed4a = t362;
    *(uint8_t*)0x7fff001fed49 = t363;
    *(uint64_t*)0x7fff001fed48 = v2865;

    // 0x1812efc88: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t364;
    *(uint8_t*)0x7fff001fed36 = t365;
    *(uint8_t*)0x7fff001fed35 = t366;
    *(uint8_t*)0x7fff001fed34 = t367;
    *(uint8_t*)0x7fff001fed33 = t368;
    *(uint8_t*)0x7fff001fed32 = t369;
    *(uint8_t*)0x7fff001fed31 = t370;
    *(uint64_t*)0x7fff001fed30 = v3698;

    // 0x1812efce2: cmp r15, rcx
    *(bytes<0>*)<sym> = t371;

    // 0x1812efce9: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x1812efcf4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x86;
    *(uint8_t*)0x7fff001fedd6 = 0xe7;
    *(uint8_t*)0x7fff001fedd5 = 0x56;
    *(uint8_t*)0x7fff001fedd4 = 0xde;
    *(uint8_t*)0x7fff001fedd3 = 0x2a;
    *(uint8_t*)0x7fff001fedd2 = 0xb8;
    *(uint8_t*)0x7fff001fedd1 = 0xeb;
    *(uint64_t*)0x7fff001fedd0 = v3830;

    // 0x1812efcfc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t372;
    *(uint8_t*)0x7fff001fee06 = t373;
    *(uint8_t*)0x7fff001fee05 = t374;
    *(uint8_t*)0x7fff001fee04 = t375;
    *(uint8_t*)0x7fff001fee03 = t376;
    *(uint8_t*)0x7fff001fee02 = t377;
    *(uint8_t*)0x7fff001fee01 = t378;
    *(uint64_t*)0x7fff001fee00 = v3843;

    // 0x1812efd04: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v3856;

    // 0x1812efd0f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t379;
    *(uint8_t*)0x7fff001fede6 = t380;
    *(uint8_t*)0x7fff001fede5 = t381;
    *(uint8_t*)0x7fff001fede4 = t382;
    *(uint8_t*)0x7fff001fede3 = t383;
    *(uint8_t*)0x7fff001fede2 = t384;
    *(uint8_t*)0x7fff001fede1 = t385;
    *(uint64_t*)0x7fff001fede0 = v3869;

    // 0x1812efd1a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t386;
    *(uint8_t*)0x7fff001fed5e = t387;
    *(uint8_t*)0x7fff001fed5d = t388;
    *(uint8_t*)0x7fff001fed5c = t389;
    *(uint8_t*)0x7fff001fed5b = t390;
    *(uint8_t*)0x7fff001fed5a = t391;
    *(uint8_t*)0x7fff001fed59 = t392;
    *(uint64_t*)0x7fff001fed58 = v3882;

    // 0x1812efd28: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t393;
    *(uint8_t*)0x7fff001fed46 = t394;
    *(uint8_t*)0x7fff001fed45 = t395;
    *(uint8_t*)0x7fff001fed44 = t396;
    *(uint8_t*)0x7fff001fed43 = t397;
    *(uint8_t*)0x7fff001fed42 = t398;
    *(uint8_t*)0x7fff001fed41 = t399;
    *(uint64_t*)0x7fff001fed40 = v3895;

    // 0x1812efd36: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t400;
    *(uint8_t*)0x7fff001fedfe = t401;
    *(uint8_t*)0x7fff001fedfd = t402;
    *(uint8_t*)0x7fff001fedfc = t403;
    *(uint8_t*)0x7fff001fedfb = t404;
    *(uint8_t*)0x7fff001fedfa = t405;
    *(uint8_t*)0x7fff001fedf9 = t406;
    *(uint64_t*)0x7fff001fedf8 = v3908;

    // 0x1812efd41: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3921;

    // 0x1812efd86: and r9d, r11d
    *(bytes<0>*)<sym> = t407;

    // 0x1812efd8c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t408;
    *(uint8_t*)0x7fff001fedf6 = t409;
    *(uint8_t*)0x7fff001fedf5 = t410;
    *(uint8_t*)0x7fff001fedf4 = t411;
    *(uint8_t*)0x7fff001fedf3 = t412;
    *(uint8_t*)0x7fff001fedf2 = t413;
    *(uint8_t*)0x7fff001fedf1 = t414;
    *(uint64_t*)0x7fff001fedf0 = v3985;

    // 0x1812efe23: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4167;

    // 0x1812efe56: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4087;

    // 0x1812efe8e: cmp r14, r8
    *(bytes<0>*)<sym> = 0xf603d6a80d5b9d02;

    // 0x1812efe9f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4307;

    // 0x1812efed2: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xf5;
    *(uint8_t*)0x7fff001fed56 = 0x9f;
    *(uint8_t*)0x7fff001fed55 = 0xb9;
    *(uint8_t*)0x7fff001fed54 = 0x53;
    *(uint8_t*)0x7fff001fed53 = 0xc5;
    *(uint8_t*)0x7fff001fed52 = 0x85;
    *(uint8_t*)0x7fff001fed51 = 0x59;
    *(uint64_t*)0x7fff001fed50 = v4376;

    // 0x1812efef6: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4424;

    // 0x1812eff2b: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x50;
    *(uint8_t*)0x7fff001fee16 = 0xc8;
    *(uint8_t*)0x7fff001fee15 = 0xc6;
    *(uint8_t*)0x7fff001fee14 = 0x78;
    *(uint8_t*)0x7fff001fee13 = 0x1d;
    *(uint8_t*)0x7fff001fee12 = 0xe1;
    *(uint8_t*)0x7fff001fee11 = 0x8d;
    *(uint64_t*)0x7fff001fee10 = v4493;

    // 0x1812f0010: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4755;

    // 0x1812f0061: cmp r11, rcx
    *(bytes<0>*)<sym> = t415;

    // 0x1812f0090: movzx ecx, sil
    *(bytes<0>*)<sym> = t416;
    *(bytes<0>*)<sym> = t417;

    // 0x1812f0094: and r15d, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x1812f0162: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t419;
    *(uint8_t*)0x7fff001fed7e = t420;
    *(uint8_t*)0x7fff001fed7d = t421;
    *(uint8_t*)0x7fff001fed7c = t422;
    *(uint8_t*)0x7fff001fed7b = t423;
    *(uint8_t*)0x7fff001fed7a = t424;
    *(uint8_t*)0x7fff001fed79 = t425;
    *(uint64_t*)0x7fff001fed78 = v4919;

    // 0x1812f01ad: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xefce11993cc4876a;

    // 0x1812f01f3: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0xf;
    *(uint8_t*)0x7fff001fed76 = 0x4c;
    *(uint8_t*)0x7fff001fed75 = 0xc6;
    *(uint8_t*)0x7fff001fed74 = 0x9d;
    *(uint8_t*)0x7fff001fed73 = 0xc6;
    *(uint8_t*)0x7fff001fed72 = 0x80;
    *(uint8_t*)0x7fff001fed71 = 0xad;
    *(uint64_t*)0x7fff001fed70 = v5323;

    // 0x1812f022d: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5270;

    // 0x1812f023b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t426;
    *(uint8_t*)0x7fff001fee2e = t427;
    *(uint8_t*)0x7fff001fee2d = t428;
    *(uint8_t*)0x7fff001fee2c = t429;
    *(uint8_t*)0x7fff001fee2b = t430;
    *(uint8_t*)0x7fff001fee2a = t431;
    *(uint8_t*)0x7fff001fee29 = t432;
    *(uint64_t*)0x7fff001fee28 = v5434;

    // 0x1812f024f: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3936;

    // 0x1812f0260: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t433;
    *(uint8_t*)0x7fff001fedae = t434;
    *(uint8_t*)0x7fff001fedad = t435;
    *(uint8_t*)0x7fff001fedac = t436;
    *(uint8_t*)0x7fff001fedab = t423;
    *(uint8_t*)0x7fff001fedaa = t424;
    *(uint8_t*)0x7fff001feda9 = t425;
    *(uint64_t*)0x7fff001feda8 = v5494;

    // 0x1812f026a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t437;
    *(uint8_t*)0x7fff001feda6 = t438;
    *(uint8_t*)0x7fff001feda5 = t439;
    *(uint8_t*)0x7fff001feda4 = t440;
    *(uint8_t*)0x7fff001feda3 = t423;
    *(uint8_t*)0x7fff001feda2 = t424;
    *(uint8_t*)0x7fff001feda1 = t425;
    *(uint64_t*)0x7fff001feda0 = v5512;

    // 0x1812f0278: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t441;
    *(uint8_t*)0x7fff001fee06 = t442;
    *(uint8_t*)0x7fff001fee05 = t443;
    *(uint8_t*)0x7fff001fee04 = t444;
    *(uint8_t*)0x7fff001fee03 = t445;
    *(uint8_t*)0x7fff001fee02 = t446;
    *(uint8_t*)0x7fff001fee01 = t447;
    *(uint64_t*)0x7fff001fee00 = v5534;

    // 0x1812f029a: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5571;

    // 0x1812f02ac: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t448;
    *(uint8_t*)0x7fff001fee26 = t449;
    *(uint8_t*)0x7fff001fee25 = t450;
    *(uint8_t*)0x7fff001fee24 = t451;
    *(uint8_t*)0x7fff001fee23 = t452;
    *(uint8_t*)0x7fff001fee22 = t453;
    *(uint8_t*)0x7fff001fee21 = t454;
    *(uint64_t*)0x7fff001fee20 = v5598;

    // 0x1812f02bd: mov edx, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x1812f02c0: and edx, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x1812f02c3: mov ecx, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x1812f02c6: and ecx, 0x7f951b01
    *(bytes<0>*)<sym> = t457;

    // 0x1812f02cc: add ecx, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x1812f02ce: mov esi, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x1812f02d1: sub esi, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x1812f02d8: add esi, eax
    *(bytes<0>*)<sym> = t460;

    // 0x1812f02da: and esi, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x1812f02e4: mov ebx, r13d
    *(bytes<0>*)<sym> = t462;

    // 0x1812f02e7: and ebx, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x1812f02f1: and r14d, 0x149b01
    *(bytes<0>*)<sym> = t464;

    // 0x1812f02f8: add eax, r10d
    *(bytes<0>*)<sym> = t465;

    // 0x1812f02fb: and eax, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x1812f02fe: cmp eax, edx
    *(bytes<0>*)<sym> = t467;

    // 0x1812f0300: adc r13d, 0
    *(bytes<0>*)<sym> = t468;

    // 0x1812f0307: sub edx, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x1812f030d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t470;
    *(uint8_t*)0x7fff001fedbe = t471;
    *(uint8_t*)0x7fff001fedbd = t472;
    *(uint8_t*)0x7fff001fedbc = t473;
    *(uint8_t*)0x7fff001fedbb = t474;
    *(uint8_t*)0x7fff001fedba = t475;
    *(uint8_t*)0x7fff001fedb9 = t476;
    *(uint64_t*)0x7fff001fedb8 = v5766;

    // 0x1812f0311: neg ecx
    *(bytes<0>*)<sym> = t477;

    // 0x1812f0313: add ecx, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x1812f0316: add ecx, 0x1951b00
    *(bytes<0>*)<sym> = t479;

    // 0x1812f031c: and ecx, r8d
    *(bytes<0>*)<sym> = t480;

    // 0x1812f0321: cmp ecx, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x1812f032a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5837;

    // 0x1812f0331: cmp esi, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x1812f033a: cmp esi, eax
    *(bytes<0>*)<sym> = t483;

    // 0x1812f033f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t484;
    *(uint8_t*)0x7fff001fedb6 = t485;
    *(uint8_t*)0x7fff001fedb5 = t486;
    *(uint8_t*)0x7fff001fedb4 = t487;
    *(uint8_t*)0x7fff001fedb3 = t488;
    *(uint8_t*)0x7fff001fedb2 = t489;
    *(uint8_t*)0x7fff001fedb1 = t490;
    *(uint64_t*)0x7fff001fedb0 = v5685;

    // 0x1812f0352: and r10d, 0x3f32
    *(bytes<0>*)<sym> = t491;

    // 0x1812f0359: sub esi, r10d
    *(bytes<0>*)<sym> = t492;

    // 0x1812f0361: add r13d, eax
    *(bytes<0>*)<sym> = t493;

    // 0x1812f036a: sub r10d, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x1812f036d: lea ecx, [r12 + rdi]
    *(bytes<0>*)<sym> = t495;

    // 0x1812f0371: lea eax, [r10 + rcx]
    *(bytes<0>*)<sym> = t496;

    // 0x1812f0375: sub eax, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x1812f037b: and r12d, r8d
    *(bytes<0>*)<sym> = t498;

    // 0x1812f0385: and r13d, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x1812f0388: cmp r13d, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x1812f038f: sub ecx, r9d
    *(bytes<0>*)<sym> = t501;

    // 0x1812f0394: and edi, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x1812f0397: add ecx, 0xa4d7f
    *(bytes<0>*)<sym> = t503;

    // 0x1812f039d: and ecx, r8d
    *(bytes<0>*)<sym> = t504;

    // 0x1812f03a2: cmp ecx, r8d
    *(bytes<0>*)<sym> = t505;

    // 0x1812f03aa: cmp edi, 0x1f5b280
    *(bytes<0>*)<sym> = t506;

    // 0x1812f03b3: and edx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t507;

    // 0x1812f03b6: or edx, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x1812f03b8: add r10d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t509;

    // 0x1812f03bc: and r8d, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x1812f03c1: cmp r8d, r13d
    *(bytes<0>*)<sym> = t511;

    // 0x1812f03ca: add r14d, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x1812f03d0: and ebx, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x1812f03d3: or ebx, edi
    *(bytes<0>*)<sym> = t514;

    // 0x1812f03d5: cmp r12d, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x1812f03e3: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t516;
    *(uint8_t*)0x7fff001fee46 = t517;
    *(uint8_t*)0x7fff001fee45 = t518;
    *(uint8_t*)0x7fff001fee44 = t519;
    *(uint8_t*)0x7fff001fee43 = t520;
    *(uint8_t*)0x7fff001fee42 = t521;
    *(uint8_t*)0x7fff001fee41 = t522;
    *(uint64_t*)0x7fff001fee40 = v6181;

    // 0x1812f03eb: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t523;
    *(uint8_t*)0x7fff001fee4e = t524;
    *(uint8_t*)0x7fff001fee4d = t525;
    *(uint8_t*)0x7fff001fee4c = t526;
    *(uint8_t*)0x7fff001fee4b = t527;
    *(uint8_t*)0x7fff001fee4a = t528;
    *(uint8_t*)0x7fff001fee49 = t529;
    *(uint64_t*)0x7fff001fee48 = v6194;

    // 0x1812f03f3: sub esi, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x1812f03f8: movzx edi, r15b
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x1812f03fc: lea ecx, [rsi + 0x3f99]
    *(bytes<0>*)<sym> = t533;

    // 0x1812f0404: or ebx, 0x7f
    *(bytes<0>*)<sym> = t534;

    // 0x1812f0407: add ebx, edi
    *(bytes<0>*)<sym> = t535;

    // 0x1812f0409: add esi, edx
    *(bytes<0>*)<sym> = t536;

    // 0x1812f040b: sub esi, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x1812f040d: add esi, 0x18
    *(bytes<0>*)<sym> = t538;

    // 0x1812f044d: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t539;
    *(uint8_t*)0x7fff001feebe = t540;
    *(uint8_t*)0x7fff001feebd = t541;
    *(uint8_t*)0x7fff001feebc = t542;
    *(uint8_t*)0x7fff001feebb = t543;
    *(uint8_t*)0x7fff001feeba = t544;
    *(uint8_t*)0x7fff001feeb9 = t545;
    *(uint64_t*)0x7fff001feeb8 = v6348;

    // 0x1812f04b4: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t546;
    *(uint8_t*)0x7fff001feec6 = t547;
    *(uint8_t*)0x7fff001feec5 = t548;
    *(uint8_t*)0x7fff001feec4 = t549;
    *(uint8_t*)0x7fff001feec3 = t550;
    *(uint8_t*)0x7fff001feec2 = t551;
    *(uint8_t*)0x7fff001feec1 = t552;
    *(uint64_t*)0x7fff001feec0 = v6504;

    // 0x1812f04eb: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t553;
    *(uint8_t*)0x7fff001feee6 = t554;
    *(uint8_t*)0x7fff001feee5 = t555;
    *(uint8_t*)0x7fff001feee4 = t556;
    *(uint8_t*)0x7fff001feee3 = t557;
    *(uint8_t*)0x7fff001feee2 = t558;
    *(uint8_t*)0x7fff001feee1 = t559;
    *(uint64_t*)0x7fff001feee0 = v6557;

    // 0x1812f05e5: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t560;
    *(uint8_t*)0x7fff001fef36 = t561;
    *(uint8_t*)0x7fff001fef35 = t562;
    *(uint8_t*)0x7fff001fef34 = t563;
    *(uint8_t*)0x7fff001fef33 = t564;
    *(uint8_t*)0x7fff001fef32 = t565;
    *(uint8_t*)0x7fff001fef31 = t566;
    *(uint64_t*)0x7fff001fef30 = v6837;

    // 0x1812f061f: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t567;
    *(uint8_t*)0x7fff001fef3e = t568;
    *(uint8_t*)0x7fff001fef3d = t569;
    *(uint8_t*)0x7fff001fef3c = t570;
    *(uint8_t*)0x7fff001fef3b = t571;
    *(uint8_t*)0x7fff001fef3a = t572;
    *(uint8_t*)0x7fff001fef39 = t573;
    *(uint64_t*)0x7fff001fef38 = v6908;

    // 0x1812f0721: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t574;
    *(uint8_t*)0x7fff001fefde = t575;
    *(uint8_t*)0x7fff001fefdd = t576;
    *(uint8_t*)0x7fff001fefdc = t577;
    *(uint8_t*)0x7fff001fefdb = t578;
    *(uint8_t*)0x7fff001fefda = t579;
    *(uint8_t*)0x7fff001fefd9 = t580;
    *(uint64_t*)0x7fff001fefd8 = v7209;

    // 0x1812f0747: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7248;

    // 0x18039495b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x180394960;

    // 0x180394968: call 0x18019d82a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x18039496d;

    // 0x18019d82a: push r15
    *(uint8_t*)0x7fff001feff7 = t581;
    *(uint8_t*)0x7fff001feff6 = t582;
    *(uint8_t*)0x7fff001feff5 = t583;
    *(uint8_t*)0x7fff001feff4 = t584;
    *(uint8_t*)0x7fff001feff3 = t585;
    *(uint8_t*)0x7fff001feff2 = t586;
    *(uint8_t*)0x7fff001feff1 = t587;
    *(uint64_t*)0x7fff001feff0 = v7439;

    // 0x18019d82c: push r14
    *(uint8_t*)0x7fff001fefef = t588;
    *(uint8_t*)0x7fff001fefee = t589;
    *(uint8_t*)0x7fff001fefed = t590;
    *(uint8_t*)0x7fff001fefec = t591;
    *(uint8_t*)0x7fff001fefeb = t592;
    *(uint8_t*)0x7fff001fefea = t593;
    *(uint8_t*)0x7fff001fefe9 = t594;
    *(uint64_t*)0x7fff001fefe8 = v7443;

    // 0x18019d82e: push rsi
    *(uint8_t*)0x7fff001fefe7 = t595;
    *(uint8_t*)0x7fff001fefe6 = t596;
    *(uint8_t*)0x7fff001fefe5 = t597;
    *(uint8_t*)0x7fff001fefe4 = t598;
    *(uint8_t*)0x7fff001fefe3 = t599;
    *(uint8_t*)0x7fff001fefe2 = t600;
    *(uint8_t*)0x7fff001fefe1 = t601;
    *(uint64_t*)0x7fff001fefe0 = v7459;

    // 0x18019d82f: push rdi
    *(uint8_t*)0x7fff001fefdf = t602;
    *(uint8_t*)0x7fff001fefde = t603;
    *(uint8_t*)0x7fff001fefdd = t604;
    *(uint8_t*)0x7fff001fefdc = t605;
    *(uint8_t*)0x7fff001fefdb = t606;
    *(uint8_t*)0x7fff001fefda = t607;
    *(uint8_t*)0x7fff001fefd9 = t608;
    *(uint64_t*)0x7fff001fefd8 = v7417;

    // 0x18019d830: push rbp
    *(uint8_t*)0x7fff001fefd7 = t609;
    *(uint8_t*)0x7fff001fefd6 = t610;
    *(uint8_t*)0x7fff001fefd5 = t611;
    *(uint8_t*)0x7fff001fefd4 = t612;
    *(uint8_t*)0x7fff001fefd3 = t613;
    *(uint8_t*)0x7fff001fefd2 = t614;
    *(uint8_t*)0x7fff001fefd1 = t615;
    *(uint64_t*)0x7fff001fefd0 = v7473;

    // 0x18019d831: push rbx
    *(uint8_t*)0x7fff001fefcf = t616;
    *(uint8_t*)0x7fff001fefce = t617;
    *(uint8_t*)0x7fff001fefcd = t618;
    *(uint8_t*)0x7fff001fefcc = t619;
    *(uint8_t*)0x7fff001fefcb = t620;
    *(uint8_t*)0x7fff001fefca = t621;
    *(uint8_t*)0x7fff001fefc9 = t622;
    *(uint64_t*)0x7fff001fefc8 = v7451;

    // 0x18019d873: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7642;

    // 0x18019d900: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x19;
    *(uint8_t*)0x7fff001fef99 = 0xd9;
    *(uint64_t*)0x7fff001fef98 = 0x18019d903;

    // 0xe2f0be4fd4bbd2d8: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t623;
    *(uint8_t*)0x245ade9467edc39a = t623;

    // 0xe2f0be4fd4bbd2da: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t624;
    *(uint8_t*)0x245ade9467edc39a = t624;

    // 0xe2f0be4fd4bbd2dc: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t625;
    *(uint8_t*)0x245ade9467edc39a = t625;

    // 0xe2f0be4fd4bbd2de: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t626;
    *(uint8_t*)0x245ade9467edc39a = t626;

    // 0xe2f0be4fd4bbd2e0: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t627;
    *(uint8_t*)0x245ade9467edc39a = t627;

    // 0xe2f0be4fd4bbd2e2: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t628;
    *(uint8_t*)0x245ade9467edc39a = t628;

    // 0xe2f0be4fd4bbd2e4: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t629;
    *(uint8_t*)0x245ade9467edc39a = t629;

    // 0xe2f0be4fd4bbd2e6: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t630;
    *(uint8_t*)0x245ade9467edc39a = t630;

    // 0xe2f0be4fd4bbd2e8: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t631;
    *(uint8_t*)0x245ade9467edc39a = t631;

    // 0xe2f0be4fd4bbd2ea: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t632;
    *(uint8_t*)0x245ade9467edc39a = t632;

    // 0xe2f0be4fd4bbd2ec: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t633;
    *(uint8_t*)0x245ade9467edc39a = t633;

    // 0xe2f0be4fd4bbd2ee: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t634;
    *(uint8_t*)0x245ade9467edc39a = t634;

    // 0xe2f0be4fd4bbd2f0: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t635;
    *(uint8_t*)0x245ade9467edc39a = t635;

    // 0xe2f0be4fd4bbd2f2: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t636;
    *(uint8_t*)0x245ade9467edc39a = t636;

    // 0xe2f0be4fd4bbd2f4: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t637;
    *(uint8_t*)0x245ade9467edc39a = t637;

    // 0xe2f0be4fd4bbd2f6: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t638;
    *(uint8_t*)0x245ade9467edc39a = t638;

    // 0xe2f0be4fd4bbd2f8: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t639;
    *(uint8_t*)0x245ade9467edc39a = t639;

    // 0xe2f0be4fd4bbd2fa: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t640;
    *(uint8_t*)0x245ade9467edc39a = t640;

    // 0xe2f0be4fd4bbd2fc: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t641;
    *(uint8_t*)0x245ade9467edc39a = t641;

    // 0xe2f0be4fd4bbd2fe: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t642;
    *(uint8_t*)0x245ade9467edc39a = t642;

    // 0xe2f0be4fd4bbd300: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t643;
    *(uint8_t*)0x245ade9467edc39a = t643;

    // 0xe2f0be4fd4bbd302: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t644;
    *(uint8_t*)0x245ade9467edc39a = t644;

    // 0xe2f0be4fd4bbd304: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t645;
    *(uint8_t*)0x245ade9467edc39a = t645;

    // 0xe2f0be4fd4bbd306: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t646;
    *(uint8_t*)0x245ade9467edc39a = t646;

    // 0xe2f0be4fd4bbd308: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t647;
    *(uint8_t*)0x245ade9467edc39a = t647;

    // 0xe2f0be4fd4bbd30a: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t648;
    *(uint8_t*)0x245ade9467edc39a = t648;

    // 0xe2f0be4fd4bbd30c: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t649;
    *(uint8_t*)0x245ade9467edc39a = t649;

    // 0xe2f0be4fd4bbd30e: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t650;
    *(uint8_t*)0x245ade9467edc39a = t650;

    // 0xe2f0be4fd4bbd310: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t651;
    *(uint8_t*)0x245ade9467edc39a = t651;

    // 0xe2f0be4fd4bbd312: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t652;
    *(uint8_t*)0x245ade9467edc39a = t652;

    // 0xe2f0be4fd4bbd314: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t653;
    *(uint8_t*)0x245ade9467edc39a = t653;

    // 0xe2f0be4fd4bbd316: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t654;
    *(uint8_t*)0x245ade9467edc39a = t654;

    // 0xe2f0be4fd4bbd318: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t655;
    *(uint8_t*)0x245ade9467edc39a = t655;

    // 0xe2f0be4fd4bbd31a: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t656;
    *(uint8_t*)0x245ade9467edc39a = t656;

    // 0xe2f0be4fd4bbd31c: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t657;
    *(uint8_t*)0x245ade9467edc39a = t657;

    // 0xe2f0be4fd4bbd31e: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t658;
    *(uint8_t*)0x245ade9467edc39a = t658;

    // 0xe2f0be4fd4bbd320: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t659;
    *(uint8_t*)0x245ade9467edc39a = t659;

    // 0xe2f0be4fd4bbd322: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t660;
    *(uint8_t*)0x245ade9467edc39a = t660;

    // 0xe2f0be4fd4bbd324: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t661;
    *(uint8_t*)0x245ade9467edc39a = t661;

    // 0xe2f0be4fd4bbd326: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t662;
    *(uint8_t*)0x245ade9467edc39a = t662;

    // 0xe2f0be4fd4bbd328: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t663;
    *(uint8_t*)0x245ade9467edc39a = t663;

    // 0xe2f0be4fd4bbd32a: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t664;
    *(uint8_t*)0x245ade9467edc39a = t664;

    // 0xe2f0be4fd4bbd32c: add byte ptr [rax], al
    *(uint8_t*)0x245ade9467edc39a = t665;
    *(uint8_t*)0x245ade9467edc39a = t665;
```
