# Devirtualized pseudocode — chain bdll_1803e6f24

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e6f24` |
| seed | `0xf71132c38fa0b9a2` |
| insns_emulated | `4000` |
| expected_insns | `1015` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1801f499d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2951 |
| raw mem_writes | 2781 |
| stmts after lifting | 5732 |
| constant-only writes before fold | 3670 |
| constant-only writes after fold  | 3670 |
| byte-stores coalesced | 210 |
| stmts killed by DCE | 2404 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x59d36600a92434c0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff0
   rip = 0x1801f49a1
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3697)
    t2 = zext<?>(v3700)
    t3 = zext<?>(v3717)
    t4 = zext<?>(v3720)
    t5 = (v3728 >> 0x15)
    t6 = zext<?>(v3737)
    t7 = zext<?>(v3740)
    t8 = zext<?>(v3765)
    t9 = zext<?>(v3768)
   t10 = (v3769 << 0x15)
   t11 = (v3721 | v3779)
   t12 = zext<?>(v3793)
   t13 = (v3801 >> 0x2a)
   t14 = zext<?>(v3810)
   t15 = zext<?>(v3813)
   t16 = zext<?>(v3829)
   t17 = zext<?>(v3832)
   t18 = (v3833 << 0x2a)
   t19 = (v3786 & v3850)
   t20 = (v3852 | v3843)
   t21 = zext<?>(v3866)
   t22 = (v3874 >> 0x3f)
   t23 = concat(extract<63:8>(v3867), (((~(v3885) & ~(v3889)) == 1) ? 0x1 : 0x0))
   t24 = ((extract<0:0>((v3859 >> 0x3f)) == 0) ? v3859 : (v3859 & (v3859 - 0x8000000000000000)))
   t25 = (v3894 + v3323)
   t26 = concat(extract<63:8>(v3867), ((((~(v3885) & ~(v3889)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3876)))
   t27 = zext<?>(v3912)
   t28 = (v3913 << 0x3f)
   t29 = (v3896 + v3915)
   t30 = (v3922 - v3628)
   t31 = zext<?>(v3991)
   t32 = zext<?>(v4027)
   t33 = zext<?>(v4043)
   t34 = (v4044 << 0x15)
   t35 = (v4028 | v4054)
   t36 = zext<?>(v4068)
   t37 = zext<?>(v4084)
   t38 = (v4085 << 0x2a)
   t39 = (v4061 & v4102)
   t40 = (v4104 | v4095)
   t41 = zext<?>(v4118)
   t42 = concat(extract<63:8>(v3814), (((~(v4128) & ~(v4132)) == 1) ? 0x1 : 0x0))
   t43 = concat(extract<63:8>(v3814), ((((~(v4128) & ~(v4132)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3876)))
   t44 = ((extract<0:0>((v4111 >> 0x3f)) == 0) ? v4111 : (v4111 & (v4111 - 0x8000000000000000)))
   t45 = (v4158 + v4146)
   t46 = zext<?>(v4175)
   t47 = (v4176 << 0x3f)
   t48 = (v4166 + v4178)
   t49 = zext<?>(v4293)
   t50 = zext<?>(v4296)
   t51 = (v4304 >> 0x15)
   t52 = concat(0x0, ((v4322 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4330)
   t54 = (v4339 << 0x15)
   t55 = (v4297 | v4341)
   t56 = (v4355 >> 0x2a)
   t57 = concat(0x0, ((v4376 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4380)
   t59 = zext<?>(v4388)
   t60 = zext<?>(v4397)
   t61 = (v4389 << 0x2a)
   t62 = (v4348 & v4102)
   t63 = (v4412 | v4405)
   t64 = (v4291 >> 0x3f)
   t65 = concat(extract<63:8>(v4398), ((v4438 == 1) ? 0x1 : 0x0))
   t66 = concat(0x0, (((v4322 == 1) ? 0x1 : 0x0) & ((v4438 == 1) ? 0x1 : 0x0)))
   t67 = concat(0x0, ((((v4322 == 1) ? 0x1 : 0x0) & ((v4438 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4426)))
   t68 = zext<?>(v4457)
   t69 = (v4458 << 0x3f)
   t70 = ((extract<0:0>((v4419 >> 0x3f)) == 0) ? v4419 : (v4419 & (v4419 - 0x8000000000000000)))
   t71 = (v4468 | v4460)
   t72 = (v5337 + v4470)
   t73 = (v3613 - v4470)
   t74 = (v5345 + v5355)
   t75 = (v5812 ^ v5808)
   t76 = (v5814 * v5808)
   t77 = (v5825 >> 0x3c)
   t78 = (v5834 >> 0x20)
   t79 = (v5836 >> (zext<64>(extract<7:0>(v5827)) & 0x3f))
   t80 = (v5843 ^ v5821)
   t81 = (v5859 ^ v5857)
   t82 = (v5861 * v5857)
   t83 = (v5872 >> 0x3c)
   t84 = (v5881 >> 0x20)
   t85 = (v5883 >> (zext<64>(extract<7:0>(v5874)) & 0x3f))
   t86 = (v5850 * v5808)
   t87 = (v5890 ^ v5868)
   t88 = (v5901 * v5857)
   t89 = (v5897 ^ v5908)
   t90 = (v5921 ^ v5919)
   t91 = (v5923 * v5919)
   t92 = (v5934 >> 0x3c)
   t93 = (v5943 >> 0x20)
   t94 = (v5945 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
   t95 = (v5959 ^ v5912)
   t96 = (v5952 ^ v5930)
   t97 = (v5968 * v5919)
   t98 = (v5975 ^ v5908)
   t99 = (v5986 ^ v5979)
  t100 = (v5988 | v5961)
  t101 = concat(0x0, ((v6076 == 1) ? 0x1 : 0x0))
  t102 = (v6082 ^ v6080)
  t103 = (v6084 * v6080)
  t104 = (v6095 >> 0x3c)
  t105 = (v6104 >> 0x20)
  t106 = (v6106 >> (zext<64>(extract<7:0>(v6097)) & 0x3f))
  t107 = (v6113 ^ v6091)
  t108 = (v6120 * v6080)
  t109 = (v6127 ^ v5908)
  t110 = concat(0x0, ((v6160 == 1) ? 0x1 : 0x0))
  t111 = (v6168 ^ v6166)
  t112 = (v6170 * v6166)
  t113 = (v6181 >> 0x3c)
  t114 = (v6190 >> 0x20)
  t115 = (v6192 >> (zext<64>(extract<7:0>(v6183)) & 0x3f))
  t116 = (v6199 ^ v6177)
  t117 = (v6226 * v6166)
  t118 = (v6233 ^ v5908)
  t119 = (v6049 + v6237)
  t120 = (v6265 + v6257)
  t121 = (v6291 ^ v6287)
  t122 = (v6293 * v6287)
  t123 = (v6304 >> 0x3c)
  t124 = (v6313 >> 0x20)
  t125 = (v6315 >> (zext<64>(extract<7:0>(v6306)) & 0x3f))
  t126 = (v6322 ^ v6300)
  t127 = (v6338 ^ v6336)
  t128 = (v6340 * v6336)
  t129 = (v6351 >> 0x3c)
  t130 = (v6360 >> 0x20)
  t131 = (v6362 >> (zext<64>(extract<7:0>(v6353)) & 0x3f))
  t132 = (v6329 * v6287)
  t133 = (v6369 ^ v6347)
  t134 = (v6380 * v6336)
  t135 = (v6376 ^ v6387)
  t136 = (v6400 ^ v6398)
  t137 = (v6402 * v6398)
  t138 = (v6413 >> 0x3c)
  t139 = (v6422 >> 0x20)
  t140 = (v6424 >> (zext<64>(extract<7:0>(v6415)) & 0x3f))
  t141 = (v6438 ^ v6391)
  t142 = (v6431 ^ v6409)
  t143 = (v6447 * v6398)
  t144 = (v6454 ^ v6387)
  t145 = (v6465 ^ v6458)
  t146 = (v6467 | v6440)
  t147 = concat(extract<63:8>(v6520), ((v6525 == 1) ? 0x1 : 0x0))
  t148 = (v6531 ^ v6529)
  t149 = (v6533 * v6529)
  t150 = (v6544 >> 0x3c)
  t151 = (v6553 >> 0x20)
  t152 = (v6555 >> (zext<64>(extract<7:0>(v6546)) & 0x3f))
  t153 = (v6562 ^ v6540)
  t154 = (v6569 * v6529)
  t155 = concat(extract<63:8>(v6520), 0x0)
  t156 = (v6576 ^ v6387)
  t157 = concat(0x0, ((v6609 == 1) ? 0x1 : 0x0))
  t158 = (v6289 ^ v6619)
  t159 = (v6621 * v6619)
  t160 = (v6632 >> 0x3c)
  t161 = (v6641 >> 0x20)
  t162 = (v6643 >> (zext<64>(extract<7:0>(v6634)) & 0x3f))
  t163 = (v6650 ^ v6628)
  t164 = (v6679 * v6619)
  t165 = (v6686 ^ v6387)
  t166 = (v6690 - v6697)
  t167 = (v6709 - v6019)
  t168 = (v6733 + v6725)
  t169 = (v7270 - v7262)
  t170 = (v7386 - v7388)
  t171 = (v7390 - v7379)
  t172 = (v7408 + v7406)
  t173 = (v7691 + v7683)
  t174 = (v7832 + v6237)
  t175 = concat(extract<63:8>(v8554), 0x1)
  t176 = (v10353 ^ v10351)
  t177 = (v10355 * v10351)
  t178 = (v10366 >> 0x3c)
  t179 = (v10375 >> 0x20)
  t180 = (v10377 >> (zext<64>(extract<7:0>(v10368)) & 0x3f))
  t181 = (v10384 ^ v10362)
  t182 = (v10400 ^ v10398)
  t183 = (v10402 * v10398)
  t184 = (v10413 >> 0x3c)
  t185 = (v10422 >> 0x20)
  t186 = (v10424 >> (zext<64>(extract<7:0>(v10415)) & 0x3f))
  t187 = (v10391 * v10351)
  t188 = (v10431 ^ v10409)
  t189 = (v10442 * v10398)
  t190 = (v10438 ^ v10449)
  t191 = (v10462 ^ v10460)
  t192 = (v10464 * v10460)
  t193 = (v10475 >> 0x3c)
  t194 = (v10484 >> 0x20)
  t195 = (v10486 >> (zext<64>(extract<7:0>(v10477)) & 0x3f))
  t196 = (v10500 ^ v10453)
  t197 = (v10493 ^ v10471)
  t198 = (v10509 * v10460)
  t199 = (v10516 ^ v10449)
  t200 = (v10527 ^ v10520)
  t201 = (v10529 | v10502)
  t202 = concat(0x0, ((v10583 == 1) ? 0x1 : 0x0))
  t203 = (v10589 ^ v10587)
  t204 = (v10591 * v10587)
  t205 = (v10602 >> 0x3c)
  t206 = (v10611 >> 0x20)
  t207 = (v10613 >> (zext<64>(extract<7:0>(v10604)) & 0x3f))
  t208 = (v10620 ^ v10598)
  t209 = (v10634 * v10587)
  t210 = (v10641 ^ v10449)
  t211 = concat(0x0, ((v10667 == 1) ? 0x1 : 0x0))
  t212 = (v9302 ^ v10671)
  t213 = (v10673 * v10671)
  t214 = (v10684 >> 0x3c)
  t215 = (v10693 >> 0x20)
  t216 = (v10695 >> (zext<64>(extract<7:0>(v10686)) & 0x3f))
  t217 = (v10702 ^ v10680)
  t218 = (v10731 * v10671)
  t219 = (v10738 ^ v10449)
  t220 = (v10765 + v10757)
  t221 = (v11210 ^ v11206)
  t222 = (v11212 * v11206)
  t223 = (v11223 >> 0x3c)
  t224 = (v11232 >> 0x20)
  t225 = (v11234 >> (zext<64>(extract<7:0>(v11225)) & 0x3f))
  t226 = (v11250 ^ v11248)
  t227 = (v11252 * v11248)
  t228 = (v11263 >> 0x3c)
  t229 = (v11272 >> 0x20)
  t230 = (v11274 >> (zext<64>(extract<7:0>(v11265)) & 0x3f))
  t231 = (v11241 ^ v11219)
  t232 = (v11288 * v11206)
  t233 = (v11281 ^ v11259)
  t234 = (v11299 * v11248)
  t235 = (v11295 ^ v11306)
  t236 = (v11317 ^ v11310)
  t237 = (v11328 ^ v11326)
  t238 = (v11330 * v11326)
  t239 = (v11341 >> 0x3c)
  t240 = (v11350 >> 0x20)
  t241 = (v11352 >> (zext<64>(extract<7:0>(v11343)) & 0x3f))
  t242 = (v11359 ^ v11337)
  t243 = (v11366 * v11326)
  t244 = (v11373 ^ v11306)
  t245 = (v11384 ^ v11377)
  t246 = (v11395 ^ v11393)
  t247 = (v11397 * v11393)
  t248 = (v11408 >> 0x3c)
  t249 = (v11417 >> 0x20)
  t250 = (v11419 >> (zext<64>(extract<7:0>(v11410)) & 0x3f))
  t251 = (v11386 | v11319)
  t252 = (v11426 ^ v11404)
  t253 = (v11440 * v11393)
  t254 = (v11447 ^ v11306)
  t255 = (v11458 ^ v11451)
  t256 = (v11460 | v11433)
  t257 = concat(0x0, ((v11542 == 1) ? 0x1 : 0x0))
  t258 = (v11208 ^ v11548)
  t259 = (v11550 * v11548)
  t260 = (v11561 >> 0x3c)
  t261 = (v11570 >> 0x20)
  t262 = (v11572 >> (zext<64>(extract<7:0>(v11563)) & 0x3f))
  t263 = (v11579 ^ v11557)
  t264 = (v11593 * v11548)
  t265 = (v11600 ^ v11306)
  t266 = (v11643 + v11635)
  t267 = zext<?>(v11869)
  t268 = zext<?>(v11874)
  t269 = zext<?>(v11884)
  t270 = zext<?>(v11887)
  t271 = zext<?>(v11895)
  t272 = zext<?>(v11904)
  t273 = zext<?>(v11913)
  t274 = zext<?>(v11921)
  t275 = zext<?>(v11930)
  t276 = zext<?>(v11939)
  t277 = zext<?>(v11948)
  t278 = (v11956 >> 0x18)
  t279 = zext<?>(v11965)
  t280 = zext<?>(v11968)
  t281 = (v11978 >> 0x17)
  t282 = zext<?>(v11987)
  t283 = concat(0x0, (((~(v12004) & ~(v12008)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v12020)
  t285 = zext<?>(v12031)
  t286 = zext<?>(v12040)
  t287 = (v12041 << 0x18)
  t288 = (v11949 | v12051)
  t289 = zext<?>(v12065)
  t290 = zext<?>(v12073)
  t291 = (v12081 >> 0x30)
  t292 = (v11867 >> 0x2f)
  t293 = zext<?>(v12097)
  t294 = concat(0x0, (((~(v12114) & ~(v12118)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v12139)
  t296 = zext<?>(v12147)
  t297 = concat(0x0, ((v12168 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v12172)
  t299 = zext<?>(v12180)
  t300 = zext<?>(v12188)
  t301 = concat(extract<63:16>(v12083), (extract<15:0>(v12083) + zext<?>(v12199)))
  t302 = zext<?>(v12241)
  t303 = (v12058 & v12250)
  t304 = zext<?>(v12259)
  t305 = (v12260 << 0x30)
  t306 = (v12277 + v12268)
  t307 = (v12418 * v12420)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2056)
  t323 = extract<55:48>(v2056)
  t324 = extract<47:40>(v2056)
  t325 = extract<39:32>(v2056)
  t326 = extract<31:24>(v2056)
  t327 = extract<23:16>(v2056)
  t328 = extract<15:8>(v2056)
  t329 = extract<63:56>(v2048)
  t330 = extract<55:48>(v2048)
  t331 = extract<47:40>(v2048)
  t332 = extract<39:32>(v2048)
  t333 = extract<31:24>(v2048)
  t334 = extract<23:16>(v2048)
  t335 = extract<15:8>(v2048)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<63:56>(v2055)
  t344 = extract<55:48>(v2055)
  t345 = extract<47:40>(v2055)
  t346 = extract<39:32>(v2055)
  t347 = extract<31:24>(v2055)
  t348 = extract<23:16>(v2055)
  t349 = extract<15:8>(v2055)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2247)
  t365 = extract<55:48>(v2247)
  t366 = extract<47:40>(v2247)
  t367 = extract<39:32>(v2247)
  t368 = extract<31:24>(v2247)
  t369 = extract<23:16>(v2247)
  t370 = extract<15:8>(v2247)
  t371 = extract<63:56>(v2058)
  t372 = extract<55:48>(v2058)
  t373 = extract<47:40>(v2058)
  t374 = extract<39:32>(v2058)
  t375 = extract<31:24>(v2058)
  t376 = extract<23:16>(v2058)
  t377 = extract<15:8>(v2058)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2057)
  t386 = extract<55:48>(v2057)
  t387 = extract<47:40>(v2057)
  t388 = extract<39:32>(v2057)
  t389 = extract<31:24>(v2057)
  t390 = extract<23:16>(v2057)
  t391 = extract<15:8>(v2057)
  t392 = extract<63:56>(v2805)
  t393 = extract<55:48>(v2805)
  t394 = extract<47:40>(v2805)
  t395 = extract<39:32>(v2805)
  t396 = extract<31:24>(v2805)
  t397 = extract<23:16>(v2805)
  t398 = extract<15:8>(v2805)
  t399 = extract<63:56>(v2831)
  t400 = extract<55:48>(v2831)
  t401 = extract<47:40>(v2831)
  t402 = extract<39:32>(v2831)
  t403 = extract<31:24>(v2831)
  t404 = extract<23:16>(v2831)
  t405 = extract<15:8>(v2831)
  t406 = extract<63:56>(v2844)
  t407 = extract<55:48>(v2844)
  t408 = extract<47:40>(v2844)
  t409 = extract<39:32>(v2844)
  t410 = extract<31:24>(v2844)
  t411 = extract<23:16>(v2844)
  t412 = extract<15:8>(v2844)
  t413 = extract<63:56>(v2930)
  t414 = extract<55:48>(v2930)
  t415 = extract<47:40>(v2930)
  t416 = extract<39:32>(v2930)
  t417 = extract<31:24>(v2930)
  t418 = extract<23:16>(v2930)
  t419 = extract<15:8>(v2930)
  t420 = extract<63:56>(v2974)
  t421 = extract<55:48>(v2974)
  t422 = extract<47:40>(v2974)
  t423 = extract<39:32>(v2974)
  t424 = extract<31:24>(v2974)
  t425 = extract<23:16>(v2974)
  t426 = extract<15:8>(v2974)
  t427 = extract<63:56>(v2987)
  t428 = extract<55:48>(v2987)
  t429 = extract<47:40>(v2987)
  t430 = extract<39:32>(v2987)
  t431 = extract<31:24>(v2987)
  t432 = extract<23:16>(v2987)
  t433 = extract<15:8>(v2987)
  t434 = extract<63:56>(v3013)
  t435 = extract<55:48>(v3013)
  t436 = extract<47:40>(v3013)
  t437 = extract<39:32>(v3013)
  t438 = extract<31:24>(v3013)
  t439 = extract<23:16>(v3013)
  t440 = extract<15:8>(v3013)
  t441 = extract<31:0>(v3695)
  t442 = (v3697 & 0x1fffff)
  t443 = extract<31:24>(v3700)
  t444 = extract<23:16>(v3700)
  t445 = extract<15:8>(v3700)
  t446 = extract<31:0>((0x30 + v3695))
  t447 = (v3717 & 0x1fffff)
  t448 = extract<31:0>(v3730)
  t449 = (v3737 & 0x1fffff)
  t450 = extract<31:24>(v3740)
  t451 = extract<23:16>(v3740)
  t452 = extract<15:8>(v3740)
  t453 = (v3720 - v3700)
  t454 = (v3765 + zext<?>(v3759))
  t455 = (v3768 & 0x1fffff)
  t456 = extract<31:0>(v3803)
  t457 = (v3810 & 0x1fffff)
  t458 = (v3793 - v3740)
  t459 = (v3829 + zext<?>(v3823))
  t460 = (v3832 & 0x1fffff)
  t461 = (v3813 - v3866)
  t462 = ((((~(v3885) & ~(v3889)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3876))
  t463 = zext<?>(v3911)
  t464 = extract<31:0>((0x38 + v3695))
  t465 = (v3991 & 0x1fffff)
  t466 = (v4027 - v3700)
  t467 = (extract<31:0>(v3730) + zext<?>(v4037))
  t468 = (v4043 & 0x1fffff)
  t469 = (v4068 - v3740)
  t470 = (extract<31:0>(v3803) + zext<?>(v4078))
  t471 = (v4084 & 0x1fffff)
  t472 = (v3813 - v4118)
  t473 = ((((~(v4128) & ~(v4132)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3876))
  t474 = zext<?>(v4174)
  t475 = extract<31:0>((0x30 + v4291))
  t476 = (v4293 & 0x1fffff)
  t477 = (v4296 - 0x30)
  t478 = (extract<31:0>(v4306) + extract<31:0>(v4328))
  t479 = (v4330 & 0x1fffff)
  t480 = (extract<31:0>(v4378) & extract<31:0>(v4328))
  t481 = (v4380 + extract<31:0>(v4357))
  t482 = (v4330 | v4388)
  t483 = (v4397 & 0x1fffff)
  t484 = ((((v4322 == 1) ? 0x1 : 0x0) & ((v4438 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4426))
  t485 = zext<?>(v4456)
  t486 = extract<63:56>((v3613 - v4470))
  t487 = extract<55:48>((v3613 - v4470))
  t488 = extract<47:40>((v3613 - v4470))
  t489 = extract<39:32>((v3613 - v4470))
  t490 = extract<31:24>((v3613 - v4470))
  t491 = extract<23:16>((v3613 - v4470))
  t492 = extract<15:8>((v3613 - v4470))
  t493 = (v6138 - v6145)
  t494 = extract<63:56>(v6237)
  t495 = extract<55:48>(v6237)
  t496 = extract<47:40>(v6237)
  t497 = extract<39:32>(v6237)
  t498 = extract<31:24>(v6237)
  t499 = extract<23:16>(v6237)
  t500 = extract<15:8>(v6237)
  t501 = (v6587 - v6594)
  t502 = extract<63:56>(v7840)
  t503 = extract<55:48>(v7840)
  t504 = extract<47:40>(v7840)
  t505 = extract<39:32>(v7840)
  t506 = extract<31:24>(v7840)
  t507 = extract<23:16>(v7840)
  t508 = extract<15:8>(v7840)
  t509 = extract<63:56>(v8023)
  t510 = extract<55:48>(v8023)
  t511 = extract<47:40>(v8023)
  t512 = extract<39:32>(v8023)
  t513 = extract<31:24>(v8023)
  t514 = extract<23:16>(v8023)
  t515 = extract<15:8>(v8023)
  t516 = extract<63:56>(v8027)
  t517 = extract<55:48>(v8027)
  t518 = extract<47:40>(v8027)
  t519 = extract<39:32>(v8027)
  t520 = extract<31:24>(v8027)
  t521 = extract<23:16>(v8027)
  t522 = extract<15:8>(v8027)
  t523 = extract<63:56>(v8047)
  t524 = extract<55:48>(v8047)
  t525 = extract<47:40>(v8047)
  t526 = extract<39:32>(v8047)
  t527 = extract<31:24>(v8047)
  t528 = extract<23:16>(v8047)
  t529 = extract<15:8>(v8047)
  t530 = extract<63:56>(v8043)
  t531 = extract<55:48>(v8043)
  t532 = extract<47:40>(v8043)
  t533 = extract<39:32>(v8043)
  t534 = extract<31:24>(v8043)
  t535 = extract<23:16>(v8043)
  t536 = extract<15:8>(v8043)
  t537 = extract<63:56>(v8001)
  t538 = extract<55:48>(v8001)
  t539 = extract<47:40>(v8001)
  t540 = extract<39:32>(v8001)
  t541 = extract<31:24>(v8001)
  t542 = extract<23:16>(v8001)
  t543 = extract<15:8>(v8001)
  t544 = extract<63:56>(v8057)
  t545 = extract<55:48>(v8057)
  t546 = extract<47:40>(v8057)
  t547 = extract<39:32>(v8057)
  t548 = extract<31:24>(v8057)
  t549 = extract<23:16>(v8057)
  t550 = extract<15:8>(v8057)
  t551 = extract<63:56>(v8035)
  t552 = extract<55:48>(v8035)
  t553 = extract<47:40>(v8035)
  t554 = extract<39:32>(v8035)
  t555 = extract<31:24>(v8035)
  t556 = extract<23:16>(v8035)
  t557 = extract<15:8>(v8035)
  t558 = extract<63:56>(v8347)
  t559 = extract<55:48>(v8347)
  t560 = extract<47:40>(v8347)
  t561 = extract<39:32>(v8347)
  t562 = extract<31:24>(v8347)
  t563 = extract<23:16>(v8347)
  t564 = extract<15:8>(v8347)
  t565 = extract<63:56>(v8341)
  t566 = extract<55:48>(v8341)
  t567 = extract<47:40>(v8341)
  t568 = extract<39:32>(v8341)
  t569 = extract<31:24>(v8341)
  t570 = extract<23:16>(v8341)
  t571 = extract<15:8>(v8341)
  t572 = extract<63:56>(v8362)
  t573 = extract<55:48>(v8362)
  t574 = extract<47:40>(v8362)
  t575 = extract<39:32>(v8362)
  t576 = extract<31:24>(v8362)
  t577 = extract<23:16>(v8362)
  t578 = extract<15:8>(v8362)
  t579 = extract<63:56>(v8359)
  t580 = extract<55:48>(v8359)
  t581 = extract<47:40>(v8359)
  t582 = extract<39:32>(v8359)
  t583 = extract<31:24>(v8359)
  t584 = extract<23:16>(v8359)
  t585 = extract<15:8>(v8359)
  t586 = extract<63:56>(v8554)
  t587 = extract<55:48>(v8554)
  t588 = extract<47:40>(v8554)
  t589 = extract<39:32>(v8554)
  t590 = extract<31:24>(v8554)
  t591 = extract<23:16>(v8554)
  t592 = extract<15:8>(v8554)
  t593 = extract<63:56>(v8350)
  t594 = extract<55:48>(v8350)
  t595 = extract<47:40>(v8350)
  t596 = extract<39:32>(v8350)
  t597 = extract<31:24>(v8350)
  t598 = extract<23:16>(v8350)
  t599 = extract<15:8>(v8350)
  t600 = extract<63:56>(v8356)
  t601 = extract<55:48>(v8356)
  t602 = extract<47:40>(v8356)
  t603 = extract<39:32>(v8356)
  t604 = extract<31:24>(v8356)
  t605 = extract<23:16>(v8356)
  t606 = extract<15:8>(v8356)
  t607 = extract<63:56>(v8344)
  t608 = extract<55:48>(v8344)
  t609 = extract<47:40>(v8344)
  t610 = extract<39:32>(v8344)
  t611 = extract<31:24>(v8344)
  t612 = extract<23:16>(v8344)
  t613 = extract<15:8>(v8344)
  t614 = extract<63:56>(v9112)
  t615 = extract<55:48>(v9112)
  t616 = extract<47:40>(v9112)
  t617 = extract<39:32>(v9112)
  t618 = extract<31:24>(v9112)
  t619 = extract<23:16>(v9112)
  t620 = extract<15:8>(v9112)
  t621 = extract<63:56>(v9289)
  t622 = extract<55:48>(v9289)
  t623 = extract<47:40>(v9289)
  t624 = extract<39:32>(v9289)
  t625 = extract<31:24>(v9289)
  t626 = extract<23:16>(v9289)
  t627 = extract<15:8>(v9289)
  t628 = extract<63:56>(v9304)
  t629 = extract<55:48>(v9304)
  t630 = extract<47:40>(v9304)
  t631 = extract<39:32>(v9304)
  t632 = extract<31:24>(v9304)
  t633 = extract<23:16>(v9304)
  t634 = extract<15:8>(v9304)
  t635 = extract<63:56>(v9317)
  t636 = extract<55:48>(v9317)
  t637 = extract<47:40>(v9317)
  t638 = extract<39:32>(v9317)
  t639 = extract<31:24>(v9317)
  t640 = extract<23:16>(v9317)
  t641 = extract<15:8>(v9317)
  t642 = (v10645 - v10652)
  t643 = extract<31:0>(v11867)
  t644 = (v11869 & 0xffffff)
  t645 = (v11884 & 0x4ff913)
  t646 = (v11887 + v11887)
  t647 = (0x4ff913 + extract<31:0>(v11867))
  t648 = (v11904 & 0xffffff)
  t649 = -(v11895)
  t650 = (v11921 + extract<31:0>(v11867))
  t651 = (v11930 + 0x4ff913)
  t652 = (v11939 & 0xffffff)
  t653 = extract<31:0>(v11958)
  t654 = (v11965 & 0xffffff)
  t655 = (extract<31:0>(v11980) & 0xff8d920a)
  t656 = (v11948 - v11913)
  t657 = (v11913 - v11874)
  t658 = ((extract<31:0>(v11958) + 0xffc6c905) + zext<?>(v12014))
  t659 = (v12020 - v11987)
  t660 = (v12031 - extract<31:0>(v12010))
  t661 = (v12040 & 0xffffff)
  t662 = (v12020 & 0xffffff)
  t663 = (extract<31:0>(v12090) & 0x446b)
  t664 = (v12065 - v12073)
  t665 = (v11987 | extract<31:0>(v12010))
  t666 = -(v12139)
  t667 = (v12147 & 0xffffff)
  t668 = (extract<31:0>(v12170) & extract<31:0>(v12010))
  t669 = (v12172 | extract<31:0>(v12120))
  t670 = (v12180 + v12097)
  t671 = (v12073 - v11968)
  t672 = (extract<31:0>(v12233) - v12188)
  t673 = (v12241 + 0x2235)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800c7f45: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c6b943: mov rbp, rsp
    rbp = v2770;

    // 0x180c6b94d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c6b955: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c6b95e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180c6b96a: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180c6b976: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180c6b982: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180c6b98a: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180c6b9c0: mov rcx, r13
    rcx = v2902;

    // 0x180c6b9d3: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180c6b9ea: add rax, rdx
    rax = v2947;

    // 0x180c6b9ed: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180c6b9fc: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180c6ba08: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180c6ba17: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180c6ba3b: mov rdi, rax
    rdi = v3028;

    // 0x180c6ba3e: xor rdi, rsi
    rdi = v3030;

    // 0x180c6ba45: mov rcx, rdi
    rcx = v3041;

    // 0x180c6ba4c: mov rdx, rdi
    rdx = v3041;

    // 0x180c6ba67: mov r8, rax
    r8 = v3028;

    // 0x180c6ba6a: xor r8, rdi
    r8 = v3081;

    // 0x180c6ba71: mov rcx, r8
    rcx = v3092;

    // 0x180c6ba78: mov rsi, r8
    rsi = v3092;

    // 0x180c6ba96: mov r8, rax
    r8 = v3028;

    // 0x180c6ba99: xor r8, rdi
    r8 = v3139;

    // 0x180c6baa0: mov rcx, r8
    rcx = v3150;

    // 0x180c6baa7: mov r9, r8
    r9 = v3150;

    // 0x180c6bae2: mov r8, rax
    r8 = v3028;

    // 0x180c6bae5: xor r8, rdi
    r8 = v3222;

    // 0x180c6baec: mov rcx, r8
    rcx = v3233;

    // 0x180c6baf3: mov r9, r8
    r9 = v3233;

    // 0x180c6bb21: mov r8, r10
    r8 = v2859;

    // 0x180c6bb35: mov r10, rdi
    r10 = v3313;

    // 0x180c6bb41: mov rdx, rax
    rdx = v3028;

    // 0x180c6bb48: mov r9, rax
    r9 = v3028;

    // 0x180c6bbee: imul r9, rax
    r9 = v3626;

    // 0x180c6bc1c: mov r8, qword ptr [rbp - 0x40]
    r8 = v2987;

    // 0x180c6bc20: mov eax, r8d
    rax = t1;

    // 0x180c6bc23: and eax, ecx
    rax = t2;

    // 0x180c6bc25: mov edx, eax
    rdx = t2;

    // 0x180c6bc2a: lea r14d, [r8 + 0x30]
    r14 = t3;

    // 0x180c6bc2e: and r14d, ecx
    r14 = t4;

    // 0x180c6bc31: mov r15, r8
    r15 = v3695;

    // 0x180c6bc34: shr r15, 0x15
    r15 = t5;

    // 0x180c6bc38: mov eax, r15d
    rax = t6;

    // 0x180c6bc3b: and eax, ecx
    rax = t7;

    // 0x180c6bc3d: mov ebx, eax
    rbx = t7;

    // 0x180c6bc45: mov eax, r15d
    rax = t8;

    // 0x180c6bc48: adc eax, 0
    rax = t9;

    // 0x180c6bc4b: mov esi, eax
    rsi = t9;

    // 0x180c6bc4d: shl rax, 0x15
    rax = t10;

    // 0x180c6bc51: or r14, rax
    r14 = t11;

    // 0x180c6bc54: and esi, ecx
    rsi = t12;

    // 0x180c6bc56: mov rdx, r8
    rdx = v3695;

    // 0x180c6bc59: shr rdx, 0x2a
    rdx = t13;

    // 0x180c6bc5d: mov eax, edx
    rax = t14;

    // 0x180c6bc5f: and eax, ecx
    rax = t15;

    // 0x180c6bc63: mov esi, edx
    rsi = t16;

    // 0x180c6bc65: adc esi, 0
    rsi = t17;

    // 0x180c6bc68: mov ebx, esi
    rbx = t17;

    // 0x180c6bc6a: shl rsi, 0x2a
    rsi = t18;

    // 0x180c6bc78: and r14, r12
    r14 = t19;

    // 0x180c6bc7b: or r14, rsi
    r14 = t20;

    // 0x180c6bc7e: and ebx, ecx
    rbx = t21;

    // 0x180c6bc80: mov r12, r8
    r12 = v3695;

    // 0x180c6bc83: shr r12, 0x3f
    r12 = t22;

    // 0x180c6bc89: seta bl
    rbx = t23;

    // 0x180c6bc8c: btr r14, 0x3f
    r14 = t24;

    // 0x180c6bc91: add r14, r10
    r14 = t25;

    // 0x180c6bc94: xor bl, r12b
    rbx = t26;

    // 0x180c6bc97: movzx r10d, bl
    r10 = t27;

    // 0x180c6bc9b: shl r10, 0x3f
    r10 = t28;

    // 0x180c6bc9f: add r14, r10
    r14 = t29;

    // 0x180c6bcba: sub r14, r9
    r14 = t30;

    // 0x180c6bcbd: sub r14, rdi
    r14 = v3959;

    // 0x180c6bcc3: add r9, rdi
    r9 = v3975;

    // 0x180c6bcc6: lea r11d, [r8 + 0x38]
    r11 = t31;

    // 0x180c6bcca: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3680;

    // 0x180c6bcf1: mov r13, qword ptr [rbp - 0x18]
    r13 = v2887;

    // 0x180c6bcf9: and r11d, ecx
    r11 = t32;

    // 0x180c6bd00: adc r15d, 0
    r15 = t33;

    // 0x180c6bd04: mov ebx, r15d
    rbx = t33;

    // 0x180c6bd07: shl r15, 0x15
    r15 = t34;

    // 0x180c6bd0b: or r11, r15
    r11 = t35;

    // 0x180c6bd0e: and ebx, ecx
    rbx = t36;

    // 0x180c6bd13: adc edx, 0
    rdx = t37;

    // 0x180c6bd16: mov ebx, edx
    rbx = t37;

    // 0x180c6bd18: shl rdx, 0x2a
    rdx = t38;

    // 0x180c6bd26: and r11, r15
    r11 = t39;

    // 0x180c6bd29: or r11, rdx
    r11 = t40;

    // 0x180c6bd2c: and ebx, ecx
    rbx = t41;

    // 0x180c6bd34: seta al
    rax = t42;

    // 0x180c6bd37: xor al, r12b
    rax = t43;

    // 0x180c6bd3a: btr r11, 0x3f
    r11 = t44;

    // 0x180c6bd3f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2857;

    // 0x180c6bd46: sub r8, r10
    r8 = v4150;

    // 0x180c6bd49: add r8, r11
    r8 = t45;

    // 0x180c6bd4c: movzx eax, al
    rax = t46;

    // 0x180c6bd4f: shl rax, 0x3f
    rax = t47;

    // 0x180c6bd53: add r8, rax
    r8 = t48;

    // 0x180c6bd59: add rdi, r10
    rdi = v4193;

    // 0x180c6bd60: add rdi, r8
    rdi = v4201;

    // 0x180c6bd94: mov rax, qword ptr [rbp - 0x10]
    rax = v2902;

    // 0x180c6bda3: mov r10, qword ptr [rbp - 0x30]
    r10 = v2930;

    // 0x180c6bda7: lea ebx, [r10 + 0x30]
    rbx = t49;

    // 0x180c6bdab: and ebx, ecx
    rbx = t50;

    // 0x180c6bdad: mov rdx, r10
    rdx = v4291;

    // 0x180c6bdb0: shr rdx, 0x15
    rdx = t51;

    // 0x180c6bdb9: setb al
    rax = t52;

    // 0x180c6bdbc: add edx, eax
    rdx = t53;

    // 0x180c6bdbe: mov rsi, rdx
    rsi = v4331;

    // 0x180c6bdc1: shl rsi, 0x15
    rsi = t54;

    // 0x180c6bdc5: or rbx, rsi
    rbx = t55;

    // 0x180c6bdc8: mov rsi, r10
    rsi = v4291;

    // 0x180c6bdcb: shr rsi, 0x2a
    rsi = t56;

    // 0x180c6bdd8: sete r8b
    r8 = t57;

    // 0x180c6bddc: and r8d, eax
    r8 = t58;

    // 0x180c6bddf: add r8d, esi
    r8 = t59;

    // 0x180c6bde2: or edx, r8d
    rdx = t60;

    // 0x180c6bde5: shl r8, 0x2a
    r8 = t61;

    // 0x180c6bde9: and rbx, r15
    rbx = t62;

    // 0x180c6bdec: or rbx, r8
    rbx = t63;

    // 0x180c6bdef: shr r10, 0x3f
    r10 = t64;

    // 0x180c6bdf9: sete dl
    rdx = t65;

    // 0x180c6bdfc: and al, dl
    rax = t66;

    // 0x180c6bdfe: xor al, r10b
    rax = t67;

    // 0x180c6be01: movzx eax, al
    rax = t68;

    // 0x180c6be04: shl rax, 0x3f
    rax = t69;

    // 0x180c6be08: btr rbx, 0x3f
    rbx = t70;

    // 0x180c6be0d: or rbx, rax
    rbx = t71;

    // 0x180c6be14: mov r10, r9
    r10 = v4134;

    // 0x180c6be24: mov r8, r9
    r8 = v4134;

    // 0x180c6be2f: mov r12, rdi
    r12 = v4223;

    // 0x180c6be32: mov r9, rdi
    r9 = v4223;

    // 0x180c6be5e: or rsi, rax
    rsi = v4633;

    // 0x180c6bed6: or rsi, r9
    rsi = v4838;

    // 0x180c6bed9: mov rax, qword ptr [rbp - 0x28]
    rax = v4134;

    // 0x180c6bee1: mov r9, qword ptr [rbp - 0x40]
    r9 = v4223;

    // 0x180c6bf2a: btr rsi, 0x3f
    rsi = v4845;

    // 0x180c6bf2f: or rsi, rax
    rsi = v4987;

    // 0x180c6bf3c: mov rdx, rsi
    rdx = v4997;

    // 0x180c6bf3f: mov r8, rsi
    r8 = v4997;

    // 0x180c6bf42: xor rdx, rax
    rdx = v5004;

    // 0x180c6bf49: mov rcx, rdx
    rcx = v5017;

    // 0x180c6bf50: mov rsi, rdx
    rsi = v5017;

    // 0x180c6bf61: mov rdi, rsi
    rdi = v5053;

    // 0x180c6bf6e: mov rdx, r8
    rdx = v5008;

    // 0x180c6bf71: xor rdx, rax
    rdx = v5059;

    // 0x180c6bf78: mov rcx, rdx
    rcx = v5070;

    // 0x180c6bf7f: mov rsi, rdx
    rsi = v5070;

    // 0x180c6bf93: mov r9, rdi
    r9 = v5057;

    // 0x180c6bfad: mov rsi, r8
    rsi = v5008;

    // 0x180c6bfb4: xor rsi, rax
    rsi = v5128;

    // 0x180c6bfbb: mov rcx, rsi
    rcx = v5150;

    // 0x180c6bfc2: mov rdi, rsi
    rdi = v5150;

    // 0x180c6bfec: or rcx, rdx
    rcx = v5121;

    // 0x180c6bffc: mov rsi, r8
    rsi = v5008;

    // 0x180c6bfff: xor rsi, rdx
    rsi = v5233;

    // 0x180c6c006: mov rcx, rsi
    rcx = v5244;

    // 0x180c6c00d: mov rdi, rsi
    rdi = v5244;

    // 0x180c6c03c: mov rax, qword ptr [rbp - 0x58]
    rax = v2857;

    // 0x180c6c040: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4247;

    // 0x180c6c047: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4276;

    // 0x180c6c04b: sub rsi, rdi
    rsi = v5327;

    // 0x180c6c04e: add rsi, rbx
    rsi = t72;

    // 0x180c6c051: mov rdx, qword ptr [rbp - 0x20]
    rdx = t73;

    // 0x180c6c055: imul rdx, rcx
    rdx = v5353;

    // 0x180c6c059: add rsi, rdx
    rsi = t74;

    // 0x180c6c05c: mov r8, rsi
    r8 = v5359;

    // 0x180c6c05f: mov rcx, qword ptr [rbp - 8]
    rcx = v4227;

    // 0x180c6c066: add rcx, rdi
    rcx = v5371;

    // 0x180c6c069: mov r12, rcx
    r12 = v5379;

    // 0x180c6c076: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4134;

    // 0x180c6c07a: mov rdx, rdi
    rdx = v5391;

    // 0x180c6c07d: xor rdx, rax
    rdx = v5389;

    // 0x180c6c084: mov rcx, rdx
    rcx = v5402;

    // 0x180c6c08b: mov rsi, rdx
    rsi = v5402;

    // 0x180c6c09a: add r12, r8
    r12 = v5387;

    // 0x180c6c0a4: mov r11, rsi
    r11 = v5450;

    // 0x180c6c0b1: mov rsi, rdi
    rsi = v5391;

    // 0x180c6c0b4: mov r9, rdi
    r9 = v5391;

    // 0x180c6c0b7: xor rsi, rdx
    rsi = v5456;

    // 0x180c6c0be: mov rcx, rsi
    rcx = v5469;

    // 0x180c6c0c5: mov rax, rsi
    rax = v5469;

    // 0x180c6c0d9: mov r8, r9
    r8 = v5460;

    // 0x180c6c0dc: mov r10, r9
    r10 = v5460;

    // 0x180c6c0df: xor r8, rdi
    r8 = v5498;

    // 0x180c6c0e6: mov rcx, r8
    rcx = v5511;

    // 0x180c6c0ed: mov r9, r8
    r9 = v5511;

    // 0x180c6c11f: mov rdi, r10
    rdi = v5502;

    // 0x180c6c122: xor rdi, rsi
    rdi = v5578;

    // 0x180c6c129: mov rcx, rdi
    rcx = v5589;

    // 0x180c6c130: mov r8, rdi
    r8 = v5589;

    // 0x180c6c148: mov rcx, r11
    rcx = v5629;

    // 0x180c6c185: mov r8, r10
    r8 = v5502;

    // 0x180c6c188: xor r8, rdi
    r8 = v5714;

    // 0x180c6c18f: mov rcx, r8
    rcx = v5725;

    // 0x180c6c196: mov r11, r8
    r11 = v5725;

    // 0x180c6c1d1: mov r13, qword ptr [rbp - 0x48]
    r13 = v3013;

    // 0x180c6c1d5: mov rax, r13
    rax = v5810;

    // 0x180c6c1d8: xor rax, rdi
    rax = t75;

    // 0x180c6c1db: imul rax, rdi
    rax = t76;

    // 0x180c6c1df: mov rcx, rax
    rcx = v5821;

    // 0x180c6c1e2: shr rcx, 0x3c
    rcx = t77;

    // 0x180c6c1e6: mov rsi, rax
    rsi = v5821;

    // 0x180c6c1e9: shr rsi, 0x20
    rsi = t78;

    // 0x180c6c1ed: shr rsi, cl
    rsi = t79;

    // 0x180c6c1f0: xor rsi, rax
    rsi = t80;

    // 0x180c6c1fd: mov r11, r13
    r11 = v5810;

    // 0x180c6c200: xor r11, r8
    r11 = t81;

    // 0x180c6c203: imul r11, r8
    r11 = t82;

    // 0x180c6c207: mov rcx, r11
    rcx = v5868;

    // 0x180c6c20a: shr rcx, 0x3c
    rcx = t83;

    // 0x180c6c20e: mov rax, r11
    rax = v5868;

    // 0x180c6c211: shr rax, 0x20
    rax = t84;

    // 0x180c6c215: shr rax, cl
    rax = t85;

    // 0x180c6c218: imul rsi, rdi
    rsi = t86;

    // 0x180c6c21c: xor rax, r11
    rax = t87;

    // 0x180c6c21f: imul rax, r8
    rax = t88;

    // 0x180c6c223: xor rsi, rax
    rsi = t89;

    // 0x180c6c230: mov r8, r13
    r8 = v5810;

    // 0x180c6c233: xor r8, rdi
    r8 = t90;

    // 0x180c6c236: imul r8, rdi
    r8 = t91;

    // 0x180c6c23a: mov rcx, r8
    rcx = v5930;

    // 0x180c6c23d: shr rcx, 0x3c
    rcx = t92;

    // 0x180c6c241: mov r11, r8
    r11 = v5930;

    // 0x180c6c244: shr r11, 0x20
    r11 = t93;

    // 0x180c6c248: shr r11, cl
    r11 = t94;

    // 0x180c6c255: xor rcx, rsi
    rcx = t95;

    // 0x180c6c258: xor r11, r8
    r11 = t96;

    // 0x180c6c25b: imul r11, rdi
    r11 = t97;

    // 0x180c6c25f: xor r11, rax
    r11 = t98;

    // 0x180c6c26c: xor rsi, r11
    rsi = t99;

    // 0x180c6c26f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3600;

    // 0x180c6c281: imul r15, rdx
    r15 = v5670;

    // 0x180c6c285: mov r10, qword ptr [rbp - 0x50]
    r10 = v2859;

    // 0x180c6c28c: mov r11, qword ptr [rbp - 0x18]
    r11 = v2887;

    // 0x180c6c29a: mov r14, qword ptr [rbp - 0x20]
    r14 = v5649;

    // 0x180c6c2b2: or rsi, rcx
    rsi = t100;

    // 0x180c6c2b5: sete bl
    rbx = t101;

    // 0x180c6c2c2: mov rdi, r13
    rdi = v5810;

    // 0x180c6c2c5: xor rdi, rsi
    rdi = t102;

    // 0x180c6c2c8: imul rdi, rsi
    rdi = t103;

    // 0x180c6c2cc: mov rcx, rdi
    rcx = v6091;

    // 0x180c6c2cf: shr rcx, 0x3c
    rcx = t104;

    // 0x180c6c2d3: mov r8, rdi
    r8 = v6091;

    // 0x180c6c2d6: shr r8, 0x20
    r8 = t105;

    // 0x180c6c2da: shr r8, cl
    r8 = t106;

    // 0x180c6c2dd: xor r8, rdi
    r8 = t107;

    // 0x180c6c2e0: imul r8, rsi
    r8 = t108;

    // 0x180c6c2e7: xor r8, rax
    r8 = t109;

    // 0x180c6c2f9: sete sil
    rsi = t110;

    // 0x180c6c2fd: mov rbx, rsi
    rbx = v6162;

    // 0x180c6c30a: mov rdi, r13
    rdi = v5810;

    // 0x180c6c30d: xor rdi, rsi
    rdi = t111;

    // 0x180c6c310: imul rdi, rsi
    rdi = t112;

    // 0x180c6c314: mov rcx, rdi
    rcx = v6177;

    // 0x180c6c317: shr rcx, 0x3c
    rcx = t113;

    // 0x180c6c31b: mov r8, rdi
    r8 = v6177;

    // 0x180c6c31e: shr r8, 0x20
    r8 = t114;

    // 0x180c6c322: shr r8, cl
    r8 = t115;

    // 0x180c6c32f: xor r8, rdi
    r8 = t116;

    // 0x180c6c332: imul r8, rsi
    r8 = t117;

    // 0x180c6c336: xor r8, rax
    r8 = t118;

    // 0x180c6c33d: lea rax, [r14 + r8]
    rax = t119;

    // 0x180c6c341: sub rax, rdx
    rax = v6255;

    // 0x180c6c34e: add r9, rax
    r9 = t120;

    // 0x180c6c355: add r9, rdx
    r9 = v6067;

    // 0x180c6c362: mov r13, qword ptr [rbp - 0x80]
    r13 = v2844;

    // 0x180c6c366: mov rdi, r13
    rdi = v6289;

    // 0x180c6c369: xor rdi, rdx
    rdi = t121;

    // 0x180c6c36c: imul rdi, rdx
    rdi = t122;

    // 0x180c6c370: mov rcx, rdi
    rcx = v6300;

    // 0x180c6c373: shr rcx, 0x3c
    rcx = t123;

    // 0x180c6c377: mov rax, rdi
    rax = v6300;

    // 0x180c6c37a: shr rax, 0x20
    rax = t124;

    // 0x180c6c37e: shr rax, cl
    rax = t125;

    // 0x180c6c381: xor rax, rdi
    rax = t126;

    // 0x180c6c38e: mov r11, r13
    r11 = v6289;

    // 0x180c6c391: xor r11, rdi
    r11 = t127;

    // 0x180c6c394: imul r11, rdi
    r11 = t128;

    // 0x180c6c398: mov rcx, r11
    rcx = v6347;

    // 0x180c6c39b: shr rcx, 0x3c
    rcx = t129;

    // 0x180c6c39f: mov r8, r11
    r8 = v6347;

    // 0x180c6c3a2: shr r8, 0x20
    r8 = t130;

    // 0x180c6c3a6: shr r8, cl
    r8 = t131;

    // 0x180c6c3a9: imul rax, rdx
    rax = t132;

    // 0x180c6c3ad: xor r8, r11
    r8 = t133;

    // 0x180c6c3b0: imul r8, rdi
    r8 = t134;

    // 0x180c6c3b4: xor rax, r8
    rax = t135;

    // 0x180c6c3c1: mov rdi, r13
    rdi = v6289;

    // 0x180c6c3c4: xor rdi, rdx
    rdi = t136;

    // 0x180c6c3c7: imul rdi, rdx
    rdi = t137;

    // 0x180c6c3cb: mov rcx, rdi
    rcx = v6409;

    // 0x180c6c3ce: shr rcx, 0x3c
    rcx = t138;

    // 0x180c6c3d2: mov r11, rdi
    r11 = v6409;

    // 0x180c6c3d5: shr r11, 0x20
    r11 = t139;

    // 0x180c6c3d9: shr r11, cl
    r11 = t140;

    // 0x180c6c3e6: xor rcx, rax
    rcx = t141;

    // 0x180c6c3e9: xor r11, rdi
    r11 = t142;

    // 0x180c6c3ec: imul r11, rdx
    r11 = t143;

    // 0x180c6c3f0: xor r11, r8
    r11 = t144;

    // 0x180c6c3fd: xor rdx, r11
    rdx = t145;

    // 0x180c6c403: mov r10, qword ptr [rbp - 0x38]
    r10 = v3680;

    // 0x180c6c40a: sub r14, r9
    r14 = v6049;

    // 0x180c6c428: or rdx, rcx
    rdx = t146;

    // 0x180c6c42b: sete dl
    rdx = t147;

    // 0x180c6c438: mov r11, r13
    r11 = v6289;

    // 0x180c6c43b: xor r11, rdi
    r11 = t148;

    // 0x180c6c43e: imul r11, rdi
    r11 = t149;

    // 0x180c6c442: mov rcx, r11
    rcx = v6540;

    // 0x180c6c445: shr rcx, 0x3c
    rcx = t150;

    // 0x180c6c449: mov rbx, r11
    rbx = v6540;

    // 0x180c6c44c: shr rbx, 0x20
    rbx = t151;

    // 0x180c6c450: shr rbx, cl
    rbx = t152;

    // 0x180c6c453: xor rbx, r11
    rbx = t153;

    // 0x180c6c456: imul rbx, rdi
    rbx = t154;

    // 0x180c6c45a: and dl, r10b
    rdx = t155;

    // 0x180c6c45d: xor rbx, r8
    rbx = t156;

    // 0x180c6c47e: sete r11b
    r11 = t157;

    // 0x180c6c482: mov rax, r11
    rax = v6615;

    // 0x180c6c48f: xor r13, rbx
    r13 = t158;

    // 0x180c6c492: imul r13, rbx
    r13 = t159;

    // 0x180c6c496: mov rcx, r13
    rcx = v6628;

    // 0x180c6c499: shr rcx, 0x3c
    rcx = t160;

    // 0x180c6c49d: mov r11, r13
    r11 = v6628;

    // 0x180c6c4a0: shr r11, 0x20
    r11 = t161;

    // 0x180c6c4a4: shr r11, cl
    r11 = t162;

    // 0x180c6c4ac: mov r12, rax
    r12 = v6659;

    // 0x180c6c4b3: xor r11, r13
    r11 = t163;

    // 0x180c6c4b6: imul r11, rbx
    r11 = t164;

    // 0x180c6c4ba: xor r11, r8
    r11 = t165;

    // 0x180c6c4bd: mov rax, qword ptr [rbp - 8]
    rax = v5629;

    // 0x180c6c4c1: sub r11, rax
    r11 = t166;

    // 0x180c6c4c4: mov rcx, r11
    rcx = v6699;

    // 0x180c6c4c7: sub rcx, r9
    rcx = v6707;

    // 0x180c6c4ca: sub rcx, r15
    rcx = t167;

    // 0x180c6c4cd: sub rcx, rsi
    rcx = v6717;

    // 0x180c6c4da: add rdx, rcx
    rdx = t168;

    // 0x180c6c4dd: mov r13, qword ptr [rbp - 0x30]
    r13 = v5305;

    // 0x180c6c4ee: mov r10, qword ptr [rbp - 0x60]
    r10 = v5008;

    // 0x180c6c4f2: xor r10, rbx
    r10 = v6752;

    // 0x180c6c4f9: mov rcx, r10
    rcx = v6763;

    // 0x180c6c500: mov r8, r10
    r8 = v6763;

    // 0x180c6c51f: sub r14, rsi
    r14 = v6814;

    // 0x180c6c522: sub r14, rdx
    r14 = v6822;

    // 0x180c6c532: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x180c6c541: add r15, r9
    r15 = v6863;

    // 0x180c6c544: add r15, rsi
    r15 = v6871;

    // 0x180c6c547: add r15, rdx
    r15 = v6879;

    // 0x180c6c557: mov r14, r13
    r14 = v6745;

    // 0x180c6c55e: add rax, rbx
    rax = v6897;

    // 0x180c6c561: mov rbx, rax
    rbx = v6911;

    // 0x180c6c568: mov r9, qword ptr [rbp - 0x70]
    r9 = v2805;

    // 0x180c6c56c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4223;

    // 0x180c6c570: sub r9, rcx
    r9 = v6932;

    // 0x180c6c573: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6208;

    // 0x180c6c577: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6029;

    // 0x180c6c57e: or rsi, r13
    rsi = v6946;

    // 0x180c6c581: mov rax, rsi
    rax = v6948;

    // 0x180c6c588: mov rdx, rdi
    rdx = v6613;

    // 0x180c6c58b: sub rdx, rcx
    rdx = v6961;

    // 0x180c6c58e: sub rdx, rax
    rdx = v6963;

    // 0x180c6c591: sub r9, rax
    r9 = v6936;

    // 0x180c6c594: add rax, rcx
    rax = v6934;

    // 0x180c6c597: mov r12, qword ptr [rbp - 0x98]
    r12 = v6503;

    // 0x180c6c5a2: add rax, rdx
    rax = v6997;

    // 0x180c6c5a5: sub r9, rdx
    r9 = v6979;

    // 0x180c6c5a8: mov r10, r14
    r10 = v6905;

    // 0x180c6c5ab: mov r15, qword ptr [rbp - 0x48]
    r15 = v6659;

    // 0x180c6c5af: or r10, r15
    r10 = v7019;

    // 0x180c6c5ba: add r9, rax
    r9 = v7001;

    // 0x180c6c5bd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x180c6c5cb: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2831;

    // 0x180c6c5d2: sub r9, rdi
    r9 = v7075;

    // 0x180c6c5d5: mov rdx, rsi
    rdx = v6948;

    // 0x180c6c5e6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4134;

    // 0x180c6c5ee: add rdi, rdx
    rdi = v7087;

    // 0x180c6c5f1: sub rax, rdi
    rax = v7095;

    // 0x180c6c5f8: add rdx, rax
    rdx = v7115;

    // 0x180c6c5fb: sub r9, rdx
    r9 = v7077;

    // 0x180c6c5fe: mov rdx, rbx
    rdx = v7093;

    // 0x180c6c601: sub rdx, rdi
    rdx = v7135;

    // 0x180c6c604: sub rdx, rax
    rdx = v7137;

    // 0x180c6c607: add rax, rdi
    rax = v7099;

    // 0x180c6c60e: sub r9, rdx
    r9 = v7127;

    // 0x180c6c611: add rax, rdx
    rax = v7161;

    // 0x180c6c61c: add rax, r9
    rax = v7181;

    // 0x180c6c623: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3940;

    // 0x180c6c62a: sub rdx, rbx
    rdx = v7215;

    // 0x180c6c63a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5701;

    // 0x180c6c644: or r9, qword ptr [rbp - 0x90]
    r9 = v3600;

    // 0x180c6c64b: imul r9, rdx
    r9 = v7217;

    // 0x180c6c64f: add r9, rbx
    r9 = v7258;

    // 0x180c6c652: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2844;

    // 0x180c6c656: sub rdx, r9
    rdx = t169;

    // 0x180c6c659: mov rax, r12
    rax = v6995;

    // 0x180c6c65c: or rax, r15
    rax = v7019;

    // 0x180c6c65f: or rax, rsi
    rax = v6948;

    // 0x180c6c666: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4223;

    // 0x180c6c66d: sub rdi, rsi
    rdi = v7302;

    // 0x180c6c670: sub rdx, rsi
    rdx = v7272;

    // 0x180c6c673: add rsi, r9
    rsi = v7262;

    // 0x180c6c67a: sub rdx, rdi
    rdx = v7318;

    // 0x180c6c67d: add rsi, rdi
    rsi = v7326;

    // 0x180c6c684: add rsi, rdx
    rsi = v7346;

    // 0x180c6c69c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2974;

    // 0x180c6c6a3: mov r9, qword ptr [rbp - 0x58]
    r9 = v2857;

    // 0x180c6c6a7: sub rsi, r9
    rsi = t170;

    // 0x180c6c6aa: sub rsi, rdx
    rsi = t171;

    // 0x180c6c6ad: mov rdi, rsi
    rdi = v7398;

    // 0x180c6c6ba: add rsi, rdi
    rsi = t172;

    // 0x180c6c6bd: or rax, r14
    rax = v6905;

    // 0x180c6c6d4: add rsi, rax
    rsi = v7439;

    // 0x180c6c6f0: mov r15, qword ptr [rbp - 0x20]
    r15 = v5649;

    // 0x180c6c6f4: sub r15, rdx
    r15 = v7480;

    // 0x180c6c6f7: mov rsi, r15
    rsi = v7482;

    // 0x180c6c715: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7510;

    // 0x180c6c72b: mov rax, qword ptr [rbp - 0x18]
    rax = v6208;

    // 0x180c6c733: sub rdi, rsi
    rdi = v7512;

    // 0x180c6c747: sub r15, rcx
    r15 = v7482;

    // 0x180c6c75b: sub rdi, r10
    rdi = v7536;

    // 0x180c6c76f: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3000;

    // 0x180c6c788: add r13, r14
    r13 = v7602;

    // 0x180c6c7a7: add r14, rax
    r14 = v7624;

    // 0x180c6c7af: add r14, r13
    r14 = v7614;

    // 0x180c6c7b2: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x180c6c7c1: add rcx, rdx
    rcx = v7476;

    // 0x180c6c7c4: sub r11, rcx
    r11 = v6699;

    // 0x180c6c7c7: sub r11, r9
    r11 = v7675;

    // 0x180c6c7d4: add rax, r11
    rax = t173;

    // 0x180c6c7d7: mov r14, qword ptr [rbp - 0x48]
    r14 = v6659;

    // 0x180c6c7df: mov rdx, r15
    rdx = v7558;

    // 0x180c6c7e2: sub rdx, r9
    rdx = v7707;

    // 0x180c6c7e5: sub rdx, rax
    rdx = v7709;

    // 0x180c6c7e8: mov r11, rdx
    r11 = v7717;

    // 0x180c6c7fb: add rcx, qword ptr [rbp - 0x60]
    rcx = v6850;

    // 0x180c6c7ff: add rcx, r9
    rcx = v7745;

    // 0x180c6c802: add rcx, rax
    rcx = v7753;

    // 0x180c6c812: mov r8, qword ptr [rbp - 0x30]
    r8 = v6905;

    // 0x180c6c81a: add rax, rdx
    rax = v7771;

    // 0x180c6c857: add rax, qword ptr [rbp - 0x68]
    rax = t174;

    // 0x180c6c86d: imul rax, qword ptr [rbp - 0x10]
    rax = v7859;

    // 0x180c6c879: sub rdi, rbx
    rdi = v7580;

    // 0x180c6c88d: sub rdi, rcx
    rdi = v7873;

    // 0x180c6c8a1: add rsi, rax
    rsi = v7865;

    // 0x180c6c8a4: add rsi, r10
    rsi = v7917;

    // 0x180c6c8a7: add rsi, rbx
    rsi = v7925;

    // 0x180c6c8aa: add rsi, rcx
    rsi = v7933;

    // 0x180c6c8ad: add rsi, rdx
    rsi = v7941;

    // 0x180c6c8c8: pop rbp
    rbp = v2057;

    // 0x18039bf06: mov rsp, r12
    rsp = v7654;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7043;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7196;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7358;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7447;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7646;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180002790: mov rbx, r8
    rbx = v8007;

    // 0x180002793: mov rdi, rcx
    rdi = v8015;

    // 0x1800027a0: mov r8, rcx
    r8 = v8015;

    // 0x1800027a7: mov r13, r8
    r13 = v8191;

    // 0x1800027ae: mov rcx, r8
    rcx = v8191;

    // 0x1800027b8: xor r13, r8
    r13 = v8213;

    // 0x1800027bf: xor r13, rdi
    r13 = v8227;

    // 0x1800027de: xor r15, rax
    r15 = v8246;

    // 0x180002965: mov rdi, r9
    rdi = v8029;

    // 0x180002974: mov rcx, rdi
    rcx = v8264;

    // 0x180002977: mov r8, rbx
    r8 = v8183;

    // 0x180291f30: mov rax, rcx
    rax = v8286;

    // 0x180002987: pop rbx
    rbx = v8035;

    // 0x180002988: pop rbp
    rbp = v8057;

    // 0x180002989: pop rdi
    rdi = v8001;

    // 0x18000298a: pop rsi
    rsi = v8043;

    // 0x18000298b: pop r12
    r12 = v8037;

    // 0x18000298d: pop r13
    r13 = v8047;

    // 0x18000298f: pop r14
    r14 = v8027;

    // 0x180002991: pop r15
    r15 = v8023;

    // 0x180390143: pop rax
    rax = v8302;

    // 0x18039025e: pop rbx
    rbx = v8341;

    // 0x18039025f: pop rax
    rax = v8430;

    // 0x1803901b4: pop rax
    rax = v8557;

    // 0x1814f913d: mov rax, qword ptr [r12]
    rax = v8984;

    // 0x1806f7936: mov rbp, rsp
    rbp = v9077;

    // 0x1806f7940: mov rax, qword ptr [r12]
    rax = v9017;

    // 0x1806f794b: mov rax, qword ptr [r12 + 8]
    rax = v8347;

    // 0x1806f7954: mov rax, qword ptr [r12 + 0x38]
    rax = v8288;

    // 0x1806f795d: mov rax, qword ptr [r12 + 0x50]
    rax = v8541;

    // 0x1806f7969: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v8705;

    // 0x1806f7971: mov rcx, r12
    rcx = v8980;

    // 0x1806f7974: mov r12, qword ptr [r12 + 0x198]
    r12 = v9038;

    // 0x1806f799c: mov r11, rsi
    r11 = v9183;

    // 0x1806f79a6: mov r9, r10
    r9 = v9187;

    // 0x1806f79ac: mov rsi, r9
    rsi = v9191;

    // 0x1806f79bf: mov rdx, qword ptr [rcx + 0x78]
    rdx = v8286;

    // 0x1806f79cb: mov rsi, r11
    rsi = v9185;

    // 0x1806f79d5: add rax, r8
    rax = v9249;

    // 0x1806f79dc: mov rdx, qword ptr [rcx + 0x80]
    rdx = v8017;

    // 0x1806f79ea: mov rdx, qword ptr [rcx + 0xa0]
    rdx = v8362;

    // 0x1806f79f8: mov r15, qword ptr [rcx + 0xb8]
    r15 = v8359;

    // 0x1806f79ff: mov rdx, qword ptr [rcx + 0x120]
    rdx = v8350;

    // 0x1806f7a0d: mov rdx, qword ptr [rcx + 0x138]
    rdx = v8356;

    // 0x1806f7a1b: mov rdx, qword ptr [rcx + 0x170]
    rdx = v8718;

    // 0x1806f7a26: mov rdx, qword ptr [rcx + 0x190]
    rdx = v8304;

    // 0x1806f7a81: setb bl
    rbx = t175;

    // 0x1806f7a98: mov r14, r9
    r14 = v9191;

    // 0x1806f7a9e: sub r14, r11
    r14 = v9444;

    // 0x1806f7ab1: add rax, r11
    rax = v9470;

    // 0x1806f7ab8: add rax, r13
    rax = v9478;

    // 0x1806f7ae6: mov r11, rcx
    r11 = v9500;

    // 0x1806f7b04: or r13, r11
    r13 = v9524;

    // 0x1806f7b2d: mov r11, rax
    r11 = v9633;

    // 0x1806f7b3d: add r11, rcx
    r11 = v9651;

    // 0x1806f7b43: mov r13, qword ptr [rbp - 0x18]
    r13 = v9185;

    // 0x1806f7b4b: sub rax, r11
    rax = v9676;

    // 0x1806f7b64: mov rsi, rdx
    rsi = v9719;

    // 0x1806f7b67: add r11, r14
    r11 = v9504;

    // 0x1806f7b7a: sub rcx, rax
    rcx = v9740;

    // 0x1806f7b8d: add r11, rax
    r11 = v9766;

    // 0x1806f7b98: add r11, rdx
    r11 = v9774;

    // 0x1806f7bcd: or bl, sil
    rbx = t175;

    // 0x1806f7bd3: imul rdx, rcx
    rdx = v9836;

    // 0x1806f7bf8: mov r9, r11
    r9 = v9807;

    // 0x1806f7bfb: xor r9, rdi
    r9 = v9885;

    // 0x1806f7c02: mov rcx, r9
    rcx = v9896;

    // 0x1806f7c09: mov rdx, r9
    rdx = v9896;

    // 0x1806f7c38: mov r9, r11
    r9 = v9807;

    // 0x1806f7c3b: xor r9, rax
    r9 = v9957;

    // 0x1806f7c42: mov rcx, r9
    rcx = v9968;

    // 0x1806f7c49: mov rbx, r9
    rbx = v9968;

    // 0x1806f7c5d: mov r10, r11
    r10 = v9807;

    // 0x1806f7c60: mov r14, r11
    r14 = v9807;

    // 0x1806f7c63: xor r10, rdi
    r10 = v9997;

    // 0x1806f7c6a: mov rcx, r10
    rcx = v10010;

    // 0x1806f7c71: mov r11, r10
    r11 = v10010;

    // 0x1806f7cc6: mov r10, r14
    r10 = v10001;

    // 0x1806f7ccd: xor r10, rdi
    r10 = v10125;

    // 0x1806f7cd4: mov rcx, r10
    rcx = v10147;

    // 0x1806f7cdb: mov r11, r10
    r11 = v10147;

    // 0x1806f7d1b: mov r9, r14
    r9 = v10001;

    // 0x1806f7d1e: xor r9, rdi
    r9 = v10239;

    // 0x1806f7d25: mov rcx, r9
    rcx = v10250;

    // 0x1806f7d2c: mov r10, r9
    r10 = v10250;

    // 0x1806f7d60: mov rsi, rcx
    rsi = v10331;

    // 0x1806f7d71: mov rdx, r15
    rdx = v9302;

    // 0x1806f7d74: xor rdx, r11
    rdx = t176;

    // 0x1806f7d77: imul rdx, r11
    rdx = t177;

    // 0x1806f7d7b: mov rcx, rdx
    rcx = v10362;

    // 0x1806f7d7e: shr rcx, 0x3c
    rcx = t178;

    // 0x1806f7d82: mov r9, rdx
    r9 = v10362;

    // 0x1806f7d85: shr r9, 0x20
    r9 = t179;

    // 0x1806f7d89: shr r9, cl
    r9 = t180;

    // 0x1806f7d8c: xor r9, rdx
    r9 = t181;

    // 0x1806f7d99: mov r10, r15
    r10 = v9302;

    // 0x1806f7d9c: xor r10, rdi
    r10 = t182;

    // 0x1806f7d9f: imul r10, rdi
    r10 = t183;

    // 0x1806f7da3: mov rcx, r10
    rcx = v10409;

    // 0x1806f7da6: shr rcx, 0x3c
    rcx = t184;

    // 0x1806f7daa: mov rdx, r10
    rdx = v10409;

    // 0x1806f7dad: shr rdx, 0x20
    rdx = t185;

    // 0x1806f7db1: shr rdx, cl
    rdx = t186;

    // 0x1806f7db4: imul r9, r11
    r9 = t187;

    // 0x1806f7db8: xor rdx, r10
    rdx = t188;

    // 0x1806f7dbb: imul rdx, rdi
    rdx = t189;

    // 0x1806f7dbf: xor r9, rdx
    r9 = t190;

    // 0x1806f7dcc: mov r10, r15
    r10 = v9302;

    // 0x1806f7dcf: xor r10, rdi
    r10 = t191;

    // 0x1806f7dd2: imul r10, rdi
    r10 = t192;

    // 0x1806f7dd6: mov rcx, r10
    rcx = v10471;

    // 0x1806f7dd9: shr rcx, 0x3c
    rcx = t193;

    // 0x1806f7ddd: mov r11, r10
    r11 = v10471;

    // 0x1806f7de0: shr r11, 0x20
    r11 = t194;

    // 0x1806f7de4: shr r11, cl
    r11 = t195;

    // 0x1806f7df1: xor rcx, r9
    rcx = t196;

    // 0x1806f7df4: xor r11, r10
    r11 = t197;

    // 0x1806f7df7: imul r11, rdi
    r11 = t198;

    // 0x1806f7dfb: xor r11, rdx
    r11 = t199;

    // 0x1806f7e08: xor rdi, r11
    rdi = t200;

    // 0x1806f7e0f: mov r14, r13
    r14 = v9684;

    // 0x1806f7e22: sub r9, rax
    r9 = v10551;

    // 0x1806f7e30: or rdi, rcx
    rdi = t201;

    // 0x1806f7e33: sete bl
    rbx = t202;

    // 0x1806f7e40: mov r10, r15
    r10 = v9302;

    // 0x1806f7e43: xor r10, rdi
    r10 = t203;

    // 0x1806f7e46: imul r10, rdi
    r10 = t204;

    // 0x1806f7e4a: mov rcx, r10
    rcx = v10598;

    // 0x1806f7e4d: shr rcx, 0x3c
    rcx = t205;

    // 0x1806f7e51: mov r11, r10
    r11 = v10598;

    // 0x1806f7e54: shr r11, 0x20
    r11 = t206;

    // 0x1806f7e58: shr r11, cl
    r11 = t207;

    // 0x1806f7e5e: xor r11, r10
    r11 = t208;

    // 0x1806f7e61: imul r11, rdi
    r11 = t209;

    // 0x1806f7e65: xor r11, rdx
    r11 = t210;

    // 0x1806f7e77: sete sil
    rsi = t211;

    // 0x1806f7e85: xor r15, rdi
    r15 = t212;

    // 0x1806f7e88: imul r15, rdi
    r15 = t213;

    // 0x1806f7e8c: mov rcx, r15
    rcx = v10680;

    // 0x1806f7e8f: shr rcx, 0x3c
    rcx = t214;

    // 0x1806f7e93: mov r10, r15
    r10 = v10680;

    // 0x1806f7e96: shr r10, 0x20
    r10 = t215;

    // 0x1806f7e9a: shr r10, cl
    r10 = t216;

    // 0x1806f7ea2: mov r11, rsi
    r11 = v10711;

    // 0x1806f7ea9: xor r10, r15
    r10 = t217;

    // 0x1806f7eac: imul r10, rdi
    r10 = t218;

    // 0x1806f7eb0: xor r10, rdx
    r10 = t219;

    // 0x1806f7eb3: add r9, rax
    r9 = v10536;

    // 0x1806f7eb6: sub r10, r9
    r10 = v10742;

    // 0x1806f7ec3: add rsi, r10
    rsi = t220;

    // 0x1806f7ed0: mov r10, qword ptr [rbp - 0x68]
    r10 = v9330;

    // 0x1806f7ed4: mov rdi, r10
    rdi = v10777;

    // 0x1806f7ede: mov rcx, rdi
    rcx = v10788;

    // 0x1806f7ee5: mov rax, rdi
    rax = v10788;

    // 0x1806f7eec: shr rax, cl
    rax = v10803;

    // 0x1806f7ef3: add rsi, r9
    rsi = v10749;

    // 0x1806f7f07: mov r9, r10
    r9 = v10777;

    // 0x1806f7f0a: mov r11, r10
    r11 = v10777;

    // 0x1806f7f14: mov rcx, r9
    rcx = v10853;

    // 0x1806f7f1b: mov rdx, r9
    rdx = v10853;

    // 0x1806f7f39: mov r9, r10
    r9 = v10777;

    // 0x1806f7f43: mov rcx, r9
    rcx = v10911;

    // 0x1806f7f4a: mov r10, r9
    r10 = v10911;

    // 0x1806f7f88: sub r10, rsi
    r10 = v10985;

    // 0x1806f7fa9: mov r8, r11
    r8 = v10844;

    // 0x1806f7fb3: mov rcx, r8
    rcx = v11039;

    // 0x1806f7fba: mov r9, r8
    r9 = v11039;

    // 0x1806f7ff5: mov rdi, r11
    rdi = v10844;

    // 0x1806f7fff: mov rcx, rdi
    rcx = v11120;

    // 0x1806f8006: mov r8, rdi
    r8 = v11120;

    // 0x1806f8021: mov rax, r8
    rax = v11160;

    // 0x1806f8024: sub rax, rsi
    rax = v11178;

    // 0x1806f8027: sub rax, r10
    rax = v11180;

    // 0x1806f8041: mov r11, qword ptr [rbp - 8]
    r11 = v9112;

    // 0x1806f8045: mov rbx, r11
    rbx = v11208;

    // 0x1806f8048: xor rbx, r8
    rbx = t221;

    // 0x1806f804b: imul rbx, r8
    rbx = t222;

    // 0x1806f804f: mov rcx, rbx
    rcx = v11219;

    // 0x1806f8052: shr rcx, 0x3c
    rcx = t223;

    // 0x1806f8056: mov r9, rbx
    r9 = v11219;

    // 0x1806f8059: shr r9, 0x20
    r9 = t224;

    // 0x1806f805d: shr r9, cl
    r9 = t225;

    // 0x1806f806a: mov r14, r11
    r14 = v11208;

    // 0x1806f806d: xor r14, rdi
    r14 = t226;

    // 0x1806f8070: imul r14, rdi
    r14 = t227;

    // 0x1806f8074: mov rcx, r14
    rcx = v11259;

    // 0x1806f8077: shr rcx, 0x3c
    rcx = t228;

    // 0x1806f807b: mov rax, r14
    rax = v11259;

    // 0x1806f807e: shr rax, 0x20
    rax = t229;

    // 0x1806f8082: shr rax, cl
    rax = t230;

    // 0x1806f8085: xor r9, rbx
    r9 = t231;

    // 0x1806f8088: imul r9, r8
    r9 = t232;

    // 0x1806f808c: xor rax, r14
    rax = t233;

    // 0x1806f808f: imul rax, rdi
    rax = t234;

    // 0x1806f8093: xor r9, rax
    r9 = t235;

    // 0x1806f80a0: xor r8, r9
    r8 = t236;

    // 0x1806f80ad: mov r9, r11
    r9 = v11208;

    // 0x1806f80b0: xor r9, rdi
    r9 = t237;

    // 0x1806f80b3: imul r9, rdi
    r9 = t238;

    // 0x1806f80b7: mov rcx, r9
    rcx = v11337;

    // 0x1806f80ba: shr rcx, 0x3c
    rcx = t239;

    // 0x1806f80be: mov r14, r9
    r14 = v11337;

    // 0x1806f80c1: shr r14, 0x20
    r14 = t240;

    // 0x1806f80c5: shr r14, cl
    r14 = t241;

    // 0x1806f80c8: xor r14, r9
    r14 = t242;

    // 0x1806f80cb: imul r14, rdi
    r14 = t243;

    // 0x1806f80cf: xor r14, rax
    r14 = t244;

    // 0x1806f80dc: xor rbx, r14
    rbx = t245;

    // 0x1806f80e9: mov r9, r11
    r9 = v11208;

    // 0x1806f80ec: xor r9, rdi
    r9 = t246;

    // 0x1806f80ef: imul r9, rdi
    r9 = t247;

    // 0x1806f80f3: mov rcx, r9
    rcx = v11404;

    // 0x1806f80f6: shr rcx, 0x3c
    rcx = t248;

    // 0x1806f80fa: mov r14, r9
    r14 = v11404;

    // 0x1806f80fd: shr r14, 0x20
    r14 = t249;

    // 0x1806f8101: shr r14, cl
    r14 = t250;

    // 0x1806f8104: or rbx, r8
    rbx = t251;

    // 0x1806f8107: xor r14, r9
    r14 = t252;

    // 0x1806f810a: imul r14, rdi
    r14 = t253;

    // 0x1806f810e: xor r14, rax
    r14 = t254;

    // 0x1806f811b: xor rcx, r14
    rcx = t255;

    // 0x1806f8129: mov r14, qword ptr [rbp - 0x10]
    r14 = v9721;

    // 0x1806f8138: add r8, rsi
    r8 = v10821;

    // 0x1806f8145: sub r9, r8
    r9 = v11503;

    // 0x1806f814c: mov r12, rdi
    r12 = v11491;

    // 0x1806f8155: or rcx, rbx
    rcx = t256;

    // 0x1806f8158: sete dil
    rdi = t257;

    // 0x1806f815c: mov r15, rdi
    r15 = v11544;

    // 0x1806f8169: xor r11, rdi
    r11 = t258;

    // 0x1806f816c: imul r11, rdi
    r11 = t259;

    // 0x1806f8170: mov rcx, r11
    rcx = v11557;

    // 0x1806f8173: shr rcx, 0x3c
    rcx = t260;

    // 0x1806f8177: mov rbx, r11
    rbx = v11557;

    // 0x1806f817a: shr rbx, 0x20
    rbx = t261;

    // 0x1806f817e: shr rbx, cl
    rbx = t262;

    // 0x1806f8184: xor rbx, r11
    rbx = t263;

    // 0x1806f8187: imul rbx, rdi
    rbx = t264;

    // 0x1806f818b: xor rbx, rax
    rbx = t265;

    // 0x1806f818e: sub rbx, rsi
    rbx = v11604;

    // 0x1806f8191: sub rbx, r10
    rbx = v11611;

    // 0x1806f8194: sub rbx, rdx
    rbx = v11619;

    // 0x1806f8197: sub rbx, r9
    rbx = v11627;

    // 0x1806f81a4: add rax, rbx
    rax = t266;

    // 0x1806f81a7: add r8, qword ptr [rbp - 0x98]
    r8 = v9099;

    // 0x1806f81ae: add r8, r9
    r8 = v11653;

    // 0x1806f81c6: add rcx, rax
    rcx = v11671;

    // 0x1806f81cd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9358;

    // 0x1806f81d1: mov rax, qword ptr [rbp - 0x40]
    rax = v9125;

    // 0x1806f81d5: sub rax, rdi
    rax = v11715;

    // 0x1806f81d8: mov r11, qword ptr [rbp - 0x18]
    r11 = v10995;

    // 0x1806f81dc: or r11, r12
    r11 = v11517;

    // 0x1806f81df: mov r12, r11
    r12 = v11727;

    // 0x1806f81e2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10561;

    // 0x1806f81e6: or r12, rcx
    r12 = v11736;

    // 0x1806f81e9: or r13, r15
    r13 = v11586;

    // 0x1806f81f0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10711;

    // 0x1806f81f4: or r12, rdx
    r12 = v11763;

    // 0x1806f81f7: or r12, r13
    r12 = v11745;

    // 0x1806f81fa: mov rsi, r12
    rsi = v11772;

    // 0x1806f81fd: mov r10, qword ptr [rbp - 0x20]
    r10 = v10331;

    // 0x1806f8201: or rsi, r10
    rsi = v11781;

    // 0x1806f820f: add rax, rdi
    rax = v11713;

    // 0x1806f8216: mov rax, qword ptr [rbp - 0x38]
    rax = v9219;

    // 0x1806f821a: sub rax, qword ptr [rbp - 0x78]
    rax = v11824;

    // 0x1806f8226: or rdx, rcx
    rdx = v11736;

    // 0x1806f8230: mov r9, qword ptr [rbp - 0xd8]
    r9 = v9317;

    // 0x1806f8237: mov r13d, r9d
    r13 = t267;

    // 0x1806f823f: and r13d, edx
    r13 = t268;

    // 0x1806f8247: mov ecx, r9d
    rcx = t269;

    // 0x1806f824a: and ecx, eax
    rcx = t270;

    // 0x1806f824c: add ecx, ecx
    rcx = t271;

    // 0x1806f824e: add eax, r9d
    rax = t272;

    // 0x1806f8251: and eax, edx
    rax = t273;

    // 0x1806f8253: neg ecx
    rcx = t274;

    // 0x1806f8255: add ecx, r9d
    rcx = t275;

    // 0x1806f8258: add ecx, 0x4ff913
    rcx = t276;

    // 0x1806f825e: and ecx, edx
    rcx = t277;

    // 0x1806f8260: mov rsi, r9
    rsi = v11867;

    // 0x1806f8263: shr rsi, 0x18
    rsi = t278;

    // 0x1806f8267: mov r8d, esi
    r8 = t279;

    // 0x1806f826a: and r8d, edx
    r8 = t280;

    // 0x1806f8273: mov rbx, r9
    rbx = v11867;

    // 0x1806f8276: shr rbx, 0x17
    rbx = t281;

    // 0x1806f827a: and ebx, 0xff8d920a
    rbx = t282;

    // 0x1806f8284: seta dil
    rdi = t283;

    // 0x1806f828b: adc esi, 0xffc6c905
    rsi = t284;

    // 0x1806f8291: mov eax, esi
    rax = t284;

    // 0x1806f8293: sub eax, ebx
    rax = t285;

    // 0x1806f8295: sub eax, edi
    rax = t286;

    // 0x1806f8297: mov edx, eax
    rdx = t286;

    // 0x1806f8299: shl rax, 0x18
    rax = t287;

    // 0x1806f829d: or rcx, rax
    rcx = t288;

    // 0x1806f82a0: and edx, r15d
    rdx = t289;

    // 0x1806f82a3: and esi, r15d
    rsi = t290;

    // 0x1806f82a6: mov r13, r9
    r13 = v11867;

    // 0x1806f82a9: shr r13, 0x30
    r13 = t291;

    // 0x1806f82ad: shr r9, 0x2f
    r9 = t292;

    // 0x1806f82b1: and r9d, 0x446b
    r9 = t293;

    // 0x1806f82bc: seta al
    rax = t294;

    // 0x1806f82c9: mov r15, qword ptr [rbp - 0xd0]
    r15 = v9857;

    // 0x1806f82d0: mov r14, qword ptr [rbp - 0xc8]
    r14 = v9927;

    // 0x1806f82db: or ebx, edi
    rbx = t295;

    // 0x1806f82dd: neg ebx
    rbx = t296;

    // 0x1806f82e7: sete dl
    rdx = t297;

    // 0x1806f82ea: and edx, edi
    rdx = t298;

    // 0x1806f82ec: or edx, eax
    rdx = t299;

    // 0x1806f82ee: add edx, r9d
    rdx = t300;

    // 0x1806f82f4: mov r8, qword ptr [rbp - 0x80]
    r8 = v9153;

    // 0x1806f82f8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11694;

    // 0x1806f82ff: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11805;

    // 0x1806f8307: adc r13w, 0
    r13 = t301;

    // 0x1806f830c: sub r13d, edx
    r13 = t302;

    // 0x1806f8319: and rcx, rax
    rcx = t303;

    // 0x1806f831c: add r13d, 0x2235
    r13 = t304;

    // 0x1806f8323: shl r13, 0x30
    r13 = t305;

    // 0x1806f8327: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9500;

    // 0x1806f832b: sub rcx, rdx
    rcx = v12252;

    // 0x1806f832e: add rcx, r13
    rcx = t306;

    // 0x1806f8331: mov rdi, qword ptr [rbp - 8]
    rdi = v11745;

    // 0x1806f8335: or rdi, r11
    rdi = v11727;

    // 0x1806f833c: sub rcx, r10
    rcx = v12285;

    // 0x1806f833f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11826;

    // 0x1806f8343: sub rsi, r10
    rsi = v12321;

    // 0x1806f834a: mov r10, rdx
    r10 = v12275;

    // 0x1806f834d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v11849;

    // 0x1806f8358: add rax, rcx
    rax = v12337;

    // 0x1806f835b: sub rsi, rcx
    rsi = v12323;

    // 0x1806f8362: add rsi, rax
    rsi = v12341;

    // 0x1806f8369: mov r11, qword ptr [rbp - 0x28]
    r11 = v10314;

    // 0x1806f8382: mov r9, qword ptr [rbp - 0xe8]
    r9 = v9276;

    // 0x1806f8389: mov rcx, r9
    rcx = v12402;

    // 0x1806f8390: add rcx, qword ptr [rbp - 0x70]
    rcx = v12406;

    // 0x1806f839e: mov rax, qword ptr [rbp - 0xf0]
    rax = v9304;

    // 0x1806f83a5: imul r13, rax
    r13 = t307;

    // 0x1806f83a9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9358;

    // 0x1806f83ad: sub rax, rsi
    rax = v12420;

    // 0x1806f83b0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10331;

    // 0x1806f83b4: mov r8, rdi
    r8 = v12436;

    // 0x1806f83bb: sub r13, rsi
    r13 = v12422;

    // 0x1806f83be: sub r13, r8
    r13 = v12444;

    // 0x1806f83c5: mov r15, qword ptr [rbp - 0x68]
    r15 = v9330;

    // 0x1806f83db: mov rsi, rbx
    rsi = v12472;

    // 0x1806f83e1: add rsi, r10
    rsi = v12478;

    // 0x1806f83e8: or r14, qword ptr [rbp - 0x88]
    r14 = v10112;

    // 0x1806f83f2: imul r14, rcx
    r14 = v12410;

    // 0x1806f840b: mov r11, r9
    r11 = v12402;

    // 0x1806f8425: mov r11, rdx
    r11 = v12549;

    // 0x1806f8428: mov r14, qword ptr [rbp - 0x18]
    r14 = v10995;

    // 0x1806f8430: add rcx, r11
    rcx = v12569;

    // 0x1806f8433: sub r9, r11
    r9 = v12557;

    // 0x1806f8436: sub rdx, r11
    rdx = v12549;

    // 0x1806f8439: mov r11, qword ptr [rbp - 0xa8]
    r11 = v11102;

    // 0x1806f8444: add rcx, r9
    rcx = v12599;

    // 0x1806f8447: sub rdx, r9
    rdx = v12589;

    // 0x1806f844a: mov r9, qword ptr [rbp - 0x50]
    r9 = v11586;

    // 0x1806f844e: or r9, qword ptr [rbp - 0x48]
    r9 = v11491;

    // 0x1806f8456: add rdx, rcx
    rdx = v12603;

    // 0x1806f8459: mov r9, qword ptr [rbp - 0x80]
    r9 = v9153;

    // 0x1806f8464: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9289;

    // 0x1806f846b: sub rcx, r10
    rcx = v12653;

    // 0x1806f8476: add rcx, r10
    rcx = v12333;

    // 0x1806f8480: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9358;

    // 0x1806f8484: add rcx, r8
    rcx = v12440;

    // 0x1806f8487: sub rax, r8
    rax = v12428;

    // 0x1806f848a: add rcx, r13
    rcx = v12460;

    // 0x1806f848d: sub rax, r13
    rax = v12696;

    // 0x1806f8495: add rax, rcx
    rax = v12704;

    // 0x1806f849f: mov r13, r9
    r13 = v12640;

    // 0x1806f84b0: sub rbx, rsi
    rbx = v12472;

    // 0x1806f84b3: mov rdx, rbx
    rdx = v12751;

    // 0x1806f84ba: mov r10, r14
    r10 = v12567;

    // 0x1806f84cb: add rax, rbx
    rax = v12769;

    // 0x1806f84ce: sub rax, rdx
    rax = v12773;

    // 0x1806f84d5: mov r14, r11
    r14 = v12597;

    // 0x1806f84e1: mov r9, rdi
    r9 = v12795;

    // 0x1806f84e4: or r9, r8
    r9 = v12797;

    // 0x1806f84ea: add r9, rdi
    r9 = v12808;

    // 0x1806f84f4: add rdi, r8
    rdi = v12797;

    // 0x1806f8519: add rdi, r11
    rdi = v12882;

    // 0x1806f851c: mov r8, rbx
    r8 = v12751;

    // 0x1806f8522: add r8, rdi
    r8 = v12899;

    // 0x1806f8525: sub r8, rdx
    r8 = v12907;

    // 0x1806f8528: sub r8, rax
    r8 = v12915;

    // 0x1806f852b: add rax, rdx
    rax = v12761;

    // 0x1806f852e: add rcx, r15
    rcx = v12464;

    // 0x1806f8531: add rcx, rsi
    rcx = v12939;

    // 0x1806f8534: sub rbx, rax
    rbx = v12751;

    // 0x1806f8537: add rcx, rax
    rcx = v12947;

    // 0x1806f853a: mov r15, qword ptr [rbp - 0x48]
    r15 = v11491;

    // 0x1806f8542: sub rbx, r8
    rbx = v12955;

    // 0x1806f8545: add rcx, r8
    rcx = v12963;

    // 0x1806f8548: mov r11, qword ptr [rbp - 0x50]
    r11 = v11586;

    // 0x1806f8550: add rcx, rbx
    rcx = v12985;

    // 0x1806f855a: or r12, qword ptr [rbp - 0x88]
    r12 = v10112;

    // 0x1806f856f: imul rax, r12
    rax = v13032;

    // 0x1806f8580: imul rcx, qword ptr [rbp - 0x100]
    rcx = v9343;

    // 0x1806f8599: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10061;

    // 0x1806f85a7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11160;

    // 0x1806f85b1: sub rcx, rax
    rcx = v13081;

    // 0x1806f85b4: mov rsi, rcx
    rsi = v13089;

    // 0x1806f85cb: add rdx, rax
    rdx = v13109;

    // 0x1806f85df: add rax, rcx
    rax = v13127;

    // 0x1806f85f3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10331;

    // 0x1806f8613: add rcx, rdx
    rcx = v13172;

    // 0x1806f861b: sub rdx, rcx
    rdx = v13168;

    // 0x1806f8628: add rsi, rdx
    rsi = v13194;

    // 0x1806f8630: sub rdx, rsi
    rdx = v13186;

    // 0x1806f863d: add rdi, rdx
    rdi = v13216;

    // 0x1806f8644: sub rdx, rdi
    rdx = v13208;

    // 0x1806f8651: add r8, rdx
    r8 = v13238;

    // 0x1806f8658: sub rdx, r8
    rdx = v13230;

    // 0x1806f8665: add r9, rdx
    r9 = v13260;

    // 0x1806f866c: sub rdx, r9
    rdx = v13252;

    // 0x1806f8679: add r10, rdx
    r10 = v13282;

    // 0x1806f8680: add rax, qword ptr [rbp - 0x90]
    rax = v9138;

    // 0x1806f8687: add rax, rcx
    rax = v13296;

    // 0x1806f868a: add rax, rsi
    rax = v13304;

    // 0x1806f868d: add rax, rdi
    rax = v13312;

    // 0x1806f8690: add rax, r8
    rax = v13320;

    // 0x1806f8693: add rax, r9
    rax = v13328;

    // 0x1806f8696: add rax, r10
    rax = v13336;

    // 0x1806f86aa: mov r12, r13
    r12 = v12743;

    // 0x1806f86b4: pop rbp
    rbp = v8344;

    // 0x1803b4164: mov rsp, r12
    rsp = v13370;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8347;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12220;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12361;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12632;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8019;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12667;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8359;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8318;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8554;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8353;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12724;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8356;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12999;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8344;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v13048;

    // 0x1801f4930: push rsi
    rsp = 0x7fff001feff0;

    // 0x1801f4931: mov r9, rcx
    r9 = v13412;

    // 0x1801f493d: mov rax, rcx
    rax = v13412;

    // 0x1801f494c: mov r11, rdx
    r11 = v13414;

    // 0x1801f494f: imul r11, rax
    r11 = 0x0;

    // 0x1801f4953: mov rsi, r11
    rsi = v13507;

    // 0x1801f495a: mov rcx, r11
    rcx = v13507;

    // 0x1801f4964: xor rsi, r11
    rsi = v13529;

    // 0x1801f496b: xor rsi, rdx
    rsi = v13543;

    // 0x1801f4986: xor rcx, rax
    rcx = v13560;

    // 0x1801f4989: mov rax, r9
    rax = v13488;

    // 0x1801f4990: cmovae rax, r10
    rax = v13490;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13581;

    // 0x1801f4990: cmovae rax, r10
    rax = v13585;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13606;

    // 0x1801f4990: cmovae rax, r10
    rax = v13610;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13631;

    // 0x1801f4990: cmovae rax, r10
    rax = v13635;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13656;

    // 0x1801f4990: cmovae rax, r10
    rax = v13660;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13681;

    // 0x1801f4990: cmovae rax, r10
    rax = v13685;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13706;

    // 0x1801f4990: cmovae rax, r10
    rax = v13710;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13731;

    // 0x1801f4990: cmovae rax, r10
    rax = v13735;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13756;

    // 0x1801f4990: cmovae rax, r10
    rax = v13760;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13781;

    // 0x1801f4990: cmovae rax, r10
    rax = v13785;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13806;

    // 0x1801f4990: cmovae rax, r10
    rax = v13810;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13831;

    // 0x1801f4990: cmovae rax, r10
    rax = v13835;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13856;

    // 0x1801f4990: cmovae rax, r10
    rax = v13860;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13881;

    // 0x1801f4990: cmovae rax, r10
    rax = v13885;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13906;

    // 0x1801f4990: cmovae rax, r10
    rax = v13910;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13931;

    // 0x1801f4990: cmovae rax, r10
    rax = v13935;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13956;

    // 0x1801f4990: cmovae rax, r10
    rax = v13960;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v13981;

    // 0x1801f4990: cmovae rax, r10
    rax = v13985;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14006;

    // 0x1801f4990: cmovae rax, r10
    rax = v14010;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14031;

    // 0x1801f4990: cmovae rax, r10
    rax = v14035;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14056;

    // 0x1801f4990: cmovae rax, r10
    rax = v14060;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14081;

    // 0x1801f4990: cmovae rax, r10
    rax = v14085;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14106;

    // 0x1801f4990: cmovae rax, r10
    rax = v14110;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14131;

    // 0x1801f4990: cmovae rax, r10
    rax = v14135;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14156;

    // 0x1801f4990: cmovae rax, r10
    rax = v14160;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14181;

    // 0x1801f4990: cmovae rax, r10
    rax = v14185;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14206;

    // 0x1801f4990: cmovae rax, r10
    rax = v14210;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14231;

    // 0x1801f4990: cmovae rax, r10
    rax = v14235;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14256;

    // 0x1801f4990: cmovae rax, r10
    rax = v14260;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14281;

    // 0x1801f4990: cmovae rax, r10
    rax = v14285;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14306;

    // 0x1801f4990: cmovae rax, r10
    rax = v14310;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14331;

    // 0x1801f4990: cmovae rax, r10
    rax = v14335;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14356;

    // 0x1801f4990: cmovae rax, r10
    rax = v14360;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14381;

    // 0x1801f4990: cmovae rax, r10
    rax = v14385;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14406;

    // 0x1801f4990: cmovae rax, r10
    rax = v14410;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14431;

    // 0x1801f4990: cmovae rax, r10
    rax = v14435;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14456;

    // 0x1801f4990: cmovae rax, r10
    rax = v14460;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14481;

    // 0x1801f4990: cmovae rax, r10
    rax = v14485;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14506;

    // 0x1801f4990: cmovae rax, r10
    rax = v14510;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14531;

    // 0x1801f4990: cmovae rax, r10
    rax = v14535;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14556;

    // 0x1801f4990: cmovae rax, r10
    rax = v14560;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14581;

    // 0x1801f4990: cmovae rax, r10
    rax = v14585;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14606;

    // 0x1801f4990: cmovae rax, r10
    rax = v14610;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14631;

    // 0x1801f4990: cmovae rax, r10
    rax = v14635;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14656;

    // 0x1801f4990: cmovae rax, r10
    rax = v14660;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14681;

    // 0x1801f4990: cmovae rax, r10
    rax = v14685;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14706;

    // 0x1801f4990: cmovae rax, r10
    rax = v14710;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14731;

    // 0x1801f4990: cmovae rax, r10
    rax = v14735;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14756;

    // 0x1801f4990: cmovae rax, r10
    rax = v14760;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14781;

    // 0x1801f4990: cmovae rax, r10
    rax = v14785;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14806;

    // 0x1801f4990: cmovae rax, r10
    rax = v14810;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14831;

    // 0x1801f4990: cmovae rax, r10
    rax = v14835;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14856;

    // 0x1801f4990: cmovae rax, r10
    rax = v14860;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14881;

    // 0x1801f4990: cmovae rax, r10
    rax = v14885;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14906;

    // 0x1801f4990: cmovae rax, r10
    rax = v14910;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14931;

    // 0x1801f4990: cmovae rax, r10
    rax = v14935;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14956;

    // 0x1801f4990: cmovae rax, r10
    rax = v14960;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v14981;

    // 0x1801f4990: cmovae rax, r10
    rax = v14985;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15006;

    // 0x1801f4990: cmovae rax, r10
    rax = v15010;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15031;

    // 0x1801f4990: cmovae rax, r10
    rax = v15035;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15056;

    // 0x1801f4990: cmovae rax, r10
    rax = v15060;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15081;

    // 0x1801f4990: cmovae rax, r10
    rax = v15085;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15106;

    // 0x1801f4990: cmovae rax, r10
    rax = v15110;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15131;

    // 0x1801f4990: cmovae rax, r10
    rax = v15135;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15156;

    // 0x1801f4990: cmovae rax, r10
    rax = v15160;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15181;

    // 0x1801f4990: cmovae rax, r10
    rax = v15185;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15206;

    // 0x1801f4990: cmovae rax, r10
    rax = v15210;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15231;

    // 0x1801f4990: cmovae rax, r10
    rax = v15235;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15256;

    // 0x1801f4990: cmovae rax, r10
    rax = v15260;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15281;

    // 0x1801f4990: cmovae rax, r10
    rax = v15285;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15306;

    // 0x1801f4990: cmovae rax, r10
    rax = v15310;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15331;

    // 0x1801f4990: cmovae rax, r10
    rax = v15335;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15356;

    // 0x1801f4990: cmovae rax, r10
    rax = v15360;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15381;

    // 0x1801f4990: cmovae rax, r10
    rax = v15385;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15406;

    // 0x1801f4990: cmovae rax, r10
    rax = v15410;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15431;

    // 0x1801f4990: cmovae rax, r10
    rax = v15435;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15456;

    // 0x1801f4990: cmovae rax, r10
    rax = v15460;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15481;

    // 0x1801f4990: cmovae rax, r10
    rax = v15485;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15506;

    // 0x1801f4990: cmovae rax, r10
    rax = v15510;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15531;

    // 0x1801f4990: cmovae rax, r10
    rax = v15535;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15556;

    // 0x1801f4990: cmovae rax, r10
    rax = v15560;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15581;

    // 0x1801f4990: cmovae rax, r10
    rax = v15585;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15606;

    // 0x1801f4990: cmovae rax, r10
    rax = v15610;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15631;

    // 0x1801f4990: cmovae rax, r10
    rax = v15635;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15656;

    // 0x1801f4990: cmovae rax, r10
    rax = v15660;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15681;

    // 0x1801f4990: cmovae rax, r10
    rax = v15685;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15706;

    // 0x1801f4990: cmovae rax, r10
    rax = v15710;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15731;

    // 0x1801f4990: cmovae rax, r10
    rax = v15735;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15756;

    // 0x1801f4990: cmovae rax, r10
    rax = v15760;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15781;

    // 0x1801f4990: cmovae rax, r10
    rax = v15785;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15806;

    // 0x1801f4990: cmovae rax, r10
    rax = v15810;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15831;

    // 0x1801f4990: cmovae rax, r10
    rax = v15835;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15856;

    // 0x1801f4990: cmovae rax, r10
    rax = v15860;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15881;

    // 0x1801f4990: cmovae rax, r10
    rax = v15885;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15906;

    // 0x1801f4990: cmovae rax, r10
    rax = v15910;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15931;

    // 0x1801f4990: cmovae rax, r10
    rax = v15935;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15956;

    // 0x1801f4990: cmovae rax, r10
    rax = v15960;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v15981;

    // 0x1801f4990: cmovae rax, r10
    rax = v15985;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16006;

    // 0x1801f4990: cmovae rax, r10
    rax = v16010;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16031;

    // 0x1801f4990: cmovae rax, r10
    rax = v16035;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16056;

    // 0x1801f4990: cmovae rax, r10
    rax = v16060;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16081;

    // 0x1801f4990: cmovae rax, r10
    rax = v16085;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16106;

    // 0x1801f4990: cmovae rax, r10
    rax = v16110;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16131;

    // 0x1801f4990: cmovae rax, r10
    rax = v16135;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16156;

    // 0x1801f4990: cmovae rax, r10
    rax = v16160;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16181;

    // 0x1801f4990: cmovae rax, r10
    rax = v16185;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16206;

    // 0x1801f4990: cmovae rax, r10
    rax = v16210;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16231;

    // 0x1801f4990: cmovae rax, r10
    rax = v16235;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16256;

    // 0x1801f4990: cmovae rax, r10
    rax = v16260;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16281;

    // 0x1801f4990: cmovae rax, r10
    rax = v16285;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16306;

    // 0x1801f4990: cmovae rax, r10
    rax = v16310;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16331;

    // 0x1801f4990: cmovae rax, r10
    rax = v16335;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16356;

    // 0x1801f4990: cmovae rax, r10
    rax = v16360;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16381;

    // 0x1801f4990: cmovae rax, r10
    rax = v16385;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16406;

    // 0x1801f4990: cmovae rax, r10
    rax = v16410;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16431;

    // 0x1801f4990: cmovae rax, r10
    rax = v16435;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16456;

    // 0x1801f4990: cmovae rax, r10
    rax = v16460;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16481;

    // 0x1801f4990: cmovae rax, r10
    rax = v16485;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16506;

    // 0x1801f4990: cmovae rax, r10
    rax = v16510;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16531;

    // 0x1801f4990: cmovae rax, r10
    rax = v16535;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16556;

    // 0x1801f4990: cmovae rax, r10
    rax = v16560;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16581;

    // 0x1801f4990: cmovae rax, r10
    rax = v16585;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16606;

    // 0x1801f4990: cmovae rax, r10
    rax = v16610;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16631;

    // 0x1801f4990: cmovae rax, r10
    rax = v16635;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16656;

    // 0x1801f4990: cmovae rax, r10
    rax = v16660;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16681;

    // 0x1801f4990: cmovae rax, r10
    rax = v16685;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16706;

    // 0x1801f4990: cmovae rax, r10
    rax = v16710;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16731;

    // 0x1801f4990: cmovae rax, r10
    rax = v16735;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16756;

    // 0x1801f4990: cmovae rax, r10
    rax = v16760;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16781;

    // 0x1801f4990: cmovae rax, r10
    rax = v16785;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16806;

    // 0x1801f4990: cmovae rax, r10
    rax = v16810;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16831;

    // 0x1801f4990: cmovae rax, r10
    rax = v16835;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16856;

    // 0x1801f4990: cmovae rax, r10
    rax = v16860;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16881;

    // 0x1801f4990: cmovae rax, r10
    rax = v16885;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16906;

    // 0x1801f4990: cmovae rax, r10
    rax = v16910;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16931;

    // 0x1801f4990: cmovae rax, r10
    rax = v16935;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16956;

    // 0x1801f4990: cmovae rax, r10
    rax = v16960;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v16981;

    // 0x1801f4990: cmovae rax, r10
    rax = v16985;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17006;

    // 0x1801f4990: cmovae rax, r10
    rax = v17010;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17031;

    // 0x1801f4990: cmovae rax, r10
    rax = v17035;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17056;

    // 0x1801f4990: cmovae rax, r10
    rax = v17060;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17081;

    // 0x1801f4990: cmovae rax, r10
    rax = v17085;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17106;

    // 0x1801f4990: cmovae rax, r10
    rax = v17110;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17131;

    // 0x1801f4990: cmovae rax, r10
    rax = v17135;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17156;

    // 0x1801f4990: cmovae rax, r10
    rax = v17160;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17181;

    // 0x1801f4990: cmovae rax, r10
    rax = v17185;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17206;

    // 0x1801f4990: cmovae rax, r10
    rax = v17210;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17231;

    // 0x1801f4990: cmovae rax, r10
    rax = v17235;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17256;

    // 0x1801f4990: cmovae rax, r10
    rax = v17260;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17281;

    // 0x1801f4990: cmovae rax, r10
    rax = v17285;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17306;

    // 0x1801f4990: cmovae rax, r10
    rax = v17310;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17331;

    // 0x1801f4990: cmovae rax, r10
    rax = v17335;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17356;

    // 0x1801f4990: cmovae rax, r10
    rax = v17360;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17381;

    // 0x1801f4990: cmovae rax, r10
    rax = v17385;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17406;

    // 0x1801f4990: cmovae rax, r10
    rax = v17410;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17431;

    // 0x1801f4990: cmovae rax, r10
    rax = v17435;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17456;

    // 0x1801f4990: cmovae rax, r10
    rax = v17460;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17481;

    // 0x1801f4990: cmovae rax, r10
    rax = v17485;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17506;

    // 0x1801f4990: cmovae rax, r10
    rax = v17510;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17531;

    // 0x1801f4990: cmovae rax, r10
    rax = v17535;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17556;

    // 0x1801f4990: cmovae rax, r10
    rax = v17560;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17581;

    // 0x1801f4990: cmovae rax, r10
    rax = v17585;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17606;

    // 0x1801f4990: cmovae rax, r10
    rax = v17610;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17631;

    // 0x1801f4990: cmovae rax, r10
    rax = v17635;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17656;

    // 0x1801f4990: cmovae rax, r10
    rax = v17660;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17681;

    // 0x1801f4990: cmovae rax, r10
    rax = v17685;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17706;

    // 0x1801f4990: cmovae rax, r10
    rax = v17710;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17731;

    // 0x1801f4990: cmovae rax, r10
    rax = v17735;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17756;

    // 0x1801f4990: cmovae rax, r10
    rax = v17760;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17781;

    // 0x1801f4990: cmovae rax, r10
    rax = v17785;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17806;

    // 0x1801f4990: cmovae rax, r10
    rax = v17810;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17831;

    // 0x1801f4990: cmovae rax, r10
    rax = v17835;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17856;

    // 0x1801f4990: cmovae rax, r10
    rax = v17860;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17881;

    // 0x1801f4990: cmovae rax, r10
    rax = v17885;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17906;

    // 0x1801f4990: cmovae rax, r10
    rax = v17910;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17931;

    // 0x1801f4990: cmovae rax, r10
    rax = v17935;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17956;

    // 0x1801f4990: cmovae rax, r10
    rax = v17960;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v17981;

    // 0x1801f4990: cmovae rax, r10
    rax = v17985;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18006;

    // 0x1801f4990: cmovae rax, r10
    rax = v18010;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18031;

    // 0x1801f4990: cmovae rax, r10
    rax = v18035;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18056;

    // 0x1801f4990: cmovae rax, r10
    rax = v18060;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18081;

    // 0x1801f4990: cmovae rax, r10
    rax = v18085;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18106;

    // 0x1801f4990: cmovae rax, r10
    rax = v18110;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18131;

    // 0x1801f4990: cmovae rax, r10
    rax = v18135;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18156;

    // 0x1801f4990: cmovae rax, r10
    rax = v18160;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18181;

    // 0x1801f4990: cmovae rax, r10
    rax = v18185;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18206;

    // 0x1801f4990: cmovae rax, r10
    rax = v18210;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18231;

    // 0x1801f4990: cmovae rax, r10
    rax = v18235;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18256;

    // 0x1801f4990: cmovae rax, r10
    rax = v18260;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18281;

    // 0x1801f4990: cmovae rax, r10
    rax = v18285;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18306;

    // 0x1801f4990: cmovae rax, r10
    rax = v18310;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18331;

    // 0x1801f4990: cmovae rax, r10
    rax = v18335;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18356;

    // 0x1801f4990: cmovae rax, r10
    rax = v18360;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18381;

    // 0x1801f4990: cmovae rax, r10
    rax = v18385;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18406;

    // 0x1801f4990: cmovae rax, r10
    rax = v18410;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18431;

    // 0x1801f4990: cmovae rax, r10
    rax = v18435;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18456;

    // 0x1801f4990: cmovae rax, r10
    rax = v18460;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18481;

    // 0x1801f4990: cmovae rax, r10
    rax = v18485;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18506;

    // 0x1801f4990: cmovae rax, r10
    rax = v18510;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18531;

    // 0x1801f4990: cmovae rax, r10
    rax = v18535;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18556;

    // 0x1801f4990: cmovae rax, r10
    rax = v18560;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18581;

    // 0x1801f4990: cmovae rax, r10
    rax = v18585;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18606;

    // 0x1801f4990: cmovae rax, r10
    rax = v18610;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18631;

    // 0x1801f4990: cmovae rax, r10
    rax = v18635;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18656;

    // 0x1801f4990: cmovae rax, r10
    rax = v18660;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18681;

    // 0x1801f4990: cmovae rax, r10
    rax = v18685;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18706;

    // 0x1801f4990: cmovae rax, r10
    rax = v18710;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18731;

    // 0x1801f4990: cmovae rax, r10
    rax = v18735;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18756;

    // 0x1801f4990: cmovae rax, r10
    rax = v18760;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18781;

    // 0x1801f4990: cmovae rax, r10
    rax = v18785;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18806;

    // 0x1801f4990: cmovae rax, r10
    rax = v18810;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18831;

    // 0x1801f4990: cmovae rax, r10
    rax = v18835;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18856;

    // 0x1801f4990: cmovae rax, r10
    rax = v18860;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18881;

    // 0x1801f4990: cmovae rax, r10
    rax = v18885;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18906;

    // 0x1801f4990: cmovae rax, r10
    rax = v18910;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18931;

    // 0x1801f4990: cmovae rax, r10
    rax = v18935;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18956;

    // 0x1801f4990: cmovae rax, r10
    rax = v18960;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v18981;

    // 0x1801f4990: cmovae rax, r10
    rax = v18985;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19006;

    // 0x1801f4990: cmovae rax, r10
    rax = v19010;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19031;

    // 0x1801f4990: cmovae rax, r10
    rax = v19035;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19056;

    // 0x1801f4990: cmovae rax, r10
    rax = v19060;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19081;

    // 0x1801f4990: cmovae rax, r10
    rax = v19085;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19106;

    // 0x1801f4990: cmovae rax, r10
    rax = v19110;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19131;

    // 0x1801f4990: cmovae rax, r10
    rax = v19135;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19156;

    // 0x1801f4990: cmovae rax, r10
    rax = v19160;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19181;

    // 0x1801f4990: cmovae rax, r10
    rax = v19185;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19206;

    // 0x1801f4990: cmovae rax, r10
    rax = v19210;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19231;

    // 0x1801f4990: cmovae rax, r10
    rax = v19235;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19256;

    // 0x1801f4990: cmovae rax, r10
    rax = v19260;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19281;

    // 0x1801f4990: cmovae rax, r10
    rax = v19285;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19306;

    // 0x1801f4990: cmovae rax, r10
    rax = v19310;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19331;

    // 0x1801f4990: cmovae rax, r10
    rax = v19335;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19356;

    // 0x1801f4990: cmovae rax, r10
    rax = v19360;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19381;

    // 0x1801f4990: cmovae rax, r10
    rax = v19385;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19406;

    // 0x1801f4990: cmovae rax, r10
    rax = v19410;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19431;

    // 0x1801f4990: cmovae rax, r10
    rax = v19435;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19456;

    // 0x1801f4990: cmovae rax, r10
    rax = v19460;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19481;

    // 0x1801f4990: cmovae rax, r10
    rax = v19485;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19506;

    // 0x1801f4990: cmovae rax, r10
    rax = v19510;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19531;

    // 0x1801f4990: cmovae rax, r10
    rax = v19535;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19556;

    // 0x1801f4990: cmovae rax, r10
    rax = v19560;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19581;

    // 0x1801f4990: cmovae rax, r10
    rax = v19585;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19606;

    // 0x1801f4990: cmovae rax, r10
    rax = v19610;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19631;

    // 0x1801f4990: cmovae rax, r10
    rax = v19635;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19656;

    // 0x1801f4990: cmovae rax, r10
    rax = v19660;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19681;

    // 0x1801f4990: cmovae rax, r10
    rax = v19685;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19706;

    // 0x1801f4990: cmovae rax, r10
    rax = v19710;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19731;

    // 0x1801f4990: cmovae rax, r10
    rax = v19735;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19756;

    // 0x1801f4990: cmovae rax, r10
    rax = v19760;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19781;

    // 0x1801f4990: cmovae rax, r10
    rax = v19785;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19806;

    // 0x1801f4990: cmovae rax, r10
    rax = v19810;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19831;

    // 0x1801f4990: cmovae rax, r10
    rax = v19835;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19856;

    // 0x1801f4990: cmovae rax, r10
    rax = v19860;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19881;

    // 0x1801f4990: cmovae rax, r10
    rax = v19885;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19906;

    // 0x1801f4990: cmovae rax, r10
    rax = v19910;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19931;

    // 0x1801f4990: cmovae rax, r10
    rax = v19935;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19956;

    // 0x1801f4990: cmovae rax, r10
    rax = v19960;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v19981;

    // 0x1801f4990: cmovae rax, r10
    rax = v19985;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20006;

    // 0x1801f4990: cmovae rax, r10
    rax = v20010;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20031;

    // 0x1801f4990: cmovae rax, r10
    rax = v20035;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20056;

    // 0x1801f4990: cmovae rax, r10
    rax = v20060;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20081;

    // 0x1801f4990: cmovae rax, r10
    rax = v20085;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20106;

    // 0x1801f4990: cmovae rax, r10
    rax = v20110;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20131;

    // 0x1801f4990: cmovae rax, r10
    rax = v20135;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20156;

    // 0x1801f4990: cmovae rax, r10
    rax = v20160;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20181;

    // 0x1801f4990: cmovae rax, r10
    rax = v20185;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20206;

    // 0x1801f4990: cmovae rax, r10
    rax = v20210;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20231;

    // 0x1801f4990: cmovae rax, r10
    rax = v20235;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20256;

    // 0x1801f4990: cmovae rax, r10
    rax = v20260;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20281;

    // 0x1801f4990: cmovae rax, r10
    rax = v20285;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20306;

    // 0x1801f4990: cmovae rax, r10
    rax = v20310;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20331;

    // 0x1801f4990: cmovae rax, r10
    rax = v20335;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20356;

    // 0x1801f4990: cmovae rax, r10
    rax = v20360;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20381;

    // 0x1801f4990: cmovae rax, r10
    rax = v20385;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20406;

    // 0x1801f4990: cmovae rax, r10
    rax = v20410;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20431;

    // 0x1801f4990: cmovae rax, r10
    rax = v20435;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20456;

    // 0x1801f4990: cmovae rax, r10
    rax = v20460;

    // 0x1801f4999: cmovb rdx, rcx
    rdx = v20481;

    // 0x1801f499d: mov r10, qword ptr [r10 + rdx]
    r10 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t315;
    *(uint8_t*)0x7fff001fee7e = t316;
    *(uint8_t*)0x7fff001fee7d = t317;
    *(uint8_t*)0x7fff001fee7c = t318;
    *(uint8_t*)0x7fff001fee7b = t319;
    *(uint8_t*)0x7fff001fee7a = t320;
    *(uint8_t*)0x7fff001fee79 = t321;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t329;
    *(uint8_t*)0x7fff001feebe = t330;
    *(uint8_t*)0x7fff001feebd = t331;
    *(uint8_t*)0x7fff001feebc = t332;
    *(uint8_t*)0x7fff001feebb = t333;
    *(uint8_t*)0x7fff001feeba = t334;
    *(uint8_t*)0x7fff001feeb9 = t335;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t336;
    *(uint8_t*)0x7fff001feec6 = t337;
    *(uint8_t*)0x7fff001feec5 = t338;
    *(uint8_t*)0x7fff001feec4 = t339;
    *(uint8_t*)0x7fff001feec3 = t340;
    *(uint8_t*)0x7fff001feec2 = t341;
    *(uint8_t*)0x7fff001feec1 = t342;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t343;
    *(uint8_t*)0x7fff001feee6 = t344;
    *(uint8_t*)0x7fff001feee5 = t345;
    *(uint8_t*)0x7fff001feee4 = t346;
    *(uint8_t*)0x7fff001feee3 = t347;
    *(uint8_t*)0x7fff001feee2 = t348;
    *(uint8_t*)0x7fff001feee1 = t349;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t350;
    *(uint8_t*)0x7fff001feefe = t351;
    *(uint8_t*)0x7fff001feefd = t352;
    *(uint8_t*)0x7fff001feefc = t353;
    *(uint8_t*)0x7fff001feefb = t354;
    *(uint8_t*)0x7fff001feefa = t355;
    *(uint8_t*)0x7fff001feef9 = t356;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t357;
    *(uint8_t*)0x7fff001fef0e = t358;
    *(uint8_t*)0x7fff001fef0d = t359;
    *(uint8_t*)0x7fff001fef0c = t360;
    *(uint8_t*)0x7fff001fef0b = t361;
    *(uint8_t*)0x7fff001fef0a = t362;
    *(uint8_t*)0x7fff001fef09 = t363;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t364;
    *(uint8_t*)0x7fff001fef36 = t365;
    *(uint8_t*)0x7fff001fef35 = t366;
    *(uint8_t*)0x7fff001fef34 = t367;
    *(uint8_t*)0x7fff001fef33 = t368;
    *(uint8_t*)0x7fff001fef32 = t369;
    *(uint8_t*)0x7fff001fef31 = t370;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t378;
    *(uint8_t*)0x7fff001fef7e = t379;
    *(uint8_t*)0x7fff001fef7d = t380;
    *(uint8_t*)0x7fff001fef7c = t381;
    *(uint8_t*)0x7fff001fef7b = t382;
    *(uint8_t*)0x7fff001fef7a = t383;
    *(uint8_t*)0x7fff001fef79 = t384;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t385;
    *(uint8_t*)0x7fff001fefbe = t386;
    *(uint8_t*)0x7fff001fefbd = t387;
    *(uint8_t*)0x7fff001fefbc = t388;
    *(uint8_t*)0x7fff001fefbb = t389;
    *(uint8_t*)0x7fff001fefba = t390;
    *(uint8_t*)0x7fff001fefb9 = t391;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803e6f3b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c7f56: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c7f67: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c6b942: push rbp
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c6b951: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x180c6b95a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t392;
    *(uint8_t*)0x7fff001fedc6 = t393;
    *(uint8_t*)0x7fff001fedc5 = t394;
    *(uint8_t*)0x7fff001fedc4 = t395;
    *(uint8_t*)0x7fff001fedc3 = t396;
    *(uint8_t*)0x7fff001fedc2 = t397;
    *(uint8_t*)0x7fff001fedc1 = t398;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x180c6b963: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x180c6b96f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t399;
    *(uint8_t*)0x7fff001fed6e = t400;
    *(uint8_t*)0x7fff001fed6d = t401;
    *(uint8_t*)0x7fff001fed6c = t402;
    *(uint8_t*)0x7fff001fed6b = t403;
    *(uint8_t*)0x7fff001fed6a = t404;
    *(uint8_t*)0x7fff001fed69 = t405;
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x180c6b97e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t406;
    *(uint8_t*)0x7fff001fedb6 = t407;
    *(uint8_t*)0x7fff001fedb5 = t408;
    *(uint8_t*)0x7fff001fedb4 = t409;
    *(uint8_t*)0x7fff001fedb3 = t410;
    *(uint8_t*)0x7fff001fedb2 = t411;
    *(uint8_t*)0x7fff001fedb1 = t412;
    *(uint64_t*)0x7fff001fedb0 = v2844;

    // 0x180c6b9ab: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x70bd6f14347c63d8;

    // 0x180c6b9b2: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2887;

    // 0x180c6b9db: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t413;
    *(uint8_t*)0x7fff001fee06 = t414;
    *(uint8_t*)0x7fff001fee05 = t415;
    *(uint8_t*)0x7fff001fee04 = t416;
    *(uint8_t*)0x7fff001fee03 = t417;
    *(uint8_t*)0x7fff001fee02 = t418;
    *(uint8_t*)0x7fff001fee01 = t419;
    *(uint64_t*)0x7fff001fee00 = v2930;

    // 0x180c6b9e6: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2857;

    // 0x180c6b9f5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t420;
    *(uint8_t*)0x7fff001fed66 = t421;
    *(uint8_t*)0x7fff001fed65 = t422;
    *(uint8_t*)0x7fff001fed64 = t423;
    *(uint8_t*)0x7fff001fed63 = t424;
    *(uint8_t*)0x7fff001fed62 = t425;
    *(uint8_t*)0x7fff001fed61 = t426;
    *(uint64_t*)0x7fff001fed60 = v2974;

    // 0x180c6ba04: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t427;
    *(uint8_t*)0x7fff001fedf6 = t428;
    *(uint8_t*)0x7fff001fedf5 = t429;
    *(uint8_t*)0x7fff001fedf4 = t430;
    *(uint8_t*)0x7fff001fedf3 = t431;
    *(uint8_t*)0x7fff001fedf2 = t432;
    *(uint8_t*)0x7fff001fedf1 = t433;
    *(uint64_t*)0x7fff001fedf0 = v2987;

    // 0x180c6ba10: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3000;

    // 0x180c6ba1f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t434;
    *(uint8_t*)0x7fff001fedee = t435;
    *(uint8_t*)0x7fff001feded = t436;
    *(uint8_t*)0x7fff001fedec = t437;
    *(uint8_t*)0x7fff001fedeb = t438;
    *(uint8_t*)0x7fff001fedea = t439;
    *(uint8_t*)0x7fff001fede9 = t440;
    *(uint64_t*)0x7fff001fede8 = v3013;

    // 0x180c6bb24: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2859;

    // 0x180c6bb55: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bb78: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bb7f: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180c6bb8e: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bba1: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bbd8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3600;

    // 0x180c6bbe6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3613;

    // 0x180c6bbf2: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2902;

    // 0x180c6bc0d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4b8eb6af6028a736;

    // 0x180c6bc13: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3680;

    // 0x180c6bc20: mov eax, r8d
    *(bytes<0>*)<sym> = t441;

    // 0x180c6bc23: and eax, ecx
    *(bytes<0>*)<sym> = t442;

    // 0x180c6bc27: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t443;
    *(uint8_t*)0x7fff001fee0a = t444;
    *(uint8_t*)0x7fff001fee09 = t445;
    *(uint32_t*)0x7fff001fee08 = v3700;

    // 0x180c6bc2a: lea r14d, [r8 + 0x30]
    *(bytes<0>*)<sym> = t446;

    // 0x180c6bc2e: and r14d, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x180c6bc38: mov eax, r15d
    *(bytes<0>*)<sym> = t448;

    // 0x180c6bc3b: and eax, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x180c6bc3f: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t450;
    *(uint8_t*)0x7fff001fee2a = t451;
    *(uint8_t*)0x7fff001fee29 = t452;
    *(uint32_t*)0x7fff001fee28 = v3740;

    // 0x180c6bc42: cmp r14d, edx
    *(bytes<0>*)<sym> = t453;

    // 0x180c6bc45: mov eax, r15d
    *(bytes<0>*)<sym> = t448;

    // 0x180c6bc48: adc eax, 0
    *(bytes<0>*)<sym> = t454;

    // 0x180c6bc54: and esi, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x180c6bc5d: mov eax, edx
    *(bytes<0>*)<sym> = t456;

    // 0x180c6bc5f: and eax, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x180c6bc61: cmp esi, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x180c6bc63: mov esi, edx
    *(bytes<0>*)<sym> = t456;

    // 0x180c6bc65: adc esi, 0
    *(bytes<0>*)<sym> = t459;

    // 0x180c6bc7e: and ebx, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x180c6bc87: cmp eax, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x180c6bc97: movzx r10d, bl
    *(bytes<0>*)<sym> = t462;
    *(bytes<0>*)<sym> = t463;

    // 0x180c6bcb3: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v3940;

    // 0x180c6bcc6: lea r11d, [r8 + 0x38]
    *(bytes<0>*)<sym> = t464;

    // 0x180c6bcf9: and r11d, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x180c6bcfc: cmp r11d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t466;

    // 0x180c6bd00: adc r15d, 0
    *(bytes<0>*)<sym> = t467;

    // 0x180c6bd0e: and ebx, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x180c6bd10: cmp ebx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t469;

    // 0x180c6bd13: adc edx, 0
    *(bytes<0>*)<sym> = t470;

    // 0x180c6bd2c: and ebx, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x180c6bd2e: cmp eax, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x180c6bd4c: movzx eax, al
    *(bytes<0>*)<sym> = t473;
    *(bytes<0>*)<sym> = t474;

    // 0x180c6bd7f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4227;

    // 0x180c6bd90: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4247;

    // 0x180c6bd9f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4276;

    // 0x180c6bda7: lea ebx, [r10 + 0x30]
    *(bytes<0>*)<sym> = t475;

    // 0x180c6bdab: and ebx, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x180c6bdb6: cmp ebx, 0x30
    *(bytes<0>*)<sym> = t477;

    // 0x180c6bdbc: add edx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x180c6bdd2: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t479;

    // 0x180c6bddc: and r8d, eax
    *(bytes<0>*)<sym> = t480;

    // 0x180c6bddf: add r8d, esi
    *(bytes<0>*)<sym> = t481;

    // 0x180c6bde2: or edx, r8d
    *(bytes<0>*)<sym> = t482;

    // 0x180c6bdf3: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t483;

    // 0x180c6be01: movzx eax, al
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x180c6be10: sub qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t486;
    *(uint8_t*)0x7fff001fee16 = t487;
    *(uint8_t*)0x7fff001fee15 = t488;
    *(uint8_t*)0x7fff001fee14 = t489;
    *(uint8_t*)0x7fff001fee13 = t490;
    *(uint8_t*)0x7fff001fee12 = t491;
    *(uint8_t*)0x7fff001fee11 = t492;
    *(uint64_t*)0x7fff001fee10 = t73;

    // 0x180c6be27: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4134;

    // 0x180c6be35: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4223;

    // 0x180c6be3f: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6be47: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6be78: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6be82: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6be9c: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6beec: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6befb: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bf10: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bfb0: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v5008;

    // 0x180c6bfd3: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5117;

    // 0x180c6c02b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6c038: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5305;

    // 0x180c6c144: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v5629;

    // 0x180c6c14e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5649;

    // 0x180c6c174: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5701;

    // 0x180c6c1ba: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5781;

    // 0x180c6c27d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6006;

    // 0x180c6c293: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v6029;

    // 0x180c6c2f6: cmp r8, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x180c6c32b: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v6208;

    // 0x180c6c339: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t494;
    *(uint8_t*)0x7fff001fedce = t495;
    *(uint8_t*)0x7fff001fedcd = t496;
    *(uint8_t*)0x7fff001fedcc = t497;
    *(uint8_t*)0x7fff001fedcb = t498;
    *(uint8_t*)0x7fff001fedca = t499;
    *(uint8_t*)0x7fff001fedc9 = t500;
    *(uint64_t*)0x7fff001fedc8 = v6237;

    // 0x180c6c41d: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6503;

    // 0x180c6c46d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x180c6c4af: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6659;

    // 0x180c6c53a: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v6850;

    // 0x180c6c564: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6911;

    // 0x180c6c5b6: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v7021;

    // 0x180c6c5c4: mov qword ptr [rcx], rbx
    *(uint64_t*)0x7fff001fee40 = v6919;

    // 0x180c6c5c7: mov qword ptr [rcx + 0x38], r9
    *(uint64_t*)0x7fff001fee78 = v7043;

    // 0x180c6c618: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v6905;

    // 0x180c6c61f: mov qword ptr [rcx + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v7196;

    // 0x180c6c62f: cmp qword ptr [rbp - 0xb0], 0
    *(bytes<0>*)<sym> = v5781;

    // 0x180c6c687: mov qword ptr [rcx + 0x80], rsi
    *(uint64_t*)0x7fff001feec0 = v7358;

    // 0x180c6c6d7: mov qword ptr [rcx + 0xc8], rsi
    *(uint64_t*)0x7fff001fef08 = v7447;

    // 0x180c6c7b9: mov qword ptr [r12 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v7646;

    // 0x180c6c81d: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7785;

    // 0x180c6c82f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7804;

    // 0x180c6c841: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7817;

    // 0x180c6c85b: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t502;
    *(uint8_t*)0x7fff001feff6 = t503;
    *(uint8_t*)0x7fff001feff5 = t504;
    *(uint8_t*)0x7fff001feff4 = t505;
    *(uint8_t*)0x7fff001feff3 = t506;
    *(uint8_t*)0x7fff001feff2 = t507;
    *(uint8_t*)0x7fff001feff1 = t508;
    *(uint64_t*)0x7fff001feff0 = v7840;

    // 0x180002780: push r15
    *(uint8_t*)0x7fff001feff7 = t509;
    *(uint8_t*)0x7fff001feff6 = t510;
    *(uint8_t*)0x7fff001feff5 = t511;
    *(uint8_t*)0x7fff001feff4 = t512;
    *(uint8_t*)0x7fff001feff3 = t513;
    *(uint8_t*)0x7fff001feff2 = t514;
    *(uint8_t*)0x7fff001feff1 = t515;
    *(uint64_t*)0x7fff001feff0 = v8023;

    // 0x180002782: push r14
    *(uint8_t*)0x7fff001fefef = t516;
    *(uint8_t*)0x7fff001fefee = t517;
    *(uint8_t*)0x7fff001fefed = t518;
    *(uint8_t*)0x7fff001fefec = t519;
    *(uint8_t*)0x7fff001fefeb = t520;
    *(uint8_t*)0x7fff001fefea = t521;
    *(uint8_t*)0x7fff001fefe9 = t522;
    *(uint64_t*)0x7fff001fefe8 = v8027;

    // 0x180002784: push r13
    *(uint8_t*)0x7fff001fefe7 = t523;
    *(uint8_t*)0x7fff001fefe6 = t524;
    *(uint8_t*)0x7fff001fefe5 = t525;
    *(uint8_t*)0x7fff001fefe4 = t526;
    *(uint8_t*)0x7fff001fefe3 = t527;
    *(uint8_t*)0x7fff001fefe2 = t528;
    *(uint8_t*)0x7fff001fefe1 = t529;
    *(uint64_t*)0x7fff001fefe0 = v8047;

    // 0x180002786: push r12
    *(uint64_t*)0x7fff001fefd8 = v8037;

    // 0x180002788: push rsi
    *(uint8_t*)0x7fff001fefd7 = t530;
    *(uint8_t*)0x7fff001fefd6 = t531;
    *(uint8_t*)0x7fff001fefd5 = t532;
    *(uint8_t*)0x7fff001fefd4 = t533;
    *(uint8_t*)0x7fff001fefd3 = t534;
    *(uint8_t*)0x7fff001fefd2 = t535;
    *(uint8_t*)0x7fff001fefd1 = t536;
    *(uint64_t*)0x7fff001fefd0 = v8043;

    // 0x180002789: push rdi
    *(uint8_t*)0x7fff001fefcf = t537;
    *(uint8_t*)0x7fff001fefce = t538;
    *(uint8_t*)0x7fff001fefcd = t539;
    *(uint8_t*)0x7fff001fefcc = t540;
    *(uint8_t*)0x7fff001fefcb = t541;
    *(uint8_t*)0x7fff001fefca = t542;
    *(uint8_t*)0x7fff001fefc9 = t543;
    *(uint64_t*)0x7fff001fefc8 = v8001;

    // 0x18000278a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t544;
    *(uint8_t*)0x7fff001fefc6 = t545;
    *(uint8_t*)0x7fff001fefc5 = t546;
    *(uint8_t*)0x7fff001fefc4 = t547;
    *(uint8_t*)0x7fff001fefc3 = t548;
    *(uint8_t*)0x7fff001fefc2 = t549;
    *(uint8_t*)0x7fff001fefc1 = t550;
    *(uint64_t*)0x7fff001fefc0 = v8057;

    // 0x18000278b: push rbx
    *(uint8_t*)0x7fff001fefbf = t551;
    *(uint8_t*)0x7fff001fefbe = t552;
    *(uint8_t*)0x7fff001fefbd = t553;
    *(uint8_t*)0x7fff001fefbc = t554;
    *(uint8_t*)0x7fff001fefbb = t555;
    *(uint8_t*)0x7fff001fefba = t556;
    *(uint8_t*)0x7fff001fefb9 = t557;
    *(uint64_t*)0x7fff001fefb8 = v8035;

    // 0x1800027e1: cmp rbx, rbp
    *(bytes<0>*)<sym> = v8183;

    // 0x180002968: cmp rbp, r15
    *(bytes<0>*)<sym> = 0xb8316039a473545;

    // 0x180002970: mov qword ptr [r9 + 0x10], rbx
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint64_t*)0x7fff001ff190 = v8183;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x18000297f: mov byte ptr [rdi + rbx], 0
    *(uint8_t*)0x7fff001ff180 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t558;
    *(uint8_t*)0x7fff001fee4e = t559;
    *(uint8_t*)0x7fff001fee4d = t560;
    *(uint8_t*)0x7fff001fee4c = t561;
    *(uint8_t*)0x7fff001fee4b = t562;
    *(uint8_t*)0x7fff001fee4a = t563;
    *(uint8_t*)0x7fff001fee49 = t564;
    *(uint64_t*)0x7fff001fee48 = v8347;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8302;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8416;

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
    *(uint64_t*)0x7fff001fee78 = v8288;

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
    *(uint64_t*)0x7fff001fee28 = v8430;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t565;
    *(uint8_t*)0x7fff001fee26 = t566;
    *(uint8_t*)0x7fff001fee25 = t567;
    *(uint8_t*)0x7fff001fee24 = t568;
    *(uint8_t*)0x7fff001fee23 = t569;
    *(uint8_t*)0x7fff001fee22 = t570;
    *(uint8_t*)0x7fff001fee21 = t571;
    *(uint64_t*)0x7fff001fee20 = v8341;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8541;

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
    *(uint64_t*)0x7fff001feeb8 = v8286;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8017;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8019;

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
    *(uint8_t*)0x7fff001feee7 = t572;
    *(uint8_t*)0x7fff001feee6 = t573;
    *(uint8_t*)0x7fff001feee5 = t574;
    *(uint8_t*)0x7fff001feee4 = t575;
    *(uint8_t*)0x7fff001feee3 = t576;
    *(uint8_t*)0x7fff001feee2 = t577;
    *(uint8_t*)0x7fff001feee1 = t578;
    *(uint64_t*)0x7fff001feee0 = v8362;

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
    *(uint8_t*)0x7fff001feeff = t579;
    *(uint8_t*)0x7fff001feefe = t580;
    *(uint8_t*)0x7fff001feefd = t581;
    *(uint8_t*)0x7fff001feefc = t582;
    *(uint8_t*)0x7fff001feefb = t583;
    *(uint8_t*)0x7fff001feefa = t584;
    *(uint8_t*)0x7fff001feef9 = t585;
    *(uint64_t*)0x7fff001feef8 = v8359;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8557;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8705;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v8318;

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
    *(uint8_t*)0x7fff001fef37 = t586;
    *(uint8_t*)0x7fff001fef36 = t587;
    *(uint8_t*)0x7fff001fef35 = t588;
    *(uint8_t*)0x7fff001fef34 = t589;
    *(uint8_t*)0x7fff001fef33 = t590;
    *(uint8_t*)0x7fff001fef32 = t591;
    *(uint8_t*)0x7fff001fef31 = t592;
    *(uint64_t*)0x7fff001fef30 = v8554;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8353;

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
    *(uint8_t*)0x7fff001fef67 = t593;
    *(uint8_t*)0x7fff001fef66 = t594;
    *(uint8_t*)0x7fff001fef65 = t595;
    *(uint8_t*)0x7fff001fef64 = t596;
    *(uint8_t*)0x7fff001fef63 = t597;
    *(uint8_t*)0x7fff001fef62 = t598;
    *(uint8_t*)0x7fff001fef61 = t599;
    *(uint64_t*)0x7fff001fef60 = v8350;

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
    *(uint8_t*)0x7fff001fef7f = t600;
    *(uint8_t*)0x7fff001fef7e = t601;
    *(uint8_t*)0x7fff001fef7d = t602;
    *(uint8_t*)0x7fff001fef7c = t603;
    *(uint8_t*)0x7fff001fef7b = t604;
    *(uint8_t*)0x7fff001fef7a = t605;
    *(uint8_t*)0x7fff001fef79 = t606;
    *(uint64_t*)0x7fff001fef78 = v8356;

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
    *(uint64_t*)0x7fff001fefb0 = v8718;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t607;
    *(uint8_t*)0x7fff001fefbe = t608;
    *(uint8_t*)0x7fff001fefbd = t609;
    *(uint8_t*)0x7fff001fefbc = t610;
    *(uint8_t*)0x7fff001fefbb = t611;
    *(uint8_t*)0x7fff001fefba = t612;
    *(uint8_t*)0x7fff001fefb9 = t613;
    *(uint64_t*)0x7fff001fefb8 = v8344;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8304;

    // 0x18039bf32: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8984;

    // 0x1814f914e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9017;

    // 0x1814f915f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9038;

    // 0x1806f7935: push rbp
    *(uint8_t*)0x7fff001fee37 = t607;
    *(uint8_t*)0x7fff001fee36 = t608;
    *(uint8_t*)0x7fff001fee35 = t609;
    *(uint8_t*)0x7fff001fee34 = t610;
    *(uint8_t*)0x7fff001fee33 = t611;
    *(uint8_t*)0x7fff001fee32 = t612;
    *(uint8_t*)0x7fff001fee31 = t613;
    *(uint64_t*)0x7fff001fee30 = v8344;

    // 0x1806f7944: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xe0;
    *(uint8_t*)0x7fff001fed9e = 0xc8;
    *(uint8_t*)0x7fff001fed9d = 0xb6;
    *(uint8_t*)0x7fff001fed9c = 0x6c;
    *(uint8_t*)0x7fff001fed9b = 0x78;
    *(uint8_t*)0x7fff001fed9a = 0xcd;
    *(uint8_t*)0x7fff001fed99 = 0xde;
    *(uint64_t*)0x7fff001fed98 = v9099;

    // 0x1806f7950: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t614;
    *(uint8_t*)0x7fff001fee2e = t615;
    *(uint8_t*)0x7fff001fee2d = t616;
    *(uint8_t*)0x7fff001fee2c = t617;
    *(uint8_t*)0x7fff001fee2b = t618;
    *(uint8_t*)0x7fff001fee2a = t619;
    *(uint8_t*)0x7fff001fee29 = t620;
    *(uint64_t*)0x7fff001fee28 = v9112;

    // 0x1806f7959: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9125;

    // 0x1806f7962: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v9138;

    // 0x1806f7995: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xbe349c3e3249dede;

    // 0x1806f79c3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v9219;

    // 0x1806f79ce: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v9185;

    // 0x1806f79d8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v9153;

    // 0x1806f79e3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v9276;

    // 0x1806f79f1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t621;
    *(uint8_t*)0x7fff001fed3e = t622;
    *(uint8_t*)0x7fff001fed3d = t623;
    *(uint8_t*)0x7fff001fed3c = t624;
    *(uint8_t*)0x7fff001fed3b = t625;
    *(uint8_t*)0x7fff001fed3a = t626;
    *(uint8_t*)0x7fff001fed39 = t627;
    *(uint64_t*)0x7fff001fed38 = v9289;

    // 0x1806f7a06: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t628;
    *(uint8_t*)0x7fff001fed46 = t629;
    *(uint8_t*)0x7fff001fed45 = t630;
    *(uint8_t*)0x7fff001fed44 = t631;
    *(uint8_t*)0x7fff001fed43 = t632;
    *(uint8_t*)0x7fff001fed42 = t633;
    *(uint8_t*)0x7fff001fed41 = t634;
    *(uint64_t*)0x7fff001fed40 = v9304;

    // 0x1806f7a14: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t635;
    *(uint8_t*)0x7fff001fed5e = t636;
    *(uint8_t*)0x7fff001fed5d = t637;
    *(uint8_t*)0x7fff001fed5c = t638;
    *(uint8_t*)0x7fff001fed5b = t639;
    *(uint8_t*)0x7fff001fed5a = t640;
    *(uint8_t*)0x7fff001fed59 = t641;
    *(uint64_t*)0x7fff001fed58 = v9317;

    // 0x1806f7a22: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf1;
    *(uint64_t*)0x7fff001fedc8 = v9330;

    // 0x1806f7a2d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x80;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9343;

    // 0x1806f7a42: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9358;

    // 0x1806f7a7e: cmp r12, r8
    *(bytes<0>*)<sym> = 0x7195ae1cd6f0c331;

    // 0x1806f7a91: cmp r12, r14
    *(bytes<0>*)<sym> = 0x7195ae1cd6f0c332;

    // 0x1806f7ae9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9500;

    // 0x1806f7af6: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x1806f7b0d: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f7b5e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3f71178765b6f046;

    // 0x1806f7b90: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9721;

    // 0x1806f7bda: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x9d;
    *(uint8_t*)0x7fff001fed66 = 0xee;
    *(uint8_t*)0x7fff001fed65 = 0x7d;
    *(uint8_t*)0x7fff001fed64 = 0x2c;
    *(uint8_t*)0x7fff001fed63 = 0xe0;
    *(uint8_t*)0x7fff001fed62 = 0xad;
    *(uint8_t*)0x7fff001fed61 = 0x52;
    *(uint64_t*)0x7fff001fed60 = v9857;

    // 0x1806f7c20: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x4a;
    *(uint8_t*)0x7fff001fed6e = 0xa9;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0x5a;
    *(uint8_t*)0x7fff001fed6b = 0xd5;
    *(uint8_t*)0x7fff001fed6a = 0x19;
    *(uint8_t*)0x7fff001fed69 = 0x6f;
    *(uint64_t*)0x7fff001fed68 = v9927;

    // 0x1806f7c8c: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x98;
    *(uint8_t*)0x7fff001fed56 = 0x12;
    *(uint8_t*)0x7fff001fed55 = 0xb6;
    *(uint8_t*)0x7fff001fed54 = 0x42;
    *(uint8_t*)0x7fff001fed53 = 0xa;
    *(uint8_t*)0x7fff001fed52 = 0x20;
    *(uint8_t*)0x7fff001fed51 = 0x5;
    *(uint64_t*)0x7fff001fed50 = v10061;

    // 0x1806f7cb5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10112;

    // 0x1806f7cc9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10001;

    // 0x1806f7d02: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10210;

    // 0x1806f7d4c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x33bf2094106a0b58;

    // 0x1806f7d52: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10314;

    // 0x1806f7d63: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10331;

    // 0x1806f7e28: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10561;

    // 0x1806f7e74: cmp r11, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x1806f7ea5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10711;

    // 0x1806f7f8e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10995;

    // 0x1806f7fd8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2a3c54b1462f97f8;

    // 0x1806f801a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xb5;
    *(uint8_t*)0x7fff001fed7e = 0xc4;
    *(uint8_t*)0x7fff001fed7d = 0xf6;
    *(uint8_t*)0x7fff001fed7c = 0x48;
    *(uint8_t*)0x7fff001fed7b = 0x4a;
    *(uint8_t*)0x7fff001fed7a = 0xcc;
    *(uint8_t*)0x7fff001fed79 = 0x7b;
    *(uint64_t*)0x7fff001fed78 = v11160;

    // 0x1806f8122: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11102;

    // 0x1806f814f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11491;

    // 0x1806f81be: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11586;

    // 0x1806f81c9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xcc;
    *(uint8_t*)0x7fff001fee26 = 0xf1;
    *(uint8_t*)0x7fff001fee25 = 0xda;
    *(uint8_t*)0x7fff001fee24 = 0xdd;
    *(uint8_t*)0x7fff001fee23 = 0xe6;
    *(uint8_t*)0x7fff001fee22 = 0xd3;
    *(uint8_t*)0x7fff001fee21 = 0xde;
    *(uint64_t*)0x7fff001fee20 = v11694;

    // 0x1806f81ec: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v11745;

    // 0x1806f8204: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11783;

    // 0x1806f8212: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11805;

    // 0x1806f821e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf1;
    *(uint64_t*)0x7fff001fedf8 = v11826;

    // 0x1806f8229: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11849;

    // 0x1806f8237: mov r13d, r9d
    *(bytes<0>*)<sym> = t643;

    // 0x1806f823f: and r13d, edx
    *(bytes<0>*)<sym> = t644;

    // 0x1806f8247: mov ecx, r9d
    *(bytes<0>*)<sym> = t643;

    // 0x1806f824a: and ecx, eax
    *(bytes<0>*)<sym> = t645;

    // 0x1806f824c: add ecx, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x1806f824e: add eax, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x1806f8251: and eax, edx
    *(bytes<0>*)<sym> = t648;

    // 0x1806f8253: neg ecx
    *(bytes<0>*)<sym> = t649;

    // 0x1806f8255: add ecx, r9d
    *(bytes<0>*)<sym> = t650;

    // 0x1806f8258: add ecx, 0x4ff913
    *(bytes<0>*)<sym> = t651;

    // 0x1806f825e: and ecx, edx
    *(bytes<0>*)<sym> = t652;

    // 0x1806f8267: mov r8d, esi
    *(bytes<0>*)<sym> = t653;

    // 0x1806f826a: and r8d, edx
    *(bytes<0>*)<sym> = t654;

    // 0x1806f827a: and ebx, 0xff8d920a
    *(bytes<0>*)<sym> = t655;

    // 0x1806f8282: cmp ecx, eax
    *(bytes<0>*)<sym> = t656;

    // 0x1806f8288: cmp eax, r13d
    *(bytes<0>*)<sym> = t657;

    // 0x1806f828b: adc esi, 0xffc6c905
    *(bytes<0>*)<sym> = t658;

    // 0x1806f8293: sub eax, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x1806f8295: sub eax, edi
    *(bytes<0>*)<sym> = t660;

    // 0x1806f82a0: and edx, r15d
    *(bytes<0>*)<sym> = t661;

    // 0x1806f82a3: and esi, r15d
    *(bytes<0>*)<sym> = t662;

    // 0x1806f82b1: and r9d, 0x446b
    *(bytes<0>*)<sym> = t663;

    // 0x1806f82ba: cmp edx, esi
    *(bytes<0>*)<sym> = t664;

    // 0x1806f82d7: mov qword ptr [rdx + r15], r14
    *(uint8_t*)0x7fff001fed2f = 0x4a;
    *(uint8_t*)0x7fff001fed2e = 0xa9;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0x5a;
    *(uint8_t*)0x7fff001fed2b = 0xd5;
    *(uint8_t*)0x7fff001fed2a = 0x19;
    *(uint8_t*)0x7fff001fed29 = 0x6f;
    *(uint64_t*)0x7fff001fed28 = v12126;

    // 0x1806f82db: or ebx, edi
    *(bytes<0>*)<sym> = t665;

    // 0x1806f82dd: neg ebx
    *(bytes<0>*)<sym> = t666;

    // 0x1806f82e1: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t667;

    // 0x1806f82ea: and edx, edi
    *(bytes<0>*)<sym> = t668;

    // 0x1806f82ec: or edx, eax
    *(bytes<0>*)<sym> = t669;

    // 0x1806f82ee: add edx, r9d
    *(bytes<0>*)<sym> = t670;

    // 0x1806f82f1: cmp esi, r8d
    *(bytes<0>*)<sym> = t671;

    // 0x1806f82fc: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = 0xcc;
    *(uint8_t*)0x7fff001fee46 = 0xf1;
    *(uint8_t*)0x7fff001fee45 = 0xda;
    *(uint8_t*)0x7fff001fee44 = 0xdd;
    *(uint8_t*)0x7fff001fee43 = 0xe6;
    *(uint8_t*)0x7fff001fee42 = 0xd3;
    *(uint8_t*)0x7fff001fee41 = 0xde;
    *(uint64_t*)0x7fff001fee40 = v12207;

    // 0x1806f8303: mov qword ptr [r8 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v12220;

    // 0x1806f830c: sub r13d, edx
    *(bytes<0>*)<sym> = t672;

    // 0x1806f831c: add r13d, 0x2235
    *(bytes<0>*)<sym> = t673;

    // 0x1806f8338: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12295;

    // 0x1806f8365: mov qword ptr [r8 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v12361;

    // 0x1806f8374: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12382;

    // 0x1806f845d: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v12632;

    // 0x1806f8479: mov qword ptr [r9 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v12667;

    // 0x1806f8498: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v12724;

    // 0x1806f84fa: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f8501: cmp rdi, r9
    *(bytes<0>*)<sym> = v12832;

    // 0x1806f8553: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf1;
    *(uint64_t*)0x7fff001fefb0 = v12999;

    // 0x1806f8588: mov qword ptr [r13 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v13048;

    // 0x1806f85e2: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x20;
    *(uint8_t*)0x7fff001fefde = 0xda;
    *(uint8_t*)0x7fff001fefdd = 0x75;
    *(uint8_t*)0x7fff001fefdc = 0x15;
    *(uint8_t*)0x7fff001fefdb = 0xe0;
    *(uint8_t*)0x7fff001fefda = 0x97;
    *(uint8_t*)0x7fff001fefd9 = 0x62;
    *(uint64_t*)0x7fff001fefd8 = v13139;

    // 0x1803b4167: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x41;
    *(uint64_t*)0x7fff001fee38 = 0x1803b416c;

    // 0x1803b4174: call 0x1801f4930
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x41;
    *(uint64_t*)0x7fff001feff8 = 0x1803b4179;

    // 0x1801f4930: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v13440;

    // 0x1801f4938: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f49a1: cmp byte ptr [r10 + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f498c: cmp qword ptr [r10 + 0x20], r8
    *(bytes<0>*)<sym> = 0x0;
```
