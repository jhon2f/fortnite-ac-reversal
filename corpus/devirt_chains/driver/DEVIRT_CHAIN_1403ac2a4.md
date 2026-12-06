# Devirtualized pseudocode — chain driver_1403ac2a4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ac2a4` |
| seed | `0xb3df2aee5626ac5d` |
| insns_emulated | `3375` |
| expected_insns | `910` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12c6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 868 |
| raw mem_writes | 5903 |
| stmts after lifting | 2049 |
| constant-only writes before fold | 997 |
| constant-only writes after fold  | 997 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 509 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12c8
```

## CSE common sub-expressions

```
    t1 = (v2819 - v2792)
    t2 = (v2794 + v2892)
    t3 = (v2896 >> 0x21)
    t4 = (v2894 & v2905)
    t5 = zext<?>(v2922)
    t6 = (v2907 - v2792)
    t7 = (v2792 + v2842)
    t8 = (v2923 << 0x21)
    t9 = (v2931 - v2842)
   t10 = (v2954 + v2947)
   t11 = (v2939 + v2970)
   t12 = (v2821 - v2842)
   t13 = (v3003 - v2970)
   t14 = (v3390 & v2794)
   t15 = (v2794 >> 0x28)
   t16 = (v3168 + v3477)
   t17 = (v3618 >> 0x25)
   t18 = (v3585 & v3643)
   t19 = (v3566 >> 0x26)
   t20 = zext<?>(v3674)
   t21 = (v3587 & v3643)
   t22 = (v3698 << 0x26)
   t23 = (v3706 | v3683)
   t24 = (v3713 - v3519)
   t25 = (v3739 + v3519)
   t26 = (v4250 ^ v4246)
   t27 = (v4252 * v4246)
   t28 = (v4263 >> 0x3c)
   t29 = (v4291 >> 0x8)
   t30 = zext<?>(v4302)
   t31 = (v4295 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t32 = (v4305 ^ v4259)
   t33 = (v4312 * v4246)
   t34 = (v4325 ^ v4323)
   t35 = (v4327 * v4323)
   t36 = (v4338 >> 0x3c)
   t37 = (v4347 >> 0x8)
   t38 = zext<?>(v4358)
   t39 = (v4351 >> (zext<64>(extract<7:0>(v4340)) & 0x3f))
   t40 = (v4361 ^ v4334)
   t41 = (v4368 * v4323)
   t42 = (v4319 ^ v4375)
   t43 = (v4386 ^ v4379)
   t44 = (v4397 ^ v4395)
   t45 = (v4401 * v4395)
   t46 = (v4412 >> 0x3c)
   t47 = (v4421 >> 0x8)
   t48 = zext<?>(v4432)
   t49 = (v4425 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t50 = (v4435 ^ v4408)
   t51 = (v4442 * v4395)
   t52 = (v4449 ^ v4375)
   t53 = (v4460 ^ v4453)
   t54 = (v4462 | v4388)
   t55 = concat(extract<63:8>(v4453), ((v4516 == 1) ? 0x1 : 0x0))
   t56 = (v4524 ^ v4520)
   t57 = (v4526 * v4520)
   t58 = (v4537 >> 0x3c)
   t59 = (v4546 >> 0x8)
   t60 = zext<?>(v4557)
   t61 = (v4550 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
   t62 = (v4560 ^ v4533)
   t63 = (v4567 * v4520)
   t64 = concat(0x0, (0x1 & ((v4516 == 1) ? 0x1 : 0x0)))
   t65 = (v4574 ^ v4375)
   t66 = concat(0x0, ((v4607 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v4614)
   t68 = (v4619 ^ v4617)
   t69 = (v4621 * v4617)
   t70 = (v4632 >> 0x3c)
   t71 = (v4641 >> 0x8)
   t72 = zext<?>(v4652)
   t73 = (v4645 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
   t74 = zext<?>(v4662)
   t75 = (v4655 ^ v4628)
   t76 = (v4681 * v4617)
   t77 = (v4688 ^ v4375)
   t78 = (v4718 - v4710)
   t79 = (v4739 + v4720)
   t80 = (v4741 * v4663)
   t81 = (v4759 ^ v4755)
   t82 = (v4761 * v4755)
   t83 = (v4772 >> 0x3c)
   t84 = (v4798 >> 0x3e)
   t85 = zext<?>(v4809)
   t86 = (v4802 >> (zext<64>(extract<7:0>(v4774)) & 0x3f))
   t87 = (v4753 + v4710)
   t88 = (v4831 ^ v4829)
   t89 = (v4833 * v4829)
   t90 = (v4844 >> 0x3c)
   t91 = (v4853 >> 0x3e)
   t92 = zext<?>(v4864)
   t93 = (v4857 >> (zext<64>(extract<7:0>(v4846)) & 0x3f))
   t94 = (v4812 ^ v4768)
   t95 = (v4874 * v4755)
   t96 = (v4867 ^ v4840)
   t97 = (v4885 * v4829)
   t98 = (v4892 ^ v4881)
   t99 = (v4907 ^ v4903)
  t100 = (v4909 * v4903)
  t101 = (v4920 >> 0x3c)
  t102 = (v4929 >> 0x3e)
  t103 = zext<?>(v4940)
  t104 = (v4933 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
  t105 = (v4950 ^ v4896)
  t106 = (v4943 ^ v4916)
  t107 = (v4959 * v4903)
  t108 = (v4966 ^ v4881)
  t109 = (v4977 ^ v4970)
  t110 = (v4999 - v4827)
  t111 = (v4979 | v4952)
  t112 = concat(extract<63:8>(v5028), ((v5033 == 1) ? 0x1 : 0x0))
  t113 = concat(extract<63:8>(v5028), (((v5033 == 1) ? 0x1 : 0x0) & 0x1))
  t114 = (v5057 ^ v5055)
  t115 = (v5059 * v5055)
  t116 = (v5070 >> 0x3c)
  t117 = (v5079 >> 0x3e)
  t118 = zext<?>(v5090)
  t119 = (v5083 >> (zext<64>(extract<7:0>(v5072)) & 0x3f))
  t120 = (v5093 ^ v5066)
  t121 = (v5100 * v5055)
  t122 = (v5107 ^ v4881)
  t123 = (v5118 ^ v5111)
  t124 = concat(0x0, ((v5125 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5143)
  t126 = zext<?>(v5146)
  t127 = (v5169 ^ v5167)
  t128 = (v5171 * v5167)
  t129 = (v5182 >> 0x3c)
  t130 = (v5191 >> 0x3e)
  t131 = zext<?>(v5202)
  t132 = (v5195 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
  t133 = (v5205 ^ v5178)
  t134 = (v5212 * v5167)
  t135 = (v5219 ^ v4881)
  t136 = (v5223 - v5009)
  t137 = (v5230 - v5024)
  t138 = (v5259 + v5251)
  t139 = (v5261 * v5154)
  t140 = (v5485 + v5024)
  t141 = (v5500 + v5238)
  t142 = (v5510 - v5502)
  t143 = (v5704 - v5009)
  t144 = (v5711 - v5024)
  t145 = (v5719 - v5485)
  t146 = (v5727 - v5533)
  t147 = (v5743 + v5735)
  t148 = (v5502 + v3011)
  t149 = (v5753 + v5533)
  t150 = (v5769 + v5761)
  t151 = (v5833 * v3088)
  t152 = zext<?>(v5839)
  t153 = zext<?>(v5842)
  t154 = (v5843 + v5843)
  t155 = (v5835 + v5858)
  t156 = (v5860 - v5850)
  t157 = (v5874 | v5876)
  t158 = (v5906 + v5898)
  t159 = (v5878 * v5908)
  t160 = (v5862 & v5920)
  t161 = (v5929 >> 0x21)
  t162 = (v5938 >> 0x20)
  t163 = zext<?>(v5947)
  t164 = zext<?>(v5963)
  t165 = (v5864 & v5920)
  t166 = zext<?>(v5987)
  t167 = zext<?>(v5996)
  t168 = (v5997 << 0x21)
  t169 = (v6005 + v5972)
  t170 = (v6012 + v5898)
  t171 = (v5898 + v3075)
  t172 = (v6020 - v5916)
  t173 = (v6028 - v5916)
  t174 = (v5916 + v6046)
  t175 = (v6050 - v6046)
  t176 = (v5908 - v6058)
  t177 = (v5825 + v6058)
  t178 = (v6090 * v6092)
  t179 = (v6066 - v6094)
  t180 = (v6074 - v6094)
  t181 = (v6082 + v6094)
  t182 = (v6106 - v6124)
  t183 = (v6114 + v6124)
  t184 = (v6144 + v6136)
  t185 = (v6185 & 0xffffffffffffff00)
  t186 = (v6189 - v6196)
  t187 = (v6198 + v6206)
  t188 = (v6187 - v6196)
  t189 = (v6224 | v6092)
  t190 = (v6242 | v6233)
  t191 = (v6244 * v6216)
  t192 = (v6196 + v6253)
  t193 = (v6208 - v6253)
  t194 = (v6216 - v6253)
  t195 = (v6257 + v6281)
  t196 = (v6273 - v6281)
  t197 = concat(extract<63:8>(v6285), 0x0)
  t198 = (v6341 | v5028)
  t199 = concat(extract<63:8>(v6158), ((v6348 == 0) ? 0x1 : 0x0))
  t200 = concat(extract<63:8>(v6158), (((v6348 == 0) ? 0x1 : 0x0) & 0x1a))
  t201 = zext<?>(v6404)
  t202 = (v6405 | v6325)
  t203 = (v6414 * v3088)
  t204 = (v6416 * v6407)
  t205 = (v6420 + v5835)
  t206 = (v6443 * v6407)
  t207 = (v6445 + v6449)
  t208 = (v6451 + 0x1)
  t209 = (v6459 * v3101)
  t210 = (v6490 - v6483)
  t211 = (v6500 + v6492)
  t212 = (v6510 | v6226)
  t213 = (v6542 * v6502)
  t214 = (v6555 + v6549)
  t215 = (v6624 * v6632)
  t216 = (v6657 * v6632)
  t217 = (v6632 * v6669)
  t218 = (v6677 - v6671)
  t219 = (v6693 + v6671)
  t220 = (v6669 - v6708)
  t221 = (v6735 * v6737)
  t222 = -(v6665)
  t223 = (v6751 + v6743)
  t224 = (v6743 - v6761)
  t225 = (v6773 + v6765)
  t226 = (v6775 * v6737)
  t227 = (v6737 | v6240)
  t228 = -(v6838)
  t229 = (v4101 | v6519)
  t230 = (v6892 | v6885)
  t231 = (v6908 * v6901)
  t232 = (v6914 + v6910)
  t233 = (v6916 * v6924)
  t234 = (v6941 + v6924)
  t235 = (v6943 - v6671)
  t236 = (v6951 - v6693)
  t237 = (v6967 + v6708)
  t238 = (v6959 - v6739)
  t239 = (v6727 - v6739)
  t240 = (v6969 + v6739)
  t241 = (v6985 - v7003)
  t242 = (v6993 + v7003)
  t243 = (v7023 + v7015)
  t244 = (v7060 + v6634)
  t245 = (v7087 + v4692)
  t246 = (v7089 * v4663)
  t247 = (v7115 + v7097)
  t248 = (v6765 - v6783)
  t249 = (v7156 + v7148)
  t250 = (v7148 - v7166)
  t251 = (v7182 + v6665)
  t252 = (v7190 + v6761)
  t253 = (v7198 + v6783)
  t254 = (v7206 + v7166)
  t255 = (v7230 + v7222)
  t256 = (v7232 + v5783)
  t257 = extract<63:56>(v2048)
  t258 = extract<55:48>(v2048)
  t259 = extract<47:40>(v2048)
  t260 = extract<39:32>(v2048)
  t261 = extract<31:24>(v2048)
  t262 = extract<23:16>(v2048)
  t263 = extract<15:8>(v2048)
  t264 = extract<63:56>(v2050)
  t265 = extract<55:48>(v2050)
  t266 = extract<47:40>(v2050)
  t267 = extract<39:32>(v2050)
  t268 = extract<31:24>(v2050)
  t269 = extract<23:16>(v2050)
  t270 = extract<15:8>(v2050)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2051)
  t293 = extract<55:48>(v2051)
  t294 = extract<47:40>(v2051)
  t295 = extract<39:32>(v2051)
  t296 = extract<31:24>(v2051)
  t297 = extract<23:16>(v2051)
  t298 = extract<15:8>(v2051)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2057)
  t314 = extract<55:48>(v2057)
  t315 = extract<47:40>(v2057)
  t316 = extract<39:32>(v2057)
  t317 = extract<31:24>(v2057)
  t318 = extract<23:16>(v2057)
  t319 = extract<15:8>(v2057)
  t320 = extract<63:56>(v2403)
  t321 = extract<55:48>(v2403)
  t322 = extract<47:40>(v2403)
  t323 = extract<39:32>(v2403)
  t324 = extract<31:24>(v2403)
  t325 = extract<23:16>(v2403)
  t326 = extract<15:8>(v2403)
  t327 = extract<63:56>(v2059)
  t328 = extract<55:48>(v2059)
  t329 = extract<47:40>(v2059)
  t330 = extract<39:32>(v2059)
  t331 = extract<31:24>(v2059)
  t332 = extract<23:16>(v2059)
  t333 = extract<15:8>(v2059)
  t334 = extract<63:56>(v2049)
  t335 = extract<55:48>(v2049)
  t336 = extract<47:40>(v2049)
  t337 = extract<39:32>(v2049)
  t338 = extract<31:24>(v2049)
  t339 = extract<23:16>(v2049)
  t340 = extract<15:8>(v2049)
  t341 = (v2907 - v2892)
  t342 = (extract<31:0>(v2898) + zext<?>(v2916))
  t343 = extract<63:56>(v3032)
  t344 = extract<55:48>(v3032)
  t345 = extract<47:40>(v3032)
  t346 = extract<39:32>(v3032)
  t347 = extract<31:24>(v3032)
  t348 = extract<23:16>(v3032)
  t349 = extract<15:8>(v3032)
  t350 = extract<63:56>(v3049)
  t351 = extract<55:48>(v3049)
  t352 = extract<47:40>(v3049)
  t353 = extract<39:32>(v3049)
  t354 = extract<31:24>(v3049)
  t355 = extract<23:16>(v3049)
  t356 = extract<15:8>(v3049)
  t357 = extract<63:56>(v3075)
  t358 = extract<55:48>(v3075)
  t359 = extract<47:40>(v3075)
  t360 = extract<39:32>(v3075)
  t361 = extract<31:24>(v3075)
  t362 = extract<23:16>(v3075)
  t363 = extract<15:8>(v3075)
  t364 = extract<63:56>(v3088)
  t365 = extract<55:48>(v3088)
  t366 = extract<47:40>(v3088)
  t367 = extract<39:32>(v3088)
  t368 = extract<31:24>(v3088)
  t369 = extract<23:16>(v3088)
  t370 = extract<15:8>(v3088)
  t371 = extract<63:56>(v3116)
  t372 = extract<55:48>(v3116)
  t373 = extract<47:40>(v3116)
  t374 = extract<39:32>(v3116)
  t375 = extract<31:24>(v3116)
  t376 = extract<23:16>(v3116)
  t377 = extract<15:8>(v3116)
  t378 = extract<63:56>(v3142)
  t379 = extract<55:48>(v3142)
  t380 = extract<47:40>(v3142)
  t381 = extract<39:32>(v3142)
  t382 = extract<31:24>(v3142)
  t383 = extract<23:16>(v3142)
  t384 = extract<15:8>(v3142)
  t385 = extract<63:56>(v3155)
  t386 = extract<55:48>(v3155)
  t387 = extract<47:40>(v3155)
  t388 = extract<39:32>(v3155)
  t389 = extract<31:24>(v3155)
  t390 = extract<23:16>(v3155)
  t391 = extract<15:8>(v3155)
  t392 = extract<63:56>(v3496)
  t393 = extract<55:48>(v3496)
  t394 = extract<47:40>(v3496)
  t395 = extract<39:32>(v3496)
  t396 = extract<31:24>(v3496)
  t397 = extract<23:16>(v3496)
  t398 = extract<15:8>(v3496)
  t399 = (extract<31:0>(v3659) + zext<?>(v3668))
  t400 = extract<63:56>(v3713)
  t401 = extract<55:48>(v3713)
  t402 = extract<47:40>(v3713)
  t403 = extract<39:32>(v3713)
  t404 = extract<31:24>(v3713)
  t405 = extract<23:16>(v3713)
  t406 = extract<15:8>(v3713)
  t407 = extract<63:56>(v3804)
  t408 = extract<55:48>(v3804)
  t409 = extract<47:40>(v3804)
  t410 = extract<39:32>(v3804)
  t411 = extract<31:24>(v3804)
  t412 = extract<23:16>(v3804)
  t413 = extract<15:8>(v3804)
  t414 = extract<31:0>(v4265)
  t415 = extract<31:0>(v4340)
  t416 = extract<31:0>(v4414)
  t417 = extract<31:0>(v4539)
  t418 = (v4585 - v4592)
  t419 = (0x1 & ((v4516 == 1) ? 0x1 : 0x0))
  t420 = zext<?>(v4613)
  t421 = extract<31:0>(v4634)
  t422 = (extract<31:0>(v4611) & v4614)
  t423 = extract<63:56>(v4663)
  t424 = extract<55:48>(v4663)
  t425 = extract<47:40>(v4663)
  t426 = extract<39:32>(v4663)
  t427 = extract<31:24>(v4662)
  t428 = extract<23:16>(v4662)
  t429 = extract<15:8>(v4662)
  t430 = extract<63:56>(v4692)
  t431 = extract<55:48>(v4692)
  t432 = extract<47:40>(v4692)
  t433 = extract<39:32>(v4692)
  t434 = extract<31:24>(v4692)
  t435 = extract<23:16>(v4692)
  t436 = extract<15:8>(v4692)
  t437 = extract<31:0>(v4774)
  t438 = extract<31:0>(v4846)
  t439 = extract<31:0>(v4922)
  t440 = extract<63:56>(v5028)
  t441 = extract<55:48>(v5028)
  t442 = extract<47:40>(v5028)
  t443 = extract<39:32>(v5028)
  t444 = extract<31:24>(v5028)
  t445 = extract<23:16>(v5028)
  t446 = extract<15:8>(v5028)
  t447 = extract<31:0>(v5072)
  t448 = extract<63:56>(v5120)
  t449 = extract<55:48>(v5120)
  t450 = extract<47:40>(v5120)
  t451 = extract<39:32>(v5120)
  t452 = extract<31:24>(v5120)
  t453 = extract<23:16>(v5120)
  t454 = extract<15:8>(v5120)
  t455 = (((v5033 == 1) ? 0x1 : 0x0) & 0x1)
  t456 = zext<?>(v5142)
  t457 = (extract<31:0>(v5140) & v5143)
  t458 = extract<63:56>(v5147)
  t459 = extract<55:48>(v5147)
  t460 = extract<47:40>(v5147)
  t461 = extract<39:32>(v5147)
  t462 = extract<31:24>(v5146)
  t463 = extract<23:16>(v5146)
  t464 = extract<15:8>(v5146)
  t465 = extract<31:0>(v5184)
  t466 = extract<63:56>(v5009)
  t467 = extract<55:48>(v5009)
  t468 = extract<47:40>(v5009)
  t469 = extract<39:32>(v5009)
  t470 = extract<31:24>(v5009)
  t471 = extract<23:16>(v5009)
  t472 = extract<15:8>(v5009)
  t473 = extract<63:56>(v5783)
  t474 = extract<55:48>(v5783)
  t475 = extract<47:40>(v5783)
  t476 = extract<39:32>(v5783)
  t477 = extract<31:24>(v5783)
  t478 = extract<23:16>(v5783)
  t479 = extract<15:8>(v5783)
  t480 = extract<31:0>(v5835)
  t481 = (v5839 & 0x252daec1)
  t482 = extract<63:56>(v5878)
  t483 = extract<55:48>(v5878)
  t484 = extract<47:40>(v5878)
  t485 = extract<39:32>(v5878)
  t486 = extract<31:24>(v5878)
  t487 = extract<23:16>(v5878)
  t488 = extract<15:8>(v5878)
  t489 = (extract<31:0>(v5940) & 0x6e58d257)
  t490 = (v5922 - v5858)
  t491 = (extract<31:0>(v5931) + zext<?>(v5957))
  t492 = (v5922 - v5972)
  t493 = (v5963 - (v5947 + zext<?>(v5981)))
  t494 = (v5987 + 0x772c692b)
  t495 = extract<63:56>(v6352)
  t496 = extract<55:48>(v6352)
  t497 = extract<47:40>(v6352)
  t498 = extract<39:32>(v6352)
  t499 = extract<31:24>(v6352)
  t500 = extract<23:16>(v6352)
  t501 = extract<15:8>(v6352)
  t502 = extract<63:56>(v6158)
  t503 = extract<55:48>(v6158)
  t504 = extract<47:40>(v6158)
  t505 = extract<39:32>(v6158)
  t506 = extract<31:24>(v6158)
  t507 = extract<23:16>(v6158)
  t508 = extract<15:8>(v6158)
  t509 = extract<63:56>(v6307)
  t510 = extract<55:48>(v6307)
  t511 = extract<47:40>(v6307)
  t512 = extract<39:32>(v6307)
  t513 = extract<31:24>(v6307)
  t514 = extract<23:16>(v6307)
  t515 = extract<15:8>(v6307)
  t516 = (((v6348 == 0) ? 0x1 : 0x0) & 0x1a)
  t517 = zext<?>(v6403)
  t518 = extract<63:56>(v6424)
  t519 = extract<55:48>(v6424)
  t520 = extract<47:40>(v6424)
  t521 = extract<39:32>(v6424)
  t522 = extract<31:24>(v6424)
  t523 = extract<23:16>(v6424)
  t524 = extract<15:8>(v6424)
  t525 = extract<63:56>(v6466)
  t526 = extract<55:48>(v6466)
  t527 = extract<47:40>(v6466)
  t528 = extract<39:32>(v6466)
  t529 = extract<31:24>(v6466)
  t530 = extract<23:16>(v6466)
  t531 = extract<15:8>(v6466)
  t532 = extract<63:56>((v4101 | v6519))
  t533 = extract<55:48>((v4101 | v6519))
  t534 = extract<47:40>((v4101 | v6519))
  t535 = extract<39:32>((v4101 | v6519))
  t536 = extract<31:24>((v4101 | v6519))
  t537 = extract<23:16>((v4101 | v6519))
  t538 = extract<15:8>((v4101 | v6519))
  t539 = extract<63:56>(v6563)
  t540 = extract<55:48>(v6563)
  t541 = extract<47:40>(v6563)
  t542 = extract<39:32>(v6563)
  t543 = extract<31:24>(v6563)
  t544 = extract<23:16>(v6563)
  t545 = extract<15:8>(v6563)
  t546 = extract<63:56>(v6634)
  t547 = extract<55:48>(v6634)
  t548 = extract<47:40>(v6634)
  t549 = extract<39:32>(v6634)
  t550 = extract<31:24>(v6634)
  t551 = extract<23:16>(v6634)
  t552 = extract<15:8>(v6634)
  t553 = extract<63:56>(v6693)
  t554 = extract<55:48>(v6693)
  t555 = extract<47:40>(v6693)
  t556 = extract<39:32>(v6693)
  t557 = extract<31:24>(v6693)
  t558 = extract<23:16>(v6693)
  t559 = extract<15:8>(v6693)
  t560 = extract<63:56>(v6708)
  t561 = extract<55:48>(v6708)
  t562 = extract<47:40>(v6708)
  t563 = extract<39:32>(v6708)
  t564 = extract<31:24>(v6708)
  t565 = extract<23:16>(v6708)
  t566 = extract<15:8>(v6708)
  t567 = extract<63:56>(v6864)
  t568 = extract<55:48>(v6864)
  t569 = extract<47:40>(v6864)
  t570 = extract<39:32>(v6864)
  t571 = extract<31:24>(v6864)
  t572 = extract<23:16>(v6864)
  t573 = extract<15:8>(v6864)
  t574 = extract<63:56>(v6926)
  t575 = extract<55:48>(v6926)
  t576 = extract<47:40>(v6926)
  t577 = extract<39:32>(v6926)
  t578 = extract<31:24>(v6926)
  t579 = extract<23:16>(v6926)
  t580 = extract<15:8>(v6926)
  t581 = extract<63:56>(v7037)
  t582 = extract<55:48>(v7037)
  t583 = extract<47:40>(v7037)
  t584 = extract<39:32>(v7037)
  t585 = extract<31:24>(v7037)
  t586 = extract<23:16>(v7037)
  t587 = extract<15:8>(v7037)
  t588 = extract<63:56>(v7068)
  t589 = extract<55:48>(v7068)
  t590 = extract<47:40>(v7068)
  t591 = extract<39:32>(v7068)
  t592 = extract<31:24>(v7068)
  t593 = extract<23:16>(v7068)
  t594 = extract<15:8>(v7068)
  t595 = extract<63:56>(v7123)
  t596 = extract<55:48>(v7123)
  t597 = extract<47:40>(v7123)
  t598 = extract<39:32>(v7123)
  t599 = extract<31:24>(v7123)
  t600 = extract<23:16>(v7123)
  t601 = extract<15:8>(v7123)
  t602 = extract<7:0>(v7306)
  t603 = (0x2 * extract<7:0>(v7306))
  t604 = (0x3 * extract<7:0>(v7306))
  t605 = (0x4 * extract<7:0>(v7306))
  t606 = (0x5 * extract<7:0>(v7306))
  t607 = (0x6 * extract<7:0>(v7306))
  t608 = (0x7 * extract<7:0>(v7306))
  t609 = (0x8 * extract<7:0>(v7306))
  t610 = (0x9 * extract<7:0>(v7306))
  t611 = (0xa * extract<7:0>(v7306))
  t612 = (0xb * extract<7:0>(v7306))
  t613 = (0xc * extract<7:0>(v7306))
  t614 = (0xd * extract<7:0>(v7306))
  t615 = (0xe * extract<7:0>(v7306))
  t616 = (0xf * extract<7:0>(v7306))
  t617 = (0x10 * extract<7:0>(v7306))
  t618 = (0x11 * extract<7:0>(v7306))
  t619 = (0x12 * extract<7:0>(v7306))
  t620 = (0x13 * extract<7:0>(v7306))
  t621 = (0x14 * extract<7:0>(v7306))
  t622 = (0x15 * extract<7:0>(v7306))
  t623 = (0x16 * extract<7:0>(v7306))
  t624 = (0x17 * extract<7:0>(v7306))
  t625 = (0x18 * extract<7:0>(v7306))
  t626 = (0x19 * extract<7:0>(v7306))
  t627 = (0x1a * extract<7:0>(v7306))
  t628 = (0x1b * extract<7:0>(v7306))
  t629 = (0x1c * extract<7:0>(v7306))
  t630 = (0x1d * extract<7:0>(v7306))
  t631 = (0x1e * extract<7:0>(v7306))
  t632 = (0x1f * extract<7:0>(v7306))
  t633 = (0x20 * extract<7:0>(v7306))
  t634 = (0x21 * extract<7:0>(v7306))
  t635 = (0x22 * extract<7:0>(v7306))
  t636 = (0x23 * extract<7:0>(v7306))
  t637 = (0x24 * extract<7:0>(v7306))
  t638 = (0x25 * extract<7:0>(v7306))
  t639 = (0x26 * extract<7:0>(v7306))
  t640 = (0x27 * extract<7:0>(v7306))
  t641 = (0x28 * extract<7:0>(v7306))
  t642 = (0x29 * extract<7:0>(v7306))
  t643 = (0x2a * extract<7:0>(v7306))
  t644 = (0x2b * extract<7:0>(v7306))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425d159a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fc5284: mov rbp, rsp
    rbp = v2770;

    // 0x140fc528e: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140fc5296: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x140fc529e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140fc52c1: mov rdx, rax
    rdx = v2817;

    // 0x140fc52c4: sub rdx, rdi
    rdx = t1;

    // 0x140fc52c7: mov rsi, r13
    rsi = v2815;

    // 0x140fc52ce: imul rsi, rdx
    rsi = v2821;

    // 0x140fc52f5: mov r14, rcx
    r14 = v2877;

    // 0x140fc5302: lea r9, [r8 + r10]
    r9 = t2;

    // 0x140fc5306: mov r11, r8
    r11 = v2794;

    // 0x140fc5309: shr r11, 0x21
    r11 = t3;

    // 0x140fc5317: and r9, rcx
    r9 = t4;

    // 0x140fc531d: adc r11d, 0
    r11 = t5;

    // 0x140fc5321: sub r9, rdi
    r9 = t6;

    // 0x140fc5324: add rdi, rsi
    rdi = t7;

    // 0x140fc5327: shl r11, 0x21
    r11 = t8;

    // 0x140fc532b: sub r9, rsi
    r9 = t9;

    // 0x140fc532e: add r9, r11
    r9 = t10;

    // 0x140fc5331: imul r9, r14
    r9 = v2962;

    // 0x140fc5335: add rdi, r9
    rdi = t11;

    // 0x140fc534a: mov r10, rcx
    r10 = v2999;

    // 0x140fc534d: sub rdx, rsi
    rdx = t12;

    // 0x140fc5350: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140fc5358: sub rdx, r9
    rdx = t13;

    // 0x140fc535b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140fc5364: imul rdx, r10
    rdx = v3024;

    // 0x140fc5368: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140fc537d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140fc5386: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140fc5392: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x140fc539a: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140fc53a9: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140fc53b8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140fc53c4: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140fc53d3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140fc53e2: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x140fc540e: imul rsi, r13
    rsi = v3199;

    // 0x140fc5439: mov rax, r15
    rax = v3101;

    // 0x140fc544d: mov r13, qword ptr [rbp - 0x10]
    r13 = v2877;

    // 0x140fc5451: imul rdx, r13
    rdx = v3265;

    // 0x140fc547b: mov r15, r10
    r15 = v3001;

    // 0x140fc5482: imul rdi, r10
    rdi = v3306;

    // 0x140fc5499: sub rax, r14
    rax = v3364;

    // 0x140fc54b3: mov r10, qword ptr [rbp - 0x80]
    r10 = v3129;

    // 0x140fc54b7: mov rdx, r10
    rdx = v3392;

    // 0x140fc54bd: and rax, r8
    rax = t14;

    // 0x140fc54c0: mov r9, r10
    r9 = v3392;

    // 0x140fc54cb: shr r8, 0x28
    r8 = t15;

    // 0x140fc54d3: add r9, r8
    r9 = v3430;

    // 0x140fc54e3: mov r8, rbx
    r8 = v2796;

    // 0x140fc5505: add r11, r10
    r11 = t16;

    // 0x140fc550f: imul rdi, r13
    rdi = v3382;

    // 0x140fc5513: add rdi, r14
    rdi = v3515;

    // 0x140fc5519: mov rcx, r9
    rcx = v3434;

    // 0x140fc5524: add r9, rax
    r9 = v3527;

    // 0x140fc5529: mov r10, r9
    r10 = v3548;

    // 0x140fc552c: mov r11, qword ptr [rbp - 0x20]
    r11 = v3088;

    // 0x140fc5533: add r10, r10
    r10 = v3568;

    // 0x140fc5536: lea rax, [r9 + r11]
    rax = v3566;

    // 0x140fc553a: mov rdx, rax
    rdx = v3583;

    // 0x140fc553d: sub rax, r10
    rax = v3583;

    // 0x140fc5543: mov rbx, r9
    rbx = v3548;

    // 0x140fc554c: mov rcx, r11
    rcx = v3566;

    // 0x140fc554f: shr rcx, 0x25
    rcx = t17;

    // 0x140fc5553: mov r10, r9
    r10 = v3548;

    // 0x140fc556a: and rdx, rcx
    rdx = t18;

    // 0x140fc556d: shr r11, 0x26
    r11 = t19;

    // 0x140fc5574: adc ebx, r11d
    rbx = t20;

    // 0x140fc5577: and rax, rcx
    rax = t21;

    // 0x140fc557d: sbb ebx, r9d
    rbx = t20;

    // 0x140fc5580: shl rbx, 0x26
    rbx = t22;

    // 0x140fc5584: or rbx, rax
    rbx = t23;

    // 0x140fc558e: sub rbx, rdi
    rbx = t24;

    // 0x140fc5591: imul rbx, r15
    rbx = v3731;

    // 0x140fc559f: mov r11, r14
    r11 = v3170;

    // 0x140fc55a2: xor r11, r10
    r11 = v3743;

    // 0x140fc55a9: mov rdx, r11
    rdx = v3754;

    // 0x140fc55b7: mov r9, r11
    r9 = v3754;

    // 0x140fc55c4: add rbx, rdi
    rbx = t25;

    // 0x140fc55d1: mov r15, r14
    r15 = v3170;

    // 0x140fc55d4: mov r8, r14
    r8 = v3170;

    // 0x140fc55d7: xor r15, rdi
    r15 = v3812;

    // 0x140fc55de: mov rdx, r15
    rdx = v3825;

    // 0x140fc55e5: mov r14, r15
    r14 = v3825;

    // 0x140fc560a: mov r10, r8
    r10 = v3816;

    // 0x140fc560d: xor r10, rdi
    r10 = v3880;

    // 0x140fc5614: mov rdx, r10
    rdx = v3891;

    // 0x140fc561b: mov r11, r10
    r11 = v3891;

    // 0x140fc5669: mov r15, r8
    r15 = v3816;

    // 0x140fc5670: xor r15, r11
    r15 = v3999;

    // 0x140fc5677: mov rdx, r15
    rdx = v4021;

    // 0x140fc567e: mov r13, r15
    r13 = v4021;

    // 0x140fc56cc: mov r11, r8
    r11 = v3816;

    // 0x140fc56cf: xor r11, r10
    r11 = v4130;

    // 0x140fc56d6: mov rdx, r11
    rdx = v4141;

    // 0x140fc56dd: mov rbx, r11
    rbx = v4141;

    // 0x140fc5717: mov r8, rax
    r8 = v4226;

    // 0x140fc5728: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3032;

    // 0x140fc572c: mov r10, rbx
    r10 = v4248;

    // 0x140fc572f: xor r10, rsi
    r10 = t26;

    // 0x140fc5732: imul r10, rsi
    r10 = t27;

    // 0x140fc5736: mov rdx, r10
    rdx = v4259;

    // 0x140fc5739: shr rdx, 0x3c
    rdx = t28;

    // 0x140fc573d: mov r14, qword ptr [rbp - 0x18]
    r14 = v2796;

    // 0x140fc5748: mov r9, r10
    r9 = v4259;

    // 0x140fc574d: shr r9, cl
    r9 = t29;

    // 0x140fc5750: mov ecx, edx
    rcx = t30;

    // 0x140fc5752: shr r9, cl
    r9 = t31;

    // 0x140fc5755: xor r9, r10
    r9 = t32;

    // 0x140fc5758: imul r9, rsi
    r9 = t33;

    // 0x140fc5766: mov r11, rbx
    r11 = v4248;

    // 0x140fc5769: xor r11, r10
    r11 = t34;

    // 0x140fc576c: imul r11, r10
    r11 = t35;

    // 0x140fc5770: mov rdx, r11
    rdx = v4334;

    // 0x140fc5773: shr rdx, 0x3c
    rdx = t36;

    // 0x140fc5777: mov rsi, r11
    rsi = v4334;

    // 0x140fc577c: shr rsi, cl
    rsi = t37;

    // 0x140fc577f: mov ecx, edx
    rcx = t38;

    // 0x140fc5781: shr rsi, cl
    rsi = t39;

    // 0x140fc5784: xor rsi, r11
    rsi = t40;

    // 0x140fc5787: imul rsi, r10
    rsi = t41;

    // 0x140fc578b: xor r9, rsi
    r9 = t42;

    // 0x140fc5798: xor r10, r9
    r10 = t43;

    // 0x140fc57a5: mov r11, rbx
    r11 = v4248;

    // 0x140fc57a8: mov r15, rbx
    r15 = v4248;

    // 0x140fc57ab: xor r11, r9
    r11 = t44;

    // 0x140fc57ae: imul r11, r9
    r11 = t45;

    // 0x140fc57b2: mov rdx, r11
    rdx = v4408;

    // 0x140fc57b5: shr rdx, 0x3c
    rdx = t46;

    // 0x140fc57b9: mov rbx, r11
    rbx = v4408;

    // 0x140fc57be: shr rbx, cl
    rbx = t47;

    // 0x140fc57c1: mov ecx, edx
    rcx = t48;

    // 0x140fc57c3: shr rbx, cl
    rbx = t49;

    // 0x140fc57c6: xor rbx, r11
    rbx = t50;

    // 0x140fc57c9: imul rbx, r9
    rbx = t51;

    // 0x140fc57cd: xor rbx, rsi
    rbx = t52;

    // 0x140fc57da: xor rcx, rbx
    rcx = t53;

    // 0x140fc57e4: mov r13, r14
    r13 = v4272;

    // 0x140fc57e7: mov r8, qword ptr [rbp - 0x28]
    r8 = v2815;

    // 0x140fc57ff: sub r9, rdi
    r9 = v4497;

    // 0x140fc5802: imul r9, rdx
    r9 = v4499;

    // 0x140fc5806: or rcx, r10
    rcx = t54;

    // 0x140fc5809: sete bl
    rbx = t55;

    // 0x140fc5816: mov r14, r15
    r14 = v4399;

    // 0x140fc5819: mov r11, r15
    r11 = v4399;

    // 0x140fc581c: xor r11, r10
    r11 = t56;

    // 0x140fc581f: imul r11, r10
    r11 = t57;

    // 0x140fc5823: mov rdx, r11
    rdx = v4533;

    // 0x140fc5826: shr rdx, 0x3c
    rdx = t58;

    // 0x140fc582a: mov r15, r11
    r15 = v4533;

    // 0x140fc582f: shr r15, cl
    r15 = t59;

    // 0x140fc5832: mov ecx, edx
    rcx = t60;

    // 0x140fc5834: shr r15, cl
    r15 = t61;

    // 0x140fc5837: xor r15, r11
    r15 = t62;

    // 0x140fc583a: imul r15, r10
    r15 = t63;

    // 0x140fc583e: and r8b, bl
    r8 = t64;

    // 0x140fc5841: xor r15, rsi
    r15 = t65;

    // 0x140fc5853: sete dl
    rdx = t66;

    // 0x140fc5856: mov r11, rdx
    r11 = v4609;

    // 0x140fc5859: movzx ebx, r8b
    rbx = t67;

    // 0x140fc5867: mov r10, r14
    r10 = v4522;

    // 0x140fc586a: xor r10, r8
    r10 = t68;

    // 0x140fc586d: imul r10, r8
    r10 = t69;

    // 0x140fc5871: mov rdx, r10
    rdx = v4628;

    // 0x140fc5874: shr rdx, 0x3c
    rdx = t70;

    // 0x140fc5878: mov r14, r10
    r14 = v4628;

    // 0x140fc587d: shr r14, cl
    r14 = t71;

    // 0x140fc5880: mov ecx, edx
    rcx = t72;

    // 0x140fc5882: shr r14, cl
    r14 = t73;

    // 0x140fc5885: and r11d, ebx
    r11 = t74;

    // 0x140fc588c: xor r14, r10
    r14 = t75;

    // 0x140fc588f: imul r14, r8
    r14 = t76;

    // 0x140fc5893: xor r14, rsi
    r14 = t77;

    // 0x140fc589d: add r9, rdi
    r9 = v4507;

    // 0x140fc58a0: mov rax, r14
    rax = v4692;

    // 0x140fc58a3: sub rax, r9
    rax = t78;

    // 0x140fc58b7: add rcx, rax
    rcx = t79;

    // 0x140fc58ba: imul rcx, r11
    rcx = t80;

    // 0x140fc58be: mov r10, rcx
    r10 = v4749;

    // 0x140fc58cb: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3075;

    // 0x140fc58cf: mov r8, rbx
    r8 = v4757;

    // 0x140fc58d2: xor r8, rdi
    r8 = t81;

    // 0x140fc58d5: imul r8, rdi
    r8 = t82;

    // 0x140fc58d9: mov rdx, r8
    rdx = v4768;

    // 0x140fc58dc: shr rdx, 0x3c
    rdx = t83;

    // 0x140fc58e7: mov rsi, r8
    rsi = v4768;

    // 0x140fc58ec: shr rsi, cl
    rsi = t84;

    // 0x140fc58ef: mov ecx, edx
    rcx = t85;

    // 0x140fc58f1: shr rsi, cl
    rsi = t86;

    // 0x140fc58f4: add r10, r9
    r10 = t87;

    // 0x140fc58f7: mov r14, r10
    r14 = v4819;

    // 0x140fc5904: mov r11, rbx
    r11 = v4757;

    // 0x140fc5907: xor r11, r10
    r11 = t88;

    // 0x140fc590a: imul r11, r10
    r11 = t89;

    // 0x140fc590e: mov rdx, r11
    rdx = v4840;

    // 0x140fc5911: shr rdx, 0x3c
    rdx = t90;

    // 0x140fc5915: mov r9, r11
    r9 = v4840;

    // 0x140fc591a: shr r9, cl
    r9 = t91;

    // 0x140fc591d: mov ecx, edx
    rcx = t92;

    // 0x140fc591f: shr r9, cl
    r9 = t93;

    // 0x140fc5922: xor rsi, r8
    rsi = t94;

    // 0x140fc5925: imul rsi, rdi
    rsi = t95;

    // 0x140fc5929: xor r9, r11
    r9 = t96;

    // 0x140fc592c: imul r9, r10
    r9 = t97;

    // 0x140fc5930: xor r9, rsi
    r9 = t98;

    // 0x140fc593d: mov r11, rbx
    r11 = v4757;

    // 0x140fc5940: mov r8, rbx
    r8 = v4757;

    // 0x140fc5943: xor r8, rdi
    r8 = t99;

    // 0x140fc5946: imul r8, rdi
    r8 = t100;

    // 0x140fc594a: mov rdx, r8
    rdx = v4916;

    // 0x140fc594d: shr rdx, 0x3c
    rdx = t101;

    // 0x140fc5951: mov r10, r8
    r10 = v4916;

    // 0x140fc5956: shr r10, cl
    r10 = t102;

    // 0x140fc5959: mov ecx, edx
    rcx = t103;

    // 0x140fc595b: shr r10, cl
    r10 = t104;

    // 0x140fc5968: xor rcx, r9
    rcx = t105;

    // 0x140fc596b: xor r10, r8
    r10 = t106;

    // 0x140fc596e: imul r10, rdi
    r10 = t107;

    // 0x140fc5972: xor r10, rsi
    r10 = t108;

    // 0x140fc597f: xor rdi, r10
    rdi = t109;

    // 0x140fc5985: mov rbx, r13
    rbx = v4475;

    // 0x140fc5988: mov r8, qword ptr [rbp - 0x10]
    r8 = v2877;

    // 0x140fc5999: sub r13, r14
    r13 = t110;

    // 0x140fc599c: mov r15, r14
    r15 = v4827;

    // 0x140fc59a9: imul r13, rdx
    r13 = v5001;

    // 0x140fc59ad: or rdi, rcx
    rdi = t111;

    // 0x140fc59b7: sete dil
    rdi = t112;

    // 0x140fc59bb: and dil, r8b
    rdi = t113;

    // 0x140fc59c8: mov r9, r11
    r9 = v4905;

    // 0x140fc59cb: xor r9, r8
    r9 = t114;

    // 0x140fc59ce: imul r9, r8
    r9 = t115;

    // 0x140fc59d2: mov rdx, r9
    rdx = v5066;

    // 0x140fc59d5: shr rdx, 0x3c
    rdx = t116;

    // 0x140fc59d9: mov r10, r9
    r10 = v5066;

    // 0x140fc59de: shr r10, cl
    r10 = t117;

    // 0x140fc59e1: mov ecx, edx
    rcx = t118;

    // 0x140fc59e3: shr r10, cl
    r10 = t119;

    // 0x140fc59e6: xor r10, r9
    r10 = t120;

    // 0x140fc59e9: imul r10, r8
    r10 = t121;

    // 0x140fc59ed: xor r10, rsi
    r10 = t122;

    // 0x140fc59fa: xor rcx, r10
    rcx = t123;

    // 0x140fc5a09: sete dl
    rdx = t124;

    // 0x140fc5a0c: movzx ecx, dil
    rcx = t125;

    // 0x140fc5a10: and edx, ecx
    rdx = t126;

    // 0x140fc5a12: mov r14, rdx
    r14 = v5147;

    // 0x140fc5a23: mov r8, r11
    r8 = v4905;

    // 0x140fc5a26: xor r8, rdi
    r8 = t127;

    // 0x140fc5a29: imul r8, rdi
    r8 = t128;

    // 0x140fc5a2d: mov rdx, r8
    rdx = v5178;

    // 0x140fc5a30: shr rdx, 0x3c
    rdx = t129;

    // 0x140fc5a34: mov r9, r8
    r9 = v5178;

    // 0x140fc5a39: shr r9, cl
    r9 = t130;

    // 0x140fc5a3c: mov ecx, edx
    rcx = t131;

    // 0x140fc5a3e: shr r9, cl
    r9 = t132;

    // 0x140fc5a41: xor r9, r8
    r9 = t133;

    // 0x140fc5a44: imul r9, rdi
    r9 = t134;

    // 0x140fc5a48: xor r9, rsi
    r9 = t135;

    // 0x140fc5a4b: sub r9, r15
    r9 = t136;

    // 0x140fc5a4e: mov rsi, r15
    rsi = v5009;

    // 0x140fc5a58: sub r9, r13
    r9 = t137;

    // 0x140fc5a65: add r12, r9
    r12 = t138;

    // 0x140fc5a72: mov r15, qword ptr [rbp - 0x30]
    r15 = v3062;

    // 0x140fc5a76: mov r9, r15
    r9 = v5271;

    // 0x140fc5a80: mov rdx, r9
    rdx = v5282;

    // 0x140fc5a8d: mov rdi, r9
    rdi = v5282;

    // 0x140fc5aa7: mov r11, r15
    r11 = v5271;

    // 0x140fc5ab1: mov rdx, r11
    rdx = v5350;

    // 0x140fc5ab8: mov r9, r11
    r9 = v5350;

    // 0x140fc5add: mov r10, r15
    r10 = v5271;

    // 0x140fc5ae7: mov rdx, r10
    rdx = v5416;

    // 0x140fc5aee: mov r11, r10
    r11 = v5416;

    // 0x140fc5b1f: imul r12, r14
    r12 = t139;

    // 0x140fc5b26: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3001;

    // 0x140fc5b2d: lea r8, [r12 + r13]
    r8 = t140;

    // 0x140fc5b31: add r8, rsi
    r8 = t141;

    // 0x140fc5b3e: sub r10, r8
    r10 = t142;

    // 0x140fc5b4c: imul r10, rsi
    r10 = v5512;

    // 0x140fc5b61: mov r9, r15
    r9 = v5271;

    // 0x140fc5b6b: mov rsi, r9
    rsi = v5557;

    // 0x140fc5b72: mov rdx, r9
    rdx = v5557;

    // 0x140fc5ba7: mov rbx, rdx
    rbx = v5631;

    // 0x140fc5bbf: mov rdx, r15
    rdx = v5660;

    // 0x140fc5bc6: mov r11, r15
    r11 = v5660;

    // 0x140fc5bdd: sub r11, qword ptr [rbp - 0x90]
    r11 = t143;

    // 0x140fc5be4: sub r11, r13
    r11 = t144;

    // 0x140fc5be7: sub r11, r12
    r11 = t145;

    // 0x140fc5bea: sub r11, r10
    r11 = t146;

    // 0x140fc5bf7: add rcx, r11
    rcx = t147;

    // 0x140fc5bfa: add r8, qword ptr [rbp - 0x40]
    r8 = t148;

    // 0x140fc5bfe: add r8, r10
    r8 = t149;

    // 0x140fc5c0b: add rax, r8
    rax = t150;

    // 0x140fc5c12: add rax, rcx
    rax = v5771;

    // 0x140fc5c39: add rsi, rcx
    rsi = v5804;

    // 0x140fc5c46: imul rdx, qword ptr [rbp - 0x20]
    rdx = t151;

    // 0x140fc5c4b: mov ecx, edx
    rcx = t152;

    // 0x140fc5c4d: and ecx, 0x252daec1
    rcx = t153;

    // 0x140fc5c53: add rcx, rcx
    rcx = t154;

    // 0x140fc5c60: lea r11, [rdx + rbx]
    r11 = t155;

    // 0x140fc5c64: mov r14, r11
    r14 = v5860;

    // 0x140fc5c67: sub r11, rcx
    r11 = t156;

    // 0x140fc5c6a: mov r13, qword ptr [rbp - 0x28]
    r13 = v4663;

    // 0x140fc5c6e: mov r8, r13
    r8 = v5872;

    // 0x140fc5c71: mov rax, qword ptr [rbp - 0xb8]
    rax = v4479;

    // 0x140fc5c78: or r8, rax
    r8 = t157;

    // 0x140fc5c8c: mov r9, qword ptr [rbp - 0x68]
    r9 = v3032;

    // 0x140fc5c90: add r9, rdi
    r9 = t158;

    // 0x140fc5c93: imul r8, r9
    r8 = t159;

    // 0x140fc5ca1: and r14, r12
    r14 = t160;

    // 0x140fc5ca4: mov r10, rdx
    r10 = v5835;

    // 0x140fc5ca7: shr r10, 0x21
    r10 = t161;

    // 0x140fc5cab: mov r15, rdx
    r15 = v5835;

    // 0x140fc5cae: shr r15, 0x20
    r15 = t162;

    // 0x140fc5cb2: and r15d, 0x6e58d257
    r15 = t163;

    // 0x140fc5cbc: adc r10d, 0
    r10 = t164;

    // 0x140fc5cc0: and r11, r12
    r11 = t165;

    // 0x140fc5cc6: sbb r10d, r15d
    r10 = t166;

    // 0x140fc5cc9: add r10d, 0x772c692b
    r10 = t167;

    // 0x140fc5cd0: shl r10, 0x21
    r10 = t168;

    // 0x140fc5cd4: add r10, r11
    r10 = t169;

    // 0x140fc5cd7: add r10, rdi
    r10 = t170;

    // 0x140fc5cda: add rdi, qword ptr [rbp - 0x70]
    rdi = t171;

    // 0x140fc5cde: sub r10, r8
    r10 = t172;

    // 0x140fc5ce1: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5011;

    // 0x140fc5ce8: imul r10, r15
    r10 = v6036;

    // 0x140fc5cec: sub rdi, r8
    rdi = t173;

    // 0x140fc5cef: add r8, r10
    r8 = t174;

    // 0x140fc5cf2: sub rdi, r10
    rdi = t175;

    // 0x140fc5cf5: sub r9, r8
    r9 = t176;

    // 0x140fc5cf8: add rsi, r8
    rsi = t177;

    // 0x140fc5cfb: mov r8, r9
    r8 = v6074;

    // 0x140fc5cfe: mov r12, qword ptr [rbp - 0x60]
    r12 = v5147;

    // 0x140fc5d02: imul r8, r12
    r8 = t178;

    // 0x140fc5d06: sub rdi, r8
    rdi = t179;

    // 0x140fc5d09: sub r9, r8
    r9 = t180;

    // 0x140fc5d0c: add rsi, r8
    rsi = t181;

    // 0x140fc5d0f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5520;

    // 0x140fc5d16: imul rdi, rcx
    rdi = v6098;

    // 0x140fc5d1a: sub r9, rdi
    r9 = t182;

    // 0x140fc5d1d: add rsi, rdi
    rsi = t183;

    // 0x140fc5d2a: add rdi, rsi
    rdi = t184;

    // 0x140fc5d32: add rdi, r9
    rdi = v6146;

    // 0x140fc5d35: mov r9, qword ptr [rbp - 0x18]
    r9 = v2796;

    // 0x140fc5d42: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3049;

    // 0x140fc5d49: mov r8, r14
    r8 = v6185;

    // 0x140fc5d4c: and r14, 0xffffffffffffff00
    r14 = t185;

    // 0x140fc5d53: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3142;

    // 0x140fc5d5a: sub r14, r11
    r14 = t186;

    // 0x140fc5d60: add r14, rsi
    r14 = t187;

    // 0x140fc5d63: sub r8, r11
    r8 = t188;

    // 0x140fc5d66: mov rsi, r13
    rsi = v5872;

    // 0x140fc5d69: or rsi, r12
    rsi = t189;

    // 0x140fc5d6c: or rax, r15
    rax = v5876;

    // 0x140fc5d6f: mov r12, r15
    r12 = v6044;

    // 0x140fc5d72: mov r10, rsi
    r10 = v6226;

    // 0x140fc5d75: or r10, rax
    r10 = t190;

    // 0x140fc5d78: mov r13, rax
    r13 = v6233;

    // 0x140fc5d7b: imul r10, r8
    r10 = t191;

    // 0x140fc5d7f: add r11, r10
    r11 = t192;

    // 0x140fc5d82: sub r14, r10
    r14 = t193;

    // 0x140fc5d85: sub r8, r10
    r8 = t194;

    // 0x140fc5d88: imul r14, rcx
    r14 = v6265;

    // 0x140fc5d8c: add r11, r14
    r11 = t195;

    // 0x140fc5d8f: sub r8, r14
    r8 = t196;

    // 0x140fc5d92: mov r14, qword ptr [rbp - 0x10]
    r14 = v5631;

    // 0x140fc5d9a: add r8, r11
    r8 = v6285;

    // 0x140fc5da0: mov r15, r9
    r15 = v6166;

    // 0x140fc5da5: mov r10, r14
    r10 = v6301;

    // 0x140fc5da8: mov r9, r14
    r9 = v6301;

    // 0x140fc5dab: or r10, rcx
    r10 = v6122;

    // 0x140fc5dae: mov r11b, byte ptr [rbp - 1]
    r11 = t197;

    // 0x140fc5db5: mov rax, qword ptr [rbp - 0xa8]
    rax = v5120;

    // 0x140fc5dbc: or rax, qword ptr [rbp - 0xb0]
    rax = t198;

    // 0x140fc5dc3: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2673;

    // 0x140fc5dca: mov rax, qword ptr [rbp - 0x30]
    rax = v5783;

    // 0x140fc5dd9: setne dil
    rdi = t199;

    // 0x140fc5ddd: or dil, r11b
    rdi = t199;

    // 0x140fc5de0: and dil, bl
    rdi = t200;

    // 0x140fc5de3: movzx edi, dil
    rdi = t201;

    // 0x140fc5de7: or rdi, r10
    rdi = t202;

    // 0x140fc5df4: imul r8, qword ptr [rbp - 0x20]
    r8 = t203;

    // 0x140fc5df9: imul r8, rdi
    r8 = t204;

    // 0x140fc5dfd: add r8, rdx
    r8 = t205;

    // 0x140fc5e11: imul rdx, rdi
    rdx = t206;

    // 0x140fc5e1f: add rdx, rdi
    rdx = t207;

    // 0x140fc5e22: inc rdx
    rdx = t208;

    // 0x140fc5e25: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t209;

    // 0x140fc5e41: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3116;

    // 0x140fc5e48: sub r8, rdx
    r8 = t210;

    // 0x140fc5e55: add rdi, r8
    rdi = t211;

    // 0x140fc5e5b: mov rbx, rcx
    rbx = v6122;

    // 0x140fc5e5e: or r13, rsi
    r13 = t212;

    // 0x140fc5e65: or r13, r9
    r13 = v6519;

    // 0x140fc5e68: imul r13, rdi
    r13 = t213;

    // 0x140fc5e79: add rsi, r13
    rsi = t214;

    // 0x140fc5e83: mov rsi, r14
    rsi = v6350;

    // 0x140fc5e93: mov rax, qword ptr [rbp - 0x58]
    rax = v3935;

    // 0x140fc5eaf: mov r10, qword ptr [rbp - 0x38]
    r10 = v5878;

    // 0x140fc5eb3: imul rax, r10
    rax = t215;

    // 0x140fc5ed4: add r13, rdx
    r13 = v6655;

    // 0x140fc5ed7: imul r13, r10
    r13 = t216;

    // 0x140fc5edb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3496;

    // 0x140fc5ee2: imul r10, rcx
    r10 = t217;

    // 0x140fc5ee6: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3816;

    // 0x140fc5eea: add rdi, qword ptr [rbp - 0x88]
    rdi = v3477;

    // 0x140fc5ef1: sub rdi, r10
    rdi = t218;

    // 0x140fc5ef4: imul rdi, r12
    rdi = v6685;

    // 0x140fc5efc: add rdi, r10
    rdi = t219;

    // 0x140fc5f03: sub rcx, rdi
    rcx = t220;

    // 0x140fc5f06: mov r11, rcx
    r11 = v6727;

    // 0x140fc5f09: mov r14, qword ptr [rbp - 0x60]
    r14 = v5147;

    // 0x140fc5f0d: imul r11, r14
    r11 = t221;

    // 0x140fc5f11: sub rdx, r13
    rdx = t222;

    // 0x140fc5f1e: add rdi, rdx
    rdi = t223;

    // 0x140fc5f21: imul rdi, r12
    rdi = v6753;

    // 0x140fc5f25: sub rdx, rdi
    rdx = t224;

    // 0x140fc5f32: add r8, rdx
    r8 = t225;

    // 0x140fc5f35: imul r8, r14
    r8 = t226;

    // 0x140fc5f39: or r14, r12
    r14 = t227;

    // 0x140fc5f3c: mov rax, qword ptr [rbp - 0x80]
    rax = v3129;

    // 0x140fc5f60: add r15, rax
    r15 = v6794;

    // 0x140fc5f63: mov r14, r12
    r14 = v6808;

    // 0x140fc5f66: sub r14, rax
    r14 = v6820;

    // 0x140fc5f69: add r14, qword ptr [rbp - 0x100]
    r14 = v3713;

    // 0x140fc5f70: imul r14, rbx
    r14 = v6830;

    // 0x140fc5f74: add r15, r14
    r15 = v6838;

    // 0x140fc5f77: sub r12, r14
    r12 = t228;

    // 0x140fc5f7a: mov r9, qword ptr [rbp - 0x10]
    r9 = v5631;

    // 0x140fc5f82: add r12, r15
    r12 = v6842;

    // 0x140fc5f8c: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4209;

    // 0x140fc5f9a: mov rax, qword ptr [rbp - 0x78]
    rax = t229;

    // 0x140fc5f9e: or rax, r14
    rax = t230;

    // 0x140fc5fa1: or rax, r9
    rax = v6894;

    // 0x140fc5fae: imul r14, rax
    r14 = t231;

    // 0x140fc5fbc: add r15, r14
    r15 = t232;

    // 0x140fc5fbf: mov r14, qword ptr [rbp - 0x120]
    r14 = v3155;

    // 0x140fc5fc6: imul r15, r14
    r15 = t233;

    // 0x140fc5fd1: mov r15, qword ptr [rbp - 0x88]
    r15 = v3477;

    // 0x140fc5fd8: add r15, r14
    r15 = t234;

    // 0x140fc5fdb: sub r15, r10
    r15 = t235;

    // 0x140fc5fde: sub r15, qword ptr [rbp - 0x50]
    r15 = t236;

    // 0x140fc5fe2: mov rax, qword ptr [rbp - 0x110]
    rax = v3444;

    // 0x140fc5fe9: add rax, qword ptr [rbp - 0x18]
    rax = t237;

    // 0x140fc5fed: sub r15, r11
    r15 = t238;

    // 0x140fc5ff0: sub rcx, r11
    rcx = t239;

    // 0x140fc5ff3: add rax, r11
    rax = t240;

    // 0x140fc5ff6: mov r14, rbx
    r14 = v6517;

    // 0x140fc5ff9: imul r15, rbx
    r15 = v6977;

    // 0x140fc5ffd: sub rcx, r15
    rcx = t241;

    // 0x140fc6000: add rax, r15
    rax = t242;

    // 0x140fc600d: add r10, rax
    r10 = t243;

    // 0x140fc6014: add r10, rcx
    r10 = v7025;

    // 0x140fc6017: mov r12, rsi
    r12 = v6582;

    // 0x140fc602f: add r10, qword ptr [rbp - 0x20]
    r10 = t244;

    // 0x140fc6044: add rsi, qword ptr [rbp - 0xc8]
    rsi = t245;

    // 0x140fc604b: imul rsi, qword ptr [rbp - 0x28]
    rsi = t246;

    // 0x140fc6050: mov r11, qword ptr [rbp - 0x118]
    r11 = v3103;

    // 0x140fc6057: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3011;

    // 0x140fc606b: add r10, rsi
    r10 = t247;

    // 0x140fc6085: sub rdx, r8
    rdx = t248;

    // 0x140fc6092: add r10, rdx
    r10 = t249;

    // 0x140fc6095: imul r10, r14
    r10 = v7158;

    // 0x140fc6099: sub rdx, r10
    rdx = t250;

    // 0x140fc60a0: add rsi, r11
    rsi = v7101;

    // 0x140fc60a3: add rsi, r13
    rsi = t251;

    // 0x140fc60a6: add rsi, rdi
    rsi = t252;

    // 0x140fc60a9: add rsi, r8
    rsi = t253;

    // 0x140fc60ac: add rsi, r10
    rsi = t254;

    // 0x140fc60af: add rsi, rdx
    rsi = v7214;

    // 0x140fc60bc: add rcx, rsi
    rcx = t255;

    // 0x140fc60bf: add rcx, qword ptr [rbp - 0x30]
    rcx = t256;

    // 0x140fc60ca: pop rbp
    rbp = v2057;

    // 0x1403e402a: mov rsp, r12
    rsp = v7045;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6158;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6307;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6424;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6563;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6864;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6926;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7037;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e403a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t257;
    *(uint8_t*)0x7fff001fee4e = t258;
    *(uint8_t*)0x7fff001fee4d = t259;
    *(uint8_t*)0x7fff001fee4c = t260;
    *(uint8_t*)0x7fff001fee4b = t261;
    *(uint8_t*)0x7fff001fee4a = t262;
    *(uint8_t*)0x7fff001fee49 = t263;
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
    *(uint8_t*)0x7fff001fee77 = t264;
    *(uint8_t*)0x7fff001fee76 = t265;
    *(uint8_t*)0x7fff001fee75 = t266;
    *(uint8_t*)0x7fff001fee74 = t267;
    *(uint8_t*)0x7fff001fee73 = t268;
    *(uint8_t*)0x7fff001fee72 = t269;
    *(uint8_t*)0x7fff001fee71 = t270;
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
    *(uint8_t*)0x7fff001fee97 = t271;
    *(uint8_t*)0x7fff001fee96 = t272;
    *(uint8_t*)0x7fff001fee95 = t273;
    *(uint8_t*)0x7fff001fee94 = t274;
    *(uint8_t*)0x7fff001fee93 = t275;
    *(uint8_t*)0x7fff001fee92 = t276;
    *(uint8_t*)0x7fff001fee91 = t277;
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
    *(uint8_t*)0x7fff001feecf = t278;
    *(uint8_t*)0x7fff001feece = t279;
    *(uint8_t*)0x7fff001feecd = t280;
    *(uint8_t*)0x7fff001feecc = t281;
    *(uint8_t*)0x7fff001feecb = t282;
    *(uint8_t*)0x7fff001feeca = t283;
    *(uint8_t*)0x7fff001feec9 = t284;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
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
    *(uint8_t*)0x7fff001fef2f = t292;
    *(uint8_t*)0x7fff001fef2e = t293;
    *(uint8_t*)0x7fff001fef2d = t294;
    *(uint8_t*)0x7fff001fef2c = t295;
    *(uint8_t*)0x7fff001fef2b = t296;
    *(uint8_t*)0x7fff001fef2a = t297;
    *(uint8_t*)0x7fff001fef29 = t298;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t299;
    *(uint8_t*)0x7fff001fef3e = t300;
    *(uint8_t*)0x7fff001fef3d = t301;
    *(uint8_t*)0x7fff001fef3c = t302;
    *(uint8_t*)0x7fff001fef3b = t303;
    *(uint8_t*)0x7fff001fef3a = t304;
    *(uint8_t*)0x7fff001fef39 = t305;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t306;
    *(uint8_t*)0x7fff001fef46 = t307;
    *(uint8_t*)0x7fff001fef45 = t308;
    *(uint8_t*)0x7fff001fef44 = t309;
    *(uint8_t*)0x7fff001fef43 = t310;
    *(uint8_t*)0x7fff001fef42 = t311;
    *(uint8_t*)0x7fff001fef41 = t312;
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
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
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
    *(uint8_t*)0x7fff001fef97 = t320;
    *(uint8_t*)0x7fff001fef96 = t321;
    *(uint8_t*)0x7fff001fef95 = t322;
    *(uint8_t*)0x7fff001fef94 = t323;
    *(uint8_t*)0x7fff001fef93 = t324;
    *(uint8_t*)0x7fff001fef92 = t325;
    *(uint8_t*)0x7fff001fef91 = t326;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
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
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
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

    // 0x1403ac2bb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425d15ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425d15bc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fc5283: push rbp
    *(uint8_t*)0x7fff001fee37 = t313;
    *(uint8_t*)0x7fff001fee36 = t314;
    *(uint8_t*)0x7fff001fee35 = t315;
    *(uint8_t*)0x7fff001fee34 = t316;
    *(uint8_t*)0x7fff001fee33 = t317;
    *(uint8_t*)0x7fff001fee32 = t318;
    *(uint8_t*)0x7fff001fee31 = t319;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fc52b3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xcbdd6a9e08c8485e;

    // 0x140fc52ca: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2815;

    // 0x140fc52dc: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x5aa50aa16db93c3d;

    // 0x140fc52df: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140fc52ef: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x5aa50aa16db93c3e;

    // 0x140fc52f8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x140fc531a: cmp r9, r10
    *(bytes<0>*)<sym> = t341;

    // 0x140fc531d: adc r11d, 0
    *(bytes<0>*)<sym> = t342;

    // 0x140fc5344: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x21704f2af3464c32;

    // 0x140fc5354: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x56;
    *(uint8_t*)0x7fff001fedf6 = 0xe2;
    *(uint8_t*)0x7fff001fedf5 = 0xd6;
    *(uint8_t*)0x7fff001fedf4 = 0x68;
    *(uint8_t*)0x7fff001fedf3 = 0x6b;
    *(uint8_t*)0x7fff001fedf2 = 0xd2;
    *(uint8_t*)0x7fff001fedf1 = 0x22;
    *(uint64_t*)0x7fff001fedf0 = v3011;

    // 0x140fc5360: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t343;
    *(uint8_t*)0x7fff001fedce = t344;
    *(uint8_t*)0x7fff001fedcd = t345;
    *(uint8_t*)0x7fff001fedcc = t346;
    *(uint8_t*)0x7fff001fedcb = t347;
    *(uint8_t*)0x7fff001fedca = t348;
    *(uint8_t*)0x7fff001fedc9 = t349;
    *(uint64_t*)0x7fff001fedc8 = v3032;

    // 0x140fc536d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t350;
    *(uint8_t*)0x7fff001fed4e = t351;
    *(uint8_t*)0x7fff001fed4d = t352;
    *(uint8_t*)0x7fff001fed4c = t353;
    *(uint8_t*)0x7fff001fed4b = t354;
    *(uint8_t*)0x7fff001fed4a = t355;
    *(uint8_t*)0x7fff001fed49 = t356;
    *(uint64_t*)0x7fff001fed48 = v3049;

    // 0x140fc5379: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3062;

    // 0x140fc5382: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t357;
    *(uint8_t*)0x7fff001fedc6 = t358;
    *(uint8_t*)0x7fff001fedc5 = t359;
    *(uint8_t*)0x7fff001fedc4 = t360;
    *(uint8_t*)0x7fff001fedc3 = t361;
    *(uint8_t*)0x7fff001fedc2 = t362;
    *(uint8_t*)0x7fff001fedc1 = t363;
    *(uint64_t*)0x7fff001fedc0 = v3075;

    // 0x140fc538e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t364;
    *(uint8_t*)0x7fff001fee16 = t365;
    *(uint8_t*)0x7fff001fee15 = t366;
    *(uint8_t*)0x7fff001fee14 = t367;
    *(uint8_t*)0x7fff001fee13 = t368;
    *(uint8_t*)0x7fff001fee12 = t369;
    *(uint8_t*)0x7fff001fee11 = t370;
    *(uint64_t*)0x7fff001fee10 = v3088;

    // 0x140fc53a2: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3103;

    // 0x140fc53b1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t371;
    *(uint8_t*)0x7fff001fed3e = t372;
    *(uint8_t*)0x7fff001fed3d = t373;
    *(uint8_t*)0x7fff001fed3c = t374;
    *(uint8_t*)0x7fff001fed3b = t375;
    *(uint8_t*)0x7fff001fed3a = t376;
    *(uint8_t*)0x7fff001fed39 = t377;
    *(uint64_t*)0x7fff001fed38 = v3116;

    // 0x140fc53c0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3129;

    // 0x140fc53cc: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t378;
    *(uint8_t*)0x7fff001fed5e = t379;
    *(uint8_t*)0x7fff001fed5d = t380;
    *(uint8_t*)0x7fff001fed5c = t381;
    *(uint8_t*)0x7fff001fed5b = t382;
    *(uint8_t*)0x7fff001fed5a = t383;
    *(uint8_t*)0x7fff001fed59 = t384;
    *(uint64_t*)0x7fff001fed58 = v3142;

    // 0x140fc53db: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t385;
    *(uint8_t*)0x7fff001fed16 = t386;
    *(uint8_t*)0x7fff001fed15 = t387;
    *(uint8_t*)0x7fff001fed14 = t388;
    *(uint8_t*)0x7fff001fed13 = t389;
    *(uint8_t*)0x7fff001fed12 = t390;
    *(uint8_t*)0x7fff001fed11 = t391;
    *(uint64_t*)0x7fff001fed10 = v3155;

    // 0x140fc543c: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3101;

    // 0x140fc547e: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3001;

    // 0x140fc54e6: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x140fc54ea: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x97;
    *(uint8_t*)0x7fff001fed26 = 0x62;
    *(uint8_t*)0x7fff001fed25 = 0xe8;
    *(uint8_t*)0x7fff001fed24 = 0x25;
    *(uint8_t*)0x7fff001fed23 = 0x61;
    *(uint8_t*)0x7fff001fed22 = 0x33;
    *(uint8_t*)0x7fff001fed21 = 0xc2;
    *(uint64_t*)0x7fff001fed20 = v3444;

    // 0x140fc54fe: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xe0;
    *(uint8_t*)0x7fff001fedae = 0xa8;
    *(uint8_t*)0x7fff001fedad = 0xb3;
    *(uint8_t*)0x7fff001fedac = 0x46;
    *(uint8_t*)0x7fff001fedab = 0x20;
    *(uint8_t*)0x7fff001fedaa = 0x21;
    *(uint8_t*)0x7fff001feda9 = 0xea;
    *(uint64_t*)0x7fff001feda8 = v3477;

    // 0x140fc5508: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t392;
    *(uint8_t*)0x7fff001fed2e = t393;
    *(uint8_t*)0x7fff001fed2d = t394;
    *(uint8_t*)0x7fff001fed2c = t395;
    *(uint8_t*)0x7fff001fed2b = t396;
    *(uint8_t*)0x7fff001fed2a = t397;
    *(uint8_t*)0x7fff001fed29 = t398;
    *(uint64_t*)0x7fff001fed28 = v3496;

    // 0x140fc5571: cmp rdx, r10
    *(bytes<0>*)<sym> = v3652;

    // 0x140fc5574: adc ebx, r11d
    *(bytes<0>*)<sym> = t399;

    // 0x140fc557a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc5587: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t400;
    *(uint8_t*)0x7fff001fed36 = t401;
    *(uint8_t*)0x7fff001fed35 = t402;
    *(uint8_t*)0x7fff001fed34 = t403;
    *(uint8_t*)0x7fff001fed33 = t404;
    *(uint8_t*)0x7fff001fed32 = t405;
    *(uint8_t*)0x7fff001fed31 = t406;
    *(uint64_t*)0x7fff001fed30 = v3713;

    // 0x140fc5632: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3935;

    // 0x140fc5658: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3986;

    // 0x140fc566c: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3816;

    // 0x140fc5695: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = t407;
    *(uint8_t*)0x7fff001ff00e = t408;
    *(uint8_t*)0x7fff001ff00d = t409;
    *(uint8_t*)0x7fff001ff00c = t410;
    *(uint8_t*)0x7fff001ff00b = t411;
    *(uint8_t*)0x7fff001ff00a = t412;
    *(uint8_t*)0x7fff001ff009 = t413;
    *(uint64_t*)0x7fff001ff008 = v3804;

    // 0x140fc56b5: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4101;

    // 0x140fc5700: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2cbd0699fb917fdd;

    // 0x140fc5706: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4209;

    // 0x140fc571a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4226;

    // 0x140fc5750: mov ecx, edx
    *(bytes<0>*)<sym> = t414;

    // 0x140fc577f: mov ecx, edx
    *(bytes<0>*)<sym> = t415;

    // 0x140fc57c1: mov ecx, edx
    *(bytes<0>*)<sym> = t416;

    // 0x140fc57ee: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4479;

    // 0x140fc5832: mov ecx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x140fc5850: cmp r15, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x140fc5859: movzx ebx, r8b
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x140fc5880: mov ecx, edx
    *(bytes<0>*)<sym> = t421;

    // 0x140fc5885: and r11d, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x140fc5888: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t423;
    *(uint8_t*)0x7fff001fee0e = t424;
    *(uint8_t*)0x7fff001fee0d = t425;
    *(uint8_t*)0x7fff001fee0c = t426;
    *(uint8_t*)0x7fff001fee0b = t427;
    *(uint8_t*)0x7fff001fee0a = t428;
    *(uint8_t*)0x7fff001fee09 = t429;
    *(uint64_t*)0x7fff001fee08 = v4663;

    // 0x140fc5896: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t430;
    *(uint8_t*)0x7fff001fed6e = t431;
    *(uint8_t*)0x7fff001fed6d = t432;
    *(uint8_t*)0x7fff001fed6c = t433;
    *(uint8_t*)0x7fff001fed6b = t434;
    *(uint8_t*)0x7fff001fed6a = t435;
    *(uint8_t*)0x7fff001fed69 = t436;
    *(uint64_t*)0x7fff001fed68 = v4692;

    // 0x140fc58a6: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x140fc58ef: mov ecx, edx
    *(bytes<0>*)<sym> = t437;

    // 0x140fc591d: mov ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x140fc5959: mov ecx, edx
    *(bytes<0>*)<sym> = t439;

    // 0x140fc59a2: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5011;

    // 0x140fc59b0: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t440;
    *(uint8_t*)0x7fff001fed86 = t441;
    *(uint8_t*)0x7fff001fed85 = t442;
    *(uint8_t*)0x7fff001fed84 = t443;
    *(uint8_t*)0x7fff001fed83 = t444;
    *(uint8_t*)0x7fff001fed82 = t445;
    *(uint8_t*)0x7fff001fed81 = t446;
    *(uint64_t*)0x7fff001fed80 = v5028;

    // 0x140fc59e1: mov ecx, edx
    *(bytes<0>*)<sym> = t447;

    // 0x140fc59fd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t448;
    *(uint8_t*)0x7fff001fed8e = t449;
    *(uint8_t*)0x7fff001fed8d = t450;
    *(uint8_t*)0x7fff001fed8c = t451;
    *(uint8_t*)0x7fff001fed8b = t452;
    *(uint8_t*)0x7fff001fed8a = t453;
    *(uint8_t*)0x7fff001fed89 = t454;
    *(uint64_t*)0x7fff001fed88 = v5120;

    // 0x140fc5a0c: movzx ecx, dil
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x140fc5a10: and edx, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x140fc5a15: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t458;
    *(uint8_t*)0x7fff001fedd6 = t459;
    *(uint8_t*)0x7fff001fedd5 = t460;
    *(uint8_t*)0x7fff001fedd4 = t461;
    *(uint8_t*)0x7fff001fedd3 = t462;
    *(uint8_t*)0x7fff001fedd2 = t463;
    *(uint8_t*)0x7fff001fedd1 = t464;
    *(uint64_t*)0x7fff001fedd0 = v5147;

    // 0x140fc5a3c: mov ecx, edx
    *(bytes<0>*)<sym> = t465;

    // 0x140fc5a51: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t466;
    *(uint8_t*)0x7fff001feda6 = t467;
    *(uint8_t*)0x7fff001feda5 = t468;
    *(uint8_t*)0x7fff001feda4 = t469;
    *(uint8_t*)0x7fff001feda3 = t470;
    *(uint8_t*)0x7fff001feda2 = t471;
    *(uint8_t*)0x7fff001feda1 = t472;
    *(uint64_t*)0x7fff001feda0 = v5009;

    // 0x140fc5b45: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5520;

    // 0x140fc5b96: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xdbe9468f2fbdd923;

    // 0x140fc5baa: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5631;

    // 0x140fc5c15: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t473;
    *(uint8_t*)0x7fff001fee06 = t474;
    *(uint8_t*)0x7fff001fee05 = t475;
    *(uint8_t*)0x7fff001fee04 = t476;
    *(uint8_t*)0x7fff001fee03 = t477;
    *(uint8_t*)0x7fff001fee02 = t478;
    *(uint8_t*)0x7fff001fee01 = t479;
    *(uint64_t*)0x7fff001fee00 = v5783;

    // 0x140fc5c4b: mov ecx, edx
    *(bytes<0>*)<sym> = t480;

    // 0x140fc5c4d: and ecx, 0x252daec1
    *(bytes<0>*)<sym> = t481;

    // 0x140fc5c7b: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t482;
    *(uint8_t*)0x7fff001fedfe = t483;
    *(uint8_t*)0x7fff001fedfd = t484;
    *(uint8_t*)0x7fff001fedfc = t485;
    *(uint8_t*)0x7fff001fedfb = t486;
    *(uint8_t*)0x7fff001fedfa = t487;
    *(uint8_t*)0x7fff001fedf9 = t488;
    *(uint64_t*)0x7fff001fedf8 = v5878;

    // 0x140fc5cb2: and r15d, 0x6e58d257
    *(bytes<0>*)<sym> = t489;

    // 0x140fc5cb9: cmp r14, rbx
    *(bytes<0>*)<sym> = t490;

    // 0x140fc5cbc: adc r10d, 0
    *(bytes<0>*)<sym> = t491;

    // 0x140fc5cc3: cmp r14, r11
    *(bytes<0>*)<sym> = t492;

    // 0x140fc5cc6: sbb r10d, r15d
    *(bytes<0>*)<sym> = t493;

    // 0x140fc5cc9: add r10d, 0x772c692b
    *(bytes<0>*)<sym> = t494;

    // 0x140fc5dce: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t495;
    *(uint8_t*)0x7fff001fee46 = t496;
    *(uint8_t*)0x7fff001fee45 = t497;
    *(uint8_t*)0x7fff001fee44 = t498;
    *(uint8_t*)0x7fff001fee43 = t499;
    *(uint8_t*)0x7fff001fee42 = t500;
    *(uint8_t*)0x7fff001fee41 = t501;
    *(uint64_t*)0x7fff001fee40 = v6352;

    // 0x140fc5dd1: mov qword ptr [r14 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t502;
    *(uint8_t*)0x7fff001fee4e = t503;
    *(uint8_t*)0x7fff001fee4d = t504;
    *(uint8_t*)0x7fff001fee4c = t505;
    *(uint8_t*)0x7fff001fee4b = t506;
    *(uint8_t*)0x7fff001fee4a = t507;
    *(uint8_t*)0x7fff001fee49 = t508;
    *(uint64_t*)0x7fff001fee48 = v6158;

    // 0x140fc5dd5: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t509;
    *(uint8_t*)0x7fff001fee76 = t510;
    *(uint8_t*)0x7fff001fee75 = t511;
    *(uint8_t*)0x7fff001fee74 = t512;
    *(uint8_t*)0x7fff001fee73 = t513;
    *(uint8_t*)0x7fff001fee72 = t514;
    *(uint8_t*)0x7fff001fee71 = t515;
    *(uint64_t*)0x7fff001fee70 = v6307;

    // 0x140fc5de3: movzx edi, dil
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x140fc5e00: mov qword ptr [r14 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t518;
    *(uint8_t*)0x7fff001feece = t519;
    *(uint8_t*)0x7fff001feecd = t520;
    *(uint8_t*)0x7fff001feecc = t521;
    *(uint8_t*)0x7fff001feecb = t522;
    *(uint8_t*)0x7fff001feeca = t523;
    *(uint8_t*)0x7fff001feec9 = t524;
    *(uint64_t*)0x7fff001feec8 = v6424;

    // 0x140fc5e2d: mov qword ptr [r14 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t525;
    *(uint8_t*)0x7fff001feeee = t526;
    *(uint8_t*)0x7fff001feeed = t527;
    *(uint8_t*)0x7fff001feeec = t528;
    *(uint8_t*)0x7fff001feeeb = t529;
    *(uint8_t*)0x7fff001feeea = t530;
    *(uint8_t*)0x7fff001feee9 = t531;
    *(uint64_t*)0x7fff001feee8 = v6466;

    // 0x140fc5e61: or qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t532;
    *(uint8_t*)0x7fff001fedbe = t533;
    *(uint8_t*)0x7fff001fedbd = t534;
    *(uint8_t*)0x7fff001fedbc = t535;
    *(uint8_t*)0x7fff001fedbb = t536;
    *(uint8_t*)0x7fff001fedba = t537;
    *(uint8_t*)0x7fff001fedb9 = t538;
    *(uint64_t*)0x7fff001fedb8 = t229;

    // 0x140fc5e7c: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t539;
    *(uint8_t*)0x7fff001fef2e = t540;
    *(uint8_t*)0x7fff001fef2d = t541;
    *(uint8_t*)0x7fff001fef2c = t542;
    *(uint8_t*)0x7fff001fef2b = t543;
    *(uint8_t*)0x7fff001fef2a = t544;
    *(uint8_t*)0x7fff001fef29 = t545;
    *(uint64_t*)0x7fff001fef28 = v6563;

    // 0x140fc5e9b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x9d;
    *(uint8_t*)0x7fff001fedde = 0xde;
    *(uint8_t*)0x7fff001feddd = 0xf9;
    *(uint8_t*)0x7fff001feddc = 0x30;
    *(uint8_t*)0x7fff001feddb = 0xf3;
    *(uint8_t*)0x7fff001fedda = 0x5e;
    *(uint8_t*)0x7fff001fedd9 = 0xc;
    *(uint64_t*)0x7fff001fedd8 = v6595;

    // 0x140fc5eb7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t546;
    *(uint8_t*)0x7fff001fee16 = t547;
    *(uint8_t*)0x7fff001fee15 = t548;
    *(uint8_t*)0x7fff001fee14 = t549;
    *(uint8_t*)0x7fff001fee13 = t550;
    *(uint8_t*)0x7fff001fee12 = t551;
    *(uint8_t*)0x7fff001fee11 = t552;
    *(uint64_t*)0x7fff001fee10 = v6634;

    // 0x140fc5ef8: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t553;
    *(uint8_t*)0x7fff001fede6 = t554;
    *(uint8_t*)0x7fff001fede5 = t555;
    *(uint8_t*)0x7fff001fede4 = t556;
    *(uint8_t*)0x7fff001fede3 = t557;
    *(uint8_t*)0x7fff001fede2 = t558;
    *(uint8_t*)0x7fff001fede1 = t559;
    *(uint64_t*)0x7fff001fede0 = v6693;

    // 0x140fc5eff: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t560;
    *(uint8_t*)0x7fff001fee1e = t561;
    *(uint8_t*)0x7fff001fee1d = t562;
    *(uint8_t*)0x7fff001fee1c = t563;
    *(uint8_t*)0x7fff001fee1b = t564;
    *(uint8_t*)0x7fff001fee1a = t565;
    *(uint8_t*)0x7fff001fee19 = t566;
    *(uint64_t*)0x7fff001fee18 = v6708;

    // 0x140fc5f85: mov qword ptr [rsi + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t567;
    *(uint8_t*)0x7fff001fef36 = t568;
    *(uint8_t*)0x7fff001fef35 = t569;
    *(uint8_t*)0x7fff001fef34 = t570;
    *(uint8_t*)0x7fff001fef33 = t571;
    *(uint8_t*)0x7fff001fef32 = t572;
    *(uint8_t*)0x7fff001fef31 = t573;
    *(uint64_t*)0x7fff001fef30 = v6864;

    // 0x140fc5fca: mov qword ptr [rsi + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t574;
    *(uint8_t*)0x7fff001fef66 = t575;
    *(uint8_t*)0x7fff001fef65 = t576;
    *(uint8_t*)0x7fff001fef64 = t577;
    *(uint8_t*)0x7fff001fef63 = t578;
    *(uint8_t*)0x7fff001fef62 = t579;
    *(uint8_t*)0x7fff001fef61 = t580;
    *(uint64_t*)0x7fff001fef60 = v6926;

    // 0x140fc601a: mov qword ptr [rsi + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t581;
    *(uint8_t*)0x7fff001fefb6 = t582;
    *(uint8_t*)0x7fff001fefb5 = t583;
    *(uint8_t*)0x7fff001fefb4 = t584;
    *(uint8_t*)0x7fff001fefb3 = t585;
    *(uint8_t*)0x7fff001fefb2 = t586;
    *(uint8_t*)0x7fff001fefb1 = t587;
    *(uint64_t*)0x7fff001fefb0 = v7037;

    // 0x140fc6033: mov qword ptr [rsi + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t588;
    *(uint8_t*)0x7fff001fefde = t589;
    *(uint8_t*)0x7fff001fefdd = t590;
    *(uint8_t*)0x7fff001fefdc = t591;
    *(uint8_t*)0x7fff001fefdb = t592;
    *(uint8_t*)0x7fff001fefda = t593;
    *(uint8_t*)0x7fff001fefd9 = t594;
    *(uint64_t*)0x7fff001fefd8 = v7068;

    // 0x140fc606e: mov qword ptr [r12 + 0x1a0], r10
    *(uint8_t*)0x7fff001fefe7 = t595;
    *(uint8_t*)0x7fff001fefe6 = t596;
    *(uint8_t*)0x7fff001fefe5 = t597;
    *(uint8_t*)0x7fff001fefe4 = t598;
    *(uint8_t*)0x7fff001fefe3 = t599;
    *(uint8_t*)0x7fff001fefe2 = t600;
    *(uint8_t*)0x7fff001fefe1 = t601;
    *(uint64_t*)0x7fff001fefe0 = v7123;

    // 0x1403e402d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1403e4032;

    // 0x1403e403a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1403e403e;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;
```
