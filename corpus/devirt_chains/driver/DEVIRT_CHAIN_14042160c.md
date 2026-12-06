# Devirtualized pseudocode — chain driver_14042160c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042160c` |
| seed | `0xe71fa4e702a86fdd` |
| insns_emulated | `4000` |
| expected_insns | `1534` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc05e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1467 |
| raw mem_writes | 6257 |
| stmts after lifting | 3069 |
| constant-only writes before fold | 1478 |
| constant-only writes after fold  | 1478 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 837 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc060
```

## CSE common sub-expressions

```
    t1 = (v2923 * v2792)
    t2 = (v2944 ^ v2942)
    t3 = (v2959 * v2942)
    t4 = (v2970 >> 0x3c)
    t5 = (v2979 >> 0x20)
    t6 = (v2981 >> (zext<64>(extract<7:0>(v2972)) & 0x3f))
    t7 = zext<?>(v2995)
    t8 = (v2946 ^ v3003)
    t9 = (v3005 * v3003)
   t10 = (v3016 >> 0x3c)
   t11 = (v3025 >> 0x20)
   t12 = (v3027 >> (zext<64>(extract<7:0>(v3018)) & 0x3f))
   t13 = zext<?>(v3041)
   t14 = zext<?>(v3046)
   t15 = zext<?>(v3054)
   t16 = zext<?>(v3072)
   t17 = zext<?>(v3084)
   t18 = zext<?>(v3092)
   t19 = zext<?>(v3100)
   t20 = zext<?>(v3109)
   t21 = zext<?>(v3125)
   t22 = zext<?>(v3130)
   t23 = zext<?>(v3133)
   t24 = concat(extract<63:8>(v3080), (extract<7:0>(v3072) ^ 0x9))
   t25 = concat(extract<63:8>(v3080), ((extract<7:0>(v3072) ^ 0x9) + 0x4c))
   t26 = zext<?>(v3158)
   t27 = zext<?>(v3163)
   t28 = zext<?>(v3188)
   t29 = zext<?>(v3195)
   t30 = zext<?>(v3205)
   t31 = zext<?>(v3213)
   t32 = (v3232 * v3214)
   t33 = (v3380 * v2929)
   t34 = zext<?>(v3388)
   t35 = zext<?>(v3391)
   t36 = zext<?>(v3408)
   t37 = zext<?>(v3411)
   t38 = zext<?>(v3419)
   t39 = zext<?>(v3422)
   t40 = zext<?>(v3431)
   t41 = (v3448 >> 0x17)
   t42 = zext<?>(v3457)
   t43 = zext<?>(v3460)
   t44 = zext<?>(v3500)
   t45 = zext<?>(v3503)
   t46 = zext<?>(v3521)
   t47 = (v3522 << 0x17)
   t48 = (v3432 | v3532)
   t49 = zext<?>(v3546)
   t50 = (v3561 >> 0x2e)
   t51 = zext<?>(v3578)
   t52 = (v3634 << 0x2e)
   t53 = (v3539 & v3649)
   t54 = (v3651 | v3642)
   t55 = (v3665 - v3658)
   t56 = zext<?>(v3913)
   t57 = zext<?>(v3918)
   t58 = zext<?>(v3926)
   t59 = zext<?>(v3929)
   t60 = zext<?>(v3938)
   t61 = zext<?>(v3993)
   t62 = zext<?>(v3996)
   t63 = zext<?>(v4012)
   t64 = (v4013 << 0x17)
   t65 = (v3939 | v4023)
   t66 = zext<?>(v4037)
   t67 = zext<?>(v4062)
   t68 = (v4118 << 0x2e)
   t69 = (v4030 & v4133)
   t70 = (v4135 | v4126)
   t71 = (v4197 - v4142)
   t72 = (v4351 ^ v4349)
   t73 = (v4353 * v4349)
   t74 = (v4364 >> 0x3c)
   t75 = (v4373 >> 0x20)
   t76 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
   t77 = (v4382 ^ v4360)
   t78 = (v4409 ^ v4396)
   t79 = (v4411 * v4396)
   t80 = (v4422 >> 0x3c)
   t81 = (v4431 >> 0x20)
   t82 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t83 = (v4389 * v4349)
   t84 = (v4440 ^ v4418)
   t85 = (v4451 * v4396)
   t86 = (v4447 ^ v4458)
   t87 = (v4469 ^ v4462)
   t88 = concat(0x0, ((v4483 == 0) ? 0x1 : 0x0))
   t89 = (v4500 ^ v4498)
   t90 = (v4515 * v4498)
   t91 = (v4526 >> 0x3c)
   t92 = (v4535 >> 0x20)
   t93 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t94 = (v4544 ^ v4522)
   t95 = (v4551 * v4498)
   t96 = (v4558 ^ v4458)
   t97 = (v4582 ^ v4575)
   t98 = concat(0x0, ((v4596 == 0) ? 0x1 : 0x0))
   t99 = (v4591 | v4478)
  t100 = concat(0x0, ((v4623 == 1) ? 0x1 : 0x0))
  t101 = (v4629 ^ v4627)
  t102 = (v4631 * v4627)
  t103 = (v4642 >> 0x3c)
  t104 = (v4651 >> 0x20)
  t105 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
  t106 = (v4660 ^ v4638)
  t107 = (v4671 * v4627)
  t108 = (v4678 ^ v4562)
  t109 = concat(0x0, ((v4704 == 0) ? 0x1 : 0x0))
  t110 = concat(0x0, ((v4704 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v4723)
  t112 = (v4341 * v4731)
  t113 = (v4796 - v4804)
  t114 = (v4816 + v4808)
  t115 = (v4858 - v4804)
  t116 = (v4804 + v4828)
  t117 = (v4874 + v4876)
  t118 = (v4866 - v4876)
  t119 = (v4896 + v4888)
  t120 = (v4923 * v2792)
  t121 = zext<?>(v4929)
  t122 = zext<?>(v4932)
  t123 = (v4969 >> 0x1b)
  t124 = concat(0x0, (((~(v4987) & ~(v4991)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v4995)
  t126 = (v4998 << 0x1b)
  t127 = (v4933 | v5008)
  t128 = zext<?>(v5022)
  t129 = (v5037 >> 0x36)
  t130 = zext<?>(v5046)
  t131 = concat(0x0, (((~(v5064) & ~(v5068)) == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, ((v5084 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5088)
  t134 = zext<?>(v5096)
  t135 = zext<?>(v5104)
  t136 = (v5105 << 0x36)
  t137 = (v5015 & v5120)
  t138 = (v5122 - v5129)
  t139 = (v5131 + v5113)
  t140 = (v5166 * v4724)
  t141 = (v5222 - v5230)
  t142 = (v5242 + v5234)
  t143 = (v5263 - v5230)
  t144 = (v5279 + v5230)
  t145 = (v5281 + v5289)
  t146 = (v5271 - v5289)
  t147 = (v5309 + v5301)
  t148 = zext<?>(v5342)
  t149 = zext<?>(v5345)
  t150 = concat(0x0, (((~(v5393) & ~(v5397)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5401)
  t152 = zext<?>(v5418)
  t153 = (v5410 << 0x1b)
  t154 = (v5346 | v5426)
  t155 = zext<?>(v5449)
  t156 = concat(0x0, (((~(v5467) & ~(v5471)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, ((v5487 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v5491)
  t159 = zext<?>(v5499)
  t160 = zext<?>(v5507)
  t161 = (v5433 & v5516)
  t162 = (v5508 << 0x36)
  t163 = (v5518 - v5129)
  t164 = (v5532 + v5525)
  t165 = zext<?>(v5583)
  t166 = zext<?>(v5591)
  t167 = zext<?>(v5599)
  t168 = zext<?>(v5620)
  t169 = concat(extract<63:16>(v5621), extract<15:0>(v5620))
  t170 = zext<?>(v5667)
  t171 = zext<?>(v5676)
  t172 = zext<?>(v5684)
  t173 = (v5747 ^ v5743)
  t174 = (v5749 * v5743)
  t175 = (v5760 >> 0x3c)
  t176 = (v5769 >> 0x20)
  t177 = (v5771 >> (zext<64>(extract<7:0>(v5762)) & 0x3f))
  t178 = (v5778 ^ v5756)
  t179 = (v5795 * v5743)
  t180 = (v5808 ^ v5806)
  t181 = (v5810 * v5806)
  t182 = (v5821 >> 0x3c)
  t183 = (v5830 >> 0x20)
  t184 = (v5832 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
  t185 = (v5839 ^ v5817)
  t186 = (v5846 * v5806)
  t187 = (v5853 ^ v5802)
  t188 = (v5866 ^ v5864)
  t189 = (v5870 * v5864)
  t190 = (v5881 >> 0x3c)
  t191 = (v5890 >> 0x20)
  t192 = (v5892 >> (zext<64>(extract<7:0>(v5883)) & 0x3f))
  t193 = (v5906 ^ v5857)
  t194 = (v5899 ^ v5877)
  t195 = (v5915 * v5864)
  t196 = (v5922 ^ v5802)
  t197 = (v5946 ^ v5926)
  t198 = (v5718 * v5955)
  t199 = (v5963 - v5957)
  t200 = (v5957 + v5961)
  t201 = (v5983 + v5979)
  t202 = (v5948 | v5908)
  t203 = concat(0x0, ((v6016 == 1) ? 0x1 : 0x0))
  t204 = (v6033 ^ v6031)
  t205 = (v6035 * v6031)
  t206 = (v6046 >> 0x3c)
  t207 = (v6055 >> 0x20)
  t208 = (v6057 >> (zext<64>(extract<7:0>(v6048)) & 0x3f))
  t209 = (v6064 ^ v6042)
  t210 = (v6071 * v6031)
  t211 = (v6078 ^ v5933)
  t212 = (v6089 ^ v6082)
  t213 = concat(0x0, ((v6096 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6113)
  t215 = (v5787 * v6114)
  t216 = (v6132 - v5957)
  t217 = (v6136 - v5979)
  t218 = zext<?>(v6169)
  t219 = zext<?>(v6174)
  t220 = zext<?>(v6182)
  t221 = zext<?>(v6185)
  t222 = zext<?>(v6193)
  t223 = zext<?>(v6202)
  t224 = zext<?>(v6205)
  t225 = zext<?>(v6213)
  t226 = zext<?>(v6222)
  t227 = zext<?>(v6225)
  t228 = zext<?>(v6234)
  t229 = (v6242 >> 0x17)
  t230 = zext<?>(v6251)
  t231 = zext<?>(v6254)
  t232 = (v6264 >> 0x16)
  t233 = zext<?>(v6275)
  t234 = concat(0x0, (((~(v6292) & ~(v6296)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v6308)
  t236 = zext<?>(v6319)
  t237 = zext<?>(v6328)
  t238 = (v6329 << 0x17)
  t239 = (v6235 | v6339)
  t240 = zext<?>(v6353)
  t241 = (v6361 >> 0x2e)
  t242 = (v6266 >> 0x2d)
  t243 = zext<?>(v6377)
  t244 = zext<?>(v6385)
  t245 = concat(0x0, (((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v6410)
  t247 = zext<?>(v6419)
  t248 = concat(0x0, ((v6440 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v6444)
  t250 = zext<?>(v6452)
  t251 = zext<?>(v6460)
  t252 = zext<?>(v6477)
  t253 = zext<?>(v6486)
  t254 = zext<?>(v6495)
  t255 = (v6496 << 0x2e)
  t256 = (v6346 & v6511)
  t257 = (v6513 | v6504)
  t258 = (v6548 * v5955)
  t259 = (v6571 - v6556)
  t260 = (v6589 + v6581)
  t261 = (v5961 + v6556)
  t262 = (v6618 * v6114)
  t263 = (v6634 - v6556)
  t264 = (v6626 + v6648)
  t265 = (v6638 - v6648)
  t266 = (v6818 ^ v6816)
  t267 = (v6820 * v6816)
  t268 = (v6831 >> 0x3c)
  t269 = (v6840 >> 0x20)
  t270 = (v6842 >> (zext<64>(extract<7:0>(v6833)) & 0x3f))
  t271 = (v6849 ^ v6827)
  t272 = (v6856 * v6816)
  t273 = (v6863 ^ v4458)
  t274 = (v6874 + v6867)
  t275 = (v7055 * v3363)
  t276 = (v7057 - v6520)
  t277 = zext<?>(v7264)
  t278 = (v6876 * v7272)
  t279 = (v7604 - v7578)
  t280 = (v7614 + v7578)
  t281 = (v7694 - v7701)
  t282 = (v7717 + v7709)
  t283 = (v7759 ^ v7757)
  t284 = (v7761 * v7757)
  t285 = (v7772 >> 0x3c)
  t286 = (v7781 >> 0x20)
  t287 = (v7783 >> (zext<64>(extract<7:0>(v7774)) & 0x3f))
  t288 = (v7790 ^ v7768)
  t289 = (v7797 * v7757)
  t290 = (v7804 ^ v5802)
  t291 = (v7846 - v7749)
  t292 = -(v7869)
  t293 = (v7896 - v7749)
  t294 = (v7922 + v7914)
  t295 = (v8119 + v7749)
  t296 = (v8341 - v7749)
  t297 = (v8375 + v8367)
  t298 = (v8442 - v8444)
  t299 = (v8454 * v8496)
  t300 = (v8488 - v8498)
  t301 = (v8498 + v8528)
  t302 = (v8545 - v8552)
  t303 = (v8554 - v8444)
  t304 = (v8570 - v8552)
  t305 = (v8594 + v8586)
  t306 = (v8604 * v8444)
  t307 = (v8606 - v8552)
  t308 = (v8638 + v8630)
  t309 = (v8498 + v8444)
  t310 = (v8648 + v8528)
  t311 = (v8680 + v8672)
  t312 = zext<?>(v8732)
  t313 = zext<?>(v8748)
  t314 = zext<?>(v8757)
  t315 = (v8768 - v8766)
  t316 = (v8770 * v8496)
  t317 = (v8784 * v8766)
  t318 = (v8766 + v8782)
  t319 = (v8800 - v8790)
  t320 = (v8790 + v8810)
  t321 = (v8810 + v8782)
  t322 = (v8786 - v8822)
  t323 = zext<?>(v8838)
  t324 = (v8843 * v8839)
  t325 = (v8849 * v8839)
  t326 = (v8845 - v8814)
  t327 = (v8851 - v8814)
  t328 = (v9073 | v4706)
  t329 = (v9075 | v4485)
  t330 = (v9082 | v9000)
  t331 = (v9110 * v8974)
  t332 = (v9123 + v9117)
  t333 = -(v9551)
  t334 = (v9561 * v9594)
  t335 = (v9584 & v9600)
  t336 = (v9625 >> 0x24)
  t337 = zext<?>(v9636)
  t338 = zext<?>(v9652)
  t339 = zext<?>(v9676)
  t340 = (v9677 << 0x24)
  t341 = (v9710 - v9551)
  t342 = (v9714 - v9596)
  t343 = (v9730 + v9596)
  t344 = (v9712 + v9734)
  t345 = -(v9734)
  t346 = (v9855 * v9594)
  t347 = -(v9863)
  t348 = (v9878 - v9890)
  t349 = (v9916 + v9908)
  t350 = (v9900 - v9890)
  t351 = (v9926 + v9890)
  t352 = (v9986 - v9993)
  t353 = (v10003 + v9995)
  t354 = (v10005 * v9594)
  t355 = (v10019 - v9993)
  t356 = (v10026 - v10013)
  t357 = (v10042 + v10034)
  t358 = (v10054 + v10013)
  t359 = (v9993 + v10058)
  t360 = -(v10058)
  t361 = (v10112 * v3214)
  t362 = (v10118 | v6011)
  t363 = concat(extract<63:8>(v10120), ((v10125 == 0) ? 0x1 : 0x0))
  t364 = concat(extract<63:8>(v10120), (((v10125 == 0) ? 0x1 : 0x0) | 0x1))
  t365 = zext<?>(v10137)
  t366 = (v10140 * v3238)
  t367 = (v10147 + v10114)
  t368 = (v10161 - v10168)
  t369 = (v10178 + v10170)
  t370 = (v10180 * v9594)
  t371 = -(v10168)
  t372 = (v10194 - v10188)
  t373 = (v10210 + v10188)
  t374 = (v10168 + v10216)
  t375 = -(v10216)
  t376 = (v10261 - v10263)
  t377 = concat(extract<63:8>(v9976), 0x1)
  t378 = (v10452 + v10263)
  t379 = concat(0x0, (((v4596 == 0) ? 0x1 : 0x0) | v4716))
  t380 = concat(0x0, (((v4483 == 0) ? 0x1 : 0x0) | (((v4596 == 0) ? 0x1 : 0x0) | v4716)))
  t381 = zext<?>(v10494)
  t382 = (v10593 + v7808)
  t383 = (v10698 * v10700)
  t384 = (v10706 * v10700)
  t385 = (v10712 + v10708)
  t386 = (v10708 - v10722)
  t387 = (v10734 + v10726)
  t388 = (v10756 + v10748)
  t389 = (v10790 + v10782)
  t390 = (v10812 + v10804)
  t391 = (v10702 + v3283)
  t392 = (v10826 + v10722)
  t393 = (v10882 + v10874)
  t394 = (v10884 + v10300)
  t395 = (v11066 * v11064)
  t396 = (v11072 >> 0x20)
  t397 = (v11081 >> 0x3c)
  t398 = (v11074 >> (zext<64>(extract<7:0>(v11083)) & 0x3f))
  t399 = (v11090 ^ v11068)
  t400 = (v11099 * v11064)
  t401 = (v11106 ^ v11060)
  t402 = (v11062 << 0x30)
  t403 = (v11117 | v10956)
  t404 = (v11131 * v11110)
  t405 = -(v11133)
  t406 = (v11149 * v11110)
  t407 = (v11155 ^ v11060)
  t408 = (v11157 ^ v11151)
  t409 = (v11171 * v11110)
  t410 = (v11177 - v11173)
  t411 = extract<63:56>(v2048)
  t412 = extract<55:48>(v2048)
  t413 = extract<47:40>(v2048)
  t414 = extract<39:32>(v2048)
  t415 = extract<31:24>(v2048)
  t416 = extract<23:16>(v2048)
  t417 = extract<15:8>(v2048)
  t418 = extract<63:56>(v2050)
  t419 = extract<55:48>(v2050)
  t420 = extract<47:40>(v2050)
  t421 = extract<39:32>(v2050)
  t422 = extract<31:24>(v2050)
  t423 = extract<23:16>(v2050)
  t424 = extract<15:8>(v2050)
  t425 = extract<63:56>(v2054)
  t426 = extract<55:48>(v2054)
  t427 = extract<47:40>(v2054)
  t428 = extract<39:32>(v2054)
  t429 = extract<31:24>(v2054)
  t430 = extract<23:16>(v2054)
  t431 = extract<15:8>(v2054)
  t432 = extract<63:56>(v2058)
  t433 = extract<55:48>(v2058)
  t434 = extract<47:40>(v2058)
  t435 = extract<39:32>(v2058)
  t436 = extract<31:24>(v2058)
  t437 = extract<23:16>(v2058)
  t438 = extract<15:8>(v2058)
  t439 = extract<63:56>(v2056)
  t440 = extract<55:48>(v2056)
  t441 = extract<47:40>(v2056)
  t442 = extract<39:32>(v2056)
  t443 = extract<31:24>(v2056)
  t444 = extract<23:16>(v2056)
  t445 = extract<15:8>(v2056)
  t446 = extract<63:56>(v2051)
  t447 = extract<55:48>(v2051)
  t448 = extract<47:40>(v2051)
  t449 = extract<39:32>(v2051)
  t450 = extract<31:24>(v2051)
  t451 = extract<23:16>(v2051)
  t452 = extract<15:8>(v2051)
  t453 = extract<63:56>(v2053)
  t454 = extract<55:48>(v2053)
  t455 = extract<47:40>(v2053)
  t456 = extract<39:32>(v2053)
  t457 = extract<31:24>(v2053)
  t458 = extract<23:16>(v2053)
  t459 = extract<15:8>(v2053)
  t460 = extract<63:56>(v2055)
  t461 = extract<55:48>(v2055)
  t462 = extract<47:40>(v2055)
  t463 = extract<39:32>(v2055)
  t464 = extract<31:24>(v2055)
  t465 = extract<23:16>(v2055)
  t466 = extract<15:8>(v2055)
  t467 = extract<63:56>(v2057)
  t468 = extract<55:48>(v2057)
  t469 = extract<47:40>(v2057)
  t470 = extract<39:32>(v2057)
  t471 = extract<31:24>(v2057)
  t472 = extract<23:16>(v2057)
  t473 = extract<15:8>(v2057)
  t474 = extract<63:56>(v2403)
  t475 = extract<55:48>(v2403)
  t476 = extract<47:40>(v2403)
  t477 = extract<39:32>(v2403)
  t478 = extract<31:24>(v2403)
  t479 = extract<23:16>(v2403)
  t480 = extract<15:8>(v2403)
  t481 = extract<63:56>(v2059)
  t482 = extract<55:48>(v2059)
  t483 = extract<47:40>(v2059)
  t484 = extract<39:32>(v2059)
  t485 = extract<31:24>(v2059)
  t486 = extract<23:16>(v2059)
  t487 = extract<15:8>(v2059)
  t488 = extract<63:56>(v2049)
  t489 = extract<55:48>(v2049)
  t490 = extract<47:40>(v2049)
  t491 = extract<39:32>(v2049)
  t492 = extract<31:24>(v2049)
  t493 = extract<23:16>(v2049)
  t494 = extract<15:8>(v2049)
  t495 = extract<63:56>(v2792)
  t496 = extract<55:48>(v2792)
  t497 = extract<47:40>(v2792)
  t498 = extract<39:32>(v2792)
  t499 = extract<31:24>(v2792)
  t500 = extract<23:16>(v2792)
  t501 = extract<15:8>(v2792)
  t502 = extract<63:56>(v2925)
  t503 = extract<55:48>(v2925)
  t504 = extract<47:40>(v2925)
  t505 = extract<39:32>(v2925)
  t506 = extract<31:24>(v2925)
  t507 = extract<23:16>(v2925)
  t508 = extract<15:8>(v2925)
  t509 = (extract<31:0>(v2966) ^ extract<31:0>(v2988))
  t510 = (0xd8daad23 * v2995)
  t511 = (extract<31:0>(v3012) ^ extract<31:0>(v3034))
  t512 = (0xe8d23733 * v3046)
  t513 = extract<63:56>(v3059)
  t514 = extract<55:48>(v3059)
  t515 = extract<47:40>(v3059)
  t516 = extract<39:32>(v3059)
  t517 = extract<31:24>(v3059)
  t518 = extract<23:16>(v3059)
  t519 = extract<15:8>(v3059)
  t520 = (v3054 ^ v3041)
  t521 = (v3072 ^ 0x3b055537)
  t522 = (v3072 ^ 0x36fb087d)
  t523 = (v3092 + 0x89894e79)
  t524 = (extract<31:0>(v3059) * 0xbfb2ac4b)
  t525 = extract<63:56>(v3110)
  t526 = extract<55:48>(v3110)
  t527 = extract<47:40>(v3110)
  t528 = extract<39:32>(v3110)
  t529 = extract<31:24>(v3109)
  t530 = extract<23:16>(v3109)
  t531 = extract<15:8>(v3109)
  t532 = (v3100 * v3109)
  t533 = extract<31:0>((v3085 + v3126))
  t534 = (v3130 + 0x8534b729)
  t535 = ((extract<7:0>(v3072) ^ 0x9) + 0x4c)
  t536 = zext<?>(v3157)
  t537 = (v3158 & 0x1f)
  t538 = (0x15ac1d05 * v3163)
  t539 = (v3133 << (zext<?>(v3157) & 0x1f))
  t540 = (v3133 >> (zext<32>(extract<7:0>(v3188)) & 0x1f))
  t541 = (v3205 | v3195)
  t542 = extract<63:56>(v3214)
  t543 = extract<55:48>(v3214)
  t544 = extract<47:40>(v3214)
  t545 = extract<39:32>(v3214)
  t546 = extract<31:24>(v3213)
  t547 = extract<23:16>(v3213)
  t548 = extract<15:8>(v3213)
  t549 = extract<63:56>(v3238)
  t550 = extract<55:48>(v3238)
  t551 = extract<47:40>(v3238)
  t552 = extract<39:32>(v3238)
  t553 = extract<31:24>(v3238)
  t554 = extract<23:16>(v3238)
  t555 = extract<15:8>(v3238)
  t556 = extract<63:56>(v3296)
  t557 = extract<55:48>(v3296)
  t558 = extract<47:40>(v3296)
  t559 = extract<39:32>(v3296)
  t560 = extract<31:24>(v3296)
  t561 = extract<23:16>(v3296)
  t562 = extract<15:8>(v3296)
  t563 = extract<63:56>(v3324)
  t564 = extract<55:48>(v3324)
  t565 = extract<47:40>(v3324)
  t566 = extract<39:32>(v3324)
  t567 = extract<31:24>(v3324)
  t568 = extract<23:16>(v3324)
  t569 = extract<15:8>(v3324)
  t570 = extract<63:56>(v3337)
  t571 = extract<55:48>(v3337)
  t572 = extract<47:40>(v3337)
  t573 = extract<39:32>(v3337)
  t574 = extract<31:24>(v3337)
  t575 = extract<23:16>(v3337)
  t576 = extract<15:8>(v3337)
  t577 = extract<63:56>(v3350)
  t578 = extract<55:48>(v3350)
  t579 = extract<47:40>(v3350)
  t580 = extract<39:32>(v3350)
  t581 = extract<31:24>(v3350)
  t582 = extract<23:16>(v3350)
  t583 = extract<15:8>(v3350)
  t584 = extract<63:56>(v3363)
  t585 = extract<55:48>(v3363)
  t586 = extract<47:40>(v3363)
  t587 = extract<39:32>(v3363)
  t588 = extract<31:24>(v3363)
  t589 = extract<23:16>(v3363)
  t590 = extract<15:8>(v3363)
  t591 = extract<31:0>(v3382)
  t592 = (v3388 & 0x7fffff)
  t593 = extract<31:24>(v3391)
  t594 = extract<23:16>(v3391)
  t595 = extract<15:8>(v3391)
  t596 = (v3408 & 0x7fffff)
  t597 = (v3419 + 0x20)
  t598 = (v3422 & 0x7fffff)
  t599 = extract<31:0>(v3450)
  t600 = (v3457 & 0x7fffff)
  t601 = extract<31:24>(v3460)
  t602 = extract<23:16>(v3460)
  t603 = extract<15:8>(v3460)
  t604 = (v3500 & 0x7fffff)
  t605 = (v3431 - v3411)
  t606 = (extract<31:0>(v3450) + zext<?>(v3513))
  t607 = (v3521 & 0x7fffff)
  t608 = (v3546 - v3503)
  t609 = (extract<31:0>(v3563) + zext<?>(v3572))
  t610 = (v3913 & 0x7fffff)
  t611 = (v3926 + 0x20)
  t612 = (v3929 & 0x7fffff)
  t613 = (v3993 & 0x7fffff)
  t614 = (v3938 - v3918)
  t615 = (extract<31:0>(v3450) + zext<?>(v4006))
  t616 = (v4012 & 0x7fffff)
  t617 = (v4037 - v3996)
  t618 = (extract<31:0>(v3563) + zext<?>(v4056))
  t619 = extract<63:56>(v3382)
  t620 = extract<55:48>(v3382)
  t621 = extract<47:40>(v3382)
  t622 = extract<39:32>(v3382)
  t623 = extract<31:24>(v3382)
  t624 = extract<23:16>(v3382)
  t625 = extract<15:8>(v3382)
  t626 = extract<63:56>(v4458)
  t627 = extract<55:48>(v4458)
  t628 = extract<47:40>(v4458)
  t629 = extract<39:32>(v4458)
  t630 = extract<31:24>(v4458)
  t631 = extract<23:16>(v4458)
  t632 = extract<15:8>(v4458)
  t633 = (v4682 - v4689)
  t634 = (extract<31:0>(v4721) & extract<31:0>(v4625))
  t635 = extract<63:56>(v4724)
  t636 = extract<55:48>(v4724)
  t637 = extract<47:40>(v4724)
  t638 = extract<39:32>(v4724)
  t639 = extract<31:24>(v4723)
  t640 = extract<23:16>(v4723)
  t641 = extract<15:8>(v4723)
  t642 = extract<31:0>(v4925)
  t643 = (v4929 & 0x7ffffff)
  t644 = -(v4932)
  t645 = extract<31:0>((v4993 + v4971))
  t646 = (v4995 & 0x7ffffff)
  t647 = extract<31:0>(v5039)
  t648 = -(v5022)
  t649 = (extract<31:0>(v5086) & extract<31:0>(v4993))
  t650 = (v5088 | extract<31:0>(v5070))
  t651 = (v5096 + v5046)
  t652 = (v5342 & 0x7ffffff)
  t653 = -(v5345)
  t654 = (extract<31:0>(v4971) + extract<31:0>(v5399))
  t655 = (0x7ffffff & v5401)
  t656 = -(v5418)
  t657 = (v5401 & 0x7ffffff)
  t658 = (extract<31:0>(v5489) & extract<31:0>(v5399))
  t659 = (v5491 | extract<31:0>(v5473))
  t660 = (v5499 + v5449)
  t661 = (v3109 & 0xfffff)
  t662 = (v3109 >> 0x14)
  t663 = extract<31:0>(v5659)
  t664 = (v5667 << 0x14)
  t665 = (v5676 | v5599)
  t666 = extract<31:24>(v5684)
  t667 = extract<23:16>(v5684)
  t668 = extract<15:8>(v5684)
  t669 = extract<63:56>(v5802)
  t670 = extract<55:48>(v5802)
  t671 = extract<47:40>(v5802)
  t672 = extract<39:32>(v5802)
  t673 = extract<31:24>(v5802)
  t674 = extract<23:16>(v5802)
  t675 = extract<15:8>(v5802)
  t676 = extract<63:56>(v5985)
  t677 = extract<55:48>(v5985)
  t678 = extract<47:40>(v5985)
  t679 = extract<39:32>(v5985)
  t680 = extract<31:24>(v5985)
  t681 = extract<23:16>(v5985)
  t682 = extract<15:8>(v5985)
  t683 = extract<63:56>(v6011)
  t684 = extract<55:48>(v6011)
  t685 = extract<47:40>(v6011)
  t686 = extract<39:32>(v6011)
  t687 = extract<31:24>(v6011)
  t688 = extract<23:16>(v6011)
  t689 = extract<15:8>(v6011)
  t690 = extract<63:56>(v6091)
  t691 = extract<55:48>(v6091)
  t692 = extract<47:40>(v6091)
  t693 = extract<39:32>(v6091)
  t694 = extract<31:24>(v6091)
  t695 = extract<23:16>(v6091)
  t696 = extract<15:8>(v6091)
  t697 = (extract<31:0>(v6111) & extract<31:0>(v6029))
  t698 = extract<63:56>(v6114)
  t699 = extract<55:48>(v6114)
  t700 = extract<47:40>(v6114)
  t701 = extract<39:32>(v6114)
  t702 = extract<31:24>(v6113)
  t703 = extract<23:16>(v6113)
  t704 = extract<15:8>(v6113)
  t705 = extract<31:0>(v6167)
  t706 = (v6169 & 0x7fffff)
  t707 = (v6182 & 0xf5e36)
  t708 = (v6185 + v6185)
  t709 = extract<31:0>((0x4f5e36 + v6167))
  t710 = (v6202 & 0x7fffff)
  t711 = -(v6193)
  t712 = extract<31:0>((v6214 + v6167))
  t713 = (v6222 + 0x4f5e36)
  t714 = (v6225 & 0x7fffff)
  t715 = extract<31:0>(v6244)
  t716 = (v6251 & 0x7fffff)
  t717 = (extract<31:0>(v6268) & 0x2c3585)
  t718 = (v6234 - v6205)
  t719 = (v6205 - v6174)
  t720 = ((extract<31:0>(v6244) + 0x561ac2) + zext<?>(v6302))
  t721 = (v6308 - v6275)
  t722 = (v6319 - extract<31:0>(v6298))
  t723 = (v6328 & 0x7fffff)
  t724 = (extract<31:0>(v6370) & 0x37c71)
  t725 = (v6308 & 0x7fffff)
  t726 = (v6353 - v6385)
  t727 = (v6275 + extract<31:0>(v6298))
  t728 = -(v6410)
  t729 = (v6419 & 0x7fffff)
  t730 = (extract<31:0>(v6442) & extract<31:0>(v6298))
  t731 = (v6444 | extract<31:0>(v6408))
  t732 = (v6452 + v6377)
  t733 = (v6385 - v6254)
  t734 = (extract<31:0>(v6363) + zext<?>(v6471))
  t735 = (v6477 - v6460)
  t736 = (v6486 + 0x1be38)
  t737 = extract<63:56>(v6652)
  t738 = extract<55:48>(v6652)
  t739 = extract<47:40>(v6652)
  t740 = extract<39:32>(v6652)
  t741 = extract<31:24>(v6652)
  t742 = extract<23:16>(v6652)
  t743 = extract<15:8>(v6652)
  t744 = extract<63:56>(v7057)
  t745 = extract<55:48>(v7057)
  t746 = extract<47:40>(v7057)
  t747 = extract<39:32>(v7057)
  t748 = extract<31:24>(v7057)
  t749 = extract<23:16>(v7057)
  t750 = extract<15:8>(v7057)
  t751 = extract<63:56>(v6520)
  t752 = extract<55:48>(v6520)
  t753 = extract<47:40>(v6520)
  t754 = extract<39:32>(v6520)
  t755 = extract<31:24>(v6520)
  t756 = extract<23:16>(v6520)
  t757 = extract<15:8>(v6520)
  t758 = extract<63:56>(v7095)
  t759 = extract<55:48>(v7095)
  t760 = extract<47:40>(v7095)
  t761 = extract<39:32>(v7095)
  t762 = extract<31:24>(v7095)
  t763 = extract<23:16>(v7095)
  t764 = extract<15:8>(v7095)
  t765 = (0x1 & v4723)
  t766 = extract<63:56>(v7265)
  t767 = extract<55:48>(v7265)
  t768 = extract<47:40>(v7265)
  t769 = extract<39:32>(v7265)
  t770 = extract<31:24>(v7264)
  t771 = extract<23:16>(v7264)
  t772 = extract<15:8>(v7264)
  t773 = extract<63:56>(v7808)
  t774 = extract<55:48>(v7808)
  t775 = extract<47:40>(v7808)
  t776 = extract<39:32>(v7808)
  t777 = extract<31:24>(v7808)
  t778 = extract<23:16>(v7808)
  t779 = extract<15:8>(v7808)
  t780 = extract<63:56>(v8423)
  t781 = extract<55:48>(v8423)
  t782 = extract<47:40>(v8423)
  t783 = extract<39:32>(v8423)
  t784 = extract<31:24>(v8423)
  t785 = extract<23:16>(v8423)
  t786 = extract<15:8>(v8423)
  t787 = extract<63:56>(v8694)
  t788 = extract<55:48>(v8694)
  t789 = extract<47:40>(v8694)
  t790 = extract<39:32>(v8694)
  t791 = extract<31:24>(v8694)
  t792 = extract<23:16>(v8694)
  t793 = extract<15:8>(v8694)
  t794 = (0x589ba2c1 * v3109)
  t795 = (0x57db16eb + v8732)
  t796 = (v8748 + 0xc409f748)
  t797 = extract<63:56>(v9131)
  t798 = extract<55:48>(v9131)
  t799 = extract<47:40>(v9131)
  t800 = extract<39:32>(v9131)
  t801 = extract<31:24>(v9131)
  t802 = extract<23:16>(v9131)
  t803 = extract<15:8>(v9131)
  t804 = extract<63:56>(v9276)
  t805 = extract<55:48>(v9276)
  t806 = extract<47:40>(v9276)
  t807 = extract<39:32>(v9276)
  t808 = extract<31:24>(v9276)
  t809 = extract<23:16>(v9276)
  t810 = extract<15:8>(v9276)
  t811 = extract<31:0>(v9627)
  t812 = (extract<31:0>(v9627) + zext<?>(v9646))
  t813 = (v9652 - (v9636 + zext<?>(v9670)))
  t814 = extract<63:56>(v9692)
  t815 = extract<55:48>(v9692)
  t816 = extract<47:40>(v9692)
  t817 = extract<39:32>(v9692)
  t818 = extract<31:24>(v9692)
  t819 = extract<23:16>(v9692)
  t820 = extract<15:8>(v9692)
  t821 = (((v10125 == 0) ? 0x1 : 0x0) | 0x1)
  t822 = zext<?>(v10136)
  t823 = extract<63:56>(v10300)
  t824 = extract<55:48>(v10300)
  t825 = extract<47:40>(v10300)
  t826 = extract<39:32>(v10300)
  t827 = extract<31:24>(v10300)
  t828 = extract<23:16>(v10300)
  t829 = extract<15:8>(v10300)
  t830 = extract<63:56>(v10313)
  t831 = extract<55:48>(v10313)
  t832 = extract<47:40>(v10313)
  t833 = extract<39:32>(v10313)
  t834 = extract<31:24>(v10313)
  t835 = extract<23:16>(v10313)
  t836 = extract<15:8>(v10313)
  t837 = extract<63:56>(v8945)
  t838 = extract<55:48>(v8945)
  t839 = extract<47:40>(v8945)
  t840 = extract<39:32>(v8945)
  t841 = extract<31:24>(v8945)
  t842 = extract<23:16>(v8945)
  t843 = extract<15:8>(v8945)
  t844 = extract<63:56>(v10337)
  t845 = extract<55:48>(v10337)
  t846 = extract<47:40>(v10337)
  t847 = extract<39:32>(v10337)
  t848 = extract<31:24>(v10337)
  t849 = extract<23:16>(v10337)
  t850 = extract<15:8>(v10337)
  t851 = extract<63:56>(v9814)
  t852 = extract<55:48>(v9814)
  t853 = extract<47:40>(v9814)
  t854 = extract<39:32>(v9814)
  t855 = extract<31:24>(v9814)
  t856 = extract<23:16>(v9814)
  t857 = extract<15:8>(v9814)
  t858 = extract<63:56>(v9976)
  t859 = extract<55:48>(v9976)
  t860 = extract<47:40>(v9976)
  t861 = extract<39:32>(v9976)
  t862 = extract<31:24>(v9976)
  t863 = extract<23:16>(v9976)
  t864 = extract<15:8>(v9976)
  t865 = extract<63:56>(v10104)
  t866 = extract<55:48>(v10104)
  t867 = extract<47:40>(v10104)
  t868 = extract<39:32>(v10104)
  t869 = extract<31:24>(v10104)
  t870 = extract<23:16>(v10104)
  t871 = extract<15:8>(v10104)
  t872 = extract<63:56>(v10151)
  t873 = extract<55:48>(v10151)
  t874 = extract<47:40>(v10151)
  t875 = extract<39:32>(v10151)
  t876 = extract<31:24>(v10151)
  t877 = extract<23:16>(v10151)
  t878 = extract<15:8>(v10151)
  t879 = extract<63:56>(v10244)
  t880 = extract<55:48>(v10244)
  t881 = extract<47:40>(v10244)
  t882 = extract<39:32>(v10244)
  t883 = extract<31:24>(v10244)
  t884 = extract<23:16>(v10244)
  t885 = extract<15:8>(v10244)
  t886 = extract<63:56>(v10456)
  t887 = extract<55:48>(v10456)
  t888 = extract<47:40>(v10456)
  t889 = extract<39:32>(v10456)
  t890 = extract<31:24>(v10456)
  t891 = extract<23:16>(v10456)
  t892 = extract<15:8>(v10456)
  t893 = (((v4483 == 0) ? 0x1 : 0x0) | (((v4596 == 0) ? 0x1 : 0x0) | v4716))
  t894 = zext<?>(v10493)
  t895 = extract<63:56>(v10938)
  t896 = extract<55:48>(v10938)
  t897 = extract<47:40>(v10938)
  t898 = extract<39:32>(v10938)
  t899 = extract<31:24>(v10938)
  t900 = extract<23:16>(v10938)
  t901 = extract<15:8>(v10938)
  t902 = extract<63:56>(v10946)
  t903 = extract<55:48>(v10946)
  t904 = extract<47:40>(v10946)
  t905 = extract<39:32>(v10946)
  t906 = extract<31:24>(v10946)
  t907 = extract<23:16>(v10946)
  t908 = extract<15:8>(v10946)
  t909 = extract<63:56>(v10978)
  t910 = extract<55:48>(v10978)
  t911 = extract<47:40>(v10978)
  t912 = extract<39:32>(v10978)
  t913 = extract<31:24>(v10978)
  t914 = extract<23:16>(v10978)
  t915 = extract<15:8>(v10978)
  t916 = extract<63:56>(v10976)
  t917 = extract<55:48>(v10976)
  t918 = extract<47:40>(v10976)
  t919 = extract<39:32>(v10976)
  t920 = extract<31:24>(v10976)
  t921 = extract<23:16>(v10976)
  t922 = extract<15:8>(v10976)
  t923 = extract<7:0>(v11124)
  t924 = (0x2 * extract<7:0>(v11124))
  t925 = (0x3 * extract<7:0>(v11124))
  t926 = (0x4 * extract<7:0>(v11124))
  t927 = (0x5 * extract<7:0>(v11124))
  t928 = (0x6 * extract<7:0>(v11124))
  t929 = (0x7 * extract<7:0>(v11124))
  t930 = (0x8 * extract<7:0>(v11124))
  t931 = (0x9 * extract<7:0>(v11124))
  t932 = (0xa * extract<7:0>(v11124))
  t933 = (0xb * extract<7:0>(v11124))
  t934 = (0xc * extract<7:0>(v11124))
  t935 = (0xd * extract<7:0>(v11124))
  t936 = (0xe * extract<7:0>(v11124))
  t937 = (0xf * extract<7:0>(v11124))
  t938 = (0x10 * extract<7:0>(v11124))
  t939 = (0x11 * extract<7:0>(v11124))
  t940 = (0x12 * extract<7:0>(v11124))
  t941 = (0x13 * extract<7:0>(v11124))
  t942 = (0x14 * extract<7:0>(v11124))
  t943 = (0x15 * extract<7:0>(v11124))
  t944 = (0x16 * extract<7:0>(v11124))
  t945 = (0x17 * extract<7:0>(v11124))
  t946 = (0x18 * extract<7:0>(v11124))
  t947 = (0x19 * extract<7:0>(v11124))
  t948 = (0x1a * extract<7:0>(v11124))
  t949 = (0x1b * extract<7:0>(v11124))
  t950 = (0x1c * extract<7:0>(v11124))
  t951 = (0x1d * extract<7:0>(v11124))
  t952 = (0x1e * extract<7:0>(v11124))
  t953 = (0x1f * extract<7:0>(v11124))
  t954 = (0x20 * extract<7:0>(v11124))
  t955 = (0x21 * extract<7:0>(v11124))
  t956 = (0x22 * extract<7:0>(v11124))
  t957 = (0x23 * extract<7:0>(v11124))
  t958 = (0x24 * extract<7:0>(v11124))
  t959 = (0x25 * extract<7:0>(v11124))
  t960 = (0x26 * extract<7:0>(v11124))
  t961 = (0x27 * extract<7:0>(v11124))
  t962 = (0x28 * extract<7:0>(v11124))
  t963 = (0x29 * extract<7:0>(v11124))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142505877: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b48774: mov rbp, rsp
    rbp = v2770;

    // 0x140b4877e: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140b48783: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140b4878b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140b487d9: mov rax, rbx
    rax = v2875;

    // 0x140b487ec: imul rcx, rdx
    rcx = v2895;

    // 0x140b48800: imul rcx, rsi
    rcx = t1;

    // 0x140b48804: mov rdx, rsi
    rdx = v2792;

    // 0x140b48815: mov r9, rcx
    r9 = v2925;

    // 0x140b48818: mov r10, rcx
    r10 = v2925;

    // 0x140b4881f: xor r9, rax
    r9 = t2;

    // 0x140b48822: imul r9, rax
    r9 = t3;

    // 0x140b48826: mov rcx, r9
    rcx = v2966;

    // 0x140b48829: shr rcx, 0x3c
    rcx = t4;

    // 0x140b4882d: mov rsi, r9
    rsi = v2966;

    // 0x140b48830: shr rsi, 0x20
    rsi = t5;

    // 0x140b48834: shr rsi, cl
    rsi = t6;

    // 0x140b48837: xor r9d, esi
    r9 = t7;

    // 0x140b48844: xor r10, rsi
    r10 = t8;

    // 0x140b48847: imul r10, rsi
    r10 = t9;

    // 0x140b4884b: mov rcx, r10
    rcx = v3012;

    // 0x140b4884e: shr rcx, 0x3c
    rcx = t10;

    // 0x140b48852: mov r11, r10
    r11 = v3012;

    // 0x140b48855: shr r11, 0x20
    r11 = t11;

    // 0x140b48859: shr r11, cl
    r11 = t12;

    // 0x140b4885c: imul eax, r9d
    rax = t13;

    // 0x140b48860: xor r10d, r11d
    r10 = t14;

    // 0x140b48863: imul esi, r10d
    rsi = t15;

    // 0x140b48867: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140b48870: xor esi, eax
    rsi = t16;

    // 0x140b48872: mov eax, esi
    rax = t16;

    // 0x140b48874: mov ecx, esi
    rcx = t16;

    // 0x140b48876: xor ecx, 0x3b055537
    rcx = t17;

    // 0x140b4887c: xor esi, 0x36fb087d
    rsi = t18;

    // 0x140b48882: add esi, 0x89894e79
    rsi = t19;

    // 0x140b48888: imul edi, edi, 0xbfb2ac4b
    rdi = t20;

    // 0x140b48892: imul esi, edi
    rsi = t21;

    // 0x140b48895: lea r9d, [rcx + rsi]
    r9 = t22;

    // 0x140b48899: add r9d, 0x8534b729
    r9 = t23;

    // 0x140b488a0: xor al, 9
    rax = t24;

    // 0x140b488a2: add al, 0x4c
    rax = t25;

    // 0x140b488a4: movzx ecx, al
    rcx = t26;

    // 0x140b488a7: mov esi, ecx
    rsi = t26;

    // 0x140b488a9: and esi, 0x1f
    rsi = t27;

    // 0x140b488b9: imul eax, esi
    rax = t28;

    // 0x140b488bc: mov esi, r9d
    rsi = t23;

    // 0x140b488bf: shl esi, cl
    rsi = t29;

    // 0x140b488c1: mov ecx, eax
    rcx = t28;

    // 0x140b488c3: shr r9d, cl
    r9 = t30;

    // 0x140b488c6: or r9d, esi
    r9 = t31;

    // 0x140b488da: imul rax, r9
    rax = t32;

    // 0x140b488de: add rax, qword ptr [r12 + 0x128]
    rax = v3234;

    // 0x140b488ed: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b48901: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140b48910: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140b4891f: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140b48933: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140b48942: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140b48951: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140b48960: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140b48987: imul rdi, rdx
    rdi = t33;

    // 0x140b48990: mov ecx, edi
    rcx = t34;

    // 0x140b48992: and ecx, edx
    rcx = t35;

    // 0x140b48994: mov r14d, ecx
    r14 = t35;

    // 0x140b4899a: lea r8d, [rsi + rdi]
    r8 = t36;

    // 0x140b4899e: and r8d, edx
    r8 = t37;

    // 0x140b489a1: lea r9d, [rsi + rdi]
    r9 = t38;

    // 0x140b489a5: add r9d, 0x20
    r9 = t39;

    // 0x140b489a9: and r9d, edx
    r9 = t40;

    // 0x140b489ac: mov r10, rsi
    r10 = v3378;

    // 0x140b489b3: mov rcx, rdi
    rcx = v3382;

    // 0x140b489b6: shr rcx, 0x17
    rcx = t41;

    // 0x140b489ba: mov eax, ecx
    rax = t42;

    // 0x140b489bc: and eax, edx
    rax = t43;

    // 0x140b489ce: lea r14d, [r10 + rcx]
    r14 = t44;

    // 0x140b489d2: and r14d, edx
    r14 = t45;

    // 0x140b489db: adc r8d, ecx
    r8 = t46;

    // 0x140b489de: mov r15d, r8d
    r15 = t46;

    // 0x140b489e1: shl r8, 0x17
    r8 = t47;

    // 0x140b489e5: or r9, r8
    r9 = t48;

    // 0x140b489e8: and r15d, edx
    r15 = t49;

    // 0x140b489ef: mov r8, rdi
    r8 = v3382;

    // 0x140b489f2: shr r8, 0x2e
    r8 = t50;

    // 0x140b489f9: adc esi, r8d
    rsi = t51;

    // 0x140b48a1a: add r14d, esi
    r14 = t51;

    // 0x140b48a1d: shl r14, 0x2e
    r14 = t52;

    // 0x140b48a2b: and r9, rax
    r9 = t53;

    // 0x140b48a2e: or r9, r14
    r9 = t54;

    // 0x140b48a38: sub rsi, r9
    rsi = t55;

    // 0x140b48a3b: mov r15, qword ptr [rbp - 0x18]
    r15 = v2849;

    // 0x140b48a3f: imul rsi, r15
    rsi = v3667;

    // 0x140b48a56: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2796;

    // 0x140b48a64: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x140b48ab1: add r10, r14
    r10 = v3754;

    // 0x140b48ab4: imul r10, r15
    r10 = v3797;

    // 0x140b48ad9: mov r9, rdx
    r9 = v3696;

    // 0x140b48b01: add rsi, r11
    rsi = v3889;

    // 0x140b48b12: lea r11d, [rsi + rdi]
    r11 = t56;

    // 0x140b48b1b: and r11d, eax
    r11 = t57;

    // 0x140b48b1e: lea edx, [rsi + rdi]
    rdx = t58;

    // 0x140b48b21: add edx, 0x20
    rdx = t59;

    // 0x140b48b24: and edx, eax
    rdx = t60;

    // 0x140b48b26: mov r10, rsi
    r10 = v3911;

    // 0x140b48b29: mov r14, rsi
    r14 = v3911;

    // 0x140b48b44: lea ebx, [r10 + rcx]
    rbx = t61;

    // 0x140b48b48: and ebx, eax
    rbx = t62;

    // 0x140b48b4d: adc ecx, r10d
    rcx = t63;

    // 0x140b48b50: mov r11d, ecx
    r11 = t63;

    // 0x140b48b53: shl rcx, 0x17
    rcx = t64;

    // 0x140b48b57: or rdx, rcx
    rdx = t65;

    // 0x140b48b5a: and r11d, eax
    r11 = t66;

    // 0x140b48b5d: mov rcx, r14
    rcx = v3948;

    // 0x140b48b67: adc ecx, r8d
    rcx = t67;

    // 0x140b48b85: add eax, ecx
    rax = t67;

    // 0x140b48b87: shl rax, 0x2e
    rax = t68;

    // 0x140b48b95: and rdx, rcx
    rdx = t69;

    // 0x140b48b98: or rdx, rax
    rdx = t70;

    // 0x140b48bb0: mov r11, qword ptr [rbp - 0x38]
    r11 = v3681;

    // 0x140b48bca: sub rax, rdx
    rax = t71;

    // 0x140b48bcd: imul rax, r15
    rax = v4199;

    // 0x140b48c01: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3283;

    // 0x140b48c39: mov r14, rdi
    r14 = v3382;

    // 0x140b48c3c: xor r14, r11
    r14 = t72;

    // 0x140b48c3f: imul r14, r11
    r14 = t73;

    // 0x140b48c43: mov rcx, r14
    rcx = v4360;

    // 0x140b48c46: shr rcx, 0x3c
    rcx = t74;

    // 0x140b48c4a: mov r10, r14
    r10 = v4360;

    // 0x140b48c4d: shr r10, 0x20
    r10 = t75;

    // 0x140b48c51: shr r10, cl
    r10 = t76;

    // 0x140b48c54: xor r10, r14
    r10 = t77;

    // 0x140b48c68: mov r12, rdi
    r12 = v3382;

    // 0x140b48c6b: xor r12, r15
    r12 = t78;

    // 0x140b48c6e: imul r12, r15
    r12 = t79;

    // 0x140b48c72: mov rcx, r12
    rcx = v4418;

    // 0x140b48c75: shr rcx, 0x3c
    rcx = t80;

    // 0x140b48c79: mov rsi, r12
    rsi = v4418;

    // 0x140b48c7c: shr rsi, 0x20
    rsi = t81;

    // 0x140b48c80: shr rsi, cl
    rsi = t82;

    // 0x140b48c83: imul r10, r11
    r10 = t83;

    // 0x140b48c87: xor rsi, r12
    rsi = t84;

    // 0x140b48c8a: imul rsi, r15
    rsi = t85;

    // 0x140b48c8e: xor r10, rsi
    r10 = t86;

    // 0x140b48c9d: xor r15, r10
    r15 = t87;

    // 0x140b48ca0: setne cl
    rcx = t88;

    // 0x140b48cb4: mov r11, rdi
    r11 = v3382;

    // 0x140b48cb7: mov r14, rdi
    r14 = v3382;

    // 0x140b48cbe: xor r11, r10
    r11 = t89;

    // 0x140b48cc1: imul r11, r10
    r11 = t90;

    // 0x140b48cc5: mov rcx, r11
    rcx = v4522;

    // 0x140b48cc8: shr rcx, 0x3c
    rcx = t91;

    // 0x140b48ccc: mov r12, r11
    r12 = v4522;

    // 0x140b48ccf: shr r12, 0x20
    r12 = t92;

    // 0x140b48cd3: shr r12, cl
    r12 = t93;

    // 0x140b48cd6: xor r12, r11
    r12 = t94;

    // 0x140b48cd9: imul r12, r10
    r12 = t95;

    // 0x140b48cdd: mov rdi, rsi
    rdi = v4458;

    // 0x140b48ce7: xor r12, rsi
    r12 = t96;

    // 0x140b48cf6: xor rcx, r12
    rcx = t97;

    // 0x140b48cf9: setne sil
    rsi = t98;

    // 0x140b48d07: or rcx, r15
    rcx = t99;

    // 0x140b48d0a: sete r11b
    r11 = t100;

    // 0x140b48d18: mov r15, r14
    r15 = v4502;

    // 0x140b48d1b: xor r15, r10
    r15 = t101;

    // 0x140b48d1e: imul r15, r10
    r15 = t102;

    // 0x140b48d22: mov rcx, r15
    rcx = v4638;

    // 0x140b48d25: shr rcx, 0x3c
    rcx = t103;

    // 0x140b48d29: mov r12, r15
    r12 = v4638;

    // 0x140b48d2c: shr r12, 0x20
    r12 = t104;

    // 0x140b48d30: shr r12, cl
    r12 = t105;

    // 0x140b48d36: xor r12, r15
    r12 = t106;

    // 0x140b48d39: imul r12, r10
    r12 = t107;

    // 0x140b48d3d: xor r12, rdi
    r12 = t108;

    // 0x140b48d4f: setne cl
    rcx = t109;

    // 0x140b48d5e: sete al
    rax = t110;

    // 0x140b48d61: and eax, r11d
    rax = t111;

    // 0x140b48d64: mov rsi, rax
    rsi = v4724;

    // 0x140b48d85: mov r14, r9
    r14 = v3840;

    // 0x140b48d98: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3775;

    // 0x140b48da6: add rax, rdx
    rax = v4788;

    // 0x140b48da9: imul r8, rsi
    r8 = t112;

    // 0x140b48dad: sub rax, r8
    rax = t113;

    // 0x140b48dba: add rcx, rax
    rcx = t114;

    // 0x140b48dbd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2794;

    // 0x140b48ddf: sub rax, r8
    rax = t115;

    // 0x140b48de2: lea rdx, [r8 + rsi]
    rdx = t116;

    // 0x140b48de6: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4818;

    // 0x140b48deb: add rdx, rcx
    rdx = t117;

    // 0x140b48dee: sub rax, rcx
    rax = t118;

    // 0x140b48dfb: add rcx, rax
    rcx = t119;

    // 0x140b48e1c: imul rbx, qword ptr [rbp - 0x50]
    rbx = t120;

    // 0x140b48e21: lea edx, [rax + rbx]
    rdx = t121;

    // 0x140b48e24: and edx, edi
    rdx = t122;

    // 0x140b48e26: mov r12, rax
    r12 = v4910;

    // 0x140b48e37: mov r9, rbx
    r9 = v4925;

    // 0x140b48e3a: shr r9, 0x1b
    r9 = t123;

    // 0x140b48e44: seta r8b
    r8 = t124;

    // 0x140b48e48: lea r15d, [r8 + r9]
    r15 = t125;

    // 0x140b48e4c: add r12d, r15d
    r12 = t125;

    // 0x140b48e4f: mov esi, r12d
    rsi = t125;

    // 0x140b48e52: shl r12, 0x1b
    r12 = t126;

    // 0x140b48e56: or rdx, r12
    rdx = t127;

    // 0x140b48e59: and esi, edi
    rsi = t128;

    // 0x140b48e5f: mov r12, rbx
    r12 = v4925;

    // 0x140b48e62: shr r12, 0x36
    r12 = t129;

    // 0x140b48e66: add eax, r12d
    rax = t130;

    // 0x140b48e6e: seta cl
    rcx = t131;

    // 0x140b48e7a: sete sil
    rsi = t132;

    // 0x140b48e7e: and esi, r8d
    rsi = t133;

    // 0x140b48e81: or esi, ecx
    rsi = t134;

    // 0x140b48e83: add esi, eax
    rsi = t135;

    // 0x140b48e85: shl rsi, 0x36
    rsi = t136;

    // 0x140b48e93: and rdx, rax
    rdx = t137;

    // 0x140b48e9d: sub rdx, r11
    rdx = t138;

    // 0x140b48ea0: add rdx, rsi
    rdx = t139;

    // 0x140b48ef1: add rax, rsi
    rax = v5210;

    // 0x140b48ef4: imul r8, qword ptr [rbp - 0x30]
    r8 = t140;

    // 0x140b48ef9: sub rax, r8
    rax = t141;

    // 0x140b48f06: add rcx, rax
    rcx = t142;

    // 0x140b48f16: mov r15, qword ptr [rbp - 0x10]
    r15 = v4830;

    // 0x140b48f1d: sub rax, r8
    rax = t143;

    // 0x140b48f27: add rsi, r8
    rsi = t144;

    // 0x140b48f2a: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5244;

    // 0x140b48f2f: add rsi, rcx
    rsi = t145;

    // 0x140b48f32: sub rax, rcx
    rax = t146;

    // 0x140b48f3f: add rcx, rax
    rcx = t147;

    // 0x140b48f42: mov r13, qword ptr [rbp - 0x20]
    r13 = v3842;

    // 0x140b48f5b: lea esi, [r8 + rbx]
    rsi = t148;

    // 0x140b48f5f: and esi, edi
    rsi = t149;

    // 0x140b48f61: mov rdx, r8
    rdx = v5331;

    // 0x140b48f64: mov r10, r8
    r10 = v5331;

    // 0x140b48f7c: seta bl
    rbx = t150;

    // 0x140b48f7f: add r9d, ebx
    r9 = t151;

    // 0x140b48f82: add edx, r9d
    rdx = t151;

    // 0x140b48f85: and edi, edx
    rdi = t152;

    // 0x140b48f87: shl rdx, 0x1b
    rdx = t153;

    // 0x140b48f8b: or rsi, rdx
    rsi = t154;

    // 0x140b48f8e: mov rcx, r10
    rcx = v5355;

    // 0x140b48f95: add ecx, r12d
    rcx = t155;

    // 0x140b48f9d: seta dl
    rdx = t156;

    // 0x140b48fa9: sete dil
    rdi = t157;

    // 0x140b48fad: and edi, ebx
    rdi = t158;

    // 0x140b48faf: or edi, edx
    rdi = t159;

    // 0x140b48fb1: add edi, ecx
    rdi = t160;

    // 0x140b48fbd: and rsi, rcx
    rsi = t161;

    // 0x140b48fc0: shl rdi, 0x36
    rdi = t162;

    // 0x140b48fc4: sub rsi, r11
    rsi = t163;

    // 0x140b48fc7: add rsi, rdi
    rsi = t164;

    // 0x140b48fcc: mov r9, qword ptr [rbp - 0x70]
    r9 = v3110;

    // 0x140b48fd3: lea ecx, [rax + r9]
    rcx = t20;

    // 0x140b48fd7: mov edi, ecx
    rdi = t20;

    // 0x140b48fd9: sub ecx, edx
    rcx = t20;

    // 0x140b48fdb: sub ecx, edx
    rcx = t20;

    // 0x140b48fe2: mov r8d, r9d
    r8 = t20;

    // 0x140b48fe5: and r8d, ebx
    r8 = t165;

    // 0x140b48fe8: and edi, ebx
    rdi = t166;

    // 0x140b48fea: and ecx, ebx
    rcx = t167;

    // 0x140b48ff3: mov ebx, r9d
    rbx = t20;

    // 0x140b48ff6: shr ebx, 0x14
    rbx = t168;

    // 0x140b49005: adc bx, ax
    rbx = t169;

    // 0x140b49008: sub ebx, edx
    rbx = t170;

    // 0x140b4900a: shl ebx, 0x14
    rbx = t171;

    // 0x140b4900d: or ebx, ecx
    rbx = t172;

    // 0x140b4904a: mov r12, qword ptr [rbp - 0x48]
    r12 = v2925;

    // 0x140b4904e: mov r8, r12
    r8 = v5745;

    // 0x140b49051: xor r8, rdi
    r8 = t173;

    // 0x140b49054: imul r8, rdi
    r8 = t174;

    // 0x140b49058: mov rcx, r8
    rcx = v5756;

    // 0x140b4905b: shr rcx, 0x3c
    rcx = t175;

    // 0x140b4905f: mov rdx, r8
    rdx = v5756;

    // 0x140b49062: shr rdx, 0x20
    rdx = t176;

    // 0x140b49066: shr rdx, cl
    rdx = t177;

    // 0x140b49076: xor rdx, r8
    rdx = t178;

    // 0x140b49079: imul rdx, rdi
    rdx = t179;

    // 0x140b49087: mov r8, r12
    r8 = v5745;

    // 0x140b4908a: xor r8, rdi
    r8 = t180;

    // 0x140b4908d: imul r8, rdi
    r8 = t181;

    // 0x140b49091: mov rcx, r8
    rcx = v5817;

    // 0x140b49094: shr rcx, 0x3c
    rcx = t182;

    // 0x140b49098: mov rsi, r8
    rsi = v5817;

    // 0x140b4909b: shr rsi, 0x20
    rsi = t183;

    // 0x140b4909f: shr rsi, cl
    rsi = t184;

    // 0x140b490a2: xor rsi, r8
    rsi = t185;

    // 0x140b490a5: imul rsi, rdi
    rsi = t186;

    // 0x140b490a9: xor rsi, rdx
    rsi = t187;

    // 0x140b490b6: mov r8, r12
    r8 = v5745;

    // 0x140b490b9: mov rbx, r12
    rbx = v5745;

    // 0x140b490bc: xor r8, rdi
    r8 = t188;

    // 0x140b490bf: imul r8, rdi
    r8 = t189;

    // 0x140b490c3: mov rcx, r8
    rcx = v5877;

    // 0x140b490c6: shr rcx, 0x3c
    rcx = t190;

    // 0x140b490ca: mov r9, r8
    r9 = v5877;

    // 0x140b490cd: shr r9, 0x20
    r9 = t191;

    // 0x140b490d1: shr r9, cl
    r9 = t192;

    // 0x140b490de: xor rcx, rsi
    rcx = t193;

    // 0x140b490e1: xor r9, r8
    r9 = t194;

    // 0x140b490e4: imul r9, rdi
    r9 = t195;

    // 0x140b490e8: xor r9, rdx
    r9 = t196;

    // 0x140b490eb: mov r13, rdx
    r13 = v5802;

    // 0x140b490ff: xor rdi, r9
    rdi = t197;

    // 0x140b49102: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4724;

    // 0x140b49106: imul rax, rdx
    rax = t198;

    // 0x140b49114: sub r11, rax
    r11 = t199;

    // 0x140b49117: imul r11, qword ptr [rbp - 0x18]
    r11 = v5971;

    // 0x140b4911c: lea r8, [rax + r12]
    r8 = t200;

    // 0x140b49120: add r8, r11
    r8 = t201;

    // 0x140b4912c: or rdi, rcx
    rdi = t202;

    // 0x140b49136: sete sil
    rsi = t203;

    // 0x140b49144: mov r8, rbx
    r8 = v5868;

    // 0x140b49147: xor r8, rdi
    r8 = t204;

    // 0x140b4914a: imul r8, rdi
    r8 = t205;

    // 0x140b4914e: mov rcx, r8
    rcx = v6042;

    // 0x140b49151: shr rcx, 0x3c
    rcx = t206;

    // 0x140b49155: mov r9, r8
    r9 = v6042;

    // 0x140b49158: shr r9, 0x20
    r9 = t207;

    // 0x140b4915c: shr r9, cl
    r9 = t208;

    // 0x140b4915f: xor r9, r8
    r9 = t209;

    // 0x140b49162: imul r9, rdi
    r9 = t210;

    // 0x140b49166: xor r9, r13
    r9 = t211;

    // 0x140b49173: xor rcx, r9
    rcx = t212;

    // 0x140b49182: sete cl
    rcx = t213;

    // 0x140b49185: and ecx, esi
    rcx = t214;

    // 0x140b4918b: imul r10, rcx
    r10 = t215;

    // 0x140b4918f: sub r10, rax
    r10 = t216;

    // 0x140b49192: sub r10, r11
    r10 = t217;

    // 0x140b491a1: mov r13, qword ptr [rbp - 0x68]
    r13 = v3059;

    // 0x140b491a5: mov r8d, r13d
    r8 = t218;

    // 0x140b491ad: and r8d, esi
    r8 = t219;

    // 0x140b491b0: mov eax, r13d
    rax = t220;

    // 0x140b491b3: and eax, 0xf5e36
    rax = t221;

    // 0x140b491b8: add eax, eax
    rax = t222;

    // 0x140b491ba: lea r9d, [r13 + 0x4f5e36]
    r9 = t223;

    // 0x140b491c1: and r9d, esi
    r9 = t224;

    // 0x140b491c4: neg eax
    rax = t225;

    // 0x140b491c6: lea edi, [rax + r13]
    rdi = t226;

    // 0x140b491ca: add edi, 0x4f5e36
    rdi = t227;

    // 0x140b491d0: and edi, esi
    rdi = t228;

    // 0x140b491d2: mov rax, r13
    rax = v6167;

    // 0x140b491d5: shr rax, 0x17
    rax = t229;

    // 0x140b491d9: mov ecx, eax
    rcx = t230;

    // 0x140b491db: and ecx, esi
    rcx = t231;

    // 0x140b491e3: mov rsi, r13
    rsi = v6167;

    // 0x140b491e6: mov r11, r13
    r11 = v6167;

    // 0x140b491e9: shr rsi, 0x16
    rsi = t232;

    // 0x140b491ed: and esi, 0x2c3585
    rsi = t233;

    // 0x140b491f8: seta bl
    rbx = t234;

    // 0x140b491fe: adc eax, 0x561ac2
    rax = t235;

    // 0x140b49203: mov r8d, eax
    r8 = t235;

    // 0x140b49206: sub r8d, esi
    r8 = t236;

    // 0x140b49209: sub r8d, ebx
    r8 = t237;

    // 0x140b4920c: mov r9d, r8d
    r9 = t237;

    // 0x140b4920f: shl r8, 0x17
    r8 = t238;

    // 0x140b49213: or rdi, r8
    rdi = t239;

    // 0x140b49216: and r9d, r10d
    r9 = t240;

    // 0x140b49219: mov r8, r13
    r8 = v6167;

    // 0x140b4921c: shr r8, 0x2e
    r8 = t241;

    // 0x140b49220: shr r11, 0x2d
    r11 = t242;

    // 0x140b49224: and r11d, 0x37c71
    r11 = t243;

    // 0x140b4922b: and eax, r10d
    rax = t244;

    // 0x140b49234: seta r15b
    r15 = t245;

    // 0x140b49238: add esi, ebx
    rsi = t246;

    // 0x140b4923a: neg esi
    rsi = t247;

    // 0x140b49245: sete r9b
    r9 = t248;

    // 0x140b49249: and r9d, ebx
    r9 = t249;

    // 0x140b4924c: or r9d, r15d
    r9 = t250;

    // 0x140b4924f: add r9d, r11d
    r9 = t251;

    // 0x140b49254: adc r8d, 0
    r8 = t252;

    // 0x140b49258: sub r8d, r9d
    r8 = t253;

    // 0x140b4925b: add r8d, 0x1be38
    r8 = t254;

    // 0x140b49262: shl r8, 0x2e
    r8 = t255;

    // 0x140b49270: and rdi, rax
    rdi = t256;

    // 0x140b49273: or rdi, r8
    rdi = t257;

    // 0x140b49283: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4830;

    // 0x140b49297: imul rax, rdx
    rax = t258;

    // 0x140b4929b: mov r13, rdx
    r13 = v5955;

    // 0x140b492ae: mov rdx, rsi
    rdx = v6536;

    // 0x140b492b1: sub rcx, rax
    rcx = t259;

    // 0x140b492be: add rsi, rcx
    rsi = t260;

    // 0x140b492de: add r12, rax
    r12 = t261;

    // 0x140b492e1: imul r8, qword ptr [rbp - 0x28]
    r8 = t262;

    // 0x140b492e6: sub r8, rax
    r8 = t263;

    // 0x140b492e9: mov r15, qword ptr [rbp - 0x18]
    r15 = v2849;

    // 0x140b492ed: imul rsi, r15
    rsi = v6591;

    // 0x140b492f1: add r12, rsi
    r12 = t264;

    // 0x140b492fb: sub r8, rsi
    r8 = t265;

    // 0x140b492fe: mov rdx, r8
    rdx = v6671;

    // 0x140b4932b: imul rsi, r15
    rsi = v6709;

    // 0x140b4932f: mov r12, r15
    r12 = v6646;

    // 0x140b49347: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3283;

    // 0x140b49374: mov r15, qword ptr [rbp - 0x20]
    r15 = v3842;

    // 0x140b4937c: add rcx, r8
    rcx = v6783;

    // 0x140b49390: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3382;

    // 0x140b49394: xor rsi, rax
    rsi = t266;

    // 0x140b49397: imul rsi, rax
    rsi = t267;

    // 0x140b4939b: mov rcx, rsi
    rcx = v6827;

    // 0x140b4939e: shr rcx, 0x3c
    rcx = t268;

    // 0x140b493a2: mov r8, rsi
    r8 = v6827;

    // 0x140b493a5: shr r8, 0x20
    r8 = t269;

    // 0x140b493a9: shr r8, cl
    r8 = t270;

    // 0x140b493ac: xor r8, rsi
    r8 = t271;

    // 0x140b493af: imul r8, rax
    r8 = t272;

    // 0x140b493b3: xor r8, qword ptr [rbp - 0x98]
    r8 = t273;

    // 0x140b493c4: add rsi, r8
    rsi = t274;

    // 0x140b493d1: mov r10, qword ptr [rbp - 0x38]
    r10 = v3681;

    // 0x140b493d5: mov r11, r10
    r11 = v6886;

    // 0x140b493d8: xor r11, r8
    r11 = v6884;

    // 0x140b493df: mov rcx, r11
    rcx = v6897;

    // 0x140b493e6: mov rax, r11
    rax = v6897;

    // 0x140b493fa: mov rbx, r10
    rbx = v6886;

    // 0x140b493fd: xor rbx, r9
    rbx = v6926;

    // 0x140b49404: mov rcx, rbx
    rcx = v6937;

    // 0x140b4940b: mov r14, rbx
    r14 = v6937;

    // 0x140b4943d: mov r11, r10
    r11 = v6886;

    // 0x140b49440: xor r11, r9
    r11 = v7004;

    // 0x140b49447: mov rcx, r11
    rcx = v7015;

    // 0x140b4944e: mov rbx, r11
    rbx = v7015;

    // 0x140b49469: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t275;

    // 0x140b4947f: sub rcx, rdi
    rcx = t276;

    // 0x140b49486: add rcx, rdi
    rcx = v6520;

    // 0x140b494be: xor r10, r9
    r10 = v7165;

    // 0x140b494c5: mov rcx, r10
    rcx = v7174;

    // 0x140b494cc: mov rbx, r10
    rbx = v7174;

    // 0x140b494ff: and eax, r13d
    rax = t277;

    // 0x140b49502: mov rdx, rax
    rdx = v7265;

    // 0x140b49513: mov r13, qword ptr [rbp - 0x78]
    r13 = v3270;

    // 0x140b49517: mov r8, r13
    r8 = v7287;

    // 0x140b49521: mov rcx, r8
    rcx = v7298;

    // 0x140b49528: mov r9, r8
    r9 = v7298;

    // 0x140b4953c: mov r11, r13
    r11 = v7287;

    // 0x140b49546: mov rcx, r11
    rcx = v7338;

    // 0x140b4954d: mov rbx, r11
    rbx = v7338;

    // 0x140b49575: mov r11, rax
    r11 = v7398;

    // 0x140b49589: mov r8, r13
    r8 = v7287;

    // 0x140b49593: mov rcx, r8
    rcx = v7429;

    // 0x140b4959a: mov r10, r8
    r10 = v7429;

    // 0x140b495bb: mov rbx, rax
    rbx = v7478;

    // 0x140b495cf: mov r8, r13
    r8 = v7287;

    // 0x140b495d9: mov rcx, r8
    rcx = v7509;

    // 0x140b495e0: mov r10, r8
    r10 = v7509;

    // 0x140b49601: mov r8, rax
    r8 = v7558;

    // 0x140b4960b: imul rsi, rdx
    rsi = t278;

    // 0x140b4960f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2796;

    // 0x140b49626: sub rax, rsi
    rax = t279;

    // 0x140b49629: imul rax, rcx
    rax = v7606;

    // 0x140b4962d: mov rcx, rbx
    rcx = v7485;

    // 0x140b49645: mov r10, r13
    r10 = v7287;

    // 0x140b4964f: mov rcx, r10
    rcx = v7654;

    // 0x140b49656: mov r11, r10
    r11 = v7654;

    // 0x140b4965d: shr r11, cl
    r11 = v7669;

    // 0x140b4966a: add rax, rsi
    rax = t280;

    // 0x140b4966d: sub r11, rax
    r11 = t281;

    // 0x140b4967a: add r9, r11
    r9 = t282;

    // 0x140b49688: add r9, rax
    r9 = v7701;

    // 0x140b49695: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2925;

    // 0x140b49699: xor rsi, rax
    rsi = t283;

    // 0x140b4969c: imul rsi, rax
    rsi = t284;

    // 0x140b496a0: mov rcx, rsi
    rcx = v7768;

    // 0x140b496a3: shr rcx, 0x3c
    rcx = t285;

    // 0x140b496a7: mov r8, rsi
    r8 = v7768;

    // 0x140b496aa: shr r8, 0x20
    r8 = t286;

    // 0x140b496ae: shr r8, cl
    r8 = t287;

    // 0x140b496b1: xor r8, rsi
    r8 = t288;

    // 0x140b496b4: imul r8, rax
    r8 = t289;

    // 0x140b496b8: xor r8, qword ptr [rbp - 0x90]
    r8 = t290;

    // 0x140b496df: sub rdx, r9
    rdx = t291;

    // 0x140b496eb: lea r10, [r9 + rdx]
    r10 = v7749;

    // 0x140b496ef: neg r10
    r10 = t292;

    // 0x140b496fd: mov rax, r8
    rax = v7808;

    // 0x140b49700: sub rax, r9
    rax = t293;

    // 0x140b49703: sub rax, rdx
    rax = v7898;

    // 0x140b49706: sub rax, r10
    rax = v7906;

    // 0x140b49713: add rbx, rax
    rbx = t294;

    // 0x140b49720: mov r14, qword ptr [rbp - 0x80]
    r14 = v3311;

    // 0x140b49724: mov rsi, r14
    rsi = v7934;

    // 0x140b49727: xor rsi, rax
    rsi = v7932;

    // 0x140b4972e: mov rcx, rsi
    rcx = v7945;

    // 0x140b49735: mov r12, rsi
    r12 = v7945;

    // 0x140b4974c: mov r11, r14
    r11 = v7934;

    // 0x140b4974f: xor r11, r8
    r11 = v7981;

    // 0x140b49756: mov rcx, r11
    rcx = v7992;

    // 0x140b4975d: mov rsi, r11
    rsi = v7992;

    // 0x140b4977f: mov r8, r14
    r8 = v7934;

    // 0x140b49782: xor r8, rax
    r8 = v8043;

    // 0x140b49789: mov rcx, r8
    rcx = v8054;

    // 0x140b49790: mov r11, r8
    r11 = v8054;

    // 0x140b497be: mov rax, qword ptr [rbp - 0xe0]
    rax = v3257;

    // 0x140b497c5: add rax, r9
    rax = t295;

    // 0x140b497c8: add rax, rdx
    rax = v8121;

    // 0x140b497cb: add rax, r10
    rax = v8129;

    // 0x140b497ce: mov r13, qword ptr [rbp - 0x28]
    r13 = v6114;

    // 0x140b497d9: add rax, rbx
    rax = v8137;

    // 0x140b497f0: mov r11, r14
    r11 = v7934;

    // 0x140b497f3: mov rdi, r14
    rdi = v7934;

    // 0x140b497f6: xor r11, r8
    r11 = v8182;

    // 0x140b497fd: mov rcx, r11
    rcx = v8195;

    // 0x140b49804: mov r14, r11
    r14 = v8195;

    // 0x140b4982c: mov r14, r8
    r14 = v8259;

    // 0x140b49839: mov r11, rdi
    r11 = v8186;

    // 0x140b4983c: xor r11, r8
    r11 = v8263;

    // 0x140b49843: mov rcx, r11
    rcx = v8274;

    // 0x140b4984a: mov r15, r11
    r15 = v8274;

    // 0x140b4986c: mov rcx, r15
    rcx = v8323;

    // 0x140b4986f: sub rcx, r9
    rcx = t296;

    // 0x140b49872: sub rcx, rdx
    rcx = v8343;

    // 0x140b49875: sub rcx, r10
    rcx = v8351;

    // 0x140b49878: sub rcx, rbx
    rcx = v8359;

    // 0x140b49885: add rdx, rcx
    rdx = t297;

    // 0x140b4988c: mov r11, r14
    r11 = v8305;

    // 0x140b4988f: mov rsi, rdx
    rsi = v8385;

    // 0x140b49892: mov r15, qword ptr [rbp - 0x60]
    r15 = v2796;

    // 0x140b4989f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4910;

    // 0x140b498a3: mov rdx, rdi
    rdx = v8412;

    // 0x140b498a9: add rsi, rax
    rsi = v8158;

    // 0x140b498bd: mov r10, qword ptr [rbp - 0x50]
    r10 = v2792;

    // 0x140b498c1: sub rsi, r10
    rsi = t298;

    // 0x140b498c4: add rdx, rsi
    rdx = v8446;

    // 0x140b498d0: mov rax, rdi
    rax = v8412;

    // 0x140b498d6: add rax, rsi
    rax = v8446;

    // 0x140b498d9: mov r14, qword ptr [rbp - 0x30]
    r14 = v7265;

    // 0x140b498dd: imul rdx, r14
    rdx = t299;

    // 0x140b498e1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7586;

    // 0x140b498e5: mov r12, qword ptr [rbp - 0x48]
    r12 = v7833;

    // 0x140b498e9: or rdi, r12
    rdi = v8502;

    // 0x140b498ec: or rdi, qword ptr [rbp - 0x10]
    rdi = v8506;

    // 0x140b498f0: sub rax, rdx
    rax = t300;

    // 0x140b498f3: imul rax, rdi
    rax = v8520;

    // 0x140b4990b: lea r8, [rdx + rax]
    r8 = t301;

    // 0x140b4990f: sub rsi, r8
    rsi = t302;

    // 0x140b49912: sub rsi, r10
    rsi = t303;

    // 0x140b4991f: sub rcx, r8
    rcx = t304;

    // 0x140b49922: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7879;

    // 0x140b4992a: sub rsi, rcx
    rsi = v8562;

    // 0x140b49937: add r9, rsi
    r9 = t305;

    // 0x140b49944: imul rsi, r10
    rsi = t306;

    // 0x140b49948: sub rsi, r8
    rsi = t307;

    // 0x140b4994f: sub rsi, rcx
    rsi = v8610;

    // 0x140b49952: sub rsi, r9
    rsi = v8622;

    // 0x140b4995f: add r8, rsi
    r8 = t308;

    // 0x140b49962: add rdx, r10
    rdx = t309;

    // 0x140b49965: add rdx, rax
    rdx = t310;

    // 0x140b49968: add rdx, rcx
    rdx = v8656;

    // 0x140b4996b: add rdx, r9
    rdx = v8664;

    // 0x140b49978: add rax, rdx
    rax = t311;

    // 0x140b4997f: add rax, r8
    rax = v8682;

    // 0x140b49989: mov rdx, r15
    rdx = v8393;

    // 0x140b49998: imul eax, dword ptr [rbp - 0x70]
    rax = t312;

    // 0x140b4999e: mov r10, r15
    r10 = v8393;

    // 0x140b499a7: add ecx, eax
    rcx = t313;

    // 0x140b499a9: add ecx, 0xc409f748
    rcx = t314;

    // 0x140b499af: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3059;

    // 0x140b499b3: mov rax, qword ptr [rbp - 0xf0]
    rax = v6520;

    // 0x140b499ba: sub rax, rdx
    rax = t315;

    // 0x140b499bd: imul rax, r14
    rax = t316;

    // 0x140b499c1: mov r8, rax
    r8 = v8778;

    // 0x140b499ce: imul rax, rdx
    rax = t317;

    // 0x140b499d2: add rdx, r8
    rdx = t318;

    // 0x140b499d5: mov r9, qword ptr [rbp - 0x78]
    r9 = v3270;

    // 0x140b499d9: mov rsi, r9
    rsi = v8798;

    // 0x140b499dc: sub rsi, rdx
    rsi = t319;

    // 0x140b499df: imul rsi, rdi
    rsi = v8802;

    // 0x140b499e3: add rdx, rsi
    rdx = t320;

    // 0x140b499e6: add rsi, r8
    rsi = t321;

    // 0x140b499e9: sub rax, rsi
    rax = t322;

    // 0x140b499ec: rol ecx, 0x1e
    rcx = t323;

    // 0x140b499f9: imul r15, rcx
    r15 = t324;

    // 0x140b49a07: imul rsi, rcx
    rsi = t325;

    // 0x140b49a0b: sub r15, rdx
    r15 = t326;

    // 0x140b49a12: sub rax, r15
    rax = v8830;

    // 0x140b49a15: sub rsi, rdx
    rsi = t327;

    // 0x140b49a18: sub rsi, r15
    rsi = v8875;

    // 0x140b49a1b: add r15, rdx
    r15 = v8814;

    // 0x140b49a26: sub rsi, rax
    rsi = v8883;

    // 0x140b49a29: add r15, rax
    r15 = v8891;

    // 0x140b49a34: add r15, rsi
    r15 = v8922;

    // 0x140b49a44: mov rdx, r9
    rdx = v8798;

    // 0x140b49a57: or rbx, r12
    rbx = v8504;

    // 0x140b49a5e: or rbx, qword ptr [rbp - 0x38]
    rbx = v7586;

    // 0x140b49a73: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7152;

    // 0x140b49a7d: or r11, r13
    r11 = v8147;

    // 0x140b49a84: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4598;

    // 0x140b49a8b: or rdx, qword ptr [rbp - 0xc0]
    rdx = t328;

    // 0x140b49a92: or rdx, qword ptr [rbp - 0xd0]
    rdx = t329;

    // 0x140b49a99: or rdx, rbx
    rdx = t330;

    // 0x140b49a9c: or rdx, qword ptr [rbp - 0x10]
    rdx = v9089;

    // 0x140b49aa0: or rdx, r11
    rdx = v9096;

    // 0x140b49aa3: or rdx, rsi
    rdx = v9103;

    // 0x140b49aa6: imul rdx, rcx
    rdx = t331;

    // 0x140b49ab7: add rcx, rdx
    rcx = t332;

    // 0x140b49abe: mov r13, qword ptr [rbp - 0x40]
    r13 = v4910;

    // 0x140b49ac5: mov r14, qword ptr [rbp - 0x80]
    r14 = v3311;

    // 0x140b49aeb: mov rcx, r14
    rcx = v9154;

    // 0x140b49af2: mov rdi, r13
    rdi = v9150;

    // 0x140b49b15: mov rax, qword ptr [rbp - 0x158]
    rax = v5985;

    // 0x140b49b1c: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6152;

    // 0x140b49b23: mov r10, qword ptr [rbp - 0x110]
    r10 = v7095;

    // 0x140b49b44: or r12, r11
    r12 = v9329;

    // 0x140b49b47: mov r11, r13
    r11 = v9150;

    // 0x140b49b7d: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6652;

    // 0x140b49b84: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6797;

    // 0x140b49b8b: mov r9, qword ptr [rbp - 0x120]
    r9 = v7114;

    // 0x140b49bc6: mov r8, qword ptr [rbp - 0x190]
    r8 = v3296;

    // 0x140b49bcd: sub r12, r8
    r12 = t333;

    // 0x140b49bd0: add r12, r11
    r12 = v9553;

    // 0x140b49bd3: mov r9, r13
    r9 = v9150;

    // 0x140b49bd6: mov rcx, r13
    rcx = v9150;

    // 0x140b49bd9: mov r11, qword ptr [rbp - 0x198]
    r11 = v3350;

    // 0x140b49be0: or rcx, r11
    rcx = v9573;

    // 0x140b49be3: lea rax, [r11 + r13]
    rax = v9573;

    // 0x140b49be7: mov rdx, rax
    rdx = v9582;

    // 0x140b49bed: mov r13, qword ptr [rbp - 0x30]
    r13 = v7265;

    // 0x140b49bf1: imul r12, r13
    r12 = t334;

    // 0x140b49bff: mov rsi, r9
    rsi = v9569;

    // 0x140b49c05: and rdx, rcx
    rdx = t335;

    // 0x140b49c0c: mov rdi, r11
    rdi = v9573;

    // 0x140b49c0f: shr rdi, 0x24
    rdi = t336;

    // 0x140b49c16: or ebx, edi
    rbx = t337;

    // 0x140b49c1b: adc r9d, edi
    r9 = t338;

    // 0x140b49c24: sbb r9d, ebx
    r9 = t339;

    // 0x140b49c27: shl r9, 0x24
    r9 = t340;

    // 0x140b49c2b: or r9, rax
    r9 = v9685;

    // 0x140b49c32: mov rdi, r9
    rdi = v9692;

    // 0x140b49c35: mov rax, r8
    rax = v9551;

    // 0x140b49c38: sub rdi, r8
    rdi = t341;

    // 0x140b49c3b: sub rdi, r12
    rdi = t342;

    // 0x140b49c3e: imul rdi, qword ptr [rbp - 0xe8]
    rdi = v9722;

    // 0x140b49c46: add rdi, r12
    rdi = t343;

    // 0x140b49c49: add rax, rdi
    rax = t344;

    // 0x140b49c4c: mov r12, qword ptr [rbp - 0x50]
    r12 = v9055;

    // 0x140b49c50: mov rcx, r12
    rcx = v9750;

    // 0x140b49c53: or rcx, qword ptr [rbp - 0x18]
    rcx = v7879;

    // 0x140b49c57: mov rsi, rcx
    rsi = v9754;

    // 0x140b49c5e: neg rdi
    rdi = t345;

    // 0x140b49c61: mov r10, qword ptr [rbp - 0x60]
    r10 = v2796;

    // 0x140b49c6e: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4151;

    // 0x140b49c7b: add rdi, rax
    rdi = v9742;

    // 0x140b49c8c: mov rcx, rdx
    rcx = v9803;

    // 0x140b49cb7: add rcx, rdx
    rcx = v9847;

    // 0x140b49cba: imul rcx, r13
    rcx = t346;

    // 0x140b49cbe: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7727;

    // 0x140b49cc2: mov r8, qword ptr [rbp - 0x68]
    r8 = v9000;

    // 0x140b49cc6: or r8, rbx
    r8 = v9869;

    // 0x140b49cc9: sub rdx, rcx
    rdx = t347;

    // 0x140b49ccc: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3309;

    // 0x140b49cd3: lea rsi, [rdx + r9]
    rsi = v9878;

    // 0x140b49cd7: imul rsi, r8
    rsi = v9888;

    // 0x140b49ce9: add r8, rdx
    r8 = v9878;

    // 0x140b49cec: sub rdx, rsi
    rdx = t348;

    // 0x140b49cf9: add r9, rdx
    r9 = t349;

    // 0x140b49cfc: add rcx, rax
    rcx = v9863;

    // 0x140b49cff: sub r8, rsi
    r8 = t350;

    // 0x140b49d02: add rcx, rsi
    rcx = t351;

    // 0x140b49d0a: sub r8, r9
    r8 = v9934;

    // 0x140b49d0d: add rcx, r9
    rcx = v9942;

    // 0x140b49d10: mov r9, qword ptr [rbp - 0x20]
    r9 = v8389;

    // 0x140b49d18: add rcx, r8
    rcx = v9962;

    // 0x140b49d28: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3324;

    // 0x140b49d2f: sub rax, r8
    rax = t352;

    // 0x140b49d3c: add rsi, rax
    rsi = t353;

    // 0x140b49d3f: imul rsi, r13
    rsi = t354;

    // 0x140b49d50: sub rax, r8
    rax = t355;

    // 0x140b49d53: sub rax, rsi
    rax = t356;

    // 0x140b49d60: add rdx, rax
    rdx = t357;

    // 0x140b49d63: mov r14, qword ptr [rbp - 0x38]
    r14 = v7586;

    // 0x140b49d67: imul rdx, r14
    rdx = v10044;

    // 0x140b49d6b: add rdx, rsi
    rdx = t358;

    // 0x140b49d6e: add r8, rdx
    r8 = t359;

    // 0x140b49d71: mov rax, qword ptr [rbp - 0x70]
    rax = v8982;

    // 0x140b49d75: or rax, rbx
    rax = v9867;

    // 0x140b49d78: or rax, r12
    rax = v9750;

    // 0x140b49d7b: neg rdx
    rdx = t360;

    // 0x140b49d82: mov rbx, rax
    rbx = v10083;

    // 0x140b49d85: add rdx, r8
    rdx = v10066;

    // 0x140b49d92: imul rsi, qword ptr [rbp - 0x1a8]
    rsi = t361;

    // 0x140b49d9a: mov rax, qword ptr [rbp - 0x160]
    rax = v6091;

    // 0x140b49da1: or rax, qword ptr [rbp - 0x168]
    rax = t362;

    // 0x140b49da8: setne al
    rax = t363;

    // 0x140b49dab: or al, byte ptr [rbp - 1]
    rax = t364;

    // 0x140b49dae: movzx eax, al
    rax = t365;

    // 0x140b49db1: or rax, r9
    rax = v10138;

    // 0x140b49db4: imul rax, qword ptr [rbp - 0x1b0]
    rax = t366;

    // 0x140b49dbc: add rax, rsi
    rax = t367;

    // 0x140b49dcc: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v3337;

    // 0x140b49dd3: sub rsi, r9
    rsi = t368;

    // 0x140b49de0: add r8, rsi
    r8 = t369;

    // 0x140b49de3: imul r8, r13
    r8 = t370;

    // 0x140b49de7: mov r10, qword ptr [rbp - 0x188]
    r10 = v3911;

    // 0x140b49dee: sub r10, r9
    r10 = t371;

    // 0x140b49df1: sub r10, r8
    r10 = t372;

    // 0x140b49df4: imul r10, r14
    r10 = v10202;

    // 0x140b49df8: mov r13, r14
    r13 = v10052;

    // 0x140b49dfb: add r10, r8
    r10 = t373;

    // 0x140b49dfe: add r9, r10
    r9 = t374;

    // 0x140b49e01: neg r10
    r10 = t375;

    // 0x140b49e08: add r10, r9
    r10 = v10224;

    // 0x140b49e0b: mov r9, qword ptr [rbp - 0x130]
    r9 = v7558;

    // 0x140b49e19: mov r8, r11
    r8 = v9573;

    // 0x140b49e1c: mov r11, qword ptr [rbp - 0x40]
    r11 = v9692;

    // 0x140b49e20: sub r8, r11
    r8 = t376;

    // 0x140b49e23: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3775;

    // 0x140b49e3b: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x140b49e42: mov r14, qword ptr [rbp - 0x108]
    r14 = v8423;

    // 0x140b49e4d: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8694;

    // 0x140b49e5e: mov r9, qword ptr [rbp - 0x78]
    r9 = v9131;

    // 0x140b49e8f: setne cl
    rcx = t377;

    // 0x140b49e92: or cl, bl
    rcx = t377;

    // 0x140b49e9d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2796;

    // 0x140b49eaa: or rax, qword ptr [rbp - 0x80]
    rax = v10418;

    // 0x140b49eae: imul rax, r8
    rax = v10265;

    // 0x140b49eb2: add rax, r11
    rax = t378;

    // 0x140b49ebd: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4598;

    // 0x140b49ec4: or dl, byte ptr [rbp - 0xc0]
    rdx = t379;

    // 0x140b49eca: mov rax, qword ptr [rbp - 0xd0]
    rax = v4485;

    // 0x140b49ed1: or al, dl
    rax = t380;

    // 0x140b49ed3: movzx eax, al
    rax = t381;

    // 0x140b49ed6: or eax, dword ptr [rbp - 0x58]
    rax = t381;

    // 0x140b49edb: mov rax, qword ptr [rbp - 0xd8]
    rax = v3363;

    // 0x140b49ee2: mov rdx, qword ptr [rbp - 0x170]
    rdx = v5331;

    // 0x140b49ee9: sub rax, rdx
    rax = v10511;

    // 0x140b49eec: mov r10, qword ptr [rbp - 0x18]
    r10 = v7879;

    // 0x140b49ef0: or rcx, r10
    rcx = v10523;

    // 0x140b49ef7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7057;

    // 0x140b49efe: sub rsi, rdx
    rsi = v10536;

    // 0x140b49f01: sub rsi, rcx
    rsi = v10538;

    // 0x140b49f09: add rsi, rcx
    rsi = v10532;

    // 0x140b49f0c: add rsi, rdx
    rsi = v10513;

    // 0x140b49f2f: add rcx, rax
    rcx = v10591;

    // 0x140b49f32: add rcx, qword ptr [rbp - 0x90]
    rcx = t382;

    // 0x140b49f39: add rax, qword ptr [rbp - 0x118]
    rax = v8323;

    // 0x140b49f40: mov r9, qword ptr [rbp - 0x28]
    r9 = v8147;

    // 0x140b49f48: sub rax, rcx
    rax = v10609;

    // 0x140b49f66: add rax, qword ptr [rbp - 0xe0]
    rax = v3257;

    // 0x140b49f6d: add rax, rcx
    rax = v10647;

    // 0x140b49f7d: mov r11, qword ptr [rbp - 0x20]
    r11 = v8389;

    // 0x140b49f85: add rcx, rdx
    rcx = v10665;

    // 0x140b49f9a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7265;

    // 0x140b49f9e: imul rax, rcx
    rax = t383;

    // 0x140b49fac: imul rdx, rcx
    rdx = t384;

    // 0x140b49fba: add rcx, rdx
    rcx = t385;

    // 0x140b49fbd: imul rcx, r13
    rcx = v10714;

    // 0x140b49fc1: sub rdx, rcx
    rdx = t386;

    // 0x140b49fce: add rsi, rdx
    rsi = t387;

    // 0x140b49fd6: sub rdx, rsi
    rdx = v10726;

    // 0x140b49fe3: add rdi, rdx
    rdi = t388;

    // 0x140b49feb: sub rdx, rdi
    rdx = v10748;

    // 0x140b49ff2: sub rdx, r10
    rdx = v10770;

    // 0x140b49fff: add r8, rdx
    r8 = t389;

    // 0x140b4a006: sub rdx, r8
    rdx = v10782;

    // 0x140b4a013: add r9, rdx
    r9 = t390;

    // 0x140b4a01a: add rax, qword ptr [rbp - 0xa0]
    rax = t391;

    // 0x140b4a021: add rax, rcx
    rax = t392;

    // 0x140b4a024: add rax, rsi
    rax = v10834;

    // 0x140b4a027: add rax, rdi
    rax = v10842;

    // 0x140b4a02a: add rax, r10
    rax = v10850;

    // 0x140b4a02d: add rax, r8
    rax = v10858;

    // 0x140b4a030: add rax, r9
    rax = v10866;

    // 0x140b4a03d: add rcx, rax
    rcx = t393;

    // 0x140b4a040: add rcx, r14
    rcx = t394;

    // 0x140b4a04a: pop rbp
    rbp = v2057;

    // 0x14045dce1: mov rsp, r12
    rsp = v10298;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10313;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8945;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10337;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v9814;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9976;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10104;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10151;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10244;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10456;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10566;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10932;

    // 0x14014ff7b: mov rax, rcx
    rax = v10926;

    // 0x14014ff88: mov r10, rsi
    r10 = v11060;

    // 0x14014ff8b: imul r10, r8
    r10 = t395;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11068;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t396;

    // 0x14014ff96: mov rcx, r10
    rcx = v11068;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t397;

    // 0x14014ff9d: shr rbx, cl
    rbx = t398;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10982;

    // 0x14014ffa3: xor rbx, r10
    rbx = t399;

    // 0x14014ffa6: imul rbx, r8
    rbx = t400;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t401;

    // 0x14014ffad: shl rax, 0x30
    rax = t402;

    // 0x14014ffb1: or rax, r9
    rax = t403;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t404;

    // 0x14014ffc9: neg rcx
    rcx = t405;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t406;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t407;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t408;

    // 0x14014fff8: imul rdx, rbx
    rdx = t409;

    // 0x140150003: sub r9, rdx
    r9 = t410;

    // 0x140150006: mov rdx, rax
    rdx = v11124;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t411;
    *(uint8_t*)0x7fff001fee4e = t412;
    *(uint8_t*)0x7fff001fee4d = t413;
    *(uint8_t*)0x7fff001fee4c = t414;
    *(uint8_t*)0x7fff001fee4b = t415;
    *(uint8_t*)0x7fff001fee4a = t416;
    *(uint8_t*)0x7fff001fee49 = t417;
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
    *(uint8_t*)0x7fff001fee77 = t418;
    *(uint8_t*)0x7fff001fee76 = t419;
    *(uint8_t*)0x7fff001fee75 = t420;
    *(uint8_t*)0x7fff001fee74 = t421;
    *(uint8_t*)0x7fff001fee73 = t422;
    *(uint8_t*)0x7fff001fee72 = t423;
    *(uint8_t*)0x7fff001fee71 = t424;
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
    *(uint8_t*)0x7fff001fee97 = t425;
    *(uint8_t*)0x7fff001fee96 = t426;
    *(uint8_t*)0x7fff001fee95 = t427;
    *(uint8_t*)0x7fff001fee94 = t428;
    *(uint8_t*)0x7fff001fee93 = t429;
    *(uint8_t*)0x7fff001fee92 = t430;
    *(uint8_t*)0x7fff001fee91 = t431;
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
    *(uint8_t*)0x7fff001feecf = t432;
    *(uint8_t*)0x7fff001feece = t433;
    *(uint8_t*)0x7fff001feecd = t434;
    *(uint8_t*)0x7fff001feecc = t435;
    *(uint8_t*)0x7fff001feecb = t436;
    *(uint8_t*)0x7fff001feeca = t437;
    *(uint8_t*)0x7fff001feec9 = t438;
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
    *(uint8_t*)0x7fff001fee27 = t439;
    *(uint8_t*)0x7fff001fee26 = t440;
    *(uint8_t*)0x7fff001fee25 = t441;
    *(uint8_t*)0x7fff001fee24 = t442;
    *(uint8_t*)0x7fff001fee23 = t443;
    *(uint8_t*)0x7fff001fee22 = t444;
    *(uint8_t*)0x7fff001fee21 = t445;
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
    *(uint8_t*)0x7fff001fef2f = t446;
    *(uint8_t*)0x7fff001fef2e = t447;
    *(uint8_t*)0x7fff001fef2d = t448;
    *(uint8_t*)0x7fff001fef2c = t449;
    *(uint8_t*)0x7fff001fef2b = t450;
    *(uint8_t*)0x7fff001fef2a = t451;
    *(uint8_t*)0x7fff001fef29 = t452;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t453;
    *(uint8_t*)0x7fff001fef3e = t454;
    *(uint8_t*)0x7fff001fef3d = t455;
    *(uint8_t*)0x7fff001fef3c = t456;
    *(uint8_t*)0x7fff001fef3b = t457;
    *(uint8_t*)0x7fff001fef3a = t458;
    *(uint8_t*)0x7fff001fef39 = t459;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t460;
    *(uint8_t*)0x7fff001fef46 = t461;
    *(uint8_t*)0x7fff001fef45 = t462;
    *(uint8_t*)0x7fff001fef44 = t463;
    *(uint8_t*)0x7fff001fef43 = t464;
    *(uint8_t*)0x7fff001fef42 = t465;
    *(uint8_t*)0x7fff001fef41 = t466;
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
    *(uint8_t*)0x7fff001fef67 = t467;
    *(uint8_t*)0x7fff001fef66 = t468;
    *(uint8_t*)0x7fff001fef65 = t469;
    *(uint8_t*)0x7fff001fef64 = t470;
    *(uint8_t*)0x7fff001fef63 = t471;
    *(uint8_t*)0x7fff001fef62 = t472;
    *(uint8_t*)0x7fff001fef61 = t473;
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
    *(uint8_t*)0x7fff001fef97 = t474;
    *(uint8_t*)0x7fff001fef96 = t475;
    *(uint8_t*)0x7fff001fef95 = t476;
    *(uint8_t*)0x7fff001fef94 = t477;
    *(uint8_t*)0x7fff001fef93 = t478;
    *(uint8_t*)0x7fff001fef92 = t479;
    *(uint8_t*)0x7fff001fef91 = t480;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t481;
    *(uint8_t*)0x7fff001fef9e = t482;
    *(uint8_t*)0x7fff001fef9d = t483;
    *(uint8_t*)0x7fff001fef9c = t484;
    *(uint8_t*)0x7fff001fef9b = t485;
    *(uint8_t*)0x7fff001fef9a = t486;
    *(uint8_t*)0x7fff001fef99 = t487;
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
    *(uint8_t*)0x7fff001fefb7 = t488;
    *(uint8_t*)0x7fff001fefb6 = t489;
    *(uint8_t*)0x7fff001fefb5 = t490;
    *(uint8_t*)0x7fff001fefb4 = t491;
    *(uint8_t*)0x7fff001fefb3 = t492;
    *(uint8_t*)0x7fff001fefb2 = t493;
    *(uint8_t*)0x7fff001fefb1 = t494;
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

    // 0x140421623: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142505888: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142505899: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b48773: push rbp
    *(uint8_t*)0x7fff001fee37 = t467;
    *(uint8_t*)0x7fff001fee36 = t468;
    *(uint8_t*)0x7fff001fee35 = t469;
    *(uint8_t*)0x7fff001fee34 = t470;
    *(uint8_t*)0x7fff001fee33 = t471;
    *(uint8_t*)0x7fff001fee32 = t472;
    *(uint8_t*)0x7fff001fee31 = t473;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b487aa: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3b3a3a87ccd6e83;

    // 0x140b487ad: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140b487bd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3b3a3a87ccd6e84;

    // 0x140b487c0: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x76;
    *(uint8_t*)0x7fff001fedd6 = 0x64;
    *(uint8_t*)0x7fff001fedd5 = 0x5a;
    *(uint8_t*)0x7fff001fedd4 = 0xbf;
    *(uint8_t*)0x7fff001fedd3 = 0xba;
    *(uint8_t*)0x7fff001fedd2 = 0xe4;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x140b487c7: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2849;

    // 0x140b487d2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x140b48807: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t495;
    *(uint8_t*)0x7fff001fede6 = t496;
    *(uint8_t*)0x7fff001fede5 = t497;
    *(uint8_t*)0x7fff001fede4 = t498;
    *(uint8_t*)0x7fff001fede3 = t499;
    *(uint8_t*)0x7fff001fede2 = t500;
    *(uint8_t*)0x7fff001fede1 = t501;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x140b4881b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t502;
    *(uint8_t*)0x7fff001fedee = t503;
    *(uint8_t*)0x7fff001feded = t504;
    *(uint8_t*)0x7fff001fedec = t505;
    *(uint8_t*)0x7fff001fedeb = t506;
    *(uint8_t*)0x7fff001fedea = t507;
    *(uint8_t*)0x7fff001fede9 = t508;
    *(uint64_t*)0x7fff001fede8 = v2925;

    // 0x140b48837: xor r9d, esi
    *(bytes<0>*)<sym> = t509;

    // 0x140b4885c: imul eax, r9d
    *(bytes<0>*)<sym> = t510;

    // 0x140b48860: xor r10d, r11d
    *(bytes<0>*)<sym> = t511;

    // 0x140b48863: imul esi, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x140b4886c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t513;
    *(uint8_t*)0x7fff001fedce = t514;
    *(uint8_t*)0x7fff001fedcd = t515;
    *(uint8_t*)0x7fff001fedcc = t516;
    *(uint8_t*)0x7fff001fedcb = t517;
    *(uint8_t*)0x7fff001fedca = t518;
    *(uint8_t*)0x7fff001fedc9 = t519;
    *(uint64_t*)0x7fff001fedc8 = v3059;

    // 0x140b48870: xor esi, eax
    *(bytes<0>*)<sym> = t520;

    // 0x140b48876: xor ecx, 0x3b055537
    *(bytes<0>*)<sym> = t521;

    // 0x140b4887c: xor esi, 0x36fb087d
    *(bytes<0>*)<sym> = t522;

    // 0x140b48882: add esi, 0x89894e79
    *(bytes<0>*)<sym> = t523;

    // 0x140b48888: imul edi, edi, 0xbfb2ac4b
    *(bytes<0>*)<sym> = t524;

    // 0x140b4888e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t525;
    *(uint8_t*)0x7fff001fedc6 = t526;
    *(uint8_t*)0x7fff001fedc5 = t527;
    *(uint8_t*)0x7fff001fedc4 = t528;
    *(uint8_t*)0x7fff001fedc3 = t529;
    *(uint8_t*)0x7fff001fedc2 = t530;
    *(uint8_t*)0x7fff001fedc1 = t531;
    *(uint64_t*)0x7fff001fedc0 = v3110;

    // 0x140b48892: imul esi, edi
    *(bytes<0>*)<sym> = t532;

    // 0x140b48895: lea r9d, [rcx + rsi]
    *(bytes<0>*)<sym> = t533;

    // 0x140b48899: add r9d, 0x8534b729
    *(bytes<0>*)<sym> = t534;

    // 0x140b488a4: movzx ecx, al
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x140b488a9: and esi, 0x1f
    *(bytes<0>*)<sym> = t537;

    // 0x140b488b9: imul eax, esi
    *(bytes<0>*)<sym> = t538;

    // 0x140b488bf: shl esi, cl
    *(bytes<0>*)<sym> = t539;

    // 0x140b488c3: shr r9d, cl
    *(bytes<0>*)<sym> = t540;

    // 0x140b488c6: or r9d, esi
    *(bytes<0>*)<sym> = t541;

    // 0x140b488c9: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t542;
    *(uint8_t*)0x7fff001fec8e = t543;
    *(uint8_t*)0x7fff001fec8d = t544;
    *(uint8_t*)0x7fff001fec8c = t545;
    *(uint8_t*)0x7fff001fec8b = t546;
    *(uint8_t*)0x7fff001fec8a = t547;
    *(uint8_t*)0x7fff001fec89 = t548;
    *(uint64_t*)0x7fff001fec88 = v3214;

    // 0x140b488e6: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t549;
    *(uint8_t*)0x7fff001fec86 = t550;
    *(uint8_t*)0x7fff001fec85 = t551;
    *(uint8_t*)0x7fff001fec84 = t552;
    *(uint8_t*)0x7fff001fec83 = t553;
    *(uint8_t*)0x7fff001fec82 = t554;
    *(uint8_t*)0x7fff001fec81 = t555;
    *(uint64_t*)0x7fff001fec80 = v3238;

    // 0x140b488f1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x37;
    *(uint8_t*)0x7fff001fed56 = 0x16;
    *(uint8_t*)0x7fff001fed55 = 0x8e;
    *(uint8_t*)0x7fff001fed54 = 0x1a;
    *(uint8_t*)0x7fff001fed53 = 0x6;
    *(uint8_t*)0x7fff001fed52 = 0x7e;
    *(uint8_t*)0x7fff001fed51 = 0x81;
    *(uint64_t*)0x7fff001fed50 = v3257;

    // 0x140b488fd: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3270;

    // 0x140b48909: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3283;

    // 0x140b48918: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t556;
    *(uint8_t*)0x7fff001feca6 = t557;
    *(uint8_t*)0x7fff001feca5 = t558;
    *(uint8_t*)0x7fff001feca4 = t559;
    *(uint8_t*)0x7fff001feca3 = t560;
    *(uint8_t*)0x7fff001feca2 = t561;
    *(uint8_t*)0x7fff001feca1 = t562;
    *(uint64_t*)0x7fff001feca0 = v3296;

    // 0x140b4892f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3311;

    // 0x140b4893b: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t563;
    *(uint8_t*)0x7fff001fec96 = t564;
    *(uint8_t*)0x7fff001fec95 = t565;
    *(uint8_t*)0x7fff001fec94 = t566;
    *(uint8_t*)0x7fff001fec93 = t567;
    *(uint8_t*)0x7fff001fec92 = t568;
    *(uint8_t*)0x7fff001fec91 = t569;
    *(uint64_t*)0x7fff001fec90 = v3324;

    // 0x140b4894a: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t570;
    *(uint8_t*)0x7fff001fec7e = t571;
    *(uint8_t*)0x7fff001fec7d = t572;
    *(uint8_t*)0x7fff001fec7c = t573;
    *(uint8_t*)0x7fff001fec7b = t574;
    *(uint8_t*)0x7fff001fec7a = t575;
    *(uint8_t*)0x7fff001fec79 = t576;
    *(uint64_t*)0x7fff001fec78 = v3337;

    // 0x140b48959: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t577;
    *(uint8_t*)0x7fff001fec9e = t578;
    *(uint8_t*)0x7fff001fec9d = t579;
    *(uint8_t*)0x7fff001fec9c = t580;
    *(uint8_t*)0x7fff001fec9b = t581;
    *(uint8_t*)0x7fff001fec9a = t582;
    *(uint8_t*)0x7fff001fec99 = t583;
    *(uint64_t*)0x7fff001fec98 = v3350;

    // 0x140b48968: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t584;
    *(uint8_t*)0x7fff001fed5e = t585;
    *(uint8_t*)0x7fff001fed5d = t586;
    *(uint8_t*)0x7fff001fed5c = t587;
    *(uint8_t*)0x7fff001fed5b = t588;
    *(uint8_t*)0x7fff001fed5a = t589;
    *(uint8_t*)0x7fff001fed59 = t590;
    *(uint64_t*)0x7fff001fed58 = v3363;

    // 0x140b48990: mov ecx, edi
    *(bytes<0>*)<sym> = t591;

    // 0x140b48992: and ecx, edx
    *(bytes<0>*)<sym> = t592;

    // 0x140b48997: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = t593;
    *(uint8_t*)0x7fff001fee0a = t594;
    *(uint8_t*)0x7fff001fee09 = t595;
    *(uint32_t*)0x7fff001fee08 = v3391;

    // 0x140b4899a: lea r8d, [rsi + rdi]
    *(bytes<0>*)<sym> = t591;

    // 0x140b4899e: and r8d, edx
    *(bytes<0>*)<sym> = t596;

    // 0x140b489a1: lea r9d, [rsi + rdi]
    *(bytes<0>*)<sym> = t591;

    // 0x140b489a5: add r9d, 0x20
    *(bytes<0>*)<sym> = t597;

    // 0x140b489a9: and r9d, edx
    *(bytes<0>*)<sym> = t598;

    // 0x140b489ba: mov eax, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x140b489bc: and eax, edx
    *(bytes<0>*)<sym> = t600;

    // 0x140b489be: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = t601;
    *(uint8_t*)0x7fff001fedf2 = t602;
    *(uint8_t*)0x7fff001fedf1 = t603;
    *(uint32_t*)0x7fff001fedf0 = v3460;

    // 0x140b489c4: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b489ce: lea r14d, [r10 + rcx]
    *(bytes<0>*)<sym> = t599;

    // 0x140b489d2: and r14d, edx
    *(bytes<0>*)<sym> = t604;

    // 0x140b489d5: cmp r9d, r8d
    *(bytes<0>*)<sym> = t605;

    // 0x140b489db: adc r8d, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x140b489e8: and r15d, edx
    *(bytes<0>*)<sym> = t607;

    // 0x140b489f6: cmp r15d, r14d
    *(bytes<0>*)<sym> = t608;

    // 0x140b489f9: adc esi, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x140b489ff: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b48a09: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b48a48: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3681;

    // 0x140b48a98: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3309;

    // 0x140b48aa6: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3775;

    // 0x140b48ac2: cmp rdx, r11
    *(bytes<0>*)<sym> = 0xbe38e9ad18474a31;

    // 0x140b48ac5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140b48ad6: cmp rdx, r11
    *(bytes<0>*)<sym> = 0xbe38e9ad18474a32;

    // 0x140b48ae0: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3842;

    // 0x140b48b12: lea r11d, [rsi + rdi]
    *(bytes<0>*)<sym> = t591;

    // 0x140b48b1b: and r11d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x140b48b1e: lea edx, [rsi + rdi]
    *(bytes<0>*)<sym> = t591;

    // 0x140b48b21: add edx, 0x20
    *(bytes<0>*)<sym> = t611;

    // 0x140b48b24: and edx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x140b48b2c: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3911;

    // 0x140b48b39: cmp dword ptr [rbp - 0x28], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b48b44: lea ebx, [r10 + rcx]
    *(bytes<0>*)<sym> = t599;

    // 0x140b48b48: and ebx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x140b48b4a: cmp edx, r11d
    *(bytes<0>*)<sym> = t614;

    // 0x140b48b4d: adc ecx, r10d
    *(bytes<0>*)<sym> = t615;

    // 0x140b48b5a: and r11d, eax
    *(bytes<0>*)<sym> = t616;

    // 0x140b48b64: cmp r11d, ebx
    *(bytes<0>*)<sym> = t617;

    // 0x140b48b67: adc ecx, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x140b48b6d: cmp dword ptr [rbp - 0x40], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b48b76: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b48ba9: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4151;

    // 0x140b48bed: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b48bf6: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b48c61: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x140b48ca3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4485;

    // 0x140b48cba: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t619;
    *(uint8_t*)0x7fff001fedde = t620;
    *(uint8_t*)0x7fff001feddd = t621;
    *(uint8_t*)0x7fff001feddc = t622;
    *(uint8_t*)0x7fff001feddb = t623;
    *(uint8_t*)0x7fff001fedda = t624;
    *(uint8_t*)0x7fff001fedd9 = t625;
    *(uint64_t*)0x7fff001fedd8 = v3382;

    // 0x140b48ce0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t626;
    *(uint8_t*)0x7fff001fed9e = t627;
    *(uint8_t*)0x7fff001fed9d = t628;
    *(uint8_t*)0x7fff001fed9c = t629;
    *(uint8_t*)0x7fff001fed9b = t630;
    *(uint8_t*)0x7fff001fed9a = t631;
    *(uint8_t*)0x7fff001fed99 = t632;
    *(uint64_t*)0x7fff001fed98 = v4458;

    // 0x140b48cfd: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4598;

    // 0x140b48d4c: cmp r12, rax
    *(bytes<0>*)<sym> = t633;

    // 0x140b48d52: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4706;

    // 0x140b48d61: and eax, r11d
    *(bytes<0>*)<sym> = t634;

    // 0x140b48d67: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t635;
    *(uint8_t*)0x7fff001fee06 = t636;
    *(uint8_t*)0x7fff001fee05 = t637;
    *(uint8_t*)0x7fff001fee04 = t638;
    *(uint8_t*)0x7fff001fee03 = t639;
    *(uint8_t*)0x7fff001fee02 = t640;
    *(uint8_t*)0x7fff001fee01 = t641;
    *(uint64_t*)0x7fff001fee00 = v4724;

    // 0x140b48dcb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4830;

    // 0x140b48e21: lea edx, [rax + rbx]
    *(bytes<0>*)<sym> = t642;

    // 0x140b48e24: and edx, edi
    *(bytes<0>*)<sym> = t643;

    // 0x140b48e29: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4910;

    // 0x140b48e41: cmp r15d, edx
    *(bytes<0>*)<sym> = t644;

    // 0x140b48e48: lea r15d, [r8 + r9]
    *(bytes<0>*)<sym> = t645;

    // 0x140b48e59: and esi, edi
    *(bytes<0>*)<sym> = t646;

    // 0x140b48e66: add eax, r12d
    *(bytes<0>*)<sym> = t647;

    // 0x140b48e6b: cmp r11d, esi
    *(bytes<0>*)<sym> = t648;

    // 0x140b48e73: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t646;

    // 0x140b48e7e: and esi, r8d
    *(bytes<0>*)<sym> = t649;

    // 0x140b48e81: or esi, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x140b48e83: add esi, eax
    *(bytes<0>*)<sym> = t651;

    // 0x140b48f5b: lea esi, [r8 + rbx]
    *(bytes<0>*)<sym> = t642;

    // 0x140b48f5f: and esi, edi
    *(bytes<0>*)<sym> = t652;

    // 0x140b48f67: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5331;

    // 0x140b48f7a: cmp ecx, esi
    *(bytes<0>*)<sym> = t653;

    // 0x140b48f7f: add r9d, ebx
    *(bytes<0>*)<sym> = t654;

    // 0x140b48f85: and edi, edx
    *(bytes<0>*)<sym> = t655;

    // 0x140b48f95: add ecx, r12d
    *(bytes<0>*)<sym> = t647;

    // 0x140b48f9a: cmp r8d, edi
    *(bytes<0>*)<sym> = t656;

    // 0x140b48fa2: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t657;

    // 0x140b48fad: and edi, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x140b48faf: or edi, edx
    *(bytes<0>*)<sym> = t659;

    // 0x140b48fb1: add edi, ecx
    *(bytes<0>*)<sym> = t660;

    // 0x140b48fe5: and r8d, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x140b48fe8: and edi, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x140b48fea: and ecx, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x140b48ff6: shr ebx, 0x14
    *(bytes<0>*)<sym> = t662;

    // 0x140b48ffc: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b49002: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b49008: sub ebx, edx
    *(bytes<0>*)<sym> = t663;

    // 0x140b4900a: shl ebx, 0x14
    *(bytes<0>*)<sym> = t664;

    // 0x140b4900d: or ebx, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x140b4900f: mov dword ptr [rsi + r11], ebx
    *(uint8_t*)0x7fff001fed83 = t666;
    *(uint8_t*)0x7fff001fed82 = t667;
    *(uint8_t*)0x7fff001fed81 = t668;
    *(uint32_t*)0x7fff001fed80 = v5684;

    // 0x140b490ee: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t669;
    *(uint8_t*)0x7fff001feda6 = t670;
    *(uint8_t*)0x7fff001feda5 = t671;
    *(uint8_t*)0x7fff001feda4 = t672;
    *(uint8_t*)0x7fff001feda3 = t673;
    *(uint8_t*)0x7fff001feda2 = t674;
    *(uint8_t*)0x7fff001feda1 = t675;
    *(uint64_t*)0x7fff001feda0 = v5802;

    // 0x140b49123: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t676;
    *(uint8_t*)0x7fff001fecde = t677;
    *(uint8_t*)0x7fff001fecdd = t678;
    *(uint8_t*)0x7fff001fecdc = t679;
    *(uint8_t*)0x7fff001fecdb = t680;
    *(uint8_t*)0x7fff001fecda = t681;
    *(uint8_t*)0x7fff001fecd9 = t682;
    *(uint64_t*)0x7fff001fecd8 = v5985;

    // 0x140b4912f: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t683;
    *(uint8_t*)0x7fff001fecce = t684;
    *(uint8_t*)0x7fff001feccd = t685;
    *(uint8_t*)0x7fff001feccc = t686;
    *(uint8_t*)0x7fff001feccb = t687;
    *(uint8_t*)0x7fff001fecca = t688;
    *(uint8_t*)0x7fff001fecc9 = t689;
    *(uint64_t*)0x7fff001fecc8 = v6011;

    // 0x140b49176: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t690;
    *(uint8_t*)0x7fff001fecd6 = t691;
    *(uint8_t*)0x7fff001fecd5 = t692;
    *(uint8_t*)0x7fff001fecd4 = t693;
    *(uint8_t*)0x7fff001fecd3 = t694;
    *(uint8_t*)0x7fff001fecd2 = t695;
    *(uint8_t*)0x7fff001fecd1 = t696;
    *(uint64_t*)0x7fff001fecd0 = v6091;

    // 0x140b49185: and ecx, esi
    *(bytes<0>*)<sym> = t697;

    // 0x140b49187: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t698;
    *(uint8_t*)0x7fff001fee0e = t699;
    *(uint8_t*)0x7fff001fee0d = t700;
    *(uint8_t*)0x7fff001fee0c = t701;
    *(uint8_t*)0x7fff001fee0b = t702;
    *(uint8_t*)0x7fff001fee0a = t703;
    *(uint8_t*)0x7fff001fee09 = t704;
    *(uint64_t*)0x7fff001fee08 = v6114;

    // 0x140b4919a: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6152;

    // 0x140b491a5: mov r8d, r13d
    *(bytes<0>*)<sym> = t705;

    // 0x140b491ad: and r8d, esi
    *(bytes<0>*)<sym> = t706;

    // 0x140b491b0: mov eax, r13d
    *(bytes<0>*)<sym> = t705;

    // 0x140b491b3: and eax, 0xf5e36
    *(bytes<0>*)<sym> = t707;

    // 0x140b491b8: add eax, eax
    *(bytes<0>*)<sym> = t708;

    // 0x140b491ba: lea r9d, [r13 + 0x4f5e36]
    *(bytes<0>*)<sym> = t709;

    // 0x140b491c1: and r9d, esi
    *(bytes<0>*)<sym> = t710;

    // 0x140b491c4: neg eax
    *(bytes<0>*)<sym> = t711;

    // 0x140b491c6: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t712;

    // 0x140b491ca: add edi, 0x4f5e36
    *(bytes<0>*)<sym> = t713;

    // 0x140b491d0: and edi, esi
    *(bytes<0>*)<sym> = t714;

    // 0x140b491d9: mov ecx, eax
    *(bytes<0>*)<sym> = t715;

    // 0x140b491db: and ecx, esi
    *(bytes<0>*)<sym> = t716;

    // 0x140b491ed: and esi, 0x2c3585
    *(bytes<0>*)<sym> = t717;

    // 0x140b491f5: cmp edi, r9d
    *(bytes<0>*)<sym> = t718;

    // 0x140b491fb: cmp r9d, r8d
    *(bytes<0>*)<sym> = t719;

    // 0x140b491fe: adc eax, 0x561ac2
    *(bytes<0>*)<sym> = t720;

    // 0x140b49206: sub r8d, esi
    *(bytes<0>*)<sym> = t721;

    // 0x140b49209: sub r8d, ebx
    *(bytes<0>*)<sym> = t722;

    // 0x140b49216: and r9d, r10d
    *(bytes<0>*)<sym> = t723;

    // 0x140b49224: and r11d, 0x37c71
    *(bytes<0>*)<sym> = t724;

    // 0x140b4922b: and eax, r10d
    *(bytes<0>*)<sym> = t725;

    // 0x140b49231: cmp r9d, eax
    *(bytes<0>*)<sym> = t726;

    // 0x140b49238: add esi, ebx
    *(bytes<0>*)<sym> = t727;

    // 0x140b4923a: neg esi
    *(bytes<0>*)<sym> = t728;

    // 0x140b4923f: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t729;

    // 0x140b49249: and r9d, ebx
    *(bytes<0>*)<sym> = t730;

    // 0x140b4924c: or r9d, r15d
    *(bytes<0>*)<sym> = t731;

    // 0x140b4924f: add r9d, r11d
    *(bytes<0>*)<sym> = t732;

    // 0x140b49252: cmp eax, ecx
    *(bytes<0>*)<sym> = t733;

    // 0x140b49254: adc r8d, 0
    *(bytes<0>*)<sym> = t734;

    // 0x140b49258: sub r8d, r9d
    *(bytes<0>*)<sym> = t735;

    // 0x140b4925b: add r8d, 0x1be38
    *(bytes<0>*)<sym> = t736;

    // 0x140b492f4: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = t737;
    *(uint8_t*)0x7fff001fecee = t738;
    *(uint8_t*)0x7fff001feced = t739;
    *(uint8_t*)0x7fff001fecec = t740;
    *(uint8_t*)0x7fff001feceb = t741;
    *(uint8_t*)0x7fff001fecea = t742;
    *(uint8_t*)0x7fff001fece9 = t743;
    *(uint64_t*)0x7fff001fece8 = v6652;

    // 0x140b4937f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v6797;

    // 0x140b49471: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t744;
    *(uint8_t*)0x7fff001fed9e = t745;
    *(uint8_t*)0x7fff001fed9d = t746;
    *(uint8_t*)0x7fff001fed9c = t747;
    *(uint8_t*)0x7fff001fed9b = t748;
    *(uint8_t*)0x7fff001fed9a = t749;
    *(uint8_t*)0x7fff001fed99 = t750;
    *(uint64_t*)0x7fff001fed98 = v7057;

    // 0x140b49478: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t751;
    *(uint8_t*)0x7fff001fed46 = t752;
    *(uint8_t*)0x7fff001fed45 = t753;
    *(uint8_t*)0x7fff001fed44 = t754;
    *(uint8_t*)0x7fff001fed43 = t755;
    *(uint8_t*)0x7fff001fed42 = t756;
    *(uint8_t*)0x7fff001fed41 = t757;
    *(uint64_t*)0x7fff001fed40 = v6520;

    // 0x140b49489: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t758;
    *(uint8_t*)0x7fff001fed26 = t759;
    *(uint8_t*)0x7fff001fed25 = t760;
    *(uint8_t*)0x7fff001fed24 = t761;
    *(uint8_t*)0x7fff001fed23 = t762;
    *(uint8_t*)0x7fff001fed22 = t763;
    *(uint8_t*)0x7fff001fed21 = t764;
    *(uint64_t*)0x7fff001fed20 = v7095;

    // 0x140b49494: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7114;

    // 0x140b494b0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7152;

    // 0x140b494f0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xaf;
    *(uint8_t*)0x7fff001fed36 = 0xfa;
    *(uint8_t*)0x7fff001fed35 = 0xfe;
    *(uint8_t*)0x7fff001fed34 = 0xca;
    *(uint8_t*)0x7fff001fed33 = 0xdf;
    *(uint8_t*)0x7fff001fed32 = 0x8f;
    *(uint8_t*)0x7fff001fed31 = 0xdb;
    *(uint64_t*)0x7fff001fed30 = v7230;

    // 0x140b494ff: and eax, r13d
    *(bytes<0>*)<sym> = t765;

    // 0x140b49505: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t766;
    *(uint8_t*)0x7fff001fee06 = t767;
    *(uint8_t*)0x7fff001fee05 = t768;
    *(uint8_t*)0x7fff001fee04 = t769;
    *(uint8_t*)0x7fff001fee03 = t770;
    *(uint8_t*)0x7fff001fee02 = t771;
    *(uint8_t*)0x7fff001fee01 = t772;
    *(uint64_t*)0x7fff001fee00 = v7265;

    // 0x140b49578: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xae;
    *(uint8_t*)0x7fff001fecfe = 0x10;
    *(uint8_t*)0x7fff001fecfd = 0xc4;
    *(uint8_t*)0x7fff001fecfc = 0xf3;
    *(uint8_t*)0x7fff001fecfb = 0xdd;
    *(uint8_t*)0x7fff001fecfa = 0x9c;
    *(uint8_t*)0x7fff001fecf9 = 0x96;
    *(uint64_t*)0x7fff001fecf8 = v7398;

    // 0x140b495be: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xdf;
    *(uint8_t*)0x7fff001fecf6 = 0xd2;
    *(uint8_t*)0x7fff001fecf5 = 0x66;
    *(uint8_t*)0x7fff001fecf4 = 0xa4;
    *(uint8_t*)0x7fff001fecf3 = 0x13;
    *(uint8_t*)0x7fff001fecf2 = 0xce;
    *(uint8_t*)0x7fff001fecf1 = 0xbd;
    *(uint64_t*)0x7fff001fecf0 = v7478;

    // 0x140b49604: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x1c;
    *(uint8_t*)0x7fff001fed06 = 0x2;
    *(uint8_t*)0x7fff001fed05 = 0x8;
    *(uint8_t*)0x7fff001fed04 = 0xaf;
    *(uint8_t*)0x7fff001fed03 = 0x6;
    *(uint8_t*)0x7fff001fed02 = 0xd1;
    *(uint8_t*)0x7fff001fed01 = 0xc;
    *(uint64_t*)0x7fff001fed00 = v7558;

    // 0x140b49618: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7586;

    // 0x140b49680: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7727;

    // 0x140b496bf: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t773;
    *(uint8_t*)0x7fff001feda6 = t774;
    *(uint8_t*)0x7fff001feda5 = t775;
    *(uint8_t*)0x7fff001feda4 = t776;
    *(uint8_t*)0x7fff001feda3 = t777;
    *(uint8_t*)0x7fff001feda2 = t778;
    *(uint8_t*)0x7fff001feda1 = t779;
    *(uint64_t*)0x7fff001feda0 = v7808;

    // 0x140b496d1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7833;

    // 0x140b496f5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7879;

    // 0x140b49825: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xec530bf8eb885508;

    // 0x140b49865: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0xe1;
    *(uint8_t*)0x7fff001fed1e = 0xa7;
    *(uint8_t*)0x7fff001fed1d = 0xb4;
    *(uint8_t*)0x7fff001fed1c = 0x1e;
    *(uint8_t*)0x7fff001fed1b = 0x7;
    *(uint8_t*)0x7fff001fed1a = 0x64;
    *(uint8_t*)0x7fff001fed19 = 0x34;
    *(uint64_t*)0x7fff001fed18 = v8323;

    // 0x140b498ac: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t780;
    *(uint8_t*)0x7fff001fed2e = t781;
    *(uint8_t*)0x7fff001fed2d = t782;
    *(uint8_t*)0x7fff001fed2c = t783;
    *(uint8_t*)0x7fff001fed2b = t784;
    *(uint8_t*)0x7fff001fed2a = t785;
    *(uint8_t*)0x7fff001fed29 = t786;
    *(uint64_t*)0x7fff001fed28 = v8423;

    // 0x140b498f7: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8513;

    // 0x140b49982: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t787;
    *(uint8_t*)0x7fff001fed3e = t788;
    *(uint8_t*)0x7fff001fed3d = t789;
    *(uint8_t*)0x7fff001fed3c = t790;
    *(uint8_t*)0x7fff001fed3b = t791;
    *(uint8_t*)0x7fff001fed3a = t792;
    *(uint8_t*)0x7fff001fed39 = t793;
    *(uint64_t*)0x7fff001fed38 = v8694;

    // 0x140b49998: imul eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t794;

    // 0x140b499a7: add ecx, eax
    *(bytes<0>*)<sym> = t795;

    // 0x140b499a9: add ecx, 0xc409f748
    *(bytes<0>*)<sym> = t796;

    // 0x140b49a1e: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8147;

    // 0x140b49a2c: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8389;

    // 0x140b49a5a: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8982;

    // 0x140b49a62: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9000;

    // 0x140b49a68: cmp qword ptr [rbp - 0x100], 0
    *(bytes<0>*)<sym> = v7230;

    // 0x140b49a79: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9037;

    // 0x140b49a80: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9055;

    // 0x140b49aba: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t797;
    *(uint8_t*)0x7fff001fedbe = t798;
    *(uint8_t*)0x7fff001fedbd = t799;
    *(uint8_t*)0x7fff001fedbc = t800;
    *(uint8_t*)0x7fff001fedbb = t801;
    *(uint8_t*)0x7fff001fedba = t802;
    *(uint8_t*)0x7fff001fedb9 = t803;
    *(uint64_t*)0x7fff001fedb8 = v9131;

    // 0x140b49b07: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b49b0e: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b49b2a: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001fed87 = t804;
    *(uint8_t*)0x7fff001fed86 = t805;
    *(uint8_t*)0x7fff001fed85 = t806;
    *(uint8_t*)0x7fff001fed84 = t807;
    *(uint8_t*)0x7fff001fed83 = t808;
    *(uint8_t*)0x7fff001fed82 = t809;
    *(uint8_t*)0x7fff001fed81 = t810;
    *(uint64_t*)0x7fff001fed80 = v9276;

    // 0x140b49b5a: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b49b65: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b49b77: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b49b92: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9442;

    // 0x140b49b9c: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b49c16: or ebx, edi
    *(bytes<0>*)<sym> = t811;

    // 0x140b49c18: cmp rdx, rsi
    *(bytes<0>*)<sym> = v9611;

    // 0x140b49c1b: adc r9d, edi
    *(bytes<0>*)<sym> = t812;

    // 0x140b49c21: cmp rdx, rax
    *(bytes<0>*)<sym> = v9611;

    // 0x140b49c24: sbb r9d, ebx
    *(bytes<0>*)<sym> = t813;

    // 0x140b49c2e: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t814;
    *(uint8_t*)0x7fff001fedf6 = t815;
    *(uint8_t*)0x7fff001fedf5 = t816;
    *(uint8_t*)0x7fff001fedf4 = t817;
    *(uint8_t*)0x7fff001fedf3 = t818;
    *(uint8_t*)0x7fff001fedf2 = t819;
    *(uint8_t*)0x7fff001fedf1 = t820;
    *(uint64_t*)0x7fff001fedf0 = v9692;

    // 0x140b49c5a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9754;

    // 0x140b49dae: movzx eax, al
    *(bytes<0>*)<sym> = t821;
    *(bytes<0>*)<sym> = t822;

    // 0x140b49e49: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t823;
    *(uint8_t*)0x7fff001fee46 = t824;
    *(uint8_t*)0x7fff001fee45 = t825;
    *(uint8_t*)0x7fff001fee44 = t826;
    *(uint8_t*)0x7fff001fee43 = t827;
    *(uint8_t*)0x7fff001fee42 = t828;
    *(uint8_t*)0x7fff001fee41 = t829;
    *(uint64_t*)0x7fff001fee40 = v10300;

    // 0x140b49e54: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t830;
    *(uint8_t*)0x7fff001fee4e = t831;
    *(uint8_t*)0x7fff001fee4d = t832;
    *(uint8_t*)0x7fff001fee4c = t833;
    *(uint8_t*)0x7fff001fee4b = t834;
    *(uint8_t*)0x7fff001fee4a = t835;
    *(uint8_t*)0x7fff001fee49 = t836;
    *(uint64_t*)0x7fff001fee48 = v10313;

    // 0x140b49e59: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t837;
    *(uint8_t*)0x7fff001fee76 = t838;
    *(uint8_t*)0x7fff001fee75 = t839;
    *(uint8_t*)0x7fff001fee74 = t840;
    *(uint8_t*)0x7fff001fee73 = t841;
    *(uint8_t*)0x7fff001fee72 = t842;
    *(uint8_t*)0x7fff001fee71 = t843;
    *(uint64_t*)0x7fff001fee70 = v8945;

    // 0x140b49e62: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t844;
    *(uint8_t*)0x7fff001fee8e = t845;
    *(uint8_t*)0x7fff001fee8d = t846;
    *(uint8_t*)0x7fff001fee8c = t847;
    *(uint8_t*)0x7fff001fee8b = t848;
    *(uint8_t*)0x7fff001fee8a = t849;
    *(uint8_t*)0x7fff001fee89 = t850;
    *(uint64_t*)0x7fff001fee88 = v10337;

    // 0x140b49e67: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t851;
    *(uint8_t*)0x7fff001fef2e = t852;
    *(uint8_t*)0x7fff001fef2d = t853;
    *(uint8_t*)0x7fff001fef2c = t854;
    *(uint8_t*)0x7fff001fef2b = t855;
    *(uint8_t*)0x7fff001fef2a = t856;
    *(uint8_t*)0x7fff001fef29 = t857;
    *(uint64_t*)0x7fff001fef28 = v9814;

    // 0x140b49e6f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t858;
    *(uint8_t*)0x7fff001fef36 = t859;
    *(uint8_t*)0x7fff001fef35 = t860;
    *(uint8_t*)0x7fff001fef34 = t861;
    *(uint8_t*)0x7fff001fef33 = t862;
    *(uint8_t*)0x7fff001fef32 = t863;
    *(uint8_t*)0x7fff001fef31 = t864;
    *(uint64_t*)0x7fff001fef30 = v9976;

    // 0x140b49e77: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t865;
    *(uint8_t*)0x7fff001fef66 = t866;
    *(uint8_t*)0x7fff001fef65 = t867;
    *(uint8_t*)0x7fff001fef64 = t868;
    *(uint8_t*)0x7fff001fef63 = t869;
    *(uint8_t*)0x7fff001fef62 = t870;
    *(uint8_t*)0x7fff001fef61 = t871;
    *(uint64_t*)0x7fff001fef60 = v10104;

    // 0x140b49e7f: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t872;
    *(uint8_t*)0x7fff001fef6e = t873;
    *(uint8_t*)0x7fff001fef6d = t874;
    *(uint8_t*)0x7fff001fef6c = t875;
    *(uint8_t*)0x7fff001fef6b = t876;
    *(uint8_t*)0x7fff001fef6a = t877;
    *(uint8_t*)0x7fff001fef69 = t878;
    *(uint64_t*)0x7fff001fef68 = v10151;

    // 0x140b49e87: mov qword ptr [r12 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t879;
    *(uint8_t*)0x7fff001fef96 = t880;
    *(uint8_t*)0x7fff001fef95 = t881;
    *(uint8_t*)0x7fff001fef94 = t882;
    *(uint8_t*)0x7fff001fef93 = t883;
    *(uint8_t*)0x7fff001fef92 = t884;
    *(uint8_t*)0x7fff001fef91 = t885;
    *(uint64_t*)0x7fff001fef90 = v10244;

    // 0x140b49eb5: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t886;
    *(uint8_t*)0x7fff001fef9e = t887;
    *(uint8_t*)0x7fff001fef9d = t888;
    *(uint8_t*)0x7fff001fef9c = t889;
    *(uint8_t*)0x7fff001fef9b = t890;
    *(uint8_t*)0x7fff001fef9a = t891;
    *(uint8_t*)0x7fff001fef99 = t892;
    *(uint64_t*)0x7fff001fef98 = v10456;

    // 0x140b49ed3: movzx eax, al
    *(bytes<0>*)<sym> = t893;
    *(bytes<0>*)<sym> = t894;

    // 0x140b49f0f: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10566;

    // 0x140b49f88: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10679;

    // 0x14045dce4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x14045dce9;

    // 0x14045dcf1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x14045dcf5;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t895;
    *(uint8_t*)0x7fff001feff6 = t896;
    *(uint8_t*)0x7fff001feff5 = t897;
    *(uint8_t*)0x7fff001feff4 = t898;
    *(uint8_t*)0x7fff001feff3 = t899;
    *(uint8_t*)0x7fff001feff2 = t900;
    *(uint8_t*)0x7fff001feff1 = t901;
    *(uint64_t*)0x7fff001feff0 = v10938;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t902;
    *(uint8_t*)0x7fff001fefee = t903;
    *(uint8_t*)0x7fff001fefed = t904;
    *(uint8_t*)0x7fff001fefec = t905;
    *(uint8_t*)0x7fff001fefeb = t906;
    *(uint8_t*)0x7fff001fefea = t907;
    *(uint8_t*)0x7fff001fefe9 = t908;
    *(uint64_t*)0x7fff001fefe8 = v10946;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t909;
    *(uint8_t*)0x7fff001fefe6 = t910;
    *(uint8_t*)0x7fff001fefe5 = t911;
    *(uint8_t*)0x7fff001fefe4 = t912;
    *(uint8_t*)0x7fff001fefe3 = t913;
    *(uint8_t*)0x7fff001fefe2 = t914;
    *(uint8_t*)0x7fff001fefe1 = t915;
    *(uint64_t*)0x7fff001fefe0 = v10978;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t916;
    *(uint8_t*)0x7fff001fefde = t917;
    *(uint8_t*)0x7fff001fefdd = t918;
    *(uint8_t*)0x7fff001fefdc = t919;
    *(uint8_t*)0x7fff001fefdb = t920;
    *(uint8_t*)0x7fff001fefda = t921;
    *(uint8_t*)0x7fff001fefd9 = t922;
    *(uint64_t*)0x7fff001fefd8 = v10976;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;
```
