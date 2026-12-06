# Devirtualized pseudocode — chain bdll_1803fb7c9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fb7c9` |
| seed | `0x99dd8facf4457dc` |
| insns_emulated | `4000` |
| expected_insns | `734` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x415f93bcff929695` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1503 |
| raw mem_writes | 6652 |
| stmts after lifting | 3625 |
| constant-only writes before fold | 1988 |
| constant-only writes after fold  | 1988 |
| byte-stores coalesced | 191 |
| stmts killed by DCE | 1474 |
| CSE duplicate RHS avoided | 117 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.10 |

## Final register state (meta.final_regs)

```
   rax = 0x415f93bcff928493
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x415f93bcff929697
```

## CSE common sub-expressions

```
    t1 = (v3770 ^ v3768)
    t2 = (v3774 * v3768)
    t3 = (v3785 >> 0x3c)
    t4 = (v3794 >> 0x20)
    t5 = (v3796 >> (zext<64>(extract<7:0>(v3787)) & 0x3f))
    t6 = (v3803 ^ v3781)
    t7 = (v3810 * v3768)
    t8 = (v3823 ^ v3821)
    t9 = (v3825 * v3821)
   t10 = (v3836 >> 0x3c)
   t11 = (v3845 >> 0x20)
   t12 = (v3847 >> (zext<64>(extract<7:0>(v3838)) & 0x3f))
   t13 = (v3854 ^ v3832)
   t14 = (v3861 * v3821)
   t15 = (v3868 ^ v3817)
   t16 = (v3881 ^ v3879)
   t17 = (v3883 * v3879)
   t18 = (v3894 >> 0x3c)
   t19 = (v3903 >> 0x20)
   t20 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t21 = (v3919 ^ v3872)
   t22 = (v3912 ^ v3890)
   t23 = (v3928 * v3879)
   t24 = (v3935 ^ v3817)
   t25 = (v3946 ^ v3939)
   t26 = (v3948 | v3921)
   t27 = (v3964 ^ v3962)
   t28 = (v3977 * v3962)
   t29 = (v3988 >> 0x3c)
   t30 = (v3997 >> 0x20)
   t31 = (v3999 >> (zext<64>(extract<7:0>(v3990)) & 0x3f))
   t32 = (v4006 ^ v3984)
   t33 = (v4013 * v3962)
   t34 = (v4020 ^ v3817)
   t35 = (v4031 ^ v4024)
   t36 = (v4033 | v3955)
   t37 = concat(0x0, ((v4088 == 1) ? 0x1 : 0x0))
   t38 = (v4096 ^ v4094)
   t39 = (v4098 * v4094)
   t40 = (v4109 >> 0x3c)
   t41 = (v4118 >> 0x20)
   t42 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
   t43 = (v4127 ^ v4105)
   t44 = (v4152 * v4094)
   t45 = (v4159 ^ v3817)
   t46 = (v4199 + v4191)
   t47 = concat(extract<63:8>(v3817), 0x0)
   t48 = (v4724 ^ v4722)
   t49 = (v4726 * v4722)
   t50 = (v4737 >> 0x3c)
   t51 = (v4746 >> 0x20)
   t52 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t53 = (v4764 ^ v4762)
   t54 = (v4766 * v4762)
   t55 = (v4777 >> 0x3c)
   t56 = (v4786 >> 0x20)
   t57 = (v4788 >> (zext<64>(extract<7:0>(v4779)) & 0x3f))
   t58 = (v4755 ^ v4733)
   t59 = (v4802 * v4722)
   t60 = (v4795 ^ v4773)
   t61 = (v4813 * v4762)
   t62 = (v4820 ^ v4809)
   t63 = (v4831 ^ v4824)
   t64 = (v4842 ^ v4840)
   t65 = (v4844 * v4840)
   t66 = (v4855 >> 0x3c)
   t67 = (v4864 >> 0x20)
   t68 = (v4866 >> (zext<64>(extract<7:0>(v4857)) & 0x3f))
   t69 = (v4873 ^ v4851)
   t70 = (v4880 * v4840)
   t71 = (v4887 ^ v4809)
   t72 = (v4898 ^ v4891)
   t73 = (v4900 | v4833)
   t74 = (v4720 ^ v4914)
   t75 = (v4916 * v4914)
   t76 = (v4927 >> 0x3c)
   t77 = (v4936 >> 0x20)
   t78 = (v4938 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
   t79 = (v4945 ^ v4923)
   t80 = (v4952 * v4914)
   t81 = (v4959 ^ v4809)
   t82 = (v4970 ^ v4963)
   t83 = (v4972 | v4907)
   t84 = concat(0x0, ((v5021 == 0) ? 0x1 : 0x0))
   t85 = (v5316 + v4163)
   t86 = (v5676 - v5722)
   t87 = (v5762 * v5764)
   t88 = (v5764 - v5770)
   t89 = (v5766 - v5784)
   t90 = -(v5784)
   t91 = (v5890 - v5892)
   t92 = (v5910 - v5917)
   t93 = (v5933 + v5925)
   t94 = -(v5917)
   t95 = -(v6034)
   t96 = -(v6069)
   t97 = (v6587 * v6585)
   t98 = (v6593 >> 0x20)
   t99 = (v6602 >> 0x3c)
  t100 = (v6595 >> (zext<64>(extract<7:0>(v6604)) & 0x3f))
  t101 = (v6611 ^ v6589)
  t102 = (v6618 * v6585)
  t103 = (v6625 ^ v6485)
  t104 = (v6636 * v6629)
  t105 = (v6642 ^ v6638)
  t106 = (v6651 * v6629)
  t107 = (v6657 ^ v6653)
  t108 = (v6666 * v6629)
  t109 = (v6672 ^ v6668)
  t110 = (v6681 * v6629)
  t111 = (v6687 ^ v6683)
  t112 = (v6706 * v6583)
  t113 = extract<127:64>((zext<?>(v6706) * zext<?>(v6583)))
  t114 = extract<63:0>(bvudiv(concat(v6709, v6708), zext<?>(v6674)))
  t115 = extract<63:0>(bvurem(concat(v6709, v6708), zext<?>(v6674)))
  t116 = (v6726 * v6583)
  t117 = extract<127:64>((zext<?>(v6726) * zext<?>(v6583)))
  t118 = (v6745 >> (zext<64>(extract<7:0>(v6644)) & 0x3f))
  t119 = extract<63:0>(bvudiv(concat(v6754, v6728), zext<?>(v6674)))
  t120 = extract<63:0>(bvurem(concat(v6754, v6728), zext<?>(v6674)))
  t121 = zext<?>(v6829)
  t122 = (v8420 ^ v8418)
  t123 = (v8422 * v8418)
  t124 = (v8433 >> 0x3c)
  t125 = (v8442 >> 0x20)
  t126 = (v8444 >> (zext<64>(extract<7:0>(v8435)) & 0x3f))
  t127 = (v8460 ^ v8458)
  t128 = (v8462 * v8458)
  t129 = (v8473 >> 0x3c)
  t130 = (v8482 >> 0x20)
  t131 = (v8484 >> (zext<64>(extract<7:0>(v8475)) & 0x3f))
  t132 = (v8451 ^ v8429)
  t133 = (v8498 * v8418)
  t134 = (v8491 ^ v8469)
  t135 = (v8509 * v8458)
  t136 = (v8505 ^ v8516)
  t137 = (v8527 ^ v8520)
  t138 = (v8538 ^ v8536)
  t139 = (v8540 * v8536)
  t140 = (v8551 >> 0x3c)
  t141 = (v8560 >> 0x20)
  t142 = (v8562 >> (zext<64>(extract<7:0>(v8553)) & 0x3f))
  t143 = (v8569 ^ v8547)
  t144 = (v8576 * v8536)
  t145 = (v8583 ^ v8516)
  t146 = (v8594 ^ v8587)
  t147 = (v8596 | v8529)
  t148 = concat(extract<63:8>(v8469), ((v8642 == 1) ? 0x1 : 0x0))
  t149 = (v8659 ^ v8657)
  t150 = (v8672 * v8657)
  t151 = (v8683 >> 0x3c)
  t152 = (v8692 >> 0x20)
  t153 = (v8694 >> (zext<64>(extract<7:0>(v8685)) & 0x3f))
  t154 = (v8701 ^ v8679)
  t155 = (v8708 * v8657)
  t156 = concat(0x0, (0x1 & ((v8642 == 1) ? 0x1 : 0x0)))
  t157 = (v8715 ^ v8516)
  t158 = (v8733 ^ v8726)
  t159 = concat(0x0, ((v8747 == 1) ? 0x1 : 0x0))
  t160 = (v8766 ^ v8764)
  t161 = (v8768 * v8764)
  t162 = (v8779 >> 0x3c)
  t163 = (v8788 >> 0x20)
  t164 = (v8790 >> (zext<64>(extract<7:0>(v8781)) & 0x3f))
  t165 = zext<?>(v8805)
  t166 = zext<?>(v8808)
  t167 = (v8797 ^ v8775)
  t168 = (v8827 * v8764)
  t169 = (v8834 ^ v8516)
  t170 = (v8864 - v8856)
  t171 = (v8874 + v8866)
  t172 = (v8876 * v8809)
  t173 = (v8884 + v8856)
  t174 = (v9105 - v8888)
  t175 = (v9282 - v8888)
  t176 = (v9289 - v9115)
  t177 = (v9305 + v9297)
  t178 = (v9615 + v8888)
  t179 = (v9625 - v9617)
  t180 = (v9715 - v8888)
  t181 = (v9722 - v9115)
  t182 = (v9738 - v9635)
  t183 = (v9754 + v9746)
  t184 = (v9617 + v8180)
  t185 = (v9764 + v9635)
  t186 = (v9780 + v9772)
  t187 = (v9853 - v9846)
  t188 = (v9912 + v9846)
  t189 = (v9926 - v9924)
  t190 = (v9936 | v8605)
  t191 = (v9928 * v9938)
  t192 = (v9924 + v9945)
  t193 = (v9957 - v9949)
  t194 = (v9945 + v9971)
  t195 = -(v9975)
  t196 = zext<?>(v9999)
  t197 = (v10000 - v9967)
  t198 = (v10004 - v9971)
  t199 = (v9971 + v9967)
  t200 = (v10040 - v10028)
  t201 = (v10048 + v10028)
  t202 = (v10088 & v9842)
  t203 = (v10090 + v10090)
  t204 = (v10086 + v9842)
  t205 = (v10105 - v10097)
  t206 = (v10002 >> 0x22)
  t207 = (v10128 >> 0x22)
  t208 = zext<?>(v10137)
  t209 = (v10117 & v10145)
  t210 = (v10107 & v10145)
  t211 = (v10161 >> 0x23)
  t212 = (v10119 >> 0x23)
  t213 = zext<?>(v10185)
  t214 = (v10109 & v10145)
  t215 = zext<?>(v10209)
  t216 = (v10210 << 0x23)
  t217 = (v10218 | v10194)
  t218 = (v10232 - v10234)
  t219 = (v10236 * v9938)
  t220 = (v8368 - v10234)
  t221 = (v10248 - v10244)
  t222 = (v10266 + v10244)
  t223 = (v10234 + v10270)
  t224 = -(v10270)
  t225 = (v10307 + v10278)
  t226 = (v10319 - v10321)
  t227 = (v9938 * v10323)
  t228 = (v10321 + v10331)
  t229 = (v10337 - v10331)
  t230 = (v10323 - v10331)
  t231 = (v10345 + v10369)
  t232 = (v10361 - v10369)
  t233 = (v10389 + v10373)
  t234 = (v10086 - v10225)
  t235 = concat(extract<63:8>(v10369), 0x0)
  t236 = (v10418 | v8637)
  t237 = concat(0x7fff001fee, ((v10425 == 0) ? 0x1 : 0x0))
  t238 = concat(0x7fff001fee, (((v10425 == 0) ? 0x1 : 0x0) & 0xca))
  t239 = zext<?>(v10512)
  t240 = (v10504 | v10513)
  t241 = (v10529 * v10522)
  t242 = (v10531 + v10225)
  t243 = (v10556 >> 0x8)
  t244 = (v10565 & v10558)
  t245 = zext<?>(v10574)
  t246 = zext<?>(v10582)
  t247 = zext<?>(v10585)
  t248 = zext<?>(v10593)
  t249 = (v10594 | v10575)
  t250 = (v10567 | v10601)
  t251 = (v10601 << 0x28)
  t252 = zext<?>(v10623)
  t253 = (v10624 << 0x20)
  t254 = (v10626 | v10615)
  t255 = (v10651 & v10661)
  t256 = (v10608 >> 0x1)
  t257 = zext<?>(v10693)
  t258 = zext<?>(v10711)
  t259 = (v10653 & v10661)
  t260 = (v10743 << 0x29)
  t261 = (v10745 | v10720)
  t262 = (v10761 & v10759)
  t263 = (v10752 >> 0x1f)
  t264 = (v10770 & v10759)
  t265 = (v10777 * 0x68552011)
  t266 = (v10788 << 0x1f)
  t267 = (v10763 * 0x68552011)
  t268 = (v10790 + v10797)
  t269 = (v10763 * 0xe97c00c)
  t270 = (v10813 << 0x1f)
  t271 = (v10815 + v10801)
  t272 = (v10830 & v10822)
  t273 = (v10832 + v10832)
  t274 = (v10847 + v10822)
  t275 = (v10849 - v10839)
  t276 = zext<?>(v10867)
  t277 = zext<?>(v10870)
  t278 = zext<?>(v10878)
  t279 = zext<?>(v10887)
  t280 = zext<?>(v10895)
  t281 = zext<?>(v10903)
  t282 = zext<?>(v10908)
  t283 = zext<?>(v10917)
  t284 = zext<?>(v10922)
  t285 = (v10784 >> 0x1f)
  t286 = zext<?>(v10938)
  t287 = (v10809 >> 0x1f)
  t288 = zext<?>(v10954)
  t289 = (v10801 & v10963)
  t290 = (v10963 & v10822)
  t291 = (v10822 & v10661)
  t292 = (v10857 & v10661)
  t293 = (v10993 >> 0x29)
  t294 = concat(0x0, (((~(v11011) & ~(v11015)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v11027)
  t296 = (v10972 >> 0x28)
  t297 = zext<?>(v11045)
  t298 = zext<?>(v11053)
  t299 = zext<?>(v11061)
  t300 = zext<?>(v11069)
  t301 = zext<?>(v11085)
  t302 = (v10859 & v10661)
  t303 = zext<?>(v11109)
  t304 = zext<?>(v11133)
  t305 = (v11134 << 0x29)
  t306 = (v11142 | v11094)
  t307 = (v11176 - v11149)
  t308 = zext<?>(v11209)
  t309 = (v11212 - v11210)
  t310 = (v11214 * v10522)
  t311 = (v11222 + v11210)
  t312 = (v11247 + v8838)
  t313 = (v11298 * v8809)
  t314 = (v11292 - v11306)
  t315 = (v11318 + v11310)
  t316 = (v11310 - v11328)
  t317 = (v11340 + v11332)
  t318 = (v11364 + v11362)
  t319 = (v11378 + v11306)
  t320 = (v11386 + v11328)
  t321 = (v11402 + v11374)
  t322 = (v11418 + v11410)
  t323 = (v11420 + v9794)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2050)
  t332 = extract<55:48>(v2050)
  t333 = extract<47:40>(v2050)
  t334 = extract<39:32>(v2050)
  t335 = extract<31:24>(v2050)
  t336 = extract<23:16>(v2050)
  t337 = extract<15:8>(v2050)
  t338 = extract<63:56>(v2056)
  t339 = extract<55:48>(v2056)
  t340 = extract<47:40>(v2056)
  t341 = extract<39:32>(v2056)
  t342 = extract<31:24>(v2056)
  t343 = extract<23:16>(v2056)
  t344 = extract<15:8>(v2056)
  t345 = extract<63:56>(v2048)
  t346 = extract<55:48>(v2048)
  t347 = extract<47:40>(v2048)
  t348 = extract<39:32>(v2048)
  t349 = extract<31:24>(v2048)
  t350 = extract<23:16>(v2048)
  t351 = extract<15:8>(v2048)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<63:56>(v2055)
  t360 = extract<55:48>(v2055)
  t361 = extract<47:40>(v2055)
  t362 = extract<39:32>(v2055)
  t363 = extract<31:24>(v2055)
  t364 = extract<23:16>(v2055)
  t365 = extract<15:8>(v2055)
  t366 = extract<63:56>(v2054)
  t367 = extract<55:48>(v2054)
  t368 = extract<47:40>(v2054)
  t369 = extract<39:32>(v2054)
  t370 = extract<31:24>(v2054)
  t371 = extract<23:16>(v2054)
  t372 = extract<15:8>(v2054)
  t373 = extract<63:56>(v2051)
  t374 = extract<55:48>(v2051)
  t375 = extract<47:40>(v2051)
  t376 = extract<39:32>(v2051)
  t377 = extract<31:24>(v2051)
  t378 = extract<23:16>(v2051)
  t379 = extract<15:8>(v2051)
  t380 = extract<63:56>(v2247)
  t381 = extract<55:48>(v2247)
  t382 = extract<47:40>(v2247)
  t383 = extract<39:32>(v2247)
  t384 = extract<31:24>(v2247)
  t385 = extract<23:16>(v2247)
  t386 = extract<15:8>(v2247)
  t387 = extract<63:56>(v2058)
  t388 = extract<55:48>(v2058)
  t389 = extract<47:40>(v2058)
  t390 = extract<39:32>(v2058)
  t391 = extract<31:24>(v2058)
  t392 = extract<23:16>(v2058)
  t393 = extract<15:8>(v2058)
  t394 = extract<63:56>(v2053)
  t395 = extract<55:48>(v2053)
  t396 = extract<47:40>(v2053)
  t397 = extract<39:32>(v2053)
  t398 = extract<31:24>(v2053)
  t399 = extract<23:16>(v2053)
  t400 = extract<15:8>(v2053)
  t401 = extract<63:56>(v2057)
  t402 = extract<55:48>(v2057)
  t403 = extract<47:40>(v2057)
  t404 = extract<39:32>(v2057)
  t405 = extract<31:24>(v2057)
  t406 = extract<23:16>(v2057)
  t407 = extract<15:8>(v2057)
  t408 = extract<63:56>(v3772)
  t409 = extract<55:48>(v3772)
  t410 = extract<47:40>(v3772)
  t411 = extract<39:32>(v3772)
  t412 = extract<31:24>(v3772)
  t413 = extract<23:16>(v3772)
  t414 = extract<15:8>(v3772)
  t415 = extract<63:56>(v4163)
  t416 = extract<55:48>(v4163)
  t417 = extract<47:40>(v4163)
  t418 = extract<39:32>(v4163)
  t419 = extract<31:24>(v4163)
  t420 = extract<23:16>(v4163)
  t421 = extract<15:8>(v4163)
  t422 = extract<63:56>(v5029)
  t423 = extract<55:48>(v5029)
  t424 = extract<47:40>(v5029)
  t425 = extract<39:32>(v5029)
  t426 = extract<31:24>(v5029)
  t427 = extract<23:16>(v5029)
  t428 = extract<15:8>(v5029)
  t429 = extract<63:56>(v5042)
  t430 = extract<55:48>(v5042)
  t431 = extract<47:40>(v5042)
  t432 = extract<39:32>(v5042)
  t433 = extract<31:24>(v5042)
  t434 = extract<23:16>(v5042)
  t435 = extract<15:8>(v5042)
  t436 = extract<63:56>(v5055)
  t437 = extract<55:48>(v5055)
  t438 = extract<47:40>(v5055)
  t439 = extract<39:32>(v5055)
  t440 = extract<31:24>(v5055)
  t441 = extract<23:16>(v5055)
  t442 = extract<15:8>(v5055)
  t443 = extract<63:56>(v5068)
  t444 = extract<55:48>(v5068)
  t445 = extract<47:40>(v5068)
  t446 = extract<39:32>(v5068)
  t447 = extract<31:24>(v5068)
  t448 = extract<23:16>(v5068)
  t449 = extract<15:8>(v5068)
  t450 = extract<63:56>(v5081)
  t451 = extract<55:48>(v5081)
  t452 = extract<47:40>(v5081)
  t453 = extract<39:32>(v5081)
  t454 = extract<31:24>(v5081)
  t455 = extract<23:16>(v5081)
  t456 = extract<15:8>(v5081)
  t457 = extract<63:56>(v5736)
  t458 = extract<55:48>(v5736)
  t459 = extract<47:40>(v5736)
  t460 = extract<39:32>(v5736)
  t461 = extract<31:24>(v5736)
  t462 = extract<23:16>(v5736)
  t463 = extract<15:8>(v5736)
  t464 = extract<63:56>(v5871)
  t465 = extract<55:48>(v5871)
  t466 = extract<47:40>(v5871)
  t467 = extract<39:32>(v5871)
  t468 = extract<31:24>(v5871)
  t469 = extract<23:16>(v5871)
  t470 = extract<15:8>(v5871)
  t471 = extract<63:56>(v6015)
  t472 = extract<55:48>(v6015)
  t473 = extract<47:40>(v6015)
  t474 = extract<39:32>(v6015)
  t475 = extract<31:24>(v6015)
  t476 = extract<23:16>(v6015)
  t477 = extract<15:8>(v6015)
  t478 = extract<63:56>(v6050)
  t479 = extract<55:48>(v6050)
  t480 = extract<47:40>(v6050)
  t481 = extract<39:32>(v6050)
  t482 = extract<31:24>(v6050)
  t483 = extract<23:16>(v6050)
  t484 = extract<15:8>(v6050)
  t485 = extract<63:56>(v6083)
  t486 = extract<55:48>(v6083)
  t487 = extract<47:40>(v6083)
  t488 = extract<39:32>(v6083)
  t489 = extract<31:24>(v6083)
  t490 = extract<23:16>(v6083)
  t491 = extract<15:8>(v6083)
  t492 = extract<63:56>(v6511)
  t493 = extract<55:48>(v6511)
  t494 = extract<47:40>(v6511)
  t495 = extract<39:32>(v6511)
  t496 = extract<31:24>(v6511)
  t497 = extract<23:16>(v6511)
  t498 = extract<15:8>(v6511)
  t499 = extract<63:56>(v6503)
  t500 = extract<55:48>(v6503)
  t501 = extract<47:40>(v6503)
  t502 = extract<39:32>(v6503)
  t503 = extract<31:24>(v6503)
  t504 = extract<23:16>(v6503)
  t505 = extract<15:8>(v6503)
  t506 = (v6659 & v6644)
  t507 = (v6659 - v6689)
  t508 = extract<63:56>(bvurem(concat(v6709, v6708), zext<?>(v6674)))
  t509 = extract<55:48>(bvurem(concat(v6709, v6708), zext<?>(v6674)))
  t510 = extract<47:40>(bvurem(concat(v6709, v6708), zext<?>(v6674)))
  t511 = extract<39:32>(bvurem(concat(v6709, v6708), zext<?>(v6674)))
  t512 = extract<31:24>(bvurem(concat(v6709, v6708), zext<?>(v6674)))
  t513 = extract<23:16>(bvurem(concat(v6709, v6708), zext<?>(v6674)))
  t514 = extract<15:8>(bvurem(concat(v6709, v6708), zext<?>(v6674)))
  t515 = extract<63:56>(zext<?>(v6829))
  t516 = extract<55:48>(zext<?>(v6829))
  t517 = extract<47:40>(zext<?>(v6829))
  t518 = extract<39:32>(zext<?>(v6829))
  t519 = extract<31:24>(zext<?>(v6829))
  t520 = extract<23:16>(zext<?>(v6829))
  t521 = extract<15:8>(v6829)
  t522 = extract<63:56>(v6841)
  t523 = extract<55:48>(v6841)
  t524 = extract<47:40>(v6841)
  t525 = extract<39:32>(v6841)
  t526 = extract<31:24>(v6841)
  t527 = extract<23:16>(v6841)
  t528 = extract<63:56>(bvurem(concat(v6754, v6728), zext<?>(v6674)))
  t529 = extract<55:48>(bvurem(concat(v6754, v6728), zext<?>(v6674)))
  t530 = extract<47:40>(bvurem(concat(v6754, v6728), zext<?>(v6674)))
  t531 = extract<39:32>(bvurem(concat(v6754, v6728), zext<?>(v6674)))
  t532 = extract<31:24>(bvurem(concat(v6754, v6728), zext<?>(v6674)))
  t533 = extract<23:16>(bvurem(concat(v6754, v6728), zext<?>(v6674)))
  t534 = extract<15:8>(bvurem(concat(v6754, v6728), zext<?>(v6674)))
  t535 = extract<63:56>(v6780)
  t536 = extract<55:48>(v6780)
  t537 = extract<47:40>(v6780)
  t538 = extract<39:32>(v6780)
  t539 = extract<31:24>(v6780)
  t540 = extract<23:16>(v6780)
  t541 = extract<15:8>(v6780)
  t542 = extract<63:56>(v6644)
  t543 = extract<55:48>(v6644)
  t544 = extract<47:40>(v6644)
  t545 = extract<39:32>(v6644)
  t546 = extract<31:24>(v6644)
  t547 = extract<23:16>(v6644)
  t548 = extract<15:8>(v6644)
  t549 = extract<63:56>(v6674)
  t550 = extract<55:48>(v6674)
  t551 = extract<47:40>(v6674)
  t552 = extract<39:32>(v6674)
  t553 = extract<31:24>(v6674)
  t554 = extract<23:16>(v6674)
  t555 = extract<15:8>(v6674)
  t556 = extract<63:56>(v6491)
  t557 = extract<55:48>(v6491)
  t558 = extract<47:40>(v6491)
  t559 = extract<39:32>(v6491)
  t560 = extract<31:24>(v6491)
  t561 = extract<23:16>(v6491)
  t562 = extract<15:8>(v6491)
  t563 = extract<63:56>(v6495)
  t564 = extract<55:48>(v6495)
  t565 = extract<47:40>(v6495)
  t566 = extract<39:32>(v6495)
  t567 = extract<31:24>(v6495)
  t568 = extract<23:16>(v6495)
  t569 = extract<15:8>(v6495)
  t570 = extract<63:56>(v6979)
  t571 = extract<55:48>(v6979)
  t572 = extract<47:40>(v6979)
  t573 = extract<39:32>(v6979)
  t574 = extract<31:24>(v6979)
  t575 = extract<23:16>(v6979)
  t576 = extract<15:8>(v6979)
  t577 = extract<63:56>(v6786)
  t578 = extract<55:48>(v6786)
  t579 = extract<47:40>(v6786)
  t580 = extract<39:32>(v6786)
  t581 = extract<31:24>(v6786)
  t582 = extract<23:16>(v6786)
  t583 = extract<15:8>(v6786)
  t584 = extract<63:56>(v6515)
  t585 = extract<55:48>(v6515)
  t586 = extract<47:40>(v6515)
  t587 = extract<39:32>(v6515)
  t588 = extract<31:24>(v6515)
  t589 = extract<23:16>(v6515)
  t590 = extract<15:8>(v6515)
  t591 = extract<63:56>(v6525)
  t592 = extract<55:48>(v6525)
  t593 = extract<47:40>(v6525)
  t594 = extract<39:32>(v6525)
  t595 = extract<31:24>(v6525)
  t596 = extract<23:16>(v6525)
  t597 = extract<15:8>(v6525)
  t598 = extract<63:56>(v6775)
  t599 = extract<55:48>(v6775)
  t600 = extract<47:40>(v6775)
  t601 = extract<39:32>(v6775)
  t602 = extract<31:24>(v6775)
  t603 = extract<23:16>(v6775)
  t604 = extract<15:8>(v6775)
  t605 = extract<63:56>(v8219)
  t606 = extract<55:48>(v8219)
  t607 = extract<47:40>(v8219)
  t608 = extract<39:32>(v8219)
  t609 = extract<31:24>(v8219)
  t610 = extract<23:16>(v8219)
  t611 = extract<15:8>(v8219)
  t612 = extract<63:56>(v8245)
  t613 = extract<55:48>(v8245)
  t614 = extract<47:40>(v8245)
  t615 = extract<39:32>(v8245)
  t616 = extract<31:24>(v8245)
  t617 = extract<23:16>(v8245)
  t618 = extract<15:8>(v8245)
  t619 = extract<63:56>(v8269)
  t620 = extract<55:48>(v8269)
  t621 = extract<47:40>(v8269)
  t622 = extract<39:32>(v8269)
  t623 = extract<31:24>(v8269)
  t624 = extract<23:16>(v8269)
  t625 = extract<15:8>(v8269)
  t626 = extract<63:56>(v8284)
  t627 = extract<55:48>(v8284)
  t628 = extract<47:40>(v8284)
  t629 = extract<39:32>(v8284)
  t630 = extract<31:24>(v8284)
  t631 = extract<23:16>(v8284)
  t632 = extract<15:8>(v8284)
  t633 = extract<63:56>(v8310)
  t634 = extract<55:48>(v8310)
  t635 = extract<47:40>(v8310)
  t636 = extract<39:32>(v8310)
  t637 = extract<31:24>(v8310)
  t638 = extract<23:16>(v8310)
  t639 = extract<15:8>(v8310)
  t640 = extract<63:56>(v8637)
  t641 = extract<55:48>(v8637)
  t642 = extract<47:40>(v8637)
  t643 = extract<39:32>(v8637)
  t644 = extract<31:24>(v8637)
  t645 = extract<23:16>(v8637)
  t646 = extract<15:8>(v8637)
  t647 = extract<63:56>(v8282)
  t648 = extract<55:48>(v8282)
  t649 = extract<47:40>(v8282)
  t650 = extract<39:32>(v8282)
  t651 = extract<31:24>(v8282)
  t652 = extract<23:16>(v8282)
  t653 = extract<15:8>(v8282)
  t654 = extract<63:56>(v8742)
  t655 = extract<55:48>(v8742)
  t656 = extract<47:40>(v8742)
  t657 = extract<39:32>(v8742)
  t658 = extract<31:24>(v8742)
  t659 = extract<23:16>(v8742)
  t660 = extract<15:8>(v8742)
  t661 = (0x1 & ((v8642 == 1) ? 0x1 : 0x0))
  t662 = zext<?>(v8804)
  t663 = (extract<31:0>(v8762) & v8805)
  t664 = extract<63:56>(v8809)
  t665 = extract<55:48>(v8809)
  t666 = extract<47:40>(v8809)
  t667 = extract<39:32>(v8809)
  t668 = extract<31:24>(v8808)
  t669 = extract<23:16>(v8808)
  t670 = extract<15:8>(v8808)
  t671 = extract<63:56>(v8838)
  t672 = extract<55:48>(v8838)
  t673 = extract<47:40>(v8838)
  t674 = extract<39:32>(v8838)
  t675 = extract<31:24>(v8838)
  t676 = extract<23:16>(v8838)
  t677 = extract<15:8>(v8838)
  t678 = extract<63:56>(v9794)
  t679 = extract<55:48>(v9794)
  t680 = extract<47:40>(v9794)
  t681 = extract<39:32>(v9794)
  t682 = extract<31:24>(v9794)
  t683 = extract<23:16>(v9794)
  t684 = extract<15:8>(v9794)
  t685 = extract<31:0>(v9842)
  t686 = (extract<31:0>(v10130) & extract<31:0>(v10121))
  t687 = (v10154 - v10147)
  t688 = ((extract<31:0>(v10170) + extract<31:0>(v10163)) + zext<?>(v10179))
  t689 = (v10154 - v10194)
  t690 = (v10185 - (v10137 + zext<?>(v10203)))
  t691 = extract<63:56>(v10429)
  t692 = extract<55:48>(v10429)
  t693 = extract<47:40>(v10429)
  t694 = extract<39:32>(v10429)
  t695 = extract<31:24>(v10429)
  t696 = extract<23:16>(v10429)
  t697 = extract<15:8>(v10429)
  t698 = extract<63:56>(v9916)
  t699 = extract<55:48>(v9916)
  t700 = extract<47:40>(v9916)
  t701 = extract<39:32>(v9916)
  t702 = extract<31:24>(v9916)
  t703 = extract<23:16>(v9916)
  t704 = extract<15:8>(v9916)
  t705 = extract<63:56>(v10084)
  t706 = extract<55:48>(v10084)
  t707 = extract<47:40>(v10084)
  t708 = extract<39:32>(v10084)
  t709 = extract<31:24>(v10084)
  t710 = extract<23:16>(v10084)
  t711 = extract<15:8>(v10084)
  t712 = extract<63:56>(v10311)
  t713 = extract<55:48>(v10311)
  t714 = extract<47:40>(v10311)
  t715 = extract<39:32>(v10311)
  t716 = extract<31:24>(v10311)
  t717 = extract<23:16>(v10311)
  t718 = extract<15:8>(v10311)
  t719 = extract<63:56>(v10393)
  t720 = extract<55:48>(v10393)
  t721 = extract<47:40>(v10393)
  t722 = extract<39:32>(v10393)
  t723 = extract<31:24>(v10393)
  t724 = extract<23:16>(v10393)
  t725 = extract<15:8>(v10393)
  t726 = (((v10425 == 0) ? 0x1 : 0x0) & 0xca)
  t727 = zext<?>(v10511)
  t728 = extract<63:56>(v10535)
  t729 = extract<55:48>(v10535)
  t730 = extract<47:40>(v10535)
  t731 = extract<39:32>(v10535)
  t732 = extract<31:24>(v10535)
  t733 = extract<23:16>(v10535)
  t734 = extract<15:8>(v10535)
  t735 = (extract<31:0>(v10558) & 0xfffff000)
  t736 = extract<31:0>(bvurem(concat(v6709, v6708), zext<?>(v6674)))
  t737 = (v10582 >> 0x8)
  t738 = (v10585 & 0xfff)
  t739 = extract<7:0>(bvurem(concat(v6709, v6708), zext<?>(v6674)))
  t740 = zext<?>(v10622)
  t741 = extract<31:0>(v10686)
  t742 = (extract<31:0>(v10686) + zext<?>(v10705))
  t743 = extract<31:0>(v10763)
  t744 = (v10867 << 0x1f)
  t745 = (v10870 - extract<31:0>(v10763))
  t746 = (v10711 >> 0x15)
  t747 = (v10887 & 0x3)
  t748 = (v10895 * 0x68552011)
  t749 = (v10878 + v10903)
  t750 = (extract<31:0>(v10777) * 0xe97c00c)
  t751 = (v10908 + v10917)
  t752 = (extract<31:0>(v10931) + v10922)
  t753 = (extract<31:0>(v10947) + v10938)
  t754 = (v10797 - v10965)
  t755 = (v10972 - v10965)
  t756 = ((extract<31:0>(v11017) + v10954) + zext<?>(v11021))
  t757 = (v11027 << 0x16)
  t758 = (extract<31:0>(v11036) | v11045)
  t759 = (v11027 << 0x15)
  t760 = (v11053 & 0x415f93)
  t761 = (v10986 - v10979)
  t762 = ((extract<31:0>(v10995) + v11061) + zext<?>(v11079))
  t763 = (v10986 - v11094)
  t764 = (v11085 - (v11069 + zext<?>(v11103)))
  t765 = extract<63:56>(v11120)
  t766 = extract<55:48>(v11120)
  t767 = extract<47:40>(v11120)
  t768 = extract<39:32>(v11120)
  t769 = extract<31:24>(v11120)
  t770 = extract<23:16>(v11120)
  t771 = extract<15:8>(v11120)
  t772 = (v11109 + 0x20afc9)
  t773 = extract<63:56>(v11190)
  t774 = extract<55:48>(v11190)
  t775 = extract<47:40>(v11190)
  t776 = extract<39:32>(v11190)
  t777 = extract<31:24>(v11190)
  t778 = extract<23:16>(v11190)
  t779 = extract<15:8>(v11190)
  t780 = extract<63:56>(v11226)
  t781 = extract<55:48>(v11226)
  t782 = extract<47:40>(v11226)
  t783 = extract<39:32>(v11226)
  t784 = extract<31:24>(v11226)
  t785 = extract<23:16>(v11226)
  t786 = extract<15:8>(v11226)
  t787 = extract<63:56>(v11255)
  t788 = extract<55:48>(v11255)
  t789 = extract<47:40>(v11255)
  t790 = extract<39:32>(v11255)
  t791 = extract<31:24>(v11255)
  t792 = extract<23:16>(v11255)
  t793 = extract<15:8>(v11255)
  t794 = extract<7:0>(v11516)
  t795 = (0x2 * extract<7:0>(v11516))
  t796 = (0x3 * extract<7:0>(v11516))
  t797 = (0x4 * extract<7:0>(v11516))
  t798 = (0x5 * extract<7:0>(v11516))
  t799 = (0x6 * extract<7:0>(v11516))
  t800 = (0x7 * extract<7:0>(v11516))
  t801 = (0x8 * extract<7:0>(v11516))
  t802 = (0x9 * extract<7:0>(v11516))
  t803 = (0xa * extract<7:0>(v11516))
  t804 = (0xb * extract<7:0>(v11516))
  t805 = (0xc * extract<7:0>(v11516))
  t806 = (0xd * extract<7:0>(v11516))
  t807 = (0xe * extract<7:0>(v11516))
  t808 = (0xf * extract<7:0>(v11516))
  t809 = (0x10 * extract<7:0>(v11516))
  t810 = (0x11 * extract<7:0>(v11516))
  t811 = (0x12 * extract<7:0>(v11516))
  t812 = (0x13 * extract<7:0>(v11516))
  t813 = (0x14 * extract<7:0>(v11516))
  t814 = (0x15 * extract<7:0>(v11516))
  t815 = (0x16 * extract<7:0>(v11516))
  t816 = (0x17 * extract<7:0>(v11516))
  t817 = (0x18 * extract<7:0>(v11516))
  t818 = (0x19 * extract<7:0>(v11516))
  t819 = (0x1a * extract<7:0>(v11516))
  t820 = (0x1b * extract<7:0>(v11516))
  t821 = (0x1c * extract<7:0>(v11516))
  t822 = (0x1d * extract<7:0>(v11516))
  t823 = (0x1e * extract<7:0>(v11516))
  t824 = (0x1f * extract<7:0>(v11516))
  t825 = (0x20 * extract<7:0>(v11516))
  t826 = (0x21 * extract<7:0>(v11516))
  t827 = (0x22 * extract<7:0>(v11516))
  t828 = (0x23 * extract<7:0>(v11516))
  t829 = (0x24 * extract<7:0>(v11516))
  t830 = (0x25 * extract<7:0>(v11516))
  t831 = (0x26 * extract<7:0>(v11516))
  t832 = (0x27 * extract<7:0>(v11516))
  t833 = (0x28 * extract<7:0>(v11516))
  t834 = (0x29 * extract<7:0>(v11516))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814dc9a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816c6b20: mov rbp, rsp
    rbp = v2770;

    // 0x1816c6b2a: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1816c6b2f: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1816c6b4f: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1816c6b5b: mov r14, r12
    r14 = v2673;

    // 0x1816c6b92: mov rdx, rsi
    rdx = v2792;

    // 0x1816c6b95: mov rdi, rsi
    rdi = v2792;

    // 0x1816c6bb7: mov r8, rdi
    r8 = v2895;

    // 0x1816c6be6: add rax, rsi
    rax = v3001;

    // 0x1816c6bed: add rax, rcx
    rax = v2856;

    // 0x1816c6c5f: add rax, r10
    rax = v3173;

    // 0x1816c6c77: add rax, rcx
    rax = v2856;

    // 0x1816c6c90: mov r10, rdx
    r10 = v3266;

    // 0x1816c6cb7: add r14, r10
    r14 = v3328;

    // 0x1816c6cbe: add r14, rcx
    r14 = v2856;

    // 0x1816c6ccb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2826;

    // 0x1816c6ccf: mov rdx, rsi
    rdx = v3365;

    // 0x1816c6cd2: xor rdx, rax
    rdx = v3363;

    // 0x1816c6cd9: mov rcx, rdx
    rcx = v3376;

    // 0x1816c6ce0: mov rdi, rdx
    rdi = v3376;

    // 0x1816c6ce7: shr rdi, cl
    rdi = v3391;

    // 0x1816c6cf7: mov r9, rsi
    r9 = v3365;

    // 0x1816c6cfa: xor r9, r8
    r9 = v3412;

    // 0x1816c6d01: mov rcx, r9
    rcx = v3423;

    // 0x1816c6d08: mov rdx, r9
    rdx = v3423;

    // 0x1816c6d27: mov r8, rsi
    r8 = v3365;

    // 0x1816c6d2a: xor r8, rax
    r8 = v3467;

    // 0x1816c6d31: mov rcx, r8
    rcx = v3478;

    // 0x1816c6d38: mov r9, r8
    r9 = v3478;

    // 0x1816c6d63: mov r9, rsi
    r9 = v3365;

    // 0x1816c6d66: xor r9, rax
    r9 = v3534;

    // 0x1816c6d6d: mov rcx, r9
    rcx = v3545;

    // 0x1816c6d74: mov r10, r9
    r10 = v3545;

    // 0x1816c6dbf: mov r9, rsi
    r9 = v3365;

    // 0x1816c6dc2: xor r9, r8
    r9 = v3649;

    // 0x1816c6dc9: mov rcx, r9
    rcx = v3660;

    // 0x1816c6dd0: mov r10, r9
    r10 = v3660;

    // 0x1816c6e12: mov r15, qword ptr [rbp - 0x48]
    r15 = v2794;

    // 0x1816c6e1c: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1816c6e23: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1816c6e32: mov r10, rcx
    r10 = v3766;

    // 0x1816c6e35: mov rdi, rcx
    rdi = v3766;

    // 0x1816c6e38: xor r10, r9
    r10 = t1;

    // 0x1816c6e3b: imul r10, r9
    r10 = t2;

    // 0x1816c6e3f: mov rcx, r10
    rcx = v3781;

    // 0x1816c6e42: shr rcx, 0x3c
    rcx = t3;

    // 0x1816c6e46: mov r8, r10
    r8 = v3781;

    // 0x1816c6e49: shr r8, 0x20
    r8 = t4;

    // 0x1816c6e4d: shr r8, cl
    r8 = t5;

    // 0x1816c6e50: xor r8, r10
    r8 = t6;

    // 0x1816c6e53: imul r8, r9
    r8 = t7;

    // 0x1816c6e61: mov r11, rdi
    r11 = v3772;

    // 0x1816c6e64: xor r11, r10
    r11 = t8;

    // 0x1816c6e67: imul r11, r10
    r11 = t9;

    // 0x1816c6e6b: mov rcx, r11
    rcx = v3832;

    // 0x1816c6e6e: shr rcx, 0x3c
    rcx = t10;

    // 0x1816c6e72: mov r9, r11
    r9 = v3832;

    // 0x1816c6e75: shr r9, 0x20
    r9 = t11;

    // 0x1816c6e79: shr r9, cl
    r9 = t12;

    // 0x1816c6e7c: xor r9, r11
    r9 = t13;

    // 0x1816c6e7f: imul r9, r10
    r9 = t14;

    // 0x1816c6e83: xor r9, r8
    r9 = t15;

    // 0x1816c6e90: mov r11, rdi
    r11 = v3772;

    // 0x1816c6e93: xor r11, r10
    r11 = t16;

    // 0x1816c6e96: imul r11, r10
    r11 = t17;

    // 0x1816c6e9a: mov rcx, r11
    rcx = v3890;

    // 0x1816c6e9d: shr rcx, 0x3c
    rcx = t18;

    // 0x1816c6ea1: mov rbx, r11
    rbx = v3890;

    // 0x1816c6ea4: shr rbx, 0x20
    rbx = t19;

    // 0x1816c6ea8: shr rbx, cl
    rbx = t20;

    // 0x1816c6eb5: xor rcx, r9
    rcx = t21;

    // 0x1816c6eb8: xor rbx, r11
    rbx = t22;

    // 0x1816c6ebb: imul rbx, r10
    rbx = t23;

    // 0x1816c6ebf: xor rbx, r8
    rbx = t24;

    // 0x1816c6ecc: xor r10, rbx
    r10 = t25;

    // 0x1816c6ecf: or r10, rcx
    r10 = t26;

    // 0x1816c6edc: mov r11, rdi
    r11 = v3772;

    // 0x1816c6ee6: xor r11, r9
    r11 = t27;

    // 0x1816c6ee9: imul r11, r9
    r11 = t28;

    // 0x1816c6eed: mov rcx, r11
    rcx = v3984;

    // 0x1816c6ef0: shr rcx, 0x3c
    rcx = t29;

    // 0x1816c6ef4: mov rbx, r11
    rbx = v3984;

    // 0x1816c6ef7: shr rbx, 0x20
    rbx = t30;

    // 0x1816c6efb: shr rbx, cl
    rbx = t31;

    // 0x1816c6efe: xor rbx, r11
    rbx = t32;

    // 0x1816c6f01: imul rbx, r9
    rbx = t33;

    // 0x1816c6f05: xor rbx, r8
    rbx = t34;

    // 0x1816c6f12: xor rcx, rbx
    rcx = t35;

    // 0x1816c6f18: mov r13, r15
    r13 = v3752;

    // 0x1816c6f2c: sub r9, rax
    r9 = v4062;

    // 0x1816c6f36: or rcx, r10
    rcx = t36;

    // 0x1816c6f39: sete r11b
    r11 = t37;

    // 0x1816c6f3d: mov r10, r11
    r10 = v4090;

    // 0x1816c6f4a: mov rbx, rdi
    rbx = v3772;

    // 0x1816c6f4d: xor rbx, r11
    rbx = t38;

    // 0x1816c6f50: imul rbx, r11
    rbx = t39;

    // 0x1816c6f54: mov rcx, rbx
    rcx = v4105;

    // 0x1816c6f57: shr rcx, 0x3c
    rcx = t40;

    // 0x1816c6f5b: mov rdi, rbx
    rdi = v4105;

    // 0x1816c6f5e: shr rdi, 0x20
    rdi = t41;

    // 0x1816c6f62: shr rdi, cl
    rdi = t42;

    // 0x1816c6f6f: xor rdi, rbx
    rdi = t43;

    // 0x1816c6f72: imul rdi, r11
    rdi = t44;

    // 0x1816c6f76: xor rdi, r8
    rdi = t45;

    // 0x1816c6f7d: add r9, rax
    r9 = v3739;

    // 0x1816c6f80: mov rax, rdi
    rax = v4163;

    // 0x1816c6f83: sub rax, r9
    rax = v4189;

    // 0x1816c6f90: add rdi, rax
    rdi = t46;

    // 0x1816c6fbd: seta r8b
    r8 = t47;

    // 0x1816c6fc1: add rdi, r9
    rdi = v4181;

    // 0x1816c6fce: mov r9, rsi
    r9 = v3365;

    // 0x1816c6fd1: xor r9, rdx
    r9 = v4263;

    // 0x1816c6fd8: mov rcx, r9
    rcx = v4274;

    // 0x1816c6fdf: mov rax, r9
    rax = v4274;

    // 0x1816c6ff3: mov rbx, rsi
    rbx = v3365;

    // 0x1816c6ff6: xor rbx, r11
    rbx = v4303;

    // 0x1816c6ffd: mov rcx, rbx
    rcx = v4314;

    // 0x1816c7004: mov r15, rbx
    r15 = v4314;

    // 0x1816c7036: mov r11, rsi
    r11 = v3365;

    // 0x1816c7039: xor r11, rdx
    r11 = v4381;

    // 0x1816c7040: mov rcx, r11
    rcx = v4392;

    // 0x1816c7047: mov rbx, r11
    rbx = v4392;

    // 0x1816c7078: sub r10, rdi
    r10 = v4457;

    // 0x1816c7096: mov r11, rsi
    r11 = v3365;

    // 0x1816c7099: xor r11, r9
    r11 = v4493;

    // 0x1816c70a0: mov rcx, r11
    rcx = v4504;

    // 0x1816c70a7: mov r15, r11
    r15 = v4504;

    // 0x1816c70e6: mov r9, rsi
    r9 = v3365;

    // 0x1816c70e9: xor r9, r8
    r9 = v4592;

    // 0x1816c70f0: mov rcx, r9
    rcx = v4603;

    // 0x1816c70f7: mov rdx, r9
    rdx = v4603;

    // 0x1816c710f: mov rcx, rdx
    rcx = v4643;

    // 0x1816c7112: sub rcx, rdi
    rcx = v4661;

    // 0x1816c7115: sub rcx, r10
    rcx = v4663;

    // 0x1816c7128: mov rax, qword ptr [rbp - 0x10]
    rax = v2824;

    // 0x1816c712f: mov rcx, qword ptr [rbp - 8]
    rcx = v2866;

    // 0x1816c7139: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1816c714b: mov r15, rdx
    r15 = v4720;

    // 0x1816c714e: xor r15, rbx
    r15 = t48;

    // 0x1816c7151: imul r15, rbx
    r15 = t49;

    // 0x1816c7155: mov rcx, r15
    rcx = v4733;

    // 0x1816c7158: shr rcx, 0x3c
    rcx = t50;

    // 0x1816c715c: mov r11, r15
    r11 = v4733;

    // 0x1816c715f: shr r11, 0x20
    r11 = t51;

    // 0x1816c7163: shr r11, cl
    r11 = t52;

    // 0x1816c7170: mov rax, rdx
    rax = v4720;

    // 0x1816c7173: xor rax, r13
    rax = t53;

    // 0x1816c7176: imul rax, r13
    rax = t54;

    // 0x1816c717a: mov rcx, rax
    rcx = v4773;

    // 0x1816c717d: shr rcx, 0x3c
    rcx = t55;

    // 0x1816c7181: mov r9, rax
    r9 = v4773;

    // 0x1816c7184: shr r9, 0x20
    r9 = t56;

    // 0x1816c7188: shr r9, cl
    r9 = t57;

    // 0x1816c718b: xor r11, r15
    r11 = t58;

    // 0x1816c718e: imul r11, rbx
    r11 = t59;

    // 0x1816c7192: xor r9, rax
    r9 = t60;

    // 0x1816c7195: imul r9, r13
    r9 = t61;

    // 0x1816c7199: xor r9, r11
    r9 = t62;

    // 0x1816c71a6: xor rax, r9
    rax = t63;

    // 0x1816c71b3: mov rbx, rdx
    rbx = v4720;

    // 0x1816c71b6: xor rbx, r9
    rbx = t64;

    // 0x1816c71b9: imul rbx, r9
    rbx = t65;

    // 0x1816c71bd: mov rcx, rbx
    rcx = v4851;

    // 0x1816c71c0: shr rcx, 0x3c
    rcx = t66;

    // 0x1816c71c4: mov r15, rbx
    r15 = v4851;

    // 0x1816c71c7: shr r15, 0x20
    r15 = t67;

    // 0x1816c71cb: shr r15, cl
    r15 = t68;

    // 0x1816c71ce: xor r15, rbx
    r15 = t69;

    // 0x1816c71d1: imul r15, r9
    r15 = t70;

    // 0x1816c71d5: xor r15, r11
    r15 = t71;

    // 0x1816c71e2: xor rbx, r15
    rbx = t72;

    // 0x1816c71e5: or rbx, rax
    rbx = t73;

    // 0x1816c71f2: xor rdx, rax
    rdx = t74;

    // 0x1816c71f5: imul rdx, rax
    rdx = t75;

    // 0x1816c71f9: mov rcx, rdx
    rcx = v4923;

    // 0x1816c71fc: shr rcx, 0x3c
    rcx = t76;

    // 0x1816c7200: mov r9, rdx
    r9 = v4923;

    // 0x1816c7203: shr r9, 0x20
    r9 = t77;

    // 0x1816c7207: shr r9, cl
    r9 = t78;

    // 0x1816c720a: xor r9, rdx
    r9 = t79;

    // 0x1816c720d: imul r9, rax
    r9 = t80;

    // 0x1816c7211: xor r9, r11
    r9 = t81;

    // 0x1816c721e: xor rax, r9
    rax = t82;

    // 0x1816c722a: add r9, rsi
    r9 = v4979;

    // 0x1816c7237: sub rcx, r9
    rcx = v4993;

    // 0x1816c7244: or rax, rbx
    rax = t83;

    // 0x1816c7247: mov rbx, r12
    rbx = v3764;

    // 0x1816c724a: mov r13, qword ptr [r12]
    r13 = v2710;

    // 0x1816c724e: mov r12, qword ptr [r12 + 8]
    r12 = v2059;

    // 0x1816c7253: mov rax, qword ptr [rbx + 0x38]
    rax = v2050;

    // 0x1816c725e: mov rax, qword ptr [rbx + 0x80]
    rax = v2049;

    // 0x1816c726c: mov rax, qword ptr [rbx + 0xb8]
    rax = v2054;

    // 0x1816c7277: mov rax, qword ptr [rbx + 0xf0]
    rax = v2247;

    // 0x1816c7285: mov rax, qword ptr [rbx + 0x120]
    rax = v2058;

    // 0x1816c72a8: mov r8, qword ptr [rbp - 0x28]
    r8 = v3029;

    // 0x1816c72b7: mov r8, qword ptr [rbp - 0x20]
    r8 = v3223;

    // 0x1816c72cb: setne dl
    rdx = t84;

    // 0x1816c72d4: mov rdx, rax
    rdx = v5156;

    // 0x1816c72d7: add r9, rcx
    r9 = v5005;

    // 0x1816c72e4: sub rax, r9
    rax = v5173;

    // 0x1816c72e7: add rdi, r13
    rdi = v5025;

    // 0x1816c72ea: add rdi, r10
    rdi = v5183;

    // 0x1816c72ed: add rdi, rsi
    rdi = v5191;

    // 0x1816c72f0: add rdi, rcx
    rdi = v5199;

    // 0x1816c72f7: mov r9, rdx
    r9 = v5163;

    // 0x1816c7307: add rdi, rax
    rdi = v5223;

    // 0x1816c731b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4044;

    // 0x1816c7323: mov rcx, rax
    rcx = v5262;

    // 0x1816c7326: mov rax, qword ptr [rbp - 0x38]
    rax = v3605;

    // 0x1816c7335: sub r13, rcx
    r13 = v5025;

    // 0x1816c7345: add rax, qword ptr [rbp - 0x18]
    rax = t85;

    // 0x1816c7349: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4134;

    // 0x1816c7354: add rcx, rax
    rcx = v5334;

    // 0x1816c735b: sub r13, rax
    r13 = v5306;

    // 0x1816c7368: sub rdi, rcx
    rdi = v5365;

    // 0x1816c736b: mov r14, qword ptr [rbp - 0x40]
    r14 = v4574;

    // 0x1816c7377: sub r13, rdi
    r13 = v5357;

    // 0x1816c7387: mov rdi, r14
    rdi = v5375;

    // 0x1816c738a: or rdi, r15
    rdi = v5003;

    // 0x1816c73a6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3721;

    // 0x1816c73ad: mov r11, rcx
    r11 = v5447;

    // 0x1816c73cc: add r13, r10
    r13 = v5461;

    // 0x1816c73cf: mov rax, rdx
    rax = v5260;

    // 0x1816c73dd: sub r10, r13
    r10 = v5457;

    // 0x1816c73ea: add rdx, r10
    rdx = v5496;

    // 0x1816c73ff: sub r10, rdx
    r10 = v5488;

    // 0x1816c740c: add r13, r10
    r13 = v5537;

    // 0x1816c740f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4467;

    // 0x1816c741b: sub r10, r13
    r10 = v5529;

    // 0x1816c741e: add rdi, r10
    rdi = v5445;

    // 0x1816c7429: sub r10, rdi
    r10 = v5564;

    // 0x1816c7436: add r13, r10
    r13 = v5603;

    // 0x1816c743d: mov rdi, r15
    rdi = v5003;

    // 0x1816c7440: or rdi, rdx
    rdi = v5547;

    // 0x1816c7443: mov rdx, rdi
    rdx = v5619;

    // 0x1816c7446: or rdi, rsi
    rdi = v5332;

    // 0x1816c7449: or rsi, rax
    rsi = v5471;

    // 0x1816c744c: mov r15, r9
    r15 = v5219;

    // 0x1816c744f: or rdx, r9
    rdx = v5219;

    // 0x1816c7452: or rdx, rsi
    rdx = v5635;

    // 0x1816c7455: mov rax, rcx
    rax = v5447;

    // 0x1816c7458: or rax, r14
    rax = v5375;

    // 0x1816c745b: or rax, rdx
    rax = v5651;

    // 0x1816c7462: mov rdx, r12
    rdx = v5027;

    // 0x1816c7465: sub r12, r9
    r12 = v5027;

    // 0x1816c746c: mov r8, qword ptr [rbp - 8]
    r8 = v5231;

    // 0x1816c7473: add rax, r9
    rax = v5674;

    // 0x1816c747a: mov rax, qword ptr [rbp - 0xa8]
    rax = v5029;

    // 0x1816c7481: sub rdx, rax
    rdx = t86;

    // 0x1816c7488: add rdx, rax
    rdx = v5722;

    // 0x1816c748f: or rsi, rcx
    rsi = v5447;

    // 0x1816c749c: mov rax, qword ptr [rbp - 0xe0]
    rax = v3772;

    // 0x1816c74a3: imul r12, rax
    r12 = t87;

    // 0x1816c74a7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5055;

    // 0x1816c74ab: sub rax, rdx
    rax = t88;

    // 0x1816c74b2: lea r8, [rdx + rcx]
    r8 = v5770;

    // 0x1816c74b6: sub r12, r8
    r12 = t89;

    // 0x1816c74be: add rcx, r12
    rcx = v5794;

    // 0x1816c74c1: sub rax, rcx
    rax = v5772;

    // 0x1816c74c4: or rdi, r14
    rdi = v5375;

    // 0x1816c74cb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5111;

    // 0x1816c74d2: sub rcx, r8
    rcx = t90;

    // 0x1816c74d5: sub rcx, r12
    rcx = v5827;

    // 0x1816c74d8: add r12, r8
    r12 = v5784;

    // 0x1816c74db: sub rcx, rax
    rcx = v5835;

    // 0x1816c74de: add r12, rax
    r12 = v5843;

    // 0x1816c74e5: add r12, rcx
    r12 = v5859;

    // 0x1816c74ec: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5042;

    // 0x1816c74f3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5081;

    // 0x1816c74fa: sub rdx, r8
    rdx = t91;

    // 0x1816c750b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2794;

    // 0x1816c7512: add r8, rsi
    r8 = v5892;

    // 0x1816c7515: sub rax, r8
    rax = t92;

    // 0x1816c7522: add rcx, rax
    rcx = t93;

    // 0x1816c752a: add rsi, rcx
    rsi = v5943;

    // 0x1816c752d: sub rdx, rsi
    rdx = v5894;

    // 0x1816c7530: mov rax, qword ptr [rbp - 0x20]
    rax = v5139;

    // 0x1816c7534: sub rax, r8
    rax = t94;

    // 0x1816c7537: sub rax, rcx
    rax = v5965;

    // 0x1816c753a: add rcx, r8
    rcx = v5917;

    // 0x1816c753d: mov r12, qword ptr [rbp - 0x70]
    r12 = v5412;

    // 0x1816c7545: sub rax, rdx
    rax = v5973;

    // 0x1816c7548: add rcx, rdx
    rcx = v5981;

    // 0x1816c754f: add rcx, rax
    rcx = v6003;

    // 0x1816c7559: mov rax, qword ptr [rbp - 0x10]
    rax = v5055;

    // 0x1816c755d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5126;

    // 0x1816c7561: sub rcx, rax
    rcx = t95;

    // 0x1816c7568: add rcx, rax
    rcx = v6034;

    // 0x1816c7572: mov rax, qword ptr [rbp - 0xc8]
    rax = v5068;

    // 0x1816c7579: sub r9, rax
    r9 = t96;

    // 0x1816c7580: add r9, rax
    r9 = v6069;

    // 0x1816c7594: mov rsi, rdi
    rsi = v5908;

    // 0x1816c75a7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3061;

    // 0x1816c75c8: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4230;

    // 0x1816c75cf: or rsi, rcx
    rsi = v6154;

    // 0x1816c75d2: or rsi, r15
    rsi = v6156;

    // 0x1816c75d5: or rsi, r12
    rsi = v6163;

    // 0x1816c75d8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2826;

    // 0x1816c75df: imul rcx, rsi
    rcx = v6179;

    // 0x1816c75ed: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5094;

    // 0x1816c7604: imul rcx, rsi
    rcx = v6222;

    // 0x1816c761f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5377;

    // 0x1816c7623: add rcx, qword ptr [rbp - 0x18]
    rcx = v5338;

    // 0x1816c7631: add rax, rcx
    rax = v6273;

    // 0x1816c7634: add rax, qword ptr [rbp - 0x90]
    rax = v6275;

    // 0x1816c7662: add rcx, rax
    rcx = v6318;

    // 0x1816c766c: sub r10, r13
    r10 = v5595;

    // 0x1816c7679: add rax, r10
    rax = v6353;

    // 0x1816c7680: add r11, qword ptr [rbp - 0x100]
    r11 = v2895;

    // 0x1816c7687: add r11, qword ptr [rbp - 0x98]
    r11 = v6367;

    // 0x1816c768e: add r11, qword ptr [rbp - 0x88]
    r11 = v6375;

    // 0x1816c7695: add r11, qword ptr [rbp - 0x80]
    r11 = v6383;

    // 0x1816c7699: add r11, qword ptr [rbp - 0x78]
    r11 = v6391;

    // 0x1816c769d: add r11, r13
    r11 = v6399;

    // 0x1816c76a0: add r11, rax
    r11 = v6407;

    // 0x1816c76b4: mov r12, rbx
    r12 = v5023;

    // 0x1816c76be: pop rbp
    rbp = v2057;

    // 0x1803dc8b4: mov rsp, r12
    rsp = v6441;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5703;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5736;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5871;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6015;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6050;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6083;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6191;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6244;

    // 0x18000fc45: mov r8, rcx
    r8 = v6483;

    // 0x18000fc52: mov r10, rdx
    r10 = v6485;

    // 0x18000fc55: imul r10, r9
    r10 = t97;

    // 0x18000fc59: mov rax, r10
    rax = v6589;

    // 0x18000fc5c: shr rax, 0x20
    rax = t98;

    // 0x18000fc60: mov rcx, r10
    rcx = v6589;

    // 0x18000fc63: shr rcx, 0x3c
    rcx = t99;

    // 0x18000fc67: shr rax, cl
    rax = t100;

    // 0x18000fc6a: xor rax, r10
    rax = t101;

    // 0x18000fc6d: imul rax, r9
    rax = t102;

    // 0x18000fc71: xor rax, rdx
    rax = t103;

    // 0x18000fc7e: imul rdx, rax
    rdx = t104;

    // 0x18000fc8c: xor rcx, rdx
    rcx = t105;

    // 0x18000fc99: imul rdx, rax
    rdx = t106;

    // 0x18000fca7: xor r10, rdx
    r10 = t107;

    // 0x18000fcb4: imul rdx, rax
    rdx = t108;

    // 0x18000fcc2: xor r11, rdx
    r11 = t109;

    // 0x18000fccf: imul rdx, rax
    rdx = t110;

    // 0x18000fcdd: xor rsi, rdx
    rsi = t111;

    // 0x18000fce0: mov r9, rcx
    r9 = v6644;

    // 0x18000fce8: mov rax, r9
    rax = v6696;

    // 0x18000fceb: mul r8
    rax = t112;
    rdx = t113;

    // 0x18000fcee: div r11
    rax = t114;
    rdx = t115;

    // 0x18000fcf3: mov r9, rdx
    r9 = v6714;

    // 0x18000fcfa: mov rax, r8
    rax = v6583;

    // 0x18000fcfd: mul r8
    rax = t116;
    rdx = t117;

    // 0x18000fd04: add rdx, rdi
    rdx = v6729;

    // 0x18000fd07: mov rbx, r10
    rbx = v6659;

    // 0x18000fd0a: shr rbx, cl
    rbx = t118;

    // 0x18000fd0d: add rdx, rdi
    rdx = v6737;

    // 0x18000fd10: div r11
    rax = t119;
    rdx = t120;

    // 0x18000fd13: mov r8, rdx
    r8 = v6763;

    // 0x18000fd19: mov r10, rbx
    r10 = v6747;

    // 0x18000fd1e: mov rax, r9
    rax = v6723;

    // 0x18000fd21: pop rbx
    rbx = v6503;

    // 0x18000fd22: pop rdi
    rdi = v6469;

    // 0x18000fd23: pop rsi
    rsi = v6511;

    // 0x18039013d: pop rax
    rax = t121;

    // 0x180390143: pop rax
    rax = v6778;

    // 0x18039025e: pop rbx
    rbx = v6780;

    // 0x18039025f: pop rax
    rax = v6855;

    // 0x1803901b4: pop rax
    rax = v6982;

    // 0x180d83e02: mov rax, qword ptr [r12]
    rax = v7409;

    // 0x1816d4e65: mov rbp, rsp
    rbp = v7515;

    // 0x1816d4e6f: mov r9, qword ptr [r12 + 0x50]
    r9 = v6966;

    // 0x1816d4e74: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v7476;

    // 0x1816d4e9a: mov rax, rcx
    rax = v7552;

    // 0x1816d4eda: mov rdi, rsi
    rdi = v7638;

    // 0x1816d4f16: imul rdx, rax
    rdx = v7583;

    // 0x1816d4f2d: mov rdx, rcx
    rdx = v7552;

    // 0x1816d4f40: imul rdi, rax
    rdi = v7761;

    // 0x1816d4f67: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v6505;

    // 0x1816d4f6f: imul r8, rax
    r8 = v7808;

    // 0x1816d4f80: mov r11, rdx
    r11 = v7816;

    // 0x1816d4f8a: mov rcx, r11
    rcx = v7841;

    // 0x1816d4f91: mov r9, r11
    r9 = v7841;

    // 0x1816d4faf: mov r8, rdx
    r8 = v7816;

    // 0x1816d4fb9: mov rcx, r8
    rcx = v7900;

    // 0x1816d4fc0: mov r11, r8
    r11 = v7900;

    // 0x1816d4feb: mov rbx, rdx
    rbx = v7816;

    // 0x1816d4ff5: mov rcx, rbx
    rcx = v7968;

    // 0x1816d4ffc: mov rax, rbx
    rax = v7968;

    // 0x1816d501a: mov rbx, rdx
    rbx = v7816;

    // 0x1816d5024: mov rcx, rbx
    rcx = v8026;

    // 0x1816d502b: mov r14, rbx
    r14 = v8026;

    // 0x1816d5072: mov rcx, rdx
    rcx = v8116;

    // 0x1816d5079: mov rbx, rdx
    rbx = v8116;

    // 0x1816d509c: mov rcx, qword ptr [r12]
    rcx = v7442;

    // 0x1816d50a4: mov rcx, qword ptr [r12 + 8]
    rcx = v6783;

    // 0x1816d50ad: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6765;

    // 0x1816d50b9: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6644;

    // 0x1816d50c5: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6763;

    // 0x1816d50d4: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v6491;

    // 0x1816d50e7: mov r9, qword ptr [r12 + 0xb8]
    r9 = v6495;

    // 0x1816d50f3: mov r11, qword ptr [r12 + 0xf0]
    r11 = v6979;

    // 0x1816d50fb: mov r9, qword ptr [r12 + 0x120]
    r9 = v6786;

    // 0x1816d5107: mov r9, qword ptr [r12 + 0x170]
    r9 = v7143;

    // 0x1816d5113: mov r9, qword ptr [r12 + 0x178]
    r9 = v6525;

    // 0x1816d5122: mov rcx, qword ptr [r12 + 0x198]
    rcx = v7461;

    // 0x1816d513b: mov rcx, qword ptr [rcx + r10]
    rcx = v3061;

    // 0x1816d5150: mov rcx, qword ptr [rcx + rsi]
    rcx = v3061;

    // 0x1816d5165: mov r13, qword ptr [rcx + rdi]
    r13 = v3061;

    // 0x1816d517c: mov r12, r15
    r12 = v7539;

    // 0x1816d51a2: mov r9, r11
    r9 = v8282;

    // 0x1816d51a5: xor r9, r8
    r9 = t122;

    // 0x1816d51a8: imul r9, r8
    r9 = t123;

    // 0x1816d51ac: mov rcx, r9
    rcx = v8429;

    // 0x1816d51af: shr rcx, 0x3c
    rcx = t124;

    // 0x1816d51b3: mov rdi, r9
    rdi = v8429;

    // 0x1816d51b6: shr rdi, 0x20
    rdi = t125;

    // 0x1816d51ba: shr rdi, cl
    rdi = t126;

    // 0x1816d51c7: mov rbx, r11
    rbx = v8282;

    // 0x1816d51ca: xor rbx, r10
    rbx = t127;

    // 0x1816d51cd: imul rbx, r10
    rbx = t128;

    // 0x1816d51d1: mov rcx, rbx
    rcx = v8469;

    // 0x1816d51d4: shr rcx, 0x3c
    rcx = t129;

    // 0x1816d51d8: mov rsi, rbx
    rsi = v8469;

    // 0x1816d51db: shr rsi, 0x20
    rsi = t130;

    // 0x1816d51df: shr rsi, cl
    rsi = t131;

    // 0x1816d51e2: xor rdi, r9
    rdi = t132;

    // 0x1816d51e5: imul rdi, r8
    rdi = t133;

    // 0x1816d51e9: xor rsi, rbx
    rsi = t134;

    // 0x1816d51ec: imul rsi, r10
    rsi = t135;

    // 0x1816d51f0: xor rdi, rsi
    rdi = t136;

    // 0x1816d51fd: xor r9, rdi
    r9 = t137;

    // 0x1816d520a: mov r8, r11
    r8 = v8282;

    // 0x1816d520d: xor r8, rdi
    r8 = t138;

    // 0x1816d5210: imul r8, rdi
    r8 = t139;

    // 0x1816d5214: mov rcx, r8
    rcx = v8547;

    // 0x1816d5217: shr rcx, 0x3c
    rcx = t140;

    // 0x1816d521b: mov r10, r8
    r10 = v8547;

    // 0x1816d521e: shr r10, 0x20
    r10 = t141;

    // 0x1816d5222: shr r10, cl
    r10 = t142;

    // 0x1816d5225: xor r10, r8
    r10 = t143;

    // 0x1816d5228: imul r10, rdi
    r10 = t144;

    // 0x1816d522c: xor r10, rsi
    r10 = t145;

    // 0x1816d5239: xor rdi, r10
    rdi = t146;

    // 0x1816d524f: sub r8, rdx
    r8 = v8623;

    // 0x1816d5252: imul r8, rcx
    r8 = v8625;

    // 0x1816d5256: or rdi, r9
    rdi = t147;

    // 0x1816d5260: sete bl
    rbx = t148;

    // 0x1816d526d: mov r9, r11
    r9 = v8282;

    // 0x1816d5274: xor r9, rdi
    r9 = t149;

    // 0x1816d5277: imul r9, rdi
    r9 = t150;

    // 0x1816d527b: mov rcx, r9
    rcx = v8679;

    // 0x1816d527e: shr rcx, 0x3c
    rcx = t151;

    // 0x1816d5282: mov r10, r9
    r10 = v8679;

    // 0x1816d5285: shr r10, 0x20
    r10 = t152;

    // 0x1816d5289: shr r10, cl
    r10 = t153;

    // 0x1816d528c: xor r10, r9
    r10 = t154;

    // 0x1816d528f: imul r10, rdi
    r10 = t155;

    // 0x1816d5293: and al, bl
    rax = t156;

    // 0x1816d5295: xor r10, rsi
    r10 = t157;

    // 0x1816d52a4: xor rdi, r10
    rdi = t158;

    // 0x1816d52ae: sete cl
    rcx = t159;

    // 0x1816d52b1: mov r10, rcx
    r10 = v8760;

    // 0x1816d52be: mov r9, r11
    r9 = v8282;

    // 0x1816d52c1: xor r9, rdi
    r9 = t160;

    // 0x1816d52c4: imul r9, rdi
    r9 = t161;

    // 0x1816d52c8: mov rcx, r9
    rcx = v8775;

    // 0x1816d52cb: shr rcx, 0x3c
    rcx = t162;

    // 0x1816d52cf: mov r11, r9
    r11 = v8775;

    // 0x1816d52d2: shr r11, 0x20
    r11 = t163;

    // 0x1816d52d6: shr r11, cl
    r11 = t164;

    // 0x1816d52d9: movzx eax, al
    rax = t165;

    // 0x1816d52dc: and r10d, eax
    r10 = t166;

    // 0x1816d52e3: xor r11, r9
    r11 = t167;

    // 0x1816d52e6: imul r11, rdi
    r11 = t168;

    // 0x1816d52ea: xor r11, rsi
    r11 = t169;

    // 0x1816d52f4: add r8, rdx
    r8 = v8633;

    // 0x1816d52f7: mov rax, r11
    rax = v8838;

    // 0x1816d52fa: sub rax, r8
    rax = t170;

    // 0x1816d5307: add r14, rax
    r14 = t171;

    // 0x1816d530a: imul r14, r10
    r14 = t172;

    // 0x1816d530e: add r14, r8
    r14 = t173;

    // 0x1816d531b: mov rsi, r13
    rsi = v8368;

    // 0x1816d5325: mov rcx, rsi
    rcx = v8907;

    // 0x1816d532c: mov rax, rsi
    rax = v8907;

    // 0x1816d5333: shr rax, cl
    rax = v8922;

    // 0x1816d5340: mov r8, r13
    r8 = v8368;

    // 0x1816d534a: mov rcx, r8
    rcx = v8947;

    // 0x1816d5351: mov r10, r8
    r10 = v8947;

    // 0x1816d5383: mov rdi, r13
    rdi = v8368;

    // 0x1816d538d: mov rcx, rdi
    rcx = v9025;

    // 0x1816d5394: mov r8, rdi
    r8 = v9025;

    // 0x1816d53cf: sub r15, r14
    r15 = t174;

    // 0x1816d53d2: imul r15, rsi
    r15 = v9107;

    // 0x1816d53e6: mov rdi, r13
    rdi = v8368;

    // 0x1816d53f0: mov rcx, rdi
    rcx = v9139;

    // 0x1816d53f7: mov r8, rdi
    r8 = v9139;

    // 0x1816d542b: mov r10, rdx
    r10 = v9211;

    // 0x1816d543c: mov rsi, r13
    rsi = v8368;

    // 0x1816d5446: mov rcx, rsi
    rcx = v9242;

    // 0x1816d544d: mov r8, rsi
    r8 = v9242;

    // 0x1816d5461: sub r8, r14
    r8 = t175;

    // 0x1816d5464: sub r8, r15
    r8 = t176;

    // 0x1816d5471: add r11, r8
    r11 = t177;

    // 0x1816d547e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8193;

    // 0x1816d5482: mov rsi, rdi
    rsi = v9317;

    // 0x1816d5485: xor rsi, rdx
    rsi = v9315;

    // 0x1816d548c: mov rcx, rsi
    rcx = v9328;

    // 0x1816d5493: mov rax, rsi
    rax = v9328;

    // 0x1816d54aa: mov rbx, rdi
    rbx = v9317;

    // 0x1816d54ad: xor rbx, rsi
    rbx = v9364;

    // 0x1816d54b4: mov rcx, rbx
    rcx = v9375;

    // 0x1816d54bb: mov r8, rbx
    r8 = v9375;

    // 0x1816d54dd: mov rsi, rdi
    rsi = v9317;

    // 0x1816d54e0: mov r9, rdi
    r9 = v9317;

    // 0x1816d54e3: xor rsi, rdx
    rsi = v9426;

    // 0x1816d54ea: mov rcx, rsi
    rcx = v9439;

    // 0x1816d54f1: mov rbx, rsi
    rbx = v9439;

    // 0x1816d552c: mov rdx, r9
    rdx = v9430;

    // 0x1816d552f: xor rdx, rax
    rdx = v9511;

    // 0x1816d5536: mov rcx, rdx
    rcx = v9522;

    // 0x1816d553d: mov rbx, rdx
    rbx = v9522;

    // 0x1816d5562: mov rax, r12
    rax = v8385;

    // 0x1816d556a: mov r12, qword ptr [rbp - 0x30]
    r12 = v7638;

    // 0x1816d5578: lea rdx, [r15 + r11]
    rdx = v9115;

    // 0x1816d557c: add rdx, r14
    rdx = t178;

    // 0x1816d5589: sub rsi, rdx
    rsi = t179;

    // 0x1816d558c: imul rsi, rax
    rsi = v9627;

    // 0x1816d55a5: mov r9, qword ptr [rbp - 0x20]
    r9 = v8193;

    // 0x1816d55a9: mov rax, r9
    rax = v9664;

    // 0x1816d55ac: xor rax, r10
    rax = v9662;

    // 0x1816d55b3: mov rcx, rax
    rcx = v9675;

    // 0x1816d55ba: mov rdi, rax
    rdi = v9675;

    // 0x1816d55ce: sub rdi, r14
    rdi = t180;

    // 0x1816d55d1: sub rdi, r15
    rdi = t181;

    // 0x1816d55d4: sub rdi, r11
    rdi = v9730;

    // 0x1816d55d7: sub rdi, rsi
    rdi = t182;

    // 0x1816d55e4: add rax, rdi
    rax = t183;

    // 0x1816d55e7: add rdx, qword ptr [rbp - 0x68]
    rdx = t184;

    // 0x1816d55eb: add rdx, rsi
    rdx = t185;

    // 0x1816d55f8: add rcx, rdx
    rcx = t186;

    // 0x1816d55ff: add rcx, rax
    rcx = v9782;

    // 0x1816d5617: or r8, qword ptr [rbp - 0x10]
    r8 = v7696;

    // 0x1816d561b: mov r11, qword ptr [rbp - 0x80]
    r11 = v8282;

    // 0x1816d561f: mov rax, r11
    rax = v9842;

    // 0x1816d5622: xor rax, r9
    rax = v9844;

    // 0x1816d5625: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8206;

    // 0x1816d562c: sub rsi, rax
    rsi = t187;

    // 0x1816d562f: mov rcx, r12
    rcx = v9655;

    // 0x1816d5636: mov r15, qword ptr [rbp - 0x70]
    r15 = v9602;

    // 0x1816d563a: or rcx, r15
    rcx = v9876;

    // 0x1816d5641: or r8, rcx
    r8 = v9878;

    // 0x1816d5644: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9211;

    // 0x1816d5648: or r8, rdi
    r8 = v9896;

    // 0x1816d564b: imul r8, rsi
    r8 = v9855;

    // 0x1816d564f: add r8, rax
    r8 = t188;

    // 0x1816d5652: mov rax, qword ptr [rbp - 0xa0]
    rax = v8219;

    // 0x1816d5659: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8269;

    // 0x1816d565d: sub rbx, rax
    rbx = t189;

    // 0x1816d5660: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8809;

    // 0x1816d5664: or rsi, qword ptr [rbp - 0x60]
    rsi = t190;

    // 0x1816d5668: imul rbx, rsi
    rbx = t191;

    // 0x1816d566c: add rax, rbx
    rax = t192;

    // 0x1816d566f: mov r9, qword ptr [rbp - 0x98]
    r9 = v8338;

    // 0x1816d5676: sub r9, rax
    r9 = t193;

    // 0x1816d5679: mov r10, rax
    r10 = v9949;

    // 0x1816d567c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9092;

    // 0x1816d5680: imul r9, rcx
    r9 = v9959;

    // 0x1816d5684: add rbx, r9
    rbx = t194;

    // 0x1816d5687: neg rbx
    rbx = t195;

    // 0x1816d568a: mov rax, rdi
    rax = v9903;

    // 0x1816d5691: mov r14, rbx
    r14 = v9983;

    // 0x1816d5694: mov edi, r11d
    rdi = t196;

    // 0x1816d5697: mov rbx, r11
    rbx = v9842;

    // 0x1816d569a: sub rdi, r10
    rdi = t197;

    // 0x1816d569d: sub rdi, r9
    rdi = t198;

    // 0x1816d56a0: sub rdi, rax
    rdi = v10012;

    // 0x1816d56a3: imul rdi, r15
    rdi = v10020;

    // 0x1816d56a7: add r9, r10
    r9 = t199;

    // 0x1816d56aa: sub r14, rax
    r14 = v9997;

    // 0x1816d56ad: add r9, rax
    r9 = v10032;

    // 0x1816d56b0: sub r14, rdi
    r14 = t200;

    // 0x1816d56b3: add r9, rdi
    r9 = t201;

    // 0x1816d56ba: add r9, r14
    r9 = v10064;

    // 0x1816d56bd: mov r15, r9
    r15 = v10076;

    // 0x1816d56c0: mov r12, qword ptr [rbp - 0x28]
    r12 = v8284;

    // 0x1816d56c4: mov r9, r12
    r9 = v10086;

    // 0x1816d56c7: and r9, r11
    r9 = t202;

    // 0x1816d56ca: add r9, r9
    r9 = t203;

    // 0x1816d56cd: lea rax, [r12 + r11]
    rax = t204;

    // 0x1816d56d1: mov rdi, rax
    rdi = v10105;

    // 0x1816d56d4: sub rax, r9
    rax = t205;

    // 0x1816d56d7: mov r10, r11
    r10 = v9842;

    // 0x1816d56da: mov r9, r11
    r9 = v9842;

    // 0x1816d56dd: shr rbx, 0x22
    rbx = t206;

    // 0x1816d56e1: mov r11, r12
    r11 = v10086;

    // 0x1816d56e4: shr r11, 0x22
    r11 = t207;

    // 0x1816d56e8: and r11d, ebx
    r11 = t208;

    // 0x1816d56f5: and r10, rbx
    r10 = t209;

    // 0x1816d56f8: and rdi, rbx
    rdi = t210;

    // 0x1816d56fb: mov r14, r12
    r14 = v10086;

    // 0x1816d56fe: shr r14, 0x23
    r14 = t211;

    // 0x1816d5702: shr r9, 0x23
    r9 = t212;

    // 0x1816d5709: adc r9d, r14d
    r9 = t213;

    // 0x1816d570c: and rax, rbx
    rax = t214;

    // 0x1816d5712: sbb r9d, r11d
    r9 = t215;

    // 0x1816d5715: shl r9, 0x23
    r9 = t216;

    // 0x1816d5719: or r9, rax
    r9 = t217;

    // 0x1816d571c: mov rax, r9
    rax = v10225;

    // 0x1816d571f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v8232;

    // 0x1816d5726: sub rax, rdi
    rax = t218;

    // 0x1816d5729: imul rax, rsi
    rax = t219;

    // 0x1816d572d: sub r13, rdi
    r13 = t220;

    // 0x1816d5730: sub r13, rax
    r13 = t221;

    // 0x1816d5733: mov r11, rcx
    r11 = v9969;

    // 0x1816d5736: imul r13, rcx
    r13 = v10256;

    // 0x1816d573a: add r13, rax
    r13 = t222;

    // 0x1816d573d: add rdi, r13
    rdi = t223;

    // 0x1816d5740: mov r14, qword ptr [rbp - 0x10]
    r14 = v9878;

    // 0x1816d5744: mov rax, r14
    rax = v10286;

    // 0x1816d5747: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9211;

    // 0x1816d574b: or rax, rcx
    rax = v10288;

    // 0x1816d574e: neg r13
    r13 = t224;

    // 0x1816d5751: imul r13, rax
    r13 = v10299;

    // 0x1816d5755: add r13, rdi
    r13 = t225;

    // 0x1816d5758: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8245;

    // 0x1816d575f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8323;

    // 0x1816d5766: sub r10, rdi
    r10 = t226;

    // 0x1816d5769: imul rsi, r10
    rsi = t227;

    // 0x1816d576d: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8353;

    // 0x1816d5777: add rdi, rsi
    rdi = t228;

    // 0x1816d577a: sub rbx, rsi
    rbx = t229;

    // 0x1816d577d: sub r10, rsi
    r10 = t230;

    // 0x1816d5780: imul rbx, r11
    rbx = v10353;

    // 0x1816d5784: add rdi, rbx
    rdi = t231;

    // 0x1816d5787: sub r10, rbx
    r10 = t232;

    // 0x1816d578a: imul r10, rax
    r10 = v10381;

    // 0x1816d578e: add r10, rdi
    r10 = t233;

    // 0x1816d5791: sub r12, r9
    r12 = t234;

    // 0x1816d5794: mov bl, byte ptr [rbp - 1]
    rbx = t235;

    // 0x1816d5799: mov rax, qword ptr [rbp - 0xa8]
    rax = v8742;

    // 0x1816d57a0: or rax, qword ptr [rbp - 0xb0]
    rax = t236;

    // 0x1816d57a7: mov rax, qword ptr [rbp - 0x48]
    rax = v7405;

    // 0x1816d57ab: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9794;

    // 0x1816d57c8: setne al
    rax = t237;

    // 0x1816d57cb: or al, bl
    rax = t237;

    // 0x1816d57cd: and al, dl
    rax = t238;

    // 0x1816d57cf: mov rdx, r14
    rdx = v10286;

    // 0x1816d57d5: movzx eax, al
    rax = t239;

    // 0x1816d57d8: or rdx, rax
    rdx = t240;

    // 0x1816d57db: or rdx, rcx
    rdx = v10515;

    // 0x1816d57de: mov rax, r12
    rax = v10401;

    // 0x1816d57e1: imul rax, rdx
    rax = t241;

    // 0x1816d57e5: add rax, r9
    rax = t242;

    // 0x1816d57ec: mov r8, qword ptr [rbp - 0x50]
    r8 = v8297;

    // 0x1816d57f0: mov rax, r8
    rax = v10554;

    // 0x1816d57f3: shr rax, 8
    rax = t243;

    // 0x1816d5801: and rdi, rax
    rdi = t244;

    // 0x1816d5804: and eax, 0xfffff000
    rax = t245;

    // 0x1816d5809: mov esi, r8d
    rsi = t246;

    // 0x1816d580c: shr esi, 8
    rsi = t247;

    // 0x1816d580f: and esi, 0xfff
    rsi = t248;

    // 0x1816d5815: or rsi, rax
    rsi = t249;

    // 0x1816d5818: or rdi, rsi
    rdi = t250;

    // 0x1816d581b: shl rsi, 0x28
    rsi = t251;

    // 0x1816d581f: movzx r8d, r8b
    r8 = t252;

    // 0x1816d5823: shl r8, 0x20
    r8 = t253;

    // 0x1816d5827: or r8, rsi
    r8 = t254;

    // 0x1816d582a: mov r10, qword ptr [rbp - 0x20]
    r10 = v8193;

    // 0x1816d582e: lea rax, [r8 + r10]
    rax = v10633;

    // 0x1816d5835: mov r9, rax
    r9 = v10642;

    // 0x1816d5838: sub rax, r8
    rax = v10642;

    // 0x1816d5845: mov r8, r10
    r8 = v10640;

    // 0x1816d584b: and r9, rsi
    r9 = t255;

    // 0x1816d5852: shr rdi, 1
    rdi = t256;

    // 0x1816d5855: mov ebx, edi
    rbx = t257;

    // 0x1816d585d: adc edi, r10d
    rdi = t258;

    // 0x1816d5860: and rax, rsi
    rax = t259;

    // 0x1816d5866: sbb edi, ebx
    rdi = t258;

    // 0x1816d5868: mov rbx, rdi
    rbx = v10735;

    // 0x1816d586b: shl rbx, 0x29
    rbx = t260;

    // 0x1816d586f: or rbx, rax
    rbx = t261;

    // 0x1816d5877: mov r15, rbx
    r15 = v10752;

    // 0x1816d587a: and r15, rax
    r15 = t262;

    // 0x1816d587d: shr rbx, 0x1f
    rbx = t263;

    // 0x1816d5881: and rbx, rax
    rbx = t264;

    // 0x1816d5884: imul r13, rbx, 0x68552011
    r13 = t265;

    // 0x1816d588b: mov r14, r13
    r14 = v10784;

    // 0x1816d588e: shl r14, 0x1f
    r14 = t266;

    // 0x1816d5892: imul r10, r15, 0x68552011
    r10 = t267;

    // 0x1816d5899: add r14, r10
    r14 = t268;

    // 0x1816d589c: imul rax, r15, 0xe97c00c
    rax = t269;

    // 0x1816d58a3: mov r11, rax
    r11 = v10809;

    // 0x1816d58a6: shl r11, 0x1f
    r11 = t270;

    // 0x1816d58aa: add r11, r14
    r11 = t271;

    // 0x1816d58b7: and r12, r11
    r12 = t272;

    // 0x1816d58ba: add r12, r12
    r12 = t273;

    // 0x1816d58c7: add r8, r11
    r8 = t274;

    // 0x1816d58ca: mov r9, r8
    r9 = v10849;

    // 0x1816d58cd: sub r8, r12
    r8 = t275;

    // 0x1816d58d0: mov r12d, r15d
    r12 = t276;

    // 0x1816d58d3: shl r12d, 0x1f
    r12 = t277;

    // 0x1816d58d7: sub r12d, r15d
    r12 = t278;

    // 0x1816d58da: shr edi, 0x15
    rdi = t279;

    // 0x1816d58dd: and edi, 3
    rdi = t280;

    // 0x1816d58e0: imul edi, edi, 0x68552011
    rdi = t281;

    // 0x1816d58e6: add r12d, edi
    r12 = t282;

    // 0x1816d58e9: imul edi, ebx, 0xe97c00c
    rdi = t283;

    // 0x1816d58ef: add r12d, edi
    r12 = t284;

    // 0x1816d58f2: shr r13, 0x1f
    r13 = t285;

    // 0x1816d58f6: add r13d, r12d
    r13 = t286;

    // 0x1816d58f9: shr rax, 0x1f
    rax = t287;

    // 0x1816d58fd: add eax, r13d
    rax = t288;

    // 0x1816d590a: and r14, rbx
    r14 = t289;

    // 0x1816d590d: and rbx, r11
    rbx = t290;

    // 0x1816d5910: and r11, rsi
    r11 = t291;

    // 0x1816d5913: and r9, rsi
    r9 = t292;

    // 0x1816d5916: mov rdi, rbx
    rdi = v10972;

    // 0x1816d5919: shr rdi, 0x29
    rdi = t293;

    // 0x1816d5923: seta r15b
    r15 = t294;

    // 0x1816d592a: adc r15d, eax
    r15 = t295;

    // 0x1816d592d: shr rbx, 0x28
    rbx = t296;

    // 0x1816d5931: mov eax, r15d
    rax = t295;

    // 0x1816d5934: shl r15d, 0x16
    r15 = t297;

    // 0x1816d5938: or ebx, r15d
    rbx = t298;

    // 0x1816d593b: shl eax, 0x15
    rax = t299;

    // 0x1816d593e: and ebx, 0x415f93
    rbx = t300;

    // 0x1816d5947: adc edi, eax
    rdi = t301;

    // 0x1816d5949: and r8, rsi
    r8 = t302;

    // 0x1816d594f: sbb edi, ebx
    rdi = t303;

    // 0x1816d5951: mov r12, qword ptr [rbp - 0x48]
    r12 = v7405;

    // 0x1816d5955: mov rax, qword ptr [rbp - 0x28]
    rax = v10535;

    // 0x1816d5961: add edi, 0x20afc9
    rdi = t304;

    // 0x1816d5967: shl rdi, 0x29
    rdi = t305;

    // 0x1816d596b: or rdi, r8
    rdi = t306;

    // 0x1816d596e: mov rax, qword ptr [rbp - 0xe8]
    rax = v7608;

    // 0x1816d5975: or rax, qword ptr [rbp - 0x88]
    rax = v9817;

    // 0x1816d597c: or rax, qword ptr [rbp - 0x30]
    rax = v9655;

    // 0x1816d5980: mov rsi, rax
    rsi = v11165;

    // 0x1816d5983: mov r8, qword ptr [rbp - 0x50]
    r8 = v8297;

    // 0x1816d5987: mov rax, r8
    rax = v11174;

    // 0x1816d598a: sub rax, rdi
    rax = t307;

    // 0x1816d5991: add rax, rdi
    rax = v11149;

    // 0x1816d599c: mov eax, r8d
    rax = t308;

    // 0x1816d599f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8310;

    // 0x1816d59a6: sub rsi, rax
    rsi = t309;

    // 0x1816d59a9: imul rsi, rdx
    rsi = t310;

    // 0x1816d59ad: add rsi, rax
    rsi = t311;

    // 0x1816d59c6: add rax, qword ptr [rbp - 0xd8]
    rax = t312;

    // 0x1816d59df: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8605;

    // 0x1816d59e3: imul rax, rdx
    rax = v11274;

    // 0x1816d59f8: imul r8, rdx
    r8 = v11284;

    // 0x1816d5a09: imul rdx, qword ptr [rbp - 0x58]
    rdx = t313;

    // 0x1816d5a0e: sub r8, rdx
    r8 = t314;

    // 0x1816d5a1b: add rsi, r8
    rsi = t315;

    // 0x1816d5a1e: imul rsi, qword ptr [rbp - 0x40]
    rsi = v11320;

    // 0x1816d5a23: sub r8, rsi
    r8 = t316;

    // 0x1816d5a30: add rdi, r8
    rdi = t317;

    // 0x1816d5a37: sub r8, rdi
    r8 = v11332;

    // 0x1816d5a3a: mov r9, r8
    r9 = v11354;

    // 0x1816d5a47: add r8, r9
    r8 = t318;

    // 0x1816d5a4a: imul r8, qword ptr [rbp - 0x10]
    r8 = v11366;

    // 0x1816d5a56: add rax, rdx
    rax = t319;

    // 0x1816d5a59: add rax, rsi
    rax = t320;

    // 0x1816d5a5c: add rax, rdi
    rax = v11394;

    // 0x1816d5a5f: add rax, r8
    rax = t321;

    // 0x1816d5a6c: add rcx, rax
    rcx = t322;

    // 0x1816d5a6f: add rcx, qword ptr [rbp - 0x18]
    rcx = t323;

    // 0x1816d5a7a: pop rbp
    rbp = v6525;

    // 0x1803f436c: mov rsp, r12
    rsp = v11118;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6783;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9916;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10084;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10311;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6674;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10393;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6495;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6723;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6979;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6505;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11120;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6515;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11190;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11226;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6775;

    // 0x1803f437c: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t324;
    *(uint8_t*)0x7fff001fee4e = t325;
    *(uint8_t*)0x7fff001fee4d = t326;
    *(uint8_t*)0x7fff001fee4c = t327;
    *(uint8_t*)0x7fff001fee4b = t328;
    *(uint8_t*)0x7fff001fee4a = t329;
    *(uint8_t*)0x7fff001fee49 = t330;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t331;
    *(uint8_t*)0x7fff001fee7e = t332;
    *(uint8_t*)0x7fff001fee7d = t333;
    *(uint8_t*)0x7fff001fee7c = t334;
    *(uint8_t*)0x7fff001fee7b = t335;
    *(uint8_t*)0x7fff001fee7a = t336;
    *(uint8_t*)0x7fff001fee79 = t337;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t338;
    *(uint8_t*)0x7fff001fee26 = t339;
    *(uint8_t*)0x7fff001fee25 = t340;
    *(uint8_t*)0x7fff001fee24 = t341;
    *(uint8_t*)0x7fff001fee23 = t342;
    *(uint8_t*)0x7fff001fee22 = t343;
    *(uint8_t*)0x7fff001fee21 = t344;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t345;
    *(uint8_t*)0x7fff001feebe = t346;
    *(uint8_t*)0x7fff001feebd = t347;
    *(uint8_t*)0x7fff001feebc = t348;
    *(uint8_t*)0x7fff001feebb = t349;
    *(uint8_t*)0x7fff001feeba = t350;
    *(uint8_t*)0x7fff001feeb9 = t351;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t352;
    *(uint8_t*)0x7fff001feec6 = t353;
    *(uint8_t*)0x7fff001feec5 = t354;
    *(uint8_t*)0x7fff001feec4 = t355;
    *(uint8_t*)0x7fff001feec3 = t356;
    *(uint8_t*)0x7fff001feec2 = t357;
    *(uint8_t*)0x7fff001feec1 = t358;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t359;
    *(uint8_t*)0x7fff001feee6 = t360;
    *(uint8_t*)0x7fff001feee5 = t361;
    *(uint8_t*)0x7fff001feee4 = t362;
    *(uint8_t*)0x7fff001feee3 = t363;
    *(uint8_t*)0x7fff001feee2 = t364;
    *(uint8_t*)0x7fff001feee1 = t365;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t366;
    *(uint8_t*)0x7fff001feefe = t367;
    *(uint8_t*)0x7fff001feefd = t368;
    *(uint8_t*)0x7fff001feefc = t369;
    *(uint8_t*)0x7fff001feefb = t370;
    *(uint8_t*)0x7fff001feefa = t371;
    *(uint8_t*)0x7fff001feef9 = t372;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t373;
    *(uint8_t*)0x7fff001fef0e = t374;
    *(uint8_t*)0x7fff001fef0d = t375;
    *(uint8_t*)0x7fff001fef0c = t376;
    *(uint8_t*)0x7fff001fef0b = t377;
    *(uint8_t*)0x7fff001fef0a = t378;
    *(uint8_t*)0x7fff001fef09 = t379;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t380;
    *(uint8_t*)0x7fff001fef36 = t381;
    *(uint8_t*)0x7fff001fef35 = t382;
    *(uint8_t*)0x7fff001fef34 = t383;
    *(uint8_t*)0x7fff001fef33 = t384;
    *(uint8_t*)0x7fff001fef32 = t385;
    *(uint8_t*)0x7fff001fef31 = t386;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t387;
    *(uint8_t*)0x7fff001fef66 = t388;
    *(uint8_t*)0x7fff001fef65 = t389;
    *(uint8_t*)0x7fff001fef64 = t390;
    *(uint8_t*)0x7fff001fef63 = t391;
    *(uint8_t*)0x7fff001fef62 = t392;
    *(uint8_t*)0x7fff001fef61 = t393;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t394;
    *(uint8_t*)0x7fff001fef7e = t395;
    *(uint8_t*)0x7fff001fef7d = t396;
    *(uint8_t*)0x7fff001fef7c = t397;
    *(uint8_t*)0x7fff001fef7b = t398;
    *(uint8_t*)0x7fff001fef7a = t399;
    *(uint8_t*)0x7fff001fef79 = t400;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t401;
    *(uint8_t*)0x7fff001fefbe = t402;
    *(uint8_t*)0x7fff001fefbd = t403;
    *(uint8_t*)0x7fff001fefbc = t404;
    *(uint8_t*)0x7fff001fefbb = t405;
    *(uint8_t*)0x7fff001fefba = t406;
    *(uint8_t*)0x7fff001fefb9 = t407;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803fb7e0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814dc9b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814dc9c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816c6b1f: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816c6b44: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x72c7f832b2d2da34;

    // 0x1816c6b47: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x1816c6b57: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2826;

    // 0x1816c6b5e: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1816c6ba2: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xff33571f;

    // 0x1816c6bbe: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816c6bf4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3029;

    // 0x1816c6c0e: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x9e;
    *(uint8_t*)0x7fff001fed3a = 0xa6;
    *(uint8_t*)0x7fff001fed39 = 0xe4;
    *(uint64_t*)0x7fff001fed38 = v3061;

    // 0x1816c6c15: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2895;

    // 0x1816c6c25: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xff335727;

    // 0x1816c6c3c: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816c6c6f: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2866;

    // 0x1816c6c7e: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2824;

    // 0x1816c6c82: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3223;

    // 0x1816c6c88: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x1816c6c9d: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x180;

    // 0x1816c6d9c: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3605;

    // 0x1816c6dee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d20b456078dc5b7;

    // 0x1816c6dfb: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3721;

    // 0x1816c6e16: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf5438deb0c65b7c0;

    // 0x1816c6edf: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t408;
    *(uint8_t*)0x7fff001fed56 = t409;
    *(uint8_t*)0x7fff001fed55 = t410;
    *(uint8_t*)0x7fff001fed54 = t411;
    *(uint8_t*)0x7fff001fed53 = t412;
    *(uint8_t*)0x7fff001fed52 = t413;
    *(uint8_t*)0x7fff001fed51 = t414;
    *(uint64_t*)0x7fff001fed50 = v3772;

    // 0x1816c6f1e: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4044;

    // 0x1816c6f68: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4134;

    // 0x1816c6f79: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t415;
    *(uint8_t*)0x7fff001fee1e = t416;
    *(uint8_t*)0x7fff001fee1d = t417;
    *(uint8_t*)0x7fff001fee1c = t418;
    *(uint8_t*)0x7fff001fee1b = t419;
    *(uint8_t*)0x7fff001fee1a = t420;
    *(uint8_t*)0x7fff001fee19 = t421;
    *(uint64_t*)0x7fff001fee18 = v4163;

    // 0x1816c6fa3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8fc892d560df35ad;

    // 0x1816c6fa9: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4230;

    // 0x1816c6fba: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8fc892d560df35ae;

    // 0x1816c707e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4467;

    // 0x1816c70c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa6050b905d376a2a;

    // 0x1816c70d8: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4574;

    // 0x1816c710b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4643;

    // 0x1816c7135: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4702;

    // 0x1816c7257: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t422;
    *(uint8_t*)0x7fff001fed8e = t423;
    *(uint8_t*)0x7fff001fed8d = t424;
    *(uint8_t*)0x7fff001fed8c = t425;
    *(uint8_t*)0x7fff001fed8b = t426;
    *(uint8_t*)0x7fff001fed8a = t427;
    *(uint8_t*)0x7fff001fed89 = t428;
    *(uint64_t*)0x7fff001fed88 = v5029;

    // 0x1816c7265: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t429;
    *(uint8_t*)0x7fff001fed76 = t430;
    *(uint8_t*)0x7fff001fed75 = t431;
    *(uint8_t*)0x7fff001fed74 = t432;
    *(uint8_t*)0x7fff001fed73 = t433;
    *(uint8_t*)0x7fff001fed72 = t434;
    *(uint8_t*)0x7fff001fed71 = t435;
    *(uint64_t*)0x7fff001fed70 = v5042;

    // 0x1816c7273: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t436;
    *(uint8_t*)0x7fff001fee26 = t437;
    *(uint8_t*)0x7fff001fee25 = t438;
    *(uint8_t*)0x7fff001fee24 = t439;
    *(uint8_t*)0x7fff001fee23 = t440;
    *(uint8_t*)0x7fff001fee22 = t441;
    *(uint8_t*)0x7fff001fee21 = t442;
    *(uint64_t*)0x7fff001fee20 = v5055;

    // 0x1816c727e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t443;
    *(uint8_t*)0x7fff001fed6e = t444;
    *(uint8_t*)0x7fff001fed6d = t445;
    *(uint8_t*)0x7fff001fed6c = t446;
    *(uint8_t*)0x7fff001fed6b = t447;
    *(uint8_t*)0x7fff001fed6a = t448;
    *(uint8_t*)0x7fff001fed69 = t449;
    *(uint64_t*)0x7fff001fed68 = v5068;

    // 0x1816c728c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t450;
    *(uint8_t*)0x7fff001fed7e = t451;
    *(uint8_t*)0x7fff001fed7d = t452;
    *(uint8_t*)0x7fff001fed7c = t453;
    *(uint8_t*)0x7fff001fed7b = t454;
    *(uint8_t*)0x7fff001fed7a = t455;
    *(uint8_t*)0x7fff001fed79 = t456;
    *(uint64_t*)0x7fff001fed78 = v5081;

    // 0x1816c729a: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5094;

    // 0x1816c72b0: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v5111;

    // 0x1816c72bf: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5126;

    // 0x1816c72c7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5139;

    // 0x1816c730a: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5231;

    // 0x1816c7331: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5287;

    // 0x1816c7357: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5338;

    // 0x1816c7373: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5377;

    // 0x1816c738d: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5412;

    // 0x1816c7395: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5430;

    // 0x1816c73d6: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v5473;

    // 0x1816c73f8: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5514;

    // 0x1816c7417: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v5549;

    // 0x1816c7425: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5580;

    // 0x1816c7470: mov qword ptr [rbx], r8
    *(uint64_t*)0x7fff001fee40 = v5690;

    // 0x1816c7476: mov qword ptr [rbx + 8], rax
    *(uint64_t*)0x7fff001fee48 = v5703;

    // 0x1816c748b: mov qword ptr [rbx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t457;
    *(uint8_t*)0x7fff001fee7e = t458;
    *(uint8_t*)0x7fff001fee7d = t459;
    *(uint8_t*)0x7fff001fee7c = t460;
    *(uint8_t*)0x7fff001fee7b = t461;
    *(uint8_t*)0x7fff001fee7a = t462;
    *(uint8_t*)0x7fff001fee79 = t463;
    *(uint64_t*)0x7fff001fee78 = v5736;

    // 0x1816c74e8: mov qword ptr [rbx + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t464;
    *(uint8_t*)0x7fff001feebe = t465;
    *(uint8_t*)0x7fff001feebd = t466;
    *(uint8_t*)0x7fff001feebc = t467;
    *(uint8_t*)0x7fff001feebb = t468;
    *(uint8_t*)0x7fff001feeba = t469;
    *(uint8_t*)0x7fff001feeb9 = t470;
    *(uint64_t*)0x7fff001feeb8 = v5871;

    // 0x1816c7552: mov qword ptr [rbx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t471;
    *(uint8_t*)0x7fff001feec6 = t472;
    *(uint8_t*)0x7fff001feec5 = t473;
    *(uint8_t*)0x7fff001feec4 = t474;
    *(uint8_t*)0x7fff001feec3 = t475;
    *(uint8_t*)0x7fff001feec2 = t476;
    *(uint8_t*)0x7fff001feec1 = t477;
    *(uint64_t*)0x7fff001feec0 = v6015;

    // 0x1816c756b: mov qword ptr [rbx + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t478;
    *(uint8_t*)0x7fff001feefe = t479;
    *(uint8_t*)0x7fff001feefd = t480;
    *(uint8_t*)0x7fff001feefc = t481;
    *(uint8_t*)0x7fff001feefb = t482;
    *(uint8_t*)0x7fff001feefa = t483;
    *(uint8_t*)0x7fff001feef9 = t484;
    *(uint64_t*)0x7fff001feef8 = v6050;

    // 0x1816c7583: mov qword ptr [rbx + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t485;
    *(uint8_t*)0x7fff001fef36 = t486;
    *(uint8_t*)0x7fff001fef35 = t487;
    *(uint8_t*)0x7fff001fef34 = t488;
    *(uint8_t*)0x7fff001fef33 = t489;
    *(uint8_t*)0x7fff001fef32 = t490;
    *(uint8_t*)0x7fff001fef31 = t491;
    *(uint64_t*)0x7fff001fef30 = v6083;

    // 0x1816c75e6: mov qword ptr [rbx + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v6191;

    // 0x1816c7618: mov qword ptr [rbx + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v6244;

    // 0x1816c763b: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6283;

    // 0x1816c7665: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6326;

    // 0x18000fc42: push rsi
    *(uint8_t*)0x7fff001feff7 = t492;
    *(uint8_t*)0x7fff001feff6 = t493;
    *(uint8_t*)0x7fff001feff5 = t494;
    *(uint8_t*)0x7fff001feff4 = t495;
    *(uint8_t*)0x7fff001feff3 = t496;
    *(uint8_t*)0x7fff001feff2 = t497;
    *(uint8_t*)0x7fff001feff1 = t498;
    *(uint64_t*)0x7fff001feff0 = v6511;

    // 0x18000fc43: push rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v6469;

    // 0x18000fc44: push rbx
    *(uint8_t*)0x7fff001fefe7 = t499;
    *(uint8_t*)0x7fff001fefe6 = t500;
    *(uint8_t*)0x7fff001fefe5 = t501;
    *(uint8_t*)0x7fff001fefe4 = t502;
    *(uint8_t*)0x7fff001fefe3 = t503;
    *(uint8_t*)0x7fff001fefe2 = t504;
    *(uint8_t*)0x7fff001fefe1 = t505;
    *(uint64_t*)0x7fff001fefe0 = v6503;

    // 0x18000fce3: test r10, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x18000fd16: cmp r10, rsi
    *(bytes<0>*)<sym> = t507;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6783;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t508;
    *(uint8_t*)0x7fff001fee36 = t509;
    *(uint8_t*)0x7fff001fee35 = t510;
    *(uint8_t*)0x7fff001fee34 = t511;
    *(uint8_t*)0x7fff001fee33 = t512;
    *(uint8_t*)0x7fff001fee32 = t513;
    *(uint8_t*)0x7fff001fee31 = t514;
    *(uint64_t*)0x7fff001fee30 = v6778;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t515;
    *(uint8_t*)0x7fff001fee2e = t516;
    *(uint8_t*)0x7fff001fee2d = t517;
    *(uint8_t*)0x7fff001fee2c = t518;
    *(uint8_t*)0x7fff001fee2b = t519;
    *(uint8_t*)0x7fff001fee2a = t520;
    *(uint8_t*)0x7fff001fee29 = t521;
    *(uint64_t*)0x7fff001fee28 = t121;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t522;
    *(uint8_t*)0x7fff001fee56 = t523;
    *(uint8_t*)0x7fff001fee55 = t524;
    *(uint8_t*)0x7fff001fee54 = t525;
    *(uint8_t*)0x7fff001fee53 = t526;
    *(uint8_t*)0x7fff001fee52 = t527;
    *(uint8_t*)0x7fff001fee51 = t521;
    *(uint64_t*)0x7fff001fee50 = v6841;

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
    *(uint8_t*)0x7fff001fee7f = t528;
    *(uint8_t*)0x7fff001fee7e = t529;
    *(uint8_t*)0x7fff001fee7d = t530;
    *(uint8_t*)0x7fff001fee7c = t531;
    *(uint8_t*)0x7fff001fee7b = t532;
    *(uint8_t*)0x7fff001fee7a = t533;
    *(uint8_t*)0x7fff001fee79 = t534;
    *(uint64_t*)0x7fff001fee78 = v6765;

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
    *(uint8_t*)0x7fff001fee2f = t508;
    *(uint8_t*)0x7fff001fee2e = t509;
    *(uint8_t*)0x7fff001fee2d = t510;
    *(uint8_t*)0x7fff001fee2c = t511;
    *(uint8_t*)0x7fff001fee2b = t512;
    *(uint8_t*)0x7fff001fee2a = t513;
    *(uint8_t*)0x7fff001fee29 = t514;
    *(uint64_t*)0x7fff001fee28 = v6855;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t535;
    *(uint8_t*)0x7fff001fee26 = t536;
    *(uint8_t*)0x7fff001fee25 = t537;
    *(uint8_t*)0x7fff001fee24 = t538;
    *(uint8_t*)0x7fff001fee23 = t539;
    *(uint8_t*)0x7fff001fee22 = t540;
    *(uint8_t*)0x7fff001fee21 = t541;
    *(uint64_t*)0x7fff001fee20 = v6780;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6966;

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
    *(uint8_t*)0x7fff001feebf = t542;
    *(uint8_t*)0x7fff001feebe = t543;
    *(uint8_t*)0x7fff001feebd = t544;
    *(uint8_t*)0x7fff001feebc = t545;
    *(uint8_t*)0x7fff001feebb = t546;
    *(uint8_t*)0x7fff001feeba = t547;
    *(uint8_t*)0x7fff001feeb9 = t548;
    *(uint64_t*)0x7fff001feeb8 = v6644;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t528;
    *(uint8_t*)0x7fff001feec6 = t529;
    *(uint8_t*)0x7fff001feec5 = t530;
    *(uint8_t*)0x7fff001feec4 = t531;
    *(uint8_t*)0x7fff001feec3 = t532;
    *(uint8_t*)0x7fff001feec2 = t533;
    *(uint8_t*)0x7fff001feec1 = t534;
    *(uint64_t*)0x7fff001feec0 = v6763;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t549;
    *(uint8_t*)0x7fff001feece = t550;
    *(uint8_t*)0x7fff001feecd = t551;
    *(uint8_t*)0x7fff001feecc = t552;
    *(uint8_t*)0x7fff001feecb = t553;
    *(uint8_t*)0x7fff001feeca = t554;
    *(uint8_t*)0x7fff001feec9 = t555;
    *(uint64_t*)0x7fff001feec8 = v6674;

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
    *(uint8_t*)0x7fff001feee7 = t556;
    *(uint8_t*)0x7fff001feee6 = t557;
    *(uint8_t*)0x7fff001feee5 = t558;
    *(uint8_t*)0x7fff001feee4 = t559;
    *(uint8_t*)0x7fff001feee3 = t560;
    *(uint8_t*)0x7fff001feee2 = t561;
    *(uint8_t*)0x7fff001feee1 = t562;
    *(uint64_t*)0x7fff001feee0 = v6491;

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
    *(uint8_t*)0x7fff001feeff = t563;
    *(uint8_t*)0x7fff001feefe = t564;
    *(uint8_t*)0x7fff001feefd = t565;
    *(uint8_t*)0x7fff001feefc = t566;
    *(uint8_t*)0x7fff001feefb = t567;
    *(uint8_t*)0x7fff001feefa = t568;
    *(uint8_t*)0x7fff001feef9 = t569;
    *(uint64_t*)0x7fff001feef8 = v6495;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t508;
    *(uint8_t*)0x7fff001fee36 = t509;
    *(uint8_t*)0x7fff001fee35 = t510;
    *(uint8_t*)0x7fff001fee34 = t511;
    *(uint8_t*)0x7fff001fee33 = t512;
    *(uint8_t*)0x7fff001fee32 = t513;
    *(uint8_t*)0x7fff001fee31 = t514;
    *(uint64_t*)0x7fff001fee30 = v6982;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7130;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t508;
    *(uint8_t*)0x7fff001fef0e = t509;
    *(uint8_t*)0x7fff001fef0d = t510;
    *(uint8_t*)0x7fff001fef0c = t511;
    *(uint8_t*)0x7fff001fef0b = t512;
    *(uint8_t*)0x7fff001fef0a = t513;
    *(uint8_t*)0x7fff001fef09 = t514;
    *(uint64_t*)0x7fff001fef08 = v6723;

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
    *(uint8_t*)0x7fff001fef37 = t570;
    *(uint8_t*)0x7fff001fef36 = t571;
    *(uint8_t*)0x7fff001fef35 = t572;
    *(uint8_t*)0x7fff001fef34 = t573;
    *(uint8_t*)0x7fff001fef33 = t574;
    *(uint8_t*)0x7fff001fef32 = t575;
    *(uint8_t*)0x7fff001fef31 = t576;
    *(uint64_t*)0x7fff001fef30 = v6979;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6505;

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
    *(uint8_t*)0x7fff001fef67 = t577;
    *(uint8_t*)0x7fff001fef66 = t578;
    *(uint8_t*)0x7fff001fef65 = t579;
    *(uint8_t*)0x7fff001fef64 = t580;
    *(uint8_t*)0x7fff001fef63 = t581;
    *(uint8_t*)0x7fff001fef62 = t582;
    *(uint8_t*)0x7fff001fef61 = t583;
    *(uint64_t*)0x7fff001fef60 = v6786;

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
    *(uint8_t*)0x7fff001fef7f = t584;
    *(uint8_t*)0x7fff001fef7e = t585;
    *(uint8_t*)0x7fff001fef7d = t586;
    *(uint8_t*)0x7fff001fef7c = t587;
    *(uint8_t*)0x7fff001fef7b = t588;
    *(uint8_t*)0x7fff001fef7a = t589;
    *(uint8_t*)0x7fff001fef79 = t590;
    *(uint64_t*)0x7fff001fef78 = v6515;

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
    *(uint8_t*)0x7fff001fefb7 = t508;
    *(uint8_t*)0x7fff001fefb6 = t509;
    *(uint8_t*)0x7fff001fefb5 = t510;
    *(uint8_t*)0x7fff001fefb4 = t511;
    *(uint8_t*)0x7fff001fefb3 = t512;
    *(uint8_t*)0x7fff001fefb2 = t513;
    *(uint8_t*)0x7fff001fefb1 = t514;
    *(uint64_t*)0x7fff001fefb0 = v7143;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t591;
    *(uint8_t*)0x7fff001fefbe = t592;
    *(uint8_t*)0x7fff001fefbd = t593;
    *(uint8_t*)0x7fff001fefbc = t594;
    *(uint8_t*)0x7fff001fefbb = t595;
    *(uint8_t*)0x7fff001fefba = t596;
    *(uint8_t*)0x7fff001fefb9 = t597;
    *(uint64_t*)0x7fff001fefb8 = v6525;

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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t598;
    *(uint8_t*)0x7fff001fefd6 = t599;
    *(uint8_t*)0x7fff001fefd5 = t600;
    *(uint8_t*)0x7fff001fefd4 = t601;
    *(uint8_t*)0x7fff001fefd3 = t602;
    *(uint8_t*)0x7fff001fefd2 = t603;
    *(uint8_t*)0x7fff001fefd1 = t604;
    *(uint64_t*)0x7fff001fefd0 = v6775;

    // 0x1803dc8e0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7409;

    // 0x180d83e13: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7442;

    // 0x180d83e21: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7461;

    // 0x180d83e36: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xc4;
    *(uint8_t*)0x7fff001fefe6 = 0x5c;
    *(uint8_t*)0x7fff001fefe5 = 0xc3;
    *(uint8_t*)0x7fff001fefe4 = 0xca;
    *(uint8_t*)0x7fff001fefe3 = 0xd;
    *(uint8_t*)0x7fff001fefe2 = 0xd0;
    *(uint8_t*)0x7fff001fefe1 = 0xd4;
    *(uint64_t*)0x7fff001fefe0 = v7476;

    // 0x1816d4e64: push rbp
    *(uint8_t*)0x7fff001fee37 = t591;
    *(uint8_t*)0x7fff001fee36 = t592;
    *(uint8_t*)0x7fff001fee35 = t593;
    *(uint8_t*)0x7fff001fee34 = t594;
    *(uint8_t*)0x7fff001fee33 = t595;
    *(uint8_t*)0x7fff001fee32 = t596;
    *(uint8_t*)0x7fff001fee31 = t597;
    *(uint64_t*)0x7fff001fee30 = v6525;

    // 0x1816d4e93: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v7537;

    // 0x1816d4eb9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7935194429f00f57;

    // 0x1816d4ec0: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7608;

    // 0x1816d4ed3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7935194429f00f58;

    // 0x1816d4edd: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7638;

    // 0x1816d4eed: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7f59fa36a1b27dda;

    // 0x1816d4ef4: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1816d4f03: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7f59fa36a1b27dd9;

    // 0x1816d4f0a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7696;

    // 0x1816d5099: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9cbf6492eebb7996;

    // 0x1816d50a0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xb9;
    *(uint8_t*)0x7fff001fedce = 0xef;
    *(uint8_t*)0x7fff001fedcd = 0x83;
    *(uint8_t*)0x7fff001fedcc = 0x96;
    *(uint8_t*)0x7fff001fedcb = 0x71;
    *(uint8_t*)0x7fff001fedca = 0x70;
    *(uint8_t*)0x7fff001fedc9 = 0x2b;
    *(uint64_t*)0x7fff001fedc8 = v8180;

    // 0x1816d50a9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8193;

    // 0x1816d50b2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t528;
    *(uint8_t*)0x7fff001feda6 = t529;
    *(uint8_t*)0x7fff001feda5 = t530;
    *(uint8_t*)0x7fff001feda4 = t531;
    *(uint8_t*)0x7fff001feda3 = t532;
    *(uint8_t*)0x7fff001feda2 = t533;
    *(uint8_t*)0x7fff001feda1 = t534;
    *(uint64_t*)0x7fff001feda0 = v8206;

    // 0x1816d50be: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t605;
    *(uint8_t*)0x7fff001fed96 = t606;
    *(uint8_t*)0x7fff001fed95 = t607;
    *(uint8_t*)0x7fff001fed94 = t608;
    *(uint8_t*)0x7fff001fed93 = t609;
    *(uint8_t*)0x7fff001fed92 = t610;
    *(uint8_t*)0x7fff001fed91 = t611;
    *(uint64_t*)0x7fff001fed90 = v8219;

    // 0x1816d50cd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t528;
    *(uint8_t*)0x7fff001fed7e = t529;
    *(uint8_t*)0x7fff001fed7d = t530;
    *(uint8_t*)0x7fff001fed7c = t531;
    *(uint8_t*)0x7fff001fed7b = t532;
    *(uint8_t*)0x7fff001fed7a = t533;
    *(uint8_t*)0x7fff001fed79 = t534;
    *(uint64_t*)0x7fff001fed78 = v8232;

    // 0x1816d50dc: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t612;
    *(uint8_t*)0x7fff001fed66 = t613;
    *(uint8_t*)0x7fff001fed65 = t614;
    *(uint8_t*)0x7fff001fed64 = t615;
    *(uint8_t*)0x7fff001fed63 = t616;
    *(uint8_t*)0x7fff001fed62 = t617;
    *(uint8_t*)0x7fff001fed61 = t618;
    *(uint64_t*)0x7fff001fed60 = v8245;

    // 0x1816d50e3: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v7405;

    // 0x1816d50ef: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t619;
    *(uint8_t*)0x7fff001fedbe = t620;
    *(uint8_t*)0x7fff001fedbd = t621;
    *(uint8_t*)0x7fff001fedbc = t622;
    *(uint8_t*)0x7fff001fedbb = t623;
    *(uint8_t*)0x7fff001fedba = t624;
    *(uint8_t*)0x7fff001fedb9 = t625;
    *(uint64_t*)0x7fff001fedb8 = v8269;

    // 0x1816d5103: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t626;
    *(uint8_t*)0x7fff001fee0e = t627;
    *(uint8_t*)0x7fff001fee0d = t628;
    *(uint8_t*)0x7fff001fee0c = t629;
    *(uint8_t*)0x7fff001fee0b = t630;
    *(uint8_t*)0x7fff001fee0a = t631;
    *(uint8_t*)0x7fff001fee09 = t632;
    *(uint64_t*)0x7fff001fee08 = v8284;

    // 0x1816d510f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t508;
    *(uint8_t*)0x7fff001fede6 = t509;
    *(uint8_t*)0x7fff001fede5 = t510;
    *(uint8_t*)0x7fff001fede4 = t511;
    *(uint8_t*)0x7fff001fede3 = t512;
    *(uint8_t*)0x7fff001fede2 = t513;
    *(uint8_t*)0x7fff001fede1 = t514;
    *(uint64_t*)0x7fff001fede0 = v8297;

    // 0x1816d511b: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t633;
    *(uint8_t*)0x7fff001fed56 = t634;
    *(uint8_t*)0x7fff001fed55 = t635;
    *(uint8_t*)0x7fff001fed54 = t636;
    *(uint8_t*)0x7fff001fed53 = t637;
    *(uint8_t*)0x7fff001fed52 = t638;
    *(uint8_t*)0x7fff001fed51 = t639;
    *(uint64_t*)0x7fff001fed50 = v8310;

    // 0x1816d512a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x7;
    *(uint8_t*)0x7fff001fed76 = 0xb1;
    *(uint8_t*)0x7fff001fed75 = 0x5;
    *(uint8_t*)0x7fff001fed74 = 0xad;
    *(uint8_t*)0x7fff001fed73 = 0xe2;
    *(uint8_t*)0x7fff001fed72 = 0xd1;
    *(uint8_t*)0x7fff001fed71 = 0xab;
    *(uint64_t*)0x7fff001fed70 = v8323;

    // 0x1816d513f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x9e;
    *(uint8_t*)0x7fff001fed9a = 0xa6;
    *(uint8_t*)0x7fff001fed99 = 0xe4;
    *(uint64_t*)0x7fff001fed98 = v8338;

    // 0x1816d5154: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x9e;
    *(uint8_t*)0x7fff001fed6a = 0xa6;
    *(uint8_t*)0x7fff001fed69 = 0xe4;
    *(uint64_t*)0x7fff001fed68 = v8353;

    // 0x1816d517f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x90b98e98836ceb3d;

    // 0x1816d5182: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816d5192: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x90b98e98836ceb3e;

    // 0x1816d5241: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8605;

    // 0x1816d5259: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t640;
    *(uint8_t*)0x7fff001fed86 = t641;
    *(uint8_t*)0x7fff001fed85 = t642;
    *(uint8_t*)0x7fff001fed84 = t643;
    *(uint8_t*)0x7fff001fed83 = t644;
    *(uint8_t*)0x7fff001fed82 = t645;
    *(uint8_t*)0x7fff001fed81 = t646;
    *(uint64_t*)0x7fff001fed80 = v8637;

    // 0x1816d5270: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t647;
    *(uint8_t*)0x7fff001fedb6 = t648;
    *(uint8_t*)0x7fff001fedb5 = t649;
    *(uint8_t*)0x7fff001fedb4 = t650;
    *(uint8_t*)0x7fff001fedb3 = t651;
    *(uint8_t*)0x7fff001fedb2 = t652;
    *(uint8_t*)0x7fff001fedb1 = t653;
    *(uint64_t*)0x7fff001fedb0 = v8282;

    // 0x1816d52a7: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t654;
    *(uint8_t*)0x7fff001fed8e = t655;
    *(uint8_t*)0x7fff001fed8d = t656;
    *(uint8_t*)0x7fff001fed8c = t657;
    *(uint8_t*)0x7fff001fed8b = t658;
    *(uint8_t*)0x7fff001fed8a = t659;
    *(uint8_t*)0x7fff001fed89 = t660;
    *(uint64_t*)0x7fff001fed88 = v8742;

    // 0x1816d52d9: movzx eax, al
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x1816d52dc: and r10d, eax
    *(bytes<0>*)<sym> = t663;

    // 0x1816d52df: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t664;
    *(uint8_t*)0x7fff001fedde = t665;
    *(uint8_t*)0x7fff001feddd = t666;
    *(uint8_t*)0x7fff001feddc = t667;
    *(uint8_t*)0x7fff001feddb = t668;
    *(uint8_t*)0x7fff001fedda = t669;
    *(uint8_t*)0x7fff001fedd9 = t670;
    *(uint64_t*)0x7fff001fedd8 = v8809;

    // 0x1816d52ed: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t671;
    *(uint8_t*)0x7fff001fed5e = t672;
    *(uint8_t*)0x7fff001fed5d = t673;
    *(uint8_t*)0x7fff001fed5c = t674;
    *(uint8_t*)0x7fff001fed5b = t675;
    *(uint8_t*)0x7fff001fed5a = t676;
    *(uint8_t*)0x7fff001fed59 = t677;
    *(uint64_t*)0x7fff001fed58 = v8838;

    // 0x1816d53c1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9092;

    // 0x1816d541a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x676380b3f4351469;

    // 0x1816d542e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9211;

    // 0x1816d5574: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9602;

    // 0x1816d5602: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t678;
    *(uint8_t*)0x7fff001fee1e = t679;
    *(uint8_t*)0x7fff001fee1d = t680;
    *(uint8_t*)0x7fff001fee1c = t681;
    *(uint8_t*)0x7fff001fee1b = t682;
    *(uint8_t*)0x7fff001fee1a = t683;
    *(uint8_t*)0x7fff001fee19 = t684;
    *(uint64_t*)0x7fff001fee18 = v9794;

    // 0x1816d5610: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9817;

    // 0x1816d5632: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9655;

    // 0x1816d563d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9878;

    // 0x1816d5694: mov edi, r11d
    *(bytes<0>*)<sym> = t685;

    // 0x1816d56e8: and r11d, ebx
    *(bytes<0>*)<sym> = t686;

    // 0x1816d5706: cmp rdi, r10
    *(bytes<0>*)<sym> = t687;

    // 0x1816d5709: adc r9d, r14d
    *(bytes<0>*)<sym> = t688;

    // 0x1816d570f: cmp rdi, rax
    *(bytes<0>*)<sym> = t689;

    // 0x1816d5712: sbb r9d, r11d
    *(bytes<0>*)<sym> = t690;

    // 0x1816d57af: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t691;
    *(uint8_t*)0x7fff001fee46 = t692;
    *(uint8_t*)0x7fff001fee45 = t693;
    *(uint8_t*)0x7fff001fee44 = t694;
    *(uint8_t*)0x7fff001fee43 = t695;
    *(uint8_t*)0x7fff001fee42 = t696;
    *(uint8_t*)0x7fff001fee41 = t697;
    *(uint64_t*)0x7fff001fee40 = v10429;

    // 0x1816d57b2: mov qword ptr [rax + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t698;
    *(uint8_t*)0x7fff001fee7e = t699;
    *(uint8_t*)0x7fff001fee7d = t700;
    *(uint8_t*)0x7fff001fee7c = t701;
    *(uint8_t*)0x7fff001fee7b = t702;
    *(uint8_t*)0x7fff001fee7a = t703;
    *(uint8_t*)0x7fff001fee79 = t704;
    *(uint64_t*)0x7fff001fee78 = v9916;

    // 0x1816d57b6: mov qword ptr [rax + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t705;
    *(uint8_t*)0x7fff001feebe = t706;
    *(uint8_t*)0x7fff001feebd = t707;
    *(uint8_t*)0x7fff001feebc = t708;
    *(uint8_t*)0x7fff001feebb = t709;
    *(uint8_t*)0x7fff001feeba = t710;
    *(uint8_t*)0x7fff001feeb9 = t711;
    *(uint64_t*)0x7fff001feeb8 = v10084;

    // 0x1816d57ba: mov qword ptr [rax + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t712;
    *(uint8_t*)0x7fff001feec6 = t713;
    *(uint8_t*)0x7fff001feec5 = t714;
    *(uint8_t*)0x7fff001feec4 = t715;
    *(uint8_t*)0x7fff001feec3 = t716;
    *(uint8_t*)0x7fff001feec2 = t717;
    *(uint8_t*)0x7fff001feec1 = t718;
    *(uint64_t*)0x7fff001feec0 = v10311;

    // 0x1816d57c1: mov qword ptr [rax + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t719;
    *(uint8_t*)0x7fff001feee6 = t720;
    *(uint8_t*)0x7fff001feee5 = t721;
    *(uint8_t*)0x7fff001feee4 = t722;
    *(uint8_t*)0x7fff001feee3 = t723;
    *(uint8_t*)0x7fff001feee2 = t724;
    *(uint8_t*)0x7fff001feee1 = t725;
    *(uint64_t*)0x7fff001feee0 = v10393;

    // 0x1816d57d5: movzx eax, al
    *(bytes<0>*)<sym> = t726;
    *(bytes<0>*)<sym> = t727;

    // 0x1816d57e8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t728;
    *(uint8_t*)0x7fff001fee0e = t729;
    *(uint8_t*)0x7fff001fee0d = t730;
    *(uint8_t*)0x7fff001fee0c = t731;
    *(uint8_t*)0x7fff001fee0b = t732;
    *(uint8_t*)0x7fff001fee0a = t733;
    *(uint8_t*)0x7fff001fee09 = t734;
    *(uint64_t*)0x7fff001fee08 = v10535;

    // 0x1816d5804: and eax, 0xfffff000
    *(bytes<0>*)<sym> = t735;

    // 0x1816d5809: mov esi, r8d
    *(bytes<0>*)<sym> = t736;

    // 0x1816d580c: shr esi, 8
    *(bytes<0>*)<sym> = t737;

    // 0x1816d580f: and esi, 0xfff
    *(bytes<0>*)<sym> = t738;

    // 0x1816d581f: movzx r8d, r8b
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x1816d5855: mov ebx, edi
    *(bytes<0>*)<sym> = t741;

    // 0x1816d585a: cmp r9, r8
    *(bytes<0>*)<sym> = v10672;

    // 0x1816d585d: adc edi, r10d
    *(bytes<0>*)<sym> = t742;

    // 0x1816d5863: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816d58d0: mov r12d, r15d
    *(bytes<0>*)<sym> = t743;

    // 0x1816d58d3: shl r12d, 0x1f
    *(bytes<0>*)<sym> = t744;

    // 0x1816d58d7: sub r12d, r15d
    *(bytes<0>*)<sym> = t745;

    // 0x1816d58da: shr edi, 0x15
    *(bytes<0>*)<sym> = t746;

    // 0x1816d58dd: and edi, 3
    *(bytes<0>*)<sym> = t747;

    // 0x1816d58e0: imul edi, edi, 0x68552011
    *(bytes<0>*)<sym> = t748;

    // 0x1816d58e6: add r12d, edi
    *(bytes<0>*)<sym> = t749;

    // 0x1816d58e9: imul edi, ebx, 0xe97c00c
    *(bytes<0>*)<sym> = t750;

    // 0x1816d58ef: add r12d, edi
    *(bytes<0>*)<sym> = t751;

    // 0x1816d58f6: add r13d, r12d
    *(bytes<0>*)<sym> = t752;

    // 0x1816d58fd: add eax, r13d
    *(bytes<0>*)<sym> = t753;

    // 0x1816d5920: cmp r10, r14
    *(bytes<0>*)<sym> = t754;

    // 0x1816d5927: cmp rbx, r14
    *(bytes<0>*)<sym> = t755;

    // 0x1816d592a: adc r15d, eax
    *(bytes<0>*)<sym> = t756;

    // 0x1816d5934: shl r15d, 0x16
    *(bytes<0>*)<sym> = t757;

    // 0x1816d5938: or ebx, r15d
    *(bytes<0>*)<sym> = t758;

    // 0x1816d593b: shl eax, 0x15
    *(bytes<0>*)<sym> = t759;

    // 0x1816d593e: and ebx, 0x415f93
    *(bytes<0>*)<sym> = t760;

    // 0x1816d5944: cmp r9, r11
    *(bytes<0>*)<sym> = t761;

    // 0x1816d5947: adc edi, eax
    *(bytes<0>*)<sym> = t762;

    // 0x1816d594c: cmp r9, r8
    *(bytes<0>*)<sym> = t763;

    // 0x1816d594f: sbb edi, ebx
    *(bytes<0>*)<sym> = t764;

    // 0x1816d5959: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t765;
    *(uint8_t*)0x7fff001fef66 = t766;
    *(uint8_t*)0x7fff001fef65 = t767;
    *(uint8_t*)0x7fff001fef64 = t768;
    *(uint8_t*)0x7fff001fef63 = t769;
    *(uint8_t*)0x7fff001fef62 = t770;
    *(uint8_t*)0x7fff001fef61 = t771;
    *(uint64_t*)0x7fff001fef60 = v11120;

    // 0x1816d5961: add edi, 0x20afc9
    *(bytes<0>*)<sym> = t772;

    // 0x1816d5994: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t773;
    *(uint8_t*)0x7fff001fefb6 = t774;
    *(uint8_t*)0x7fff001fefb5 = t775;
    *(uint8_t*)0x7fff001fefb4 = t776;
    *(uint8_t*)0x7fff001fefb3 = t777;
    *(uint8_t*)0x7fff001fefb2 = t778;
    *(uint8_t*)0x7fff001fefb1 = t779;
    *(uint64_t*)0x7fff001fefb0 = v11190;

    // 0x1816d599c: mov eax, r8d
    *(bytes<0>*)<sym> = t736;

    // 0x1816d59b0: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t780;
    *(uint8_t*)0x7fff001fefbe = t781;
    *(uint8_t*)0x7fff001fefbd = t782;
    *(uint8_t*)0x7fff001fefbc = t783;
    *(uint8_t*)0x7fff001fefbb = t784;
    *(uint8_t*)0x7fff001fefba = t785;
    *(uint8_t*)0x7fff001fefb9 = t786;
    *(uint64_t*)0x7fff001fefb8 = v11226;

    // 0x1816d59cd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t787;
    *(uint8_t*)0x7fff001fefde = t788;
    *(uint8_t*)0x7fff001fefdd = t789;
    *(uint8_t*)0x7fff001fefdc = t790;
    *(uint8_t*)0x7fff001fefdb = t791;
    *(uint8_t*)0x7fff001fefda = t792;
    *(uint8_t*)0x7fff001fefd9 = t793;
    *(uint64_t*)0x7fff001fefd8 = v11255;

    // 0x1803f436f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x1803f4374;

    // 0x1803f437c: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x1803f437e;

    // 0x415f93bcff928493: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t794;
    *(uint8_t*)0x415f93bcff928493 = t794;

    // 0x415f93bcff928495: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t795;
    *(uint8_t*)0x415f93bcff928493 = t795;

    // 0x415f93bcff928497: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t796;
    *(uint8_t*)0x415f93bcff928493 = t796;

    // 0x415f93bcff928499: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t797;
    *(uint8_t*)0x415f93bcff928493 = t797;

    // 0x415f93bcff92849b: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t798;
    *(uint8_t*)0x415f93bcff928493 = t798;

    // 0x415f93bcff92849d: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t799;
    *(uint8_t*)0x415f93bcff928493 = t799;

    // 0x415f93bcff92849f: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t800;
    *(uint8_t*)0x415f93bcff928493 = t800;

    // 0x415f93bcff9284a1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t801;
    *(uint8_t*)0x415f93bcff928493 = t801;

    // 0x415f93bcff9284a3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t802;
    *(uint8_t*)0x415f93bcff928493 = t802;

    // 0x415f93bcff9284a5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t803;
    *(uint8_t*)0x415f93bcff928493 = t803;

    // 0x415f93bcff9284a7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t804;
    *(uint8_t*)0x415f93bcff928493 = t804;

    // 0x415f93bcff9284a9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t805;
    *(uint8_t*)0x415f93bcff928493 = t805;

    // 0x415f93bcff9284ab: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t806;
    *(uint8_t*)0x415f93bcff928493 = t806;

    // 0x415f93bcff9284ad: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t807;
    *(uint8_t*)0x415f93bcff928493 = t807;

    // 0x415f93bcff9284af: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t808;
    *(uint8_t*)0x415f93bcff928493 = t808;

    // 0x415f93bcff9284b1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t809;
    *(uint8_t*)0x415f93bcff928493 = t809;

    // 0x415f93bcff9284b3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t810;
    *(uint8_t*)0x415f93bcff928493 = t810;

    // 0x415f93bcff9284b5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t811;
    *(uint8_t*)0x415f93bcff928493 = t811;

    // 0x415f93bcff9284b7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t812;
    *(uint8_t*)0x415f93bcff928493 = t812;

    // 0x415f93bcff9284b9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t813;
    *(uint8_t*)0x415f93bcff928493 = t813;

    // 0x415f93bcff9284bb: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t814;
    *(uint8_t*)0x415f93bcff928493 = t814;

    // 0x415f93bcff9284bd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t815;
    *(uint8_t*)0x415f93bcff928493 = t815;

    // 0x415f93bcff9284bf: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t816;
    *(uint8_t*)0x415f93bcff928493 = t816;

    // 0x415f93bcff9284c1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t817;
    *(uint8_t*)0x415f93bcff928493 = t817;

    // 0x415f93bcff9284c3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t818;
    *(uint8_t*)0x415f93bcff928493 = t818;

    // 0x415f93bcff9284c5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t819;
    *(uint8_t*)0x415f93bcff928493 = t819;

    // 0x415f93bcff9284c7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t820;
    *(uint8_t*)0x415f93bcff928493 = t820;

    // 0x415f93bcff9284c9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t821;
    *(uint8_t*)0x415f93bcff928493 = t821;

    // 0x415f93bcff9284cb: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t822;
    *(uint8_t*)0x415f93bcff928493 = t822;

    // 0x415f93bcff9284cd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t823;
    *(uint8_t*)0x415f93bcff928493 = t823;

    // 0x415f93bcff9284cf: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t824;
    *(uint8_t*)0x415f93bcff928493 = t824;

    // 0x415f93bcff9284d1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t825;
    *(uint8_t*)0x415f93bcff928493 = t825;

    // 0x415f93bcff9284d3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t826;
    *(uint8_t*)0x415f93bcff928493 = t826;

    // 0x415f93bcff9284d5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t827;
    *(uint8_t*)0x415f93bcff928493 = t827;

    // 0x415f93bcff9284d7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t828;
    *(uint8_t*)0x415f93bcff928493 = t828;

    // 0x415f93bcff9284d9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t829;
    *(uint8_t*)0x415f93bcff928493 = t829;

    // 0x415f93bcff9284db: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t830;
    *(uint8_t*)0x415f93bcff928493 = t830;

    // 0x415f93bcff9284dd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t831;
    *(uint8_t*)0x415f93bcff928493 = t831;

    // 0x415f93bcff9284df: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t832;
    *(uint8_t*)0x415f93bcff928493 = t832;

    // 0x415f93bcff9284e1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t833;
    *(uint8_t*)0x415f93bcff928493 = t833;

    // 0x415f93bcff9284e3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t834;
    *(uint8_t*)0x415f93bcff928493 = t834;
```
