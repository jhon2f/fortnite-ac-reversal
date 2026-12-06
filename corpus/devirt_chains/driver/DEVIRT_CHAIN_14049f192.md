# Devirtualized pseudocode — chain driver_14049f192

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049f192` |
| seed | `0x799b39298d909906` |
| insns_emulated | `4000` |
| expected_insns | `1198` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b485b8f239a0cd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1155 |
| raw mem_writes | 6857 |
| stmts after lifting | 2698 |
| constant-only writes before fold | 1401 |
| constant-only writes after fold  | 1401 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 766 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.22 |

## Final register state (meta.final_regs)

```
   rax = 0xa1481cd7f39a8ae4
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0x8b485b8f239a0cf
```

## CSE common sub-expressions

```
    t1 = (v3491 - v3504)
    t2 = (v3550 >> 0x16)
    t3 = (v3572 >> 0x15)
    t4 = (v3594 >> 0x2c)
    t5 = (v3614 >> 0x2b)
    t6 = zext<?>(v3636)
    t7 = zext<?>(v3639)
    t8 = zext<?>(v3647)
    t9 = zext<?>(v3656)
   t10 = zext<?>(v3661)
   t11 = zext<?>(v3669)
   t12 = zext<?>(v3678)
   t13 = zext<?>(v3687)
   t14 = zext<?>(v3696)
   t15 = zext<?>(v3704)
   t16 = zext<?>(v3707)
   t17 = concat(0x0, ((v3724 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v3741) & ~(v3745)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3749)
   t20 = zext<?>(v3760)
   t21 = zext<?>(v3765)
   t22 = zext<?>(v3774)
   t23 = (v3775 << 0x16)
   t24 = (v3697 | v3785)
   t25 = zext<?>(v3799)
   t26 = zext<?>(v3807)
   t27 = zext<?>(v3815)
   t28 = zext<?>(v3818)
   t29 = concat(0x0, ((v3835 == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((v3855 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3859)
   t32 = zext<?>(v3867)
   t33 = concat(0x0, (((~(v3884) & ~(v3888)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3892)
   t35 = zext<?>(v3900)
   t36 = concat(0x0, ((v3921 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3925)
   t38 = zext<?>(v3933)
   t39 = zext<?>(v3941)
   t40 = zext<?>(v3950)
   t41 = zext<?>(v3959)
   t42 = zext<?>(v3968)
   t43 = (v3969 << 0x2c)
   t44 = (v3792 & v3984)
   t45 = (v3986 | v3977)
   t46 = (v4011 * v3993)
   t47 = (v4013 + v2057)
   t48 = (v4353 - v4345)
   t49 = (v4363 + v4355)
   t50 = (v4828 ^ v4824)
   t51 = (v4830 * v4824)
   t52 = (v4841 >> 0x3c)
   t53 = (v4850 >> 0x20)
   t54 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t55 = (v4859 ^ v4837)
   t56 = (v4886 * v4824)
   t57 = (v4899 ^ v4897)
   t58 = (v4901 * v4897)
   t59 = (v4912 >> 0x3c)
   t60 = (v4921 >> 0x20)
   t61 = (v4923 >> (zext<64>(extract<7:0>(v4914)) & 0x3f))
   t62 = (v4930 ^ v4908)
   t63 = (v4937 * v4897)
   t64 = (v4893 ^ v4944)
   t65 = (v4955 ^ v4948)
   t66 = (v4979 ^ v4977)
   t67 = (v4981 * v4977)
   t68 = (v4992 >> 0x3c)
   t69 = (v5001 >> 0x20)
   t70 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
   t71 = (v5010 ^ v4988)
   t72 = (v5017 * v4977)
   t73 = (v5024 ^ v4944)
   t74 = (v5037 ^ v5035)
   t75 = (v5039 * v5035)
   t76 = (v5050 >> 0x3c)
   t77 = (v5059 >> 0x20)
   t78 = (v5061 >> (zext<64>(extract<7:0>(v5052)) & 0x3f))
   t79 = (v5075 ^ v5028)
   t80 = (v5068 ^ v5046)
   t81 = (v5097 * v5035)
   t82 = (v5104 ^ v4944)
   t83 = (v5115 ^ v5108)
   t84 = (v5190 | v4964)
   t85 = (v5192 | v5124)
   t86 = concat(0x0, ((v5211 == 1) ? 0x1 : 0x0))
   t87 = (v4826 ^ v5217)
   t88 = (v5219 * v5217)
   t89 = (v5230 >> 0x3c)
   t90 = (v5239 >> 0x20)
   t91 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
   t92 = zext<?>(v5259)
   t93 = (v5248 ^ v5226)
   t94 = (v5278 * v5217)
   t95 = (v5285 ^ v4944)
   t96 = (v5315 - v5307)
   t97 = (v5325 + v5317)
   t98 = (v5327 * v5260)
   t99 = (v5335 + v5307)
  t100 = (v5649 - v5339)
  t101 = (v5797 - v5339)
  t102 = (v5855 + v5807)
  t103 = (v5952 - v5944)
  t104 = (v6251 - v5339)
  t105 = (v6290 + v6282)
  t106 = (v5944 + v4038)
  t107 = (v6361 * v6363)
  t108 = (v6395 | v5158)
  t109 = (v6415 * v6363)
  t110 = zext<?>(v6425)
  t111 = zext<?>(v6428)
  t112 = zext<?>(v6436)
  t113 = zext<?>(v6439)
  t114 = zext<?>(v6447)
  t115 = zext<?>(v6456)
  t116 = zext<?>(v6459)
  t117 = zext<?>(v6467)
  t118 = zext<?>(v6476)
  t119 = zext<?>(v6479)
  t120 = zext<?>(v6488)
  t121 = (v6496 >> 0x1b)
  t122 = zext<?>(v6505)
  t123 = zext<?>(v6508)
  t124 = (v6516 >> 0x1a)
  t125 = zext<?>(v6525)
  t126 = concat(0x0, (((~(v6542) & ~(v6546)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v6558)
  t128 = zext<?>(v6569)
  t129 = zext<?>(v6578)
  t130 = (v6579 << 0x1b)
  t131 = (v6489 | v6589)
  t132 = zext<?>(v6603)
  t133 = zext<?>(v6611)
  t134 = (v6619 >> 0x36)
  t135 = (v6423 >> 0x35)
  t136 = zext<?>(v6635)
  t137 = concat(0x0, (((~(v6652) & ~(v6656)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v6660)
  t139 = zext<?>(v6669)
  t140 = concat(0x0, ((v6690 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6694)
  t142 = zext<?>(v6702)
  t143 = zext<?>(v6710)
  t144 = concat(extract<63:16>(v6621), (extract<15:0>(v6621) + zext<?>(v6721)))
  t145 = zext<?>(v6735)
  t146 = (v6744 & v6596)
  t147 = (v6746 + v6417)
  t148 = zext<?>(v6761)
  t149 = (v6762 << 0x36)
  t150 = (v6753 + v6770)
  t151 = (v6785 * v6787)
  t152 = (v6793 * v6809)
  t153 = (v6383 + v6811)
  t154 = (v6801 - v6811)
  t155 = (v7108 * v7093)
  t156 = (v7121 * v7115)
  t157 = (v7123 + v7095)
  t158 = (v7115 * v7089)
  t159 = (v7279 + v7273)
  t160 = (v7317 + v7307)
  t161 = (v7323 + v7307)
  t162 = -(v7379)
  t163 = (v7381 * v6397)
  t164 = (v7379 + v7389)
  t165 = zext<?>(v7405)
  t166 = zext<?>(v7408)
  t167 = zext<?>(v7416)
  t168 = zext<?>(v7425)
  t169 = zext<?>(v7434)
  t170 = zext<?>(v7443)
  t171 = zext<?>(v7452)
  t172 = zext<?>(v7461)
  t173 = zext<?>(v7466)
  t174 = zext<?>(v7474)
  t175 = zext<?>(v7482)
  t176 = zext<?>(v7492)
  t177 = zext<?>(v7495)
  t178 = zext<?>(v7507)
  t179 = concat(0x0, (((~(v7524) & ~(v7528)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v7540)
  t181 = zext<?>(v7551)
  t182 = zext<?>(v7560)
  t183 = (v7561 << 0x16)
  t184 = (v7483 | v7571)
  t185 = zext<?>(v7585)
  t186 = zext<?>(v7593)
  t187 = zext<?>(v7603)
  t188 = concat(0x0, (((~(v7620) & ~(v7624)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v7630)
  t190 = zext<?>(v7638)
  t191 = concat(0x0, ((v7661 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7665)
  t193 = zext<?>(v7673)
  t194 = zext<?>(v7681)
  t195 = zext<?>(v7700)
  t196 = zext<?>(v7709)
  t197 = (v7578 & v7718)
  t198 = zext<?>(v7727)
  t199 = (v7728 << 0x2c)
  t200 = (v7720 | v7736)
  t201 = (v7750 * v7743)
  t202 = (v7752 - v7393)
  t203 = -(v7393)
  t204 = -(v7782)
  t205 = (v7965 * v7967)
  t206 = (v8006 * v8002)
  t207 = (v8008 + v7969)
  t208 = (v8020 * v7967)
  t209 = (v8002 * v7963)
  t210 = (v8026 + v8022)
  t211 = (v8052 * v3993)
  t212 = (v8065 + v8054)
  t213 = (v8088 - v8081)
  t214 = (v8098 + v8090)
  t215 = (v8121 - v8117)
  t216 = (v8137 + v8129)
  t217 = (v8100 - v8117)
  t218 = (v8117 + v8081)
  t219 = (v8183 + v8175)
  t220 = (v8272 | v5077)
  t221 = (v8283 - v8281)
  t222 = (v8274 | v4957)
  t223 = (0x2e5d4 + (v8309 + v8311))
  t224 = concat(0x0, ((v8307 == 0) ? 0x1 : 0x0))
  t225 = concat(0x0, (((v8307 == 0) ? 0x1 : 0x0) & 0x8c))
  t226 = zext<?>(v8498)
  t227 = (v8501 * v8285)
  t228 = (v8508 + v8281)
  t229 = (v8531 + v5289)
  t230 = (v8533 + v8561)
  t231 = (v8569 * v8577)
  t232 = (v8561 - v8579)
  t233 = (v8591 + v8583)
  t234 = (v8543 + v8607)
  t235 = (v8637 + v8629)
  t236 = (v8677 + v8669)
  t237 = (v8777 * v8577)
  t238 = (v8773 - v8785)
  t239 = (v8797 + v8789)
  t240 = (v8828 + v8820)
  t241 = (v8852 + v8850)
  t242 = (v8866 + v8785)
  t243 = (v8906 + v8898)
  t244 = (v8908 + v8313)
  t245 = (v9092 * v9090)
  t246 = (v9098 >> 0x20)
  t247 = (v9107 >> 0x3c)
  t248 = (v9100 >> (zext<64>(extract<7:0>(v9109)) & 0x3f))
  t249 = (v9116 ^ v9094)
  t250 = (v9123 * v9090)
  t251 = (v9130 ^ v9088)
  t252 = (v9141 * v9134)
  t253 = -(v9143)
  t254 = (v9159 * v9134)
  t255 = -(v9161)
  t256 = (v9177 * v9134)
  t257 = (v9183 ^ v9088)
  t258 = (v9185 ^ v9179)
  t259 = (v9215 * v9134)
  t260 = (v9221 - v9217)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2403)
  t325 = extract<55:48>(v2403)
  t326 = extract<47:40>(v2403)
  t327 = extract<39:32>(v2403)
  t328 = extract<31:24>(v2403)
  t329 = extract<23:16>(v2403)
  t330 = extract<15:8>(v2403)
  t331 = extract<63:56>(v2059)
  t332 = extract<55:48>(v2059)
  t333 = extract<47:40>(v2059)
  t334 = extract<39:32>(v2059)
  t335 = extract<31:24>(v2059)
  t336 = extract<23:16>(v2059)
  t337 = extract<15:8>(v2059)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v3504)
  t346 = extract<55:48>(v3504)
  t347 = extract<47:40>(v3504)
  t348 = extract<39:32>(v3504)
  t349 = extract<31:24>(v3504)
  t350 = extract<23:16>(v3504)
  t351 = extract<15:8>(v3504)
  t352 = extract<63:56>(v3537)
  t353 = extract<55:48>(v3537)
  t354 = extract<47:40>(v3537)
  t355 = extract<39:32>(v3537)
  t356 = extract<31:24>(v3537)
  t357 = extract<23:16>(v3537)
  t358 = extract<15:8>(v3537)
  t359 = extract<63:56>(v3552)
  t360 = extract<55:48>(v3552)
  t361 = extract<47:40>(v3552)
  t362 = extract<39:32>(v3552)
  t363 = extract<31:24>(v3552)
  t364 = extract<23:16>(v3552)
  t365 = extract<15:8>(v3552)
  t366 = extract<63:56>(v3574)
  t367 = extract<55:48>(v3574)
  t368 = extract<47:40>(v3574)
  t369 = extract<39:32>(v3574)
  t370 = extract<31:24>(v3574)
  t371 = extract<23:16>(v3574)
  t372 = extract<15:8>(v3574)
  t373 = extract<63:56>(v3596)
  t374 = extract<55:48>(v3596)
  t375 = extract<47:40>(v3596)
  t376 = extract<39:32>(v3596)
  t377 = extract<31:24>(v3596)
  t378 = extract<23:16>(v3596)
  t379 = extract<15:8>(v3596)
  t380 = extract<63:56>(v3616)
  t381 = extract<55:48>(v3616)
  t382 = extract<47:40>(v3616)
  t383 = extract<39:32>(v3616)
  t384 = extract<31:24>(v3616)
  t385 = extract<23:16>(v3616)
  t386 = extract<15:8>(v3616)
  t387 = extract<31:0>(v3537)
  t388 = (v3636 & 0x87d93)
  t389 = (v3639 + v3639)
  t390 = extract<31:0>((v3537 + v3634))
  t391 = (v3656 & 0x3fffff)
  t392 = -(v3647)
  t393 = (extract<31:0>(v3537) + v3669)
  t394 = (v3678 + 0x87d93)
  t395 = (v3687 & 0x3fffff)
  t396 = extract<31:0>(v3581)
  t397 = (v3704 & 0x2ca8fe)
  t398 = (v3661 - 0x87d93)
  t399 = (v3696 - v3661)
  t400 = (extract<31:0>(v3559) + extract<31:0>(v3730))
  t401 = extract<31:0>((v3750 + v3758))
  t402 = (v3760 - v3707)
  t403 = (v3765 - extract<31:0>(v3747))
  t404 = (v3760 & 0x3fffff)
  t405 = (v3774 & 0x3fffff)
  t406 = extract<31:0>(v3616)
  t407 = (v3815 & 0x21d35)
  t408 = (v3799 - 0x36547f)
  t409 = (v3749 & 0x3fffff)
  t410 = (extract<31:0>(v3857) & extract<31:0>(v3730))
  t411 = (v3859 | extract<31:0>(v3841))
  t412 = (v3807 - v3799)
  t413 = (v3707 | extract<31:0>(v3747))
  t414 = -(v3892)
  t415 = (v3900 & 0x3fffff)
  t416 = (extract<31:0>(v3923) & extract<31:0>(v3747))
  t417 = (v3925 | extract<31:0>(v3890))
  t418 = (v3933 + v3818)
  t419 = (v3867 + extract<31:0>(v3596))
  t420 = (v3950 - v3941)
  t421 = (v3959 + 0x90e9a)
  t422 = extract<63:56>(v3993)
  t423 = extract<55:48>(v3993)
  t424 = extract<47:40>(v3993)
  t425 = extract<39:32>(v3993)
  t426 = extract<31:24>(v3993)
  t427 = extract<23:16>(v3993)
  t428 = extract<15:8>(v3993)
  t429 = extract<63:56>(v4019)
  t430 = extract<55:48>(v4019)
  t431 = extract<47:40>(v4019)
  t432 = extract<39:32>(v4019)
  t433 = extract<31:24>(v4019)
  t434 = extract<23:16>(v4019)
  t435 = extract<15:8>(v4019)
  t436 = extract<63:56>(v4051)
  t437 = extract<55:48>(v4051)
  t438 = extract<47:40>(v4051)
  t439 = extract<39:32>(v4051)
  t440 = extract<31:24>(v4051)
  t441 = extract<23:16>(v4051)
  t442 = extract<15:8>(v4051)
  t443 = extract<63:56>(v4090)
  t444 = extract<55:48>(v4090)
  t445 = extract<47:40>(v4090)
  t446 = extract<39:32>(v4090)
  t447 = extract<31:24>(v4090)
  t448 = extract<23:16>(v4090)
  t449 = extract<15:8>(v4090)
  t450 = extract<63:56>(v4142)
  t451 = extract<55:48>(v4142)
  t452 = extract<47:40>(v4142)
  t453 = extract<39:32>(v4142)
  t454 = extract<31:24>(v4142)
  t455 = extract<23:16>(v4142)
  t456 = extract<15:8>(v4142)
  t457 = extract<63:56>(v4155)
  t458 = extract<55:48>(v4155)
  t459 = extract<47:40>(v4155)
  t460 = extract<39:32>(v4155)
  t461 = extract<31:24>(v4155)
  t462 = extract<23:16>(v4155)
  t463 = extract<15:8>(v4155)
  t464 = extract<63:56>(v4194)
  t465 = extract<55:48>(v4194)
  t466 = extract<47:40>(v4194)
  t467 = extract<39:32>(v4194)
  t468 = extract<31:24>(v4194)
  t469 = extract<23:16>(v4194)
  t470 = extract<15:8>(v4194)
  t471 = extract<63:56>(v3529)
  t472 = extract<55:48>(v3529)
  t473 = extract<47:40>(v3529)
  t474 = extract<39:32>(v3529)
  t475 = extract<31:24>(v3529)
  t476 = extract<23:16>(v3529)
  t477 = extract<15:8>(v3529)
  t478 = extract<63:56>(v4957)
  t479 = extract<55:48>(v4957)
  t480 = extract<47:40>(v4957)
  t481 = extract<39:32>(v4957)
  t482 = extract<31:24>(v4957)
  t483 = extract<23:16>(v4957)
  t484 = extract<15:8>(v4957)
  t485 = extract<63:56>(v5077)
  t486 = extract<55:48>(v5077)
  t487 = extract<47:40>(v5077)
  t488 = extract<39:32>(v5077)
  t489 = extract<31:24>(v5077)
  t490 = extract<23:16>(v5077)
  t491 = extract<15:8>(v5077)
  t492 = extract<63:56>(v5117)
  t493 = extract<55:48>(v5117)
  t494 = extract<47:40>(v5117)
  t495 = extract<39:32>(v5117)
  t496 = extract<31:24>(v5117)
  t497 = extract<23:16>(v5117)
  t498 = extract<15:8>(v5117)
  t499 = (extract<31:0>(v5215) & 0x1)
  t500 = extract<63:56>(v5260)
  t501 = extract<55:48>(v5260)
  t502 = extract<47:40>(v5260)
  t503 = extract<39:32>(v5260)
  t504 = extract<31:24>(v5259)
  t505 = extract<23:16>(v5259)
  t506 = extract<15:8>(v5259)
  t507 = extract<63:56>(v5289)
  t508 = extract<55:48>(v5289)
  t509 = extract<47:40>(v5289)
  t510 = extract<39:32>(v5289)
  t511 = extract<31:24>(v5289)
  t512 = extract<23:16>(v5289)
  t513 = extract<15:8>(v5289)
  t514 = extract<63:56>(v6340)
  t515 = extract<55:48>(v6340)
  t516 = extract<47:40>(v6340)
  t517 = extract<39:32>(v6340)
  t518 = extract<31:24>(v6340)
  t519 = extract<23:16>(v6340)
  t520 = extract<15:8>(v6340)
  t521 = extract<63:56>(v6397)
  t522 = extract<55:48>(v6397)
  t523 = extract<47:40>(v6397)
  t524 = extract<39:32>(v6397)
  t525 = extract<31:24>(v6397)
  t526 = extract<23:16>(v6397)
  t527 = extract<15:8>(v6397)
  t528 = extract<31:0>(v6423)
  t529 = (v6425 & 0x7ffffff)
  t530 = (v6436 & 0x49712a)
  t531 = (v6439 + v6439)
  t532 = extract<31:0>((0x449712a + v6423))
  t533 = (v6456 & 0x7ffffff)
  t534 = -(v6447)
  t535 = extract<31:0>((v6423 + v6468))
  t536 = (v6476 + 0x449712a)
  t537 = (v6479 & 0x7ffffff)
  t538 = extract<31:0>(v6498)
  t539 = (v6505 & 0x7ffffff)
  t540 = (extract<31:0>(v6518) & 0x4deef1b)
  t541 = (v6488 - v6459)
  t542 = (v6459 - v6428)
  t543 = ((extract<31:0>(v6498) + 0x66f778d) + zext<?>(v6552))
  t544 = (v6558 - v6525)
  t545 = (v6569 - extract<31:0>(v6548))
  t546 = (v6578 & 0x7ffffff)
  t547 = (v6558 & 0x7ffffff)
  t548 = (extract<31:0>(v6628) & 0xa7)
  t549 = (v6603 - v6611)
  t550 = (v6525 + extract<31:0>(v6548))
  t551 = -(v6660)
  t552 = (v6669 & 0x7ffffff)
  t553 = (extract<31:0>(v6692) & extract<31:0>(v6548))
  t554 = (v6694 | extract<31:0>(v6658))
  t555 = (v6702 + v6635)
  t556 = (v6611 - v6508)
  t557 = (extract<31:0>(v6727) - v6710)
  t558 = (v6735 + 0x253)
  t559 = extract<63:56>(v6888)
  t560 = extract<55:48>(v6888)
  t561 = extract<47:40>(v6888)
  t562 = extract<39:32>(v6888)
  t563 = extract<31:24>(v6888)
  t564 = extract<23:16>(v6888)
  t565 = extract<15:8>(v6888)
  t566 = extract<31:0>(v7403)
  t567 = (v7405 & 0x3ac2a)
  t568 = (v7408 + v7408)
  t569 = (0x3ac2a + extract<31:0>(v7403))
  t570 = -(v7416)
  t571 = (v7434 + extract<31:0>(v7403))
  t572 = (v7443 + 0x3ac2a)
  t573 = (v7461 & 0x3fffff)
  t574 = (v7425 & 0x3fffff)
  t575 = (v7452 & 0x3fffff)
  t576 = extract<31:0>(v7490)
  t577 = (v7492 & 0x3fffff)
  t578 = (extract<31:0>(v7505) & 0x1cf566)
  t579 = (v7482 - v7474)
  t580 = (v7474 - v7466)
  t581 = ((extract<31:0>(v7490) + 0x2e7ab3) + zext<?>(v7534))
  t582 = (v7540 - v7507)
  t583 = (v7551 - extract<31:0>(v7530))
  t584 = (v7560 & 0x3fffff)
  t585 = (v7540 & 0x3fffff)
  t586 = (extract<31:0>(v7601) & 0xe10db)
  t587 = (v7585 - v7593)
  t588 = (v7507 | extract<31:0>(v7530))
  t589 = -(v7630)
  t590 = (v7638 & 0x3fffff)
  t591 = (extract<31:0>(v7663) & extract<31:0>(v7530))
  t592 = (v7665 | extract<31:0>(v7626))
  t593 = (v7673 + v7603)
  t594 = (v7593 - v7495)
  t595 = (extract<31:0>(v7698) + zext<?>(v7692))
  t596 = (v7700 - v7681)
  t597 = (v7709 + 0xf086d)
  t598 = extract<63:56>(v7866)
  t599 = extract<55:48>(v7866)
  t600 = extract<47:40>(v7866)
  t601 = extract<39:32>(v7866)
  t602 = extract<31:24>(v7866)
  t603 = extract<23:16>(v7866)
  t604 = extract<15:8>(v7866)
  t605 = extract<63:56>(v8313)
  t606 = extract<55:48>(v8313)
  t607 = extract<47:40>(v8313)
  t608 = extract<39:32>(v8313)
  t609 = extract<31:24>(v8313)
  t610 = extract<23:16>(v8313)
  t611 = extract<15:8>(v8313)
  t612 = extract<63:56>(v8339)
  t613 = extract<55:48>(v8339)
  t614 = extract<47:40>(v8339)
  t615 = extract<39:32>(v8339)
  t616 = extract<31:24>(v8339)
  t617 = extract<23:16>(v8339)
  t618 = extract<15:8>(v8339)
  t619 = extract<63:56>(v7369)
  t620 = extract<55:48>(v7369)
  t621 = extract<47:40>(v7369)
  t622 = extract<39:32>(v7369)
  t623 = extract<31:24>(v7369)
  t624 = extract<23:16>(v7369)
  t625 = extract<15:8>(v7369)
  t626 = extract<63:56>(v8389)
  t627 = extract<55:48>(v8389)
  t628 = extract<47:40>(v8389)
  t629 = extract<39:32>(v8389)
  t630 = extract<31:24>(v8389)
  t631 = extract<23:16>(v8389)
  t632 = extract<15:8>(v8389)
  t633 = extract<63:56>(v8044)
  t634 = extract<55:48>(v8044)
  t635 = extract<47:40>(v8044)
  t636 = extract<39:32>(v8044)
  t637 = extract<31:24>(v8044)
  t638 = extract<23:16>(v8044)
  t639 = extract<15:8>(v8044)
  t640 = extract<63:56>(v8069)
  t641 = extract<55:48>(v8069)
  t642 = extract<47:40>(v8069)
  t643 = extract<39:32>(v8069)
  t644 = extract<31:24>(v8069)
  t645 = extract<23:16>(v8069)
  t646 = extract<15:8>(v8069)
  t647 = extract<63:56>(v8197)
  t648 = extract<55:48>(v8197)
  t649 = extract<47:40>(v8197)
  t650 = extract<39:32>(v8197)
  t651 = extract<31:24>(v8197)
  t652 = extract<23:16>(v8197)
  t653 = extract<15:8>(v8197)
  t654 = (((v8307 == 0) ? 0x1 : 0x0) & 0x8c)
  t655 = zext<?>(v8497)
  t656 = extract<63:56>(v8512)
  t657 = extract<55:48>(v8512)
  t658 = extract<47:40>(v8512)
  t659 = extract<39:32>(v8512)
  t660 = extract<31:24>(v8512)
  t661 = extract<23:16>(v8512)
  t662 = extract<15:8>(v8512)
  t663 = extract<63:56>(v8693)
  t664 = extract<55:48>(v8693)
  t665 = extract<47:40>(v8693)
  t666 = extract<39:32>(v8693)
  t667 = extract<31:24>(v8693)
  t668 = extract<23:16>(v8693)
  t669 = extract<15:8>(v8693)
  t670 = extract<63:56>(v8964)
  t671 = extract<55:48>(v8964)
  t672 = extract<47:40>(v8964)
  t673 = extract<39:32>(v8964)
  t674 = extract<31:24>(v8964)
  t675 = extract<23:16>(v8964)
  t676 = extract<15:8>(v8964)
  t677 = extract<63:56>(v8972)
  t678 = extract<55:48>(v8972)
  t679 = extract<47:40>(v8972)
  t680 = extract<39:32>(v8972)
  t681 = extract<31:24>(v8972)
  t682 = extract<23:16>(v8972)
  t683 = extract<15:8>(v8972)
  t684 = extract<63:56>(v9004)
  t685 = extract<55:48>(v9004)
  t686 = extract<47:40>(v9004)
  t687 = extract<39:32>(v9004)
  t688 = extract<31:24>(v9004)
  t689 = extract<23:16>(v9004)
  t690 = extract<15:8>(v9004)
  t691 = extract<63:56>(v9002)
  t692 = extract<55:48>(v9002)
  t693 = extract<47:40>(v9002)
  t694 = extract<39:32>(v9002)
  t695 = extract<31:24>(v9002)
  t696 = extract<23:16>(v9002)
  t697 = extract<15:8>(v9002)
  t698 = extract<7:0>(v9217)
  t699 = (0x2 * extract<7:0>(v9217))
  t700 = (0x3 * extract<7:0>(v9217))
  t701 = (0x4 * extract<7:0>(v9217))
  t702 = (0x5 * extract<7:0>(v9217))
  t703 = (0x6 * extract<7:0>(v9217))
  t704 = (0x7 * extract<7:0>(v9217))
  t705 = (0x8 * extract<7:0>(v9217))
  t706 = (0x9 * extract<7:0>(v9217))
  t707 = (0xa * extract<7:0>(v9217))
  t708 = (0xb * extract<7:0>(v9217))
  t709 = (0xc * extract<7:0>(v9217))
  t710 = (0xd * extract<7:0>(v9217))
  t711 = (0xe * extract<7:0>(v9217))
  t712 = (0xf * extract<7:0>(v9217))
  t713 = (0x10 * extract<7:0>(v9217))
  t714 = (0x11 * extract<7:0>(v9217))
  t715 = (0x12 * extract<7:0>(v9217))
  t716 = (0x13 * extract<7:0>(v9217))
  t717 = (0x14 * extract<7:0>(v9217))
  t718 = (0x15 * extract<7:0>(v9217))
  t719 = (0x16 * extract<7:0>(v9217))
  t720 = (0x17 * extract<7:0>(v9217))
  t721 = (0x18 * extract<7:0>(v9217))
  t722 = (0x19 * extract<7:0>(v9217))
  t723 = (0x1a * extract<7:0>(v9217))
  t724 = (0x1b * extract<7:0>(v9217))
  t725 = (0x1c * extract<7:0>(v9217))
  t726 = (0x1d * extract<7:0>(v9217))
  t727 = (0x1e * extract<7:0>(v9217))
  t728 = (0x1f * extract<7:0>(v9217))
  t729 = (0x20 * extract<7:0>(v9217))
  t730 = (0x21 * extract<7:0>(v9217))
  t731 = (0x22 * extract<7:0>(v9217))
  t732 = (0x23 * extract<7:0>(v9217))
  t733 = (0x24 * extract<7:0>(v9217))
  t734 = (0x25 * extract<7:0>(v9217))
  t735 = (0x26 * extract<7:0>(v9217))
  t736 = (0x27 * extract<7:0>(v9217))
  t737 = (0x28 * extract<7:0>(v9217))
  t738 = (0x29 * extract<7:0>(v9217))
  t739 = (0x2a * extract<7:0>(v9217))
  t740 = (0x2b * extract<7:0>(v9217))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141094d48: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c4f772: mov rbp, rsp
    rbp = v2770;

    // 0x141c4f77c: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141c4f784: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141c4f790: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141c4f798: mov r13, r12
    r13 = v2673;

    // 0x141c4f7d3: mov r9, rax
    r9 = v2792;

    // 0x141c4f7dc: mov r12, r9
    r12 = v2868;

    // 0x141c4f7f0: imul r10, rdx
    r10 = v2899;

    // 0x141c4f817: mov r15, rdx
    r15 = v2942;

    // 0x141c4f827: mov r9, rdi
    r9 = v2807;

    // 0x141c4f838: mov rax, rcx
    rax = v2959;

    // 0x141c4f84c: mov rsi, rcx
    rsi = v2988;

    // 0x141c4f84f: mov rdi, rcx
    rdi = v2988;

    // 0x141c4f852: xor rsi, rdx
    rsi = v2990;

    // 0x141c4f859: mov rcx, rsi
    rcx = v3003;

    // 0x141c4f860: mov r8, rsi
    r8 = v3003;

    // 0x141c4f888: mov rdx, rdi
    rdx = v2994;

    // 0x141c4f88b: xor rdx, rax
    rdx = v3053;

    // 0x141c4f892: mov rcx, rdx
    rcx = v3064;

    // 0x141c4f899: mov rsi, rdx
    rsi = v3064;

    // 0x141c4f8c4: mov rsi, rdi
    rsi = v2994;

    // 0x141c4f8ce: xor rsi, rax
    rsi = v3120;

    // 0x141c4f8d5: mov rcx, rsi
    rcx = v3142;

    // 0x141c4f8dc: mov r14, rsi
    r14 = v3142;

    // 0x141c4f903: or rcx, rdx
    rcx = v3113;

    // 0x141c4f917: mov rsi, rdi
    rsi = v2994;

    // 0x141c4f91a: xor rsi, rdx
    rsi = v3236;

    // 0x141c4f921: mov rcx, rsi
    rcx = v3247;

    // 0x141c4f928: mov r14, rsi
    r14 = v3247;

    // 0x141c4f971: imul rbx, rcx
    rbx = v3034;

    // 0x141c4f980: add rdi, r10
    rdi = v2907;

    // 0x141c4f9d6: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x141c4f9e4: sub r14, rax
    r14 = t1;

    // 0x141c4f9eb: add r14, rax
    r14 = v3504;

    // 0x141c4f9ee: mov r8, qword ptr [r13 + 0x88]
    r8 = v2058;

    // 0x141c4f9f9: mov rax, r8
    rax = v3537;

    // 0x141c4f9fc: shr rax, 0x16
    rax = t2;

    // 0x141c4fa00: mov r9, rax
    r9 = v3552;

    // 0x141c4fa0a: mov rax, r8
    rax = v3537;

    // 0x141c4fa0d: shr rax, 0x15
    rax = t3;

    // 0x141c4fa11: mov rcx, rax
    rcx = v3574;

    // 0x141c4fa1b: mov rax, r8
    rax = v3537;

    // 0x141c4fa1e: shr rax, 0x2c
    rax = t4;

    // 0x141c4fa29: mov r10, r8
    r10 = v3537;

    // 0x141c4fa2c: shr r10, 0x2b
    r10 = t5;

    // 0x141c4fa3c: mov edx, r8d
    rdx = t6;

    // 0x141c4fa3f: and edx, eax
    rdx = t7;

    // 0x141c4fa41: add edx, edx
    rdx = t8;

    // 0x141c4fa43: lea esi, [r8 + rax]
    rsi = t9;

    // 0x141c4fa4d: and esi, r12d
    rsi = t10;

    // 0x141c4fa50: neg edx
    rdx = t11;

    // 0x141c4fa52: add r8d, edx
    r8 = t12;

    // 0x141c4fa55: add r8d, 0x87d93
    r8 = t13;

    // 0x141c4fa5c: and r8d, r12d
    r8 = t14;

    // 0x141c4fa5f: mov r11d, ecx
    r11 = t15;

    // 0x141c4fa62: and r11d, 0x2ca8fe
    r11 = t16;

    // 0x141c4fa6e: setb r15b
    r15 = t17;

    // 0x141c4fa77: seta bl
    rbx = t18;

    // 0x141c4fa7a: add r9d, r15d
    r9 = t19;

    // 0x141c4fa83: lea edx, [r9 + r13]
    rdx = t20;

    // 0x141c4fa87: mov ecx, edx
    rcx = t20;

    // 0x141c4fa89: sub edx, r11d
    rdx = t21;

    // 0x141c4fa8c: sub edx, ebx
    rdx = t22;

    // 0x141c4fa8e: mov esi, edx
    rsi = t22;

    // 0x141c4fa90: shl rdx, 0x16
    rdx = t23;

    // 0x141c4fa94: or r8, rdx
    r8 = t24;

    // 0x141c4fa97: and ecx, r12d
    rcx = t25;

    // 0x141c4fa9a: and esi, r12d
    rsi = t26;

    // 0x141c4fa9d: mov edx, r10d
    rdx = t27;

    // 0x141c4faa0: and edx, 0x21d35
    rdx = t28;

    // 0x141c4faab: setb al
    rax = t29;

    // 0x141c4fab8: sete r13b
    r13 = t30;

    // 0x141c4fabc: and r13d, r15d
    r13 = t31;

    // 0x141c4fabf: or r13d, eax
    r13 = t32;

    // 0x141c4fac6: seta al
    rax = t33;

    // 0x141c4fac9: or r11d, ebx
    r11 = t34;

    // 0x141c4facc: neg r11d
    r11 = t35;

    // 0x141c4fad8: sete cl
    rcx = t36;

    // 0x141c4fadb: and ecx, ebx
    rcx = t37;

    // 0x141c4fadd: or ecx, eax
    rcx = t38;

    // 0x141c4fadf: add ecx, edx
    rcx = t39;

    // 0x141c4fae1: add r13d, dword ptr [rbp - 0xa0]
    r13 = t40;

    // 0x141c4fae8: sub r13d, ecx
    r13 = t41;

    // 0x141c4faeb: add r13d, 0x90e9a
    r13 = t42;

    // 0x141c4faf2: shl r13, 0x2c
    r13 = t43;

    // 0x141c4fb00: and r8, rax
    r8 = t44;

    // 0x141c4fb03: or r8, r13
    r8 = t45;

    // 0x141c4fb17: imul rax, r8
    rax = t46;

    // 0x141c4fb1b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2809;

    // 0x141c4fb22: add rax, qword ptr [rcx + 0x120]
    rax = t47;

    // 0x141c4fb30: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x141c4fb3a: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x141c4fb58: mov r9, qword ptr [rcx + 0x50]
    r9 = v2054;

    // 0x141c4fb79: mov rsi, qword ptr [rcx + 0xc0]
    rsi = v2390;

    // 0x141c4fb87: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x141c4fb95: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x141c4fbbf: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x141c4fbcd: mov rax, qword ptr [rbp - 0x50]
    rax = v3449;

    // 0x141c4fbdf: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2955;

    // 0x141c4fbe6: mov r11, qword ptr [rbp - 0x58]
    r11 = v2868;

    // 0x141c4fc07: mov r8, qword ptr [rbp - 0x48]
    r8 = v2959;

    // 0x141c4fc1b: imul rax, qword ptr [rbp - 0x20]
    rax = v4243;

    // 0x141c4fc33: imul rdx, qword ptr [rbp - 0x18]
    rdx = v4272;

    // 0x141c4fc3b: mov r10, qword ptr [rbp - 0x10]
    r10 = v2944;

    // 0x141c4fc43: add r8, rax
    r8 = v4280;

    // 0x141c4fc56: mov rcx, r9
    rcx = v4090;

    // 0x141c4fc59: sub rcx, rax
    rcx = t48;

    // 0x141c4fc66: add rdx, rcx
    rdx = t49;

    // 0x141c4fc7a: add r14, rdx
    r14 = v4375;

    // 0x141c4fca4: mov r13, qword ptr [rbp - 0x60]
    r13 = v2794;

    // 0x141c4fca8: mov rdx, r13
    rdx = v4424;

    // 0x141c4fcab: xor rdx, rax
    rdx = v4422;

    // 0x141c4fcb2: mov rcx, rdx
    rcx = v4435;

    // 0x141c4fcb9: mov rbx, rdx
    rbx = v4435;

    // 0x141c4fcc0: shr rbx, cl
    rbx = v4450;

    // 0x141c4fccd: mov r9, r13
    r9 = v4424;

    // 0x141c4fcd0: xor r9, rsi
    r9 = v4464;

    // 0x141c4fcd7: mov rcx, r9
    rcx = v4475;

    // 0x141c4fcde: mov r10, r9
    r10 = v4475;

    // 0x141c4fd00: mov rsi, r13
    rsi = v4424;

    // 0x141c4fd03: xor rsi, rdx
    rsi = v4526;

    // 0x141c4fd0a: mov rcx, rsi
    rcx = v4537;

    // 0x141c4fd11: mov rax, rsi
    rax = v4537;

    // 0x141c4fd2f: mov rsi, r13
    rsi = v4424;

    // 0x141c4fd32: xor rsi, rdx
    rsi = v4584;

    // 0x141c4fd39: mov rcx, rsi
    rcx = v4595;

    // 0x141c4fd40: mov r9, rsi
    r9 = v4595;

    // 0x141c4fd79: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3434;

    // 0x141c4fd85: mov rsi, r10
    rsi = v4522;

    // 0x141c4fdb3: mov rsi, r13
    rsi = v4424;

    // 0x141c4fdb6: xor rsi, rax
    rsi = v4734;

    // 0x141c4fdbd: mov rcx, rsi
    rcx = v4745;

    // 0x141c4fdc4: mov r9, rsi
    r9 = v4745;

    // 0x141c4fdee: mov r8, rcx
    r8 = v4820;

    // 0x141c4fdfb: mov r10, qword ptr [rbp - 0x30]
    r10 = v3537;

    // 0x141c4fdff: mov rsi, r10
    rsi = v4826;

    // 0x141c4fe02: xor rsi, rdx
    rsi = t50;

    // 0x141c4fe05: imul rsi, rdx
    rsi = t51;

    // 0x141c4fe09: mov rcx, rsi
    rcx = v4837;

    // 0x141c4fe0c: shr rcx, 0x3c
    rcx = t52;

    // 0x141c4fe10: mov rax, rsi
    rax = v4837;

    // 0x141c4fe13: shr rax, 0x20
    rax = t53;

    // 0x141c4fe17: shr rax, cl
    rax = t54;

    // 0x141c4fe1d: mov r11, r8
    r11 = v4866;

    // 0x141c4fe24: xor rax, rsi
    rax = t55;

    // 0x141c4fe27: imul rax, rdx
    rax = t56;

    // 0x141c4fe35: mov rsi, r10
    rsi = v4826;

    // 0x141c4fe38: xor rsi, rdx
    rsi = t57;

    // 0x141c4fe3b: imul rsi, rdx
    rsi = t58;

    // 0x141c4fe3f: mov rcx, rsi
    rcx = v4908;

    // 0x141c4fe42: shr rcx, 0x3c
    rcx = t59;

    // 0x141c4fe46: mov r8, rsi
    r8 = v4908;

    // 0x141c4fe49: shr r8, 0x20
    r8 = t60;

    // 0x141c4fe4d: shr r8, cl
    r8 = t61;

    // 0x141c4fe50: xor r8, rsi
    r8 = t62;

    // 0x141c4fe53: imul r8, rdx
    r8 = t63;

    // 0x141c4fe57: xor rax, r8
    rax = t64;

    // 0x141c4fe64: xor rcx, rax
    rcx = t65;

    // 0x141c4fe67: mov rbx, rcx
    rbx = v4957;

    // 0x141c4fe7b: mov rsi, r10
    rsi = v4826;

    // 0x141c4fe7e: xor rsi, rdx
    rsi = t66;

    // 0x141c4fe81: imul rsi, rdx
    rsi = t67;

    // 0x141c4fe85: mov rcx, rsi
    rcx = v4988;

    // 0x141c4fe88: shr rcx, 0x3c
    rcx = t68;

    // 0x141c4fe8c: mov rax, rsi
    rax = v4988;

    // 0x141c4fe8f: shr rax, 0x20
    rax = t69;

    // 0x141c4fe93: shr rax, cl
    rax = t70;

    // 0x141c4fe96: xor rax, rsi
    rax = t71;

    // 0x141c4fe99: imul rax, rdx
    rax = t72;

    // 0x141c4fe9d: xor rax, r8
    rax = t73;

    // 0x141c4feaa: mov rsi, r10
    rsi = v4826;

    // 0x141c4fead: xor rsi, rdx
    rsi = t74;

    // 0x141c4feb0: imul rsi, rdx
    rsi = t75;

    // 0x141c4feb4: mov rcx, rsi
    rcx = v5046;

    // 0x141c4feb7: shr rcx, 0x3c
    rcx = t76;

    // 0x141c4febb: mov r9, rsi
    r9 = v5046;

    // 0x141c4febe: shr r9, 0x20
    r9 = t77;

    // 0x141c4fec2: shr r9, cl
    r9 = t78;

    // 0x141c4fecf: xor rcx, rax
    rcx = t79;

    // 0x141c4fed2: mov r14, rcx
    r14 = v5077;

    // 0x141c4fedc: xor r9, rsi
    r9 = t80;

    // 0x141c4fedf: imul r9, rdx
    r9 = t81;

    // 0x141c4fee3: xor r9, r8
    r9 = t82;

    // 0x141c4fef0: xor rax, r9
    rax = t83;

    // 0x141c4fef3: mov rdx, rax
    rdx = v5117;

    // 0x141c4ff0b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2842;

    // 0x141c4ff1f: sub r11, r15
    r11 = v5176;

    // 0x141c4ff22: imul r11, rcx
    r11 = v5178;

    // 0x141c4ff26: mov rax, r14
    rax = v5084;

    // 0x141c4ff29: or rax, rbx
    rax = t84;

    // 0x141c4ff2e: or rax, rdx
    rax = t85;

    // 0x141c4ff31: sete cl
    rcx = t86;

    // 0x141c4ff34: mov rsi, rcx
    rsi = v5213;

    // 0x141c4ff41: xor r10, rax
    r10 = t87;

    // 0x141c4ff44: imul r10, rax
    r10 = t88;

    // 0x141c4ff48: mov rcx, r10
    rcx = v5226;

    // 0x141c4ff4b: shr rcx, 0x3c
    rcx = t89;

    // 0x141c4ff4f: mov r9, r10
    r9 = v5226;

    // 0x141c4ff52: shr r9, 0x20
    r9 = t90;

    // 0x141c4ff56: shr r9, cl
    r9 = t91;

    // 0x141c4ff61: and esi, edi
    rsi = t92;

    // 0x141c4ff6a: xor r9, r10
    r9 = t93;

    // 0x141c4ff6d: imul r9, rax
    r9 = t94;

    // 0x141c4ff71: xor r9, r8
    r9 = t95;

    // 0x141c4ff7b: add r11, r15
    r11 = v5186;

    // 0x141c4ff7e: mov rax, r9
    rax = v5289;

    // 0x141c4ff81: sub rax, r11
    rax = t96;

    // 0x141c4ff8e: add r14, rax
    r14 = t97;

    // 0x141c4ff91: imul r14, rsi
    r14 = t98;

    // 0x141c4ff95: add r14, r11
    r14 = t99;

    // 0x141c4ffa2: mov rdi, r13
    rdi = v4424;

    // 0x141c4ffa5: xor rdi, rax
    rdi = v5347;

    // 0x141c4ffac: mov rcx, rdi
    rcx = v5358;

    // 0x141c4ffb3: mov rdx, rdi
    rdx = v5358;

    // 0x141c4ffc7: mov r8, r13
    r8 = v4424;

    // 0x141c4ffca: xor r8, rsi
    r8 = v5387;

    // 0x141c4ffd1: mov rcx, r8
    rcx = v5398;

    // 0x141c4ffd8: mov r10, r8
    r10 = v5398;

    // 0x141c50000: mov r8, rax
    r8 = v5458;

    // 0x141c50014: mov rsi, r13
    rsi = v4424;

    // 0x141c50017: xor rsi, rax
    rsi = v5478;

    // 0x141c5001e: mov rcx, rsi
    rcx = v5489;

    // 0x141c50025: mov rdi, rsi
    rdi = v5489;

    // 0x141c50046: mov r11, rax
    r11 = v5538;

    // 0x141c5005a: xor r13, rax
    r13 = v5558;

    // 0x141c50061: mov rcx, r13
    rcx = v5567;

    // 0x141c50068: mov rdi, r13
    rdi = v5567;

    // 0x141c50089: mov rcx, rax
    rcx = v5616;

    // 0x141c50093: mov r10, qword ptr [rbp - 0x10]
    r10 = v2944;

    // 0x141c5009a: mov r13, qword ptr [rbp - 0x40]
    r13 = v2955;

    // 0x141c500ab: sub r9, r14
    r9 = t100;

    // 0x141c500b9: mov rax, r11
    rax = v5545;

    // 0x141c500d2: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2994;

    // 0x141c500d9: xor rdx, rax
    rdx = v5701;

    // 0x141c500e0: mov rcx, rdx
    rcx = v5712;

    // 0x141c500e7: mov rdi, rdx
    rdi = v5712;

    // 0x141c500f7: mov r8, rsi
    r8 = v5748;

    // 0x141c50110: mov rdx, rdi
    rdx = v5779;

    // 0x141c50113: sub rdx, r14
    rdx = t101;

    // 0x141c50116: sub rdx, r9
    rdx = v5799;

    // 0x141c50123: mov r10, rbx
    r10 = v5257;

    // 0x141c50126: xor r10, rdi
    r10 = v5815;

    // 0x141c5012d: mov rcx, r10
    rcx = v5826;

    // 0x141c50134: mov rax, r10
    rax = v5826;

    // 0x141c50148: add rsi, rdx
    rsi = t102;

    // 0x141c5015c: mov rdi, rbx
    rdi = v5257;

    // 0x141c5015f: xor rdi, rdx
    rdi = v5876;

    // 0x141c50166: mov rcx, rdi
    rcx = v5887;

    // 0x141c5016d: mov r11, rdi
    r11 = v5887;

    // 0x141c50182: mov r8, qword ptr [rbp - 0x38]
    r8 = v3434;

    // 0x141c50190: add r10, r14
    r10 = v5339;

    // 0x141c5019d: sub rdx, r10
    rdx = t103;

    // 0x141c501c1: mov r12, rdi
    r12 = v6003;

    // 0x141c501d5: mov r11, rbx
    r11 = v5257;

    // 0x141c501d8: mov r15, rbx
    r15 = v5257;

    // 0x141c501db: xor r11, rdi
    r11 = v6018;

    // 0x141c501e2: mov rcx, r11
    rcx = v6031;

    // 0x141c501e9: mov rbx, r11
    rbx = v6031;

    // 0x141c5021a: mov r11, r15
    r11 = v6022;

    // 0x141c5021d: mov r13, r15
    r13 = v6022;

    // 0x141c50227: xor r11, rdi
    r11 = v6094;

    // 0x141c5022e: mov rcx, r11
    rcx = v6118;

    // 0x141c50235: mov r15, r11
    r15 = v6118;

    // 0x141c5026e: mov r15, r13
    r15 = v6098;

    // 0x141c50271: xor r15, rdi
    r15 = v6200;

    // 0x141c50278: mov rcx, r15
    rcx = v6211;

    // 0x141c5027f: mov r13, r15
    r13 = v6211;

    // 0x141c50293: sub r13, r14
    r13 = t104;

    // 0x141c50296: sub r13, r9
    r13 = v6258;

    // 0x141c50299: sub r13, rsi
    r13 = v6266;

    // 0x141c5029c: sub r13, rdx
    r13 = v6274;

    // 0x141c502a9: add rax, r13
    rax = t105;

    // 0x141c502ac: add r10, qword ptr [rbp - 0xa8]
    r10 = t106;

    // 0x141c502b3: add r10, rdx
    r10 = v6300;

    // 0x141c502c4: add r10, rax
    r10 = v6308;

    // 0x141c502dc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4051;

    // 0x141c502e0: imul rsi, rdx
    rsi = t107;

    // 0x141c502e4: mov r9, qword ptr [rbp - 0x48]
    r9 = v4866;

    // 0x141c502f6: mov r10, r9
    r10 = v6371;

    // 0x141c502fd: add r10, rsi
    r10 = v6365;

    // 0x141c50304: mov rax, qword ptr [rbp - 0x88]
    rax = v5260;

    // 0x141c5030b: or rax, qword ptr [rbp - 0x58]
    rax = t108;

    // 0x141c50317: imul r12, rdx
    r12 = t109;

    // 0x141c50320: mov r14, qword ptr [rbp - 0x30]
    r14 = v3537;

    // 0x141c50324: mov ecx, r14d
    rcx = t110;

    // 0x141c50327: and ecx, esi
    rcx = t111;

    // 0x141c50329: mov edi, r14d
    rdi = t112;

    // 0x141c5032c: and edi, 0x49712a
    rdi = t113;

    // 0x141c50332: add edi, edi
    rdi = t114;

    // 0x141c50334: lea eax, [r14 + 0x449712a]
    rax = t115;

    // 0x141c5033b: and eax, esi
    rax = t116;

    // 0x141c5033d: neg edi
    rdi = t117;

    // 0x141c5033f: lea r8d, [r14 + rdi]
    r8 = t118;

    // 0x141c50343: add r8d, 0x449712a
    r8 = t119;

    // 0x141c5034a: and r8d, esi
    r8 = t120;

    // 0x141c5034d: mov r11, r14
    r11 = v6423;

    // 0x141c50350: shr r11, 0x1b
    r11 = t121;

    // 0x141c50354: mov edi, r11d
    rdi = t122;

    // 0x141c50357: and edi, esi
    rdi = t123;

    // 0x141c50359: mov r15, r14
    r15 = v6423;

    // 0x141c5035c: shr r15, 0x1a
    r15 = t124;

    // 0x141c50360: and r15d, 0x4deef1b
    r15 = t125;

    // 0x141c5036d: seta r13b
    r13 = t126;

    // 0x141c50373: adc r11d, 0x66f778d
    r11 = t127;

    // 0x141c5037a: mov eax, r11d
    rax = t127;

    // 0x141c5037d: sub eax, r15d
    rax = t128;

    // 0x141c50380: sub eax, r13d
    rax = t129;

    // 0x141c50383: mov edx, eax
    rdx = t129;

    // 0x141c50385: shl rax, 0x1b
    rax = t130;

    // 0x141c50389: or r8, rax
    r8 = t131;

    // 0x141c5038c: and edx, esi
    rdx = t132;

    // 0x141c5038e: and r11d, esi
    r11 = t133;

    // 0x141c50391: mov rsi, r14
    rsi = v6423;

    // 0x141c50394: shr rsi, 0x36
    rsi = t134;

    // 0x141c50398: shr r14, 0x35
    r14 = t135;

    // 0x141c5039c: and r14d, 0xa7
    r14 = t136;

    // 0x141c503a8: seta cl
    rcx = t137;

    // 0x141c503ab: add r15d, r13d
    r15 = t138;

    // 0x141c503ae: neg r15d
    r15 = t139;

    // 0x141c503ba: sete dl
    rdx = t140;

    // 0x141c503bd: and edx, r13d
    rdx = t141;

    // 0x141c503c0: or edx, ecx
    rdx = t142;

    // 0x141c503c2: add edx, r14d
    rdx = t143;

    // 0x141c503c8: adc si, 0
    rsi = t144;

    // 0x141c503cc: sub esi, edx
    rsi = t145;

    // 0x141c503d8: and rax, r8
    rax = t146;

    // 0x141c503db: add rax, r12
    rax = t147;

    // 0x141c503de: add esi, 0x253
    rsi = t148;

    // 0x141c503e4: shl rsi, 0x36
    rsi = t149;

    // 0x141c503e8: add rax, rsi
    rax = t150;

    // 0x141c503eb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4051;

    // 0x141c503f9: imul rcx, rdx
    rcx = t151;

    // 0x141c503fd: add rax, r9
    rax = v6777;

    // 0x141c50400: add rcx, r9
    rcx = v6789;

    // 0x141c50403: mov r8, qword ptr [rbp - 0x80]
    r8 = v6397;

    // 0x141c50407: imul rax, r8
    rax = t152;

    // 0x141c5040b: add r10, rax
    r10 = t153;

    // 0x141c5040e: sub rcx, rax
    rcx = t154;

    // 0x141c50411: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6318;

    // 0x141c50415: mov r14, qword ptr [rbp - 0x28]
    r14 = v5962;

    // 0x141c50419: or rdx, r14
    rdx = v6833;

    // 0x141c50423: mov r13, qword ptr [rbp - 0x10]
    r13 = v5748;

    // 0x141c50427: mov rax, r13
    rax = v6853;

    // 0x141c5042a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5659;

    // 0x141c5042e: or rax, rsi
    rax = v6857;

    // 0x141c50431: or rax, rdx
    rax = v6835;

    // 0x141c5043f: add rcx, r10
    rcx = v6815;

    // 0x141c5044f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6003;

    // 0x141c50458: mov rax, qword ptr [rbp - 0xc0]
    rax = v5616;

    // 0x141c50476: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3296;

    // 0x141c5047d: or rcx, qword ptr [rbp - 0x70]
    rcx = v3216;

    // 0x141c5048f: or r10, rdi
    r10 = v6991;

    // 0x141c5049c: imul rax, r10
    rax = v7000;

    // 0x141c504aa: imul rdx, r10
    rdx = v7006;

    // 0x141c504c8: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4077;

    // 0x141c504d3: mov rax, rcx
    rax = v7014;

    // 0x141c504dd: mov rax, qword ptr [rbp - 0x100]
    rax = v4064;

    // 0x141c504e8: add rdx, rax
    rdx = v7058;

    // 0x141c504eb: add rdx, rdi
    rdx = v7034;

    // 0x141c50500: mov r12, qword ptr [rbp - 0x138]
    r12 = v3491;

    // 0x141c5050b: mov rdx, rsi
    rdx = v6857;

    // 0x141c5050e: or rdx, qword ptr [rbp - 0x48]
    rdx = v4866;

    // 0x141c50512: or rdx, r8
    rdx = v6809;

    // 0x141c50515: imul rdx, r12
    rdx = t155;

    // 0x141c50527: imul rax, rdx
    rax = t156;

    // 0x141c5052b: add rax, rcx
    rax = t157;

    // 0x141c50538: mov r15, qword ptr [rbp - 0x98]
    r15 = v2994;

    // 0x141c5053f: mov r11, r15
    r11 = v7137;

    // 0x141c50542: xor r11, r9
    r11 = v7135;

    // 0x141c50549: mov rcx, r11
    rcx = v7148;

    // 0x141c50550: mov rbx, r11
    rbx = v7148;

    // 0x141c5056b: mov r11, r15
    r11 = v7137;

    // 0x141c5056e: xor r11, r9
    r11 = v7188;

    // 0x141c50575: mov rcx, r11
    rcx = v7199;

    // 0x141c50578: mov r15, r11
    r15 = v7199;

    // 0x141c505b2: imul rdx, rdi
    rdx = t158;

    // 0x141c505c3: add rcx, rdx
    rcx = t159;

    // 0x141c505ca: add rax, rcx
    rax = v7127;

    // 0x141c505cd: sub rdx, rcx
    rdx = v7273;

    // 0x141c505ec: add rdi, rdx
    rdi = t160;

    // 0x141c505ef: add rsi, rdx
    rsi = t161;

    // 0x141c505f6: add rax, rdi
    rax = v7299;

    // 0x141c505f9: sub rsi, rdi
    rsi = v7335;

    // 0x141c505fc: mov r14, qword ptr [rbp - 0x18]
    r14 = v6318;

    // 0x141c50604: add rsi, rax
    rsi = v7347;

    // 0x141c50607: mov r9, qword ptr [rbp - 0x60]
    r9 = v2794;

    // 0x141c5060b: mov r13, qword ptr [rbp - 0x108]
    r13 = v4090;

    // 0x141c50612: sub r9, r13
    r9 = t162;

    // 0x141c50615: imul r9, qword ptr [rbp - 0x80]
    r9 = t163;

    // 0x141c5061a: add r13, r9
    r13 = t164;

    // 0x141c50622: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3537;

    // 0x141c50626: mov eax, ecx
    rax = t165;

    // 0x141c50628: and eax, ebx
    rax = t166;

    // 0x141c5062a: add eax, eax
    rax = t167;

    // 0x141c5062c: add ebx, ecx
    rbx = t168;

    // 0x141c5062e: neg eax
    rax = t169;

    // 0x141c50630: add eax, ecx
    rax = t170;

    // 0x141c50632: add eax, 0x3ac2a
    rax = t171;

    // 0x141c50637: mov r8d, ecx
    r8 = t172;

    // 0x141c5063f: and r8d, edi
    r8 = t173;

    // 0x141c50642: and ebx, edi
    rbx = t174;

    // 0x141c50644: and eax, edi
    rax = t175;

    // 0x141c50646: mov r11, qword ptr [rbp - 0x140]
    r11 = v3552;

    // 0x141c5064d: mov edx, r11d
    rdx = t176;

    // 0x141c50650: and edx, edi
    rdx = t177;

    // 0x141c50658: mov r12, qword ptr [rbp - 0x150]
    r12 = v3574;

    // 0x141c5065f: and r12d, 0x1cf566
    r12 = t178;

    // 0x141c5066a: seta dil
    rdi = t179;

    // 0x141c50671: adc r11d, 0x2e7ab3
    r11 = t180;

    // 0x141c50678: mov r8d, r11d
    r8 = t180;

    // 0x141c5067b: sub r8d, r12d
    r8 = t181;

    // 0x141c5067e: sub r8d, edi
    r8 = t182;

    // 0x141c50681: mov ebx, r8d
    rbx = t182;

    // 0x141c50684: shl r8, 0x16
    r8 = t183;

    // 0x141c50688: or rax, r8
    rax = t184;

    // 0x141c5068b: and ebx, r15d
    rbx = t185;

    // 0x141c5068e: and r11d, r15d
    r11 = t186;

    // 0x141c50691: mov r15, qword ptr [rbp - 0x148]
    r15 = v3616;

    // 0x141c50698: and r15d, 0xe10db
    r15 = t187;

    // 0x141c506a5: seta r8b
    r8 = t188;

    // 0x141c506a9: mov rbx, r12
    rbx = v7508;

    // 0x141c506ac: or ebx, edi
    rbx = t189;

    // 0x141c506ae: neg ebx
    rbx = t190;

    // 0x141c506b0: mov r12, rbx
    r12 = v7639;

    // 0x141c506bc: sete bl
    rbx = t191;

    // 0x141c506bf: and ebx, edi
    rbx = t192;

    // 0x141c506c1: or ebx, r8d
    rbx = t193;

    // 0x141c506c4: add ebx, r15d
    rbx = t194;

    // 0x141c506ca: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3596;

    // 0x141c506d1: adc edx, 0
    rdx = t195;

    // 0x141c506d4: sub edx, ebx
    rdx = t196;

    // 0x141c506e0: and rax, rdi
    rax = t197;

    // 0x141c506e3: add edx, 0xf086d
    rdx = t198;

    // 0x141c506e9: shl rdx, 0x2c
    rdx = t199;

    // 0x141c506ed: or rax, rdx
    rax = t200;

    // 0x141c506fa: imul rdx, rax
    rdx = t201;

    // 0x141c506fe: sub rdx, r13
    rdx = t202;

    // 0x141c50706: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6022;

    // 0x141c5070d: sub rcx, r13
    rcx = t203;

    // 0x141c50710: lea rax, [rdx + r13]
    rax = v7393;

    // 0x141c50714: mov rdi, r9
    rdi = v7389;

    // 0x141c50717: add rdi, rdx
    rdi = v7780;

    // 0x141c5071a: sub rcx, rdx
    rcx = v7770;

    // 0x141c5071d: neg rdi
    rdi = t204;

    // 0x141c50720: mov rdx, rdi
    rdx = v7798;

    // 0x141c50723: mov r11, qword ptr [rbp - 0x10]
    r11 = v5748;

    // 0x141c5072b: add rax, rdx
    rax = v7778;

    // 0x141c5072e: sub rcx, rdx
    rcx = v7790;

    // 0x141c50731: sub rdi, rdx
    rdi = v7798;

    // 0x141c50734: mov r12, qword ptr [rbp - 0x28]
    r12 = v5962;

    // 0x141c5073c: add rax, rcx
    rax = v7814;

    // 0x141c5073f: sub rdi, rcx
    rdi = v7830;

    // 0x141c50742: mov r15, r14
    r15 = v7363;

    // 0x141c50749: add rdi, rax
    rdi = v7844;

    // 0x141c5075a: imul rdx, r10
    rdx = v7885;

    // 0x141c50768: imul rdi, r10
    rdi = v7891;

    // 0x141c50786: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4116;

    // 0x141c50791: mov r9, qword ptr [rbp - 0x160]
    r9 = v4103;

    // 0x141c507a3: mov r8, rdx
    r8 = v7930;

    // 0x141c507a6: add r8, r9
    r8 = v7925;

    // 0x141c507a9: add r8, rdi
    r8 = v7919;

    // 0x141c507ba: mov r14, qword ptr [rbp - 0x168]
    r14 = v4142;

    // 0x141c507c1: imul r9, r14
    r9 = t205;

    // 0x141c507d3: or rax, r11
    rax = v7986;

    // 0x141c507d6: mov rdi, rax
    rdi = v7993;

    // 0x141c507d9: imul rdi, r14
    rdi = v7967;

    // 0x141c507e7: imul rbx, rdi
    rbx = t206;

    // 0x141c507eb: add rbx, r9
    rbx = t207;

    // 0x141c507f8: imul r9, r14
    r9 = t208;

    // 0x141c507fc: imul rdi, rdx
    rdi = t209;

    // 0x141c50800: add rdi, r9
    rdi = t210;

    // 0x141c50803: mov r11, qword ptr [rbp - 0xb8]
    r11 = v6835;

    // 0x141c5080e: add rdi, rbx
    rdi = v8012;

    // 0x141c5081b: imul rdx, qword ptr [rbp - 0x178]
    rdx = t211;

    // 0x141c50823: or r11, rax
    r11 = v7993;

    // 0x141c50826: imul r11, qword ptr [rbp - 0x180]
    r11 = v4019;

    // 0x141c5082e: add r11, rdx
    r11 = t212;

    // 0x141c5083b: mov r14, qword ptr [rbp - 0x40]
    r14 = v2955;

    // 0x141c50842: mov rbx, qword ptr [rbp - 0x170]
    rbx = v4155;

    // 0x141c50849: sub rbx, r9
    rbx = t213;

    // 0x141c50856: add rdx, rbx
    rdx = t214;

    // 0x141c50866: imul rax, rdx
    rax = v8100;

    // 0x141c5086d: sub rbx, rax
    rbx = t215;

    // 0x141c5087a: add r14, rbx
    r14 = t216;

    // 0x141c5087d: sub rdx, rax
    rdx = t217;

    // 0x141c50880: add rax, r9
    rax = t218;

    // 0x141c50887: sub rdx, r14
    rdx = v8147;

    // 0x141c5088a: add rax, r14
    rax = v8155;

    // 0x141c50897: add rbx, rax
    rbx = t219;

    // 0x141c5089e: add rbx, rdx
    rbx = v8185;

    // 0x141c508ab: imul rax, r10
    rax = v8205;

    // 0x141c508b9: imul rdx, r10
    rdx = v8211;

    // 0x141c508d7: mov rdx, qword ptr [rbp - 0x190]
    rdx = v4181;

    // 0x141c508e2: mov rax, r9
    rax = v8219;

    // 0x141c508e8: mov r14, qword ptr [rbp - 0x198]
    r14 = v4168;

    // 0x141c508f3: add rdx, r14
    rdx = v8252;

    // 0x141c508f6: add rdx, r10
    rdx = v8239;

    // 0x141c508f9: mov r9, qword ptr [rbp - 0x110]
    r9 = v5117;

    // 0x141c50900: or r9, qword ptr [rbp - 0x118]
    r9 = t220;

    // 0x141c50907: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v3504;

    // 0x141c5090e: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v4194;

    // 0x141c50915: sub r13, r12
    r13 = t221;

    // 0x141c5091f: or r9, qword ptr [rbp - 0x120]
    r9 = t222;

    // 0x141c50930: mov r10, qword ptr [rbp - 0xe8]
    r10 = v6340;

    // 0x141c50937: lea r15, [r9 + r10 + 0x2e5d4]
    r15 = t223;

    // 0x141c50943: mov r10, qword ptr [rbp - 0x90]
    r10 = v2809;

    // 0x141c5094d: mov r15, qword ptr [rbp - 0x68]
    r15 = v6888;

    // 0x141c50955: mov r15, qword ptr [rbp - 0x38]
    r15 = v7040;

    // 0x141c5095d: mov r15, qword ptr [rbp - 0x70]
    r15 = v7070;

    // 0x141c50969: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7866;

    // 0x141c50971: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7929;

    // 0x141c509a0: setne al
    rax = t224;

    // 0x141c509a3: or al, r14b
    rax = t224;

    // 0x141c509a6: and al, cl
    rax = t225;

    // 0x141c509a8: movzx eax, al
    rax = t226;

    // 0x141c509ab: or rax, qword ptr [rbp - 0xe0]
    rax = v8499;

    // 0x141c509b2: imul rax, r13
    rax = t227;

    // 0x141c509b6: add rax, r12
    rax = t228;

    // 0x141c509ca: add rax, qword ptr [rbp - 0x128]
    rax = t229;

    // 0x141c509ec: mov r11, qword ptr [rbp - 0x48]
    r11 = v4866;

    // 0x141c509f4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4038;

    // 0x141c509fb: add rdx, r8
    rdx = v8559;

    // 0x141c509fe: add rax, rdx
    rax = t230;

    // 0x141c50a01: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5260;

    // 0x141c50a08: imul rax, rbx
    rax = t231;

    // 0x141c50a0c: sub rdx, rax
    rdx = t232;

    // 0x141c50a19: add rsi, rdx
    rsi = t233;

    // 0x141c50a1c: mov r14, qword ptr [rbp - 0x20]
    r14 = v5659;

    // 0x141c50a24: sub rdx, rsi
    rdx = v8583;

    // 0x141c50a27: add rcx, rdx
    rcx = t234;

    // 0x141c50a2a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5748;

    // 0x141c50a32: sub rdx, rcx
    rdx = v8607;

    // 0x141c50a3f: add rdi, rdx
    rdi = t235;

    // 0x141c50a50: add rax, rdx
    rax = v8579;

    // 0x141c50a53: add rax, rsi
    rax = v8653;

    // 0x141c50a56: add rax, rcx
    rax = v8661;

    // 0x141c50a63: add rcx, rax
    rcx = t236;

    // 0x141c50a66: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5962;

    // 0x141c50a6e: add rcx, rdi
    rcx = v8679;

    // 0x141c50a9a: add rcx, rax
    rcx = v8728;

    // 0x141c50aae: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5158;

    // 0x141c50ab2: imul rax, rcx
    rax = v8755;

    // 0x141c50ac7: imul rsi, rcx
    rsi = v8765;

    // 0x141c50ace: imul r9, rbx
    r9 = t237;

    // 0x141c50ad2: sub rsi, r9
    rsi = t238;

    // 0x141c50adf: add rcx, rsi
    rcx = t239;

    // 0x141c50ae6: mov rdi, r15
    rdi = v8623;

    // 0x141c50ae9: or rdi, rdx
    rdi = v8687;

    // 0x141c50aec: sub rsi, rcx
    rsi = v8789;

    // 0x141c50af9: add rdx, rsi
    rdx = t240;

    // 0x141c50b00: sub rsi, rdx
    rsi = v8820;

    // 0x141c50b03: mov rdi, rsi
    rdi = v8842;

    // 0x141c50b10: add rsi, rdi
    rsi = t241;

    // 0x141c50b1f: add rax, r9
    rax = t242;

    // 0x141c50b22: add rax, rcx
    rax = v8874;

    // 0x141c50b25: add rax, rdx
    rax = v8882;

    // 0x141c50b28: add rax, rsi
    rax = v8890;

    // 0x141c50b35: add rcx, rax
    rcx = t243;

    // 0x141c50b38: add rcx, qword ptr [rbp - 0x40]
    rcx = t244;

    // 0x141c50b3c: mov r12, r10
    r12 = v8326;

    // 0x141c50b46: pop rbp
    rbp = v2057;

    // 0x14038f0d4: mov rsp, r12
    rsp = v8924;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8339;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7369;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8389;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8044;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8069;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8197;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8512;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400c112b: mov rdi, rdx
    rdi = v9008;

    // 0x1400c112e: mov rsi, rcx
    rsi = v8952;

    // 0x1400c113b: mov rdx, rcx
    rdx = v8952;

    // 0x1400c113e: imul rdx, rax
    rdx = t245;

    // 0x1400c1142: mov r14, rdx
    r14 = v9094;

    // 0x1400c1145: shr r14, 0x20
    r14 = t246;

    // 0x1400c1149: mov rcx, rdx
    rcx = v9094;

    // 0x1400c114c: shr rcx, 0x3c
    rcx = t247;

    // 0x1400c1150: shr r14, cl
    r14 = t248;

    // 0x1400c1153: xor r14, rdx
    r14 = t249;

    // 0x1400c1156: imul r14, rax
    r14 = t250;

    // 0x1400c115a: xor r14, rsi
    r14 = t251;

    // 0x1400c1167: imul rax, r14
    rax = t252;

    // 0x1400c1172: neg rax
    rax = t253;

    // 0x1400c1183: imul rax, r14
    rax = t254;

    // 0x1400c118e: neg rax
    rax = t255;

    // 0x1400c1191: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1400c119f: imul rax, r14
    rax = t256;

    // 0x1400c11ad: xor r8, rsi
    r8 = t257;

    // 0x1400c11b0: xor r8, rax
    r8 = t258;

    // 0x1400c11bd: and r9, rcx
    r9 = 0x0;

    // 0x1400c11c0: shr rcx, 0x30
    rcx = 0x0;

    // 0x1400c11ce: imul rax, r14
    rax = t259;

    // 0x1400c11d9: sub r10, rax
    r10 = t260;

    // 0x1400c11dc: call r10
    rsp = 0x7fff001fef68;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t268;
    *(uint8_t*)0x7fff001fee76 = t269;
    *(uint8_t*)0x7fff001fee75 = t270;
    *(uint8_t*)0x7fff001fee74 = t271;
    *(uint8_t*)0x7fff001fee73 = t272;
    *(uint8_t*)0x7fff001fee72 = t273;
    *(uint8_t*)0x7fff001fee71 = t274;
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
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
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
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t303;
    *(uint8_t*)0x7fff001fef3e = t304;
    *(uint8_t*)0x7fff001fef3d = t305;
    *(uint8_t*)0x7fff001fef3c = t306;
    *(uint8_t*)0x7fff001fef3b = t307;
    *(uint8_t*)0x7fff001fef3a = t308;
    *(uint8_t*)0x7fff001fef39 = t309;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t310;
    *(uint8_t*)0x7fff001fef46 = t311;
    *(uint8_t*)0x7fff001fef45 = t312;
    *(uint8_t*)0x7fff001fef44 = t313;
    *(uint8_t*)0x7fff001fef43 = t314;
    *(uint8_t*)0x7fff001fef42 = t315;
    *(uint8_t*)0x7fff001fef41 = t316;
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
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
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
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t331;
    *(uint8_t*)0x7fff001fef9e = t332;
    *(uint8_t*)0x7fff001fef9d = t333;
    *(uint8_t*)0x7fff001fef9c = t334;
    *(uint8_t*)0x7fff001fef9b = t335;
    *(uint8_t*)0x7fff001fef9a = t336;
    *(uint8_t*)0x7fff001fef99 = t337;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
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

    // 0x14049f1a9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141094d59: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141094d6a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c4f771: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c4f78c: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x141c4f7a5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc74d56064407e5;

    // 0x141c4f7a8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141c4f7b8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc74d56064407e6;

    // 0x141c4f7be: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2842;

    // 0x141c4f7df: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2868;

    // 0x141c4f7fe: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xef51692e24f1f543;

    // 0x141c4f801: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141c4f811: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xef51692e24f1f544;

    // 0x141c4f834: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2959;

    // 0x141c4f8c7: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2994;

    // 0x141c4f8f0: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3049;

    // 0x141c4f906: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3216;

    // 0x141c4f949: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3296;

    // 0x141c4f95a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3318;

    // 0x141c4f978: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2944;

    // 0x141c4f98d: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2955;

    // 0x141c4f991: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8b90ada9ff9a7ca1;

    // 0x141c4f994: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141c4f9a2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8b90ada9ff9a7ca2;

    // 0x141c4f9ad: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3434;

    // 0x141c4f9b9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v3449;

    // 0x141c4f9c4: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2809;

    // 0x141c4f9cf: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3491;

    // 0x141c4f9dd: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t345;
    *(uint8_t*)0x7fff001fec86 = t346;
    *(uint8_t*)0x7fff001fec85 = t347;
    *(uint8_t*)0x7fff001fec84 = t348;
    *(uint8_t*)0x7fff001fec83 = t349;
    *(uint8_t*)0x7fff001fec82 = t350;
    *(uint8_t*)0x7fff001fec81 = t351;
    *(uint64_t*)0x7fff001fec80 = v3504;

    // 0x141c4f9f5: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t352;
    *(uint8_t*)0x7fff001fee06 = t353;
    *(uint8_t*)0x7fff001fee05 = t354;
    *(uint8_t*)0x7fff001fee04 = t355;
    *(uint8_t*)0x7fff001fee03 = t356;
    *(uint8_t*)0x7fff001fee02 = t357;
    *(uint8_t*)0x7fff001fee01 = t358;
    *(uint64_t*)0x7fff001fee00 = v3537;

    // 0x141c4fa03: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t359;
    *(uint8_t*)0x7fff001fecf6 = t360;
    *(uint8_t*)0x7fff001fecf5 = t361;
    *(uint8_t*)0x7fff001fecf4 = t362;
    *(uint8_t*)0x7fff001fecf3 = t363;
    *(uint8_t*)0x7fff001fecf2 = t364;
    *(uint8_t*)0x7fff001fecf1 = t365;
    *(uint64_t*)0x7fff001fecf0 = v3552;

    // 0x141c4fa14: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t366;
    *(uint8_t*)0x7fff001fece6 = t367;
    *(uint8_t*)0x7fff001fece5 = t368;
    *(uint8_t*)0x7fff001fece4 = t369;
    *(uint8_t*)0x7fff001fece3 = t370;
    *(uint8_t*)0x7fff001fece2 = t371;
    *(uint8_t*)0x7fff001fece1 = t372;
    *(uint64_t*)0x7fff001fece0 = v3574;

    // 0x141c4fa22: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t373;
    *(uint8_t*)0x7fff001fed96 = t374;
    *(uint8_t*)0x7fff001fed95 = t375;
    *(uint8_t*)0x7fff001fed94 = t376;
    *(uint8_t*)0x7fff001fed93 = t377;
    *(uint8_t*)0x7fff001fed92 = t378;
    *(uint8_t*)0x7fff001fed91 = t379;
    *(uint64_t*)0x7fff001fed90 = v3596;

    // 0x141c4fa30: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t380;
    *(uint8_t*)0x7fff001fecee = t381;
    *(uint8_t*)0x7fff001feced = t382;
    *(uint8_t*)0x7fff001fecec = t383;
    *(uint8_t*)0x7fff001feceb = t384;
    *(uint8_t*)0x7fff001fecea = t385;
    *(uint8_t*)0x7fff001fece9 = t386;
    *(uint64_t*)0x7fff001fece8 = v3616;

    // 0x141c4fa3c: mov edx, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x141c4fa3f: and edx, eax
    *(bytes<0>*)<sym> = t388;

    // 0x141c4fa41: add edx, edx
    *(bytes<0>*)<sym> = t389;

    // 0x141c4fa43: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t390;

    // 0x141c4fa4d: and esi, r12d
    *(bytes<0>*)<sym> = t391;

    // 0x141c4fa50: neg edx
    *(bytes<0>*)<sym> = t392;

    // 0x141c4fa52: add r8d, edx
    *(bytes<0>*)<sym> = t393;

    // 0x141c4fa55: add r8d, 0x87d93
    *(bytes<0>*)<sym> = t394;

    // 0x141c4fa5c: and r8d, r12d
    *(bytes<0>*)<sym> = t395;

    // 0x141c4fa5f: mov r11d, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x141c4fa62: and r11d, 0x2ca8fe
    *(bytes<0>*)<sym> = t397;

    // 0x141c4fa6c: cmp esi, eax
    *(bytes<0>*)<sym> = t398;

    // 0x141c4fa74: cmp r8d, esi
    *(bytes<0>*)<sym> = t399;

    // 0x141c4fa7a: add r9d, r15d
    *(bytes<0>*)<sym> = t400;

    // 0x141c4fa83: lea edx, [r9 + r13]
    *(bytes<0>*)<sym> = t401;

    // 0x141c4fa89: sub edx, r11d
    *(bytes<0>*)<sym> = t402;

    // 0x141c4fa8c: sub edx, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x141c4fa97: and ecx, r12d
    *(bytes<0>*)<sym> = t404;

    // 0x141c4fa9a: and esi, r12d
    *(bytes<0>*)<sym> = t405;

    // 0x141c4fa9d: mov edx, r10d
    *(bytes<0>*)<sym> = t406;

    // 0x141c4faa0: and edx, 0x21d35
    *(bytes<0>*)<sym> = t407;

    // 0x141c4faa8: cmp ecx, r13d
    *(bytes<0>*)<sym> = t408;

    // 0x141c4fab1: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = t409;

    // 0x141c4fabc: and r13d, r15d
    *(bytes<0>*)<sym> = t410;

    // 0x141c4fabf: or r13d, eax
    *(bytes<0>*)<sym> = t411;

    // 0x141c4fac4: cmp esi, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x141c4fac9: or r11d, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x141c4facc: neg r11d
    *(bytes<0>*)<sym> = t414;

    // 0x141c4fad1: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t415;

    // 0x141c4fadb: and ecx, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x141c4fadd: or ecx, eax
    *(bytes<0>*)<sym> = t417;

    // 0x141c4fadf: add ecx, edx
    *(bytes<0>*)<sym> = t418;

    // 0x141c4fae1: add r13d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t419;

    // 0x141c4fae8: sub r13d, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x141c4faeb: add r13d, 0x90e9a
    *(bytes<0>*)<sym> = t421;

    // 0x141c4fb06: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t422;
    *(uint8_t*)0x7fff001fecbe = t423;
    *(uint8_t*)0x7fff001fecbd = t424;
    *(uint8_t*)0x7fff001fecbc = t425;
    *(uint8_t*)0x7fff001fecbb = t426;
    *(uint8_t*)0x7fff001fecba = t427;
    *(uint8_t*)0x7fff001fecb9 = t428;
    *(uint64_t*)0x7fff001fecb8 = v3993;

    // 0x141c4fb29: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t429;
    *(uint8_t*)0x7fff001fecb6 = t430;
    *(uint8_t*)0x7fff001fecb5 = t431;
    *(uint8_t*)0x7fff001fecb4 = t432;
    *(uint8_t*)0x7fff001fecb3 = t433;
    *(uint8_t*)0x7fff001fecb2 = t434;
    *(uint8_t*)0x7fff001fecb1 = t435;
    *(uint64_t*)0x7fff001fecb0 = v4019;

    // 0x141c4fb33: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x21;
    *(uint8_t*)0x7fff001fed8e = 0x77;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0xe4;
    *(uint8_t*)0x7fff001fed8b = 0xb9;
    *(uint8_t*)0x7fff001fed8a = 0xd8;
    *(uint8_t*)0x7fff001fed89 = 0x3f;
    *(uint64_t*)0x7fff001fed88 = v4038;

    // 0x141c4fb3e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t436;
    *(uint8_t*)0x7fff001fedce = t437;
    *(uint8_t*)0x7fff001fedcd = t438;
    *(uint8_t*)0x7fff001fedcc = t439;
    *(uint8_t*)0x7fff001fedcb = t440;
    *(uint8_t*)0x7fff001fedca = t441;
    *(uint8_t*)0x7fff001fedc9 = t442;
    *(uint64_t*)0x7fff001fedc8 = v4051;

    // 0x141c4fb46: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4064;

    // 0x141c4fb51: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4077;

    // 0x141c4fb5c: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t443;
    *(uint8_t*)0x7fff001fed2e = t444;
    *(uint8_t*)0x7fff001fed2d = t445;
    *(uint8_t*)0x7fff001fed2c = t446;
    *(uint8_t*)0x7fff001fed2b = t447;
    *(uint8_t*)0x7fff001fed2a = t448;
    *(uint8_t*)0x7fff001fed29 = t449;
    *(uint64_t*)0x7fff001fed28 = v4090;

    // 0x141c4fb67: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4103;

    // 0x141c4fb72: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4116;

    // 0x141c4fb80: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v4129;

    // 0x141c4fb8e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t450;
    *(uint8_t*)0x7fff001fecce = t451;
    *(uint8_t*)0x7fff001feccd = t452;
    *(uint8_t*)0x7fff001feccc = t453;
    *(uint8_t*)0x7fff001feccb = t454;
    *(uint8_t*)0x7fff001fecca = t455;
    *(uint8_t*)0x7fff001fecc9 = t456;
    *(uint64_t*)0x7fff001fecc8 = v4142;

    // 0x141c4fb9c: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t457;
    *(uint8_t*)0x7fff001fecc6 = t458;
    *(uint8_t*)0x7fff001fecc5 = t459;
    *(uint8_t*)0x7fff001fecc4 = t460;
    *(uint8_t*)0x7fff001fecc3 = t461;
    *(uint8_t*)0x7fff001fecc2 = t462;
    *(uint8_t*)0x7fff001fecc1 = t463;
    *(uint64_t*)0x7fff001fecc0 = v4155;

    // 0x141c4fbaa: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4168;

    // 0x141c4fbb8: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4181;

    // 0x141c4fbc6: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t464;
    *(uint8_t*)0x7fff001fec96 = t465;
    *(uint8_t*)0x7fff001fec95 = t466;
    *(uint8_t*)0x7fff001fec94 = t467;
    *(uint8_t*)0x7fff001fec93 = t468;
    *(uint8_t*)0x7fff001fec92 = t469;
    *(uint8_t*)0x7fff001fec91 = t470;
    *(uint64_t*)0x7fff001fec90 = v4194;

    // 0x141c4fbd1: mov qword ptr [rdi + rax], r14
    *(uint8_t*)0x7fff001ff04f = t471;
    *(uint8_t*)0x7fff001ff04e = t472;
    *(uint8_t*)0x7fff001ff04d = t473;
    *(uint8_t*)0x7fff001ff04c = t474;
    *(uint8_t*)0x7fff001ff04b = t475;
    *(uint8_t*)0x7fff001ff04a = t476;
    *(uint8_t*)0x7fff001ff049 = t477;
    *(uint64_t*)0x7fff001ff048 = v3529;

    // 0x141c4fd8b: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0xb4;
    *(uint8_t*)0x7fff001fecae = 0xd8;
    *(uint8_t*)0x7fff001fecad = 0x69;
    *(uint8_t*)0x7fff001fecac = 0x21;
    *(uint8_t*)0x7fff001fecab = 0x66;
    *(uint8_t*)0x7fff001fecaa = 0xce;
    *(uint8_t*)0x7fff001feca9 = 0x73;
    *(uint64_t*)0x7fff001feca8 = v4690;

    // 0x141c4fdce: mov qword ptr [r8 + rdx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0x11;
    *(uint64_t*)0x7fff001ff008 = v4387;

    // 0x141c4fde8: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4d3c2d51423d45a0;

    // 0x141c4fe20: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4866;

    // 0x141c4fe6a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t478;
    *(uint8_t*)0x7fff001fed16 = t479;
    *(uint8_t*)0x7fff001fed15 = t480;
    *(uint8_t*)0x7fff001fed14 = t481;
    *(uint8_t*)0x7fff001fed13 = t482;
    *(uint8_t*)0x7fff001fed12 = t483;
    *(uint8_t*)0x7fff001fed11 = t484;
    *(uint64_t*)0x7fff001fed10 = v4957;

    // 0x141c4fed5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t485;
    *(uint8_t*)0x7fff001fed1e = t486;
    *(uint8_t*)0x7fff001fed1d = t487;
    *(uint8_t*)0x7fff001fed1c = t488;
    *(uint8_t*)0x7fff001fed1b = t489;
    *(uint8_t*)0x7fff001fed1a = t490;
    *(uint8_t*)0x7fff001fed19 = t491;
    *(uint64_t*)0x7fff001fed18 = v5077;

    // 0x141c4fef6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t492;
    *(uint8_t*)0x7fff001fed26 = t493;
    *(uint8_t*)0x7fff001fed25 = t494;
    *(uint8_t*)0x7fff001fed24 = t495;
    *(uint8_t*)0x7fff001fed23 = t496;
    *(uint8_t*)0x7fff001fed22 = t497;
    *(uint8_t*)0x7fff001fed21 = t498;
    *(uint64_t*)0x7fff001fed20 = v5117;

    // 0x141c4ff11: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5158;

    // 0x141c4ff61: and esi, edi
    *(bytes<0>*)<sym> = t499;

    // 0x141c4ff63: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t500;
    *(uint8_t*)0x7fff001fedae = t501;
    *(uint8_t*)0x7fff001fedad = t502;
    *(uint8_t*)0x7fff001fedac = t503;
    *(uint8_t*)0x7fff001fedab = t504;
    *(uint8_t*)0x7fff001fedaa = t505;
    *(uint8_t*)0x7fff001feda9 = t506;
    *(uint64_t*)0x7fff001feda8 = v5260;

    // 0x141c4ff74: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t507;
    *(uint8_t*)0x7fff001fed0e = t508;
    *(uint8_t*)0x7fff001fed0d = t509;
    *(uint8_t*)0x7fff001fed0c = t510;
    *(uint8_t*)0x7fff001fed0b = t511;
    *(uint8_t*)0x7fff001fed0a = t512;
    *(uint8_t*)0x7fff001fed09 = t513;
    *(uint64_t*)0x7fff001fed08 = v5289;

    // 0x141c50003: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xf8;
    *(uint8_t*)0x7fff001fed66 = 0xbc;
    *(uint8_t*)0x7fff001fed65 = 0x1;
    *(uint8_t*)0x7fff001fed64 = 0x5c;
    *(uint8_t*)0x7fff001fed63 = 0x12;
    *(uint8_t*)0x7fff001fed62 = 0x44;
    *(uint8_t*)0x7fff001fed61 = 0xc4;
    *(uint64_t*)0x7fff001fed60 = v5458;

    // 0x141c50049: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xc3;
    *(uint8_t*)0x7fff001fed6e = 0xe4;
    *(uint8_t*)0x7fff001fed6d = 0x8a;
    *(uint8_t*)0x7fff001fed6c = 0xd2;
    *(uint8_t*)0x7fff001fed6b = 0x56;
    *(uint8_t*)0x7fff001fed6a = 0x2e;
    *(uint8_t*)0x7fff001fed69 = 0x3c;
    *(uint64_t*)0x7fff001fed68 = v5538;

    // 0x141c5008c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xcf;
    *(uint8_t*)0x7fff001fed76 = 0x5d;
    *(uint8_t*)0x7fff001fed75 = 0x2e;
    *(uint8_t*)0x7fff001fed74 = 0xd6;
    *(uint8_t*)0x7fff001fed73 = 0xc;
    *(uint8_t*)0x7fff001fed72 = 0xe7;
    *(uint8_t*)0x7fff001fed71 = 0x46;
    *(uint64_t*)0x7fff001fed70 = v5616;

    // 0x141c500b1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5659;

    // 0x141c500fa: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5748;

    // 0x141c50109: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xfb;
    *(uint8_t*)0x7fff001fed46 = 0x59;
    *(uint8_t*)0x7fff001fed45 = 0xbf;
    *(uint8_t*)0x7fff001fed44 = 0x40;
    *(uint8_t*)0x7fff001fed43 = 0x8c;
    *(uint8_t*)0x7fff001fed42 = 0xc7;
    *(uint8_t*)0x7fff001fed41 = 0xcd;
    *(uint64_t*)0x7fff001fed40 = v5779;

    // 0x141c501a3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5962;

    // 0x141c501ba: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa14ac22b5619c73c;

    // 0x141c501c4: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6003;

    // 0x141c50207: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdc672163f2dd98d7;

    // 0x141c5020d: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141c50220: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6022;

    // 0x141c5025e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdb512154ed85699d;

    // 0x141c502bc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6318;

    // 0x141c502c7: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t514;
    *(uint8_t*)0x7fff001fed4e = t515;
    *(uint8_t*)0x7fff001fed4d = t516;
    *(uint8_t*)0x7fff001fed4c = t517;
    *(uint8_t*)0x7fff001fed4b = t518;
    *(uint8_t*)0x7fff001fed4a = t519;
    *(uint8_t*)0x7fff001fed49 = t520;
    *(uint64_t*)0x7fff001fed48 = v6340;

    // 0x141c5030f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t521;
    *(uint8_t*)0x7fff001fedb6 = t522;
    *(uint8_t*)0x7fff001fedb5 = t523;
    *(uint8_t*)0x7fff001fedb4 = t524;
    *(uint8_t*)0x7fff001fedb3 = t525;
    *(uint8_t*)0x7fff001fedb2 = t526;
    *(uint8_t*)0x7fff001fedb1 = t527;
    *(uint64_t*)0x7fff001fedb0 = v6397;

    // 0x141c50324: mov ecx, r14d
    *(bytes<0>*)<sym> = t528;

    // 0x141c50327: and ecx, esi
    *(bytes<0>*)<sym> = t529;

    // 0x141c50329: mov edi, r14d
    *(bytes<0>*)<sym> = t528;

    // 0x141c5032c: and edi, 0x49712a
    *(bytes<0>*)<sym> = t530;

    // 0x141c50332: add edi, edi
    *(bytes<0>*)<sym> = t531;

    // 0x141c50334: lea eax, [r14 + 0x449712a]
    *(bytes<0>*)<sym> = t532;

    // 0x141c5033b: and eax, esi
    *(bytes<0>*)<sym> = t533;

    // 0x141c5033d: neg edi
    *(bytes<0>*)<sym> = t534;

    // 0x141c5033f: lea r8d, [r14 + rdi]
    *(bytes<0>*)<sym> = t535;

    // 0x141c50343: add r8d, 0x449712a
    *(bytes<0>*)<sym> = t536;

    // 0x141c5034a: and r8d, esi
    *(bytes<0>*)<sym> = t537;

    // 0x141c50354: mov edi, r11d
    *(bytes<0>*)<sym> = t538;

    // 0x141c50357: and edi, esi
    *(bytes<0>*)<sym> = t539;

    // 0x141c50360: and r15d, 0x4deef1b
    *(bytes<0>*)<sym> = t540;

    // 0x141c5036a: cmp r8d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x141c50371: cmp eax, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x141c50373: adc r11d, 0x66f778d
    *(bytes<0>*)<sym> = t543;

    // 0x141c5037d: sub eax, r15d
    *(bytes<0>*)<sym> = t544;

    // 0x141c50380: sub eax, r13d
    *(bytes<0>*)<sym> = t545;

    // 0x141c5038c: and edx, esi
    *(bytes<0>*)<sym> = t546;

    // 0x141c5038e: and r11d, esi
    *(bytes<0>*)<sym> = t547;

    // 0x141c5039c: and r14d, 0xa7
    *(bytes<0>*)<sym> = t548;

    // 0x141c503a5: cmp edx, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x141c503ab: add r15d, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x141c503ae: neg r15d
    *(bytes<0>*)<sym> = t551;

    // 0x141c503b3: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t552;

    // 0x141c503bd: and edx, r13d
    *(bytes<0>*)<sym> = t553;

    // 0x141c503c0: or edx, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x141c503c2: add edx, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x141c503c5: cmp r11d, edi
    *(bytes<0>*)<sym> = t556;

    // 0x141c503cc: sub esi, edx
    *(bytes<0>*)<sym> = t557;

    // 0x141c503de: add esi, 0x253
    *(bytes<0>*)<sym> = t558;

    // 0x141c5041c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6835;

    // 0x141c50434: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6866;

    // 0x141c50442: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t559;
    *(uint8_t*)0x7fff001fedce = t560;
    *(uint8_t*)0x7fff001fedcd = t561;
    *(uint8_t*)0x7fff001fedcc = t562;
    *(uint8_t*)0x7fff001fedcb = t563;
    *(uint8_t*)0x7fff001fedca = t564;
    *(uint8_t*)0x7fff001fedc9 = t565;
    *(uint64_t*)0x7fff001fedc8 = v6888;

    // 0x141c504d9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7040;

    // 0x141c504ee: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7070;

    // 0x141c50626: mov eax, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x141c50628: and eax, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x141c5062a: add eax, eax
    *(bytes<0>*)<sym> = t568;

    // 0x141c5062c: add ebx, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x141c5062e: neg eax
    *(bytes<0>*)<sym> = t570;

    // 0x141c50630: add eax, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x141c50632: add eax, 0x3ac2a
    *(bytes<0>*)<sym> = t572;

    // 0x141c50637: mov r8d, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x141c5063f: and r8d, edi
    *(bytes<0>*)<sym> = t573;

    // 0x141c50642: and ebx, edi
    *(bytes<0>*)<sym> = t574;

    // 0x141c50644: and eax, edi
    *(bytes<0>*)<sym> = t575;

    // 0x141c5064d: mov edx, r11d
    *(bytes<0>*)<sym> = t576;

    // 0x141c50650: and edx, edi
    *(bytes<0>*)<sym> = t577;

    // 0x141c5065f: and r12d, 0x1cf566
    *(bytes<0>*)<sym> = t578;

    // 0x141c50668: cmp eax, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x141c5066e: cmp ebx, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x141c50671: adc r11d, 0x2e7ab3
    *(bytes<0>*)<sym> = t581;

    // 0x141c5067b: sub r8d, r12d
    *(bytes<0>*)<sym> = t582;

    // 0x141c5067e: sub r8d, edi
    *(bytes<0>*)<sym> = t583;

    // 0x141c5068b: and ebx, r15d
    *(bytes<0>*)<sym> = t584;

    // 0x141c5068e: and r11d, r15d
    *(bytes<0>*)<sym> = t585;

    // 0x141c50698: and r15d, 0xe10db
    *(bytes<0>*)<sym> = t586;

    // 0x141c506a2: cmp ebx, r11d
    *(bytes<0>*)<sym> = t587;

    // 0x141c506ac: or ebx, edi
    *(bytes<0>*)<sym> = t588;

    // 0x141c506ae: neg ebx
    *(bytes<0>*)<sym> = t589;

    // 0x141c506b5: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = t590;

    // 0x141c506bf: and ebx, edi
    *(bytes<0>*)<sym> = t591;

    // 0x141c506c1: or ebx, r8d
    *(bytes<0>*)<sym> = t592;

    // 0x141c506c4: add ebx, r15d
    *(bytes<0>*)<sym> = t593;

    // 0x141c506c7: cmp r11d, edx
    *(bytes<0>*)<sym> = t594;

    // 0x141c506d1: adc edx, 0
    *(bytes<0>*)<sym> = t595;

    // 0x141c506d4: sub edx, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x141c506e3: add edx, 0xf086d
    *(bytes<0>*)<sym> = t597;

    // 0x141c5074c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t598;
    *(uint8_t*)0x7fff001fedd6 = t599;
    *(uint8_t*)0x7fff001fedd5 = t600;
    *(uint8_t*)0x7fff001fedd4 = t601;
    *(uint8_t*)0x7fff001fedd3 = t602;
    *(uint8_t*)0x7fff001fedd2 = t603;
    *(uint8_t*)0x7fff001fedd1 = t604;
    *(uint64_t*)0x7fff001fedd0 = v7866;

    // 0x141c5079f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7929;

    // 0x141c5093f: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t605;
    *(uint8_t*)0x7fff001fedf6 = t606;
    *(uint8_t*)0x7fff001fedf5 = t607;
    *(uint8_t*)0x7fff001fedf4 = t608;
    *(uint8_t*)0x7fff001fedf3 = t609;
    *(uint8_t*)0x7fff001fedf2 = t610;
    *(uint8_t*)0x7fff001fedf1 = t611;
    *(uint64_t*)0x7fff001fedf0 = v8313;

    // 0x141c5094a: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t605;
    *(uint8_t*)0x7fff001fee46 = t606;
    *(uint8_t*)0x7fff001fee45 = t607;
    *(uint8_t*)0x7fff001fee44 = t608;
    *(uint8_t*)0x7fff001fee43 = t609;
    *(uint8_t*)0x7fff001fee42 = t610;
    *(uint8_t*)0x7fff001fee41 = t611;
    *(uint64_t*)0x7fff001fee40 = v8313;

    // 0x141c50951: mov qword ptr [r10 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v8339;

    // 0x141c50959: mov qword ptr [r10 + 0x10], r15
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8352;

    // 0x141c50961: mov qword ptr [r10 + 0x18], r15
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8365;

    // 0x141c50965: mov qword ptr [r10 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t619;
    *(uint8_t*)0x7fff001fee8e = t620;
    *(uint8_t*)0x7fff001fee8d = t621;
    *(uint8_t*)0x7fff001fee8c = t622;
    *(uint8_t*)0x7fff001fee8b = t623;
    *(uint8_t*)0x7fff001fee8a = t624;
    *(uint8_t*)0x7fff001fee89 = t625;
    *(uint64_t*)0x7fff001fee88 = v7369;

    // 0x141c5096d: mov qword ptr [r10 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t626;
    *(uint8_t*)0x7fff001fee96 = t627;
    *(uint8_t*)0x7fff001fee95 = t628;
    *(uint8_t*)0x7fff001fee94 = t629;
    *(uint8_t*)0x7fff001fee93 = t630;
    *(uint8_t*)0x7fff001fee92 = t631;
    *(uint8_t*)0x7fff001fee91 = t632;
    *(uint64_t*)0x7fff001fee90 = v8389;

    // 0x141c50975: mov qword ptr [r10 + 0x58], rsi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8402;

    // 0x141c50979: mov qword ptr [r10 + 0x60], r8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v7955;

    // 0x141c5097d: mov qword ptr [r10 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t633;
    *(uint8_t*)0x7fff001fef3e = t634;
    *(uint8_t*)0x7fff001fef3d = t635;
    *(uint8_t*)0x7fff001fef3c = t636;
    *(uint8_t*)0x7fff001fef3b = t637;
    *(uint8_t*)0x7fff001fef3a = t638;
    *(uint8_t*)0x7fff001fef39 = t639;
    *(uint64_t*)0x7fff001fef38 = v8044;

    // 0x141c50984: mov qword ptr [r10 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t640;
    *(uint8_t*)0x7fff001fef66 = t641;
    *(uint8_t*)0x7fff001fef65 = t642;
    *(uint8_t*)0x7fff001fef64 = t643;
    *(uint8_t*)0x7fff001fef63 = t644;
    *(uint8_t*)0x7fff001fef62 = t645;
    *(uint8_t*)0x7fff001fef61 = t646;
    *(uint64_t*)0x7fff001fef60 = v8069;

    // 0x141c5098b: mov qword ptr [r10 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t647;
    *(uint8_t*)0x7fff001fef9e = t648;
    *(uint8_t*)0x7fff001fef9d = t649;
    *(uint8_t*)0x7fff001fef9c = t650;
    *(uint8_t*)0x7fff001fef9b = t651;
    *(uint8_t*)0x7fff001fef9a = t652;
    *(uint8_t*)0x7fff001fef99 = t653;
    *(uint64_t*)0x7fff001fef98 = v8197;

    // 0x141c50992: mov qword ptr [r10 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8245;

    // 0x141c50999: mov qword ptr [r10 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8264;

    // 0x141c509a8: movzx eax, al
    *(bytes<0>*)<sym> = t654;
    *(bytes<0>*)<sym> = t655;

    // 0x141c509b9: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t656;
    *(uint8_t*)0x7fff001fefb6 = t657;
    *(uint8_t*)0x7fff001fefb5 = t658;
    *(uint8_t*)0x7fff001fefb4 = t659;
    *(uint8_t*)0x7fff001fefb3 = t660;
    *(uint8_t*)0x7fff001fefb2 = t661;
    *(uint8_t*)0x7fff001fefb1 = t662;
    *(uint64_t*)0x7fff001fefb0 = v8512;

    // 0x141c50a71: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t663;
    *(uint8_t*)0x7fff001fefde = t664;
    *(uint8_t*)0x7fff001fefdd = t665;
    *(uint8_t*)0x7fff001fefdc = t666;
    *(uint8_t*)0x7fff001fefdb = t667;
    *(uint8_t*)0x7fff001fefda = t668;
    *(uint8_t*)0x7fff001fefd9 = t669;
    *(uint64_t*)0x7fff001fefd8 = v8693;

    // 0x141c50a9d: mov qword ptr [r10 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8736;

    // 0x14038f0d7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x14038f0dc;

    // 0x14038f0e4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x14038f0e8;

    // 0x1400c1122: push r14
    *(uint8_t*)0x7fff001feff7 = t670;
    *(uint8_t*)0x7fff001feff6 = t671;
    *(uint8_t*)0x7fff001feff5 = t672;
    *(uint8_t*)0x7fff001feff4 = t673;
    *(uint8_t*)0x7fff001feff3 = t674;
    *(uint8_t*)0x7fff001feff2 = t675;
    *(uint8_t*)0x7fff001feff1 = t676;
    *(uint64_t*)0x7fff001feff0 = v8964;

    // 0x1400c1124: push rsi
    *(uint8_t*)0x7fff001fefef = t677;
    *(uint8_t*)0x7fff001fefee = t678;
    *(uint8_t*)0x7fff001fefed = t679;
    *(uint8_t*)0x7fff001fefec = t680;
    *(uint8_t*)0x7fff001fefeb = t681;
    *(uint8_t*)0x7fff001fefea = t682;
    *(uint8_t*)0x7fff001fefe9 = t683;
    *(uint64_t*)0x7fff001fefe8 = v8972;

    // 0x1400c1125: push rdi
    *(uint8_t*)0x7fff001fefe7 = t684;
    *(uint8_t*)0x7fff001fefe6 = t685;
    *(uint8_t*)0x7fff001fefe5 = t686;
    *(uint8_t*)0x7fff001fefe4 = t687;
    *(uint8_t*)0x7fff001fefe3 = t688;
    *(uint8_t*)0x7fff001fefe2 = t689;
    *(uint8_t*)0x7fff001fefe1 = t690;
    *(uint64_t*)0x7fff001fefe0 = v9004;

    // 0x1400c1126: push rbx
    *(uint8_t*)0x7fff001fefdf = t691;
    *(uint8_t*)0x7fff001fefde = t692;
    *(uint8_t*)0x7fff001fefdd = t693;
    *(uint8_t*)0x7fff001fefdc = t694;
    *(uint8_t*)0x7fff001fefdb = t695;
    *(uint8_t*)0x7fff001fefda = t696;
    *(uint8_t*)0x7fff001fefd9 = t697;
    *(uint64_t*)0x7fff001fefd8 = v9002;

    // 0x1400c11dc: call r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0xc;
    *(uint8_t*)0x7fff001fef69 = 0x11;
    *(uint64_t*)0x7fff001fef68 = 0x1400c11df;

    // 0x8b485b8f2398bb7: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t698;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t698;

    // 0x8b485b8f2398bb9: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t699;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t699;

    // 0x8b485b8f2398bbb: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t700;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t700;

    // 0x8b485b8f2398bbd: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t701;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t701;

    // 0x8b485b8f2398bbf: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t702;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t702;

    // 0x8b485b8f2398bc1: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t703;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t703;

    // 0x8b485b8f2398bc3: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t704;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t704;

    // 0x8b485b8f2398bc5: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t705;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t705;

    // 0x8b485b8f2398bc7: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t706;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t706;

    // 0x8b485b8f2398bc9: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t707;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t707;

    // 0x8b485b8f2398bcb: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t708;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t708;

    // 0x8b485b8f2398bcd: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t709;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t709;

    // 0x8b485b8f2398bcf: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t710;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t710;

    // 0x8b485b8f2398bd1: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t711;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t711;

    // 0x8b485b8f2398bd3: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t712;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t712;

    // 0x8b485b8f2398bd5: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t713;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t713;

    // 0x8b485b8f2398bd7: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t714;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t714;

    // 0x8b485b8f2398bd9: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t715;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t715;

    // 0x8b485b8f2398bdb: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t716;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t716;

    // 0x8b485b8f2398bdd: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t717;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t717;

    // 0x8b485b8f2398bdf: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t718;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t718;

    // 0x8b485b8f2398be1: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t719;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t719;

    // 0x8b485b8f2398be3: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t720;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t720;

    // 0x8b485b8f2398be5: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t721;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t721;

    // 0x8b485b8f2398be7: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t722;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t722;

    // 0x8b485b8f2398be9: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t723;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t723;

    // 0x8b485b8f2398beb: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t724;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t724;

    // 0x8b485b8f2398bed: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t725;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t725;

    // 0x8b485b8f2398bef: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t726;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t726;

    // 0x8b485b8f2398bf1: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t727;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t727;

    // 0x8b485b8f2398bf3: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t728;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t728;

    // 0x8b485b8f2398bf5: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t729;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t729;

    // 0x8b485b8f2398bf7: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t730;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t730;

    // 0x8b485b8f2398bf9: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t731;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t731;

    // 0x8b485b8f2398bfb: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t732;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t732;

    // 0x8b485b8f2398bfd: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t733;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t733;

    // 0x8b485b8f2398bff: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t734;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t734;

    // 0x8b485b8f2398c01: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t735;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t735;

    // 0x8b485b8f2398c03: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t736;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t736;

    // 0x8b485b8f2398c05: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t737;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t737;

    // 0x8b485b8f2398c07: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t738;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t738;

    // 0x8b485b8f2398c09: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t739;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t739;

    // 0x8b485b8f2398c0b: add byte ptr [rax], al
    *(uint8_t*)0xa1481cd7f39a8ae4 = t740;
    *(uint8_t*)0xa1481cd7f39a8ae4 = t740;
```
