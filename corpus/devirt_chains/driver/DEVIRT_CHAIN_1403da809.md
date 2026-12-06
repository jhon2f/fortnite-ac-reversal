# Devirtualized pseudocode — chain driver_1403da809

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403da809` |
| seed | `0x9a576d76a657c48f` |
| insns_emulated | `3539` |
| expected_insns | `1158` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1124 |
| raw mem_writes | 5911 |
| stmts after lifting | 2555 |
| constant-only writes before fold | 1298 |
| constant-only writes after fold  | 1298 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 678 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257e8
```

## CSE common sub-expressions

```
    t1 = (v2915 * v2792)
    t2 = (v2934 & v2932)
    t3 = (v2945 * v2805)
    t4 = (v2952 + v2917)
    t5 = (v2967 & v2932)
    t6 = (v2976 >> 0x27)
    t7 = (v2917 >> 0x27)
    t8 = zext<?>(v3000)
    t9 = (v3001 << 0x27)
   t10 = (v3009 | v2969)
   t11 = (v3244 - v3062)
   t12 = (v3474 * v2057)
   t13 = zext<?>(v3901)
   t14 = zext<?>(v3904)
   t15 = zext<?>(v3914)
   t16 = zext<?>(v3917)
   t17 = zext<?>(v3925)
   t18 = zext<?>(v3928)
   t19 = zext<?>(v3937)
   t20 = (v3945 >> 0x18)
   t21 = (v3954 >> 0x18)
   t22 = zext<?>(v3974)
   t23 = zext<?>(v3977)
   t24 = concat(0x0, (((~(v4005) & ~(v4009)) == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v4013)
   t26 = zext<?>(v4022)
   t27 = zext<?>(v4033)
   t28 = concat(0x0, ((v4050 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4058)
   t30 = (v4067 << 0x18)
   t31 = (v3938 | v4069)
   t32 = (v3912 >> 0x30)
   t33 = (v3899 >> 0x30)
   t34 = zext<?>(v4097)
   t35 = concat(0x0, (((~(v4115) & ~(v4119)) == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v4135 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4139)
   t38 = zext<?>(v4147)
   t39 = concat(0x0, ((v4167 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4171)
   t41 = zext<?>(v4179)
   t42 = zext<?>(v4188)
   t43 = (v4189 << 0x30)
   t44 = (v4076 & v4204)
   t45 = (v4206 - v4213)
   t46 = (v4215 + v4197)
   t47 = (v4392 + v3889)
   t48 = (v4504 * v2792)
   t49 = (v4510 & v4512)
   t50 = (v4521 & v4512)
   t51 = (v4506 >> 0x27)
   t52 = zext<?>(v4604)
   t53 = (v4605 << 0x27)
   t54 = (v4723 | v4536)
   t55 = (v4739 ^ v4737)
   t56 = (v4741 * v4737)
   t57 = (v4752 >> 0x3c)
   t58 = (v4761 >> 0x20)
   t59 = (v4763 >> (zext<64>(extract<7:0>(v4754)) & 0x3f))
   t60 = (v4770 ^ v4748)
   t61 = (v4788 ^ v4786)
   t62 = (v4790 * v4786)
   t63 = (v4801 >> 0x3c)
   t64 = (v4810 >> 0x20)
   t65 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t66 = (v4784 * v4737)
   t67 = (v4819 ^ v4797)
   t68 = (v4830 * v4786)
   t69 = (v4843 ^ v4841)
   t70 = (v4845 * v4841)
   t71 = (v4856 >> 0x3c)
   t72 = (v4865 >> 0x20)
   t73 = (v4867 >> (zext<64>(extract<7:0>(v4858)) & 0x3f))
   t74 = (v4874 ^ v4852)
   t75 = (v4881 * v4841)
   t76 = (v4888 ^ v4837)
   t77 = (v4899 ^ v4892)
   t78 = (v4923 ^ v4921)
   t79 = (v4925 * v4921)
   t80 = (v4936 >> 0x3c)
   t81 = (v4945 >> 0x20)
   t82 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
   t83 = (v4954 ^ v4932)
   t84 = (v4961 * v4921)
   t85 = (v4968 ^ v4837)
   t86 = (v4979 ^ v4972)
   t87 = (v4826 ^ v4837)
   t88 = (v5017 + v4999)
   t89 = (v4981 | v4908)
   t90 = concat(0x0, ((v5039 == 1) ? 0x1 : 0x0))
   t91 = (v4730 ^ v5043)
   t92 = (v5045 * v5043)
   t93 = (v5056 >> 0x3c)
   t94 = (v5065 >> 0x20)
   t95 = (v5067 >> (zext<64>(extract<7:0>(v5058)) & 0x3f))
   t96 = (v5074 ^ v5052)
   t97 = (v5081 * v5043)
   t98 = (v5088 ^ v4837)
   t99 = (v5099 ^ v5092)
  t100 = concat(0x0, ((v5106 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v5123)
  t102 = (v5148 ^ v5144)
  t103 = (v5150 * v5144)
  t104 = (v5161 >> 0x3c)
  t105 = (v5170 >> 0x20)
  t106 = (v5172 >> (zext<64>(extract<7:0>(v5163)) & 0x3f))
  t107 = (v5179 ^ v5157)
  t108 = (v5195 ^ v5193)
  t109 = (v5199 * v5193)
  t110 = (v5210 >> 0x3c)
  t111 = (v5219 >> 0x20)
  t112 = (v5221 >> (zext<64>(extract<7:0>(v5212)) & 0x3f))
  t113 = (v5186 * v5144)
  t114 = (v5228 ^ v5206)
  t115 = (v5239 * v5193)
  t116 = (v5246 ^ v5235)
  t117 = (v5259 ^ v5257)
  t118 = (v5261 * v5257)
  t119 = (v5272 >> 0x3c)
  t120 = (v5281 >> 0x20)
  t121 = (v5283 >> (zext<64>(extract<7:0>(v5274)) & 0x3f))
  t122 = (v5297 ^ v5250)
  t123 = (v5290 ^ v5268)
  t124 = (v5306 * v5257)
  t125 = (v5313 ^ v5235)
  t126 = (v5324 ^ v5317)
  t127 = (v5019 * v5131)
  t128 = (v5326 | v5299)
  t129 = concat(0x0, ((v5349 == 1) ? 0x1 : 0x0))
  t130 = (v5366 ^ v5364)
  t131 = (v5368 * v5364)
  t132 = (v5379 >> 0x3c)
  t133 = (v5388 >> 0x20)
  t134 = (v5390 >> (zext<64>(extract<7:0>(v5381)) & 0x3f))
  t135 = (v5397 ^ v5375)
  t136 = (v5404 * v5364)
  t137 = (v5411 ^ v5235)
  t138 = (v5422 ^ v5415)
  t139 = concat(0x0, ((v5436 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5451)
  t141 = zext<?>(v5773)
  t142 = (v5861 - v5333)
  t143 = (v5871 + v5863)
  t144 = (v5873 * v5781)
  t145 = (v5881 + v5333)
  t146 = (v6180 - v5885)
  t147 = (v6327 - v5885)
  t148 = (v6329 - v6190)
  t149 = (v6345 + v6337)
  t150 = (v5885 + v6359)
  t151 = (v6361 + v6363)
  t152 = (v6363 + v5885)
  t153 = (v6381 - v6373)
  t154 = (v6442 - v5885)
  t155 = (v6475 - v6190)
  t156 = (v6491 - v6471)
  t157 = (v6507 + v6499)
  t158 = (v6586 - v5885)
  t159 = (v6588 - v6190)
  t160 = (v6365 + v6471)
  t161 = (v6604 - v6471)
  t162 = (v6612 + v6630)
  t163 = (v6620 - v6630)
  t164 = (v6650 + v6642)
  t165 = zext<?>(v6685)
  t166 = (v6686 * v6690)
  t167 = (v6702 - v6704)
  t168 = (v6714 * v5124)
  t169 = (v6696 + v6706)
  t170 = (v6726 - v6722)
  t171 = (v6734 * v5774)
  t172 = (v6722 + v6742)
  t173 = (v6759 - v6757)
  t174 = (v6773 * v6704)
  t175 = (v6775 - v6722)
  t176 = (v6779 - v6742)
  t177 = (v6787 - v6769)
  t178 = (v6795 + v6700)
  t179 = (v6837 - v6722)
  t180 = (v6845 - v6742)
  t181 = (v6757 + v6704)
  t182 = (v6853 - v6769)
  t183 = (v6761 - v6769)
  t184 = (v6861 + v6769)
  t185 = (v6869 - v6895)
  t186 = (v6877 - v6895)
  t187 = (v6885 + v6895)
  t188 = (v6907 - v6923)
  t189 = (v6915 + v6923)
  t190 = (v6943 + v6935)
  t191 = (v6998 * v7000)
  t192 = (v7055 - v7047)
  t193 = (v7002 - v7047)
  t194 = (v7047 + v7065)
  t195 = (v7069 - v7065)
  t196 = (v7132 - v7130)
  t197 = (v7167 * v7174)
  t198 = (v7196 | v5344)
  t199 = concat(extract<63:8>(v7198), ((v7203 == 0) ? 0x1 : 0x0))
  t200 = (v7232 | v4901)
  t201 = (v7234 | v4981)
  t202 = concat(extract<63:8>(v6704), ((v7246 == 0) ? 0x1 : 0x0))
  t203 = concat(extract<63:8>(v6704), (((v7246 == 0) ? 0x1 : 0x0) & ((v7203 == 0) ? 0x1 : 0x0)))
  t204 = zext<?>(v7258)
  t205 = (v7320 * v7303)
  t206 = (v7322 + v7176)
  t207 = (v7318 * v7301)
  t208 = (v7827 * v7825)
  t209 = (v7817 + v7829)
  t210 = (v7856 * v4667)
  t211 = (v7858 + v7829)
  t212 = (v7876 + v7872)
  t213 = (v7862 - v7872)
  t214 = -(v8044)
  t215 = (v8060 * v8044)
  t216 = (v8044 + v8056)
  t217 = (v8062 - v8056)
  t218 = (v8115 * v8113)
  t219 = (v8119 + v2952)
  t220 = (v8131 * v8105)
  t221 = (v8117 * v8145)
  t222 = (v8105 * v8113)
  t223 = (v8137 + v8147)
  t224 = (v8151 + v8147)
  t225 = (v8123 + v8171)
  t226 = (v8163 - v8171)
  t227 = (v8214 + v4999)
  t228 = (v8216 * v8224)
  t229 = (v8230 - v8226)
  t230 = (v8240 + v8232)
  t231 = (v8242 * v8250)
  t232 = (v8252 + v8226)
  t233 = (v8264 - v8256)
  t234 = (v8256 + v8276)
  t235 = (v8282 - v8280)
  t236 = (v8292 + v8284)
  t237 = (v8316 - v8308)
  t238 = (v8318 - v8256)
  t239 = (v8334 + v8344)
  t240 = (v8350 + v8348)
  t241 = (v8366 - v8358)
  t242 = (v8256 + v8348)
  t243 = (v8376 + v8308)
  t244 = (v8384 + v8344)
  t245 = (v8400 + v8392)
  t246 = (v8462 | v8224)
  t247 = (v8471 * v8464)
  t248 = (v8477 * v8464)
  t249 = (v8483 + v8479)
  t250 = (v8479 - v8493)
  t251 = (v8505 + v8497)
  t252 = (v8527 + v8519)
  t253 = (v8519 - v8537)
  t254 = (v8549 + v8541)
  t255 = (v8541 - v8559)
  t256 = (v8571 + v8563)
  t257 = (v8473 + v4244)
  t258 = (v8585 + v8493)
  t259 = (v8601 + v8537)
  t260 = (v8609 + v8559)
  t261 = (v8633 + v8625)
  t262 = (v8635 + v6666)
  t263 = (v8819 * v8817)
  t264 = (v8825 >> 0x20)
  t265 = (v8834 >> 0x3c)
  t266 = (v8827 >> (zext<64>(extract<7:0>(v8836)) & 0x3f))
  t267 = (v8843 ^ v8821)
  t268 = (v8852 * v8817)
  t269 = (v8859 ^ v8813)
  t270 = (v8815 << 0x30)
  t271 = (v8870 | v8709)
  t272 = (v8884 * v8863)
  t273 = -(v8886)
  t274 = (v8902 * v8863)
  t275 = (v8908 ^ v8813)
  t276 = (v8910 ^ v8904)
  t277 = (v8924 * v8863)
  t278 = (v8930 - v8926)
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
  t363 = extract<63:56>(v2792)
  t364 = extract<55:48>(v2792)
  t365 = extract<47:40>(v2792)
  t366 = extract<39:32>(v2792)
  t367 = extract<31:24>(v2792)
  t368 = extract<23:16>(v2792)
  t369 = extract<15:8>(v2792)
  t370 = extract<63:56>(v2805)
  t371 = extract<55:48>(v2805)
  t372 = extract<47:40>(v2805)
  t373 = extract<39:32>(v2805)
  t374 = extract<31:24>(v2805)
  t375 = extract<23:16>(v2805)
  t376 = extract<15:8>(v2805)
  t377 = extract<63:56>(v2917)
  t378 = extract<55:48>(v2917)
  t379 = extract<47:40>(v2917)
  t380 = extract<39:32>(v2917)
  t381 = extract<31:24>(v2917)
  t382 = extract<23:16>(v2917)
  t383 = extract<15:8>(v2917)
  t384 = extract<63:56>(v2952)
  t385 = extract<55:48>(v2952)
  t386 = extract<47:40>(v2952)
  t387 = extract<39:32>(v2952)
  t388 = extract<31:24>(v2952)
  t389 = extract<23:16>(v2952)
  t390 = extract<15:8>(v2952)
  t391 = (v2969 - v2936)
  t392 = ((extract<31:0>(v2985) + extract<31:0>(v2978)) + zext<?>(v2994))
  t393 = extract<63:56>(v3254)
  t394 = extract<55:48>(v3254)
  t395 = extract<47:40>(v3254)
  t396 = extract<39:32>(v3254)
  t397 = extract<31:24>(v3254)
  t398 = extract<23:16>(v3254)
  t399 = extract<15:8>(v3254)
  t400 = extract<63:56>(v3870)
  t401 = extract<55:48>(v3870)
  t402 = extract<47:40>(v3870)
  t403 = extract<39:32>(v3870)
  t404 = extract<31:24>(v3870)
  t405 = extract<23:16>(v3870)
  t406 = extract<15:8>(v3870)
  t407 = extract<31:0>(v3899)
  t408 = (v3901 & 0xffffff)
  t409 = extract<31:0>((v3912 + v3727))
  t410 = (v3914 & 0xffffff)
  t411 = extract<31:0>((v3727 + v3912))
  t412 = (v3925 + 0x18)
  t413 = (v3928 & 0xffffff)
  t414 = extract<63:56>(v3899)
  t415 = extract<55:48>(v3899)
  t416 = extract<47:40>(v3899)
  t417 = extract<39:32>(v3899)
  t418 = extract<31:24>(v3899)
  t419 = extract<23:16>(v3899)
  t420 = extract<15:8>(v3899)
  t421 = extract<31:0>(v3967)
  t422 = (v3974 & 0xffffff)
  t423 = (v3904 - v3917)
  t424 = (extract<31:0>(v3947) + extract<31:0>(v4011))
  t425 = (extract<31:0>(v3967) + v4013)
  t426 = (v4022 & 0xffffff)
  t427 = (v3937 - 0x18)
  t428 = (v4022 + extract<31:0>(v4056))
  t429 = (extract<31:0>(v4090) + extract<31:0>(v4083))
  t430 = (v3977 - v4033)
  t431 = (v4013 & 0xffffff)
  t432 = (extract<31:0>(v4137) & extract<31:0>(v4011))
  t433 = (v4139 | extract<31:0>(v4121))
  t434 = (v4058 & 0xffffff)
  t435 = (extract<31:0>(v4169) & extract<31:0>(v4056))
  t436 = (v4171 + v4097)
  t437 = (v4179 + v4147)
  t438 = extract<31:0>(v4580)
  t439 = extract<63:56>(v4628)
  t440 = extract<55:48>(v4628)
  t441 = extract<47:40>(v4628)
  t442 = extract<39:32>(v4628)
  t443 = extract<31:24>(v4628)
  t444 = extract<23:16>(v4628)
  t445 = extract<15:8>(v4628)
  t446 = extract<63:56>(v4654)
  t447 = extract<55:48>(v4654)
  t448 = extract<47:40>(v4654)
  t449 = extract<39:32>(v4654)
  t450 = extract<31:24>(v4654)
  t451 = extract<23:16>(v4654)
  t452 = extract<15:8>(v4654)
  t453 = extract<63:56>(v4667)
  t454 = extract<55:48>(v4667)
  t455 = extract<47:40>(v4667)
  t456 = extract<39:32>(v4667)
  t457 = extract<31:24>(v4667)
  t458 = extract<23:16>(v4667)
  t459 = extract<15:8>(v4667)
  t460 = extract<63:56>(v4680)
  t461 = extract<55:48>(v4680)
  t462 = extract<47:40>(v4680)
  t463 = extract<39:32>(v4680)
  t464 = extract<31:24>(v4680)
  t465 = extract<23:16>(v4680)
  t466 = extract<15:8>(v4680)
  t467 = extract<63:56>(v4706)
  t468 = extract<55:48>(v4706)
  t469 = extract<47:40>(v4706)
  t470 = extract<39:32>(v4706)
  t471 = extract<31:24>(v4706)
  t472 = extract<23:16>(v4706)
  t473 = extract<15:8>(v4706)
  t474 = extract<63:56>(v4901)
  t475 = extract<55:48>(v4901)
  t476 = extract<47:40>(v4901)
  t477 = extract<39:32>(v4901)
  t478 = extract<31:24>(v4901)
  t479 = extract<23:16>(v4901)
  t480 = extract<15:8>(v4901)
  t481 = extract<63:56>(v4981)
  t482 = extract<55:48>(v4981)
  t483 = extract<47:40>(v4981)
  t484 = extract<39:32>(v4981)
  t485 = extract<31:24>(v4981)
  t486 = extract<23:16>(v4981)
  t487 = extract<15:8>(v4981)
  t488 = extract<63:56>(v4999)
  t489 = extract<55:48>(v4999)
  t490 = extract<47:40>(v4999)
  t491 = extract<39:32>(v4999)
  t492 = extract<31:24>(v4999)
  t493 = extract<23:16>(v4999)
  t494 = extract<15:8>(v4999)
  t495 = extract<63:56>(v5101)
  t496 = extract<55:48>(v5101)
  t497 = extract<47:40>(v5101)
  t498 = extract<39:32>(v5101)
  t499 = extract<31:24>(v5101)
  t500 = extract<23:16>(v5101)
  t501 = extract<15:8>(v5101)
  t502 = (extract<31:0>(v5121) & extract<31:0>(v5041))
  t503 = extract<63:56>(v5124)
  t504 = extract<55:48>(v5124)
  t505 = extract<47:40>(v5124)
  t506 = extract<39:32>(v5124)
  t507 = extract<31:24>(v5123)
  t508 = extract<23:16>(v5123)
  t509 = extract<15:8>(v5123)
  t510 = extract<63:56>(v5344)
  t511 = extract<55:48>(v5344)
  t512 = extract<47:40>(v5344)
  t513 = extract<39:32>(v5344)
  t514 = extract<31:24>(v5344)
  t515 = extract<23:16>(v5344)
  t516 = extract<15:8>(v5344)
  t517 = extract<63:56>(v5431)
  t518 = extract<55:48>(v5431)
  t519 = extract<47:40>(v5431)
  t520 = extract<39:32>(v5431)
  t521 = extract<31:24>(v5431)
  t522 = extract<23:16>(v5431)
  t523 = extract<15:8>(v5431)
  t524 = (extract<31:0>(v5449) & extract<31:0>(v5362))
  t525 = (0x1 | v5451)
  t526 = extract<63:56>(v5774)
  t527 = extract<55:48>(v5774)
  t528 = extract<47:40>(v5774)
  t529 = extract<39:32>(v5774)
  t530 = extract<31:24>(v5773)
  t531 = extract<23:16>(v5773)
  t532 = extract<15:8>(v5773)
  t533 = extract<63:56>(v6666)
  t534 = extract<55:48>(v6666)
  t535 = extract<47:40>(v6666)
  t536 = extract<39:32>(v6666)
  t537 = extract<31:24>(v6666)
  t538 = extract<23:16>(v6666)
  t539 = extract<15:8>(v6666)
  t540 = extract<31:0>(v2917)
  t541 = extract<63:56>(v6959)
  t542 = extract<55:48>(v6959)
  t543 = extract<47:40>(v6959)
  t544 = extract<39:32>(v6959)
  t545 = extract<31:24>(v6959)
  t546 = extract<23:16>(v6959)
  t547 = extract<15:8>(v6959)
  t548 = extract<63:56>(v7146)
  t549 = extract<55:48>(v7146)
  t550 = extract<47:40>(v7146)
  t551 = extract<39:32>(v7146)
  t552 = extract<31:24>(v7146)
  t553 = extract<23:16>(v7146)
  t554 = extract<15:8>(v7146)
  t555 = (((v7246 == 0) ? 0x1 : 0x0) & ((v7203 == 0) ? 0x1 : 0x0))
  t556 = zext<?>(v7257)
  t557 = extract<63:56>(v7303)
  t558 = extract<55:48>(v7303)
  t559 = extract<47:40>(v7303)
  t560 = extract<39:32>(v7303)
  t561 = extract<31:24>(v7303)
  t562 = extract<23:16>(v7303)
  t563 = extract<15:8>(v7303)
  t564 = extract<63:56>(v7326)
  t565 = extract<55:48>(v7326)
  t566 = extract<47:40>(v7326)
  t567 = extract<39:32>(v7326)
  t568 = extract<31:24>(v7326)
  t569 = extract<23:16>(v7326)
  t570 = extract<15:8>(v7326)
  t571 = extract<63:56>(v7372)
  t572 = extract<55:48>(v7372)
  t573 = extract<47:40>(v7372)
  t574 = extract<39:32>(v7372)
  t575 = extract<31:24>(v7372)
  t576 = extract<23:16>(v7372)
  t577 = extract<15:8>(v7372)
  t578 = extract<63:56>(v7674)
  t579 = extract<55:48>(v7674)
  t580 = extract<47:40>(v7674)
  t581 = extract<39:32>(v7674)
  t582 = extract<31:24>(v7674)
  t583 = extract<23:16>(v7674)
  t584 = extract<15:8>(v7674)
  t585 = extract<63:56>(v7687)
  t586 = extract<55:48>(v7687)
  t587 = extract<47:40>(v7687)
  t588 = extract<39:32>(v7687)
  t589 = extract<31:24>(v7687)
  t590 = extract<23:16>(v7687)
  t591 = extract<15:8>(v7687)
  t592 = extract<63:56>(v7097)
  t593 = extract<55:48>(v7097)
  t594 = extract<47:40>(v7097)
  t595 = extract<39:32>(v7097)
  t596 = extract<31:24>(v7097)
  t597 = extract<23:16>(v7097)
  t598 = extract<15:8>(v7097)
  t599 = extract<63:56>(v7711)
  t600 = extract<55:48>(v7711)
  t601 = extract<47:40>(v7711)
  t602 = extract<39:32>(v7711)
  t603 = extract<31:24>(v7711)
  t604 = extract<23:16>(v7711)
  t605 = extract<15:8>(v7711)
  t606 = extract<63:56>(v7900)
  t607 = extract<55:48>(v7900)
  t608 = extract<47:40>(v7900)
  t609 = extract<39:32>(v7900)
  t610 = extract<31:24>(v7900)
  t611 = extract<23:16>(v7900)
  t612 = extract<15:8>(v7900)
  t613 = extract<63:56>(v7985)
  t614 = extract<55:48>(v7985)
  t615 = extract<47:40>(v7985)
  t616 = extract<39:32>(v7985)
  t617 = extract<31:24>(v7985)
  t618 = extract<23:16>(v7985)
  t619 = extract<15:8>(v7985)
  t620 = extract<63:56>(v8000)
  t621 = extract<55:48>(v8000)
  t622 = extract<47:40>(v8000)
  t623 = extract<39:32>(v8000)
  t624 = extract<31:24>(v8000)
  t625 = extract<23:16>(v8000)
  t626 = extract<15:8>(v8000)
  t627 = extract<63:56>(v8086)
  t628 = extract<55:48>(v8086)
  t629 = extract<47:40>(v8086)
  t630 = extract<39:32>(v8086)
  t631 = extract<31:24>(v8086)
  t632 = extract<23:16>(v8086)
  t633 = extract<15:8>(v8086)
  t634 = extract<63:56>(v8195)
  t635 = extract<55:48>(v8195)
  t636 = extract<47:40>(v8195)
  t637 = extract<39:32>(v8195)
  t638 = extract<31:24>(v8195)
  t639 = extract<23:16>(v8195)
  t640 = extract<15:8>(v8195)
  t641 = extract<63:56>(v8414)
  t642 = extract<55:48>(v8414)
  t643 = extract<47:40>(v8414)
  t644 = extract<39:32>(v8414)
  t645 = extract<31:24>(v8414)
  t646 = extract<23:16>(v8414)
  t647 = extract<15:8>(v8414)
  t648 = extract<63:56>(v8691)
  t649 = extract<55:48>(v8691)
  t650 = extract<47:40>(v8691)
  t651 = extract<39:32>(v8691)
  t652 = extract<31:24>(v8691)
  t653 = extract<23:16>(v8691)
  t654 = extract<15:8>(v8691)
  t655 = extract<63:56>(v8699)
  t656 = extract<55:48>(v8699)
  t657 = extract<47:40>(v8699)
  t658 = extract<39:32>(v8699)
  t659 = extract<31:24>(v8699)
  t660 = extract<23:16>(v8699)
  t661 = extract<15:8>(v8699)
  t662 = extract<63:56>(v8731)
  t663 = extract<55:48>(v8731)
  t664 = extract<47:40>(v8731)
  t665 = extract<39:32>(v8731)
  t666 = extract<31:24>(v8731)
  t667 = extract<23:16>(v8731)
  t668 = extract<15:8>(v8731)
  t669 = extract<63:56>(v8729)
  t670 = extract<55:48>(v8729)
  t671 = extract<47:40>(v8729)
  t672 = extract<39:32>(v8729)
  t673 = extract<31:24>(v8729)
  t674 = extract<23:16>(v8729)
  t675 = extract<15:8>(v8729)
  t676 = extract<7:0>(v8877)
  t677 = (0x2 * extract<7:0>(v8877))
  t678 = (0x3 * extract<7:0>(v8877))
  t679 = (0x4 * extract<7:0>(v8877))
  t680 = (0x5 * extract<7:0>(v8877))
  t681 = (0x6 * extract<7:0>(v8877))
  t682 = (0x7 * extract<7:0>(v8877))
  t683 = (0x8 * extract<7:0>(v8877))
  t684 = (0x9 * extract<7:0>(v8877))
  t685 = (0xa * extract<7:0>(v8877))
  t686 = (0xb * extract<7:0>(v8877))
  t687 = (0xc * extract<7:0>(v8877))
  t688 = (0xd * extract<7:0>(v8877))
  t689 = (0xe * extract<7:0>(v8877))
  t690 = (0xf * extract<7:0>(v8877))
  t691 = (0x10 * extract<7:0>(v8877))
  t692 = (0x11 * extract<7:0>(v8877))
  t693 = (0x12 * extract<7:0>(v8877))
  t694 = (0x13 * extract<7:0>(v8877))
  t695 = (0x14 * extract<7:0>(v8877))
  t696 = (0x15 * extract<7:0>(v8877))
  t697 = (0x16 * extract<7:0>(v8877))
  t698 = (0x17 * extract<7:0>(v8877))
  t699 = (0x18 * extract<7:0>(v8877))
  t700 = (0x19 * extract<7:0>(v8877))
  t701 = (0x1a * extract<7:0>(v8877))
  t702 = (0x1b * extract<7:0>(v8877))
  t703 = (0x1c * extract<7:0>(v8877))
  t704 = (0x1d * extract<7:0>(v8877))
  t705 = (0x1e * extract<7:0>(v8877))
  t706 = (0x1f * extract<7:0>(v8877))
  t707 = (0x20 * extract<7:0>(v8877))
  t708 = (0x21 * extract<7:0>(v8877))
  t709 = (0x22 * extract<7:0>(v8877))
  t710 = (0x23 * extract<7:0>(v8877))
  t711 = (0x24 * extract<7:0>(v8877))
  t712 = (0x25 * extract<7:0>(v8877))
  t713 = (0x26 * extract<7:0>(v8877))
  t714 = (0x27 * extract<7:0>(v8877))
  t715 = (0x28 * extract<7:0>(v8877))
  t716 = (0x29 * extract<7:0>(v8877))
  t717 = (0x2a * extract<7:0>(v8877))
  t718 = (0x2b * extract<7:0>(v8877))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140174d40: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bbd3c7: mov rbp, rsp
    rbp = v2770;

    // 0x142bbd3d1: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142bbd3da: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142bbd3e9: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142bbd441: mov r14, rdi
    r14 = v2900;

    // 0x142bbd452: imul r15, rdx
    r15 = t1;

    // 0x142bbd464: mov rax, r15
    rax = v2917;

    // 0x142bbd467: and rax, rdi
    rax = t2;

    // 0x142bbd477: imul rdx, rcx
    rdx = t3;

    // 0x142bbd482: lea rsi, [rdx + r15]
    rsi = t4;

    // 0x142bbd486: and rsi, rdi
    rsi = t5;

    // 0x142bbd489: mov rcx, rdx
    rcx = v2952;

    // 0x142bbd48c: shr rcx, 0x27
    rcx = t6;

    // 0x142bbd490: shr r15, 0x27
    r15 = t7;

    // 0x142bbd497: adc r15d, ecx
    r15 = t8;

    // 0x142bbd49a: shl r15, 0x27
    r15 = t9;

    // 0x142bbd49e: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142bbd4b4: mov rdi, rcx
    rdi = v3018;

    // 0x142bbd4b7: mov r8, rcx
    r8 = v3018;

    // 0x142bbd4ba: xor rdi, rax
    rdi = v3020;

    // 0x142bbd4c1: mov rcx, rdi
    rcx = v3033;

    // 0x142bbd4c8: mov rdx, rdi
    rdx = v3033;

    // 0x142bbd4d2: or r15, rsi
    r15 = t10;

    // 0x142bbd4e6: mov rsi, r8
    rsi = v3024;

    // 0x142bbd4e9: mov rbx, r8
    rbx = v3024;

    // 0x142bbd4ec: xor rsi, rax
    rsi = v3080;

    // 0x142bbd4f3: mov rcx, rsi
    rcx = v3093;

    // 0x142bbd4fa: mov r11, rsi
    r11 = v3093;

    // 0x142bbd515: xor r8, rdi
    r8 = v3129;

    // 0x142bbd51c: mov rcx, r8
    rcx = v3149;

    // 0x142bbd523: mov rsi, r8
    rsi = v3149;

    // 0x142bbd542: mov rdi, rbx
    rdi = v3084;

    // 0x142bbd545: xor rdi, rax
    rdi = v3193;

    // 0x142bbd54c: mov rcx, rdi
    rcx = v3204;

    // 0x142bbd553: mov r8, rdi
    r8 = v3204;

    // 0x142bbd568: sub rcx, r15
    rcx = t11;

    // 0x142bbd56b: imul rcx, r14
    rcx = v3246;

    // 0x142bbd5cf: or rcx, rax
    rcx = v3349;

    // 0x142bbd5e2: mov r14, qword ptr [rbp - 0x10]
    r14 = v2818;

    // 0x142bbd5f3: mov rsi, r9
    rsi = v3016;

    // 0x142bbd5f6: xor rsi, rdx
    rsi = v3432;

    // 0x142bbd5fd: mov rcx, rsi
    rcx = v3443;

    // 0x142bbd604: mov rdi, rsi
    rdi = v3443;

    // 0x142bbd60b: shr rdi, cl
    rdi = v3458;

    // 0x142bbd62c: mov rsi, r9
    rsi = v3016;

    // 0x142bbd62f: mov rbx, r9
    rbx = v3016;

    // 0x142bbd632: xor rsi, rdx
    rsi = v3493;

    // 0x142bbd639: mov rcx, rsi
    rcx = v3506;

    // 0x142bbd640: mov rax, rsi
    rax = v3506;

    // 0x142bbd647: shr rax, cl
    rax = v3521;

    // 0x142bbd654: mov r9, rdi
    r9 = v3489;

    // 0x142bbd661: mov rsi, rbx
    rsi = v3497;

    // 0x142bbd668: xor rsi, rdx
    rsi = v3555;

    // 0x142bbd66f: mov rcx, rsi
    rcx = v3577;

    // 0x142bbd676: mov rdi, rsi
    rdi = v3577;

    // 0x142bbd6b8: mov rsi, rbx
    rsi = v3497;

    // 0x142bbd6bb: xor rsi, rdx
    rsi = v3660;

    // 0x142bbd6c2: mov rcx, rsi
    rcx = v3671;

    // 0x142bbd6c9: mov rdi, rsi
    rdi = v3671;

    // 0x142bbd6ea: imul r8, qword ptr [r12 + 0x120]
    r8 = t12;

    // 0x142bbd718: mov rcx, rax
    rcx = v3782;

    // 0x142bbd72f: or r10, rcx
    r10 = v3789;

    // 0x142bbd739: or rax, r10
    rax = v3822;

    // 0x142bbd73c: or rax, rsi
    rax = v3753;

    // 0x142bbd749: imul rcx, rax
    rcx = v3854;

    // 0x142bbd75a: imul rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142bbd77d: mov r9, r8
    r9 = v3727;

    // 0x142bbd780: mov r13d, r9d
    r13 = t13;

    // 0x142bbd783: and r13d, ebx
    r13 = t14;

    // 0x142bbd786: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142bbd78e: lea esi, [rdi + r8]
    rsi = t15;

    // 0x142bbd792: and esi, ebx
    rsi = t16;

    // 0x142bbd794: lea r14d, [r8 + rdi]
    r14 = t17;

    // 0x142bbd798: add r14d, 0x18
    r14 = t18;

    // 0x142bbd79c: and r14d, ebx
    r14 = t19;

    // 0x142bbd79f: mov r8, rdi
    r8 = v3912;

    // 0x142bbd7a2: shr r8, 0x18
    r8 = t20;

    // 0x142bbd7a6: mov rax, r9
    rax = v3899;

    // 0x142bbd7b0: shr rax, 0x18
    rax = t21;

    // 0x142bbd7b4: mov edx, eax
    rdx = t22;

    // 0x142bbd7b6: and edx, ebx
    rdx = t23;

    // 0x142bbd7c2: seta r12b
    r12 = t24;

    // 0x142bbd7c6: add r8d, r12d
    r8 = t25;

    // 0x142bbd7c9: add eax, r8d
    rax = t26;

    // 0x142bbd7cc: mov ecx, eax
    rcx = t26;

    // 0x142bbd7ce: and ecx, ebx
    rcx = t27;

    // 0x142bbd7d7: setb r13b
    r13 = t28;

    // 0x142bbd7db: add eax, r13d
    rax = t29;

    // 0x142bbd7de: mov rsi, rax
    rsi = v4059;

    // 0x142bbd7e1: shl rsi, 0x18
    rsi = t30;

    // 0x142bbd7e5: or r14, rsi
    r14 = t31;

    // 0x142bbd7e8: shr rdi, 0x30
    rdi = t32;

    // 0x142bbd7ec: shr r9, 0x30
    r9 = t33;

    // 0x142bbd7f0: add r9d, edi
    r9 = t34;

    // 0x142bbd7f7: seta dil
    rdi = t35;

    // 0x142bbd804: sete cl
    rcx = t36;

    // 0x142bbd807: and ecx, r12d
    rcx = t37;

    // 0x142bbd80a: or ecx, edi
    rcx = t38;

    // 0x142bbd813: sete dl
    rdx = t39;

    // 0x142bbd816: and edx, r13d
    rdx = t40;

    // 0x142bbd819: add edx, r9d
    rdx = t41;

    // 0x142bbd81c: add edx, ecx
    rdx = t42;

    // 0x142bbd81e: shl rdx, 0x30
    rdx = t43;

    // 0x142bbd82c: and r14, rax
    r14 = t44;

    // 0x142bbd836: sub r14, r8
    r14 = t45;

    // 0x142bbd839: add r14, rdx
    r14 = t46;

    // 0x142bbd846: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2818;

    // 0x142bbd84d: mov r9, qword ptr [rbp - 0x70]
    r9 = v2673;

    // 0x142bbd851: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2390;

    // 0x142bbd858: mov rax, rdx
    rax = v4244;

    // 0x142bbd85b: mov r13, rdx
    r13 = v4244;

    // 0x142bbd885: mov r12, qword ptr [r9 + 0xa8]
    r12 = v2315;

    // 0x142bbd88c: mov rdx, r12
    rdx = v4296;

    // 0x142bbd8b0: mov rdx, rsi
    rdx = v4233;

    // 0x142bbd8e6: imul r14, r11
    r14 = v4223;

    // 0x142bbd8ea: mov r8, rdi
    r8 = v4279;

    // 0x142bbd8ed: imul r8, r11
    r8 = v4396;

    // 0x142bbd8f1: mov rdi, rsi
    rdi = v4349;

    // 0x142bbd8f4: imul rdi, r11
    rdi = v4402;

    // 0x142bbd8f8: imul rax, r11
    rax = v4384;

    // 0x142bbd8fc: add r14, r10
    r14 = t47;

    // 0x142bbd902: mov rsi, r9
    rsi = v4320;

    // 0x142bbd905: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4428;

    // 0x142bbd90d: mov r9, rax
    r9 = v4434;

    // 0x142bbd953: imul rcx, qword ptr [rbp - 0x28]
    rcx = t48;

    // 0x142bbd958: mov rdx, rcx
    rdx = v4506;

    // 0x142bbd965: and rdx, r12
    rdx = t49;

    // 0x142bbd968: lea rax, [r10 + rcx]
    rax = v4506;

    // 0x142bbd96c: mov r11, r10
    r11 = v4500;

    // 0x142bbd976: and rax, r12
    rax = t50;

    // 0x142bbd979: mov r10, qword ptr [rbp - 0x18]
    r10 = v2881;

    // 0x142bbd97d: imul r14, r10
    r14 = v4412;

    // 0x142bbd981: imul r8, r10
    r8 = v4420;

    // 0x142bbd988: imul rdi, r10
    rdi = v4452;

    // 0x142bbd98c: imul r9, r10
    r9 = v4442;

    // 0x142bbd997: shr rcx, 0x27
    rcx = t51;

    // 0x142bbd99b: mov r10, r11
    r10 = v4523;

    // 0x142bbd9a5: adc r10d, ecx
    r10 = t52;

    // 0x142bbd9a8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x142bbd9ac: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x142bbd9b6: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x142bbd9c9: mov rcx, qword ptr [rdx + 0x88]
    rcx = v2058;

    // 0x142bbd9d7: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x142bbd9e5: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v2053;

    // 0x142bbda01: mov rcx, qword ptr [rdx + 0x158]
    rcx = v2059;

    // 0x142bbda0f: mov rcx, qword ptr [rbp - 8]
    rcx = v3254;

    // 0x142bbda18: shl r10, 0x27
    r10 = t53;

    // 0x142bbda1c: or r10, rax
    r10 = t54;

    // 0x142bbda29: mov rax, r10
    rax = v4730;

    // 0x142bbda2c: xor rax, r11
    rax = t55;

    // 0x142bbda2f: imul rax, r11
    rax = t56;

    // 0x142bbda33: mov rcx, rax
    rcx = v4748;

    // 0x142bbda36: shr rcx, 0x3c
    rcx = t57;

    // 0x142bbda3a: mov rdx, rax
    rdx = v4748;

    // 0x142bbda3d: shr rdx, 0x20
    rdx = t58;

    // 0x142bbda41: shr rdx, cl
    rdx = t59;

    // 0x142bbda44: xor rdx, rax
    rdx = t60;

    // 0x142bbda47: mov r12, rdx
    r12 = v4777;

    // 0x142bbda54: mov rbx, r10
    rbx = v4730;

    // 0x142bbda57: xor rbx, rdx
    rbx = t61;

    // 0x142bbda5a: imul rbx, rdx
    rbx = t62;

    // 0x142bbda5e: mov rcx, rbx
    rcx = v4797;

    // 0x142bbda61: shr rcx, 0x3c
    rcx = t63;

    // 0x142bbda65: mov rax, rbx
    rax = v4797;

    // 0x142bbda68: shr rax, 0x20
    rax = t64;

    // 0x142bbda6c: shr rax, cl
    rax = t65;

    // 0x142bbda6f: imul r12, r11
    r12 = t66;

    // 0x142bbda73: xor rax, rbx
    rax = t67;

    // 0x142bbda76: imul rax, rdx
    rax = t68;

    // 0x142bbda84: mov r11, r10
    r11 = v4730;

    // 0x142bbda87: xor r11, rdx
    r11 = t69;

    // 0x142bbda8a: imul r11, rdx
    r11 = t70;

    // 0x142bbda8e: mov rcx, r11
    rcx = v4852;

    // 0x142bbda91: shr rcx, 0x3c
    rcx = t71;

    // 0x142bbda95: mov rbx, r11
    rbx = v4852;

    // 0x142bbda98: shr rbx, 0x20
    rbx = t72;

    // 0x142bbda9c: shr rbx, cl
    rbx = t73;

    // 0x142bbda9f: xor rbx, r11
    rbx = t74;

    // 0x142bbdaa2: imul rbx, rdx
    rbx = t75;

    // 0x142bbdaa6: xor rbx, rax
    rbx = t76;

    // 0x142bbdab3: xor rcx, rbx
    rcx = t77;

    // 0x142bbdab6: mov r15, rcx
    r15 = v4901;

    // 0x142bbdaca: mov r11, r10
    r11 = v4730;

    // 0x142bbdacd: xor r11, rdx
    r11 = t78;

    // 0x142bbdad0: imul r11, rdx
    r11 = t79;

    // 0x142bbdad4: mov rcx, r11
    rcx = v4932;

    // 0x142bbdad7: shr rcx, 0x3c
    rcx = t80;

    // 0x142bbdadb: mov rbx, r11
    rbx = v4932;

    // 0x142bbdade: shr rbx, 0x20
    rbx = t81;

    // 0x142bbdae2: shr rbx, cl
    rbx = t82;

    // 0x142bbdae5: xor rbx, r11
    rbx = t83;

    // 0x142bbdae8: imul rbx, rdx
    rbx = t84;

    // 0x142bbdaec: xor rbx, rax
    rbx = t85;

    // 0x142bbdaf9: xor rcx, rbx
    rcx = t86;

    // 0x142bbdb03: xor r12, rax
    r12 = t87;

    // 0x142bbdb17: add r13, r12
    r13 = t88;

    // 0x142bbdb1c: or rcx, r15
    rcx = t89;

    // 0x142bbdb1f: sete bl
    rbx = t90;

    // 0x142bbdb2c: xor r10, rdx
    r10 = t91;

    // 0x142bbdb2f: imul r10, rdx
    r10 = t92;

    // 0x142bbdb33: mov rcx, r10
    rcx = v5052;

    // 0x142bbdb36: shr rcx, 0x3c
    rcx = t93;

    // 0x142bbdb3a: mov r11, r10
    r11 = v5052;

    // 0x142bbdb3d: shr r11, 0x20
    r11 = t94;

    // 0x142bbdb41: shr r11, cl
    r11 = t95;

    // 0x142bbdb44: xor r11, r10
    r11 = t96;

    // 0x142bbdb47: imul r11, rdx
    r11 = t97;

    // 0x142bbdb4b: xor r11, rax
    r11 = t98;

    // 0x142bbdb58: xor rax, r11
    rax = t99;

    // 0x142bbdb67: sete al
    rax = t100;

    // 0x142bbdb6a: and eax, ebx
    rax = t101;

    // 0x142bbdb6c: mov r15, rax
    r15 = v5124;

    // 0x142bbdb80: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4706;

    // 0x142bbdb87: mov rdx, r11
    rdx = v5146;

    // 0x142bbdb8a: xor rdx, r10
    rdx = t102;

    // 0x142bbdb8d: imul rdx, r10
    rdx = t103;

    // 0x142bbdb91: mov rcx, rdx
    rcx = v5157;

    // 0x142bbdb94: shr rcx, 0x3c
    rcx = t104;

    // 0x142bbdb98: mov rax, rdx
    rax = v5157;

    // 0x142bbdb9b: shr rax, 0x20
    rax = t105;

    // 0x142bbdb9f: shr rax, cl
    rax = t106;

    // 0x142bbdba2: xor rax, rdx
    rax = t107;

    // 0x142bbdbaf: mov rbx, r11
    rbx = v5146;

    // 0x142bbdbb2: mov r12, r11
    r12 = v5146;

    // 0x142bbdbb5: xor rbx, rdx
    rbx = t108;

    // 0x142bbdbb8: imul rbx, rdx
    rbx = t109;

    // 0x142bbdbbc: mov rcx, rbx
    rcx = v5206;

    // 0x142bbdbbf: shr rcx, 0x3c
    rcx = t110;

    // 0x142bbdbc3: mov r11, rbx
    r11 = v5206;

    // 0x142bbdbc6: shr r11, 0x20
    r11 = t111;

    // 0x142bbdbca: shr r11, cl
    r11 = t112;

    // 0x142bbdbcd: imul rax, r10
    rax = t113;

    // 0x142bbdbd1: xor r11, rbx
    r11 = t114;

    // 0x142bbdbd4: imul r11, rdx
    r11 = t115;

    // 0x142bbdbd8: xor r11, rax
    r11 = t116;

    // 0x142bbdbe5: mov r10, r12
    r10 = v5197;

    // 0x142bbdbe8: xor r10, rdx
    r10 = t117;

    // 0x142bbdbeb: imul r10, rdx
    r10 = t118;

    // 0x142bbdbef: mov rcx, r10
    rcx = v5268;

    // 0x142bbdbf2: shr rcx, 0x3c
    rcx = t119;

    // 0x142bbdbf6: mov rbx, r10
    rbx = v5268;

    // 0x142bbdbf9: shr rbx, 0x20
    rbx = t120;

    // 0x142bbdbfd: shr rbx, cl
    rbx = t121;

    // 0x142bbdc0a: xor rcx, r11
    rcx = t122;

    // 0x142bbdc0d: xor rbx, r10
    rbx = t123;

    // 0x142bbdc10: imul rbx, rdx
    rbx = t124;

    // 0x142bbdc14: xor rbx, rax
    rbx = t125;

    // 0x142bbdc21: xor rdx, rbx
    rdx = t126;

    // 0x142bbdc24: imul r13, r15
    r13 = t127;

    // 0x142bbdc2a: or rdx, rcx
    rdx = t128;

    // 0x142bbdc34: sete bl
    rbx = t129;

    // 0x142bbdc41: mov r10, r12
    r10 = v5197;

    // 0x142bbdc44: xor r10, rdx
    r10 = t130;

    // 0x142bbdc47: imul r10, rdx
    r10 = t131;

    // 0x142bbdc4b: mov rcx, r10
    rcx = v5375;

    // 0x142bbdc4e: shr rcx, 0x3c
    rcx = t132;

    // 0x142bbdc52: mov r11, r10
    r11 = v5375;

    // 0x142bbdc55: shr r11, 0x20
    r11 = t133;

    // 0x142bbdc59: shr r11, cl
    r11 = t134;

    // 0x142bbdc5c: xor r11, r10
    r11 = t135;

    // 0x142bbdc5f: imul r11, rdx
    r11 = t136;

    // 0x142bbdc63: xor r11, rax
    r11 = t137;

    // 0x142bbdc72: xor rcx, r11
    rcx = t138;

    // 0x142bbdc7c: sete al
    rax = t139;

    // 0x142bbdc7f: and eax, ebx
    rax = t140;

    // 0x142bbdc8b: mov rdx, r9
    rdx = v4721;

    // 0x142bbdc8e: xor rdx, rbx
    rdx = v5459;

    // 0x142bbdc95: mov rcx, rdx
    rcx = v5470;

    // 0x142bbdc9c: mov r11, rdx
    r11 = v5470;

    // 0x142bbdcb3: mov r12, r9
    r12 = v4721;

    // 0x142bbdcb6: xor r12, rdx
    r12 = v5506;

    // 0x142bbdcbd: mov rcx, r12
    rcx = v5517;

    // 0x142bbdcc4: mov r10, r12
    r10 = v5517;

    // 0x142bbdce6: mov rbx, r9
    rbx = v4721;

    // 0x142bbdce9: xor rbx, rdx
    rbx = v5568;

    // 0x142bbdcf0: mov rcx, rbx
    rcx = v5579;

    // 0x142bbdcf7: mov r12, rbx
    r12 = v5579;

    // 0x142bbdd0e: mov r11, rcx
    r11 = v5610;

    // 0x142bbdd38: or rcx, r11
    rcx = v5617;

    // 0x142bbdd48: mov r11, r9
    r11 = v4721;

    // 0x142bbdd4b: xor r11, rdx
    r11 = v5684;

    // 0x142bbdd52: mov rcx, r11
    rcx = v5695;

    // 0x142bbdd59: mov r12, r11
    r12 = v5695;

    // 0x142bbdd8b: or ecx, eax
    rcx = t141;

    // 0x142bbdd8d: mov rdx, rcx
    rdx = v5774;

    // 0x142bbdda1: xor r9, rax
    r9 = v5794;

    // 0x142bbdda8: mov rcx, r9
    rcx = v5803;

    // 0x142bbddaf: mov r11, r9
    r11 = v5803;

    // 0x142bbddca: mov rcx, r11
    rcx = v5843;

    // 0x142bbddcd: sub rcx, r13
    rcx = t142;

    // 0x142bbddda: add rax, rcx
    rax = t143;

    // 0x142bbdddd: imul rax, rdx
    rax = t144;

    // 0x142bbdde1: add rax, r13
    rax = t145;

    // 0x142bbddee: mov r10, qword ptr [rbp - 0x60]
    r10 = v3497;

    // 0x142bbddf2: mov rbx, r10
    rbx = v5895;

    // 0x142bbddf5: xor rbx, r9
    rbx = v5893;

    // 0x142bbddfc: mov rcx, rbx
    rcx = v5906;

    // 0x142bbde03: mov r11, rbx
    r11 = v5906;

    // 0x142bbde17: mov r12, r10
    r12 = v5895;

    // 0x142bbde1a: mov r15, r10
    r15 = v5895;

    // 0x142bbde1d: xor r12, rdx
    r12 = v5935;

    // 0x142bbde24: mov rcx, r12
    rcx = v5948;

    // 0x142bbde2b: mov r10, r12
    r10 = v5948;

    // 0x142bbde5d: mov r11, r15
    r11 = v5939;

    // 0x142bbde60: xor r11, rdx
    r11 = v6015;

    // 0x142bbde67: mov rcx, r11
    rcx = v6026;

    // 0x142bbde6e: mov rbx, r11
    rbx = v6026;

    // 0x142bbde99: mov rbx, r15
    rbx = v5939;

    // 0x142bbde9c: xor rbx, rdx
    rbx = v6082;

    // 0x142bbdea3: mov rcx, rbx
    rcx = v6093;

    // 0x142bbdeaa: mov r12, rbx
    r12 = v6093;

    // 0x142bbdece: mov r12, qword ptr [rbp - 0x10]
    r12 = v2818;

    // 0x142bbded5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2900;

    // 0x142bbdee9: sub r9, rax
    r9 = t146;

    // 0x142bbdeec: imul r9, rdx
    r9 = v6182;

    // 0x142bbdf1b: mov r8, r15
    r8 = v5939;

    // 0x142bbdf1e: xor r8, rdx
    r8 = v6238;

    // 0x142bbdf25: mov rcx, r8
    rcx = v6249;

    // 0x142bbdf2c: mov r14, r8
    r14 = v6249;

    // 0x142bbdf55: mov rcx, r14
    rcx = v6309;

    // 0x142bbdf58: sub rcx, rax
    rcx = t147;

    // 0x142bbdf5b: sub rcx, r9
    rcx = t148;

    // 0x142bbdf68: add rsi, rcx
    rsi = t149;

    // 0x142bbdf6f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4615;

    // 0x142bbdf76: lea rdx, [rax + rcx]
    rdx = t150;

    // 0x142bbdf7a: lea rcx, [r9 + rsi]
    rcx = v6190;

    // 0x142bbdf7e: add rdx, rcx
    rdx = t151;

    // 0x142bbdf81: add rcx, rax
    rcx = t152;

    // 0x142bbdf8e: sub rdi, rcx
    rdi = t153;

    // 0x142bbdf9b: mov r11, qword ptr [rbp - 0x38]
    r11 = v3024;

    // 0x142bbdf9f: xor r11, r8
    r11 = v6391;

    // 0x142bbdfa6: mov rcx, r11
    rcx = v6402;

    // 0x142bbdfad: mov r10, r11
    r10 = v6402;

    // 0x142bbdfc5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2881;

    // 0x142bbdfd3: imul rdi, rcx
    rdi = v6383;

    // 0x142bbdfd7: sub r10, rax
    r10 = t154;

    // 0x142bbdfda: sub r10, r9
    r10 = t155;

    // 0x142bbdfdd: sub r10, rsi
    r10 = v6483;

    // 0x142bbdfe0: sub r10, rdi
    r10 = t156;

    // 0x142bbdfed: add r8, r10
    r8 = t157;

    // 0x142bbdffa: mov r11, r15
    r11 = v5939;

    // 0x142bbdffd: xor r11, r10
    r11 = v6517;

    // 0x142bbe004: mov rcx, r11
    rcx = v6528;

    // 0x142bbe00b: mov rbx, r11
    rbx = v6528;

    // 0x142bbe027: mov rcx, rbx
    rcx = v6568;

    // 0x142bbe02a: sub rcx, rax
    rcx = t158;

    // 0x142bbe02d: sub rcx, r9
    rcx = t159;

    // 0x142bbe030: sub rcx, rsi
    rcx = v6596;

    // 0x142bbe033: add rdx, rdi
    rdx = t160;

    // 0x142bbe036: sub rcx, rdi
    rcx = t161;

    // 0x142bbe039: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3753;

    // 0x142bbe040: imul r8, r15
    r8 = v6509;

    // 0x142bbe044: add rdx, r8
    rdx = t162;

    // 0x142bbe047: sub rcx, r8
    rcx = t163;

    // 0x142bbe054: add rax, rcx
    rax = t164;

    // 0x142bbe057: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3782;

    // 0x142bbe062: add rax, rdx
    rax = v6634;

    // 0x142bbe069: mov edi, dword ptr [rbp - 0x40]
    rdi = t165;

    // 0x142bbe081: imul rdi, rax
    rdi = t166;

    // 0x142bbe08f: mov r10, rcx
    r10 = v6700;

    // 0x142bbe092: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x142bbe096: sub r10, rbx
    r10 = t167;

    // 0x142bbe099: add r9, r10
    r9 = v6706;

    // 0x142bbe09c: imul r9, qword ptr [rbp - 0xb8]
    r9 = t168;

    // 0x142bbe0a4: add rdi, r10
    rdi = t169;

    // 0x142bbe0a7: sub rdi, r9
    rdi = t170;

    // 0x142bbe0aa: imul rdi, qword ptr [rbp - 0x90]
    rdi = t171;

    // 0x142bbe0b2: mov rsi, r13
    rsi = v6291;

    // 0x142bbe0b5: mov r12, qword ptr [rbp - 0x80]
    r12 = v6162;

    // 0x142bbe0b9: or rsi, r12
    rsi = v6748;

    // 0x142bbe0bc: lea rdx, [r9 + rdi]
    rdx = t172;

    // 0x142bbe0c0: mov rax, rcx
    rax = v6700;

    // 0x142bbe0c3: sub rax, rdx
    rax = t173;

    // 0x142bbe0c6: imul rsi, rax
    rsi = v6761;

    // 0x142bbe0d4: imul r8, rbx
    r8 = t174;

    // 0x142bbe0d8: sub r8, r9
    r8 = t175;

    // 0x142bbe0db: sub r8, rdi
    r8 = t176;

    // 0x142bbe0de: sub r8, rsi
    r8 = t177;

    // 0x142bbe0e1: add r8, rcx
    r8 = t178;

    // 0x142bbe0e4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2818;

    // 0x142bbe0ee: mov r11, qword ptr [rbp - 8]
    r11 = v6223;

    // 0x142bbe0f5: add r11, r10
    r11 = v6706;

    // 0x142bbe0f8: sub r11, r9
    r11 = t179;

    // 0x142bbe0fb: sub r11, rdi
    r11 = t180;

    // 0x142bbe0fe: add rdx, rbx
    rdx = t181;

    // 0x142bbe101: sub r11, rsi
    r11 = t182;

    // 0x142bbe104: sub rax, rsi
    rax = t183;

    // 0x142bbe107: add rdx, rsi
    rdx = t184;

    // 0x142bbe10a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6458;

    // 0x142bbe10e: imul r8, rdi
    r8 = v6803;

    // 0x142bbe112: sub r11, r8
    r11 = t185;

    // 0x142bbe115: sub rax, r8
    rax = t186;

    // 0x142bbe118: add rdx, r8
    rdx = t187;

    // 0x142bbe11b: imul r11, r15
    r11 = v6899;

    // 0x142bbe11f: sub rax, r11
    rax = t188;

    // 0x142bbe122: add rdx, r11
    rdx = t189;

    // 0x142bbe12f: add rcx, rdx
    rcx = t190;

    // 0x142bbe132: mov rdx, r14
    rdx = v6660;

    // 0x142bbe139: add rcx, rax
    rcx = v6945;

    // 0x142bbe140: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3802;

    // 0x142bbe14c: mov r8, rdi
    r8 = v6893;

    // 0x142bbe15b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4628;

    // 0x142bbe162: imul r14, rcx
    r14 = t191;

    // 0x142bbe166: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6278;

    // 0x142bbe16d: sub rcx, rdi
    rcx = v7000;

    // 0x142bbe17d: or rax, r13
    rax = v7018;

    // 0x142bbe180: imul rax, rcx
    rax = v7008;

    // 0x142bbe184: add rax, rdi
    rax = v7043;

    // 0x142bbe187: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4680;

    // 0x142bbe18e: sub rcx, rax
    rcx = t192;

    // 0x142bbe191: imul rcx, r15
    rcx = v7057;

    // 0x142bbe195: sub r14, rax
    r14 = t193;

    // 0x142bbe198: add rax, rcx
    rax = t194;

    // 0x142bbe19b: sub r14, rcx
    r14 = t195;

    // 0x142bbe1a2: add r14, rax
    r14 = v7077;

    // 0x142bbe1a5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3325;

    // 0x142bbe1a9: or rcx, qword ptr [rbp - 0x48]
    rcx = v3385;

    // 0x142bbe1ad: mov rax, qword ptr [rbp - 0x78]
    rax = v3356;

    // 0x142bbe1b1: or rax, rcx
    rax = v7107;

    // 0x142bbe1b4: or rax, qword ptr [rbp - 0x188]
    rax = v3822;

    // 0x142bbe1bb: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3899;

    // 0x142bbe1c2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4654;

    // 0x142bbe1c9: sub rdx, rcx
    rdx = t196;

    // 0x142bbe1d0: add rax, rcx
    rax = v7130;

    // 0x142bbe1e4: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4667;

    // 0x142bbe1eb: imul rax, rsi
    rax = t197;

    // 0x142bbe1ef: mov r15, r12
    r15 = v6748;

    // 0x142bbe1f2: or r15, r8
    r15 = v7180;

    // 0x142bbe1f5: or r15, r13
    r15 = v7182;

    // 0x142bbe1f8: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5431;

    // 0x142bbe1ff: or rcx, qword ptr [rbp - 0x110]
    rcx = t198;

    // 0x142bbe206: setne cl
    rcx = t199;

    // 0x142bbe209: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5744;

    // 0x142bbe210: or rdi, qword ptr [rbp - 0xe8]
    rdi = v5610;

    // 0x142bbe219: or rdi, qword ptr [rbp - 0xf0]
    rdi = v5650;

    // 0x142bbe223: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5101;

    // 0x142bbe22a: or rdi, qword ptr [rbp - 0x120]
    rdi = t200;

    // 0x142bbe231: or rdi, qword ptr [rbp - 0x128]
    rdi = t201;

    // 0x142bbe238: setne bl
    rbx = t202;

    // 0x142bbe23b: and bl, cl
    rbx = t203;

    // 0x142bbe23d: movzx edi, bl
    rdi = t204;

    // 0x142bbe246: mov rcx, r15
    rcx = v7189;

    // 0x142bbe249: or rcx, rdi
    rcx = v7279;

    // 0x142bbe250: mov rdi, rcx
    rdi = v7281;

    // 0x142bbe253: mov rdx, rsi
    rdx = v7174;

    // 0x142bbe256: imul rdi, rsi
    rdi = v7174;

    // 0x142bbe26c: imul rcx, rdi
    rcx = t205;

    // 0x142bbe270: add rcx, rax
    rcx = t206;

    // 0x142bbe277: mov rsi, qword ptr [rbp - 8]
    rsi = v6223;

    // 0x142bbe27d: mov r12, qword ptr [rbp - 0x68]
    r12 = v4641;

    // 0x142bbe288: mov r9, rsi
    r9 = v7345;

    // 0x142bbe28f: imul r8, rdx
    r8 = t207;

    // 0x142bbe2ab: mov r11, r9
    r11 = v7360;

    // 0x142bbe2ae: mov rdx, r9
    rdx = v7360;

    // 0x142bbe2b5: mov rcx, r12
    rcx = v7349;

    // 0x142bbe2ed: or rax, rbx
    rax = v7526;

    // 0x142bbe30d: mov r8, qword ptr [rbp - 0x158]
    r8 = v4479;

    // 0x142bbe314: mov r13, qword ptr [rbp - 0x150]
    r13 = v4565;

    // 0x142bbe340: mov r11, qword ptr [rbp - 0x70]
    r11 = v2673;

    // 0x142bbe344: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6666;

    // 0x142bbe34b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6959;

    // 0x142bbe357: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7146;

    // 0x142bbe37b: mov rcx, qword ptr [rbp - 8]
    rcx = v7540;

    // 0x142bbe387: mov rdx, rcx
    rdx = v7798;

    // 0x142bbe397: add rax, qword ptr [rbp - 0x40]
    rax = v7372;

    // 0x142bbe3a5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7303;

    // 0x142bbe3a9: imul rsi, rcx
    rsi = t208;

    // 0x142bbe3b1: add rax, rsi
    rax = t209;

    // 0x142bbe3b4: add rax, rdx
    rax = v7840;

    // 0x142bbe3c1: imul rcx, qword ptr [rbp - 0x98]
    rcx = t210;

    // 0x142bbe3c9: add rcx, rsi
    rcx = t211;

    // 0x142bbe3cc: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3753;

    // 0x142bbe3d3: imul rax, r13
    rax = v7848;

    // 0x142bbe3d7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7326;

    // 0x142bbe3db: add rdx, rax
    rdx = t212;

    // 0x142bbe3de: sub rcx, rax
    rcx = t213;

    // 0x142bbe3e1: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3782;

    // 0x142bbe3ec: add rcx, rdx
    rcx = v7878;

    // 0x142bbe3f6: or r15, r10
    r15 = v7189;

    // 0x142bbe3fc: or r15, qword ptr [rbp - 0x58]
    r15 = v7926;

    // 0x142bbe413: add rax, qword ptr [rbp - 0xc8]
    rax = v4500;

    // 0x142bbe42b: imul rax, r15
    rax = v7969;

    // 0x142bbe43c: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v4680;

    // 0x142bbe44b: mov rax, qword ptr [rbp - 0x198]
    rax = v3870;

    // 0x142bbe463: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4693;

    // 0x142bbe472: add rax, rcx
    rax = v8015;

    // 0x142bbe47c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4706;

    // 0x142bbe483: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6210;

    // 0x142bbe48a: sub rdx, rcx
    rdx = t214;

    // 0x142bbe48d: imul rdx, r13
    rdx = v8048;

    // 0x142bbe49b: imul rax, rcx
    rax = t215;

    // 0x142bbe49f: add rcx, rdx
    rcx = t216;

    // 0x142bbe4a2: sub rax, rdx
    rax = t217;

    // 0x142bbe4a9: add rax, rcx
    rax = v8066;

    // 0x142bbe4b3: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v2805;

    // 0x142bbe4ba: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7281;

    // 0x142bbe4be: imul rdx, rsi
    rdx = v8105;

    // 0x142bbe4cc: mov rax, rdx
    rax = v8109;

    // 0x142bbe4cf: mov r8, rdx
    r8 = v8109;

    // 0x142bbe4d2: imul rax, rcx
    rax = t218;

    // 0x142bbe4d6: add rax, qword ptr [rbp - 0x1a8]
    rax = t219;

    // 0x142bbe4e1: imul rdx, rsi
    rdx = t220;

    // 0x142bbe4e5: add rdx, qword ptr [rbp - 0x88]
    rdx = v8133;

    // 0x142bbe4f6: imul r8, rdi
    r8 = t221;

    // 0x142bbe4fa: imul rsi, rcx
    rsi = t222;

    // 0x142bbe4fe: add rdx, r8
    rdx = t223;

    // 0x142bbe501: add rsi, r8
    rsi = t224;

    // 0x142bbe504: imul rdx, r13
    rdx = v8155;

    // 0x142bbe508: add rax, rdx
    rax = t225;

    // 0x142bbe50b: sub rsi, rdx
    rsi = t226;

    // 0x142bbe512: add rsi, rax
    rsi = v8175;

    // 0x142bbe526: add rcx, qword ptr [rbp - 0x178]
    rcx = t227;

    // 0x142bbe52d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5124;

    // 0x142bbe534: imul rcx, rbx
    rcx = t228;

    // 0x142bbe538: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5843;

    // 0x142bbe53f: sub rdx, rcx
    rdx = t229;

    // 0x142bbe54c: add rax, rdx
    rax = t230;

    // 0x142bbe54f: mov r14, qword ptr [rbp - 0x90]
    r14 = v5774;

    // 0x142bbe556: imul rax, r14
    rax = t231;

    // 0x142bbe55a: add rax, rcx
    rax = t232;

    // 0x142bbe567: sub rcx, rax
    rcx = t233;

    // 0x142bbe56a: mov r15, qword ptr [rbp - 0x80]
    r15 = v6162;

    // 0x142bbe56e: imul rcx, r15
    rcx = v8266;

    // 0x142bbe572: lea rdx, [rax + rcx]
    rdx = t234;

    // 0x142bbe576: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6309;

    // 0x142bbe57d: sub rdi, rdx
    rdi = t235;

    // 0x142bbe58a: add rsi, rdi
    rsi = t236;

    // 0x142bbe58d: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6291;

    // 0x142bbe598: add rcx, rsi
    rcx = v8276;

    // 0x142bbe5a5: sub r8, rcx
    r8 = t237;

    // 0x142bbe5a8: sub r8, rax
    r8 = t238;

    // 0x142bbe5ab: add rsi, rdx
    rsi = v8280;

    // 0x142bbe5ae: mov r12, qword ptr [rbp - 0x18]
    r12 = v6458;

    // 0x142bbe5b2: imul r8, r12
    r8 = v8326;

    // 0x142bbe5b6: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4615;

    // 0x142bbe5bd: add rsi, r8
    rsi = t239;

    // 0x142bbe5c0: add rsi, rdi
    rsi = t240;

    // 0x142bbe5cd: sub rdx, rsi
    rdx = t241;

    // 0x142bbe5d0: add rax, rdi
    rax = t242;

    // 0x142bbe5d3: add rax, rcx
    rax = t243;

    // 0x142bbe5d6: add rax, r8
    rax = t244;

    // 0x142bbe5e3: add rcx, rax
    rcx = t245;

    // 0x142bbe5ea: add rcx, rdx
    rcx = v8402;

    // 0x142bbe60c: mov rcx, r14
    rcx = v8250;

    // 0x142bbe60f: or rcx, rbx
    rcx = t246;

    // 0x142bbe61c: imul rax, rcx
    rax = t247;

    // 0x142bbe62a: imul rdx, rcx
    rdx = t248;

    // 0x142bbe638: add rcx, rdx
    rcx = t249;

    // 0x142bbe63b: imul rcx, r15
    rcx = v8485;

    // 0x142bbe63f: sub rdx, rcx
    rdx = t250;

    // 0x142bbe64c: add rsi, rdx
    rsi = t251;

    // 0x142bbe653: sub rdx, rsi
    rdx = v8497;

    // 0x142bbe660: add rdi, rdx
    rdi = t252;

    // 0x142bbe663: imul rdi, r12
    rdi = v8529;

    // 0x142bbe667: sub rdx, rdi
    rdx = t253;

    // 0x142bbe674: add r8, rdx
    r8 = t254;

    // 0x142bbe677: imul r8, r13
    r8 = v8551;

    // 0x142bbe67b: sub rdx, r8
    rdx = t255;

    // 0x142bbe688: add r9, rdx
    r9 = t256;

    // 0x142bbe68f: add rax, qword ptr [rbp - 0x190]
    rax = t257;

    // 0x142bbe696: add rax, rcx
    rax = t258;

    // 0x142bbe699: add rax, rsi
    rax = v8593;

    // 0x142bbe69c: add rax, rdi
    rax = t259;

    // 0x142bbe69f: add rax, r8
    rax = t260;

    // 0x142bbe6a2: add rax, r9
    rax = v8617;

    // 0x142bbe6af: add rcx, rax
    rcx = t261;

    // 0x142bbe6b2: add rcx, qword ptr [rbp - 0x20]
    rcx = t262;

    // 0x142bbe6b6: mov r12, r11
    r12 = v7672;

    // 0x142bbe6c0: pop rbp
    rbp = v2057;

    // 0x14041cf2b: mov rsp, r12
    rsp = v8651;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7687;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7097;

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
    rsi = v7711;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7900;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7950;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7985;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8000;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8025;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8086;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8195;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8685;

    // 0x14014ff7b: mov rax, rcx
    rax = v8679;

    // 0x14014ff88: mov r10, rsi
    r10 = v8813;

    // 0x14014ff8b: imul r10, r8
    r10 = t263;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8821;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t264;

    // 0x14014ff96: mov rcx, r10
    rcx = v8821;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t265;

    // 0x14014ff9d: shr rbx, cl
    rbx = t266;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8735;

    // 0x14014ffa3: xor rbx, r10
    rbx = t267;

    // 0x14014ffa6: imul rbx, r8
    rbx = t268;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t269;

    // 0x14014ffad: shl rax, 0x30
    rax = t270;

    // 0x14014ffb1: or rax, r9
    rax = t271;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t272;

    // 0x14014ffc9: neg rcx
    rcx = t273;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t274;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t275;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t276;

    // 0x14014fff8: imul rdx, rbx
    rdx = t277;

    // 0x140150003: sub r9, rdx
    r9 = t278;

    // 0x140150006: mov rdx, rax
    rdx = v8877;

    // 0x140150009: call r9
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

    // 0x1403da820: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140174d51: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140174d62: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bbd3c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bbd3d6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t363;
    *(uint8_t*)0x7fff001fee0e = t364;
    *(uint8_t*)0x7fff001fee0d = t365;
    *(uint8_t*)0x7fff001fee0c = t366;
    *(uint8_t*)0x7fff001fee0b = t367;
    *(uint8_t*)0x7fff001fee0a = t368;
    *(uint8_t*)0x7fff001fee09 = t369;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x142bbd3e2: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t370;
    *(uint8_t*)0x7fff001fec96 = t371;
    *(uint8_t*)0x7fff001fec95 = t372;
    *(uint8_t*)0x7fff001fec94 = t373;
    *(uint8_t*)0x7fff001fec93 = t374;
    *(uint8_t*)0x7fff001fec92 = t375;
    *(uint8_t*)0x7fff001fec91 = t376;
    *(uint64_t*)0x7fff001fec90 = v2805;

    // 0x142bbd3f1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x142bbd3ff: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb3f319c5a9170b79;

    // 0x142bbd413: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6a68235e0eab65e3;

    // 0x142bbd427: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6a68235e0eab65e4;

    // 0x142bbd43a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb3f319c5a9170b7a;

    // 0x142bbd444: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2900;

    // 0x142bbd456: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t377;
    *(uint8_t*)0x7fff001fedf6 = t378;
    *(uint8_t*)0x7fff001fedf5 = t379;
    *(uint8_t*)0x7fff001fedf4 = t380;
    *(uint8_t*)0x7fff001fedf3 = t381;
    *(uint8_t*)0x7fff001fedf2 = t382;
    *(uint8_t*)0x7fff001fedf1 = t383;
    *(uint64_t*)0x7fff001fedf0 = v2917;

    // 0x142bbd47b: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t384;
    *(uint8_t*)0x7fff001fec8e = t385;
    *(uint8_t*)0x7fff001fec8d = t386;
    *(uint8_t*)0x7fff001fec8c = t387;
    *(uint8_t*)0x7fff001fec8b = t388;
    *(uint8_t*)0x7fff001fec8a = t389;
    *(uint8_t*)0x7fff001fec89 = t390;
    *(uint64_t*)0x7fff001fec88 = v2952;

    // 0x142bbd494: cmp rsi, rax
    *(bytes<0>*)<sym> = t391;

    // 0x142bbd497: adc r15d, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x142bbd511: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3024;

    // 0x142bbd56f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t393;
    *(uint8_t*)0x7fff001fee2e = t394;
    *(uint8_t*)0x7fff001fee2d = t395;
    *(uint8_t*)0x7fff001fee2c = t396;
    *(uint8_t*)0x7fff001fee2b = t397;
    *(uint8_t*)0x7fff001fee2a = t398;
    *(uint8_t*)0x7fff001fee29 = t399;
    *(uint64_t*)0x7fff001fee28 = v3254;

    // 0x142bbd573: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x5a;
    *(uint8_t*)0x7fff001fecd6 = 0x4c;
    *(uint8_t*)0x7fff001fecd5 = 0xad;
    *(uint8_t*)0x7fff001fecd4 = 0xf5;
    *(uint8_t*)0x7fff001fecd3 = 0x59;
    *(uint8_t*)0x7fff001fecd2 = 0x78;
    *(uint8_t*)0x7fff001fecd1 = 0x86;
    *(uint64_t*)0x7fff001fecd0 = v3178;

    // 0x142bbd592: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bbd598: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3325;

    // 0x142bbd5b2: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3356;

    // 0x142bbd5c9: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3385;

    // 0x142bbd664: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3497;

    // 0x142bbd697: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0xbd;
    *(uint8_t*)0x7fff001fecee = 0xfd;
    *(uint8_t*)0x7fff001feced = 0x2c;
    *(uint8_t*)0x7fff001fecec = 0x51;
    *(uint8_t*)0x7fff001feceb = 0x65;
    *(uint8_t*)0x7fff001fecea = 0xd0;
    *(uint8_t*)0x7fff001fece9 = 0x34;
    *(uint64_t*)0x7fff001fece8 = v3553;

    // 0x142bbd6fc: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2881;

    // 0x142bbd703: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3753;

    // 0x142bbd71b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3782;

    // 0x142bbd725: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3802;

    // 0x142bbd732: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3822;

    // 0x142bbd763: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t400;
    *(uint8_t*)0x7fff001fec9e = t401;
    *(uint8_t*)0x7fff001fec9d = t402;
    *(uint8_t*)0x7fff001fec9c = t403;
    *(uint8_t*)0x7fff001fec9b = t404;
    *(uint8_t*)0x7fff001fec9a = t405;
    *(uint8_t*)0x7fff001fec99 = t406;
    *(uint64_t*)0x7fff001fec98 = v3870;

    // 0x142bbd780: mov r13d, r9d
    *(bytes<0>*)<sym> = t407;

    // 0x142bbd783: and r13d, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x142bbd78e: lea esi, [rdi + r8]
    *(bytes<0>*)<sym> = t409;

    // 0x142bbd792: and esi, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x142bbd794: lea r14d, [r8 + rdi]
    *(bytes<0>*)<sym> = t411;

    // 0x142bbd798: add r14d, 0x18
    *(bytes<0>*)<sym> = t412;

    // 0x142bbd79c: and r14d, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x142bbd7a9: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t414;
    *(uint8_t*)0x7fff001fecce = t415;
    *(uint8_t*)0x7fff001feccd = t416;
    *(uint8_t*)0x7fff001feccc = t417;
    *(uint8_t*)0x7fff001feccb = t418;
    *(uint8_t*)0x7fff001fecca = t419;
    *(uint8_t*)0x7fff001fecc9 = t420;
    *(uint64_t*)0x7fff001fecc8 = v3899;

    // 0x142bbd7b4: mov edx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x142bbd7b6: and edx, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x142bbd7b8: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x142bbd7bf: cmp r13d, esi
    *(bytes<0>*)<sym> = t423;

    // 0x142bbd7c6: add r8d, r12d
    *(bytes<0>*)<sym> = t424;

    // 0x142bbd7c9: add eax, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x142bbd7ce: and ecx, ebx
    *(bytes<0>*)<sym> = t426;

    // 0x142bbd7d3: cmp r14d, 0x18
    *(bytes<0>*)<sym> = t427;

    // 0x142bbd7db: add eax, r13d
    *(bytes<0>*)<sym> = t428;

    // 0x142bbd7f0: add r9d, edi
    *(bytes<0>*)<sym> = t429;

    // 0x142bbd7f5: cmp edx, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x142bbd7fd: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t431;

    // 0x142bbd807: and ecx, r12d
    *(bytes<0>*)<sym> = t432;

    // 0x142bbd80a: or ecx, edi
    *(bytes<0>*)<sym> = t433;

    // 0x142bbd80e: test eax, 0xffffff
    *(bytes<0>*)<sym> = t434;

    // 0x142bbd816: and edx, r13d
    *(bytes<0>*)<sym> = t435;

    // 0x142bbd819: add edx, r9d
    *(bytes<0>*)<sym> = t436;

    // 0x142bbd81c: add edx, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x142bbd85e: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x3d;
    *(uint64_t*)0x7fff001feca0 = v4244;

    // 0x142bbd933: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x14;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v4479;

    // 0x142bbd96f: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4500;

    // 0x142bbd990: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x2;
    *(uint64_t*)0x7fff001fece0 = v4565;

    // 0x142bbd9a2: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bbd9a5: adc r10d, ecx
    *(bytes<0>*)<sym> = t438;

    // 0x142bbd9af: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x2e;
    *(uint8_t*)0x7fff001fed66 = 0xb2;
    *(uint8_t*)0x7fff001fed65 = 0x2e;
    *(uint8_t*)0x7fff001fed64 = 0x8c;
    *(uint8_t*)0x7fff001fed63 = 0x29;
    *(uint8_t*)0x7fff001fed62 = 0xb8;
    *(uint8_t*)0x7fff001fed61 = 0x62;
    *(uint64_t*)0x7fff001fed60 = v4615;

    // 0x142bbd9ba: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t439;
    *(uint8_t*)0x7fff001fecfe = t440;
    *(uint8_t*)0x7fff001fecfd = t441;
    *(uint8_t*)0x7fff001fecfc = t442;
    *(uint8_t*)0x7fff001fecfb = t443;
    *(uint8_t*)0x7fff001fecfa = t444;
    *(uint8_t*)0x7fff001fecf9 = t445;
    *(uint64_t*)0x7fff001fecf8 = v4628;

    // 0x142bbd9c5: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4641;

    // 0x142bbd9d0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t446;
    *(uint8_t*)0x7fff001fecf6 = t447;
    *(uint8_t*)0x7fff001fecf5 = t448;
    *(uint8_t*)0x7fff001fecf4 = t449;
    *(uint8_t*)0x7fff001fecf3 = t450;
    *(uint8_t*)0x7fff001fecf2 = t451;
    *(uint8_t*)0x7fff001fecf1 = t452;
    *(uint64_t*)0x7fff001fecf0 = v4654;

    // 0x142bbd9de: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t453;
    *(uint8_t*)0x7fff001fed9e = t454;
    *(uint8_t*)0x7fff001fed9d = t455;
    *(uint8_t*)0x7fff001fed9c = t456;
    *(uint8_t*)0x7fff001fed9b = t457;
    *(uint8_t*)0x7fff001fed9a = t458;
    *(uint8_t*)0x7fff001fed99 = t459;
    *(uint64_t*)0x7fff001fed98 = v4667;

    // 0x142bbd9ec: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t460;
    *(uint8_t*)0x7fff001fed76 = t461;
    *(uint8_t*)0x7fff001fed75 = t462;
    *(uint8_t*)0x7fff001fed74 = t463;
    *(uint8_t*)0x7fff001fed73 = t464;
    *(uint8_t*)0x7fff001fed72 = t465;
    *(uint8_t*)0x7fff001fed71 = t466;
    *(uint64_t*)0x7fff001fed70 = v4680;

    // 0x142bbd9fa: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4693;

    // 0x142bbda08: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t467;
    *(uint8_t*)0x7fff001fed96 = t468;
    *(uint8_t*)0x7fff001fed95 = t469;
    *(uint8_t*)0x7fff001fed94 = t470;
    *(uint8_t*)0x7fff001fed93 = t471;
    *(uint8_t*)0x7fff001fed92 = t472;
    *(uint8_t*)0x7fff001fed91 = t473;
    *(uint64_t*)0x7fff001fed90 = v4706;

    // 0x142bbdab9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t474;
    *(uint8_t*)0x7fff001fed16 = t475;
    *(uint8_t*)0x7fff001fed15 = t476;
    *(uint8_t*)0x7fff001fed14 = t477;
    *(uint8_t*)0x7fff001fed13 = t478;
    *(uint8_t*)0x7fff001fed12 = t479;
    *(uint8_t*)0x7fff001fed11 = t480;
    *(uint64_t*)0x7fff001fed10 = v4901;

    // 0x142bbdafc: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t481;
    *(uint8_t*)0x7fff001fed0e = t482;
    *(uint8_t*)0x7fff001fed0d = t483;
    *(uint8_t*)0x7fff001fed0c = t484;
    *(uint8_t*)0x7fff001fed0b = t485;
    *(uint8_t*)0x7fff001fed0a = t486;
    *(uint8_t*)0x7fff001fed09 = t487;
    *(uint64_t*)0x7fff001fed08 = v4981;

    // 0x142bbdb06: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = t488;
    *(uint8_t*)0x7fff001fecbe = t489;
    *(uint8_t*)0x7fff001fecbd = t490;
    *(uint8_t*)0x7fff001fecbc = t491;
    *(uint8_t*)0x7fff001fecbb = t492;
    *(uint8_t*)0x7fff001fecba = t493;
    *(uint8_t*)0x7fff001fecb9 = t494;
    *(uint64_t*)0x7fff001fecb8 = v4999;

    // 0x142bbdb5b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t495;
    *(uint8_t*)0x7fff001fed1e = t496;
    *(uint8_t*)0x7fff001fed1d = t497;
    *(uint8_t*)0x7fff001fed1c = t498;
    *(uint8_t*)0x7fff001fed1b = t499;
    *(uint8_t*)0x7fff001fed1a = t500;
    *(uint8_t*)0x7fff001fed19 = t501;
    *(uint64_t*)0x7fff001fed18 = v5101;

    // 0x142bbdb6a: and eax, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x142bbdb6f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t503;
    *(uint8_t*)0x7fff001fed7e = t504;
    *(uint8_t*)0x7fff001fed7d = t505;
    *(uint8_t*)0x7fff001fed7c = t506;
    *(uint8_t*)0x7fff001fed7b = t507;
    *(uint8_t*)0x7fff001fed7a = t508;
    *(uint8_t*)0x7fff001fed79 = t509;
    *(uint64_t*)0x7fff001fed78 = v5124;

    // 0x142bbdc2d: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t510;
    *(uint8_t*)0x7fff001fed26 = t511;
    *(uint8_t*)0x7fff001fed25 = t512;
    *(uint8_t*)0x7fff001fed24 = t513;
    *(uint8_t*)0x7fff001fed23 = t514;
    *(uint8_t*)0x7fff001fed22 = t515;
    *(uint8_t*)0x7fff001fed21 = t516;
    *(uint64_t*)0x7fff001fed20 = v5344;

    // 0x142bbdc75: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t517;
    *(uint8_t*)0x7fff001fed36 = t518;
    *(uint8_t*)0x7fff001fed35 = t519;
    *(uint8_t*)0x7fff001fed34 = t520;
    *(uint8_t*)0x7fff001fed33 = t521;
    *(uint8_t*)0x7fff001fed32 = t522;
    *(uint8_t*)0x7fff001fed31 = t523;
    *(uint64_t*)0x7fff001fed30 = v5431;

    // 0x142bbdc7f: and eax, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x142bbdd11: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5610;

    // 0x142bbdd2f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5650;

    // 0x142bbdd7a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5744;

    // 0x142bbdd8b: or ecx, eax
    *(bytes<0>*)<sym> = t525;

    // 0x142bbdd90: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t526;
    *(uint8_t*)0x7fff001feda6 = t527;
    *(uint8_t*)0x7fff001feda5 = t528;
    *(uint8_t*)0x7fff001feda4 = t529;
    *(uint8_t*)0x7fff001feda3 = t530;
    *(uint8_t*)0x7fff001feda2 = t531;
    *(uint8_t*)0x7fff001feda1 = t532;
    *(uint64_t*)0x7fff001feda0 = v5774;

    // 0x142bbddc3: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x46;
    *(uint8_t*)0x7fff001fed06 = 0x5d;
    *(uint8_t*)0x7fff001fed05 = 0xf;
    *(uint8_t*)0x7fff001fed04 = 0xd0;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xae;
    *(uint8_t*)0x7fff001fed01 = 0xe2;
    *(uint64_t*)0x7fff001fed00 = v5843;

    // 0x142bbdedb: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6162;

    // 0x142bbdefe: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6210;

    // 0x142bbdf09: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6223;

    // 0x142bbdf3a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6278;

    // 0x142bbdf4e: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0xe7;
    *(uint8_t*)0x7fff001fed2e = 0xce;
    *(uint8_t*)0x7fff001fed2d = 0x4b;
    *(uint8_t*)0x7fff001fed2c = 0x79;
    *(uint8_t*)0x7fff001fed2b = 0x54;
    *(uint8_t*)0x7fff001fed2a = 0xc5;
    *(uint8_t*)0x7fff001fed29 = 0xec;
    *(uint64_t*)0x7fff001fed28 = v6309;

    // 0x142bbdfcf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6458;

    // 0x142bbe023: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x7d;
    *(uint8_t*)0x7fff001fedfe = 0xd4;
    *(uint8_t*)0x7fff001fedfd = 0x6b;
    *(uint8_t*)0x7fff001fedfc = 0x39;
    *(uint8_t*)0x7fff001fedfb = 0x20;
    *(uint8_t*)0x7fff001fedfa = 0xae;
    *(uint8_t*)0x7fff001fedf9 = 0xdc;
    *(uint64_t*)0x7fff001fedf8 = v6568;

    // 0x142bbe065: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t533;
    *(uint8_t*)0x7fff001fee16 = t534;
    *(uint8_t*)0x7fff001fee15 = t535;
    *(uint8_t*)0x7fff001fee14 = t536;
    *(uint8_t*)0x7fff001fee13 = t537;
    *(uint8_t*)0x7fff001fee12 = t538;
    *(uint8_t*)0x7fff001fee11 = t539;
    *(uint64_t*)0x7fff001fee10 = v6666;

    // 0x142bbe069: mov edi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t540;

    // 0x142bbe13c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t541;
    *(uint8_t*)0x7fff001fee0e = t542;
    *(uint8_t*)0x7fff001fee0d = t543;
    *(uint8_t*)0x7fff001fee0c = t544;
    *(uint8_t*)0x7fff001fee0b = t545;
    *(uint8_t*)0x7fff001fee0a = t546;
    *(uint8_t*)0x7fff001fee09 = t547;
    *(uint64_t*)0x7fff001fee08 = v6959;

    // 0x142bbe176: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6291;

    // 0x142bbe1d3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t548;
    *(uint8_t*)0x7fff001fedbe = t549;
    *(uint8_t*)0x7fff001fedbd = t550;
    *(uint8_t*)0x7fff001fedbc = t551;
    *(uint8_t*)0x7fff001fedbb = t552;
    *(uint8_t*)0x7fff001fedba = t553;
    *(uint8_t*)0x7fff001fedb9 = t554;
    *(uint64_t*)0x7fff001fedb8 = v7146;

    // 0x142bbe23d: movzx edi, bl
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x142bbe242: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7261;

    // 0x142bbe24c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7281;

    // 0x142bbe25a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t557;
    *(uint8_t*)0x7fff001fedee = t558;
    *(uint8_t*)0x7fff001feded = t559;
    *(uint8_t*)0x7fff001fedec = t560;
    *(uint8_t*)0x7fff001fedeb = t561;
    *(uint8_t*)0x7fff001fedea = t562;
    *(uint8_t*)0x7fff001fede9 = t563;
    *(uint64_t*)0x7fff001fede8 = v7303;

    // 0x142bbe273: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t564;
    *(uint8_t*)0x7fff001fede6 = t565;
    *(uint8_t*)0x7fff001fede5 = t566;
    *(uint8_t*)0x7fff001fede4 = t567;
    *(uint8_t*)0x7fff001fede3 = t568;
    *(uint8_t*)0x7fff001fede2 = t569;
    *(uint8_t*)0x7fff001fede1 = t570;
    *(uint64_t*)0x7fff001fede0 = v7326;

    // 0x142bbe293: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t571;
    *(uint8_t*)0x7fff001fedf6 = t572;
    *(uint8_t*)0x7fff001fedf5 = t573;
    *(uint8_t*)0x7fff001fedf4 = t574;
    *(uint8_t*)0x7fff001fedf3 = t575;
    *(uint8_t*)0x7fff001fedf2 = t576;
    *(uint8_t*)0x7fff001fedf1 = t577;
    *(uint64_t*)0x7fff001fedf0 = v7372;

    // 0x142bbe2cc: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bbe2d4: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x142bbe2f4: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7540;

    // 0x142bbe2fc: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7558;

    // 0x142bbe307: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bbe31f: mov qword ptr [r13 + r12], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7602;

    // 0x142bbe32a: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bbe33d: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xffa00000;

    // 0x142bbe348: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t578;
    *(uint8_t*)0x7fff001fee46 = t579;
    *(uint8_t*)0x7fff001fee45 = t580;
    *(uint8_t*)0x7fff001fee44 = t581;
    *(uint8_t*)0x7fff001fee43 = t582;
    *(uint8_t*)0x7fff001fee42 = t583;
    *(uint8_t*)0x7fff001fee41 = t584;
    *(uint64_t*)0x7fff001fee40 = v7674;

    // 0x142bbe34f: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t585;
    *(uint8_t*)0x7fff001fee4e = t586;
    *(uint8_t*)0x7fff001fee4d = t587;
    *(uint8_t*)0x7fff001fee4c = t588;
    *(uint8_t*)0x7fff001fee4b = t589;
    *(uint8_t*)0x7fff001fee4a = t590;
    *(uint8_t*)0x7fff001fee49 = t591;
    *(uint64_t*)0x7fff001fee48 = v7687;

    // 0x142bbe353: mov qword ptr [r11 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t592;
    *(uint8_t*)0x7fff001fee76 = t593;
    *(uint8_t*)0x7fff001fee75 = t594;
    *(uint8_t*)0x7fff001fee74 = t595;
    *(uint8_t*)0x7fff001fee73 = t596;
    *(uint8_t*)0x7fff001fee72 = t597;
    *(uint8_t*)0x7fff001fee71 = t598;
    *(uint64_t*)0x7fff001fee70 = v7097;

    // 0x142bbe35b: mov qword ptr [r11 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t599;
    *(uint8_t*)0x7fff001feece = t600;
    *(uint8_t*)0x7fff001feecd = t601;
    *(uint8_t*)0x7fff001feecc = t602;
    *(uint8_t*)0x7fff001feecb = t603;
    *(uint8_t*)0x7fff001feeca = t604;
    *(uint8_t*)0x7fff001feec9 = t605;
    *(uint64_t*)0x7fff001feec8 = v7711;

    // 0x142bbe36b: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0xa00000;

    // 0x142bbe3ef: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t606;
    *(uint8_t*)0x7fff001fef2e = t607;
    *(uint8_t*)0x7fff001fef2d = t608;
    *(uint8_t*)0x7fff001fef2c = t609;
    *(uint8_t*)0x7fff001fef2b = t610;
    *(uint8_t*)0x7fff001fef2a = t611;
    *(uint8_t*)0x7fff001fef29 = t612;
    *(uint64_t*)0x7fff001fef28 = v7900;

    // 0x142bbe41a: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7950;

    // 0x142bbe444: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t613;
    *(uint8_t*)0x7fff001fef3e = t614;
    *(uint8_t*)0x7fff001fef3d = t615;
    *(uint8_t*)0x7fff001fef3c = t616;
    *(uint8_t*)0x7fff001fef3b = t617;
    *(uint8_t*)0x7fff001fef3a = t618;
    *(uint8_t*)0x7fff001fef39 = t619;
    *(uint64_t*)0x7fff001fef38 = v7985;

    // 0x142bbe452: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t620;
    *(uint8_t*)0x7fff001fef46 = t621;
    *(uint8_t*)0x7fff001fef45 = t622;
    *(uint8_t*)0x7fff001fef44 = t623;
    *(uint8_t*)0x7fff001fef43 = t624;
    *(uint8_t*)0x7fff001fef42 = t625;
    *(uint8_t*)0x7fff001fef41 = t626;
    *(uint64_t*)0x7fff001fef40 = v8000;

    // 0x142bbe475: mov qword ptr [r11 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8025;

    // 0x142bbe4ac: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t627;
    *(uint8_t*)0x7fff001fef9e = t628;
    *(uint8_t*)0x7fff001fef9d = t629;
    *(uint8_t*)0x7fff001fef9c = t630;
    *(uint8_t*)0x7fff001fef9b = t631;
    *(uint8_t*)0x7fff001fef9a = t632;
    *(uint8_t*)0x7fff001fef99 = t633;
    *(uint64_t*)0x7fff001fef98 = v8086;

    // 0x142bbe515: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t634;
    *(uint8_t*)0x7fff001fefb6 = t635;
    *(uint8_t*)0x7fff001fefb5 = t636;
    *(uint8_t*)0x7fff001fefb4 = t637;
    *(uint8_t*)0x7fff001fefb3 = t638;
    *(uint8_t*)0x7fff001fefb2 = t639;
    *(uint8_t*)0x7fff001fefb1 = t640;
    *(uint64_t*)0x7fff001fefb0 = v8195;

    // 0x142bbe5ed: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t641;
    *(uint8_t*)0x7fff001fefde = t642;
    *(uint8_t*)0x7fff001fefdd = t643;
    *(uint8_t*)0x7fff001fefdc = t644;
    *(uint8_t*)0x7fff001fefdb = t645;
    *(uint8_t*)0x7fff001fefda = t646;
    *(uint8_t*)0x7fff001fefd9 = t647;
    *(uint64_t*)0x7fff001fefd8 = v8414;

    // 0x142bbe605: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8443;

    // 0x14041cf2e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x14041cf33;

    // 0x14041cf3b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x14041cf3f;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t648;
    *(uint8_t*)0x7fff001feff6 = t649;
    *(uint8_t*)0x7fff001feff5 = t650;
    *(uint8_t*)0x7fff001feff4 = t651;
    *(uint8_t*)0x7fff001feff3 = t652;
    *(uint8_t*)0x7fff001feff2 = t653;
    *(uint8_t*)0x7fff001feff1 = t654;
    *(uint64_t*)0x7fff001feff0 = v8691;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t655;
    *(uint8_t*)0x7fff001fefee = t656;
    *(uint8_t*)0x7fff001fefed = t657;
    *(uint8_t*)0x7fff001fefec = t658;
    *(uint8_t*)0x7fff001fefeb = t659;
    *(uint8_t*)0x7fff001fefea = t660;
    *(uint8_t*)0x7fff001fefe9 = t661;
    *(uint64_t*)0x7fff001fefe8 = v8699;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t662;
    *(uint8_t*)0x7fff001fefe6 = t663;
    *(uint8_t*)0x7fff001fefe5 = t664;
    *(uint8_t*)0x7fff001fefe4 = t665;
    *(uint8_t*)0x7fff001fefe3 = t666;
    *(uint8_t*)0x7fff001fefe2 = t667;
    *(uint8_t*)0x7fff001fefe1 = t668;
    *(uint64_t*)0x7fff001fefe0 = v8731;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t669;
    *(uint8_t*)0x7fff001fefde = t670;
    *(uint8_t*)0x7fff001fefdd = t671;
    *(uint8_t*)0x7fff001fefdc = t672;
    *(uint8_t*)0x7fff001fefdb = t673;
    *(uint8_t*)0x7fff001fefda = t674;
    *(uint8_t*)0x7fff001fefd9 = t675;
    *(uint64_t*)0x7fff001fefd8 = v8729;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;
```
