# Devirtualized pseudocode — chain bdll_1803a5cf3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a5cf3` |
| seed | `0x1d27a225c0db046` |
| insns_emulated | `4114` |
| expected_insns | `1665` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xab9caf17ef6f5ac2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1580 |
| raw mem_writes | 6489 |
| stmts after lifting | 3475 |
| constant-only writes before fold | 1695 |
| constant-only writes after fold  | 1695 |
| byte-stores coalesced | 187 |
| stmts killed by DCE | 1163 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x895f3f7fbe3487e0
   rdx = 0x20
   r12 = 0x895f3f7fbe3487e0
   r13 = 0xab9caf17ef6f4880
   rsp = 0x7fff001fef58
   rip = 0xab9caf17ef6f5ac4
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2805)
    t2 = concat(extract<63:8>(v2055), 0x0)
    t3 = concat(extract<63:8>(v2247), 0x1)
    t4 = (v3385 - v3350)
    t5 = (v3395 + v3387)
    t6 = zext<?>(v3405)
    t7 = concat(extract<63:8>(v3406), 0x0)
    t8 = (v3350 + v3119)
    t9 = (v2811 - v3528)
   t10 = (v3543 + v3535)
   t11 = (v3528 + v3119)
   t12 = (v3616 ^ v3614)
   t13 = (v3618 * v3614)
   t14 = (v3629 >> 0x3c)
   t15 = (v3638 >> 0x20)
   t16 = (v3640 >> (zext<64>(extract<7:0>(v3631)) & 0x3f))
   t17 = (v3647 ^ v3625)
   t18 = (v3663 ^ v3661)
   t19 = (v3665 * v3661)
   t20 = (v3676 >> 0x3c)
   t21 = (v3685 >> 0x20)
   t22 = (v3687 >> (zext<64>(extract<7:0>(v3678)) & 0x3f))
   t23 = (v3654 * v3614)
   t24 = (v3694 ^ v3672)
   t25 = (v3705 * v3661)
   t26 = (v3712 ^ v3701)
   t27 = (v3725 ^ v3723)
   t28 = (v3727 * v3723)
   t29 = (v3738 >> 0x3c)
   t30 = (v3747 >> 0x20)
   t31 = (v3749 >> (zext<64>(extract<7:0>(v3740)) & 0x3f))
   t32 = (v3763 + v3716)
   t33 = (v3756 ^ v3734)
   t34 = (v3773 * v3723)
   t35 = (v3780 ^ v3701)
   t36 = (v3791 ^ v3784)
   t37 = (v3802 ^ v3800)
   t38 = (v3804 * v3800)
   t39 = (v3815 >> 0x3c)
   t40 = (v3824 >> 0x20)
   t41 = (v3826 >> (zext<64>(extract<7:0>(v3817)) & 0x3f))
   t42 = (v3833 ^ v3811)
   t43 = (v3840 * v3800)
   t44 = (v3847 ^ v3701)
   t45 = (v3858 ^ v3851)
   t46 = (v3860 | v3793)
   t47 = concat(0x0, ((v3879 == 1) ? 0x1 : 0x0))
   t48 = (v3885 ^ v3883)
   t49 = (v3887 * v3883)
   t50 = (v3898 >> 0x3c)
   t51 = (v3907 >> 0x20)
   t52 = (v3909 >> (zext<64>(extract<7:0>(v3900)) & 0x3f))
   t53 = (v3916 ^ v3894)
   t54 = (v3923 * v3883)
   t55 = (v3930 ^ v3701)
   t56 = concat(0x0, ((v3956 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4006)
   t58 = (v4007 * v3765)
   t59 = (v4080 - v4014)
   t60 = (v4082 + 0xa5db)
   t61 = (v4098 + v4014)
   t62 = (v4445 - v4437)
   t63 = (v4455 + v4447)
   t64 = (v4712 - v4509)
   t65 = (v4939 - v4509)
   t66 = (v4946 - v4739)
   t67 = (v4979 ^ v4975)
   t68 = (v4981 * v4975)
   t69 = (v4992 >> 0x3c)
   t70 = (v5001 >> 0x20)
   t71 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
   t72 = (v5017 + v4954)
   t73 = (v5010 ^ v4988)
   t74 = (v5027 * v4975)
   t75 = (v5040 ^ v5038)
   t76 = (v5042 * v5038)
   t77 = (v5053 >> 0x3c)
   t78 = (v5062 >> 0x20)
   t79 = (v5064 >> (zext<64>(extract<7:0>(v5055)) & 0x3f))
   t80 = (v5071 ^ v5049)
   t81 = (v5078 * v5038)
   t82 = (v5034 ^ v5085)
   t83 = (v5098 ^ v5096)
   t84 = (v5100 * v5096)
   t85 = (v5111 >> 0x3c)
   t86 = (v5120 >> 0x20)
   t87 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t88 = (v5136 ^ v5089)
   t89 = (v5129 ^ v5107)
   t90 = (v5145 * v5096)
   t91 = (v5152 ^ v5085)
   t92 = (v5163 ^ v5156)
   t93 = (v5165 | v5138)
   t94 = (v5181 ^ v5179)
   t95 = (v5183 * v5179)
   t96 = (v5194 >> 0x3c)
   t97 = (v5203 >> 0x20)
   t98 = (v5205 >> (zext<64>(extract<7:0>(v5196)) & 0x3f))
   t99 = (v5212 ^ v5190)
  t100 = (v5219 * v5179)
  t101 = (v5226 ^ v5085)
  t102 = (v5237 ^ v5230)
  t103 = (v5263 + v4509)
  t104 = (v5273 - v5265)
  t105 = (v5239 | v5172)
  t106 = concat(0x0, ((v5312 == 1) ? 0x1 : 0x0))
  t107 = (v4977 ^ v5327)
  t108 = (v5329 * v5327)
  t109 = (v5340 >> 0x3c)
  t110 = (v5349 >> 0x20)
  t111 = (v5351 >> (zext<64>(extract<7:0>(v5342)) & 0x3f))
  t112 = (v5358 ^ v5336)
  t113 = (v5365 * v5327)
  t114 = (v5372 ^ v5085)
  t115 = (v5383 - v4509)
  t116 = (v5385 - v4739)
  t117 = (v5417 + v5409)
  t118 = (v5265 + v2985)
  t119 = (v5443 + v5435)
  t120 = zext<?>(v5453)
  t121 = (v5589 ^ v3039)
  t122 = (v5597 - v5604)
  t123 = (v5620 * v5604)
  t124 = (v5622 - v5616)
  t125 = (v5648 * v5604)
  t126 = (v5640 + v5604)
  t127 = (v5650 - v5640)
  t128 = -(v5640)
  t129 = (v5654 + v5681)
  t130 = (v5665 - v5681)
  t131 = (v5847 * v5849)
  t132 = (v5849 - v5822)
  t133 = (v5851 - v5822)
  t134 = (v5822 + v5881)
  t135 = (v5885 - v5881)
  t136 = (v5934 - v5936)
  t137 = (v5950 - v5936)
  t138 = (v5936 + v5946)
  t139 = (v5952 - v5946)
  t140 = (v5999 + v5960)
  t141 = (v6018 - v6020)
  t142 = (v6037 + v6020)
  t143 = zext<?>(v6132)
  t144 = concat(extract<63:8>(v6115), 0x0)
  t145 = concat(extract<63:8>(v6187), 0x1)
  t146 = concat(extract<63:8>(v6187), 0x0)
  t147 = (v5376 - v6344)
  t148 = (v6384 + v6376)
  t149 = (v6599 + v6174)
  t150 = (v6650 ^ v6756)
  t151 = (v6760 * v6756)
  t152 = (v6771 >> 0x3c)
  t153 = (v6780 >> 0x20)
  t154 = (v6782 >> (zext<64>(extract<7:0>(v6773)) & 0x3f))
  t155 = (v6798 ^ v6796)
  t156 = (v6800 * v6796)
  t157 = (v6811 >> 0x3c)
  t158 = (v6820 >> 0x20)
  t159 = (v6822 >> (zext<64>(extract<7:0>(v6813)) & 0x3f))
  t160 = (v6789 ^ v6767)
  t161 = (v6836 * v6756)
  t162 = (v6829 ^ v6807)
  t163 = (v6847 * v6796)
  t164 = (v6854 ^ v6843)
  t165 = (v6865 ^ v6858)
  t166 = (v6876 ^ v6874)
  t167 = (v6889 * v6874)
  t168 = (v6900 >> 0x3c)
  t169 = (v6909 >> 0x20)
  t170 = (v6911 >> (zext<64>(extract<7:0>(v6902)) & 0x3f))
  t171 = (v6918 ^ v6896)
  t172 = (v6925 * v6874)
  t173 = (v6945 ^ v6843)
  t174 = (v6969 ^ v6949)
  t175 = (v6978 & v6932)
  t176 = (v6971 | v6867)
  t177 = concat(0x0, ((v7072 == 1) ? 0x1 : 0x0))
  t178 = (v6758 ^ v7076)
  t179 = (v7078 * v7076)
  t180 = (v7089 >> 0x3c)
  t181 = (v7098 >> 0x20)
  t182 = (v7100 >> (zext<64>(extract<7:0>(v7091)) & 0x3f))
  t183 = (v7107 ^ v7085)
  t184 = (v7114 * v7076)
  t185 = (v7121 ^ v6956)
  t186 = concat(0x0, ((v7147 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7188)
  t188 = (v7196 * v7189)
  t189 = (v7213 * v7198)
  t190 = (v7215 - v7170)
  t191 = (v7227 + v7219)
  t192 = (v7219 + v6187)
  t193 = (v7267 * v7189)
  t194 = (v7269 + v2234)
  t195 = (v7453 | v7316)
  t196 = (v7451 + v7316)
  t197 = (v7462 - v7455)
  t198 = (v7476 * v7478)
  t199 = (v7495 * v7480)
  t200 = (v7497 - v7478)
  t201 = (v7383 + v7501)
  t202 = (v7556 >> 0x33)
  t203 = (v7576 * v7189)
  t204 = (v7593 * v7578)
  t205 = (v7595 - v7558)
  t206 = (v7385 + v7599)
  t207 = (v7650 & v7637)
  t208 = (v7466 & v7637)
  t209 = (v7316 >> 0x29)
  t210 = zext<?>(v7682)
  t211 = zext<?>(v7698)
  t212 = (v7468 & v7637)
  t213 = zext<?>(v7722)
  t214 = (v7723 << 0x29)
  t215 = (v7731 | v7707)
  t216 = (v7771 - v7773)
  t217 = (v7923 - v7769)
  t218 = (v8288 ^ v8275)
  t219 = (v8290 * v8275)
  t220 = (v8301 >> 0x3c)
  t221 = (v8310 >> 0x20)
  t222 = (v8312 >> (zext<64>(extract<7:0>(v8303)) & 0x3f))
  t223 = (v8319 ^ v8297)
  t224 = (v8340 * v8275)
  t225 = (v8351 ^ v6843)
  t226 = (v8562 + v8402)
  t227 = (v8564 * v7189)
  t228 = (v8598 - v8572)
  t229 = (v8782 - v8789)
  t230 = (v8805 + v8797)
  t231 = (v9027 - v8861)
  t232 = (v9213 - v8861)
  t233 = (v9236 + v9228)
  t234 = (v9250 ^ v9246)
  t235 = (v9252 * v9246)
  t236 = (v9263 >> 0x3c)
  t237 = (v9272 >> 0x20)
  t238 = (v9274 >> (zext<64>(extract<7:0>(v9265)) & 0x3f))
  t239 = (v9281 ^ v9259)
  t240 = (v9297 ^ v9295)
  t241 = (v9301 * v9295)
  t242 = (v9312 >> 0x3c)
  t243 = (v9321 >> 0x20)
  t244 = (v9323 >> (zext<64>(extract<7:0>(v9314)) & 0x3f))
  t245 = (v9288 * v9246)
  t246 = (v9330 ^ v9308)
  t247 = (v9341 * v9295)
  t248 = (v9348 ^ v9337)
  t249 = (v9361 ^ v9359)
  t250 = (v9363 * v9359)
  t251 = (v9374 >> 0x3c)
  t252 = (v9383 >> 0x20)
  t253 = (v9385 >> (zext<64>(extract<7:0>(v9376)) & 0x3f))
  t254 = (v9399 ^ v9352)
  t255 = (v9392 ^ v9370)
  t256 = (v9408 * v9359)
  t257 = (v9415 ^ v9337)
  t258 = (v9426 ^ v9419)
  t259 = (v9428 | v9401)
  t260 = (v9444 ^ v9442)
  t261 = (v9446 * v9442)
  t262 = (v9457 >> 0x3c)
  t263 = (v9466 >> 0x20)
  t264 = (v9468 >> (zext<64>(extract<7:0>(v9459)) & 0x3f))
  t265 = (v9475 ^ v9453)
  t266 = (v9482 * v9442)
  t267 = (v9489 ^ v9337)
  t268 = (v9500 ^ v9493)
  t269 = (v9534 - v9526)
  t270 = (v9502 | v9435)
  t271 = concat(0x0, ((v9573 == 1) ? 0x1 : 0x0))
  t272 = (v9577 * v7480)
  t273 = (v9579 + v9299)
  t274 = (v9583 ^ v9593)
  t275 = (v9595 * v9593)
  t276 = (v9606 >> 0x3c)
  t277 = (v9615 >> 0x20)
  t278 = (v9617 >> (zext<64>(extract<7:0>(v9608)) & 0x3f))
  t279 = (v9624 ^ v9602)
  t280 = (v9638 * v9593)
  t281 = (v9645 ^ v9337)
  t282 = (v9667 - v8861)
  t283 = (v9701 + v9693)
  t284 = (v9526 + v7303)
  t285 = (v9719 + v9742)
  t286 = (v9771 - v9773)
  t287 = (v9775 * v9830)
  t288 = (v9837 + v9773)
  t289 = (v9873 * v7198)
  t290 = (v9875 + v7170)
  t291 = (v9981 + v6652)
  t292 = (v9993 + v9983)
  t293 = (v9983 + v10015)
  t294 = (v10049 + v10041)
  t295 = (v10153 - v10157)
  t296 = (v10143 & v10179)
  t297 = (v10206 >> 0x25)
  t298 = (v10208 >> 0x24)
  t299 = zext<?>(v10248)
  t300 = (v10145 & v10257)
  t301 = (v10274 << 0x25)
  t302 = (v10282 | v10259)
  t303 = (v10296 - v10171)
  t304 = (v10310 - v10171)
  t305 = (v10467 * v10469)
  t306 = (v10471 + v10475)
  t307 = (v10460 + v10508)
  t308 = (v10581 + v10508)
  t309 = (v10662 * v10469)
  t310 = (v10668 * v10469)
  t311 = (v10664 + v10475)
  t312 = (v10670 - v10475)
  t313 = (v10702 + v10682)
  t314 = (v10401 + v10682)
  t315 = (v10682 + v6932)
  t316 = (v10807 - v10809)
  t317 = (v10811 * v9830)
  t318 = (v10819 + v10809)
  t319 = (v10862 * v10870)
  t320 = (v10850 + v10872)
  t321 = (v10690 + v10876)
  t322 = (v10892 - v10884)
  t323 = (v10902 + v10894)
  t324 = (v10912 - v10876)
  t325 = (v10936 + v10934)
  t326 = (v10872 + v7039)
  t327 = (v11066 - v10289)
  t328 = (v11076 + v10289)
  t329 = (v11099 - v11101)
  t330 = (v11101 + v11117)
  t331 = (v11135 - v11127)
  t332 = (v11147 + v11145)
  t333 = (v11180 + v11117)
  t334 = (v11182 + v9649)
  t335 = (v11209 * v10870)
  t336 = (v11215 + v11211)
  t337 = (v11237 + v11229)
  t338 = (v11268 + v11260)
  t339 = (v11290 + v11282)
  t340 = (v11292 + 0x1a2cc)
  t341 = (v11320 + v11312)
  t342 = (v11374 + v11366)
  t343 = (v11376 + v9752)
  t344 = (v11434 * v11604)
  t345 = (v11610 >> 0x20)
  t346 = (v11619 >> 0x3c)
  t347 = (v11612 >> (zext<64>(extract<7:0>(v11621)) & 0x3f))
  t348 = (v11628 ^ v11606)
  t349 = (v11646 * v11604)
  t350 = (v11653 ^ v11600)
  t351 = (v11446 << 0x33)
  t352 = (v11664 | v6991)
  t353 = concat(extract<63:8>(v11474), 0x1)
  t354 = (v11717 * v11657)
  t355 = (v11723 ^ v11600)
  t356 = (v11725 ^ v11719)
  t357 = zext<?>(v11739)
  t358 = (v11744 * v11657)
  t359 = (v11750 - v11746)
  t360 = (v11766 & v11715)
  t361 = (v11764 >> 0x27)
  t362 = extract<63:56>(v2059)
  t363 = extract<55:48>(v2059)
  t364 = extract<47:40>(v2059)
  t365 = extract<39:32>(v2059)
  t366 = extract<31:24>(v2059)
  t367 = extract<23:16>(v2059)
  t368 = extract<15:8>(v2059)
  t369 = extract<63:56>(v2050)
  t370 = extract<55:48>(v2050)
  t371 = extract<47:40>(v2050)
  t372 = extract<39:32>(v2050)
  t373 = extract<31:24>(v2050)
  t374 = extract<23:16>(v2050)
  t375 = extract<15:8>(v2050)
  t376 = extract<63:56>(v2056)
  t377 = extract<55:48>(v2056)
  t378 = extract<47:40>(v2056)
  t379 = extract<39:32>(v2056)
  t380 = extract<31:24>(v2056)
  t381 = extract<23:16>(v2056)
  t382 = extract<15:8>(v2056)
  t383 = extract<63:56>(v2048)
  t384 = extract<55:48>(v2048)
  t385 = extract<47:40>(v2048)
  t386 = extract<39:32>(v2048)
  t387 = extract<31:24>(v2048)
  t388 = extract<23:16>(v2048)
  t389 = extract<15:8>(v2048)
  t390 = extract<63:56>(v2049)
  t391 = extract<55:48>(v2049)
  t392 = extract<47:40>(v2049)
  t393 = extract<39:32>(v2049)
  t394 = extract<31:24>(v2049)
  t395 = extract<23:16>(v2049)
  t396 = extract<15:8>(v2049)
  t397 = extract<63:56>(v2055)
  t398 = extract<55:48>(v2055)
  t399 = extract<47:40>(v2055)
  t400 = extract<39:32>(v2055)
  t401 = extract<31:24>(v2055)
  t402 = extract<23:16>(v2055)
  t403 = extract<15:8>(v2055)
  t404 = extract<63:56>(v2054)
  t405 = extract<55:48>(v2054)
  t406 = extract<47:40>(v2054)
  t407 = extract<39:32>(v2054)
  t408 = extract<31:24>(v2054)
  t409 = extract<23:16>(v2054)
  t410 = extract<15:8>(v2054)
  t411 = extract<63:56>(v2051)
  t412 = extract<55:48>(v2051)
  t413 = extract<47:40>(v2051)
  t414 = extract<39:32>(v2051)
  t415 = extract<31:24>(v2051)
  t416 = extract<23:16>(v2051)
  t417 = extract<15:8>(v2051)
  t418 = extract<63:56>(v2247)
  t419 = extract<55:48>(v2247)
  t420 = extract<47:40>(v2247)
  t421 = extract<39:32>(v2247)
  t422 = extract<31:24>(v2247)
  t423 = extract<23:16>(v2247)
  t424 = extract<15:8>(v2247)
  t425 = extract<63:56>(v2058)
  t426 = extract<55:48>(v2058)
  t427 = extract<47:40>(v2058)
  t428 = extract<39:32>(v2058)
  t429 = extract<31:24>(v2058)
  t430 = extract<23:16>(v2058)
  t431 = extract<15:8>(v2058)
  t432 = extract<63:56>(v2053)
  t433 = extract<55:48>(v2053)
  t434 = extract<47:40>(v2053)
  t435 = extract<39:32>(v2053)
  t436 = extract<31:24>(v2053)
  t437 = extract<23:16>(v2053)
  t438 = extract<15:8>(v2053)
  t439 = extract<63:56>(v2057)
  t440 = extract<55:48>(v2057)
  t441 = extract<47:40>(v2057)
  t442 = extract<39:32>(v2057)
  t443 = extract<31:24>(v2057)
  t444 = extract<23:16>(v2057)
  t445 = extract<15:8>(v2057)
  t446 = extract<63:56>(v3000)
  t447 = extract<55:48>(v3000)
  t448 = extract<47:40>(v3000)
  t449 = extract<39:32>(v3000)
  t450 = extract<31:24>(v3000)
  t451 = extract<23:16>(v3000)
  t452 = extract<15:8>(v3000)
  t453 = extract<63:56>(v3013)
  t454 = extract<55:48>(v3013)
  t455 = extract<47:40>(v3013)
  t456 = extract<39:32>(v3013)
  t457 = extract<31:24>(v3013)
  t458 = extract<23:16>(v3013)
  t459 = extract<15:8>(v3013)
  t460 = extract<63:56>(v3026)
  t461 = extract<55:48>(v3026)
  t462 = extract<47:40>(v3026)
  t463 = extract<39:32>(v3026)
  t464 = extract<31:24>(v3026)
  t465 = extract<23:16>(v3026)
  t466 = extract<15:8>(v3026)
  t467 = extract<63:56>(v3039)
  t468 = extract<55:48>(v3039)
  t469 = extract<47:40>(v3039)
  t470 = extract<39:32>(v3039)
  t471 = extract<31:24>(v3039)
  t472 = extract<23:16>(v3039)
  t473 = extract<15:8>(v3039)
  t474 = extract<63:56>(v3052)
  t475 = extract<55:48>(v3052)
  t476 = extract<47:40>(v3052)
  t477 = extract<39:32>(v3052)
  t478 = extract<31:24>(v3052)
  t479 = extract<23:16>(v3052)
  t480 = extract<15:8>(v3052)
  t481 = extract<31:0>(v2831)
  t482 = extract<63:56>(v3119)
  t483 = extract<55:48>(v3119)
  t484 = extract<47:40>(v3119)
  t485 = extract<39:32>(v3119)
  t486 = extract<31:24>(v3119)
  t487 = extract<23:16>(v3119)
  t488 = extract<15:8>(v3119)
  t489 = extract<63:56>(v3565)
  t490 = extract<55:48>(v3565)
  t491 = extract<47:40>(v3565)
  t492 = extract<39:32>(v3565)
  t493 = extract<31:24>(v3565)
  t494 = extract<23:16>(v3565)
  t495 = extract<15:8>(v3565)
  t496 = (v3934 - v3941)
  t497 = (extract<31:0>(v3962) & extract<31:0>(v3881))
  t498 = extract<63:56>(v4739)
  t499 = extract<55:48>(v4739)
  t500 = extract<47:40>(v4739)
  t501 = extract<39:32>(v4739)
  t502 = extract<31:24>(v4739)
  t503 = extract<23:16>(v4739)
  t504 = extract<15:8>(v4739)
  t505 = extract<31:0>(v5314)
  t506 = extract<63:56>(v5469)
  t507 = extract<55:48>(v5469)
  t508 = extract<47:40>(v5469)
  t509 = extract<39:32>(v5469)
  t510 = extract<31:24>(v5469)
  t511 = extract<23:16>(v5469)
  t512 = extract<15:8>(v5469)
  t513 = extract<63:56>(v5563)
  t514 = extract<55:48>(v5563)
  t515 = extract<47:40>(v5563)
  t516 = extract<39:32>(v5563)
  t517 = extract<31:24>(v5563)
  t518 = extract<23:16>(v5563)
  t519 = extract<15:8>(v5563)
  t520 = (extract<31:0>(v6130) | 0x3d8de4df)
  t521 = extract<63:56>(v6174)
  t522 = extract<55:48>(v6174)
  t523 = extract<47:40>(v6174)
  t524 = extract<39:32>(v6174)
  t525 = extract<31:24>(v6174)
  t526 = extract<23:16>(v6174)
  t527 = extract<15:8>(v6174)
  t528 = extract<63:56>(v6187)
  t529 = extract<55:48>(v6187)
  t530 = extract<47:40>(v6187)
  t531 = extract<39:32>(v6187)
  t532 = extract<31:24>(v6187)
  t533 = extract<23:16>(v6187)
  t534 = extract<15:8>(v6187)
  t535 = extract<63:56>(v5705)
  t536 = extract<55:48>(v5705)
  t537 = extract<47:40>(v5705)
  t538 = extract<39:32>(v5705)
  t539 = extract<31:24>(v5705)
  t540 = extract<23:16>(v5705)
  t541 = extract<15:8>(v5705)
  t542 = extract<63:56>(v5924)
  t543 = extract<55:48>(v5924)
  t544 = extract<47:40>(v5924)
  t545 = extract<39:32>(v5924)
  t546 = extract<31:24>(v5924)
  t547 = extract<23:16>(v5924)
  t548 = extract<15:8>(v5924)
  t549 = extract<63:56>(v6003)
  t550 = extract<55:48>(v6003)
  t551 = extract<47:40>(v6003)
  t552 = extract<39:32>(v6003)
  t553 = extract<31:24>(v6003)
  t554 = extract<23:16>(v6003)
  t555 = extract<15:8>(v6003)
  t556 = extract<63:56>(v6041)
  t557 = extract<55:48>(v6041)
  t558 = extract<47:40>(v6041)
  t559 = extract<39:32>(v6041)
  t560 = extract<31:24>(v6041)
  t561 = extract<23:16>(v6041)
  t562 = extract<15:8>(v6041)
  t563 = extract<63:56>(v6065)
  t564 = extract<55:48>(v6065)
  t565 = extract<47:40>(v6065)
  t566 = extract<39:32>(v6065)
  t567 = extract<31:24>(v6065)
  t568 = extract<23:16>(v6065)
  t569 = extract<15:8>(v6065)
  t570 = extract<63:56>(v6623)
  t571 = extract<55:48>(v6623)
  t572 = extract<47:40>(v6623)
  t573 = extract<39:32>(v6623)
  t574 = extract<31:24>(v6623)
  t575 = extract<23:16>(v6623)
  t576 = extract<15:8>(v6623)
  t577 = extract<63:56>(v6758)
  t578 = extract<55:48>(v6758)
  t579 = extract<47:40>(v6758)
  t580 = extract<39:32>(v6758)
  t581 = extract<31:24>(v6758)
  t582 = extract<23:16>(v6758)
  t583 = extract<15:8>(v6758)
  t584 = extract<63:56>(v6932)
  t585 = extract<55:48>(v6932)
  t586 = extract<47:40>(v6932)
  t587 = extract<39:32>(v6932)
  t588 = extract<31:24>(v6932)
  t589 = extract<23:16>(v6932)
  t590 = extract<15:8>(v6932)
  t591 = extract<63:56>(v6843)
  t592 = extract<55:48>(v6843)
  t593 = extract<47:40>(v6843)
  t594 = extract<39:32>(v6843)
  t595 = extract<31:24>(v6843)
  t596 = extract<23:16>(v6843)
  t597 = extract<15:8>(v6843)
  t598 = extract<63:56>(v6991)
  t599 = extract<55:48>(v6991)
  t600 = extract<47:40>(v6991)
  t601 = extract<39:32>(v6991)
  t602 = extract<31:24>(v6991)
  t603 = extract<23:16>(v6991)
  t604 = extract<15:8>(v6991)
  t605 = (v7125 - v7132)
  t606 = (extract<31:0>(v7149) & extract<31:0>(v7074))
  t607 = extract<63:56>(v7198)
  t608 = extract<55:48>(v7198)
  t609 = extract<47:40>(v7198)
  t610 = extract<39:32>(v7198)
  t611 = extract<31:24>(v7198)
  t612 = extract<23:16>(v7198)
  t613 = extract<15:8>(v7198)
  t614 = extract<63:56>(v7229)
  t615 = extract<55:48>(v7229)
  t616 = extract<47:40>(v7229)
  t617 = extract<39:32>(v7229)
  t618 = extract<31:24>(v7229)
  t619 = extract<23:16>(v7229)
  t620 = extract<15:8>(v7229)
  t621 = extract<63:56>(v7248)
  t622 = extract<55:48>(v7248)
  t623 = extract<47:40>(v7248)
  t624 = extract<39:32>(v7248)
  t625 = extract<31:24>(v7248)
  t626 = extract<23:16>(v7248)
  t627 = extract<15:8>(v7248)
  t628 = extract<63:56>(v7189)
  t629 = extract<55:48>(v7189)
  t630 = extract<47:40>(v7189)
  t631 = extract<39:32>(v7189)
  t632 = extract<31:24>(v7188)
  t633 = extract<23:16>(v7188)
  t634 = extract<15:8>(v7188)
  t635 = extract<63:56>(v7284)
  t636 = extract<55:48>(v7284)
  t637 = extract<47:40>(v7284)
  t638 = extract<39:32>(v7284)
  t639 = extract<31:24>(v7284)
  t640 = extract<23:16>(v7284)
  t641 = extract<15:8>(v7284)
  t642 = extract<63:56>(v7303)
  t643 = extract<55:48>(v7303)
  t644 = extract<47:40>(v7303)
  t645 = extract<39:32>(v7303)
  t646 = extract<31:24>(v7303)
  t647 = extract<23:16>(v7303)
  t648 = extract<15:8>(v7303)
  t649 = extract<63:56>(v7318)
  t650 = extract<55:48>(v7318)
  t651 = extract<47:40>(v7318)
  t652 = extract<39:32>(v7318)
  t653 = extract<31:24>(v7318)
  t654 = extract<23:16>(v7318)
  t655 = extract<15:8>(v7318)
  t656 = extract<63:56>(v7331)
  t657 = extract<55:48>(v7331)
  t658 = extract<47:40>(v7331)
  t659 = extract<39:32>(v7331)
  t660 = extract<31:24>(v7331)
  t661 = extract<23:16>(v7331)
  t662 = extract<15:8>(v7331)
  t663 = extract<63:56>(v7344)
  t664 = extract<55:48>(v7344)
  t665 = extract<47:40>(v7344)
  t666 = extract<39:32>(v7344)
  t667 = extract<31:24>(v7344)
  t668 = extract<23:16>(v7344)
  t669 = extract<15:8>(v7344)
  t670 = extract<63:56>(v7370)
  t671 = extract<55:48>(v7370)
  t672 = extract<47:40>(v7370)
  t673 = extract<39:32>(v7370)
  t674 = extract<31:24>(v7370)
  t675 = extract<23:16>(v7370)
  t676 = extract<15:8>(v7370)
  t677 = extract<63:56>(v7480)
  t678 = extract<55:48>(v7480)
  t679 = extract<47:40>(v7480)
  t680 = extract<39:32>(v7480)
  t681 = extract<31:24>(v7480)
  t682 = extract<23:16>(v7480)
  t683 = extract<15:8>(v7480)
  t684 = extract<63:56>(v7501)
  t685 = extract<55:48>(v7501)
  t686 = extract<47:40>(v7501)
  t687 = extract<39:32>(v7501)
  t688 = extract<31:24>(v7501)
  t689 = extract<23:16>(v7501)
  t690 = extract<15:8>(v7501)
  t691 = extract<63:56>(v7520)
  t692 = extract<55:48>(v7520)
  t693 = extract<47:40>(v7520)
  t694 = extract<39:32>(v7520)
  t695 = extract<31:24>(v7520)
  t696 = extract<23:16>(v7520)
  t697 = extract<15:8>(v7520)
  t698 = extract<63:56>(v7558)
  t699 = extract<55:48>(v7558)
  t700 = extract<47:40>(v7558)
  t701 = extract<39:32>(v7558)
  t702 = extract<31:24>(v7558)
  t703 = extract<23:16>(v7558)
  t704 = extract<15:8>(v7558)
  t705 = extract<63:56>(v7578)
  t706 = extract<55:48>(v7578)
  t707 = extract<47:40>(v7578)
  t708 = extract<39:32>(v7578)
  t709 = extract<31:24>(v7578)
  t710 = extract<23:16>(v7578)
  t711 = extract<15:8>(v7578)
  t712 = extract<63:56>(v7599)
  t713 = extract<55:48>(v7599)
  t714 = extract<47:40>(v7599)
  t715 = extract<39:32>(v7599)
  t716 = extract<31:24>(v7599)
  t717 = extract<23:16>(v7599)
  t718 = extract<15:8>(v7599)
  t719 = extract<63:56>(v7618)
  t720 = extract<55:48>(v7618)
  t721 = extract<47:40>(v7618)
  t722 = extract<39:32>(v7618)
  t723 = extract<31:24>(v7618)
  t724 = extract<23:16>(v7618)
  t725 = extract<15:8>(v7618)
  t726 = extract<63:56>(v7316)
  t727 = extract<55:48>(v7316)
  t728 = extract<47:40>(v7316)
  t729 = extract<39:32>(v7316)
  t730 = extract<31:24>(v7316)
  t731 = extract<23:16>(v7316)
  t732 = extract<15:8>(v7316)
  t733 = (0x3f | extract<31:0>(v7666))
  t734 = (v7659 - v7652)
  t735 = ((0x3f + extract<31:0>(v7666)) + zext<?>(v7692))
  t736 = (v7659 - v7707)
  t737 = (v7698 - (v7682 + zext<?>(v7716)))
  t738 = extract<63:56>(v7738)
  t739 = extract<55:48>(v7738)
  t740 = extract<47:40>(v7738)
  t741 = extract<39:32>(v7738)
  t742 = extract<31:24>(v7738)
  t743 = extract<23:16>(v7738)
  t744 = extract<15:8>(v7738)
  t745 = extract<63:56>(v8395)
  t746 = extract<55:48>(v8395)
  t747 = extract<47:40>(v8395)
  t748 = extract<39:32>(v8395)
  t749 = extract<31:24>(v8395)
  t750 = extract<23:16>(v8395)
  t751 = extract<15:8>(v8395)
  t752 = extract<63:56>(v9649)
  t753 = extract<55:48>(v9649)
  t754 = extract<47:40>(v9649)
  t755 = extract<39:32>(v9649)
  t756 = extract<31:24>(v9649)
  t757 = extract<23:16>(v9649)
  t758 = extract<15:8>(v9649)
  t759 = extract<63:56>(v9752)
  t760 = extract<55:48>(v9752)
  t761 = extract<47:40>(v9752)
  t762 = extract<39:32>(v9752)
  t763 = extract<31:24>(v9752)
  t764 = extract<23:16>(v9752)
  t765 = extract<15:8>(v9752)
  t766 = extract<63:56>(v9841)
  t767 = extract<55:48>(v9841)
  t768 = extract<47:40>(v9841)
  t769 = extract<39:32>(v9841)
  t770 = extract<31:24>(v9841)
  t771 = extract<23:16>(v9841)
  t772 = extract<15:8>(v9841)
  t773 = extract<63:56>(v9951)
  t774 = extract<55:48>(v9951)
  t775 = extract<47:40>(v9951)
  t776 = extract<39:32>(v9951)
  t777 = extract<31:24>(v9951)
  t778 = extract<23:16>(v9951)
  t779 = extract<15:8>(v9951)
  t780 = extract<63:56>(v10101)
  t781 = extract<55:48>(v10101)
  t782 = extract<47:40>(v10101)
  t783 = extract<39:32>(v10101)
  t784 = extract<31:24>(v10101)
  t785 = extract<23:16>(v10101)
  t786 = extract<15:8>(v10101)
  t787 = (extract<31:0>(v10210) + zext<?>(v10242))
  t788 = extract<63:56>(v10340)
  t789 = extract<55:48>(v10340)
  t790 = extract<47:40>(v10340)
  t791 = extract<39:32>(v10340)
  t792 = extract<31:24>(v10340)
  t793 = extract<23:16>(v10340)
  t794 = extract<15:8>(v10340)
  t795 = extract<63:56>(v10435)
  t796 = extract<55:48>(v10435)
  t797 = extract<47:40>(v10435)
  t798 = extract<39:32>(v10435)
  t799 = extract<31:24>(v10435)
  t800 = extract<23:16>(v10435)
  t801 = extract<15:8>(v10435)
  t802 = extract<63:56>(v10643)
  t803 = extract<55:48>(v10643)
  t804 = extract<47:40>(v10643)
  t805 = extract<39:32>(v10643)
  t806 = extract<31:24>(v10643)
  t807 = extract<23:16>(v10643)
  t808 = extract<15:8>(v10643)
  t809 = extract<63:56>(v10788)
  t810 = extract<55:48>(v10788)
  t811 = extract<47:40>(v10788)
  t812 = extract<39:32>(v10788)
  t813 = extract<31:24>(v10788)
  t814 = extract<23:16>(v10788)
  t815 = extract<15:8>(v10788)
  t816 = extract<63:56>(v10823)
  t817 = extract<55:48>(v10823)
  t818 = extract<47:40>(v10823)
  t819 = extract<39:32>(v10823)
  t820 = extract<31:24>(v10823)
  t821 = extract<23:16>(v10823)
  t822 = extract<15:8>(v10823)
  t823 = extract<63:56>(v10994)
  t824 = extract<55:48>(v10994)
  t825 = extract<47:40>(v10994)
  t826 = extract<39:32>(v10994)
  t827 = extract<31:24>(v10994)
  t828 = extract<23:16>(v10994)
  t829 = extract<15:8>(v10994)
  t830 = extract<63:56>(v11080)
  t831 = extract<55:48>(v11080)
  t832 = extract<47:40>(v11080)
  t833 = extract<39:32>(v11080)
  t834 = extract<31:24>(v11080)
  t835 = extract<23:16>(v11080)
  t836 = extract<15:8>(v11080)
  t837 = extract<63:56>(v11161)
  t838 = extract<55:48>(v11161)
  t839 = extract<47:40>(v11161)
  t840 = extract<39:32>(v11161)
  t841 = extract<31:24>(v11161)
  t842 = extract<23:16>(v11161)
  t843 = extract<15:8>(v11161)
  t844 = extract<63:56>(v11190)
  t845 = extract<55:48>(v11190)
  t846 = extract<47:40>(v11190)
  t847 = extract<39:32>(v11190)
  t848 = extract<31:24>(v11190)
  t849 = extract<23:16>(v11190)
  t850 = extract<15:8>(v11190)
  t851 = extract<63:56>(v11440)
  t852 = extract<55:48>(v11440)
  t853 = extract<47:40>(v11440)
  t854 = extract<39:32>(v11440)
  t855 = extract<31:24>(v11440)
  t856 = extract<23:16>(v11440)
  t857 = extract<15:8>(v11440)
  t858 = extract<63:56>(v11444)
  t859 = extract<55:48>(v11444)
  t860 = extract<47:40>(v11444)
  t861 = extract<39:32>(v11444)
  t862 = extract<31:24>(v11444)
  t863 = extract<23:16>(v11444)
  t864 = extract<15:8>(v11444)
  t865 = extract<63:56>(v11464)
  t866 = extract<55:48>(v11464)
  t867 = extract<47:40>(v11464)
  t868 = extract<39:32>(v11464)
  t869 = extract<31:24>(v11464)
  t870 = extract<23:16>(v11464)
  t871 = extract<15:8>(v11464)
  t872 = extract<63:56>(v11454)
  t873 = extract<55:48>(v11454)
  t874 = extract<47:40>(v11454)
  t875 = extract<39:32>(v11454)
  t876 = extract<31:24>(v11454)
  t877 = extract<23:16>(v11454)
  t878 = extract<15:8>(v11454)
  t879 = extract<63:56>(v11460)
  t880 = extract<55:48>(v11460)
  t881 = extract<47:40>(v11460)
  t882 = extract<39:32>(v11460)
  t883 = extract<31:24>(v11460)
  t884 = extract<23:16>(v11460)
  t885 = extract<15:8>(v11460)
  t886 = extract<63:56>(v11418)
  t887 = extract<55:48>(v11418)
  t888 = extract<47:40>(v11418)
  t889 = extract<39:32>(v11418)
  t890 = extract<31:24>(v11418)
  t891 = extract<23:16>(v11418)
  t892 = extract<15:8>(v11418)
  t893 = extract<63:56>(v11474)
  t894 = extract<55:48>(v11474)
  t895 = extract<47:40>(v11474)
  t896 = extract<39:32>(v11474)
  t897 = extract<31:24>(v11474)
  t898 = extract<23:16>(v11474)
  t899 = extract<15:8>(v11474)
  t900 = extract<63:56>(v11452)
  t901 = extract<55:48>(v11452)
  t902 = extract<47:40>(v11452)
  t903 = extract<39:32>(v11452)
  t904 = extract<31:24>(v11452)
  t905 = extract<23:16>(v11452)
  t906 = extract<15:8>(v11452)
  t907 = extract<63:56>(v11424)
  t908 = extract<55:48>(v11424)
  t909 = extract<47:40>(v11424)
  t910 = extract<39:32>(v11424)
  t911 = extract<31:24>(v11424)
  t912 = extract<23:16>(v11424)
  t913 = extract<15:8>(v11424)
  t914 = extract<63:56>(v11671)
  t915 = extract<55:48>(v11671)
  t916 = extract<47:40>(v11671)
  t917 = extract<39:32>(v11671)
  t918 = extract<31:24>(v11671)
  t919 = extract<23:16>(v11671)
  t920 = extract<15:8>(v11671)
  t921 = extract<63:56>(v11600)
  t922 = extract<55:48>(v11600)
  t923 = extract<47:40>(v11600)
  t924 = extract<39:32>(v11600)
  t925 = extract<31:24>(v11600)
  t926 = extract<23:16>(v11600)
  t927 = extract<15:8>(v11600)
  t928 = (extract<31:0>(v11657) * 0xb7752ab)
  t929 = extract<7:0>(v11746)
  t930 = (0x2 * extract<7:0>(v11746))
  t931 = (0x3 * extract<7:0>(v11746))
  t932 = (0x4 * extract<7:0>(v11746))
  t933 = (0x5 * extract<7:0>(v11746))
  t934 = (0x6 * extract<7:0>(v11746))
  t935 = (0x7 * extract<7:0>(v11746))
  t936 = (0x8 * extract<7:0>(v11746))
  t937 = (0x9 * extract<7:0>(v11746))
  t938 = (0xa * extract<7:0>(v11746))
  t939 = (0xb * extract<7:0>(v11746))
  t940 = (0xc * extract<7:0>(v11746))
  t941 = (0xd * extract<7:0>(v11746))
  t942 = (0xe * extract<7:0>(v11746))
  t943 = (0xf * extract<7:0>(v11746))
  t944 = (0x10 * extract<7:0>(v11746))
  t945 = (0x11 * extract<7:0>(v11746))
  t946 = (0x12 * extract<7:0>(v11746))
  t947 = (0x13 * extract<7:0>(v11746))
  t948 = (0x14 * extract<7:0>(v11746))
  t949 = (0x15 * extract<7:0>(v11746))
  t950 = (0x16 * extract<7:0>(v11746))
  t951 = (0x17 * extract<7:0>(v11746))
  t952 = (0x18 * extract<7:0>(v11746))
  t953 = (0x19 * extract<7:0>(v11746))
  t954 = (0x1a * extract<7:0>(v11746))
  t955 = (0x1b * extract<7:0>(v11746))
  t956 = (0x1c * extract<7:0>(v11746))
  t957 = (0x1d * extract<7:0>(v11746))
  t958 = (0x1e * extract<7:0>(v11746))
  t959 = (0x1f * extract<7:0>(v11746))
  t960 = (0x20 * extract<7:0>(v11746))
  t961 = (0x21 * extract<7:0>(v11746))
  t962 = (0x22 * extract<7:0>(v11746))
  t963 = (0x23 * extract<7:0>(v11746))
  t964 = (0x24 * extract<7:0>(v11746))
  t965 = (0x25 * extract<7:0>(v11746))
  t966 = (0x26 * extract<7:0>(v11746))
  t967 = (0x27 * extract<7:0>(v11746))
  t968 = (0x28 * extract<7:0>(v11746))
  t969 = (0x29 * extract<7:0>(v11746))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18171c8a3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180178900: mov rbp, rsp
    rbp = v2783;

    // 0x18017890a: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x180178919: mov rcx, rdi
    rcx = v2807;

    // 0x18017891c: sub rcx, r14
    rcx = t1;

    // 0x18017891f: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x180178934: setb r15b
    r15 = t2;

    // 0x180178949: seta bl
    rbx = t3;

    // 0x180178974: mov rax, rsi
    rax = v2819;

    // 0x180178989: mov rsi, r8
    rsi = v2915;

    // 0x18017898c: imul rsi, rcx
    rsi = v2811;

    // 0x1801789b9: imul rdx, r9
    rdx = v2960;

    // 0x1801789c9: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1801789d1: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x1801789d6: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1801789e2: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1801789ee: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1801789fd: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180178a09: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180178a18: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180178a45: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x180178a58: mov r12, r14
    r12 = v2805;

    // 0x180178a66: mov rbx, r9
    rbx = v3117;

    // 0x180178a85: mov r14, rbx
    r14 = v3180;

    // 0x180178a8c: or rsi, r14
    rsi = v3125;

    // 0x180178a8f: mov r14, r9
    r14 = v3117;

    // 0x180178a96: mov r9, r14
    r9 = v3206;

    // 0x180178ac4: or rsi, r14
    rsi = v3266;

    // 0x180178ac7: mov r11, rdi
    r11 = v2807;

    // 0x180178acd: imul r11, r8
    r11 = v3282;

    // 0x180178af3: imul rsi, r8
    rsi = v3328;

    // 0x180178b1f: mov rdi, rcx
    rdi = v2811;

    // 0x180178b22: sub rdi, r8
    rdi = t4;

    // 0x180178b2f: add r10, rdi
    r10 = t5;

    // 0x180178b32: mov ebx, r15d
    rbx = t6;

    // 0x180178b35: or bl, r9b
    rbx = t7;

    // 0x180178b46: add r8, r12
    r8 = t8;

    // 0x180178b49: add r8, r10
    r8 = v3432;

    // 0x180178b8d: sub rcx, r11
    rcx = t9;

    // 0x180178b9a: add r10, rcx
    r10 = t10;

    // 0x180178ba1: add r11, r12
    r11 = t11;

    // 0x180178ba4: add r11, r10
    r11 = v3557;

    // 0x180178bd9: mov r11, r13
    r11 = v2998;

    // 0x180178bdc: xor r11, r10
    r11 = t12;

    // 0x180178bdf: imul r11, r10
    r11 = t13;

    // 0x180178be3: mov rcx, r11
    rcx = v3625;

    // 0x180178be6: shr rcx, 0x3c
    rcx = t14;

    // 0x180178bea: mov rdi, r11
    rdi = v3625;

    // 0x180178bed: shr rdi, 0x20
    rdi = t15;

    // 0x180178bf1: shr rdi, cl
    rdi = t16;

    // 0x180178bf4: xor rdi, r11
    rdi = t17;

    // 0x180178c01: mov r14, r13
    r14 = v2998;

    // 0x180178c04: xor r14, r11
    r14 = t18;

    // 0x180178c07: imul r14, r11
    r14 = t19;

    // 0x180178c0b: mov rcx, r14
    rcx = v3672;

    // 0x180178c0e: shr rcx, 0x3c
    rcx = t20;

    // 0x180178c12: mov rbx, r14
    rbx = v3672;

    // 0x180178c15: shr rbx, 0x20
    rbx = t21;

    // 0x180178c19: shr rbx, cl
    rbx = t22;

    // 0x180178c1c: imul rdi, r10
    rdi = t23;

    // 0x180178c20: xor rbx, r14
    rbx = t24;

    // 0x180178c23: imul rbx, r11
    rbx = t25;

    // 0x180178c27: xor rbx, rdi
    rbx = t26;

    // 0x180178c34: mov r14, r13
    r14 = v2998;

    // 0x180178c37: xor r14, r10
    r14 = t27;

    // 0x180178c3a: imul r14, r10
    r14 = t28;

    // 0x180178c3e: mov rcx, r14
    rcx = v3734;

    // 0x180178c41: shr rcx, 0x3c
    rcx = t29;

    // 0x180178c45: mov r15, r14
    r15 = v3734;

    // 0x180178c48: shr r15, 0x20
    r15 = t30;

    // 0x180178c4c: shr r15, cl
    r15 = t31;

    // 0x180178c59: add r11, rbx
    r11 = t32;

    // 0x180178c5c: xor r15, r14
    r15 = t33;

    // 0x180178c5f: imul r15, r10
    r15 = t34;

    // 0x180178c63: xor r15, rdi
    r15 = t35;

    // 0x180178c70: xor r10, r15
    r10 = t36;

    // 0x180178c7d: mov r14, r13
    r14 = v2998;

    // 0x180178c80: xor r14, rbx
    r14 = t37;

    // 0x180178c83: imul r14, rbx
    r14 = t38;

    // 0x180178c87: mov rcx, r14
    rcx = v3811;

    // 0x180178c8a: shr rcx, 0x3c
    rcx = t39;

    // 0x180178c8e: mov r15, r14
    r15 = v3811;

    // 0x180178c91: shr r15, 0x20
    r15 = t40;

    // 0x180178c95: shr r15, cl
    r15 = t41;

    // 0x180178c98: xor r15, r14
    r15 = t42;

    // 0x180178c9b: imul r15, rbx
    r15 = t43;

    // 0x180178c9f: xor r15, rdi
    r15 = t44;

    // 0x180178cac: xor rcx, r15
    rcx = t45;

    // 0x180178cb1: or rcx, r10
    rcx = t46;

    // 0x180178cb4: sete bl
    rbx = t47;

    // 0x180178cc1: mov r14, r13
    r14 = v2998;

    // 0x180178cc4: xor r14, r10
    r14 = t48;

    // 0x180178cc7: imul r14, r10
    r14 = t49;

    // 0x180178ccb: mov rcx, r14
    rcx = v3894;

    // 0x180178cce: shr rcx, 0x3c
    rcx = t50;

    // 0x180178cd2: mov r15, r14
    r15 = v3894;

    // 0x180178cd5: shr r15, 0x20
    r15 = t51;

    // 0x180178cd9: shr r15, cl
    r15 = t52;

    // 0x180178cdc: xor r15, r14
    r15 = t53;

    // 0x180178cdf: imul r15, r10
    r15 = t54;

    // 0x180178ce3: xor r15, rdi
    r15 = t55;

    // 0x180178d04: sete r10b
    r10 = t56;

    // 0x180178d12: mov rdi, rcx
    rdi = v3960;

    // 0x180178d15: mov r9, rcx
    r9 = v3960;

    // 0x180178d1f: mov rcx, rdi
    rcx = v3977;

    // 0x180178d26: mov r15, rdi
    r15 = v3977;

    // 0x180178d30: and r10d, ebx
    r10 = t57;

    // 0x180178d33: imul r10, r11
    r10 = t58;

    // 0x180178d48: mov rdi, r9
    rdi = v3968;

    // 0x180178d52: mov rcx, rdi
    rcx = v4040;

    // 0x180178d59: mov r11, rdi
    r11 = v4040;

    // 0x180178d74: sub rsi, r10
    rsi = t59;

    // 0x180178d77: add rsi, 0xa5db
    rsi = t60;

    // 0x180178d7e: imul rsi, qword ptr [rbp - 0x38]
    rsi = v4090;

    // 0x180178da9: mov rbx, r9
    rbx = v3968;

    // 0x180178db3: mov rcx, rbx
    rcx = v4149;

    // 0x180178dba: mov r14, rbx
    r14 = v4149;

    // 0x180178df7: mov r11, r9
    r11 = v3968;

    // 0x180178e08: mov rcx, r11
    rcx = v4256;

    // 0x180178e0f: mov r14, r11
    r14 = v4256;

    // 0x180178e4f: mov r11, rcx
    r11 = v4348;

    // 0x180178e60: mov rdi, r9
    rdi = v3968;

    // 0x180178e6a: mov rcx, rdi
    rcx = v4379;

    // 0x180178e71: mov r9, rdi
    r9 = v4379;

    // 0x180178e8c: add rsi, r10
    rsi = t61;

    // 0x180178e8f: mov rax, r9
    rax = v4419;

    // 0x180178e92: sub rax, rsi
    rax = t62;

    // 0x180178e9f: add r12, rax
    r12 = t63;

    // 0x180178eb0: mov r11, rdx
    r11 = v3065;

    // 0x180178eb3: xor r11, rax
    r11 = v4469;

    // 0x180178eba: mov rcx, r11
    rcx = v4480;

    // 0x180178ec1: mov r10, r11
    r10 = v4480;

    // 0x180178ecb: add r12, rsi
    r12 = v4437;

    // 0x180178edf: mov r11, rdx
    r11 = v3065;

    // 0x180178ee2: xor r11, rsi
    r11 = v4528;

    // 0x180178ee9: mov rcx, r11
    rcx = v4539;

    // 0x180178ef0: mov rax, r11
    rax = v4539;

    // 0x180178f11: mov r14, rcx
    r14 = v4588;

    // 0x180178f25: mov r10, rdx
    r10 = v3065;

    // 0x180178f28: xor r10, rsi
    r10 = v4608;

    // 0x180178f2f: mov rcx, r10
    rcx = v4619;

    // 0x180178f36: mov r11, r10
    r11 = v4619;

    // 0x180178f5e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2891;

    // 0x180178f7b: sub rsi, r12
    rsi = t64;

    // 0x180178f85: imul rsi, rcx
    rsi = v4714;

    // 0x180178f89: mov r9, rsi
    r9 = v4735;

    // 0x180178f8c: mov rcx, r14
    rcx = v4595;

    // 0x180178fa0: mov r15, rdx
    r15 = v3065;

    // 0x180178fa3: xor r15, r11
    r15 = v4752;

    // 0x180178faa: mov rcx, r15
    rcx = v4763;

    // 0x180178fb1: mov r14, r15
    r14 = v4763;

    // 0x180179007: mov rdi, rsi
    rdi = v4870;

    // 0x180179018: xor rdx, r10
    rdx = v4890;

    // 0x18017901f: mov rcx, rdx
    rcx = v4899;

    // 0x180179026: mov r8, rdx
    r8 = v4899;

    // 0x18017903a: sub r8, r12
    r8 = t65;

    // 0x18017903d: sub r8, r9
    r8 = t66;

    // 0x180179040: mov rax, r9
    rax = v4739;

    // 0x180179051: mov r9, r13
    r9 = v2998;

    // 0x180179054: mov r11, r13
    r11 = v2998;

    // 0x180179057: xor r11, r10
    r11 = t67;

    // 0x18017905a: imul r11, r10
    r11 = t68;

    // 0x18017905e: mov rcx, r11
    rcx = v4988;

    // 0x180179061: shr rcx, 0x3c
    rcx = t69;

    // 0x180179065: mov rdx, r11
    rdx = v4988;

    // 0x180179068: shr rdx, 0x20
    rdx = t70;

    // 0x18017906c: shr rdx, cl
    rdx = t71;

    // 0x180179079: add rsi, r8
    rsi = t72;

    // 0x18017907c: xor rdx, r11
    rdx = t73;

    // 0x18017907f: imul rdx, r10
    rdx = t74;

    // 0x18017908d: mov r10, r13
    r10 = v2998;

    // 0x180179090: xor r10, r8
    r10 = t75;

    // 0x180179093: imul r10, r8
    r10 = t76;

    // 0x180179097: mov rcx, r10
    rcx = v5049;

    // 0x18017909a: shr rcx, 0x3c
    rcx = t77;

    // 0x18017909e: mov r14, r10
    r14 = v5049;

    // 0x1801790a1: shr r14, 0x20
    r14 = t78;

    // 0x1801790a5: shr r14, cl
    r14 = t79;

    // 0x1801790a8: xor r14, r10
    r14 = t80;

    // 0x1801790ab: imul r14, r8
    r14 = t81;

    // 0x1801790af: xor rdx, r14
    rdx = t82;

    // 0x1801790bc: mov r10, r13
    r10 = v2998;

    // 0x1801790bf: xor r10, r8
    r10 = t83;

    // 0x1801790c2: imul r10, r8
    r10 = t84;

    // 0x1801790c6: mov rcx, r10
    rcx = v5107;

    // 0x1801790c9: shr rcx, 0x3c
    rcx = t85;

    // 0x1801790cd: mov r11, r10
    r11 = v5107;

    // 0x1801790d0: shr r11, 0x20
    r11 = t86;

    // 0x1801790d4: shr r11, cl
    r11 = t87;

    // 0x1801790e1: xor rcx, rdx
    rcx = t88;

    // 0x1801790e4: xor r11, r10
    r11 = t89;

    // 0x1801790e7: imul r11, r8
    r11 = t90;

    // 0x1801790eb: xor r11, r14
    r11 = t91;

    // 0x1801790f8: xor rdx, r11
    rdx = t92;

    // 0x1801790fb: or rdx, rcx
    rdx = t93;

    // 0x180179108: mov r10, r13
    r10 = v2998;

    // 0x18017910b: xor r10, r8
    r10 = t94;

    // 0x18017910e: imul r10, r8
    r10 = t95;

    // 0x180179112: mov rcx, r10
    rcx = v5190;

    // 0x180179115: shr rcx, 0x3c
    rcx = t96;

    // 0x180179119: mov r11, r10
    r11 = v5190;

    // 0x18017911c: shr r11, 0x20
    r11 = t97;

    // 0x180179120: shr r11, cl
    r11 = t98;

    // 0x180179123: xor r11, r10
    r11 = t99;

    // 0x180179126: imul r11, r8
    r11 = t100;

    // 0x18017912a: xor r11, r14
    r11 = t101;

    // 0x180179137: xor rcx, r11
    rcx = t102;

    // 0x18017913e: mov r13, qword ptr [rbp - 0x30]
    r13 = v2891;

    // 0x18017914b: lea r8, [rax + rsi]
    r8 = v4962;

    // 0x18017914f: add r8, r12
    r8 = t103;

    // 0x18017915c: sub r11, r8
    r11 = t104;

    // 0x18017916d: or rcx, rdx
    rcx = t105;

    // 0x180179170: sete dil
    rdi = t106;

    // 0x180179182: xor r9, rax
    r9 = t107;

    // 0x180179185: imul r9, rax
    r9 = t108;

    // 0x180179189: mov rcx, r9
    rcx = v5336;

    // 0x18017918c: shr rcx, 0x3c
    rcx = t109;

    // 0x180179190: mov r10, r9
    r10 = v5336;

    // 0x180179193: shr r10, 0x20
    r10 = t110;

    // 0x180179197: shr r10, cl
    r10 = t111;

    // 0x18017919a: xor r10, r9
    r10 = t112;

    // 0x18017919d: imul r10, rax
    r10 = t113;

    // 0x1801791a1: xor r10, r14
    r10 = t114;

    // 0x1801791a4: mov rax, r10
    rax = v5376;

    // 0x1801791a7: sub rax, r12
    rax = t115;

    // 0x1801791aa: sub rax, qword ptr [rbp - 0x20]
    rax = t116;

    // 0x1801791ae: sub rax, rsi
    rax = v5393;

    // 0x1801791b1: sub rax, r11
    rax = v5401;

    // 0x1801791be: add rcx, rax
    rcx = t117;

    // 0x1801791c1: add r8, qword ptr [rbp - 0x68]
    r8 = t118;

    // 0x1801791c5: add r8, r11
    r8 = v5427;

    // 0x1801791d2: add rax, r8
    rax = t119;

    // 0x1801791d5: mov edx, edi
    rdx = t120;

    // 0x1801791dd: mov r14, rdx
    r14 = v5456;

    // 0x1801791e0: add rax, rcx
    rax = v5445;

    // 0x1801791e7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4125;

    // 0x1801791f5: mov r8, qword ptr [rbp - 0x18]
    r8 = v4722;

    // 0x1801791f9: or r8, r15
    r8 = v5497;

    // 0x1801791fc: mov r9, r8
    r9 = v5499;

    // 0x1801791ff: or r9, qword ptr [rbp - 0x28]
    r9 = v5506;

    // 0x180179203: mov rax, r9
    rax = v5508;

    // 0x180179206: or rax, rdx
    rax = v5515;

    // 0x180179209: mov r15, qword ptr [rbp - 0x10]
    r15 = v4870;

    // 0x18017920d: or rax, r15
    rax = v5517;

    // 0x180179217: or rax, rcx
    rax = v5533;

    // 0x180179224: imul rcx, rax
    rcx = v5547;

    // 0x180179235: imul rax, qword ptr [rbp - 0xd0]
    rax = v3000;

    // 0x18017925b: xor rcx, qword ptr [rbp - 0x60]
    rcx = t121;

    // 0x18017925f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3013;

    // 0x180179266: sub rcx, rsi
    rcx = t122;

    // 0x180179269: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2942;

    // 0x18017926d: imul rcx, rdx
    rcx = v5606;

    // 0x18017927b: imul rax, rsi
    rax = t123;

    // 0x18017927f: sub rax, rcx
    rax = t124;

    // 0x180179282: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4348;

    // 0x18017928a: add rax, rcx
    rax = v5616;

    // 0x180179297: imul r13, rsi
    r13 = t125;

    // 0x18017929b: lea rcx, [rax + rsi]
    rcx = t126;

    // 0x18017929f: mov rdi, r15
    rdi = v5524;

    // 0x1801792a2: or rdi, r8
    rdi = v5499;

    // 0x1801792a5: sub r13, rax
    r13 = t127;

    // 0x1801792a8: neg rax
    rax = t128;

    // 0x1801792ab: imul rax, rdi
    rax = v5673;

    // 0x1801792af: add rcx, rax
    rcx = t129;

    // 0x1801792b2: sub r13, rax
    r13 = t130;

    // 0x1801792b9: add r13, rcx
    r13 = v5685;

    // 0x1801792bc: mov rax, qword ptr [rbp - 0x48]
    rax = v3117;

    // 0x1801792d2: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3145;

    // 0x1801792dc: mov rdi, r11
    rdi = v5751;

    // 0x1801792e3: or rax, rdi
    rax = v5725;

    // 0x18017930c: or rax, rdi
    rax = v5808;

    // 0x18017931a: or rdi, r9
    rdi = v5508;

    // 0x180179327: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3026;

    // 0x18017932e: imul r9, rcx
    r9 = t131;

    // 0x180179332: sub rcx, rax
    rcx = t132;

    // 0x180179335: mov r12, r15
    r12 = v5524;

    // 0x180179338: or r15, rdi
    r15 = v5840;

    // 0x18017933b: or r15, rbx
    r15 = v5865;

    // 0x18017933e: mov rsi, rbx
    rsi = v5634;

    // 0x180179341: imul r15, rcx
    r15 = v5855;

    // 0x180179345: sub r9, rax
    r9 = t133;

    // 0x180179348: add rax, r15
    rax = t134;

    // 0x18017934b: sub r9, r15
    r9 = t135;

    // 0x180179356: add r9, rax
    r9 = v5893;

    // 0x180179359: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3052;

    // 0x180179360: mov rax, rbx
    rax = v5932;

    // 0x180179363: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3104;

    // 0x18017936a: sub rax, rcx
    rax = t136;

    // 0x18017936d: imul rax, rdx
    rax = v5938;

    // 0x180179371: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3039;

    // 0x180179375: sub rdx, rcx
    rdx = t137;

    // 0x180179378: add rcx, rax
    rcx = t138;

    // 0x18017937b: sub rdx, rax
    rdx = t139;

    // 0x18017937e: mov rax, r12
    rax = v5863;

    // 0x180179381: or rax, r14
    rax = v5467;

    // 0x180179384: or r8, rax
    r8 = v5499;

    // 0x180179387: or r8, rsi
    r8 = v5985;

    // 0x18017938a: imul r8, rdx
    r8 = v5968;

    // 0x18017938e: add r8, rcx
    r8 = t140;

    // 0x180179391: or rax, rdi
    rax = v5840;

    // 0x180179394: mov r14, rbx
    r14 = v5932;

    // 0x180179397: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3968;

    // 0x18017939e: sub r14, rcx
    r14 = t141;

    // 0x1801793a1: or rax, rsi
    rax = v6011;

    // 0x1801793a4: imul r14, rax
    r14 = v6022;

    // 0x1801793a8: add r14, rcx
    r14 = t142;

    // 0x1801793ab: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3119;

    // 0x1801793b2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3117;

    // 0x1801793b6: sub rbx, rcx
    rbx = v6049;

    // 0x1801793b9: imul rbx, rax
    rbx = v6053;

    // 0x1801793bd: add rbx, rcx
    rbx = v6061;

    // 0x1801793c0: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3091;

    // 0x1801793d8: mov rax, qword ptr [rbp - 0x130]
    rax = v3078;

    // 0x1801793fc: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3565;

    // 0x180179403: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3595;

    // 0x18017940e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5314;

    // 0x180179412: or edi, dword ptr [rbp - 0x30]
    rdi = t143;

    // 0x180179418: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4846;

    // 0x180179426: mov dl, byte ptr [rbp - 2]
    rdx = t144;

    // 0x180179433: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x18017943a: mov r15, qword ptr [rbp - 0x20]
    r15 = v5469;

    // 0x180179442: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5563;

    // 0x180179470: setne cl
    rcx = t145;

    // 0x180179473: or cl, dl
    rcx = t145;

    // 0x180179475: and cl, r11b
    rcx = t146;

    // 0x18017947b: or rcx, rdi
    rcx = v6140;

    // 0x180179486: add rcx, qword ptr [rbp - 0x58]
    rcx = v3477;

    // 0x1801794a8: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4419;

    // 0x1801794b2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4722;

    // 0x1801794b6: imul rax, rdx
    rax = v6330;

    // 0x1801794ca: mov r8, qword ptr [rbp - 0x80]
    r8 = v5283;

    // 0x1801794d2: sub r10, rax
    r10 = t147;

    // 0x1801794d5: sub r10, rcx
    r10 = v6368;

    // 0x1801794e2: add rsi, r10
    rsi = t148;

    // 0x1801794e9: add rax, rcx
    rax = v6394;

    // 0x1801794f9: mov r9, qword ptr [rbp - 0x70]
    r9 = v5467;

    // 0x180179501: add rcx, rsi
    rcx = v6412;

    // 0x18017950c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2942;

    // 0x18017951a: imul rdi, rax
    rdi = v6447;

    // 0x180179530: sub rdi, rax
    rdi = v6449;

    // 0x180179540: imul rcx, rdx
    rcx = v6477;

    // 0x180179559: sub rdi, rdx
    rdi = v6489;

    // 0x18017956d: sub rdi, rsi
    rdi = v6511;

    // 0x180179570: mov r8, rdi
    r8 = v6533;

    // 0x180179584: add rax, qword ptr [rbp - 0x138]
    rax = v2966;

    // 0x18017958e: add rax, rdx
    rax = v6565;

    // 0x180179591: add rax, rsi
    rax = v6573;

    // 0x180179594: add rax, rdi
    rax = v6581;

    // 0x1801795a4: add rcx, r15
    rcx = t149;

    // 0x1801795ae: pop rbp
    rbp = v2057;

    // 0x1815fe332: mov rbp, rsp
    rbp = v6628;

    // 0x1815fe33c: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x1815fe344: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1815fe34c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6426;

    // 0x1815fe382: mov rcx, r15
    rcx = v6697;

    // 0x1815fe3a0: add r14, rdi
    r14 = v6729;

    // 0x1815fe3ad: mov rsi, r9
    rsi = v6650;

    // 0x1815fe3b0: xor r9, rdi
    r9 = t150;

    // 0x1815fe3b3: imul r9, rdi
    r9 = t151;

    // 0x1815fe3b7: mov rcx, r9
    rcx = v6767;

    // 0x1815fe3ba: shr rcx, 0x3c
    rcx = t152;

    // 0x1815fe3be: mov rax, r9
    rax = v6767;

    // 0x1815fe3c1: shr rax, 0x20
    rax = t153;

    // 0x1815fe3c5: shr rax, cl
    rax = t154;

    // 0x1815fe3d2: mov r11, rsi
    r11 = v6758;

    // 0x1815fe3d5: xor r11, r10
    r11 = t155;

    // 0x1815fe3d8: imul r11, r10
    r11 = t156;

    // 0x1815fe3dc: mov rcx, r11
    rcx = v6807;

    // 0x1815fe3df: shr rcx, 0x3c
    rcx = t157;

    // 0x1815fe3e3: mov rbx, r11
    rbx = v6807;

    // 0x1815fe3e6: shr rbx, 0x20
    rbx = t158;

    // 0x1815fe3ea: shr rbx, cl
    rbx = t159;

    // 0x1815fe3ed: xor rax, r9
    rax = t160;

    // 0x1815fe3f0: imul rax, rdi
    rax = t161;

    // 0x1815fe3f4: xor rbx, r11
    rbx = t162;

    // 0x1815fe3f7: imul rbx, r10
    rbx = t163;

    // 0x1815fe3fb: xor rbx, rax
    rbx = t164;

    // 0x1815fe408: xor r9, rbx
    r9 = t165;

    // 0x1815fe415: mov r10, rsi
    r10 = v6758;

    // 0x1815fe41c: xor r10, rdi
    r10 = t166;

    // 0x1815fe41f: imul r10, rdi
    r10 = t167;

    // 0x1815fe423: mov rcx, r10
    rcx = v6896;

    // 0x1815fe426: shr rcx, 0x3c
    rcx = t168;

    // 0x1815fe42a: mov r11, r10
    r11 = v6896;

    // 0x1815fe42d: shr r11, 0x20
    r11 = t169;

    // 0x1815fe431: shr r11, cl
    r11 = t170;

    // 0x1815fe434: xor r11, r10
    r11 = t171;

    // 0x1815fe437: mov r10, qword ptr [r12 + 0xf0]
    r10 = v6041;

    // 0x1815fe446: imul r11, rdi
    r11 = t172;

    // 0x1815fe44a: xor r11, rax
    r11 = t173;

    // 0x1815fe44d: mov r8, rax
    r8 = v6843;

    // 0x1815fe45e: xor rcx, r11
    rcx = t174;

    // 0x1815fe470: and rbx, r10
    rbx = t175;

    // 0x1815fe49e: mov r13, rax
    r13 = v7039;

    // 0x1815fe4aa: or rcx, r9
    rcx = t176;

    // 0x1815fe4ad: sete dil
    rdi = t177;

    // 0x1815fe4bb: xor rsi, r9
    rsi = t178;

    // 0x1815fe4be: imul rsi, r9
    rsi = t179;

    // 0x1815fe4c2: mov rcx, rsi
    rcx = v7085;

    // 0x1815fe4c5: shr rcx, 0x3c
    rcx = t180;

    // 0x1815fe4c9: mov r11, rsi
    r11 = v7085;

    // 0x1815fe4cc: shr r11, 0x20
    r11 = t181;

    // 0x1815fe4d0: shr r11, cl
    r11 = t182;

    // 0x1815fe4d3: xor r11, rsi
    r11 = t183;

    // 0x1815fe4d6: imul r11, r9
    r11 = t184;

    // 0x1815fe4da: xor r11, r8
    r11 = t185;

    // 0x1815fe4ed: sete r8b
    r8 = t186;

    // 0x1815fe4f3: mov rsi, rdx
    rsi = v6654;

    // 0x1815fe506: and r8d, edi
    r8 = t187;

    // 0x1815fe509: mov rdi, r13
    rdi = v7170;

    // 0x1815fe50c: imul rdi, r8
    rdi = t188;

    // 0x1815fe521: imul rcx, rdi
    rcx = t189;

    // 0x1815fe525: sub rcx, r13
    rcx = t190;

    // 0x1815fe528: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x1815fe530: add rdi, rcx
    rdi = t191;

    // 0x1815fe537: add rcx, qword ptr [r12 + 0x38]
    rcx = t192;

    // 0x1815fe54d: imul rcx, r8
    rcx = t193;

    // 0x1815fe555: add rcx, qword ptr [r12 + 0x50]
    rcx = t194;

    // 0x1815fe561: mov rax, qword ptr [r12]
    rax = v6174;

    // 0x1815fe56c: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x1815fe571: mov rax, qword ptr [r12 + 0x80]
    rax = v5924;

    // 0x1815fe580: mov rax, qword ptr [r12 + 0xa0]
    rax = v6003;

    // 0x1815fe58f: mov rax, qword ptr [r12 + 0x120]
    rax = v6065;

    // 0x1815fe59e: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1815fe5ad: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1815fe5bc: mov rax, qword ptr [r12 + 0x78]
    rax = v5705;

    // 0x1815fe5c1: mov r11, qword ptr [r12 + 0xc8]
    r11 = v2051;

    // 0x1815fe5e1: mov r14, rsi
    r14 = v7153;

    // 0x1815fe5fc: mov r13, qword ptr [rbp - 0x50]
    r13 = v6652;

    // 0x1815fe603: add rdx, rcx
    rdx = v7435;

    // 0x1815fe606: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7039;

    // 0x1815fe60d: mov rcx, rdi
    rcx = v7451;

    // 0x1815fe610: or rcx, r10
    rcx = t195;

    // 0x1815fe613: lea rsi, [rdi + r10]
    rsi = t196;

    // 0x1815fe617: mov rbx, rdi
    rbx = v7451;

    // 0x1815fe61a: mov rdi, rsi
    rdi = v7462;

    // 0x1815fe61d: sub rsi, rcx
    rsi = t197;

    // 0x1815fe620: mov r9, r8
    r9 = v7189;

    // 0x1815fe623: mov r15, qword ptr [rbp - 8]
    r15 = v6758;

    // 0x1815fe627: imul r9, r15
    r9 = t198;

    // 0x1815fe639: imul rcx, r9
    rcx = t199;

    // 0x1815fe63d: sub rcx, r15
    rcx = t200;

    // 0x1815fe647: add rax, rcx
    rax = t201;

    // 0x1815fe65a: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6932;

    // 0x1815fe661: shr r15, cl
    r15 = t202;

    // 0x1815fe66b: mov rcx, r15
    rcx = v7558;

    // 0x1815fe66e: imul rcx, r8
    rcx = t203;

    // 0x1815fe683: imul r9, rcx
    r9 = t204;

    // 0x1815fe687: sub r9, r15
    r9 = t205;

    // 0x1815fe691: add r11, r9
    r11 = t206;

    // 0x1815fe6ac: mov r9, r10
    r9 = v7316;

    // 0x1815fe6af: and r9, rcx
    r9 = t207;

    // 0x1815fe6b2: and rdi, rcx
    rdi = t208;

    // 0x1815fe6b5: shr r10, 0x29
    r10 = t209;

    // 0x1815fe6c0: or r15d, r10d
    r15 = t210;

    // 0x1815fe6c6: adc ebx, r10d
    rbx = t211;

    // 0x1815fe6c9: and rsi, rcx
    rsi = t212;

    // 0x1815fe6cf: sbb ebx, r15d
    rbx = t213;

    // 0x1815fe6d2: shl rbx, 0x29
    rbx = t214;

    // 0x1815fe6d6: or rbx, rsi
    rbx = t215;

    // 0x1815fe6f5: mov rdx, r8
    rdx = v7769;

    // 0x1815fe6f8: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7344;

    // 0x1815fe6ff: sub rdx, r10
    rdx = t216;

    // 0x1815fe761: or rcx, r15
    rcx = v7874;

    // 0x1815fe764: imul rcx, rdx
    rcx = v7775;

    // 0x1815fe77b: mov rdx, r10
    rdx = v7773;

    // 0x1815fe77e: sub rdx, r8
    rdx = t217;

    // 0x1815fe781: mov r14, qword ptr [rbp - 0x10]
    r14 = v6682;

    // 0x1815fe785: mov rdi, r14
    rdi = v7933;

    // 0x1815fe78c: sub r13, rdi
    r13 = v7915;

    // 0x1815fe79c: sub rdx, rdi
    rdx = v7925;

    // 0x1815fe79f: lea rsi, [rdi + r8]
    rsi = v7769;

    // 0x1815fe7a7: add rsi, r9
    rsi = v7967;

    // 0x1815fe7aa: sub rdx, r9
    rdx = v7959;

    // 0x1815fe7ca: mov rsi, rax
    rsi = v8017;

    // 0x1815fe7db: mov rdx, rsi
    rdx = v8054;

    // 0x1815fe7e2: or rdi, rdx
    rdi = v8021;

    // 0x1815fe7e5: mov rdx, rax
    rdx = v8017;

    // 0x1815fe817: or rdx, r9
    rdx = v8131;

    // 0x1815fe81a: mov rdi, rax
    rdi = v8017;

    // 0x1815fe838: btr rdx, 0x3f
    rdx = v8152;

    // 0x1815fe840: add rdx, rcx
    rdx = v8203;

    // 0x1815fe876: mov r12, qword ptr [rbp - 8]
    r12 = v6758;

    // 0x1815fe87a: xor r12, rdi
    r12 = t218;

    // 0x1815fe87d: imul r12, rdi
    r12 = t219;

    // 0x1815fe881: mov rcx, r12
    rcx = v8297;

    // 0x1815fe884: shr rcx, 0x3c
    rcx = t220;

    // 0x1815fe888: mov rax, r12
    rax = v8297;

    // 0x1815fe88b: shr rax, 0x20
    rax = t221;

    // 0x1815fe88f: shr rax, cl
    rax = t222;

    // 0x1815fe899: xor rax, r12
    rax = t223;

    // 0x1815fe89c: imul rax, rdi
    rax = t224;

    // 0x1815fe8a0: mov r9, rax
    r9 = v8347;

    // 0x1815fe8ad: mov rax, qword ptr [rbp - 0x88]
    rax = v7357;

    // 0x1815fe8b4: mov rdi, rax
    rdi = v8355;

    // 0x1815fe8b7: xor rdi, rdx
    rdi = v8353;

    // 0x1815fe8be: mov rcx, rdi
    rcx = v8366;

    // 0x1815fe8c5: mov rsi, rdi
    rsi = v8366;

    // 0x1815fe8cf: xor r9, qword ptr [rbp - 0x20]
    r9 = t225;

    // 0x1815fe8d3: mov rbx, r9
    rbx = v8395;

    // 0x1815fe8ee: mov r8, rax
    r8 = v8355;

    // 0x1815fe8f1: xor r8, rdi
    r8 = v8426;

    // 0x1815fe8f8: mov rcx, r8
    rcx = v8437;

    // 0x1815fe8ff: mov rdx, r8
    rdx = v8437;

    // 0x1815fe92a: mov rdi, rax
    rdi = v8355;

    // 0x1815fe92d: mov r10, rax
    r10 = v8355;

    // 0x1815fe930: xor rdi, rsi
    rdi = v8493;

    // 0x1815fe937: mov rcx, rdi
    rcx = v8506;

    // 0x1815fe93e: mov r9, rdi
    r9 = v8506;

    // 0x1815fe969: add rsi, rbx
    rsi = t226;

    // 0x1815fe96c: imul rsi, qword ptr [rbp - 0x40]
    rsi = t227;

    // 0x1815fe971: mov r13, qword ptr [rbp - 0x18]
    r13 = v7402;

    // 0x1815fe989: sub rdi, rsi
    rdi = t228;

    // 0x1815fe9a1: mov rax, r10
    rax = v8497;

    // 0x1815fe9a4: mov rbx, r10
    rbx = v8497;

    // 0x1815fe9a7: xor rax, r9
    rax = v8621;

    // 0x1815fe9ae: mov rcx, rax
    rcx = v8634;

    // 0x1815fe9b5: mov r12, rax
    r12 = v8634;

    // 0x1815fe9e0: mov r10, r8
    r10 = v8705;

    // 0x1815fe9f1: mov r9, rbx
    r9 = v8625;

    // 0x1815fe9f4: xor r9, r8
    r9 = v8711;

    // 0x1815fe9fb: mov rcx, r9
    rcx = v8722;

    // 0x1815fea02: mov r14, r9
    r14 = v8722;

    // 0x1815fea0f: mov rbx, r10
    rbx = v8751;

    // 0x1815fea20: add rdi, rsi
    rdi = v8572;

    // 0x1815fea23: sub r14, rdi
    r14 = t229;

    // 0x1815fea30: add r10, r14
    r10 = t230;

    // 0x1815fea3d: mov r9, qword ptr [rbp - 0x68]
    r9 = v7989;

    // 0x1815fea41: mov r8, r9
    r8 = v8817;

    // 0x1815fea44: xor r8, rdx
    r8 = v8815;

    // 0x1815fea4b: mov rcx, r8
    rcx = v8828;

    // 0x1815fea52: mov rax, r8
    rax = v8828;

    // 0x1815fea60: add r10, rdi
    r10 = v8789;

    // 0x1815fea74: mov r8, r9
    r8 = v8817;

    // 0x1815fea77: xor r8, rdi
    r8 = v8880;

    // 0x1815fea7e: mov rcx, r8
    rcx = v8891;

    // 0x1815fea85: mov rdx, r8
    rdx = v8891;

    // 0x1815feaa3: mov r8, r9
    r8 = v8817;

    // 0x1815feaa6: mov rsi, r9
    rsi = v8817;

    // 0x1815feaa9: xor r8, rdi
    r8 = v8938;

    // 0x1815feab0: mov rcx, r8
    rcx = v8951;

    // 0x1815feab7: mov r9, r8
    r9 = v8951;

    // 0x1815feae8: mov r12, r13
    r12 = v8576;

    // 0x1815feaf8: sub r8, r10
    r8 = t231;

    // 0x1815feb1a: mov r9, rsi
    r9 = v8942;

    // 0x1815feb1d: xor r9, rdi
    r9 = v9070;

    // 0x1815feb24: mov rcx, r9
    rcx = v9081;

    // 0x1815feb2b: mov r11, r9
    r11 = v9081;

    // 0x1815feb6a: mov rdi, rsi
    rdi = v8942;

    // 0x1815feb6d: xor rdi, rdx
    rdi = v9162;

    // 0x1815feb74: mov rcx, rdi
    rcx = v9173;

    // 0x1815feb7b: mov r9, rdi
    r9 = v9173;

    // 0x1815feb8f: sub r9, r10
    r9 = t232;

    // 0x1815feb92: sub r9, r8
    r9 = v9220;

    // 0x1815feb9f: add rdi, r9
    rdi = t233;

    // 0x1815febac: mov rbx, qword ptr [rbp - 8]
    rbx = v6758;

    // 0x1815febb0: mov r9, rbx
    r9 = v9248;

    // 0x1815febb3: xor r9, rax
    r9 = t234;

    // 0x1815febb6: imul r9, rax
    r9 = t235;

    // 0x1815febba: mov rcx, r9
    rcx = v9259;

    // 0x1815febbd: shr rcx, 0x3c
    rcx = t236;

    // 0x1815febc1: mov rdx, r9
    rdx = v9259;

    // 0x1815febc4: shr rdx, 0x20
    rdx = t237;

    // 0x1815febc8: shr rdx, cl
    rdx = t238;

    // 0x1815febcb: xor rdx, r9
    rdx = t239;

    // 0x1815febd8: mov r14, rbx
    r14 = v9248;

    // 0x1815febdb: mov r13, rbx
    r13 = v9248;

    // 0x1815febde: xor r14, r9
    r14 = t240;

    // 0x1815febe1: imul r14, r9
    r14 = t241;

    // 0x1815febe5: mov rcx, r14
    rcx = v9308;

    // 0x1815febe8: shr rcx, 0x3c
    rcx = t242;

    // 0x1815febec: mov r11, r14
    r11 = v9308;

    // 0x1815febef: shr r11, 0x20
    r11 = t243;

    // 0x1815febf3: shr r11, cl
    r11 = t244;

    // 0x1815febf6: imul rdx, rax
    rdx = t245;

    // 0x1815febfa: xor r11, r14
    r11 = t246;

    // 0x1815febfd: imul r11, r9
    r11 = t247;

    // 0x1815fec01: xor r11, rdx
    r11 = t248;

    // 0x1815fec0e: mov r9, rbx
    r9 = v9248;

    // 0x1815fec11: xor r9, rax
    r9 = t249;

    // 0x1815fec14: imul r9, rax
    r9 = t250;

    // 0x1815fec18: mov rcx, r9
    rcx = v9370;

    // 0x1815fec1b: shr rcx, 0x3c
    rcx = t251;

    // 0x1815fec1f: mov r14, r9
    r14 = v9370;

    // 0x1815fec22: shr r14, 0x20
    r14 = t252;

    // 0x1815fec26: shr r14, cl
    r14 = t253;

    // 0x1815fec33: xor rcx, r11
    rcx = t254;

    // 0x1815fec36: xor r14, r9
    r14 = t255;

    // 0x1815fec39: imul r14, rax
    r14 = t256;

    // 0x1815fec3d: xor r14, rdx
    r14 = t257;

    // 0x1815fec4a: xor rax, r14
    rax = t258;

    // 0x1815fec4d: or rax, rcx
    rax = t259;

    // 0x1815fec5a: mov r11, rbx
    r11 = v9248;

    // 0x1815fec5d: xor r11, r9
    r11 = t260;

    // 0x1815fec60: imul r11, r9
    r11 = t261;

    // 0x1815fec64: mov rcx, r11
    rcx = v9453;

    // 0x1815fec67: shr rcx, 0x3c
    rcx = t262;

    // 0x1815fec6b: mov r14, r11
    r14 = v9453;

    // 0x1815fec6e: shr r14, 0x20
    r14 = t263;

    // 0x1815fec72: shr r14, cl
    r14 = t264;

    // 0x1815fec75: xor r14, r11
    r14 = t265;

    // 0x1815fec78: imul r14, r9
    r14 = t266;

    // 0x1815fec7c: xor r14, rdx
    r14 = t267;

    // 0x1815fec89: xor rcx, r14
    rcx = t268;

    // 0x1815fec90: mov r15, qword ptr [rbp - 0x28]
    r15 = v7830;

    // 0x1815fec9e: add rbx, r10
    rbx = v8861;

    // 0x1815fecab: sub r11, rbx
    r11 = t269;

    // 0x1815fecbc: or rcx, rax
    rcx = t270;

    // 0x1815fecbf: sete sil
    rsi = t271;

    // 0x1815feccd: imul rax, qword ptr [rbp - 0x30]
    rax = t272;

    // 0x1815fecd2: mov r9, r13
    r9 = v9299;

    // 0x1815fecd5: add rax, r13
    rax = t273;

    // 0x1815fece2: xor r9, r14
    r9 = t274;

    // 0x1815fece5: imul r9, r14
    r9 = t275;

    // 0x1815fece9: mov rcx, r9
    rcx = v9602;

    // 0x1815fecec: shr rcx, 0x3c
    rcx = t276;

    // 0x1815fecf0: mov r12, r9
    r12 = v9602;

    // 0x1815fecf3: shr r12, 0x20
    r12 = t277;

    // 0x1815fecf7: shr r12, cl
    r12 = t278;

    // 0x1815fecfd: xor r12, r9
    r12 = t279;

    // 0x1815fed00: imul r12, r14
    r12 = t280;

    // 0x1815fed04: xor r12, rdx
    r12 = t281;

    // 0x1815fed0e: mov rcx, r12
    rcx = v9649;

    // 0x1815fed11: sub rcx, r10
    rcx = t282;

    // 0x1815fed14: sub rcx, r8
    rcx = v9669;

    // 0x1815fed17: sub rcx, rdi
    rcx = v9677;

    // 0x1815fed1a: sub rcx, r11
    rcx = v9685;

    // 0x1815fed27: add rdx, rcx
    rdx = t283;

    // 0x1815fed2a: add rbx, qword ptr [rbp - 0xb8]
    rbx = t284;

    // 0x1815fed31: add rbx, r11
    rbx = v9711;

    // 0x1815fed46: add rbx, rcx
    rbx = t285;

    // 0x1815fed49: add rbx, rdx
    rbx = v9744;

    // 0x1815fed50: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7316;

    // 0x1815fed57: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7738;

    // 0x1815fed5e: sub rcx, rdi
    rcx = t286;

    // 0x1815fed61: mov r13, rsi
    r13 = v9631;

    // 0x1815fed64: or r13, qword ptr [rbp - 0x58]
    r13 = v9544;

    // 0x1815fed68: mov r12, qword ptr [rbp - 0x40]
    r12 = v7189;

    // 0x1815fed6c: mov r8, qword ptr [rbp - 0x20]
    r8 = v9037;

    // 0x1815fed70: or r12, r8
    r12 = v9792;

    // 0x1815fed73: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8580;

    // 0x1815fed77: or r12, rdx
    r12 = v9796;

    // 0x1815fed7a: or r12, r13
    r12 = v9805;

    // 0x1815fed7d: mov r15, qword ptr [rbp - 0x60]
    r15 = v8751;

    // 0x1815fed81: or r12, r15
    r12 = v9812;

    // 0x1815fed84: mov r9, qword ptr [rbp - 0x10]
    r9 = v9144;

    // 0x1815fed88: or r12, r9
    r12 = v9821;

    // 0x1815fed8b: imul rcx, r12
    rcx = t287;

    // 0x1815fed8f: add rcx, rdi
    rcx = t288;

    // 0x1815fed92: mov r10, qword ptr [rbp - 0x78]
    r10 = v6172;

    // 0x1815feda7: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t289;

    // 0x1815fedaf: add rcx, qword ptr [rbp - 0xf0]
    rcx = t290;

    // 0x1815fedb6: or r15, rdx
    r15 = v9803;

    // 0x1815fedb9: mov rdx, r15
    rdx = v9887;

    // 0x1815fedbc: or rdx, r8
    rdx = v9794;

    // 0x1815fedc4: add rcx, rdx
    rcx = v9879;

    // 0x1815fedc7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7248;

    // 0x1815fedce: sub rsi, rdx
    rsi = v9915;

    // 0x1815fedd1: mov rdx, r13
    rdx = v9785;

    // 0x1815fedd4: or rdx, r9
    rdx = v9828;

    // 0x1815feddb: mov r9, rdx
    r9 = v9927;

    // 0x1815fede2: add rsi, rcx
    rsi = v9907;

    // 0x1815fedf3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7402;

    // 0x1815fedfa: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7501;

    // 0x1815fee01: add rsi, qword ptr [rbp - 0x50]
    rsi = t291;

    // 0x1815fee12: add rcx, rsi
    rcx = t292;

    // 0x1815fee2a: add rsi, rdi
    rsi = t293;

    // 0x1815fee2d: sub rsi, rcx
    rsi = v10033;

    // 0x1815fee3a: add rdi, rsi
    rdi = t294;

    // 0x1815fee3d: add rax, rcx
    rax = v9585;

    // 0x1815fee40: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7520;

    // 0x1815fee47: sub rdx, rcx
    rdx = v10067;

    // 0x1815fee4e: add rax, rdi
    rax = v10059;

    // 0x1815fee51: sub rdx, rdi
    rdx = v10069;

    // 0x1815fee58: add rdx, rax
    rdx = v10081;

    // 0x1815fee5f: mov r11, qword ptr [rbp - 0x80]
    r11 = v8017;

    // 0x1815fee63: mov rdi, r11
    rdi = v10120;

    // 0x1815fee66: mov rax, qword ptr [rbp - 0x90]
    rax = v7370;

    // 0x1815fee70: add rdi, rdi
    rdi = v10126;

    // 0x1815fee73: lea rsi, [r11 + rax]
    rsi = v10124;

    // 0x1815fee77: mov r9, rsi
    r9 = v10141;

    // 0x1815fee7a: sub rsi, rdi
    rsi = v10141;

    // 0x1815fee7d: mov r8, rax
    r8 = v10124;

    // 0x1815fee80: mov rdi, rax
    rdi = v10124;

    // 0x1815fee83: mov rax, qword ptr [rbp - 0x98]
    rax = v7331;

    // 0x1815fee8a: sub r8, rax
    r8 = t295;

    // 0x1815fee91: add r8, rax
    r8 = v10157;

    // 0x1815fee9e: mov rdx, r11
    rdx = v10120;

    // 0x1815feea4: and r9, rax
    r9 = t296;

    // 0x1815feea7: mov rcx, r11
    rcx = v10120;

    // 0x1815feeae: mov r14, rdi
    r14 = v10155;

    // 0x1815feeb1: mov rax, rdi
    rax = v10155;

    // 0x1815feeb4: shr r14, 0x25
    r14 = t297;

    // 0x1815feeb8: mov r10, r11
    r10 = v10120;

    // 0x1815feebf: shr rax, 0x24
    rax = t298;

    // 0x1815feec9: adc r14d, ecx
    r14 = t299;

    // 0x1815feed6: and rsi, rcx
    rsi = t300;

    // 0x1815feedc: sbb r14d, eax
    r14 = t299;

    // 0x1815feedf: shl r14, 0x25
    r14 = t301;

    // 0x1815feee3: or r14, rsi
    r14 = t302;

    // 0x1815feee6: mov rax, r14
    rax = v10289;

    // 0x1815feee9: sub rax, r8
    rax = t303;

    // 0x1815feef1: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7318;

    // 0x1815feef8: sub rcx, r8
    rcx = t304;

    // 0x1815feefb: add r8, rax
    r8 = v10171;

    // 0x1815feefe: sub rcx, rax
    rcx = v10312;

    // 0x1815fef06: add rcx, r8
    rcx = v10320;

    // 0x1815fef09: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6172;

    // 0x1815fef14: mov rax, qword ptr [rbp - 0x18]
    rax = v7402;

    // 0x1815fef24: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7874;

    // 0x1815fef28: or rcx, rax
    rcx = v10385;

    // 0x1815fef2b: or rcx, r13
    rcx = v10387;

    // 0x1815fef2e: mov r8, qword ptr [rbp - 0x98]
    r8 = v7331;

    // 0x1815fef35: mov rax, r8
    rax = v10401;

    // 0x1815fef38: sub rax, r11
    rax = v10403;

    // 0x1815fef3b: or rcx, qword ptr [rbp - 0x10]
    rcx = v10394;

    // 0x1815fef43: imul rax, rcx
    rax = v10405;

    // 0x1815fef47: add rax, r11
    rax = v10431;

    // 0x1815fef51: mov r13, rdx
    r13 = v10348;

    // 0x1815fef6f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7578;

    // 0x1815fef76: imul r11, rsi
    r11 = t305;

    // 0x1815fef7a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7558;

    // 0x1815fef81: add r11, rdx
    r11 = t306;

    // 0x1815fef90: mov r9, qword ptr [rbp - 0x118]
    r9 = v7599;

    // 0x1815fef97: add rax, r9
    rax = t307;

    // 0x1815fef9a: add rax, r10
    rax = v10510;

    // 0x1815fef9d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7989;

    // 0x1815fefb6: add r11, rax
    r11 = v10477;

    // 0x1815fefc8: add rdi, rcx
    rdi = v10532;

    // 0x1815fefcb: add rdi, r9
    rdi = t308;

    // 0x1815fefce: sub rdi, rax
    rdi = v10589;

    // 0x1815fefd1: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7618;

    // 0x1815fefd8: sub rcx, rax
    rcx = v10605;

    // 0x1815fefdb: mov r10, qword ptr [rbp - 0x20]
    r10 = v9037;

    // 0x1815fefe3: add r11, rdi
    r11 = v10543;

    // 0x1815fefe6: sub rcx, rdi
    rcx = v10607;

    // 0x1815fefe9: mov r9, qword ptr [rbp - 8]
    r9 = v9927;

    // 0x1815feff1: add rcx, r11
    rcx = v10621;

    // 0x1815ff005: imul rax, rsi
    rax = t309;

    // 0x1815ff013: imul rdi, rsi
    rdi = t310;

    // 0x1815ff017: add rax, rdx
    rax = t311;

    // 0x1815ff01a: sub rdi, rdx
    rdi = t312;

    // 0x1815ff01d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6652;

    // 0x1815ff031: add rbx, rdi
    rbx = t313;

    // 0x1815ff034: add r8, rdi
    r8 = t314;

    // 0x1815ff037: add rdi, qword ptr [rbp - 0xa8]
    rdi = t315;

    // 0x1815ff042: add rax, rbx
    rax = v10674;

    // 0x1815ff045: sub r8, rbx
    r8 = v10718;

    // 0x1815ff048: sub rdi, rbx
    rdi = v10726;

    // 0x1815ff04f: add rax, r8
    rax = v10738;

    // 0x1815ff052: sub rdi, r8
    rdi = v10754;

    // 0x1815ff059: mov r11, r9
    r11 = v10637;

    // 0x1815ff05c: add rdi, rax
    rdi = v10766;

    // 0x1815ff066: mov rax, qword ptr [rbp - 0x140]
    rax = v6978;

    // 0x1815ff06d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6991;

    // 0x1815ff074: sub rax, rcx
    rax = t316;

    // 0x1815ff077: imul rax, r12
    rax = t317;

    // 0x1815ff07b: add rax, rcx
    rax = t318;

    // 0x1815ff085: mov r12, r13
    r12 = v10454;

    // 0x1815ff096: mov rsi, qword ptr [rbp - 0x148]
    rsi = v7011;

    // 0x1815ff0ad: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7189;

    // 0x1815ff0b1: imul rax, rdi
    rax = t319;

    // 0x1815ff0b5: add rsi, rax
    rsi = t320;

    // 0x1815ff0b8: add rdx, rsi
    rdx = t321;

    // 0x1815ff0bb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7344;

    // 0x1815ff0c2: sub r9, rdx
    r9 = t322;

    // 0x1815ff0cf: add rcx, r9
    rcx = t323;

    // 0x1815ff0d2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10015;

    // 0x1815ff0d6: sub rdx, rsi
    rdx = t324;

    // 0x1815ff0dd: sub rdx, r15
    rdx = v10914;

    // 0x1815ff0e0: mov rsi, rdx
    rsi = v10926;

    // 0x1815ff0ed: add rdx, rsi
    rdx = t325;

    // 0x1815ff0f4: sub rcx, r15
    rcx = v10904;

    // 0x1815ff0f7: sub rcx, rdx
    rcx = v10950;

    // 0x1815ff0fe: add rax, qword ptr [rbp - 0xb0]
    rax = t326;

    // 0x1815ff105: add rax, r15
    rax = v10970;

    // 0x1815ff108: add rax, rdx
    rax = v10978;

    // 0x1815ff10b: add rax, rcx
    rax = v10986;

    // 0x1815ff115: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7800;

    // 0x1815ff11c: or rcx, qword ptr [rbp - 0x18]
    rcx = v11013;

    // 0x1815ff120: mov rax, qword ptr [rbp - 0x88]
    rax = v7357;

    // 0x1815ff127: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8017;

    // 0x1815ff12b: sub rax, rdx
    rax = v11022;

    // 0x1815ff12e: mov r9, qword ptr [rbp - 0x28]
    r9 = v9631;

    // 0x1815ff132: or rcx, r9
    rcx = v11015;

    // 0x1815ff139: add rcx, rdx
    rcx = v11024;

    // 0x1815ff143: mov rax, qword ptr [rbp - 0x90]
    rax = v7370;

    // 0x1815ff14a: sub rax, r14
    rax = t327;

    // 0x1815ff14d: imul rax, qword ptr [rbp - 0x48]
    rax = v11068;

    // 0x1815ff152: add rax, r14
    rax = t328;

    // 0x1815ff166: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8395;

    // 0x1815ff16d: sub rax, rcx
    rax = t329;

    // 0x1815ff170: mov r8, qword ptr [rbp - 0x58]
    r8 = v9544;

    // 0x1815ff178: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7303;

    // 0x1815ff17f: add rcx, rdx
    rcx = t330;

    // 0x1815ff182: add rcx, rax
    rcx = v11119;

    // 0x1815ff18f: sub rax, rcx
    rax = t331;

    // 0x1815ff192: mov rsi, rcx
    rsi = v11127;

    // 0x1815ff19f: add rcx, rsi
    rcx = t332;

    // 0x1815ff1a6: add rcx, rax
    rcx = v11149;

    // 0x1815ff1ba: add rax, rdx
    rax = t333;

    // 0x1815ff1bd: add rax, qword ptr [rbp - 0xc0]
    rax = t334;

    // 0x1815ff1d5: imul rcx, rdi
    rcx = t335;

    // 0x1815ff1e3: add rax, rcx
    rax = t336;

    // 0x1815ff1eb: sub rcx, rax
    rcx = v11211;

    // 0x1815ff1f8: add rdx, rcx
    rdx = t337;

    // 0x1815ff200: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9144;

    // 0x1815ff204: or rdi, r10
    rdi = v10615;

    // 0x1815ff207: sub rcx, rdx
    rcx = v11229;

    // 0x1815ff214: add rsi, rcx
    rsi = t338;

    // 0x1815ff21b: sub rcx, rsi
    rcx = v11260;

    // 0x1815ff228: add rdi, rcx
    rdi = t339;

    // 0x1815ff22b: add rdi, 0x1a2cc
    rdi = t340;

    // 0x1815ff236: sub rcx, rdi
    rcx = v11282;

    // 0x1815ff243: add r8, rcx
    r8 = t341;

    // 0x1815ff24a: add rax, qword ptr [rbp - 0x150]
    rax = v7284;

    // 0x1815ff251: add rax, rdx
    rax = v11334;

    // 0x1815ff254: add rax, rsi
    rax = v11342;

    // 0x1815ff257: add rax, rdi
    rax = v11350;

    // 0x1815ff25a: add rax, r8
    rax = v11358;

    // 0x1815ff267: add rcx, rax
    rcx = t342;

    // 0x1815ff26a: add rcx, qword ptr [rbp - 0x30]
    rcx = t343;

    // 0x1815ff275: pop rbp
    rbp = v6623;

    // 0x1803e844e: mov rsp, r12
    rsp = v10842;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9841;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9951;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10101;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10340;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10435;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10643;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10788;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10823;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10994;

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
    rax = v11047;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11080;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18005d0ce: mov r13, rdx
    r13 = v11434;

    // 0x18005d0d1: mov r15, rcx
    r15 = v11432;

    // 0x18005d0de: imul rdx, rax
    rdx = t344;

    // 0x18005d0e2: mov rsi, rdx
    rsi = v11606;

    // 0x18005d0e5: shr rsi, 0x20
    rsi = t345;

    // 0x18005d0e9: mov rcx, rdx
    rcx = v11606;

    // 0x18005d0ec: shr rcx, 0x3c
    rcx = t346;

    // 0x18005d0f0: shr rsi, cl
    rsi = t347;

    // 0x18005d0f8: xor rsi, rdx
    rsi = t348;

    // 0x18005d0fb: imul rsi, rax
    rsi = t349;

    // 0x18005d0ff: xor rsi, r13
    rsi = t350;

    // 0x18005d102: shl r9, 0x33
    r9 = t351;

    // 0x18005d106: or r9, qword ptr [rsp + 0xc8]
    r9 = t352;

    // 0x18005d113: mov rbx, qword ptr [r9]
    rbx = 0x0;

    // 0x18005d11a: mov bpl, 1
    rbp = t353;

    // 0x18005d130: movabs rdi, 0x7fffffffff
    rdi = 0x7fffffffff;

    // 0x18005d144: imul rax, rsi
    rax = t354;

    // 0x18005d152: xor r12, r13
    r12 = t355;

    // 0x18005d155: xor r12, rax
    r12 = t356;

    // 0x18005d158: imul ebp, esi, 0xb7752ab
    rbp = t357;

    // 0x18005d168: imul rax, rsi
    rax = t358;

    // 0x18005d173: sub r13, rax
    r13 = t359;

    // 0x18005d176: mov r14, rcx
    r14 = v11691;

    // 0x18005d179: lea rdx, [rcx + 0x20]
    rdx = 0x20;

    // 0x18005d17d: mov r8, r15
    r8 = v11602;

    // 0x18005d180: mov r9, r8
    r9 = v11764;

    // 0x18005d183: and r9, rdi
    r9 = t360;

    // 0x18005d186: shr r8, 0x27
    r8 = t361;

    // 0x18005d18a: mov rcx, r12
    rcx = v11732;

    // 0x18005d18d: call r13
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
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
    *(uint8_t*)0x7fff001fee7f = t369;
    *(uint8_t*)0x7fff001fee7e = t370;
    *(uint8_t*)0x7fff001fee7d = t371;
    *(uint8_t*)0x7fff001fee7c = t372;
    *(uint8_t*)0x7fff001fee7b = t373;
    *(uint8_t*)0x7fff001fee7a = t374;
    *(uint8_t*)0x7fff001fee79 = t375;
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
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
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
    *(uint8_t*)0x7fff001feebf = t383;
    *(uint8_t*)0x7fff001feebe = t384;
    *(uint8_t*)0x7fff001feebd = t385;
    *(uint8_t*)0x7fff001feebc = t386;
    *(uint8_t*)0x7fff001feebb = t387;
    *(uint8_t*)0x7fff001feeba = t388;
    *(uint8_t*)0x7fff001feeb9 = t389;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t390;
    *(uint8_t*)0x7fff001feec6 = t391;
    *(uint8_t*)0x7fff001feec5 = t392;
    *(uint8_t*)0x7fff001feec4 = t393;
    *(uint8_t*)0x7fff001feec3 = t394;
    *(uint8_t*)0x7fff001feec2 = t395;
    *(uint8_t*)0x7fff001feec1 = t396;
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
    *(uint8_t*)0x7fff001feee7 = t397;
    *(uint8_t*)0x7fff001feee6 = t398;
    *(uint8_t*)0x7fff001feee5 = t399;
    *(uint8_t*)0x7fff001feee4 = t400;
    *(uint8_t*)0x7fff001feee3 = t401;
    *(uint8_t*)0x7fff001feee2 = t402;
    *(uint8_t*)0x7fff001feee1 = t403;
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
    *(uint8_t*)0x7fff001feeff = t404;
    *(uint8_t*)0x7fff001feefe = t405;
    *(uint8_t*)0x7fff001feefd = t406;
    *(uint8_t*)0x7fff001feefc = t407;
    *(uint8_t*)0x7fff001feefb = t408;
    *(uint8_t*)0x7fff001feefa = t409;
    *(uint8_t*)0x7fff001feef9 = t410;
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
    *(uint8_t*)0x7fff001fef0f = t411;
    *(uint8_t*)0x7fff001fef0e = t412;
    *(uint8_t*)0x7fff001fef0d = t413;
    *(uint8_t*)0x7fff001fef0c = t414;
    *(uint8_t*)0x7fff001fef0b = t415;
    *(uint8_t*)0x7fff001fef0a = t416;
    *(uint8_t*)0x7fff001fef09 = t417;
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
    *(uint8_t*)0x7fff001fef37 = t418;
    *(uint8_t*)0x7fff001fef36 = t419;
    *(uint8_t*)0x7fff001fef35 = t420;
    *(uint8_t*)0x7fff001fef34 = t421;
    *(uint8_t*)0x7fff001fef33 = t422;
    *(uint8_t*)0x7fff001fef32 = t423;
    *(uint8_t*)0x7fff001fef31 = t424;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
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
    *(uint8_t*)0x7fff001fef7f = t432;
    *(uint8_t*)0x7fff001fef7e = t433;
    *(uint8_t*)0x7fff001fef7d = t434;
    *(uint8_t*)0x7fff001fef7c = t435;
    *(uint8_t*)0x7fff001fef7b = t436;
    *(uint8_t*)0x7fff001fef7a = t437;
    *(uint8_t*)0x7fff001fef79 = t438;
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
    *(uint8_t*)0x7fff001fefbf = t439;
    *(uint8_t*)0x7fff001fefbe = t440;
    *(uint8_t*)0x7fff001fefbd = t441;
    *(uint8_t*)0x7fff001fefbc = t442;
    *(uint8_t*)0x7fff001fefbb = t443;
    *(uint8_t*)0x7fff001fefba = t444;
    *(uint8_t*)0x7fff001fefb9 = t445;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a5d0a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18171c8b4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18171c8c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18171c8d7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1801788ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t439;
    *(uint8_t*)0x7fff001fee36 = t440;
    *(uint8_t*)0x7fff001fee35 = t441;
    *(uint8_t*)0x7fff001fee34 = t442;
    *(uint8_t*)0x7fff001fee33 = t443;
    *(uint8_t*)0x7fff001fee32 = t444;
    *(uint8_t*)0x7fff001fee31 = t445;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180178931: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1380b26a233372fb;

    // 0x180178946: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1380b26a233372fc;

    // 0x18017895b: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x64ed41b04a8051c2;

    // 0x180178964: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x180178971: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x64ed41b04a8051c1;

    // 0x18017897f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2895;

    // 0x1801789ab: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2942;

    // 0x1801789c2: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v2966;

    // 0x1801789cd: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2985;

    // 0x1801789db: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t446;
    *(uint8_t*)0x7fff001fed66 = t447;
    *(uint8_t*)0x7fff001fed65 = t448;
    *(uint8_t*)0x7fff001fed64 = t449;
    *(uint8_t*)0x7fff001fed63 = t450;
    *(uint8_t*)0x7fff001fed62 = t451;
    *(uint8_t*)0x7fff001fed61 = t452;
    *(uint64_t*)0x7fff001fed60 = v3000;

    // 0x1801789e7: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t453;
    *(uint8_t*)0x7fff001fed5e = t454;
    *(uint8_t*)0x7fff001fed5d = t455;
    *(uint8_t*)0x7fff001fed5c = t456;
    *(uint8_t*)0x7fff001fed5b = t457;
    *(uint8_t*)0x7fff001fed5a = t458;
    *(uint8_t*)0x7fff001fed59 = t459;
    *(uint64_t*)0x7fff001fed58 = v3013;

    // 0x1801789f6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t460;
    *(uint8_t*)0x7fff001fed26 = t461;
    *(uint8_t*)0x7fff001fed25 = t462;
    *(uint8_t*)0x7fff001fed24 = t463;
    *(uint8_t*)0x7fff001fed23 = t464;
    *(uint8_t*)0x7fff001fed22 = t465;
    *(uint8_t*)0x7fff001fed21 = t466;
    *(uint64_t*)0x7fff001fed20 = v3026;

    // 0x180178a05: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t467;
    *(uint8_t*)0x7fff001fedd6 = t468;
    *(uint8_t*)0x7fff001fedd5 = t469;
    *(uint8_t*)0x7fff001fedd4 = t470;
    *(uint8_t*)0x7fff001fedd3 = t471;
    *(uint8_t*)0x7fff001fedd2 = t472;
    *(uint8_t*)0x7fff001fedd1 = t473;
    *(uint64_t*)0x7fff001fedd0 = v3039;

    // 0x180178a11: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t474;
    *(uint8_t*)0x7fff001fed16 = t475;
    *(uint8_t*)0x7fff001fed15 = t476;
    *(uint8_t*)0x7fff001fed14 = t477;
    *(uint8_t*)0x7fff001fed13 = t478;
    *(uint8_t*)0x7fff001fed12 = t479;
    *(uint8_t*)0x7fff001fed11 = t480;
    *(uint64_t*)0x7fff001fed10 = v3052;

    // 0x180178a20: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x180178a2f: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v3078;

    // 0x180178a3e: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v3091;

    // 0x180178a4d: mov qword ptr [rbp - 0x118], r9
    *(uint64_t*)0x7fff001fed18 = v3104;

    // 0x180178a69: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3117;

    // 0x180178a71: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v3145;

    // 0x180178a7b: cmp esi, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x180178a99: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v3206;

    // 0x180178aa3: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180178adf: mov dword ptr [r11 + rsi], ebx
    *(uint32_t*)0x7fff001fece0 = 0xf525d0c5;

    // 0x180178b13: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xf4366a6062544f3c;

    // 0x180178b1c: mov dword ptr [rbp - 8], ebx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180178b32: mov ebx, r15d
    *(bytes<0>*)<sym> = t481;

    // 0x180178b3f: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t482;
    *(uint8_t*)0x7fff001fed56 = t483;
    *(uint8_t*)0x7fff001fed55 = t484;
    *(uint8_t*)0x7fff001fed54 = t485;
    *(uint8_t*)0x7fff001fed53 = t486;
    *(uint8_t*)0x7fff001fed52 = t487;
    *(uint8_t*)0x7fff001fed51 = t488;
    *(uint64_t*)0x7fff001fed50 = v3119;

    // 0x180178b59: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v3450;

    // 0x180178b70: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3477;

    // 0x180178b78: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3496;

    // 0x180178b86: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2891;

    // 0x180178ba7: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t489;
    *(uint8_t*)0x7fff001fed36 = t490;
    *(uint8_t*)0x7fff001fed35 = t491;
    *(uint8_t*)0x7fff001fed34 = t492;
    *(uint8_t*)0x7fff001fed33 = t493;
    *(uint8_t*)0x7fff001fed32 = t494;
    *(uint8_t*)0x7fff001fed31 = t495;
    *(uint64_t*)0x7fff001fed30 = v3565;

    // 0x180178bc8: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v3595;

    // 0x180178cf3: cmp r15, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x180178d30: and r10d, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x180178d98: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4125;

    // 0x180178de0: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4212;

    // 0x180178dfa: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v3968;

    // 0x180178e34: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdfbdac072b5f7f95;

    // 0x180178e3b: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4329;

    // 0x180178e52: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4348;

    // 0x180178e85: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v4419;

    // 0x180178f14: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4588;

    // 0x180178f57: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v4668;

    // 0x180178f81: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4722;

    // 0x180178fd2: movups xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint8_t*)0x50 = 0x0;
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint128_t*)0x48 = 0x0;

    // 0x180178ff1: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4846;

    // 0x18017900a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4870;

    // 0x180179043: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t498;
    *(uint8_t*)0x7fff001fee16 = t499;
    *(uint8_t*)0x7fff001fee15 = t500;
    *(uint8_t*)0x7fff001fee14 = t501;
    *(uint8_t*)0x7fff001fee13 = t502;
    *(uint8_t*)0x7fff001fee12 = t503;
    *(uint8_t*)0x7fff001fee11 = t504;
    *(uint64_t*)0x7fff001fee10 = v4739;

    // 0x180179167: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v5283;

    // 0x180179174: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5314;

    // 0x1801791d5: mov edx, edi
    *(bytes<0>*)<sym> = t505;

    // 0x1801791e3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t506;
    *(uint8_t*)0x7fff001fee16 = t507;
    *(uint8_t*)0x7fff001fee15 = t508;
    *(uint8_t*)0x7fff001fee14 = t509;
    *(uint8_t*)0x7fff001fee13 = t510;
    *(uint8_t*)0x7fff001fee12 = t511;
    *(uint8_t*)0x7fff001fee11 = t512;
    *(uint64_t*)0x7fff001fee10 = v5469;

    // 0x18017923d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t513;
    *(uint8_t*)0x7fff001fee0e = t514;
    *(uint8_t*)0x7fff001fee0d = t515;
    *(uint8_t*)0x7fff001fee0c = t516;
    *(uint8_t*)0x7fff001fee0b = t517;
    *(uint8_t*)0x7fff001fee0a = t518;
    *(uint8_t*)0x7fff001fee09 = t519;
    *(uint64_t*)0x7fff001fee08 = v5563;

    // 0x1801792cc: cmp eax, 0x48
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801792e8: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18017934e: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v5467;

    // 0x18017940a: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint64_t*)0x58 = v6117;

    // 0x180179412: or edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t520;

    // 0x18017943e: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t521;
    *(uint8_t*)0x7fff001fee46 = t522;
    *(uint8_t*)0x7fff001fee45 = t523;
    *(uint8_t*)0x7fff001fee44 = t524;
    *(uint8_t*)0x7fff001fee43 = t525;
    *(uint8_t*)0x7fff001fee42 = t526;
    *(uint8_t*)0x7fff001fee41 = t527;
    *(uint64_t*)0x7fff001fee40 = v6174;

    // 0x180179446: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t528;
    *(uint8_t*)0x7fff001fee7e = t529;
    *(uint8_t*)0x7fff001fee7d = t530;
    *(uint8_t*)0x7fff001fee7c = t531;
    *(uint8_t*)0x7fff001fee7b = t532;
    *(uint8_t*)0x7fff001fee7a = t533;
    *(uint8_t*)0x7fff001fee79 = t534;
    *(uint64_t*)0x7fff001fee78 = v6187;

    // 0x18017944b: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t535;
    *(uint8_t*)0x7fff001feebe = t536;
    *(uint8_t*)0x7fff001feebd = t537;
    *(uint8_t*)0x7fff001feebc = t538;
    *(uint8_t*)0x7fff001feebb = t539;
    *(uint8_t*)0x7fff001feeba = t540;
    *(uint8_t*)0x7fff001feeb9 = t541;
    *(uint64_t*)0x7fff001feeb8 = v5705;

    // 0x180179450: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t542;
    *(uint8_t*)0x7fff001feec6 = t543;
    *(uint8_t*)0x7fff001feec5 = t544;
    *(uint8_t*)0x7fff001feec4 = t545;
    *(uint8_t*)0x7fff001feec3 = t546;
    *(uint8_t*)0x7fff001feec2 = t547;
    *(uint8_t*)0x7fff001feec1 = t548;
    *(uint64_t*)0x7fff001feec0 = v5924;

    // 0x180179458: mov qword ptr [r12 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t549;
    *(uint8_t*)0x7fff001feee6 = t550;
    *(uint8_t*)0x7fff001feee5 = t551;
    *(uint8_t*)0x7fff001feee4 = t552;
    *(uint8_t*)0x7fff001feee3 = t553;
    *(uint8_t*)0x7fff001feee2 = t554;
    *(uint8_t*)0x7fff001feee1 = t555;
    *(uint64_t*)0x7fff001feee0 = v6003;

    // 0x180179460: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t556;
    *(uint8_t*)0x7fff001fef36 = t557;
    *(uint8_t*)0x7fff001fef35 = t558;
    *(uint8_t*)0x7fff001fef34 = t559;
    *(uint8_t*)0x7fff001fef33 = t560;
    *(uint8_t*)0x7fff001fef32 = t561;
    *(uint8_t*)0x7fff001fef31 = t562;
    *(uint64_t*)0x7fff001fef30 = v6041;

    // 0x180179468: mov qword ptr [r12 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t563;
    *(uint8_t*)0x7fff001fef66 = t564;
    *(uint8_t*)0x7fff001fef65 = t565;
    *(uint8_t*)0x7fff001fef64 = t566;
    *(uint8_t*)0x7fff001fef63 = t567;
    *(uint8_t*)0x7fff001fef62 = t568;
    *(uint8_t*)0x7fff001fef61 = t569;
    *(uint64_t*)0x7fff001fef60 = v6065;

    // 0x18017948e: mov qword ptr [r12 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v6296;

    // 0x180179496: mov qword ptr [r12 + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v6288;

    // 0x180179504: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6426;

    // 0x1815fe331: push rbp
    *(uint8_t*)0x7fff001fee37 = t570;
    *(uint8_t*)0x7fff001fee36 = t571;
    *(uint8_t*)0x7fff001fee35 = t572;
    *(uint8_t*)0x7fff001fee34 = t573;
    *(uint8_t*)0x7fff001fee33 = t574;
    *(uint8_t*)0x7fff001fee32 = t575;
    *(uint8_t*)0x7fff001fee31 = t576;
    *(uint64_t*)0x7fff001fee30 = v6623;

    // 0x1815fe36d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf2b3cdb21d3aa460;

    // 0x1815fe374: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6682;

    // 0x1815fe39c: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v6652;

    // 0x1815fe418: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t577;
    *(uint8_t*)0x7fff001fee2e = t578;
    *(uint8_t*)0x7fff001fee2d = t579;
    *(uint8_t*)0x7fff001fee2c = t580;
    *(uint8_t*)0x7fff001fee2b = t581;
    *(uint8_t*)0x7fff001fee2a = t582;
    *(uint8_t*)0x7fff001fee29 = t583;
    *(uint64_t*)0x7fff001fee28 = v6758;

    // 0x1815fe43f: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t584;
    *(uint8_t*)0x7fff001fed8e = t585;
    *(uint8_t*)0x7fff001fed8d = t586;
    *(uint8_t*)0x7fff001fed8c = t587;
    *(uint8_t*)0x7fff001fed8b = t588;
    *(uint8_t*)0x7fff001fed8a = t589;
    *(uint8_t*)0x7fff001fed89 = t590;
    *(uint64_t*)0x7fff001fed88 = v6932;

    // 0x1815fe450: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t591;
    *(uint8_t*)0x7fff001fee16 = t592;
    *(uint8_t*)0x7fff001fee15 = t593;
    *(uint8_t*)0x7fff001fee14 = t594;
    *(uint8_t*)0x7fff001fee13 = t595;
    *(uint8_t*)0x7fff001fee12 = t596;
    *(uint8_t*)0x7fff001fee11 = t597;
    *(uint64_t*)0x7fff001fee10 = v6843;

    // 0x1815fe469: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v6978;

    // 0x1815fe473: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t598;
    *(uint8_t*)0x7fff001fecfe = t599;
    *(uint8_t*)0x7fff001fecfd = t600;
    *(uint8_t*)0x7fff001fecfc = t601;
    *(uint8_t*)0x7fff001fecfb = t602;
    *(uint8_t*)0x7fff001fecfa = t603;
    *(uint8_t*)0x7fff001fecf9 = t604;
    *(uint64_t*)0x7fff001fecf8 = v6991;

    // 0x1815fe487: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x43;
    *(uint8_t*)0x7fff001fecee = 0xc4;
    *(uint8_t*)0x7fff001feced = 0x29;
    *(uint8_t*)0x7fff001fecec = 0xce;
    *(uint8_t*)0x7fff001feceb = 0x8c;
    *(uint8_t*)0x7fff001fecea = 0x7a;
    *(uint8_t*)0x7fff001fece9 = 0x55;
    *(uint64_t*)0x7fff001fece8 = v7011;

    // 0x1815fe4a1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v7039;

    // 0x1815fe4ea: cmp r11, rcx
    *(bytes<0>*)<sym> = t605;

    // 0x1815fe4ff: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7170;

    // 0x1815fe506: and r8d, edi
    *(bytes<0>*)<sym> = t606;

    // 0x1815fe510: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t607;
    *(uint8_t*)0x7fff001fed3e = t608;
    *(uint8_t*)0x7fff001fed3d = t609;
    *(uint8_t*)0x7fff001fed3c = t610;
    *(uint8_t*)0x7fff001fed3b = t611;
    *(uint8_t*)0x7fff001fed3a = t612;
    *(uint8_t*)0x7fff001fed39 = t613;
    *(uint64_t*)0x7fff001fed38 = v7198;

    // 0x1815fe533: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t614;
    *(uint8_t*)0x7fff001fedfe = t615;
    *(uint8_t*)0x7fff001fedfd = t616;
    *(uint8_t*)0x7fff001fedfc = t617;
    *(uint8_t*)0x7fff001fedfb = t618;
    *(uint8_t*)0x7fff001fedfa = t619;
    *(uint8_t*)0x7fff001fedf9 = t620;
    *(uint64_t*)0x7fff001fedf8 = v7229;

    // 0x1815fe53c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t621;
    *(uint8_t*)0x7fff001fed36 = t622;
    *(uint8_t*)0x7fff001fed35 = t623;
    *(uint8_t*)0x7fff001fed34 = t624;
    *(uint8_t*)0x7fff001fed33 = t625;
    *(uint8_t*)0x7fff001fed32 = t626;
    *(uint8_t*)0x7fff001fed31 = t627;
    *(uint64_t*)0x7fff001fed30 = v7248;

    // 0x1815fe551: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t628;
    *(uint8_t*)0x7fff001fedf6 = t629;
    *(uint8_t*)0x7fff001fedf5 = t630;
    *(uint8_t*)0x7fff001fedf4 = t631;
    *(uint8_t*)0x7fff001fedf3 = t632;
    *(uint8_t*)0x7fff001fedf2 = t633;
    *(uint8_t*)0x7fff001fedf1 = t634;
    *(uint64_t*)0x7fff001fedf0 = v7189;

    // 0x1815fe55a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t635;
    *(uint8_t*)0x7fff001fece6 = t636;
    *(uint8_t*)0x7fff001fece5 = t637;
    *(uint8_t*)0x7fff001fece4 = t638;
    *(uint8_t*)0x7fff001fece3 = t639;
    *(uint8_t*)0x7fff001fece2 = t640;
    *(uint8_t*)0x7fff001fece1 = t641;
    *(uint64_t*)0x7fff001fece0 = v7284;

    // 0x1815fe565: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t642;
    *(uint8_t*)0x7fff001fed7e = t643;
    *(uint8_t*)0x7fff001fed7d = t644;
    *(uint8_t*)0x7fff001fed7c = t645;
    *(uint8_t*)0x7fff001fed7b = t646;
    *(uint8_t*)0x7fff001fed7a = t647;
    *(uint8_t*)0x7fff001fed79 = t648;
    *(uint64_t*)0x7fff001fed78 = v7303;

    // 0x1815fe579: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t649;
    *(uint8_t*)0x7fff001fed16 = t650;
    *(uint8_t*)0x7fff001fed15 = t651;
    *(uint8_t*)0x7fff001fed14 = t652;
    *(uint8_t*)0x7fff001fed13 = t653;
    *(uint8_t*)0x7fff001fed12 = t654;
    *(uint8_t*)0x7fff001fed11 = t655;
    *(uint64_t*)0x7fff001fed10 = v7318;

    // 0x1815fe588: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t656;
    *(uint8_t*)0x7fff001fed9e = t657;
    *(uint8_t*)0x7fff001fed9d = t658;
    *(uint8_t*)0x7fff001fed9c = t659;
    *(uint8_t*)0x7fff001fed9b = t660;
    *(uint8_t*)0x7fff001fed9a = t661;
    *(uint8_t*)0x7fff001fed99 = t662;
    *(uint64_t*)0x7fff001fed98 = v7331;

    // 0x1815fe597: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t663;
    *(uint8_t*)0x7fff001fed96 = t664;
    *(uint8_t*)0x7fff001fed95 = t665;
    *(uint8_t*)0x7fff001fed94 = t666;
    *(uint8_t*)0x7fff001fed93 = t667;
    *(uint8_t*)0x7fff001fed92 = t668;
    *(uint8_t*)0x7fff001fed91 = t669;
    *(uint64_t*)0x7fff001fed90 = v7344;

    // 0x1815fe5a6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7357;

    // 0x1815fe5b5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t670;
    *(uint8_t*)0x7fff001feda6 = t671;
    *(uint8_t*)0x7fff001feda5 = t672;
    *(uint8_t*)0x7fff001feda4 = t673;
    *(uint8_t*)0x7fff001feda3 = t674;
    *(uint8_t*)0x7fff001feda2 = t675;
    *(uint8_t*)0x7fff001feda1 = t676;
    *(uint64_t*)0x7fff001feda0 = v7370;

    // 0x1815fe5d3: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x7fff001ff02f = t598;
    *(uint8_t*)0x7fff001ff02e = t599;
    *(uint8_t*)0x7fff001ff02d = t600;
    *(uint8_t*)0x7fff001ff02c = t601;
    *(uint8_t*)0x7fff001ff02b = t602;
    *(uint8_t*)0x7fff001ff02a = t603;
    *(uint8_t*)0x7fff001ff029 = t604;
    *(uint64_t*)0x7fff001ff028 = v6991;

    // 0x1815fe62b: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t677;
    *(uint8_t*)0x7fff001fee06 = t678;
    *(uint8_t*)0x7fff001fee05 = t679;
    *(uint8_t*)0x7fff001fee04 = t680;
    *(uint8_t*)0x7fff001fee03 = t681;
    *(uint8_t*)0x7fff001fee02 = t682;
    *(uint8_t*)0x7fff001fee01 = t683;
    *(uint64_t*)0x7fff001fee00 = v7480;

    // 0x1815fe640: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t684;
    *(uint8_t*)0x7fff001fed5e = t685;
    *(uint8_t*)0x7fff001fed5d = t686;
    *(uint8_t*)0x7fff001fed5c = t687;
    *(uint8_t*)0x7fff001fed5b = t688;
    *(uint8_t*)0x7fff001fed5a = t689;
    *(uint8_t*)0x7fff001fed59 = t690;
    *(uint64_t*)0x7fff001fed58 = v7501;

    // 0x1815fe64a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t691;
    *(uint8_t*)0x7fff001fed4e = t692;
    *(uint8_t*)0x7fff001fed4d = t693;
    *(uint8_t*)0x7fff001fed4c = t694;
    *(uint8_t*)0x7fff001fed4b = t695;
    *(uint8_t*)0x7fff001fed4a = t696;
    *(uint8_t*)0x7fff001fed49 = t697;
    *(uint64_t*)0x7fff001fed48 = v7520;

    // 0x1815fe664: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t698;
    *(uint8_t*)0x7fff001fed26 = t699;
    *(uint8_t*)0x7fff001fed25 = t700;
    *(uint8_t*)0x7fff001fed24 = t701;
    *(uint8_t*)0x7fff001fed23 = t702;
    *(uint8_t*)0x7fff001fed22 = t703;
    *(uint8_t*)0x7fff001fed21 = t704;
    *(uint64_t*)0x7fff001fed20 = v7558;

    // 0x1815fe672: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t705;
    *(uint8_t*)0x7fff001fed2e = t706;
    *(uint8_t*)0x7fff001fed2d = t707;
    *(uint8_t*)0x7fff001fed2c = t708;
    *(uint8_t*)0x7fff001fed2b = t709;
    *(uint8_t*)0x7fff001fed2a = t710;
    *(uint8_t*)0x7fff001fed29 = t711;
    *(uint64_t*)0x7fff001fed28 = v7578;

    // 0x1815fe68a: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t712;
    *(uint8_t*)0x7fff001fed1e = t713;
    *(uint8_t*)0x7fff001fed1d = t714;
    *(uint8_t*)0x7fff001fed1c = t715;
    *(uint8_t*)0x7fff001fed1b = t716;
    *(uint8_t*)0x7fff001fed1a = t717;
    *(uint8_t*)0x7fff001fed19 = t718;
    *(uint64_t*)0x7fff001fed18 = v7599;

    // 0x1815fe694: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t719;
    *(uint8_t*)0x7fff001fed0e = t720;
    *(uint8_t*)0x7fff001fed0d = t721;
    *(uint8_t*)0x7fff001fed0c = t722;
    *(uint8_t*)0x7fff001fed0b = t723;
    *(uint8_t*)0x7fff001fed0a = t724;
    *(uint8_t*)0x7fff001fed09 = t725;
    *(uint64_t*)0x7fff001fed08 = v7618;

    // 0x1815fe6a5: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t726;
    *(uint8_t*)0x7fff001fed66 = t727;
    *(uint8_t*)0x7fff001fed65 = t728;
    *(uint8_t*)0x7fff001fed64 = t729;
    *(uint8_t*)0x7fff001fed63 = t730;
    *(uint8_t*)0x7fff001fed62 = t731;
    *(uint8_t*)0x7fff001fed61 = t732;
    *(uint64_t*)0x7fff001fed60 = v7316;

    // 0x1815fe6c0: or r15d, r10d
    *(bytes<0>*)<sym> = t733;

    // 0x1815fe6c3: cmp rdi, r9
    *(bytes<0>*)<sym> = t734;

    // 0x1815fe6c6: adc ebx, r10d
    *(bytes<0>*)<sym> = t735;

    // 0x1815fe6cc: cmp rdi, rsi
    *(bytes<0>*)<sym> = t736;

    // 0x1815fe6cf: sbb ebx, r15d
    *(bytes<0>*)<sym> = t737;

    // 0x1815fe6d9: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t738;
    *(uint8_t*)0x7fff001fed6e = t739;
    *(uint8_t*)0x7fff001fed6d = t740;
    *(uint8_t*)0x7fff001fed6c = t741;
    *(uint8_t*)0x7fff001fed6b = t742;
    *(uint8_t*)0x7fff001fed6a = t743;
    *(uint8_t*)0x7fff001fed69 = t744;
    *(uint64_t*)0x7fff001fed68 = v7738;

    // 0x1815fe6ea: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x7fff001ff027 = t738;
    *(uint8_t*)0x7fff001ff026 = t739;
    *(uint8_t*)0x7fff001ff025 = t740;
    *(uint8_t*)0x7fff001ff024 = t741;
    *(uint8_t*)0x7fff001ff023 = t742;
    *(uint8_t*)0x7fff001ff022 = t743;
    *(uint8_t*)0x7fff001ff021 = t744;
    *(uint64_t*)0x7fff001ff020 = v7738;

    // 0x1815fe70e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2aed3570337f4fe7;

    // 0x1815fe715: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7800;

    // 0x1815fe729: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2aed3570337f4fe8;

    // 0x1815fe73d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa35a7c02bbaff636;

    // 0x1815fe74e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa35a7c02bbaff635;

    // 0x1815fe751: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v7402;

    // 0x1815fe75d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7874;

    // 0x1815fe7b1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7989;

    // 0x1815fe7b9: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v7830;

    // 0x1815fe7d3: cmp edi, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815fe7e8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8017;

    // 0x1815fe7f3: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815fe821: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815fe85e: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815fe872: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v6172;

    // 0x1815fe895: mov dword ptr [rdx + r8], esi
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x1;
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x1815fe8d6: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t745;
    *(uint8_t*)0x7fff001fed56 = t746;
    *(uint8_t*)0x7fff001fed55 = t747;
    *(uint8_t*)0x7fff001fed54 = t748;
    *(uint8_t*)0x7fff001fed53 = t749;
    *(uint8_t*)0x7fff001fed52 = t750;
    *(uint8_t*)0x7fff001fed51 = t751;
    *(uint64_t*)0x7fff001fed50 = v8395;

    // 0x1815fe97b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8580;

    // 0x1815fe9d9: cmp r12, rax
    *(bytes<0>*)<sym> = 0xccaec93e0f3423c9;

    // 0x1815fea12: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8751;

    // 0x1815feaff: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9037;

    // 0x1815feb49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbe8126768e295954;

    // 0x1815feb5c: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9144;

    // 0x1815fecb2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9544;

    // 0x1815fed07: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t752;
    *(uint8_t*)0x7fff001fed76 = t753;
    *(uint8_t*)0x7fff001fed75 = t754;
    *(uint8_t*)0x7fff001fed74 = t755;
    *(uint8_t*)0x7fff001fed73 = t756;
    *(uint8_t*)0x7fff001fed72 = t757;
    *(uint8_t*)0x7fff001fed71 = t758;
    *(uint64_t*)0x7fff001fed70 = v9649;

    // 0x1815fed34: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9631;

    // 0x1815fed4c: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t759;
    *(uint8_t*)0x7fff001fee06 = t760;
    *(uint8_t*)0x7fff001fee05 = t761;
    *(uint8_t*)0x7fff001fee04 = t762;
    *(uint8_t*)0x7fff001fee03 = t763;
    *(uint8_t*)0x7fff001fee02 = t764;
    *(uint8_t*)0x7fff001fee01 = t765;
    *(uint64_t*)0x7fff001fee00 = v9752;

    // 0x1815fed96: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t759;
    *(uint8_t*)0x7fff001fee46 = t760;
    *(uint8_t*)0x7fff001fee45 = t761;
    *(uint8_t*)0x7fff001fee44 = t762;
    *(uint8_t*)0x7fff001fee43 = t763;
    *(uint8_t*)0x7fff001fee42 = t764;
    *(uint8_t*)0x7fff001fee41 = t765;
    *(uint64_t*)0x7fff001fee40 = v9752;

    // 0x1815fed99: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t766;
    *(uint8_t*)0x7fff001fee4e = t767;
    *(uint8_t*)0x7fff001fee4d = t768;
    *(uint8_t*)0x7fff001fee4c = t769;
    *(uint8_t*)0x7fff001fee4b = t770;
    *(uint8_t*)0x7fff001fee4a = t771;
    *(uint8_t*)0x7fff001fee49 = t772;
    *(uint64_t*)0x7fff001fee48 = v9841;

    // 0x1815fedde: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9927;

    // 0x1815fede5: mov qword ptr [r10 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t773;
    *(uint8_t*)0x7fff001fee7e = t774;
    *(uint8_t*)0x7fff001fee7d = t775;
    *(uint8_t*)0x7fff001fee7c = t776;
    *(uint8_t*)0x7fff001fee7b = t777;
    *(uint8_t*)0x7fff001fee7a = t778;
    *(uint8_t*)0x7fff001fee79 = t779;
    *(uint64_t*)0x7fff001fee78 = v9951;

    // 0x1815fee26: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x8b;
    *(uint8_t*)0x7fff001fedfe = 0x6c;
    *(uint8_t*)0x7fff001fedfd = 0xc6;
    *(uint8_t*)0x7fff001fedfc = 0x39;
    *(uint8_t*)0x7fff001fedfb = 0xe6;
    *(uint8_t*)0x7fff001fedfa = 0x2a;
    *(uint8_t*)0x7fff001fedf9 = 0x8a;
    *(uint64_t*)0x7fff001fedf8 = v10015;

    // 0x1815fee5b: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t780;
    *(uint8_t*)0x7fff001feebe = t781;
    *(uint8_t*)0x7fff001feebd = t782;
    *(uint8_t*)0x7fff001feebc = t783;
    *(uint8_t*)0x7fff001feebb = t784;
    *(uint8_t*)0x7fff001feeba = t785;
    *(uint8_t*)0x7fff001feeb9 = t786;
    *(uint64_t*)0x7fff001feeb8 = v10101;

    // 0x1815feec6: cmp r9, rdx
    *(bytes<0>*)<sym> = v10190;

    // 0x1815feec9: adc r14d, ecx
    *(bytes<0>*)<sym> = t787;

    // 0x1815feed9: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815fef0d: mov qword ptr [rdx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t788;
    *(uint8_t*)0x7fff001feec6 = t789;
    *(uint8_t*)0x7fff001feec5 = t790;
    *(uint8_t*)0x7fff001feec4 = t791;
    *(uint8_t*)0x7fff001feec3 = t792;
    *(uint8_t*)0x7fff001feec2 = t793;
    *(uint8_t*)0x7fff001feec1 = t794;
    *(uint64_t*)0x7fff001feec0 = v10340;

    // 0x1815fef20: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10367;

    // 0x1815fef3f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10413;

    // 0x1815fef4a: mov qword ptr [rdx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t795;
    *(uint8_t*)0x7fff001feee6 = t796;
    *(uint8_t*)0x7fff001feee5 = t797;
    *(uint8_t*)0x7fff001feee4 = t798;
    *(uint8_t*)0x7fff001feee3 = t799;
    *(uint8_t*)0x7fff001feee2 = t800;
    *(uint8_t*)0x7fff001feee1 = t801;
    *(uint64_t*)0x7fff001feee0 = v10435;

    // 0x1815fef84: cmp rax, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815fefbd: cmp rcx, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815feff4: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t802;
    *(uint8_t*)0x7fff001fef0e = t803;
    *(uint8_t*)0x7fff001fef0d = t804;
    *(uint8_t*)0x7fff001fef0c = t805;
    *(uint8_t*)0x7fff001fef0b = t806;
    *(uint8_t*)0x7fff001fef0a = t807;
    *(uint8_t*)0x7fff001fef09 = t808;
    *(uint64_t*)0x7fff001fef08 = v10643;

    // 0x1815ff05f: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t809;
    *(uint8_t*)0x7fff001fef36 = t810;
    *(uint8_t*)0x7fff001fef35 = t811;
    *(uint8_t*)0x7fff001fef34 = t812;
    *(uint8_t*)0x7fff001fef33 = t813;
    *(uint8_t*)0x7fff001fef32 = t814;
    *(uint8_t*)0x7fff001fef31 = t815;
    *(uint64_t*)0x7fff001fef30 = v10788;

    // 0x1815ff07e: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t816;
    *(uint8_t*)0x7fff001fef3e = t817;
    *(uint8_t*)0x7fff001fef3d = t818;
    *(uint8_t*)0x7fff001fef3c = t819;
    *(uint8_t*)0x7fff001fef3b = t820;
    *(uint8_t*)0x7fff001fef3a = t821;
    *(uint8_t*)0x7fff001fef39 = t822;
    *(uint64_t*)0x7fff001fef38 = v10823;

    // 0x1815ff10e: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t823;
    *(uint8_t*)0x7fff001fef66 = t824;
    *(uint8_t*)0x7fff001fef65 = t825;
    *(uint8_t*)0x7fff001fef64 = t826;
    *(uint8_t*)0x7fff001fef63 = t827;
    *(uint8_t*)0x7fff001fef62 = t828;
    *(uint8_t*)0x7fff001fef61 = t829;
    *(uint64_t*)0x7fff001fef60 = v10994;

    // 0x1815ff13c: mov qword ptr [r13 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v11047;

    // 0x1815ff155: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t830;
    *(uint8_t*)0x7fff001fefbe = t831;
    *(uint8_t*)0x7fff001fefbd = t832;
    *(uint8_t*)0x7fff001fefbc = t833;
    *(uint8_t*)0x7fff001fefbb = t834;
    *(uint8_t*)0x7fff001fefba = t835;
    *(uint8_t*)0x7fff001fefb9 = t836;
    *(uint64_t*)0x7fff001fefb8 = v11080;

    // 0x1815ff1a9: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t837;
    *(uint8_t*)0x7fff001fefde = t838;
    *(uint8_t*)0x7fff001fefdd = t839;
    *(uint8_t*)0x7fff001fefdc = t840;
    *(uint8_t*)0x7fff001fefdb = t841;
    *(uint8_t*)0x7fff001fefda = t842;
    *(uint8_t*)0x7fff001fefd9 = t843;
    *(uint64_t*)0x7fff001fefd8 = v11161;

    // 0x1815ff1c4: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t844;
    *(uint8_t*)0x7fff001fefe6 = t845;
    *(uint8_t*)0x7fff001fefe5 = t846;
    *(uint8_t*)0x7fff001fefe4 = t847;
    *(uint8_t*)0x7fff001fefe3 = t848;
    *(uint8_t*)0x7fff001fefe2 = t849;
    *(uint8_t*)0x7fff001fefe1 = t850;
    *(uint64_t*)0x7fff001fefe0 = v11190;

    // 0x1803e8451: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x1803e8456;

    // 0x1803e845e: call 0x18005d0be
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x1803e8463;

    // 0x18005d0be: push r15
    *(uint8_t*)0x7fff001feff7 = t851;
    *(uint8_t*)0x7fff001feff6 = t852;
    *(uint8_t*)0x7fff001feff5 = t853;
    *(uint8_t*)0x7fff001feff4 = t854;
    *(uint8_t*)0x7fff001feff3 = t855;
    *(uint8_t*)0x7fff001feff2 = t856;
    *(uint8_t*)0x7fff001feff1 = t857;
    *(uint64_t*)0x7fff001feff0 = v11440;

    // 0x18005d0c0: push r14
    *(uint8_t*)0x7fff001fefef = t858;
    *(uint8_t*)0x7fff001fefee = t859;
    *(uint8_t*)0x7fff001fefed = t860;
    *(uint8_t*)0x7fff001fefec = t861;
    *(uint8_t*)0x7fff001fefeb = t862;
    *(uint8_t*)0x7fff001fefea = t863;
    *(uint8_t*)0x7fff001fefe9 = t864;
    *(uint64_t*)0x7fff001fefe8 = v11444;

    // 0x18005d0c2: push r13
    *(uint8_t*)0x7fff001fefe7 = t865;
    *(uint8_t*)0x7fff001fefe6 = t866;
    *(uint8_t*)0x7fff001fefe5 = t867;
    *(uint8_t*)0x7fff001fefe4 = t868;
    *(uint8_t*)0x7fff001fefe3 = t869;
    *(uint8_t*)0x7fff001fefe2 = t870;
    *(uint8_t*)0x7fff001fefe1 = t871;
    *(uint64_t*)0x7fff001fefe0 = v11464;

    // 0x18005d0c4: push r12
    *(uint8_t*)0x7fff001fefdf = t872;
    *(uint8_t*)0x7fff001fefde = t873;
    *(uint8_t*)0x7fff001fefdd = t874;
    *(uint8_t*)0x7fff001fefdc = t875;
    *(uint8_t*)0x7fff001fefdb = t876;
    *(uint8_t*)0x7fff001fefda = t877;
    *(uint8_t*)0x7fff001fefd9 = t878;
    *(uint64_t*)0x7fff001fefd8 = v11454;

    // 0x18005d0c6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t879;
    *(uint8_t*)0x7fff001fefd6 = t880;
    *(uint8_t*)0x7fff001fefd5 = t881;
    *(uint8_t*)0x7fff001fefd4 = t882;
    *(uint8_t*)0x7fff001fefd3 = t883;
    *(uint8_t*)0x7fff001fefd2 = t884;
    *(uint8_t*)0x7fff001fefd1 = t885;
    *(uint64_t*)0x7fff001fefd0 = v11460;

    // 0x18005d0c7: push rdi
    *(uint8_t*)0x7fff001fefcf = t886;
    *(uint8_t*)0x7fff001fefce = t887;
    *(uint8_t*)0x7fff001fefcd = t888;
    *(uint8_t*)0x7fff001fefcc = t889;
    *(uint8_t*)0x7fff001fefcb = t890;
    *(uint8_t*)0x7fff001fefca = t891;
    *(uint8_t*)0x7fff001fefc9 = t892;
    *(uint64_t*)0x7fff001fefc8 = v11418;

    // 0x18005d0c8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t893;
    *(uint8_t*)0x7fff001fefc6 = t894;
    *(uint8_t*)0x7fff001fefc5 = t895;
    *(uint8_t*)0x7fff001fefc4 = t896;
    *(uint8_t*)0x7fff001fefc3 = t897;
    *(uint8_t*)0x7fff001fefc2 = t898;
    *(uint8_t*)0x7fff001fefc1 = t899;
    *(uint64_t*)0x7fff001fefc0 = v11474;

    // 0x18005d0c9: push rbx
    *(uint8_t*)0x7fff001fefbf = t900;
    *(uint8_t*)0x7fff001fefbe = t901;
    *(uint8_t*)0x7fff001fefbd = t902;
    *(uint8_t*)0x7fff001fefbc = t903;
    *(uint8_t*)0x7fff001fefbb = t904;
    *(uint8_t*)0x7fff001fefba = t905;
    *(uint8_t*)0x7fff001fefb9 = t906;
    *(uint64_t*)0x7fff001fefb8 = v11452;

    // 0x18005d0f3: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fefb7 = t907;
    *(uint8_t*)0x7fff001fefb6 = t908;
    *(uint8_t*)0x7fff001fefb5 = t909;
    *(uint8_t*)0x7fff001fefb4 = t910;
    *(uint8_t*)0x7fff001fefb3 = t911;
    *(uint8_t*)0x7fff001fefb2 = t912;
    *(uint8_t*)0x7fff001fefb1 = t913;
    *(uint64_t*)0x7fff001fefb0 = v11424;

    // 0x18005d10e: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fef97 = t914;
    *(uint8_t*)0x7fff001fef96 = t915;
    *(uint8_t*)0x7fff001fef95 = t916;
    *(uint8_t*)0x7fff001fef94 = t917;
    *(uint8_t*)0x7fff001fef93 = t918;
    *(uint8_t*)0x7fff001fef92 = t919;
    *(uint8_t*)0x7fff001fef91 = t920;
    *(uint64_t*)0x7fff001fef90 = v11671;

    // 0x18005d11d: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18005d121: mov qword ptr [rsp + 0x38], r13
    *(uint8_t*)0x7fff001fef9f = t921;
    *(uint8_t*)0x7fff001fef9e = t922;
    *(uint8_t*)0x7fff001fef9d = t923;
    *(uint8_t*)0x7fff001fef9c = t924;
    *(uint8_t*)0x7fff001fef9b = t925;
    *(uint8_t*)0x7fff001fef9a = t926;
    *(uint8_t*)0x7fff001fef99 = t927;
    *(uint64_t*)0x7fff001fef98 = v11600;

    // 0x18005d158: imul ebp, esi, 0xb7752ab
    *(bytes<0>*)<sym> = t928;

    // 0x18005d18d: call r13
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x5;
    *(uint8_t*)0x7fff001fef59 = 0xd1;
    *(uint64_t*)0x7fff001fef58 = 0x18005d190;

    // 0xab9caf17ef6f4880: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0xab9caf17ef6f4882: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0xab9caf17ef6f4884: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0xab9caf17ef6f4886: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0xab9caf17ef6f4888: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0xab9caf17ef6f488a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0xab9caf17ef6f488c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0xab9caf17ef6f488e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0xab9caf17ef6f4890: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0xab9caf17ef6f4892: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0xab9caf17ef6f4894: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0xab9caf17ef6f4896: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0xab9caf17ef6f4898: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0xab9caf17ef6f489a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0xab9caf17ef6f489c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0xab9caf17ef6f489e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0xab9caf17ef6f48a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0xab9caf17ef6f48a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0xab9caf17ef6f48a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0xab9caf17ef6f48a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0xab9caf17ef6f48a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0xab9caf17ef6f48aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0xab9caf17ef6f48ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0xab9caf17ef6f48ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0xab9caf17ef6f48b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xab9caf17ef6f48b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xab9caf17ef6f48b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xab9caf17ef6f48b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0xab9caf17ef6f48b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0xab9caf17ef6f48ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0xab9caf17ef6f48bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0xab9caf17ef6f48be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xab9caf17ef6f48c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xab9caf17ef6f48c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xab9caf17ef6f48c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xab9caf17ef6f48c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xab9caf17ef6f48c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xab9caf17ef6f48ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xab9caf17ef6f48cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xab9caf17ef6f48ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xab9caf17ef6f48d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;
```
