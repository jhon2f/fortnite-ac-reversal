# Devirtualized pseudocode — chain adll_182225707

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182225707` |
| seed | `0x953b70d31367f9c5` |
| insns_emulated | `3680` |
| expected_insns | `1180` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x68a8d4fa4cd13763` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1161 |
| raw mem_writes | 6198 |
| stmts after lifting | 2693 |
| constant-only writes before fold | 1124 |
| constant-only writes after fold  | 1124 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 604 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x9849bdf1d5800000
   rcx = 0x9849bdf1d5800000
   rdx = 0xa50e2a0374daac16
   r12 = 0xe64242607359c9e8
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x68a8d4fa4cd13765
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2939)
    t2 = zext<?>(v2942)
    t3 = zext<?>(v2950)
    t4 = (v2959 & v2935)
    t5 = (v2951 + (v2961 * 0x2))
    t6 = (v2968 + v2970)
    t7 = (v2983 & v2985)
    t8 = (v2970 + v2968)
    t9 = (v2994 + 0x2e)
   t10 = (v2996 & v2985)
   t11 = (v3011 >> 0x24)
   t12 = zext<?>(v3028)
   t13 = (v3048 >> 0x24)
   t14 = zext<?>(v3057)
   t15 = (v3065 >> 0x23)
   t16 = zext<?>(v3076)
   t17 = zext<?>(v3079)
   t18 = zext<?>(v3087)
   t19 = zext<?>(v3090)
   t20 = zext<?>(v3098)
   t21 = zext<?>(v3114)
   t22 = zext<?>(v3133)
   t23 = (v3134 << 0x24)
   t24 = (v3004 - v2864)
   t25 = (v3149 + v3142)
   t26 = (v3157 - v2912)
   t27 = (v3178 - v3222)
   t28 = (v3232 + v3222)
   t29 = zext<?>(v3519)
   t30 = (v3520 << 0x24)
   t31 = (v3529 - v2864)
   t32 = (v3531 + v3522)
   t33 = (v3603 + v2968)
   t34 = (v3605 + 0x10)
   t35 = (v3607 & v3615)
   t36 = zext<?>(v3634)
   t37 = (v3635 << 0x24)
   t38 = (v3617 - v2864)
   t39 = (v3650 + v3643)
   t40 = (v3720 + 0x20)
   t41 = (v3722 & v3615)
   t42 = zext<?>(v3747)
   t43 = (v3748 << 0x24)
   t44 = (v3730 - v2864)
   t45 = (v3765 + v3758)
   t46 = (v2968 + v3603)
   t47 = (v3804 + 0x36)
   t48 = (v3812 & v3615)
   t49 = zext<?>(v3835)
   t50 = (v3836 << 0x24)
   t51 = (v3820 - v2864)
   t52 = (v3851 + v3844)
   t53 = (v4078 - v4072)
   t54 = (v4104 + v4094)
   t55 = (v4213 ^ v4211)
   t56 = (v4215 * v4211)
   t57 = (v4226 >> 0x3c)
   t58 = (v4235 >> 0x20)
   t59 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t60 = (v4253 ^ v4251)
   t61 = (v4255 * v4251)
   t62 = (v4266 >> 0x3c)
   t63 = (v4275 >> 0x20)
   t64 = (v4277 >> (zext<64>(extract<7:0>(v4268)) & 0x3f))
   t65 = (v4244 ^ v4222)
   t66 = (v4291 * v4211)
   t67 = (v4284 ^ v4262)
   t68 = (v4302 * v4251)
   t69 = (v4298 ^ v4309)
   t70 = (v4320 + v4313)
   t71 = (v4332 ^ v4330)
   t72 = (v4334 * v4330)
   t73 = (v4345 >> 0x3c)
   t74 = (v4354 >> 0x20)
   t75 = (v4356 >> (zext<64>(extract<7:0>(v4347)) & 0x3f))
   t76 = (v4363 ^ v4341)
   t77 = (v4370 * v4330)
   t78 = (v4377 ^ v4309)
   t79 = (v4388 ^ v4381)
   t80 = (v4399 ^ v4397)
   t81 = (v4401 * v4397)
   t82 = (v4412 >> 0x3c)
   t83 = (v4421 >> 0x20)
   t84 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t85 = (v4430 ^ v4408)
   t86 = (v4437 * v4397)
   t87 = (v4444 ^ v4309)
   t88 = (v4455 ^ v4448)
   t89 = (v4457 | v4390)
   t90 = concat(0x0, ((v4491 == 1) ? 0x1 : 0x0))
   t91 = (v3222 ^ v4495)
   t92 = (v4497 * v4495)
   t93 = (v4508 >> 0x3c)
   t94 = (v4517 >> 0x20)
   t95 = (v4519 >> (zext<64>(extract<7:0>(v4510)) & 0x3f))
   t96 = (v4526 ^ v4504)
   t97 = (v4533 * v4495)
   t98 = (v4540 ^ v4309)
   t99 = concat(0x0, ((v4566 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v4616)
  t101 = (v4322 * v4617)
  t102 = (v5014 - v4697)
  t103 = (v5029 + v5021)
  t104 = (v5055 ^ v5051)
  t105 = (v5057 * v5051)
  t106 = (v5068 >> 0x3c)
  t107 = (v5077 >> 0x20)
  t108 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
  t109 = (v5086 ^ v5064)
  t110 = (v5102 ^ v5100)
  t111 = (v5104 * v5100)
  t112 = (v5115 >> 0x3c)
  t113 = (v5124 >> 0x20)
  t114 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
  t115 = (v5093 * v5051)
  t116 = (v5133 ^ v5111)
  t117 = (v5144 * v5100)
  t118 = (v5151 ^ v5140)
  t119 = (v5164 ^ v5162)
  t120 = (v5166 * v5162)
  t121 = (v5177 >> 0x3c)
  t122 = (v5186 >> 0x20)
  t123 = (v5188 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
  t124 = (v5202 ^ v5155)
  t125 = (v5195 ^ v5173)
  t126 = (v5211 * v5162)
  t127 = (v5218 ^ v5140)
  t128 = (v5229 ^ v5222)
  t129 = (v5231 | v5204)
  t130 = (v5247 ^ v5245)
  t131 = (v5249 * v5245)
  t132 = (v5260 >> 0x3c)
  t133 = (v5269 >> 0x20)
  t134 = (v5271 >> (zext<64>(extract<7:0>(v5262)) & 0x3f))
  t135 = (v5278 ^ v5256)
  t136 = (v5285 * v5245)
  t137 = (v5292 ^ v5140)
  t138 = (v5303 ^ v5296)
  t139 = (v5321 - v5043)
  t140 = (v5305 | v5238)
  t141 = concat(0x0, ((v5353 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v5359)
  t143 = (v5382 ^ v5380)
  t144 = (v5384 * v5380)
  t145 = (v5395 >> 0x3c)
  t146 = (v5404 >> 0x20)
  t147 = (v5406 >> (zext<64>(extract<7:0>(v5397)) & 0x3f))
  t148 = (v5413 ^ v5391)
  t149 = (v5420 * v5380)
  t150 = (v5427 ^ v5140)
  t151 = (v5449 - v5043)
  t152 = (v5451 - v5344)
  t153 = (v5467 + v5459)
  t154 = (v5481 ^ v5477)
  t155 = (v5483 * v5477)
  t156 = (v5494 >> 0x3c)
  t157 = (v5503 >> 0x20)
  t158 = (v5505 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
  t159 = (v5512 ^ v5490)
  t160 = (v5528 ^ v5526)
  t161 = (v5530 * v5526)
  t162 = (v5541 >> 0x3c)
  t163 = (v5550 >> 0x20)
  t164 = (v5552 >> (zext<64>(extract<7:0>(v5543)) & 0x3f))
  t165 = (v5519 * v5477)
  t166 = (v5559 ^ v5537)
  t167 = (v5570 * v5526)
  t168 = (v5566 ^ v5577)
  t169 = (v5590 ^ v5588)
  t170 = (v5592 * v5588)
  t171 = (v5603 >> 0x3c)
  t172 = (v5612 >> 0x20)
  t173 = (v5614 >> (zext<64>(extract<7:0>(v5605)) & 0x3f))
  t174 = (v5628 ^ v5581)
  t175 = (v5621 ^ v5599)
  t176 = (v5637 * v5588)
  t177 = (v5644 ^ v5577)
  t178 = (v5655 ^ v5648)
  t179 = (v5657 | v5630)
  t180 = (v5673 ^ v5671)
  t181 = (v5675 * v5671)
  t182 = (v5686 >> 0x3c)
  t183 = (v5695 >> 0x20)
  t184 = (v5697 >> (zext<64>(extract<7:0>(v5688)) & 0x3f))
  t185 = (v5704 ^ v5682)
  t186 = (v5711 * v5671)
  t187 = (v5718 ^ v5577)
  t188 = (v5729 ^ v5722)
  t189 = (v5469 * v5367)
  t190 = (v5344 + v5738)
  t191 = (v5764 + v5043)
  t192 = (v5809 - v5801)
  t193 = (v5731 | v5664)
  t194 = concat(0x0, ((v5848 == 1) ? 0x1 : 0x0))
  t195 = (v5479 ^ v5852)
  t196 = (v5854 * v5852)
  t197 = (v5865 >> 0x3c)
  t198 = (v5876 >> 0x20)
  t199 = (v5878 >> (zext<64>(extract<7:0>(v5869)) & 0x3f))
  t200 = zext<?>(v5892)
  t201 = (v5885 ^ v5867)
  t202 = (v5913 * v5852)
  t203 = (v5920 ^ v5577)
  t204 = (v5942 - v5043)
  t205 = (v5944 - v5344)
  t206 = (v5952 - v5777)
  t207 = (v5960 - v5832)
  t208 = (v5976 + v5968)
  t209 = (v5978 * v5900)
  t210 = (v5832 + v5986)
  t211 = (v5801 + v5990)
  t212 = (v6011 - v6003)
  t213 = (v5053 ^ v6021)
  t214 = (v6025 * v6021)
  t215 = (v6036 >> 0x3c)
  t216 = (v6045 >> 0x20)
  t217 = (v6047 >> (zext<64>(extract<7:0>(v6038)) & 0x3f))
  t218 = (v6063 ^ v6061)
  t219 = (v6065 * v6061)
  t220 = (v6076 >> 0x3c)
  t221 = (v6085 >> 0x20)
  t222 = (v6087 >> (zext<64>(extract<7:0>(v6078)) & 0x3f))
  t223 = (v6054 ^ v6032)
  t224 = (v6101 * v6021)
  t225 = (v6094 ^ v6072)
  t226 = (v6112 * v6061)
  t227 = (v6108 ^ v6119)
  t228 = (v6172 ^ v6170)
  t229 = (v6174 * v6170)
  t230 = (v6185 >> 0x3c)
  t231 = (v6194 >> 0x20)
  t232 = (v6196 >> (zext<64>(extract<7:0>(v6187)) & 0x3f))
  t233 = (v6203 ^ v6181)
  t234 = (v6210 * v6170)
  t235 = (v6217 ^ v6119)
  t236 = concat(extract<63:8>(v5043), ((v6236 == 1) ? 0x1 : 0x0))
  t237 = (v6242 ^ v6240)
  t238 = (v6244 * v6240)
  t239 = (v6255 >> 0x3c)
  t240 = (v6264 >> 0x20)
  t241 = (v6266 >> (zext<64>(extract<7:0>(v6257)) & 0x3f))
  t242 = (v6273 ^ v6251)
  t243 = (v6280 * v6240)
  t244 = (v6287 ^ v6119)
  t245 = concat(extract<63:8>(v6251), ((v6306 == 1) ? 0x1 : 0x0))
  t246 = (v6023 ^ v6310)
  t247 = (v6312 * v6310)
  t248 = (v6323 >> 0x3c)
  t249 = (v6332 >> 0x20)
  t250 = (v6334 >> (zext<64>(extract<7:0>(v6325)) & 0x3f))
  t251 = (v6341 ^ v6319)
  t252 = (v6365 * v6310)
  t253 = (v6372 ^ v6119)
  t254 = (v6376 - v6383)
  t255 = (v6385 - v5344)
  t256 = (v6393 - v5738)
  t257 = (v6401 - v5832)
  t258 = (v6409 - v5986)
  t259 = (v6417 - v6145)
  t260 = (v6433 + v6425)
  t261 = (v6383 + v3244)
  t262 = (v6443 + v5764)
  t263 = (v6451 + v5990)
  t264 = (v6459 + v6145)
  t265 = zext<?>(v6475)
  t266 = zext<?>(v6478)
  t267 = concat(extract<63:8>(v5832), ((v6164 == 1) ? 0x1 : 0x0))
  t268 = concat(extract<63:8>(v6479), (((v6236 == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0)))
  t269 = concat(extract<63:8>(v6479), ((((v6236 == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0)) & ((v6306 == 1) ? 0x1 : 0x0)))
  t270 = zext<?>(v6498)
  t271 = zext<?>(v6503)
  t272 = (v6435 * v6504)
  t273 = (v6467 + v6511)
  t274 = (v6599 | v6601)
  t275 = (v6618 * v6603)
  t276 = (v6626 + v6591)
  t277 = (v6515 | v6132)
  t278 = -(v6640)
  t279 = (v6666 * v6648)
  t280 = (v6674 + v6632)
  t281 = concat(extract<63:8>(v6251), (((v6306 == 1) ? 0x1 : 0x0) & ((v6236 == 1) ? 0x1 : 0x0)))
  t282 = concat(extract<63:8>(v6251), ((((v6306 == 1) ? 0x1 : 0x0) & ((v6236 == 1) ? 0x1 : 0x0)) & ((v6164 == 1) ? 0x1 : 0x0)))
  t283 = zext<?>(v6727)
  t284 = zext<?>(v6732)
  t285 = zext<?>(v6740)
  t286 = (v6704 * v6741)
  t287 = (v6692 * v6741)
  t288 = (v6759 + zext<?>(v6769))
  t289 = (v6950 & v6952)
  t290 = (v6954 + v6954)
  t291 = (v6942 + v6952)
  t292 = (v6969 - v6961)
  t293 = (v6981 >> 0x27)
  t294 = zext<?>(v7001)
  t295 = (v6971 & v7009)
  t296 = (v7025 >> 0x28)
  t297 = zext<?>(v7049)
  t298 = (v6973 & v7009)
  t299 = zext<?>(v7073)
  t300 = (v7074 << 0x28)
  t301 = (v7082 | v7058)
  t302 = (v7109 | v7116)
  t303 = (v7118 | v4811)
  t304 = (v7132 - v7089)
  t305 = (v7142 * v7125)
  t306 = (v7144 + v7089)
  t307 = -(v7148)
  t308 = (v7144 + v7160)
  t309 = (v7134 - v7164)
  t310 = (v7182 - v7148)
  t311 = (v7148 + v7160)
  t312 = (v7189 - v7160)
  t313 = (v7172 * v7213)
  t314 = (v7197 + v7215)
  t315 = (v7205 - v7215)
  t316 = (v7235 + v7227)
  t317 = (v7237 * v6648)
  t318 = (v7245 + v7219)
  t319 = (v7387 | v7213)
  t320 = (v7380 | v7389)
  t321 = (v7403 - v7348)
  t322 = (v7405 * v7396)
  t323 = (v7421 & v7417)
  t324 = (v7423 + v7423)
  t325 = (v7417 + v7419)
  t326 = (v7438 - v7430)
  t327 = (v7456 & v7458)
  t328 = (v7446 & v7458)
  t329 = (v7448 & v7458)
  t330 = (v7481 >> 0x24)
  t331 = (v7419 >> 0x23)
  t332 = zext<?>(v7497)
  t333 = concat(0x0, (((~(v7514) & ~(v7518)) == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v7522)
  t335 = (0x744a + (v7538 + v7540))
  t336 = zext<?>(v7618)
  t337 = zext<?>(v7627)
  t338 = zext<?>(v7636)
  t339 = (v7637 << 0x24)
  t340 = (v7645 | v7474)
  t341 = (v7659 - v7348)
  t342 = (v7661 - v7413)
  t343 = (v7669 * v7677)
  t344 = (v7679 + v7413)
  t345 = (v7683 + v7348)
  t346 = (v7710 - v7348)
  t347 = (v7720 * v7125)
  t348 = (v7348 + v7724)
  t349 = (v7738 - v7728)
  t350 = (v7724 + v7748)
  t351 = (v7722 - v7752)
  t352 = (v7772 - v7728)
  t353 = (v7728 + v7748)
  t354 = (v7779 - v7748)
  t355 = (v7760 * v5893)
  t356 = (v7787 + v7803)
  t357 = (v7795 - v7803)
  t358 = (v7823 + v7815)
  t359 = (v7825 * v7677)
  t360 = (v7833 + v7807)
  t361 = (v7874 * v7882)
  t362 = (v7862 * v7882)
  t363 = (v7884 + zext<?>(v7894))
  t364 = (v7948 * v7882)
  t365 = (v7936 * v7882)
  t366 = (v7956 + zext<?>(v7966))
  t367 = (v7736 - v8006)
  t368 = (v8013 + v8021)
  t369 = (v8031 * v8033)
  t370 = (v8006 + v8035)
  t371 = (v7089 - v8039)
  t372 = (v8047 + v8021)
  t373 = (v8065 | v6504)
  t374 = (v8072 | v7389)
  t375 = (v8023 - v8035)
  t376 = (v8116 + v8108)
  t377 = (v8100 * v8079)
  t378 = (v8118 + v8126)
  t379 = (v8160 - v8151)
  t380 = (v8170 + v8162)
  t381 = (v8182 | v8079)
  t382 = (v8189 * v8172)
  t383 = (v8202 + v8196)
  t384 = (v8326 - v8306)
  t385 = (v7125 * v8328)
  t386 = (v8306 + v8336)
  t387 = (v8322 - v8340)
  t388 = (v8336 + v8358)
  t389 = (v8328 - v8362)
  t390 = (v7652 - v8340)
  t391 = (v8340 + v8358)
  t392 = (v8378 - v8358)
  t393 = (v8370 * v8402)
  t394 = (v8386 + v8404)
  t395 = (v8394 - v8404)
  t396 = (v8416 * v8424)
  t397 = (v8426 + v8408)
  t398 = (v8458 * v8033)
  t399 = (v8460 + v8464)
  t400 = (v8464 - v8474)
  t401 = (v8476 + v8451)
  t402 = (v8492 + v8484)
  t403 = (v8494 * v8424)
  t404 = (v8502 + v8474)
  t405 = (v8529 * v8424)
  t406 = (v8570 + v5431)
  t407 = (v8564 + v5924)
  t408 = (v8578 * v8594)
  t409 = (v8586 - v8596)
  t410 = (v8608 + v8600)
  t411 = (v8624 + v8596)
  t412 = (v8640 + v8632)
  t413 = (v8610 * v8402)
  t414 = (v8642 + v8650)
  t415 = (v8673 * v8033)
  t416 = (v8679 + v8675)
  t417 = (v8701 + v8693)
  t418 = (v8693 - v8711)
  t419 = (v8725 + v8715)
  t420 = (v8727 * v8594)
  t421 = (v8715 - v8735)
  t422 = (v8747 + v8739)
  t423 = (v8739 - v8757)
  t424 = (v8769 + v8761)
  t425 = (v8771 * v8402)
  t426 = (v8761 - v8779)
  t427 = (v8791 + v8783)
  t428 = (v8783 - v8801)
  t429 = (v8813 + v8805)
  t430 = (v8815 * v6504)
  t431 = (v8827 + v8723)
  t432 = (v8835 + v8735)
  t433 = (v8843 + v8757)
  t434 = (v8851 + v8779)
  t435 = (v8859 + v8801)
  t436 = (v8867 + v8823)
  t437 = (v8883 + v8875)
  t438 = (v8885 + v7542)
  t439 = zext<?>(v8933)
  t440 = zext<?>(v8950)
  t441 = zext<?>(v8957)
  t442 = (v9128 * v9126)
  t443 = (v9134 >> 0x20)
  t444 = (v9143 >> 0x3c)
  t445 = (v9136 >> (zext<64>(extract<7:0>(v9145)) & 0x3f))
  t446 = (v9152 ^ v9130)
  t447 = (v9161 * v9126)
  t448 = (v9168 ^ v9116)
  t449 = (v9114 << 0x28)
  t450 = (v9179 | v8948)
  t451 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t452 = concat(v1087, v1085, v1083, v1081, v1079, v1077, v1075, v1073)
  t453 = (v9197 - v9193)
  t454 = (v9186 + v9193)
  t455 = (v9124 * v9172)
  t456 = (v9218 ^ v9159)
  t457 = (v9229 | v9222)
  t458 = (v9238 * v9172)
  t459 = (v9244 ^ v9240)
  t460 = (v9122 * v9172)
  t461 = (v9253 ^ v9120)
  t462 = (v9246 + v9257)
  t463 = zext<?>(v9286)
  t464 = (v9284 << (zext<64>(extract<7:0>(v9257)) & 0x3f))
  t465 = (v9296 * v9172)
  t466 = (v9116 ^ v9302)
  t467 = (v9304 ^ v9298)
  t468 = (v9318 * v9172)
  t469 = (v9324 - v9320)
  t470 = extract<63:56>(v2056)
  t471 = extract<55:48>(v2056)
  t472 = extract<47:40>(v2056)
  t473 = extract<39:32>(v2056)
  t474 = extract<31:24>(v2056)
  t475 = extract<23:16>(v2056)
  t476 = extract<15:8>(v2056)
  t477 = extract<63:56>(v2055)
  t478 = extract<55:48>(v2055)
  t479 = extract<47:40>(v2055)
  t480 = extract<39:32>(v2055)
  t481 = extract<31:24>(v2055)
  t482 = extract<23:16>(v2055)
  t483 = extract<15:8>(v2055)
  t484 = extract<63:56>(v2049)
  t485 = extract<55:48>(v2049)
  t486 = extract<47:40>(v2049)
  t487 = extract<39:32>(v2049)
  t488 = extract<31:24>(v2049)
  t489 = extract<23:16>(v2049)
  t490 = extract<15:8>(v2049)
  t491 = extract<63:56>(v2053)
  t492 = extract<55:48>(v2053)
  t493 = extract<47:40>(v2053)
  t494 = extract<39:32>(v2053)
  t495 = extract<31:24>(v2053)
  t496 = extract<23:16>(v2053)
  t497 = extract<15:8>(v2053)
  t498 = extract<63:56>(v2054)
  t499 = extract<55:48>(v2054)
  t500 = extract<47:40>(v2054)
  t501 = extract<39:32>(v2054)
  t502 = extract<31:24>(v2054)
  t503 = extract<23:16>(v2054)
  t504 = extract<15:8>(v2054)
  t505 = extract<63:56>(v2050)
  t506 = extract<55:48>(v2050)
  t507 = extract<47:40>(v2050)
  t508 = extract<39:32>(v2050)
  t509 = extract<31:24>(v2050)
  t510 = extract<23:16>(v2050)
  t511 = extract<15:8>(v2050)
  t512 = extract<63:56>(v2059)
  t513 = extract<55:48>(v2059)
  t514 = extract<47:40>(v2059)
  t515 = extract<39:32>(v2059)
  t516 = extract<31:24>(v2059)
  t517 = extract<23:16>(v2059)
  t518 = extract<15:8>(v2059)
  t519 = extract<63:56>(v2058)
  t520 = extract<55:48>(v2058)
  t521 = extract<47:40>(v2058)
  t522 = extract<39:32>(v2058)
  t523 = extract<31:24>(v2058)
  t524 = extract<23:16>(v2058)
  t525 = extract<15:8>(v2058)
  t526 = extract<63:56>(v2057)
  t527 = extract<55:48>(v2057)
  t528 = extract<47:40>(v2057)
  t529 = extract<39:32>(v2057)
  t530 = extract<31:24>(v2057)
  t531 = extract<23:16>(v2057)
  t532 = extract<15:8>(v2057)
  t533 = extract<63:56>(v2048)
  t534 = extract<55:48>(v2048)
  t535 = extract<47:40>(v2048)
  t536 = extract<39:32>(v2048)
  t537 = extract<31:24>(v2048)
  t538 = extract<23:16>(v2048)
  t539 = extract<15:8>(v2048)
  t540 = extract<63:56>(v2051)
  t541 = extract<55:48>(v2051)
  t542 = extract<47:40>(v2051)
  t543 = extract<39:32>(v2051)
  t544 = extract<31:24>(v2051)
  t545 = extract<23:16>(v2051)
  t546 = extract<15:8>(v2051)
  t547 = extract<31:0>(v2935)
  t548 = (v2939 & 0x3ffff)
  t549 = (v2942 + v2942)
  t550 = extract<63:56>(v2970)
  t551 = extract<55:48>(v2970)
  t552 = extract<47:40>(v2970)
  t553 = extract<39:32>(v2970)
  t554 = extract<31:24>(v2970)
  t555 = extract<23:16>(v2970)
  t556 = extract<15:8>(v2970)
  t557 = (v2987 - v2968)
  t558 = (extract<31:0>(v3013) + zext<?>(v3022))
  t559 = extract<63:56>(v2935)
  t560 = extract<55:48>(v2935)
  t561 = extract<47:40>(v2935)
  t562 = extract<39:32>(v2935)
  t563 = extract<31:24>(v2935)
  t564 = extract<23:16>(v2935)
  t565 = extract<15:8>(v2935)
  t566 = (extract<31:0>(v3050) & 0x3ffff)
  t567 = extract<31:0>(v3067)
  t568 = (v3076 & 0x1)
  t569 = extract<31:0>((v3080 + (v3058 * 0x2)))
  t570 = (extract<31:0>(v3067) & 0x1ff80000)
  t571 = (v3090 | v3087)
  t572 = (v2968 - v2951)
  t573 = (v3098 + zext<?>(v3108))
  t574 = (v3004 - v2987)
  t575 = ((v3114 + v3028) + zext<?>(v3125))
  t576 = extract<63:56>(v3257)
  t577 = extract<55:48>(v3257)
  t578 = extract<47:40>(v3257)
  t579 = extract<39:32>(v3257)
  t580 = extract<31:24>(v3257)
  t581 = extract<23:16>(v3257)
  t582 = extract<15:8>(v3257)
  t583 = extract<63:56>(v3309)
  t584 = extract<55:48>(v3309)
  t585 = extract<47:40>(v3309)
  t586 = extract<39:32>(v3309)
  t587 = extract<31:24>(v3309)
  t588 = extract<23:16>(v3309)
  t589 = extract<15:8>(v3309)
  t590 = extract<63:56>(v3322)
  t591 = extract<55:48>(v3322)
  t592 = extract<47:40>(v3322)
  t593 = extract<39:32>(v3322)
  t594 = extract<31:24>(v3322)
  t595 = extract<23:16>(v3322)
  t596 = extract<15:8>(v3322)
  t597 = extract<63:56>(v3387)
  t598 = extract<55:48>(v3387)
  t599 = extract<47:40>(v3387)
  t600 = extract<39:32>(v3387)
  t601 = extract<31:24>(v3387)
  t602 = extract<23:16>(v3387)
  t603 = extract<15:8>(v3387)
  t604 = extract<63:56>(v3400)
  t605 = extract<55:48>(v3400)
  t606 = extract<47:40>(v3400)
  t607 = extract<39:32>(v3400)
  t608 = extract<31:24>(v3400)
  t609 = extract<23:16>(v3400)
  t610 = extract<15:8>(v3400)
  t611 = extract<63:56>(v3413)
  t612 = extract<55:48>(v3413)
  t613 = extract<47:40>(v3413)
  t614 = extract<39:32>(v3413)
  t615 = extract<31:24>(v3413)
  t616 = extract<23:16>(v3413)
  t617 = extract<15:8>(v3413)
  t618 = extract<63:56>(v3426)
  t619 = extract<55:48>(v3426)
  t620 = extract<47:40>(v3426)
  t621 = extract<39:32>(v3426)
  t622 = extract<31:24>(v3426)
  t623 = extract<23:16>(v3426)
  t624 = extract<15:8>(v3426)
  t625 = extract<63:56>(v3236)
  t626 = extract<55:48>(v3236)
  t627 = extract<47:40>(v3236)
  t628 = extract<39:32>(v3236)
  t629 = extract<31:24>(v3236)
  t630 = extract<23:16>(v3236)
  t631 = extract<15:8>(v3236)
  t632 = extract<31:0>((v3115 + v3029))
  t633 = (v3617 - 0x10)
  t634 = ((v3114 + v3028) + zext<?>(v3626))
  t635 = (v3730 - v2987)
  t636 = ((v3114 + v3028) + zext<?>(v3739))
  t637 = (v3820 - v2987)
  t638 = ((v3114 + v3028) + zext<?>(v3829))
  t639 = extract<63:56>(v4108)
  t640 = extract<55:48>(v4108)
  t641 = extract<47:40>(v4108)
  t642 = extract<39:32>(v4108)
  t643 = extract<31:24>(v4108)
  t644 = extract<23:16>(v4108)
  t645 = extract<15:8>(v4108)
  t646 = (v4544 - v4551)
  t647 = (extract<31:0>(v4570) & extract<31:0>(v4493))
  t648 = extract<63:56>(v4617)
  t649 = extract<55:48>(v4617)
  t650 = extract<47:40>(v4617)
  t651 = extract<39:32>(v4617)
  t652 = extract<31:24>(v4616)
  t653 = extract<23:16>(v4616)
  t654 = extract<15:8>(v4616)
  t655 = (extract<31:0>(v5357) & 0x1)
  t656 = extract<63:56>(v5360)
  t657 = extract<55:48>(v5360)
  t658 = extract<47:40>(v5360)
  t659 = extract<39:32>(v5360)
  t660 = extract<31:24>(v5359)
  t661 = extract<23:16>(v5359)
  t662 = extract<15:8>(v5359)
  t663 = extract<63:56>(v5431)
  t664 = extract<55:48>(v5431)
  t665 = extract<47:40>(v5431)
  t666 = extract<39:32>(v5431)
  t667 = extract<31:24>(v5431)
  t668 = extract<23:16>(v5431)
  t669 = extract<15:8>(v5431)
  t670 = extract<63:56>(v5344)
  t671 = extract<55:48>(v5344)
  t672 = extract<47:40>(v5344)
  t673 = extract<39:32>(v5344)
  t674 = extract<31:24>(v5344)
  t675 = extract<23:16>(v5344)
  t676 = extract<15:8>(v5344)
  t677 = extract<63:56>(v5764)
  t678 = extract<55:48>(v5764)
  t679 = extract<47:40>(v5764)
  t680 = extract<39:32>(v5764)
  t681 = extract<31:24>(v5764)
  t682 = extract<23:16>(v5764)
  t683 = extract<15:8>(v5764)
  t684 = extract<63:56>(v5738)
  t685 = extract<55:48>(v5738)
  t686 = extract<47:40>(v5738)
  t687 = extract<39:32>(v5738)
  t688 = extract<31:24>(v5738)
  t689 = extract<23:16>(v5738)
  t690 = extract<15:8>(v5738)
  t691 = extract<63:56>(v5043)
  t692 = extract<55:48>(v5043)
  t693 = extract<47:40>(v5043)
  t694 = extract<39:32>(v5043)
  t695 = extract<31:24>(v5043)
  t696 = extract<23:16>(v5043)
  t697 = extract<15:8>(v5043)
  t698 = (extract<31:0>(v5850) & 0x1)
  t699 = extract<63:56>(v5893)
  t700 = extract<55:48>(v5893)
  t701 = extract<47:40>(v5893)
  t702 = extract<39:32>(v5893)
  t703 = extract<31:24>(v5892)
  t704 = extract<23:16>(v5892)
  t705 = extract<15:8>(v5892)
  t706 = extract<63:56>(v5924)
  t707 = extract<55:48>(v5924)
  t708 = extract<47:40>(v5924)
  t709 = extract<39:32>(v5924)
  t710 = extract<31:24>(v5924)
  t711 = extract<23:16>(v5924)
  t712 = extract<15:8>(v5924)
  t713 = extract<63:56>(v5990)
  t714 = extract<55:48>(v5990)
  t715 = extract<47:40>(v5990)
  t716 = extract<39:32>(v5990)
  t717 = extract<31:24>(v5990)
  t718 = extract<23:16>(v5990)
  t719 = extract<15:8>(v5990)
  t720 = (v6149 - v6156)
  t721 = ((v6164 == 1) ? 0x1 : 0x0)
  t722 = (v6221 - v6228)
  t723 = (v6291 - v6298)
  t724 = extract<63:56>(v6350)
  t725 = extract<55:48>(v6350)
  t726 = extract<47:40>(v6350)
  t727 = extract<39:32>(v6350)
  t728 = extract<31:24>(v6350)
  t729 = extract<23:16>(v6350)
  t730 = extract<15:8>(v6350)
  t731 = extract<31:0>(v6238)
  t732 = ((((v6236 == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0)) & ((v6306 == 1) ? 0x1 : 0x0))
  t733 = zext<?>(v6497)
  t734 = (v6498 & 0x1)
  t735 = extract<63:56>(v6504)
  t736 = extract<55:48>(v6504)
  t737 = extract<47:40>(v6504)
  t738 = extract<39:32>(v6504)
  t739 = extract<31:24>(v6503)
  t740 = extract<23:16>(v6503)
  t741 = extract<15:8>(v6503)
  t742 = extract<63:56>(v6528)
  t743 = extract<55:48>(v6528)
  t744 = extract<47:40>(v6528)
  t745 = extract<39:32>(v6528)
  t746 = extract<31:24>(v6528)
  t747 = extract<23:16>(v6528)
  t748 = extract<15:8>(v6528)
  t749 = extract<63:56>(v6648)
  t750 = extract<55:48>(v6648)
  t751 = extract<47:40>(v6648)
  t752 = extract<39:32>(v6648)
  t753 = extract<31:24>(v6648)
  t754 = extract<23:16>(v6648)
  t755 = extract<15:8>(v6648)
  t756 = ((((v6306 == 1) ? 0x1 : 0x0) & ((v6236 == 1) ? 0x1 : 0x0)) & ((v6164 == 1) ? 0x1 : 0x0))
  t757 = zext<?>(v6726)
  t758 = (v6727 | 0xc3d0661)
  t759 = (v6732 & 0x1)
  t760 = extract<63:56>(v6741)
  t761 = extract<55:48>(v6741)
  t762 = extract<47:40>(v6741)
  t763 = extract<39:32>(v6741)
  t764 = extract<31:24>(v6740)
  t765 = extract<23:16>(v6740)
  t766 = extract<15:8>(v6740)
  t767 = extract<63:56>(v6767)
  t768 = extract<55:48>(v6767)
  t769 = extract<47:40>(v6767)
  t770 = extract<39:32>(v6767)
  t771 = extract<31:24>(v6767)
  t772 = extract<23:16>(v6767)
  t773 = extract<15:8>(v6767)
  t774 = extract<63:56>(v6786)
  t775 = extract<55:48>(v6786)
  t776 = extract<47:40>(v6786)
  t777 = extract<39:32>(v6786)
  t778 = extract<31:24>(v6786)
  t779 = extract<23:16>(v6786)
  t780 = extract<15:8>(v6786)
  t781 = (extract<31:0>(v6983) & 0x57864d)
  t782 = (v7018 - v7011)
  t783 = ((0x2bc326 + extract<31:0>(v7027)) + zext<?>(v7043))
  t784 = (v7018 - v7058)
  t785 = (v7049 - (v7001 + zext<?>(v7067)))
  t786 = (extract<31:0>(v7490) & 0x6c69082)
  t787 = (v7474 - v7467)
  t788 = (extract<31:0>(v7520) | v7497)
  t789 = (v7467 - v7460)
  t790 = extract<63:56>(v7542)
  t791 = extract<55:48>(v7542)
  t792 = extract<47:40>(v7542)
  t793 = extract<39:32>(v7542)
  t794 = extract<31:24>(v7542)
  t795 = extract<23:16>(v7542)
  t796 = extract<15:8>(v7542)
  t797 = extract<63:56>(v6678)
  t798 = extract<55:48>(v6678)
  t799 = extract<47:40>(v6678)
  t800 = extract<39:32>(v6678)
  t801 = extract<31:24>(v6678)
  t802 = extract<23:16>(v6678)
  t803 = extract<15:8>(v6678)
  t804 = extract<63:56>(v7579)
  t805 = extract<55:48>(v7579)
  t806 = extract<47:40>(v7579)
  t807 = extract<39:32>(v7579)
  t808 = extract<31:24>(v7579)
  t809 = extract<23:16>(v7579)
  t810 = extract<15:8>(v7579)
  t811 = extract<63:56>(v7592)
  t812 = extract<55:48>(v7592)
  t813 = extract<47:40>(v7592)
  t814 = extract<39:32>(v7592)
  t815 = extract<31:24>(v7592)
  t816 = extract<23:16>(v7592)
  t817 = extract<15:8>(v7592)
  t818 = extract<63:56>(v7249)
  t819 = extract<55:48>(v7249)
  t820 = extract<47:40>(v7249)
  t821 = extract<39:32>(v7249)
  t822 = extract<31:24>(v7249)
  t823 = extract<23:16>(v7249)
  t824 = extract<15:8>(v7249)
  t825 = (extract<31:0>(v7483) + zext<?>(v7532))
  t826 = (v7618 - v7522)
  t827 = (v7627 + 0x3634841)
  t828 = extract<63:56>(v7691)
  t829 = extract<55:48>(v7691)
  t830 = extract<47:40>(v7691)
  t831 = extract<39:32>(v7691)
  t832 = extract<31:24>(v7691)
  t833 = extract<23:16>(v7691)
  t834 = extract<15:8>(v7691)
  t835 = extract<63:56>(v7837)
  t836 = extract<55:48>(v7837)
  t837 = extract<47:40>(v7837)
  t838 = extract<39:32>(v7837)
  t839 = extract<31:24>(v7837)
  t840 = extract<23:16>(v7837)
  t841 = extract<15:8>(v7837)
  t842 = extract<63:56>(v7900)
  t843 = extract<55:48>(v7900)
  t844 = extract<47:40>(v7900)
  t845 = extract<39:32>(v7900)
  t846 = extract<31:24>(v7900)
  t847 = extract<23:16>(v7900)
  t848 = extract<15:8>(v7900)
  t849 = extract<63:56>(v7892)
  t850 = extract<55:48>(v7892)
  t851 = extract<47:40>(v7892)
  t852 = extract<39:32>(v7892)
  t853 = extract<31:24>(v7892)
  t854 = extract<23:16>(v7892)
  t855 = extract<15:8>(v7892)
  t856 = extract<63:56>(v7964)
  t857 = extract<55:48>(v7964)
  t858 = extract<47:40>(v7964)
  t859 = extract<39:32>(v7964)
  t860 = extract<31:24>(v7964)
  t861 = extract<23:16>(v7964)
  t862 = extract<15:8>(v7964)
  t863 = extract<63:56>(v7972)
  t864 = extract<55:48>(v7972)
  t865 = extract<47:40>(v7972)
  t866 = extract<39:32>(v7972)
  t867 = extract<31:24>(v7972)
  t868 = extract<23:16>(v7972)
  t869 = extract<15:8>(v7972)
  t870 = extract<63:56>(v8130)
  t871 = extract<55:48>(v8130)
  t872 = extract<47:40>(v8130)
  t873 = extract<39:32>(v8130)
  t874 = extract<31:24>(v8130)
  t875 = extract<23:16>(v8130)
  t876 = extract<15:8>(v8130)
  t877 = extract<63:56>(v8210)
  t878 = extract<55:48>(v8210)
  t879 = extract<47:40>(v8210)
  t880 = extract<39:32>(v8210)
  t881 = extract<31:24>(v8210)
  t882 = extract<23:16>(v8210)
  t883 = extract<15:8>(v8210)
  t884 = extract<63:56>(v8430)
  t885 = extract<55:48>(v8430)
  t886 = extract<47:40>(v8430)
  t887 = extract<39:32>(v8430)
  t888 = extract<31:24>(v8430)
  t889 = extract<23:16>(v8430)
  t890 = extract<15:8>(v8430)
  t891 = extract<63:56>(v8506)
  t892 = extract<55:48>(v8506)
  t893 = extract<47:40>(v8506)
  t894 = extract<39:32>(v8506)
  t895 = extract<31:24>(v8506)
  t896 = extract<23:16>(v8506)
  t897 = extract<15:8>(v8506)
  t898 = extract<63:56>(v8541)
  t899 = extract<55:48>(v8541)
  t900 = extract<47:40>(v8541)
  t901 = extract<39:32>(v8541)
  t902 = extract<31:24>(v8541)
  t903 = extract<23:16>(v8541)
  t904 = extract<15:8>(v8541)
  t905 = extract<63:56>(v8654)
  t906 = extract<55:48>(v8654)
  t907 = extract<47:40>(v8654)
  t908 = extract<39:32>(v8654)
  t909 = extract<31:24>(v8654)
  t910 = extract<23:16>(v8654)
  t911 = extract<15:8>(v8654)
  t912 = concat(v7582, v7583, v7584, v7585, v7586, v7587, v7588, v7589, v7595, v7596, v7597, v7598, v7599, v7600, v7601, v7602)
  t913 = concat(v7909, v7910, v7911, v7912, v7913, v7914, v7915, v7916, v7920, v7921, v7922, v7923, v7924, v7925, v7926, v7927)
  t914 = concat(v7992, v7993, v7994, v7995, v7996, v7997, v7998, v7999, v7981, v7982, v7983, v7984, v7985, v7986, v7987, v7988)
  t915 = extract<63:56>(v8936)
  t916 = extract<55:48>(v8936)
  t917 = extract<47:40>(v8936)
  t918 = extract<39:32>(v8936)
  t919 = extract<31:24>(v8936)
  t920 = extract<23:16>(v8936)
  t921 = extract<15:8>(v8936)
  t922 = extract<63:56>(v8944)
  t923 = extract<55:48>(v8944)
  t924 = extract<47:40>(v8944)
  t925 = extract<39:32>(v8944)
  t926 = extract<31:24>(v8944)
  t927 = extract<23:16>(v8944)
  t928 = extract<15:8>(v8944)
  t929 = extract<63:56>(v8940)
  t930 = extract<55:48>(v8940)
  t931 = extract<47:40>(v8940)
  t932 = extract<39:32>(v8940)
  t933 = extract<31:24>(v8940)
  t934 = extract<23:16>(v8940)
  t935 = extract<15:8>(v8940)
  t936 = extract<63:56>(v8931)
  t937 = extract<55:48>(v8931)
  t938 = extract<47:40>(v8931)
  t939 = extract<39:32>(v8931)
  t940 = extract<31:24>(v8931)
  t941 = extract<23:16>(v8931)
  t942 = extract<15:8>(v8931)
  t943 = extract<63:56>(v8976)
  t944 = extract<55:48>(v8976)
  t945 = extract<47:40>(v8976)
  t946 = extract<39:32>(v8976)
  t947 = extract<31:24>(v8976)
  t948 = extract<23:16>(v8976)
  t949 = extract<15:8>(v8976)
  t950 = extract<63:56>(v8966)
  t951 = extract<55:48>(v8966)
  t952 = extract<47:40>(v8966)
  t953 = extract<39:32>(v8966)
  t954 = extract<31:24>(v8966)
  t955 = extract<23:16>(v8966)
  t956 = extract<15:8>(v8966)
  t957 = extract<63:56>(v8980)
  t958 = extract<55:48>(v8980)
  t959 = extract<47:40>(v8980)
  t960 = extract<39:32>(v8980)
  t961 = extract<31:24>(v8980)
  t962 = extract<23:16>(v8980)
  t963 = extract<15:8>(v8980)
  t964 = extract<63:56>(v8929)
  t965 = extract<55:48>(v8929)
  t966 = extract<47:40>(v8929)
  t967 = extract<39:32>(v8929)
  t968 = extract<31:24>(v8929)
  t969 = extract<23:16>(v8929)
  t970 = extract<15:8>(v8929)
  t971 = (v9186 - v9199)
  t972 = (v9231 - v9246)
  t973 = extract<63:56>(v8988)
  t974 = extract<55:48>(v8988)
  t975 = extract<47:40>(v8988)
  t976 = extract<39:32>(v8988)
  t977 = extract<31:24>(v8988)
  t978 = extract<23:16>(v8988)
  t979 = extract<15:8>(v8988)
  t980 = extract<31:0>(v9257)
  t981 = extract<7:0>(v9289)
  t982 = (0x2 * extract<7:0>(v9289))
  t983 = (0x3 * extract<7:0>(v9289))
  t984 = (0x4 * extract<7:0>(v9289))
  t985 = (0x5 * extract<7:0>(v9289))
  t986 = (0x6 * extract<7:0>(v9289))
  t987 = (0x7 * extract<7:0>(v9289))
  t988 = (0x8 * extract<7:0>(v9289))
  t989 = (0x9 * extract<7:0>(v9289))
  t990 = (0xa * extract<7:0>(v9289))
  t991 = (0xb * extract<7:0>(v9289))
  t992 = (0xc * extract<7:0>(v9289))
  t993 = (0xd * extract<7:0>(v9289))
  t994 = (0xe * extract<7:0>(v9289))
  t995 = (0xf * extract<7:0>(v9289))
  t996 = (0x10 * extract<7:0>(v9289))
  t997 = (0x11 * extract<7:0>(v9289))
  t998 = (0x12 * extract<7:0>(v9289))
  t999 = (0x13 * extract<7:0>(v9289))
  t1000 = (0x14 * extract<7:0>(v9289))
  t1001 = (0x15 * extract<7:0>(v9289))
  t1002 = (0x16 * extract<7:0>(v9289))
  t1003 = (0x17 * extract<7:0>(v9289))
  t1004 = (0x18 * extract<7:0>(v9289))
  t1005 = (0x19 * extract<7:0>(v9289))
  t1006 = (0x1a * extract<7:0>(v9289))
  t1007 = (0x1b * extract<7:0>(v9289))
  t1008 = (0x1c * extract<7:0>(v9289))
  t1009 = (0x1d * extract<7:0>(v9289))
  t1010 = (0x1e * extract<7:0>(v9289))
  t1011 = (0x1f * extract<7:0>(v9289))
  t1012 = (0x20 * extract<7:0>(v9289))
  t1013 = (0x21 * extract<7:0>(v9289))
  t1014 = (0x22 * extract<7:0>(v9289))
  t1015 = (0x23 * extract<7:0>(v9289))
  t1016 = (0x24 * extract<7:0>(v9289))
  t1017 = (0x25 * extract<7:0>(v9289))
  t1018 = (0x26 * extract<7:0>(v9289))
  t1019 = (0x27 * extract<7:0>(v9289))
  t1020 = (0x28 * extract<7:0>(v9289))
  t1021 = (0x29 * extract<7:0>(v9289))
  t1022 = (0x2a * extract<7:0>(v9289))
  t1023 = (0x2b * extract<7:0>(v9289))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822c8318: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18223136a: mov rbp, rsp
    rbp = v2770;

    // 0x182231374: mov r13, qword ptr [r12 + 0x148]
    r13 = v2484;

    // 0x182231383: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1822313ab: mov rax, rdx
    rax = v2805;

    // 0x1822313e4: imul rdx, rcx
    rdx = v2904;

    // 0x1822313fa: mov r14, qword ptr [r12 + 0x38]
    r14 = v2053;

    // 0x182231405: mov ebx, r14d
    rbx = t1;

    // 0x182231408: and ebx, r11d
    rbx = t2;

    // 0x18223140b: add ebx, ebx
    rbx = t3;

    // 0x182231417: and rdi, r14
    rdi = t4;

    // 0x18223141a: lea r8, [rbx + rdi*2]
    r8 = t5;

    // 0x18223141e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x18223142a: lea r13, [r8 + rax]
    r13 = t6;

    // 0x182231438: and r13, r9
    r13 = t7;

    // 0x18223143b: lea r10, [rax + r8]
    r10 = t8;

    // 0x18223143f: add r10, 0x2e
    r10 = t9;

    // 0x182231443: and r10, r9
    r10 = t10;

    // 0x182231446: mov r9, rax
    r9 = v2970;

    // 0x182231449: shr r9, 0x24
    r9 = t11;

    // 0x182231450: adc r9d, 0
    r9 = t12;

    // 0x182231458: mov r15, r14
    r15 = v2935;

    // 0x18223145b: shr r15, 0x24
    r15 = t13;

    // 0x18223145f: and r15d, r11d
    r15 = t14;

    // 0x182231462: mov r11, r14
    r11 = v2935;

    // 0x182231465: shr r11, 0x23
    r11 = t15;

    // 0x182231469: mov r14, r12
    r14 = v2673;

    // 0x18223146c: mov r12d, r11d
    r12 = t16;

    // 0x18223146f: and r12d, 1
    r12 = t17;

    // 0x182231473: lea r15d, [r12 + r15*2]
    r15 = t18;

    // 0x182231477: and r11d, 0x1ff80000
    r11 = t19;

    // 0x18223147e: or r11d, r15d
    r11 = t20;

    // 0x182231484: adc r11d, 0
    r11 = t21;

    // 0x18223148b: mov ebx, r11d
    rbx = t21;

    // 0x18223148e: adc ebx, r9d
    rbx = t22;

    // 0x182231491: shl rbx, 0x24
    rbx = t23;

    // 0x182231495: sub r10, rsi
    r10 = t24;

    // 0x182231498: add r10, rbx
    r10 = t25;

    // 0x1822314a5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x1822314c0: sub r10, rdx
    r10 = t26;

    // 0x1822314c7: imul r10, rcx
    r10 = v3197;

    // 0x1822314d2: mov rdx, qword ptr [r14 + 0xd8]
    rdx = v2059;

    // 0x1822314d9: sub r15, rdx
    r15 = t27;

    // 0x1822314dc: imul r15, rcx
    r15 = v3224;

    // 0x1822314e0: add r15, rdx
    r15 = t28;

    // 0x1822314e3: mov r12, qword ptr [r14]
    r12 = v2710;

    // 0x1822314ed: mov rax, qword ptr [r14 + 8]
    rax = v2056;

    // 0x182231510: mov rax, qword ptr [r14 + 0x30]
    rax = v2049;

    // 0x182231518: mov rax, qword ptr [r14 + 0x68]
    rax = v2050;

    // 0x182231555: mov rax, qword ptr [r14 + 0x118]
    rax = v2058;

    // 0x182231563: mov rax, qword ptr [r14 + 0x130]
    rax = v2057;

    // 0x182231571: mov rax, qword ptr [r14 + 0x160]
    rax = v2048;

    // 0x18223157f: mov r12, qword ptr [r14 + 0x168]
    r12 = v2051;

    // 0x18223158d: mov rax, qword ptr [r14 + 0x188]
    rax = v2598;

    // 0x182231598: mov rax, qword ptr [r14 + 0x190]
    rax = v2652;

    // 0x1822315aa: mov r10, rax
    r10 = v3452;

    // 0x1822315cd: imul r15, rcx
    r15 = v3505;

    // 0x1822315d7: lea ebx, [r11 + r9]
    rbx = t29;

    // 0x1822315db: shl rbx, 0x24
    rbx = t30;

    // 0x1822315df: mov r15, r13
    r15 = v2987;

    // 0x1822315e2: sub r15, rsi
    r15 = t31;

    // 0x1822315e5: add r15, rbx
    r15 = t32;

    // 0x1822315e8: imul r15, rcx
    r15 = v3539;

    // 0x18223160f: imul r15, rcx
    r15 = v3589;

    // 0x182231619: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2970;

    // 0x182231620: lea rbx, [r14 + r8]
    rbx = t33;

    // 0x182231624: add rbx, 0x10
    rbx = t34;

    // 0x182231632: and rbx, rax
    rbx = t35;

    // 0x182231639: mov r15d, r11d
    r15 = t21;

    // 0x18223163c: adc r15d, r9d
    r15 = t36;

    // 0x18223163f: shl r15, 0x24
    r15 = t37;

    // 0x182231643: sub rbx, rsi
    rbx = t38;

    // 0x182231646: add rbx, r15
    rbx = t39;

    // 0x182231649: imul rbx, rcx
    rbx = v3658;

    // 0x18223166f: imul r10, rcx
    r10 = v3708;

    // 0x182231673: lea rbx, [r14 + r8]
    rbx = t33;

    // 0x182231677: add rbx, 0x20
    rbx = t40;

    // 0x18223167b: and rbx, rax
    rbx = t41;

    // 0x182231681: mov r15d, r11d
    r15 = t21;

    // 0x182231684: adc r15d, r9d
    r15 = t42;

    // 0x18223168d: shl r15, 0x24
    r15 = t43;

    // 0x182231691: sub rbx, rsi
    rbx = t44;

    // 0x182231694: add rbx, r15
    rbx = t45;

    // 0x182231697: imul rbx, rcx
    rbx = v3773;

    // 0x1822316a0: add r8, r14
    r8 = t46;

    // 0x1822316a3: add r8, 0x36
    r8 = t47;

    // 0x1822316a7: and r8, rax
    r8 = t48;

    // 0x1822316ad: adc r11d, r9d
    r11 = t49;

    // 0x1822316b0: shl r11, 0x24
    r11 = t50;

    // 0x1822316b4: sub r8, rsi
    r8 = t51;

    // 0x1822316b7: add r8, r11
    r8 = t52;

    // 0x1822316ba: imul r8, rcx
    r8 = v3859;

    // 0x1822316be: mov r10, rcx
    r10 = v2933;

    // 0x1822316c1: mov r12, rdi
    r12 = v3167;

    // 0x1822316f6: mov r11, qword ptr [rbp - 0x28]
    r11 = v2866;

    // 0x182231724: imul rcx, r9
    rcx = v3935;

    // 0x182231728: mov rdi, r11
    rdi = v3923;

    // 0x18223172e: mov r11, rcx
    r11 = v3962;

    // 0x182231734: mov rbx, rdi
    rbx = v3968;

    // 0x182231744: mov rcx, r12
    rcx = v3873;

    // 0x18223174d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2851;

    // 0x182231751: imul r8, rbx
    r8 = v3978;

    // 0x18223176c: mov r15, rax
    r15 = v4050;

    // 0x18223176f: mov rax, qword ptr [rbp - 0xb8]
    rax = v3400;

    // 0x182231776: mov r12, qword ptr [rbp - 0x80]
    r12 = v3439;

    // 0x18223177a: sub rax, r12
    rax = v4060;

    // 0x18223177d: imul rax, rbx
    rax = v4064;

    // 0x182231781: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3270;

    // 0x182231788: sub rdi, r12
    rdi = v4076;

    // 0x18223178b: sub rdi, rax
    rdi = t53;

    // 0x18223178e: add rax, r12
    rax = v4072;

    // 0x182231791: mov rbx, r12
    rbx = v4062;

    // 0x182231794: imul rdi, r10
    rdi = v4086;

    // 0x182231798: add rdi, rax
    rdi = t54;

    // 0x1822317ac: mov r12, rcx
    r12 = v3997;

    // 0x1822317cc: mov r14, r10
    r14 = v3871;

    // 0x1822317d6: imul rdi, rcx
    rdi = v4156;

    // 0x1822317ee: mov r8, rdx
    r8 = v3222;

    // 0x1822317f1: xor r8, rax
    r8 = t55;

    // 0x1822317f4: imul r8, rax
    r8 = t56;

    // 0x1822317f8: mov rcx, r8
    rcx = v4222;

    // 0x1822317fb: shr rcx, 0x3c
    rcx = t57;

    // 0x1822317ff: mov rdi, r8
    rdi = v4222;

    // 0x182231802: shr rdi, 0x20
    rdi = t58;

    // 0x182231806: shr rdi, cl
    rdi = t59;

    // 0x182231813: mov r11, rdx
    r11 = v3222;

    // 0x182231816: xor r11, r10
    r11 = t60;

    // 0x182231819: imul r11, r10
    r11 = t61;

    // 0x18223181d: mov rcx, r11
    rcx = v4262;

    // 0x182231820: shr rcx, 0x3c
    rcx = t62;

    // 0x182231824: mov rsi, r11
    rsi = v4262;

    // 0x182231827: shr rsi, 0x20
    rsi = t63;

    // 0x18223182b: shr rsi, cl
    rsi = t64;

    // 0x18223182e: xor rdi, r8
    rdi = t65;

    // 0x182231831: imul rdi, rax
    rdi = t66;

    // 0x182231835: xor rsi, r11
    rsi = t67;

    // 0x182231838: imul rsi, r10
    rsi = t68;

    // 0x18223183c: xor rdi, rsi
    rdi = t69;

    // 0x182231849: add rax, rdi
    rax = t70;

    // 0x182231856: mov r8, rdx
    r8 = v3222;

    // 0x182231859: xor r8, rdi
    r8 = t71;

    // 0x18223185c: imul r8, rdi
    r8 = t72;

    // 0x182231860: mov rcx, r8
    rcx = v4341;

    // 0x182231863: shr rcx, 0x3c
    rcx = t73;

    // 0x182231867: mov r10, r8
    r10 = v4341;

    // 0x18223186a: shr r10, 0x20
    r10 = t74;

    // 0x18223186e: shr r10, cl
    r10 = t75;

    // 0x182231871: xor r10, r8
    r10 = t76;

    // 0x182231874: imul r10, rdi
    r10 = t77;

    // 0x182231878: xor r10, rsi
    r10 = t78;

    // 0x182231885: xor r8, r10
    r8 = t79;

    // 0x182231892: mov r10, rdx
    r10 = v3222;

    // 0x182231895: xor r10, rdi
    r10 = t80;

    // 0x182231898: imul r10, rdi
    r10 = t81;

    // 0x18223189c: mov rcx, r10
    rcx = v4408;

    // 0x18223189f: shr rcx, 0x3c
    rcx = t82;

    // 0x1822318a3: mov r11, r10
    r11 = v4408;

    // 0x1822318a6: shr r11, 0x20
    r11 = t83;

    // 0x1822318aa: shr r11, cl
    r11 = t84;

    // 0x1822318ad: xor r11, r10
    r11 = t85;

    // 0x1822318b0: imul r11, rdi
    r11 = t86;

    // 0x1822318b4: xor r11, rsi
    r11 = t87;

    // 0x1822318c1: xor rcx, r11
    rcx = t88;

    // 0x1822318c4: imul r15, r14
    r15 = v4058;

    // 0x1822318ce: or rcx, r8
    rcx = t89;

    // 0x1822318d1: sete dil
    rdi = t90;

    // 0x1822318df: xor rdx, r8
    rdx = t91;

    // 0x1822318e2: imul rdx, r8
    rdx = t92;

    // 0x1822318e6: mov rcx, rdx
    rcx = v4504;

    // 0x1822318e9: shr rcx, 0x3c
    rcx = t93;

    // 0x1822318ed: mov r10, rdx
    r10 = v4504;

    // 0x1822318f0: shr r10, 0x20
    r10 = t94;

    // 0x1822318f4: shr r10, cl
    r10 = t95;

    // 0x1822318f7: xor r10, rdx
    r10 = t96;

    // 0x1822318fa: imul r10, r8
    r10 = t97;

    // 0x1822318fe: xor r10, rsi
    r10 = t98;

    // 0x182231910: sete dl
    rdx = t99;

    // 0x182231913: mov r10, rdx
    r10 = v4568;

    // 0x182231922: mov r8, rcx
    r8 = v4572;

    // 0x182231925: mov r11, rcx
    r11 = v4572;

    // 0x182231928: xor r8, rdx
    r8 = v4574;

    // 0x18223192f: mov rcx, r8
    rcx = v4587;

    // 0x182231936: mov rsi, r8
    rsi = v4587;

    // 0x182231940: and r10d, edi
    r10 = t100;

    // 0x18223195b: mov r8, r11
    r8 = v4578;

    // 0x18223195e: xor r8, rdi
    r8 = v4646;

    // 0x182231965: mov rcx, r8
    rcx = v4657;

    // 0x18223196c: mov rdx, r8
    rdx = v4657;

    // 0x18223197d: imul rax, r10
    rax = t101;

    // 0x1822319a7: mov r8, r11
    r8 = v4578;

    // 0x1822319aa: xor r8, rsi
    r8 = v4737;

    // 0x1822319b1: mov rcx, r8
    rcx = v4748;

    // 0x1822319b8: mov r10, r8
    r10 = v4748;

    // 0x1822319f9: mov r8, r11
    r8 = v4578;

    // 0x182231a03: xor r8, rdi
    r8 = v4840;

    // 0x182231a0a: mov rcx, r8
    rcx = v4862;

    // 0x182231a11: mov r10, r8
    r10 = v4862;

    // 0x182231a49: mov r10, rcx
    r10 = v4943;

    // 0x182231a5d: mov rdi, r11
    rdi = v4578;

    // 0x182231a60: xor rdi, rsi
    rdi = v4963;

    // 0x182231a67: mov rcx, rdi
    rcx = v4974;

    // 0x182231a6e: mov r8, rdi
    r8 = v4974;

    // 0x182231a82: sub r8, rax
    r8 = t102;

    // 0x182231a8f: add r14, r8
    r14 = t103;

    // 0x182231a96: add r14, rax
    r14 = v4697;

    // 0x182231aa3: mov r13, qword ptr [rbp - 0x38]
    r13 = v3257;

    // 0x182231aa7: mov rsi, r13
    rsi = v5053;

    // 0x182231aaa: xor rsi, rdx
    rsi = t104;

    // 0x182231aad: imul rsi, rdx
    rsi = t105;

    // 0x182231ab1: mov rcx, rsi
    rcx = v5064;

    // 0x182231ab4: shr rcx, 0x3c
    rcx = t106;

    // 0x182231ab8: mov rax, rsi
    rax = v5064;

    // 0x182231abb: shr rax, 0x20
    rax = t107;

    // 0x182231abf: shr rax, cl
    rax = t108;

    // 0x182231ac2: xor rax, rsi
    rax = t109;

    // 0x182231acf: mov r8, r13
    r8 = v5053;

    // 0x182231ad2: xor r8, rdi
    r8 = t110;

    // 0x182231ad5: imul r8, rdi
    r8 = t111;

    // 0x182231ad9: mov rcx, r8
    rcx = v5111;

    // 0x182231adc: shr rcx, 0x3c
    rcx = t112;

    // 0x182231ae0: mov rsi, r8
    rsi = v5111;

    // 0x182231ae3: shr rsi, 0x20
    rsi = t113;

    // 0x182231ae7: shr rsi, cl
    rsi = t114;

    // 0x182231aea: imul rax, rdx
    rax = t115;

    // 0x182231aee: xor rsi, r8
    rsi = t116;

    // 0x182231af1: imul rsi, rdi
    rsi = t117;

    // 0x182231af5: xor rsi, rax
    rsi = t118;

    // 0x182231b02: mov rdi, r13
    rdi = v5053;

    // 0x182231b05: xor rdi, rdx
    rdi = t119;

    // 0x182231b08: imul rdi, rdx
    rdi = t120;

    // 0x182231b0c: mov rcx, rdi
    rcx = v5173;

    // 0x182231b0f: shr rcx, 0x3c
    rcx = t121;

    // 0x182231b13: mov r8, rdi
    r8 = v5173;

    // 0x182231b16: shr r8, 0x20
    r8 = t122;

    // 0x182231b1a: shr r8, cl
    r8 = t123;

    // 0x182231b27: xor rcx, rsi
    rcx = t124;

    // 0x182231b2a: xor r8, rdi
    r8 = t125;

    // 0x182231b2d: imul r8, rdx
    r8 = t126;

    // 0x182231b31: xor r8, rax
    r8 = t127;

    // 0x182231b3e: xor rdx, r8
    rdx = t128;

    // 0x182231b41: or rdx, rcx
    rdx = t129;

    // 0x182231b4e: mov rdi, r13
    rdi = v5053;

    // 0x182231b51: xor rdi, rsi
    rdi = t130;

    // 0x182231b54: imul rdi, rsi
    rdi = t131;

    // 0x182231b58: mov rcx, rdi
    rcx = v5256;

    // 0x182231b5b: shr rcx, 0x3c
    rcx = t132;

    // 0x182231b5f: mov r8, rdi
    r8 = v5256;

    // 0x182231b62: shr r8, 0x20
    r8 = t133;

    // 0x182231b66: shr r8, cl
    r8 = t134;

    // 0x182231b69: xor r8, rdi
    r8 = t135;

    // 0x182231b6c: imul r8, rsi
    r8 = t136;

    // 0x182231b70: xor r8, rax
    r8 = t137;

    // 0x182231b7d: xor rcx, r8
    rcx = t138;

    // 0x182231b90: sub rbx, r14
    rbx = t139;

    // 0x182231b9e: imul rbx, rsi
    rbx = v5323;

    // 0x182231ba2: or rcx, rdx
    rcx = t140;

    // 0x182231baa: sete cl
    rcx = t141;

    // 0x182231bad: and ecx, r9d
    rcx = t142;

    // 0x182231bb0: mov r11, rcx
    r11 = v5360;

    // 0x182231bc1: mov rdi, r13
    rdi = v5053;

    // 0x182231bc4: xor rdi, rdx
    rdi = t143;

    // 0x182231bc7: imul rdi, rdx
    rdi = t144;

    // 0x182231bcb: mov rcx, rdi
    rcx = v5391;

    // 0x182231bce: shr rcx, 0x3c
    rcx = t145;

    // 0x182231bd2: mov rsi, rdi
    rsi = v5391;

    // 0x182231bd5: shr rsi, 0x20
    rsi = t146;

    // 0x182231bd9: shr rsi, cl
    rsi = t147;

    // 0x182231bdc: xor rsi, rdi
    rsi = t148;

    // 0x182231bdf: imul rsi, rdx
    rsi = t149;

    // 0x182231be3: xor rsi, rax
    rsi = t150;

    // 0x182231bed: mov rax, rsi
    rax = v5431;

    // 0x182231bf0: sub rax, r14
    rax = t151;

    // 0x182231bf3: sub rax, rbx
    rax = t152;

    // 0x182231c00: add rsi, rax
    rsi = t153;

    // 0x182231c0d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2935;

    // 0x182231c11: mov rax, rdi
    rax = v5479;

    // 0x182231c14: xor rax, r8
    rax = t154;

    // 0x182231c17: imul rax, r8
    rax = t155;

    // 0x182231c1b: mov rcx, rax
    rcx = v5490;

    // 0x182231c1e: shr rcx, 0x3c
    rcx = t156;

    // 0x182231c22: mov rdx, rax
    rdx = v5490;

    // 0x182231c25: shr rdx, 0x20
    rdx = t157;

    // 0x182231c29: shr rdx, cl
    rdx = t158;

    // 0x182231c2c: xor rdx, rax
    rdx = t159;

    // 0x182231c39: mov r10, rdi
    r10 = v5479;

    // 0x182231c3c: xor r10, r9
    r10 = t160;

    // 0x182231c3f: imul r10, r9
    r10 = t161;

    // 0x182231c43: mov rcx, r10
    rcx = v5537;

    // 0x182231c46: shr rcx, 0x3c
    rcx = t162;

    // 0x182231c4a: mov rax, r10
    rax = v5537;

    // 0x182231c4d: shr rax, 0x20
    rax = t163;

    // 0x182231c51: shr rax, cl
    rax = t164;

    // 0x182231c54: imul rdx, r8
    rdx = t165;

    // 0x182231c58: xor rax, r10
    rax = t166;

    // 0x182231c5b: imul rax, r9
    rax = t167;

    // 0x182231c5f: xor rdx, rax
    rdx = t168;

    // 0x182231c6c: mov r9, rdi
    r9 = v5479;

    // 0x182231c6f: xor r9, r8
    r9 = t169;

    // 0x182231c72: imul r9, r8
    r9 = t170;

    // 0x182231c76: mov rcx, r9
    rcx = v5599;

    // 0x182231c79: shr rcx, 0x3c
    rcx = t171;

    // 0x182231c7d: mov r10, r9
    r10 = v5599;

    // 0x182231c80: shr r10, 0x20
    r10 = t172;

    // 0x182231c84: shr r10, cl
    r10 = t173;

    // 0x182231c91: xor rcx, rdx
    rcx = t174;

    // 0x182231c94: xor r10, r9
    r10 = t175;

    // 0x182231c97: imul r10, r8
    r10 = t176;

    // 0x182231c9b: xor r10, rax
    r10 = t177;

    // 0x182231ca8: xor rdx, r10
    rdx = t178;

    // 0x182231cab: or rdx, rcx
    rdx = t179;

    // 0x182231cb8: mov r9, rdi
    r9 = v5479;

    // 0x182231cbb: xor r9, r8
    r9 = t180;

    // 0x182231cbe: imul r9, r8
    r9 = t181;

    // 0x182231cc2: mov rcx, r9
    rcx = v5682;

    // 0x182231cc5: shr rcx, 0x3c
    rcx = t182;

    // 0x182231cc9: mov r10, r9
    r10 = v5682;

    // 0x182231ccc: shr r10, 0x20
    r10 = t183;

    // 0x182231cd0: shr r10, cl
    r10 = t184;

    // 0x182231cd3: xor r10, r9
    r10 = t185;

    // 0x182231cd6: imul r10, r8
    r10 = t186;

    // 0x182231cda: xor r10, rax
    r10 = t187;

    // 0x182231ce7: xor rcx, r10
    rcx = t188;

    // 0x182231cea: imul rsi, r11
    rsi = t189;

    // 0x182231cee: mov r9, qword ptr [rbp - 0x10]
    r9 = v2851;

    // 0x182231cff: lea r8, [rbx + rsi]
    r8 = t190;

    // 0x182231d0a: mov r11, rsi
    r11 = v5738;

    // 0x182231d18: add r8, r14
    r8 = t191;

    // 0x182231d25: sub r15, r8
    r15 = t192;

    // 0x182231d30: imul r15, rsi
    r15 = v5811;

    // 0x182231d36: or rcx, rdx
    rcx = t193;

    // 0x182231d39: sete sil
    rsi = t194;

    // 0x182231d47: xor rdi, rdx
    rdi = t195;

    // 0x182231d4a: imul rdi, rdx
    rdi = t196;

    // 0x182231d4e: mov rcx, rdi
    rcx = v5861;

    // 0x182231d51: mov r12, rdi
    r12 = v5861;

    // 0x182231d54: shr rcx, 0x3c
    rcx = t197;

    // 0x182231d58: mov r10, rdi
    r10 = v5861;

    // 0x182231d5b: shr r10, 0x20
    r10 = t198;

    // 0x182231d5f: shr r10, cl
    r10 = t199;

    // 0x182231d62: and esi, r9d
    rsi = t200;

    // 0x182231d65: mov rdi, rsi
    rdi = v5893;

    // 0x182231d6c: xor r10, r12
    r10 = t201;

    // 0x182231d6f: imul r10, rdx
    r10 = t202;

    // 0x182231d73: xor r10, rax
    r10 = t203;

    // 0x182231d7d: mov rcx, r10
    rcx = v5924;

    // 0x182231d80: sub rcx, r14
    rcx = t204;

    // 0x182231d83: sub rcx, rbx
    rcx = t205;

    // 0x182231d86: sub rcx, r11
    rcx = t206;

    // 0x182231d89: sub rcx, r15
    rcx = t207;

    // 0x182231d96: add rsi, rcx
    rsi = t208;

    // 0x182231d99: imul rsi, rdi
    rsi = t209;

    // 0x182231d9d: lea rax, [r15 + rsi]
    rax = t210;

    // 0x182231da8: add r8, rax
    r8 = t211;

    // 0x182231db5: sub rdi, r8
    rdi = t212;

    // 0x182231dc2: mov r9, r13
    r9 = v5053;

    // 0x182231dc5: xor r13, r10
    r13 = t213;

    // 0x182231dc8: imul r13, r10
    r13 = t214;

    // 0x182231dcc: mov rcx, r13
    rcx = v6032;

    // 0x182231dcf: shr rcx, 0x3c
    rcx = t215;

    // 0x182231dd3: mov r8, r13
    r8 = v6032;

    // 0x182231dd6: shr r8, 0x20
    r8 = t216;

    // 0x182231dda: shr r8, cl
    r8 = t217;

    // 0x182231de7: mov r12, r9
    r12 = v6023;

    // 0x182231dea: xor r12, rdx
    r12 = t218;

    // 0x182231ded: imul r12, rdx
    r12 = t219;

    // 0x182231df1: mov rcx, r12
    rcx = v6072;

    // 0x182231df4: shr rcx, 0x3c
    rcx = t220;

    // 0x182231df8: mov rax, r12
    rax = v6072;

    // 0x182231dfb: shr rax, 0x20
    rax = t221;

    // 0x182231dff: shr rax, cl
    rax = t222;

    // 0x182231e02: xor r8, r13
    r8 = t223;

    // 0x182231e05: imul r8, r10
    r8 = t224;

    // 0x182231e09: xor rax, r12
    rax = t225;

    // 0x182231e0c: imul rax, rdx
    rax = t226;

    // 0x182231e10: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2805;

    // 0x182231e1e: imul rdi, rcx
    rdi = v6013;

    // 0x182231e22: xor r8, rax
    r8 = t227;

    // 0x182231e40: mov r8, r9
    r8 = v6023;

    // 0x182231e43: xor r8, rdx
    r8 = t228;

    // 0x182231e46: imul r8, rdx
    r8 = t229;

    // 0x182231e4a: mov rcx, r8
    rcx = v6181;

    // 0x182231e4d: shr rcx, 0x3c
    rcx = t230;

    // 0x182231e51: mov r10, r8
    r10 = v6181;

    // 0x182231e54: shr r10, 0x20
    r10 = t231;

    // 0x182231e58: shr r10, cl
    r10 = t232;

    // 0x182231e5b: xor r10, r8
    r10 = t233;

    // 0x182231e5e: imul r10, rdx
    r10 = t234;

    // 0x182231e62: xor r10, rax
    r10 = t235;

    // 0x182231e72: sete r14b
    r14 = t236;

    // 0x182231e80: mov r8, r9
    r8 = v6023;

    // 0x182231e83: xor r8, rdx
    r8 = t237;

    // 0x182231e86: imul r8, rdx
    r8 = t238;

    // 0x182231e8a: mov rcx, r8
    rcx = v6251;

    // 0x182231e8d: shr rcx, 0x3c
    rcx = t239;

    // 0x182231e91: mov r12, r8
    r12 = v6251;

    // 0x182231e94: shr r12, 0x20
    r12 = t240;

    // 0x182231e98: shr r12, cl
    r12 = t241;

    // 0x182231e9b: xor r12, r8
    r12 = t242;

    // 0x182231e9e: imul r12, rdx
    r12 = t243;

    // 0x182231ea2: xor r12, rax
    r12 = t244;

    // 0x182231eb2: sete r8b
    r8 = t245;

    // 0x182231ec0: xor r9, rdx
    r9 = t246;

    // 0x182231ec3: imul r9, rdx
    r9 = t247;

    // 0x182231ec7: mov rcx, r9
    rcx = v6319;

    // 0x182231eca: shr rcx, 0x3c
    rcx = t248;

    // 0x182231ece: mov r13, r9
    r13 = v6319;

    // 0x182231ed1: shr r13, 0x20
    r13 = t249;

    // 0x182231ed5: shr r13, cl
    r13 = t250;

    // 0x182231ed8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4021;

    // 0x182231edc: mov r10, qword ptr [rbp - 0x48]
    r10 = v4108;

    // 0x182231ee0: mov r11, qword ptr [rbp - 0x58]
    r11 = v4464;

    // 0x182231ee8: xor r13, r9
    r13 = t251;

    // 0x182231eeb: imul r13, rdx
    r13 = t252;

    // 0x182231eef: xor r13, rax
    r13 = t253;

    // 0x182231ef2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5043;

    // 0x182231ef6: sub r13, rbx
    r13 = t254;

    // 0x182231ef9: sub r13, qword ptr [rbp - 0xc8]
    r13 = t255;

    // 0x182231f00: sub r13, qword ptr [rbp - 0xd0]
    r13 = t256;

    // 0x182231f07: sub r13, r15
    r13 = t257;

    // 0x182231f0a: sub r13, rsi
    r13 = t258;

    // 0x182231f0d: sub r13, rdi
    r13 = t259;

    // 0x182231f1a: add rax, r13
    rax = t260;

    // 0x182231f1d: add rbx, qword ptr [rbp - 0xc0]
    rbx = t261;

    // 0x182231f24: add rbx, qword ptr [rbp - 0xe0]
    rbx = t262;

    // 0x182231f2b: add rbx, qword ptr [rbp - 0xd8]
    rbx = t263;

    // 0x182231f32: add rbx, rdi
    rbx = t264;

    // 0x182231f35: mov r12d, r14d
    r12 = t265;

    // 0x182231f38: mov ecx, r14d
    rcx = t266;

    // 0x182231f3b: mov r15b, byte ptr [rbp - 1]
    r15 = t267;

    // 0x182231f3f: and cl, r15b
    rcx = t268;

    // 0x182231f42: and cl, r8b
    rcx = t269;

    // 0x182231f45: movzx ecx, cl
    rcx = t270;

    // 0x182231f48: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3871;

    // 0x182231f4c: and ecx, esi
    rcx = t271;

    // 0x182231f4e: imul rax, rcx
    rax = t272;

    // 0x182231f52: mov rdi, rcx
    rdi = v6504;

    // 0x182231f59: add rbx, rax
    rbx = t273;

    // 0x182231f6a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3439;

    // 0x182231f72: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3270;

    // 0x182231f7c: mov r14, qword ptr [rbp - 0x98]
    r14 = v5331;

    // 0x182231f83: imul rax, r14
    rax = v6557;

    // 0x182231f92: add rcx, rax
    rcx = v6567;

    // 0x182231f95: mov rax, qword ptr [rbp - 0x10]
    rax = v5893;

    // 0x182231f99: mov r13, qword ptr [rbp - 0x78]
    r13 = v5819;

    // 0x182231f9d: or rax, r13
    rax = t274;

    // 0x182231faa: mov r10, rdx
    r10 = v6555;

    // 0x182231fb4: imul r10, rax
    r10 = t275;

    // 0x182231fbc: add rax, r10
    rax = v6626;

    // 0x182231fbf: add r10, rcx
    r10 = t276;

    // 0x182231fc2: or rdi, qword ptr [rbp - 0x40]
    rdi = t277;

    // 0x182231fca: neg r10
    r10 = t278;

    // 0x182231fcd: imul r10, rdi
    r10 = t279;

    // 0x182231fd1: add r10, rax
    r10 = t280;

    // 0x182231fde: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3296;

    // 0x182231fe2: sub rdi, rcx
    rdi = v6688;

    // 0x182231fea: mov rax, qword ptr [rbp - 0x68]
    rax = v3283;

    // 0x182231fee: sbb r9, rax
    r9 = v6700;

    // 0x182231ff1: and r8b, r12b
    r8 = t281;

    // 0x182231ff4: and r8b, r15b
    r8 = t282;

    // 0x182231ff7: movzx edx, r8b
    rdx = t283;

    // 0x182231ffb: mov r11, qword ptr [rbp - 0x50]
    r11 = v2805;

    // 0x182231fff: or edx, r11d
    rdx = t284;

    // 0x182232002: and edx, esi
    rdx = t285;

    // 0x182232008: imul r9, rdx
    r9 = t286;

    // 0x18223200c: imul rdi, rdx
    rdi = t287;

    // 0x182232010: add rdi, rcx
    rdi = v6763;

    // 0x182232017: adc r9, rax
    r9 = t288;

    // 0x182232028: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4578;

    // 0x18223202f: mov r8, rsi
    r8 = v6807;

    // 0x182232032: xor r8, rdi
    r8 = v6805;

    // 0x182232039: mov rcx, r8
    rcx = v6818;

    // 0x182232040: mov rdx, r8
    rdx = v6818;

    // 0x182232054: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4192;

    // 0x182232070: xor rsi, rdi
    rsi = v6864;

    // 0x182232077: mov rcx, rsi
    rcx = v6873;

    // 0x18223207e: mov r8, rsi
    r8 = v6873;

    // 0x1822320b0: mov rdx, rdi
    rdx = v6942;

    // 0x1822320b3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3257;

    // 0x1822320b7: and rdx, rsi
    rdx = t289;

    // 0x1822320ba: add rdx, rdx
    rdx = t290;

    // 0x1822320bd: lea rcx, [rdi + rsi]
    rcx = t291;

    // 0x1822320c1: mov r8, rcx
    r8 = v6969;

    // 0x1822320c4: sub rcx, rdx
    rcx = t292;

    // 0x1822320c7: mov r15, rsi
    r15 = v6952;

    // 0x1822320ca: shr r15, 0x27
    r15 = t293;

    // 0x1822320ce: mov r12, rdi
    r12 = v6942;

    // 0x1822320d1: mov r9, rdi
    r9 = v6942;

    // 0x1822320d8: and r15d, edi
    r15 = t294;

    // 0x1822320e8: and r8, rdx
    r8 = t295;

    // 0x1822320eb: mov rdi, rsi
    rdi = v6952;

    // 0x1822320ee: shr rdi, 0x28
    rdi = t296;

    // 0x1822320f9: adc r9d, edi
    r9 = t297;

    // 0x1822320fc: and rcx, rdx
    rcx = t298;

    // 0x182232102: sbb r9d, r15d
    r9 = t299;

    // 0x182232105: shl r9, 0x28
    r9 = t300;

    // 0x182232109: or r9, rcx
    r9 = t301;

    // 0x18223210c: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4926;

    // 0x182232113: mov rsi, r14
    rsi = v6565;

    // 0x182232116: or rbx, r14
    rbx = v7096;

    // 0x182232119: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4724;

    // 0x182232123: mov r8, qword ptr [rbp - 0x30]
    r8 = v5360;

    // 0x182232127: or rbx, r8
    rbx = t302;

    // 0x18223212a: or rbx, qword ptr [rbp - 0xa8]
    rbx = t303;

    // 0x182232131: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3309;

    // 0x182232135: sub rdx, r9
    rdx = t304;

    // 0x182232138: mov rcx, rdx
    rcx = v7134;

    // 0x18223213b: imul rcx, rbx
    rcx = t305;

    // 0x18223213f: lea rdi, [rcx + r9]
    rdi = t306;

    // 0x182232143: sub rax, rdi
    rax = t307;

    // 0x182232146: mov r14, r13
    r14 = v6601;

    // 0x182232149: imul rax, r13
    rax = v7150;

    // 0x18223214d: add rcx, rax
    rcx = t308;

    // 0x182232150: sub rdx, rcx
    rdx = t309;

    // 0x182232160: sub rcx, rdi
    rcx = t310;

    // 0x182232163: add rdi, rax
    rdi = t311;

    // 0x182232166: sub rcx, rax
    rcx = t312;

    // 0x182232169: mov r15, qword ptr [rbp - 0x10]
    r15 = v5893;

    // 0x18223216d: imul rdx, r15
    rdx = t313;

    // 0x182232171: add rdi, rdx
    rdi = t314;

    // 0x182232174: sub rcx, rdx
    rcx = t315;

    // 0x182232181: add r13, rcx
    r13 = t316;

    // 0x182232184: imul r13, qword ptr [rbp - 0x20]
    r13 = t317;

    // 0x182232189: add r13, rdi
    r13 = t318;

    // 0x1822321a7: mov rcx, rax
    rcx = v7268;

    // 0x1822321b7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2792;

    // 0x1822321c5: mov r11, rdx
    r11 = v7287;

    // 0x1822321e1: mov r11, r14
    r11 = v7158;

    // 0x1822321e7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4926;

    // 0x1822321f4: or rcx, qword ptr [rbp - 0xa8]
    rcx = v7373;

    // 0x1822321fb: mov r12, r8
    r12 = v7116;

    // 0x1822321fe: or r12, r15
    r12 = t319;

    // 0x182232201: or rcx, r12
    rcx = t320;

    // 0x182232204: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2970;

    // 0x18223220b: sub r14, rax
    r14 = t321;

    // 0x18223220e: imul r14, rcx
    r14 = t322;

    // 0x18223221c: mov r8, qword ptr [rbp - 0x38]
    r8 = v3257;

    // 0x182232220: mov r15, r8
    r15 = v7419;

    // 0x182232223: and r15, rcx
    r15 = t323;

    // 0x182232226: add r15, r15
    r15 = t324;

    // 0x182232229: add rcx, r8
    rcx = t325;

    // 0x18223222c: mov rsi, rcx
    rsi = v7438;

    // 0x18223222f: sub rcx, r15
    rcx = t326;

    // 0x182232232: mov rdi, r8
    rdi = v7419;

    // 0x18223223f: and rdi, rdx
    rdi = t327;

    // 0x182232242: and rsi, rdx
    rsi = t328;

    // 0x182232245: and rcx, rdx
    rcx = t329;

    // 0x182232248: mov r15, r8
    r15 = v7419;

    // 0x18223224b: shr r15, 0x24
    r15 = t330;

    // 0x18223224f: shr r8, 0x23
    r8 = t331;

    // 0x182232253: and r8d, 0x6c69082
    r8 = t332;

    // 0x18223225f: seta dl
    rdx = t333;

    // 0x182232262: or edx, r8d
    rdx = t334;

    // 0x182232272: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6528;

    // 0x182232276: lea rsi, [rsi + rdi + 0x744a]
    rsi = t335;

    // 0x182232282: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3074;

    // 0x182232290: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6786;

    // 0x182232298: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6767;

    // 0x1822322a4: mov r13, rdi
    r13 = v7555;

    // 0x1822322a7: adc r15d, 0
    r15 = t336;

    // 0x1822322ab: sub r15d, edx
    r15 = t337;

    // 0x1822322ae: add r15d, 0x3634841
    r15 = t338;

    // 0x1822322b5: shl r15, 0x24
    r15 = t339;

    // 0x1822322b9: or r15, rcx
    r15 = t340;

    // 0x1822322bc: mov rcx, r15
    rcx = v7652;

    // 0x1822322bf: sub rcx, rax
    rcx = t341;

    // 0x1822322c2: sub rcx, r14
    rcx = t342;

    // 0x1822322c5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6648;

    // 0x1822322c9: imul rcx, rsi
    rcx = t343;

    // 0x1822322cd: add rcx, r14
    rcx = t344;

    // 0x1822322d0: add rcx, rax
    rcx = t345;

    // 0x1822322d7: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3322;

    // 0x1822322de: sub rdx, rax
    rdx = t346;

    // 0x1822322e1: mov rcx, rdx
    rcx = v7712;

    // 0x1822322e4: mov r10, rdx
    r10 = v7712;

    // 0x1822322e7: imul rcx, rbx
    rcx = t347;

    // 0x1822322eb: add rax, rcx
    rax = t348;

    // 0x1822322ee: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3387;

    // 0x1822322f5: mov rdx, rdi
    rdx = v7736;

    // 0x1822322f8: sub rdx, rax
    rdx = t349;

    // 0x1822322fb: imul rdx, qword ptr [rbp - 0x78]
    rdx = v7740;

    // 0x182232300: add rcx, rdx
    rcx = t350;

    // 0x182232303: sub r10, rcx
    r10 = t351;

    // 0x182232310: mov r8, qword ptr [rbp - 0x50]
    r8 = v2805;

    // 0x182232317: sub rcx, rax
    rcx = t352;

    // 0x18223231a: add rax, rdx
    rax = t353;

    // 0x18223231d: sub rcx, rdx
    rcx = t354;

    // 0x182232320: imul r10, qword ptr [rbp - 0x10]
    r10 = t355;

    // 0x182232325: add rax, r10
    rax = t356;

    // 0x182232328: sub rcx, r10
    rcx = t357;

    // 0x182232335: add rdx, rcx
    rdx = t358;

    // 0x182232338: imul rdx, rsi
    rdx = t359;

    // 0x18223233c: add rdx, rax
    rdx = t360;

    // 0x18223234d: mov r10, qword ptr [rbp - 0x138]
    r10 = v3348;

    // 0x182232354: sub rax, r10
    rax = v7858;

    // 0x18223235c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3335;

    // 0x182232363: sbb rcx, rdx
    rcx = v7870;

    // 0x182232366: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6741;

    // 0x18223236a: imul rcx, rsi
    rcx = t361;

    // 0x18223236e: imul rax, rsi
    rax = t362;

    // 0x182232372: add rax, r10
    rax = v7888;

    // 0x182232375: adc rcx, rdx
    rcx = t363;

    // 0x18223238a: mov r10, qword ptr [rbp - 0x148]
    r10 = v3374;

    // 0x182232391: sub rax, r10
    rax = v7932;

    // 0x182232399: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3361;

    // 0x1822323a0: sbb rcx, rdx
    rcx = v7944;

    // 0x1822323a3: imul rcx, rsi
    rcx = t364;

    // 0x1822323a7: imul rax, rsi
    rax = t365;

    // 0x1822323ab: add rax, r10
    rax = v7960;

    // 0x1822323ae: adc rcx, rdx
    rcx = t366;

    // 0x1822323c9: mov r10, r8
    r10 = v7770;

    // 0x1822323cf: sub rdi, rax
    rdi = t367;

    // 0x1822323dc: add rdi, rcx
    rdi = t368;

    // 0x1822323df: mov rdx, rdi
    rdx = v8023;

    // 0x1822323e2: mov r14, qword ptr [rbp - 0x110]
    r14 = v4617;

    // 0x1822323e9: imul rdx, r14
    rdx = t369;

    // 0x1822323ed: add rax, rdx
    rax = t370;

    // 0x1822323f0: sub r9, rax
    r9 = t371;

    // 0x1822323f3: add r9, rcx
    r9 = t372;

    // 0x1822323f6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6132;

    // 0x1822323fd: or r11, qword ptr [rbp - 0x48]
    r11 = t373;

    // 0x182232401: or r11, r12
    r11 = t374;

    // 0x182232404: sub rdi, rdx
    rdi = t375;

    // 0x182232407: mov r8, qword ptr [rbp - 0x108]
    r8 = v4943;

    // 0x182232412: sub rdi, r9
    rdi = v8086;

    // 0x182232415: add r9, rax
    r9 = v8039;

    // 0x182232422: add rax, r9
    rax = t376;

    // 0x182232425: imul rdi, r11
    rdi = t377;

    // 0x182232429: add rax, rdi
    rax = t378;

    // 0x182232440: mov r9, r10
    r9 = v8004;

    // 0x182232443: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3400;

    // 0x18223244a: sub rdx, rax
    rdx = t379;

    // 0x182232457: add rcx, rdx
    rcx = t380;

    // 0x18223245a: mov rdx, r14
    rdx = v8033;

    // 0x18223245d: or rdx, r8
    rdx = v8180;

    // 0x182232460: or rdx, r11
    rdx = t381;

    // 0x182232463: imul rdx, rcx
    rdx = t382;

    // 0x182232474: add rcx, rdx
    rcx = t383;

    // 0x182232492: mov rdx, rax
    rdx = v8229;

    // 0x1822324a2: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2792;

    // 0x1822324dc: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3413;

    // 0x1822324e3: sub rcx, rax
    rcx = t384;

    // 0x1822324e6: imul rbx, rcx
    rbx = t385;

    // 0x1822324ea: add rax, rbx
    rax = t386;

    // 0x1822324ed: sub rdx, rax
    rdx = t387;

    // 0x1822324f0: mov r12, qword ptr [rbp - 0x78]
    r12 = v5819;

    // 0x1822324f4: imul rdx, r12
    rdx = v8348;

    // 0x1822324f8: add rbx, rdx
    rbx = t388;

    // 0x1822324fb: sub rcx, rbx
    rcx = t389;

    // 0x1822324fe: sub r15, rax
    r15 = t390;

    // 0x182232501: add rax, rdx
    rax = t391;

    // 0x182232504: sub r15, rdx
    r15 = t392;

    // 0x182232507: mov r11, qword ptr [rbp - 0x10]
    r11 = v5893;

    // 0x18223250b: imul rcx, r11
    rcx = t393;

    // 0x18223250f: add rax, rcx
    rax = t394;

    // 0x182232512: sub r15, rcx
    r15 = t395;

    // 0x182232515: mov r10, qword ptr [rbp - 0x20]
    r10 = v6648;

    // 0x182232519: imul r15, r10
    r15 = t396;

    // 0x18223251d: add r15, rax
    r15 = t397;

    // 0x18223253e: imul rax, r14
    rax = t398;

    // 0x182232542: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3452;

    // 0x182232549: add rax, rdx
    rax = t399;

    // 0x18223254c: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3426;

    // 0x182232553: sub rdx, rdi
    rdx = t400;

    // 0x182232556: add rdx, rcx
    rdx = t401;

    // 0x182232563: add rcx, rdx
    rcx = t402;

    // 0x182232566: imul rcx, r10
    rcx = t403;

    // 0x18223256a: add rcx, rdi
    rcx = t404;

    // 0x182232574: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3178;

    // 0x18223257b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3439;

    // 0x18223257f: sub rcx, rdx
    rcx = v8525;

    // 0x182232582: imul rcx, r10
    rcx = t405;

    // 0x182232586: add rcx, rdx
    rcx = v8537;

    // 0x18223259a: mov r9, qword ptr [rbp - 0x98]
    r9 = v5331;

    // 0x1822325a1: imul rcx, r9
    rcx = v8560;

    // 0x1822325b2: add rdx, qword ptr [rbp - 0x118]
    rdx = t406;

    // 0x1822325b9: add rcx, qword ptr [rbp - 0x100]
    rcx = t407;

    // 0x1822325c0: mov r10, qword ptr [rbp - 0x30]
    r10 = v5360;

    // 0x1822325c4: imul rdx, r10
    rdx = t408;

    // 0x1822325c8: sub rcx, rdx
    rcx = t409;

    // 0x1822325d5: add rdi, rcx
    rdi = t410;

    // 0x1822325e2: imul rcx, r9
    rcx = v8618;

    // 0x1822325ed: add rcx, rdx
    rcx = t411;

    // 0x1822325fa: add rdx, rcx
    rdx = t412;

    // 0x1822325fd: imul rdi, r11
    rdi = t413;

    // 0x182232601: add rdx, rdi
    rdx = t414;

    // 0x182232615: imul rcx, r14
    rcx = t415;

    // 0x182232623: add rdx, rcx
    rdx = t416;

    // 0x18223262a: sub rcx, rdx
    rcx = v8675;

    // 0x182232637: add rdi, rcx
    rdi = t417;

    // 0x18223263a: imul rdi, r9
    rdi = v8703;

    // 0x18223263e: sub rcx, rdi
    rcx = t418;

    // 0x182232641: mov rbx, rdi
    rbx = v8711;

    // 0x18223264e: add rdi, rcx
    rdi = t419;

    // 0x182232651: imul rdi, r10
    rdi = t420;

    // 0x182232655: sub rcx, rdi
    rcx = t421;

    // 0x182232662: add r8, rcx
    r8 = t422;

    // 0x182232665: imul r8, r12
    r8 = v8749;

    // 0x182232669: sub rcx, r8
    rcx = t423;

    // 0x182232676: add r9, rcx
    r9 = t424;

    // 0x182232679: imul r9, r11
    r9 = t425;

    // 0x18223267d: sub rcx, r9
    rcx = t426;

    // 0x18223268a: add r10, rcx
    r10 = t427;

    // 0x18223268d: imul r10, rsi
    r10 = v8793;

    // 0x182232691: sub rcx, r10
    rcx = t428;

    // 0x18223269e: add r11, rcx
    r11 = t429;

    // 0x1822326a1: imul r11, qword ptr [rbp - 0x48]
    r11 = t430;

    // 0x1822326a6: add rax, rdx
    rax = v8466;

    // 0x1822326a9: add rax, rbx
    rax = t431;

    // 0x1822326ac: add rax, rdi
    rax = t432;

    // 0x1822326af: add rax, r8
    rax = t433;

    // 0x1822326b2: add rax, r9
    rax = t434;

    // 0x1822326b5: add rax, r10
    rax = t435;

    // 0x1822326b8: add rax, r11
    rax = t436;

    // 0x1822326c5: add rcx, rax
    rcx = t437;

    // 0x1822326c8: add rcx, qword ptr [rbp - 0x38]
    rcx = t438;

    // 0x1822326cc: mov r12, r13
    r12 = v7616;

    // 0x1822326d6: pop rbp
    rbp = v2057;

    // 0x182224401: mov rsp, r12
    rsp = v8901;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = v6678;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = t439;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7249;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7691;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7837;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = t440;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = t441;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v8130;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v8210;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v8430;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v8506;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v8541;

    // 0x180006352: mov rdi, rdx
    rdi = v8938;

    // 0x180006355: mov rdx, rcx
    rdx = v8986;

    // 0x180006358: mov r15, qword ptr [rsp + 0x90]
    r15 = v6350;

    // 0x18000637e: movabs r11, 0x94d049bb133111eb
    r11 = 0x94d049bb133111eb;

    // 0x180006388: mov r10, rcx
    r10 = v8986;

    // 0x18000638b: imul r10, r11
    r10 = t442;

    // 0x18000638f: mov rbp, r10
    rbp = v9130;

    // 0x180006392: shr rbp, 0x20
    rbp = t443;

    // 0x180006396: mov rcx, r10
    rcx = v9130;

    // 0x180006399: shr rcx, 0x3c
    rcx = t444;

    // 0x18000639d: shr rbp, cl
    rbp = t445;

    // 0x1800063aa: xor rbp, r10
    rbp = t446;

    // 0x1800063ad: imul rbp, r11
    rbp = t447;

    // 0x1800063b1: xor rbp, rdx
    rbp = t448;

    // 0x1800063b4: shl rdi, 0x28
    rdi = t449;

    // 0x1800063b8: or rdi, r8
    rdi = t450;

    // 0x1800063bb: mov r13, qword ptr [r15 + 0x10]
    r13 = t451;

    // 0x1800063bf: mov rbx, qword ptr [r15 + 0x18]
    rbx = t452;

    // 0x1800063c3: mov r8, rbx
    r8 = v9195;

    // 0x1800063c6: sub r8, r13
    r8 = t453;

    // 0x1800063c9: lea rsi, [rdi + r13]
    rsi = t454;

    // 0x1800063d6: imul r12, rbp
    r12 = t455;

    // 0x1800063da: xor r12, rcx
    r12 = t456;

    // 0x1800063dd: mov r8, rsi
    r8 = v9207;

    // 0x1800063e0: or r8, r12
    r8 = t457;

    // 0x1800063ed: imul rcx, rbp
    rcx = t458;

    // 0x1800063fb: xor r15, rcx
    r15 = t459;

    // 0x1800063fe: imul r14, rbp
    r14 = t460;

    // 0x180006402: xor r14, rax
    r14 = t461;

    // 0x180006430: lea rax, [r15 + r14]
    rax = t462;

    // 0x180006434: mov ecx, r14d
    rcx = t463;

    // 0x180006437: shl rax, cl
    rax = t464;

    // 0x180006444: imul rcx, rbp
    rcx = t465;

    // 0x180006452: xor rdx, r8
    rdx = t466;

    // 0x180006455: xor rdx, rcx
    rdx = t467;

    // 0x180006462: imul rcx, rbp
    rcx = t468;

    // 0x18000646d: sub r8, rcx
    r8 = t469;

    // 0x180006470: mov rcx, rax
    rcx = v9289;

    // 0x180006473: call r8
    rsp = 0x7fff001fef88;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t470;
    *(uint8_t*)0x7fff001fee4e = t471;
    *(uint8_t*)0x7fff001fee4d = t472;
    *(uint8_t*)0x7fff001fee4c = t473;
    *(uint8_t*)0x7fff001fee4b = t474;
    *(uint8_t*)0x7fff001fee4a = t475;
    *(uint8_t*)0x7fff001fee49 = t476;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t477;
    *(uint8_t*)0x7fff001fee6e = t478;
    *(uint8_t*)0x7fff001fee6d = t479;
    *(uint8_t*)0x7fff001fee6c = t480;
    *(uint8_t*)0x7fff001fee6b = t481;
    *(uint8_t*)0x7fff001fee6a = t482;
    *(uint8_t*)0x7fff001fee69 = t483;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t484;
    *(uint8_t*)0x7fff001fee76 = t485;
    *(uint8_t*)0x7fff001fee75 = t486;
    *(uint8_t*)0x7fff001fee74 = t487;
    *(uint8_t*)0x7fff001fee73 = t488;
    *(uint8_t*)0x7fff001fee72 = t489;
    *(uint8_t*)0x7fff001fee71 = t490;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t491;
    *(uint8_t*)0x7fff001fee7e = t492;
    *(uint8_t*)0x7fff001fee7d = t493;
    *(uint8_t*)0x7fff001fee7c = t494;
    *(uint8_t*)0x7fff001fee7b = t495;
    *(uint8_t*)0x7fff001fee7a = t496;
    *(uint8_t*)0x7fff001fee79 = t497;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t498;
    *(uint8_t*)0x7fff001fee96 = t499;
    *(uint8_t*)0x7fff001fee95 = t500;
    *(uint8_t*)0x7fff001fee94 = t501;
    *(uint8_t*)0x7fff001fee93 = t502;
    *(uint8_t*)0x7fff001fee92 = t503;
    *(uint8_t*)0x7fff001fee91 = t504;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t505;
    *(uint8_t*)0x7fff001feeae = t506;
    *(uint8_t*)0x7fff001feead = t507;
    *(uint8_t*)0x7fff001feeac = t508;
    *(uint8_t*)0x7fff001feeab = t509;
    *(uint8_t*)0x7fff001feeaa = t510;
    *(uint8_t*)0x7fff001feea9 = t511;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t512;
    *(uint8_t*)0x7fff001fef1e = t513;
    *(uint8_t*)0x7fff001fef1d = t514;
    *(uint8_t*)0x7fff001fef1c = t515;
    *(uint8_t*)0x7fff001fef1b = t516;
    *(uint8_t*)0x7fff001fef1a = t517;
    *(uint8_t*)0x7fff001fef19 = t518;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t519;
    *(uint8_t*)0x7fff001fef5e = t520;
    *(uint8_t*)0x7fff001fef5d = t521;
    *(uint8_t*)0x7fff001fef5c = t522;
    *(uint8_t*)0x7fff001fef5b = t523;
    *(uint8_t*)0x7fff001fef5a = t524;
    *(uint8_t*)0x7fff001fef59 = t525;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t526;
    *(uint8_t*)0x7fff001fef76 = t527;
    *(uint8_t*)0x7fff001fef75 = t528;
    *(uint8_t*)0x7fff001fef74 = t529;
    *(uint8_t*)0x7fff001fef73 = t530;
    *(uint8_t*)0x7fff001fef72 = t531;
    *(uint8_t*)0x7fff001fef71 = t532;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t533;
    *(uint8_t*)0x7fff001fefa6 = t534;
    *(uint8_t*)0x7fff001fefa5 = t535;
    *(uint8_t*)0x7fff001fefa4 = t536;
    *(uint8_t*)0x7fff001fefa3 = t537;
    *(uint8_t*)0x7fff001fefa2 = t538;
    *(uint8_t*)0x7fff001fefa1 = t539;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t540;
    *(uint8_t*)0x7fff001fefae = t541;
    *(uint8_t*)0x7fff001fefad = t542;
    *(uint8_t*)0x7fff001fefac = t543;
    *(uint8_t*)0x7fff001fefab = t544;
    *(uint8_t*)0x7fff001fefaa = t545;
    *(uint8_t*)0x7fff001fefa9 = t546;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18222571e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822c8329: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822c833a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182231369: push rbp
    *(uint8_t*)0x7fff001fee37 = t526;
    *(uint8_t*)0x7fff001fee36 = t527;
    *(uint8_t*)0x7fff001fee35 = t528;
    *(uint8_t*)0x7fff001fee34 = t529;
    *(uint8_t*)0x7fff001fee33 = t530;
    *(uint8_t*)0x7fff001fee32 = t531;
    *(uint8_t*)0x7fff001fee31 = t532;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18223137c: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x182231395: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x89ce72712b16094f;

    // 0x1822313a8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x89ce72712b160950;

    // 0x1822313ae: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xe1;
    *(uint8_t*)0x7fff001fede6 = 0x7e;
    *(uint8_t*)0x7fff001fede5 = 0xd4;
    *(uint8_t*)0x7fff001fede4 = 0x58;
    *(uint8_t*)0x7fff001fede3 = 0xc;
    *(uint8_t*)0x7fff001fede2 = 0x3d;
    *(uint8_t*)0x7fff001fede1 = 0x6;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1822313b5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2851;

    // 0x1822313c3: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2866;

    // 0x1822313f4: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x40ed92f3d51b6796;

    // 0x182231405: mov ebx, r14d
    *(bytes<0>*)<sym> = t547;

    // 0x182231408: and ebx, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x18223140b: add ebx, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x182231423: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t550;
    *(uint8_t*)0x7fff001fed86 = t551;
    *(uint8_t*)0x7fff001fed85 = t552;
    *(uint8_t*)0x7fff001fed84 = t553;
    *(uint8_t*)0x7fff001fed83 = t554;
    *(uint8_t*)0x7fff001fed82 = t555;
    *(uint8_t*)0x7fff001fed81 = t556;
    *(uint64_t*)0x7fff001fed80 = v2970;

    // 0x18223144d: cmp r13, r8
    *(bytes<0>*)<sym> = t557;

    // 0x182231450: adc r9d, 0
    *(bytes<0>*)<sym> = t558;

    // 0x182231454: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t559;
    *(uint8_t*)0x7fff001fedf6 = t560;
    *(uint8_t*)0x7fff001fedf5 = t561;
    *(uint8_t*)0x7fff001fedf4 = t562;
    *(uint8_t*)0x7fff001fedf3 = t563;
    *(uint8_t*)0x7fff001fedf2 = t564;
    *(uint8_t*)0x7fff001fedf1 = t565;
    *(uint64_t*)0x7fff001fedf0 = v2935;

    // 0x18223145f: and r15d, r11d
    *(bytes<0>*)<sym> = t566;

    // 0x18223146c: mov r12d, r11d
    *(bytes<0>*)<sym> = t567;

    // 0x18223146f: and r12d, 1
    *(bytes<0>*)<sym> = t568;

    // 0x182231473: lea r15d, [r12 + r15*2]
    *(bytes<0>*)<sym> = t569;

    // 0x182231477: and r11d, 0x1ff80000
    *(bytes<0>*)<sym> = t570;

    // 0x18223147e: or r11d, r15d
    *(bytes<0>*)<sym> = t571;

    // 0x182231481: cmp r8, rbx
    *(bytes<0>*)<sym> = t572;

    // 0x182231484: adc r11d, 0
    *(bytes<0>*)<sym> = t573;

    // 0x182231488: cmp r10, r13
    *(bytes<0>*)<sym> = t574;

    // 0x18223148e: adc ebx, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x1822314b9: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x5c;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x73;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x65;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3178;

    // 0x1822314cb: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v3074;

    // 0x1822314e6: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x98;
    *(uint8_t*)0x7fff001fed76 = 0x4;
    *(uint8_t*)0x7fff001fed75 = 0x34;
    *(uint8_t*)0x7fff001fed74 = 0x2e;
    *(uint8_t*)0x7fff001fed73 = 0xcb;
    *(uint8_t*)0x7fff001fed72 = 0xcb;
    *(uint8_t*)0x7fff001fed71 = 0xd3;
    *(uint64_t*)0x7fff001fed70 = v3244;

    // 0x1822314f1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t576;
    *(uint8_t*)0x7fff001fedfe = t577;
    *(uint8_t*)0x7fff001fedfd = t578;
    *(uint8_t*)0x7fff001fedfc = t579;
    *(uint8_t*)0x7fff001fedfb = t580;
    *(uint8_t*)0x7fff001fedfa = t581;
    *(uint8_t*)0x7fff001fedf9 = t582;
    *(uint64_t*)0x7fff001fedf8 = v3257;

    // 0x1822314f9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3270;

    // 0x182231504: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3283;

    // 0x18223150c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3296;

    // 0x182231514: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t583;
    *(uint8_t*)0x7fff001fedc6 = t584;
    *(uint8_t*)0x7fff001fedc5 = t585;
    *(uint8_t*)0x7fff001fedc4 = t586;
    *(uint8_t*)0x7fff001fedc3 = t587;
    *(uint8_t*)0x7fff001fedc2 = t588;
    *(uint8_t*)0x7fff001fedc1 = t589;
    *(uint64_t*)0x7fff001fedc0 = v3309;

    // 0x18223151c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t590;
    *(uint8_t*)0x7fff001fed0e = t591;
    *(uint8_t*)0x7fff001fed0d = t592;
    *(uint8_t*)0x7fff001fed0c = t593;
    *(uint8_t*)0x7fff001fed0b = t594;
    *(uint8_t*)0x7fff001fed0a = t595;
    *(uint8_t*)0x7fff001fed09 = t596;
    *(uint64_t*)0x7fff001fed08 = v3322;

    // 0x182231527: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3335;

    // 0x182231532: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3348;

    // 0x182231540: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3361;

    // 0x18223154e: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3374;

    // 0x18223155c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t597;
    *(uint8_t*)0x7fff001fed06 = t598;
    *(uint8_t*)0x7fff001fed05 = t599;
    *(uint8_t*)0x7fff001fed04 = t600;
    *(uint8_t*)0x7fff001fed03 = t601;
    *(uint8_t*)0x7fff001fed02 = t602;
    *(uint8_t*)0x7fff001fed01 = t603;
    *(uint64_t*)0x7fff001fed00 = v3387;

    // 0x18223156a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t604;
    *(uint8_t*)0x7fff001fed7e = t605;
    *(uint8_t*)0x7fff001fed7d = t606;
    *(uint8_t*)0x7fff001fed7c = t607;
    *(uint8_t*)0x7fff001fed7b = t608;
    *(uint8_t*)0x7fff001fed7a = t609;
    *(uint8_t*)0x7fff001fed79 = t610;
    *(uint64_t*)0x7fff001fed78 = v3400;

    // 0x182231578: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t611;
    *(uint8_t*)0x7fff001fecde = t612;
    *(uint8_t*)0x7fff001fecdd = t613;
    *(uint8_t*)0x7fff001fecdc = t614;
    *(uint8_t*)0x7fff001fecdb = t615;
    *(uint8_t*)0x7fff001fecda = t616;
    *(uint8_t*)0x7fff001fecd9 = t617;
    *(uint64_t*)0x7fff001fecd8 = v3413;

    // 0x182231586: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = t618;
    *(uint8_t*)0x7fff001fecce = t619;
    *(uint8_t*)0x7fff001feccd = t620;
    *(uint8_t*)0x7fff001feccc = t621;
    *(uint8_t*)0x7fff001feccb = t622;
    *(uint8_t*)0x7fff001fecca = t623;
    *(uint8_t*)0x7fff001fecc9 = t624;
    *(uint64_t*)0x7fff001fecc8 = v3426;

    // 0x182231594: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3439;

    // 0x18223159f: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xbd;
    *(uint64_t*)0x7fff001fecd0 = v3452;

    // 0x1822315a6: mov qword ptr [r10 + rbx], r15
    *(uint8_t*)0x35 = t625;
    *(uint8_t*)0x34 = t626;
    *(uint8_t*)0x33 = t627;
    *(uint8_t*)0x32 = t628;
    *(uint8_t*)0x31 = t629;
    *(uint8_t*)0x30 = t630;
    *(uint8_t*)0x2f = t631;
    *(uint64_t*)0x2e = v3236;

    // 0x1822315d7: lea ebx, [r11 + r9]
    *(bytes<0>*)<sym> = t632;

    // 0x1822315ec: movdqu xmmword ptr [r15 + rsi], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x69;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x74;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x6e;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x41;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x79;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x73;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x61;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x690074006e00410079007300610045;

    // 0x182231635: cmp rbx, 0x10
    *(bytes<0>*)<sym> = t633;

    // 0x18223163c: adc r15d, r9d
    *(bytes<0>*)<sym> = t634;

    // 0x18223164d: movdqu xmmword ptr [rbx + rsi], xmm2
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x65;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x43;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x5c;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x74;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x61;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x65;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x68;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x650043005c00740061006500680043;

    // 0x18223167e: cmp rbx, r13
    *(bytes<0>*)<sym> = t635;

    // 0x182231684: adc r15d, r9d
    *(bytes<0>*)<sym> = t636;

    // 0x18223169b: movdqu xmmword ptr [rbx + rsi], xmm1
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x61;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x63;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x69;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x66;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x69;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x74;
    *(uint8_t*)0x21 = 0x0;
    *(uint128_t*)0x20 = 0x740061006300690066006900740072;

    // 0x1822316aa: cmp r8, r13
    *(bytes<0>*)<sym> = t637;

    // 0x1822316ad: adc r11d, r9d
    *(bytes<0>*)<sym> = t638;

    // 0x1822316d0: mov word ptr [r8 + rsi], di
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint16_t*)0x36 = 0x0;

    // 0x1822316e2: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xa54dcc73fe1bff30;

    // 0x182231758: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4021;

    // 0x18223179b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t639;
    *(uint8_t*)0x7fff001fedee = t640;
    *(uint8_t*)0x7fff001feded = t641;
    *(uint8_t*)0x7fff001fedec = t642;
    *(uint8_t*)0x7fff001fedeb = t643;
    *(uint8_t*)0x7fff001fedea = t644;
    *(uint8_t*)0x7fff001fede9 = t645;
    *(uint64_t*)0x7fff001fede8 = v4108;

    // 0x1822317cf: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3871;

    // 0x1822317dd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xed;
    *(uint8_t*)0x7fff001fed3e = 0x40;
    *(uint8_t*)0x7fff001fed3d = 0xb0;
    *(uint8_t*)0x7fff001fed3c = 0x28;
    *(uint8_t*)0x7fff001fed3b = 0xf4;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0x58;
    *(uint64_t*)0x7fff001fed38 = v4192;

    // 0x1822318c8: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v4464;

    // 0x18223190d: cmp r10, rcx
    *(bytes<0>*)<sym> = t646;

    // 0x182231940: and r10d, edi
    *(bytes<0>*)<sym> = t647;

    // 0x182231943: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t648;
    *(uint8_t*)0x7fff001fed26 = t649;
    *(uint8_t*)0x7fff001fed25 = t650;
    *(uint8_t*)0x7fff001fed24 = t651;
    *(uint8_t*)0x7fff001fed23 = t652;
    *(uint8_t*)0x7fff001fed22 = t653;
    *(uint8_t*)0x7fff001fed21 = t654;
    *(uint64_t*)0x7fff001fed20 = v4617;

    // 0x182231996: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4724;

    // 0x1822319df: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4811;

    // 0x1822319fc: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4578;

    // 0x182231a31: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x38d2cc768e161bc5;

    // 0x182231a38: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4926;

    // 0x182231a4c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4943;

    // 0x182231b97: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5331;

    // 0x182231bad: and ecx, r9d
    *(bytes<0>*)<sym> = t655;

    // 0x182231bb3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t656;
    *(uint8_t*)0x7fff001fee06 = t657;
    *(uint8_t*)0x7fff001fee05 = t658;
    *(uint8_t*)0x7fff001fee04 = t659;
    *(uint8_t*)0x7fff001fee03 = t660;
    *(uint8_t*)0x7fff001fee02 = t661;
    *(uint8_t*)0x7fff001fee01 = t662;
    *(uint64_t*)0x7fff001fee00 = v5360;

    // 0x182231be6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t663;
    *(uint8_t*)0x7fff001fed1e = t664;
    *(uint8_t*)0x7fff001fed1d = t665;
    *(uint8_t*)0x7fff001fed1c = t666;
    *(uint8_t*)0x7fff001fed1b = t667;
    *(uint8_t*)0x7fff001fed1a = t668;
    *(uint8_t*)0x7fff001fed19 = t669;
    *(uint64_t*)0x7fff001fed18 = v5431;

    // 0x182231cf8: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t670;
    *(uint8_t*)0x7fff001fed6e = t671;
    *(uint8_t*)0x7fff001fed6d = t672;
    *(uint8_t*)0x7fff001fed6c = t673;
    *(uint8_t*)0x7fff001fed6b = t674;
    *(uint8_t*)0x7fff001fed6a = t675;
    *(uint8_t*)0x7fff001fed69 = t676;
    *(uint64_t*)0x7fff001fed68 = v5344;

    // 0x182231d03: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t677;
    *(uint8_t*)0x7fff001fed56 = t678;
    *(uint8_t*)0x7fff001fed55 = t679;
    *(uint8_t*)0x7fff001fed54 = t680;
    *(uint8_t*)0x7fff001fed53 = t681;
    *(uint8_t*)0x7fff001fed52 = t682;
    *(uint8_t*)0x7fff001fed51 = t683;
    *(uint64_t*)0x7fff001fed50 = v5764;

    // 0x182231d0d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t684;
    *(uint8_t*)0x7fff001fed66 = t685;
    *(uint8_t*)0x7fff001fed65 = t686;
    *(uint8_t*)0x7fff001fed64 = t687;
    *(uint8_t*)0x7fff001fed63 = t688;
    *(uint8_t*)0x7fff001fed62 = t689;
    *(uint8_t*)0x7fff001fed61 = t690;
    *(uint64_t*)0x7fff001fed60 = v5738;

    // 0x182231d14: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t691;
    *(uint8_t*)0x7fff001fee0e = t692;
    *(uint8_t*)0x7fff001fee0d = t693;
    *(uint8_t*)0x7fff001fee0c = t694;
    *(uint8_t*)0x7fff001fee0b = t695;
    *(uint8_t*)0x7fff001fee0a = t696;
    *(uint8_t*)0x7fff001fee09 = t697;
    *(uint64_t*)0x7fff001fee08 = v5043;

    // 0x182231d2c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5819;

    // 0x182231d62: and esi, r9d
    *(bytes<0>*)<sym> = t698;

    // 0x182231d68: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t699;
    *(uint8_t*)0x7fff001fee26 = t700;
    *(uint8_t*)0x7fff001fee25 = t701;
    *(uint8_t*)0x7fff001fee24 = t702;
    *(uint8_t*)0x7fff001fee23 = t703;
    *(uint8_t*)0x7fff001fee22 = t704;
    *(uint8_t*)0x7fff001fee21 = t705;
    *(uint64_t*)0x7fff001fee20 = v5893;

    // 0x182231d76: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t706;
    *(uint8_t*)0x7fff001fed36 = t707;
    *(uint8_t*)0x7fff001fed35 = t708;
    *(uint8_t*)0x7fff001fed34 = t709;
    *(uint8_t*)0x7fff001fed33 = t710;
    *(uint8_t*)0x7fff001fed32 = t711;
    *(uint8_t*)0x7fff001fed31 = t712;
    *(uint64_t*)0x7fff001fed30 = v5924;

    // 0x182231da1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t713;
    *(uint8_t*)0x7fff001fed5e = t714;
    *(uint8_t*)0x7fff001fed5d = t715;
    *(uint8_t*)0x7fff001fed5c = t716;
    *(uint8_t*)0x7fff001fed5b = t717;
    *(uint8_t*)0x7fff001fed5a = t718;
    *(uint8_t*)0x7fff001fed59 = t719;
    *(uint64_t*)0x7fff001fed58 = v5990;

    // 0x182231e1a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6132;

    // 0x182231e2f: cmp r8, rcx
    *(bytes<0>*)<sym> = t720;

    // 0x182231e32: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t721;
    *(uint8_t*)0x7fff001fee2f = t721;

    // 0x182231e6f: cmp r10, rcx
    *(bytes<0>*)<sym> = t722;

    // 0x182231eaf: cmp r12, rcx
    *(bytes<0>*)<sym> = t723;

    // 0x182231ee4: mov qword ptr [r11 + rcx], r10
    *(uint8_t*)0x7fff001ff027 = t724;
    *(uint8_t*)0x7fff001ff026 = t725;
    *(uint8_t*)0x7fff001ff025 = t726;
    *(uint8_t*)0x7fff001ff024 = t727;
    *(uint8_t*)0x7fff001ff023 = t728;
    *(uint8_t*)0x7fff001ff022 = t729;
    *(uint8_t*)0x7fff001ff021 = t730;
    *(uint64_t*)0x7fff001ff020 = v6350;

    // 0x182231f35: mov r12d, r14d
    *(bytes<0>*)<sym> = t731;

    // 0x182231f38: mov ecx, r14d
    *(bytes<0>*)<sym> = t731;

    // 0x182231f45: movzx ecx, cl
    *(bytes<0>*)<sym> = t732;
    *(bytes<0>*)<sym> = t733;

    // 0x182231f4c: and ecx, esi
    *(bytes<0>*)<sym> = t734;

    // 0x182231f55: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t735;
    *(uint8_t*)0x7fff001fedee = t736;
    *(uint8_t*)0x7fff001feded = t737;
    *(uint8_t*)0x7fff001fedec = t738;
    *(uint8_t*)0x7fff001fedeb = t739;
    *(uint8_t*)0x7fff001fedea = t740;
    *(uint8_t*)0x7fff001fede9 = t741;
    *(uint64_t*)0x7fff001fede8 = v6504;

    // 0x182231f5c: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t742;
    *(uint8_t*)0x7fff001fee0e = t743;
    *(uint8_t*)0x7fff001fee0d = t744;
    *(uint8_t*)0x7fff001fee0c = t745;
    *(uint8_t*)0x7fff001fee0b = t746;
    *(uint8_t*)0x7fff001fee0a = t747;
    *(uint8_t*)0x7fff001fee09 = t748;
    *(uint64_t*)0x7fff001fee08 = v6528;

    // 0x182231fc6: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t749;
    *(uint8_t*)0x7fff001fee16 = t750;
    *(uint8_t*)0x7fff001fee15 = t751;
    *(uint8_t*)0x7fff001fee14 = t752;
    *(uint8_t*)0x7fff001fee13 = t753;
    *(uint8_t*)0x7fff001fee12 = t754;
    *(uint8_t*)0x7fff001fee11 = t755;
    *(uint64_t*)0x7fff001fee10 = v6648;

    // 0x182231ff7: movzx edx, r8b
    *(bytes<0>*)<sym> = t756;
    *(bytes<0>*)<sym> = t757;

    // 0x182231fff: or edx, r11d
    *(bytes<0>*)<sym> = t758;

    // 0x182232002: and edx, esi
    *(bytes<0>*)<sym> = t759;

    // 0x182232004: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t760;
    *(uint8_t*)0x7fff001fedde = t761;
    *(uint8_t*)0x7fff001feddd = t762;
    *(uint8_t*)0x7fff001feddc = t763;
    *(uint8_t*)0x7fff001feddb = t764;
    *(uint8_t*)0x7fff001fedda = t765;
    *(uint8_t*)0x7fff001fedd9 = t766;
    *(uint64_t*)0x7fff001fedd8 = v6741;

    // 0x182232013: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t767;
    *(uint8_t*)0x7fff001fedd6 = t768;
    *(uint8_t*)0x7fff001fedd5 = t769;
    *(uint8_t*)0x7fff001fedd4 = t770;
    *(uint8_t*)0x7fff001fedd3 = t771;
    *(uint8_t*)0x7fff001fedd2 = t772;
    *(uint8_t*)0x7fff001fedd1 = t773;
    *(uint64_t*)0x7fff001fedd0 = v6767;

    // 0x18223201a: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t774;
    *(uint8_t*)0x7fff001fedce = t775;
    *(uint8_t*)0x7fff001fedcd = t776;
    *(uint8_t*)0x7fff001fedcc = t777;
    *(uint8_t*)0x7fff001fedcb = t778;
    *(uint8_t*)0x7fff001fedca = t779;
    *(uint8_t*)0x7fff001fedc9 = t780;
    *(uint64_t*)0x7fff001fedc8 = v6786;

    // 0x182232092: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x29;
    *(uint8_t*)0x7fff001fee1d = 0xb5;
    *(uint8_t*)0x7fff001fee1c = 0xb5;
    *(uint8_t*)0x7fff001fee1b = 0xf9;
    *(uint8_t*)0x7fff001fee1a = 0x95;
    *(uint8_t*)0x7fff001fee19 = 0x24;
    *(uint64_t*)0x7fff001fee18 = v6913;

    // 0x1822320d8: and r15d, edi
    *(bytes<0>*)<sym> = t781;

    // 0x1822320f6: cmp r8, r12
    *(bytes<0>*)<sym> = t782;

    // 0x1822320f9: adc r9d, edi
    *(bytes<0>*)<sym> = t783;

    // 0x1822320ff: cmp r8, rcx
    *(bytes<0>*)<sym> = t784;

    // 0x182232102: sbb r9d, r15d
    *(bytes<0>*)<sym> = t785;

    // 0x1822321cc: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7300;

    // 0x1822321d4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x182232253: and r8d, 0x6c69082
    *(bytes<0>*)<sym> = t786;

    // 0x18223225c: cmp rcx, rsi
    *(bytes<0>*)<sym> = t787;

    // 0x182232262: or edx, r8d
    *(bytes<0>*)<sym> = t788;

    // 0x182232265: cmp rsi, rdi
    *(bytes<0>*)<sym> = t789;

    // 0x18223227e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t790;
    *(uint8_t*)0x7fff001fedfe = t791;
    *(uint8_t*)0x7fff001fedfd = t792;
    *(uint8_t*)0x7fff001fedfc = t793;
    *(uint8_t*)0x7fff001fedfb = t794;
    *(uint8_t*)0x7fff001fedfa = t795;
    *(uint8_t*)0x7fff001fedf9 = t796;
    *(uint64_t*)0x7fff001fedf8 = v7542;

    // 0x182232289: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = t790;
    *(uint8_t*)0x7fff001fee46 = t791;
    *(uint8_t*)0x7fff001fee45 = t792;
    *(uint8_t*)0x7fff001fee44 = t793;
    *(uint8_t*)0x7fff001fee43 = t794;
    *(uint8_t*)0x7fff001fee42 = t795;
    *(uint8_t*)0x7fff001fee41 = t796;
    *(uint64_t*)0x7fff001fee40 = v7542;

    // 0x18223228c: mov qword ptr [rdi + 0x10], r10
    *(uint8_t*)0x7fff001fee57 = t797;
    *(uint8_t*)0x7fff001fee56 = t798;
    *(uint8_t*)0x7fff001fee55 = t799;
    *(uint8_t*)0x7fff001fee54 = t800;
    *(uint8_t*)0x7fff001fee53 = t801;
    *(uint8_t*)0x7fff001fee52 = t802;
    *(uint8_t*)0x7fff001fee51 = t803;
    *(uint64_t*)0x7fff001fee50 = v6678;

    // 0x182232294: mov qword ptr [rdi + 0x20], rsi
    *(uint8_t*)0x7fff001fee67 = t804;
    *(uint8_t*)0x7fff001fee66 = t805;
    *(uint8_t*)0x7fff001fee65 = t806;
    *(uint8_t*)0x7fff001fee64 = t807;
    *(uint8_t*)0x7fff001fee63 = t808;
    *(uint8_t*)0x7fff001fee62 = t809;
    *(uint8_t*)0x7fff001fee61 = t810;
    *(uint64_t*)0x7fff001fee60 = v7579;

    // 0x18223229c: mov qword ptr [rdi + 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = t811;
    *(uint8_t*)0x7fff001fee5e = t812;
    *(uint8_t*)0x7fff001fee5d = t813;
    *(uint8_t*)0x7fff001fee5c = t814;
    *(uint8_t*)0x7fff001fee5b = t815;
    *(uint8_t*)0x7fff001fee5a = t816;
    *(uint8_t*)0x7fff001fee59 = t817;
    *(uint64_t*)0x7fff001fee58 = v7592;

    // 0x1822322a0: mov qword ptr [rdi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t818;
    *(uint8_t*)0x7fff001fee76 = t819;
    *(uint8_t*)0x7fff001fee75 = t820;
    *(uint8_t*)0x7fff001fee74 = t821;
    *(uint8_t*)0x7fff001fee73 = t822;
    *(uint8_t*)0x7fff001fee72 = t823;
    *(uint8_t*)0x7fff001fee71 = t824;
    *(uint64_t*)0x7fff001fee70 = v7249;

    // 0x1822322a7: adc r15d, 0
    *(bytes<0>*)<sym> = t825;

    // 0x1822322ab: sub r15d, edx
    *(bytes<0>*)<sym> = t826;

    // 0x1822322ae: add r15d, 0x3634841
    *(bytes<0>*)<sym> = t827;

    // 0x1822322d3: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t828;
    *(uint8_t*)0x7fff001fee96 = t829;
    *(uint8_t*)0x7fff001fee95 = t830;
    *(uint8_t*)0x7fff001fee94 = t831;
    *(uint8_t*)0x7fff001fee93 = t832;
    *(uint8_t*)0x7fff001fee92 = t833;
    *(uint8_t*)0x7fff001fee91 = t834;
    *(uint64_t*)0x7fff001fee90 = v7691;

    // 0x18223233f: mov qword ptr [r13 + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = t835;
    *(uint8_t*)0x7fff001feeae = t836;
    *(uint8_t*)0x7fff001feead = t837;
    *(uint8_t*)0x7fff001feeac = t838;
    *(uint8_t*)0x7fff001feeab = t839;
    *(uint8_t*)0x7fff001feeaa = t840;
    *(uint8_t*)0x7fff001feea9 = t841;
    *(uint64_t*)0x7fff001feea8 = v7837;

    // 0x182232378: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t842;
    *(uint8_t*)0x7fff001feebe = t843;
    *(uint8_t*)0x7fff001feebd = t844;
    *(uint8_t*)0x7fff001feebc = t845;
    *(uint8_t*)0x7fff001feebb = t846;
    *(uint8_t*)0x7fff001feeba = t847;
    *(uint8_t*)0x7fff001feeb9 = t848;
    *(uint64_t*)0x7fff001feeb8 = v7900;

    // 0x18223237c: mov qword ptr [r13 + 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = t849;
    *(uint8_t*)0x7fff001feeb6 = t850;
    *(uint8_t*)0x7fff001feeb5 = t851;
    *(uint8_t*)0x7fff001feeb4 = t852;
    *(uint8_t*)0x7fff001feeb3 = t853;
    *(uint8_t*)0x7fff001feeb2 = t854;
    *(uint8_t*)0x7fff001feeb1 = t855;
    *(uint64_t*)0x7fff001feeb0 = v7892;

    // 0x1822323b1: mov qword ptr [r13 + 0x98], rax
    *(uint8_t*)0x7fff001feedf = t856;
    *(uint8_t*)0x7fff001feede = t857;
    *(uint8_t*)0x7fff001feedd = t858;
    *(uint8_t*)0x7fff001feedc = t859;
    *(uint8_t*)0x7fff001feedb = t860;
    *(uint8_t*)0x7fff001feeda = t861;
    *(uint8_t*)0x7fff001feed9 = t862;
    *(uint64_t*)0x7fff001feed8 = v7964;

    // 0x1822323b8: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t863;
    *(uint8_t*)0x7fff001feee6 = t864;
    *(uint8_t*)0x7fff001feee5 = t865;
    *(uint8_t*)0x7fff001feee4 = t866;
    *(uint8_t*)0x7fff001feee3 = t867;
    *(uint8_t*)0x7fff001feee2 = t868;
    *(uint8_t*)0x7fff001feee1 = t869;
    *(uint64_t*)0x7fff001feee0 = v7972;

    // 0x18223242c: mov qword ptr [r13 + 0x118], rax
    *(uint8_t*)0x7fff001fef5f = t870;
    *(uint8_t*)0x7fff001fef5e = t871;
    *(uint8_t*)0x7fff001fef5d = t872;
    *(uint8_t*)0x7fff001fef5c = t873;
    *(uint8_t*)0x7fff001fef5b = t874;
    *(uint8_t*)0x7fff001fef5a = t875;
    *(uint8_t*)0x7fff001fef59 = t876;
    *(uint64_t*)0x7fff001fef58 = v8130;

    // 0x1822324b3: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1822324b9: mov qword ptr [r13 + 0x130], rcx
    *(uint8_t*)0x7fff001fef77 = t877;
    *(uint8_t*)0x7fff001fef76 = t878;
    *(uint8_t*)0x7fff001fef75 = t879;
    *(uint8_t*)0x7fff001fef74 = t880;
    *(uint8_t*)0x7fff001fef73 = t881;
    *(uint8_t*)0x7fff001fef72 = t882;
    *(uint8_t*)0x7fff001fef71 = t883;
    *(uint64_t*)0x7fff001fef70 = v8210;

    // 0x182232520: mov qword ptr [r13 + 0x160], r15
    *(uint8_t*)0x7fff001fefa7 = t884;
    *(uint8_t*)0x7fff001fefa6 = t885;
    *(uint8_t*)0x7fff001fefa5 = t886;
    *(uint8_t*)0x7fff001fefa4 = t887;
    *(uint8_t*)0x7fff001fefa3 = t888;
    *(uint8_t*)0x7fff001fefa2 = t889;
    *(uint8_t*)0x7fff001fefa1 = t890;
    *(uint64_t*)0x7fff001fefa0 = v8430;

    // 0x18223256d: mov qword ptr [r13 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t891;
    *(uint8_t*)0x7fff001fefae = t892;
    *(uint8_t*)0x7fff001fefad = t893;
    *(uint8_t*)0x7fff001fefac = t894;
    *(uint8_t*)0x7fff001fefab = t895;
    *(uint8_t*)0x7fff001fefaa = t896;
    *(uint8_t*)0x7fff001fefa9 = t897;
    *(uint64_t*)0x7fff001fefa8 = v8506;

    // 0x182232589: mov qword ptr [r13 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = t898;
    *(uint8_t*)0x7fff001fefce = t899;
    *(uint8_t*)0x7fff001fefcd = t900;
    *(uint8_t*)0x7fff001fefcc = t901;
    *(uint8_t*)0x7fff001fefcb = t902;
    *(uint8_t*)0x7fff001fefca = t903;
    *(uint8_t*)0x7fff001fefc9 = t904;
    *(uint64_t*)0x7fff001fefc8 = v8541;

    // 0x182232604: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t905;
    *(uint8_t*)0x7fff001fefde = t906;
    *(uint8_t*)0x7fff001fefdd = t907;
    *(uint8_t*)0x7fff001fefdc = t908;
    *(uint8_t*)0x7fff001fefdb = t909;
    *(uint8_t*)0x7fff001fefda = t910;
    *(uint8_t*)0x7fff001fefd9 = t911;
    *(uint64_t*)0x7fff001fefd8 = v8654;

    // 0x182224404: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x182224409;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    *(bytes<0>*)<sym> = t912;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    *(bytes<0>*)<sym> = t913;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    *(bytes<0>*)<sym> = t914;

    // 0x182224411: call 0x180006342
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x182224416;

    // 0x180006342: push r15
    *(uint8_t*)0x7fff001feff7 = t915;
    *(uint8_t*)0x7fff001feff6 = t916;
    *(uint8_t*)0x7fff001feff5 = t917;
    *(uint8_t*)0x7fff001feff4 = t918;
    *(uint8_t*)0x7fff001feff3 = t919;
    *(uint8_t*)0x7fff001feff2 = t920;
    *(uint8_t*)0x7fff001feff1 = t921;
    *(uint64_t*)0x7fff001feff0 = v8936;

    // 0x180006344: push r14
    *(uint8_t*)0x7fff001fefef = t922;
    *(uint8_t*)0x7fff001fefee = t923;
    *(uint8_t*)0x7fff001fefed = t924;
    *(uint8_t*)0x7fff001fefec = t925;
    *(uint8_t*)0x7fff001fefeb = t926;
    *(uint8_t*)0x7fff001fefea = t927;
    *(uint8_t*)0x7fff001fefe9 = t928;
    *(uint64_t*)0x7fff001fefe8 = v8944;

    // 0x180006346: push r13
    *(uint8_t*)0x7fff001fefe7 = t929;
    *(uint8_t*)0x7fff001fefe6 = t930;
    *(uint8_t*)0x7fff001fefe5 = t931;
    *(uint8_t*)0x7fff001fefe4 = t932;
    *(uint8_t*)0x7fff001fefe3 = t933;
    *(uint8_t*)0x7fff001fefe2 = t934;
    *(uint8_t*)0x7fff001fefe1 = t935;
    *(uint64_t*)0x7fff001fefe0 = v8940;

    // 0x180006348: push r12
    *(uint8_t*)0x7fff001fefdf = t936;
    *(uint8_t*)0x7fff001fefde = t937;
    *(uint8_t*)0x7fff001fefdd = t938;
    *(uint8_t*)0x7fff001fefdc = t939;
    *(uint8_t*)0x7fff001fefdb = t940;
    *(uint8_t*)0x7fff001fefda = t941;
    *(uint8_t*)0x7fff001fefd9 = t942;
    *(uint64_t*)0x7fff001fefd8 = v8931;

    // 0x18000634a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t943;
    *(uint8_t*)0x7fff001fefd6 = t944;
    *(uint8_t*)0x7fff001fefd5 = t945;
    *(uint8_t*)0x7fff001fefd4 = t946;
    *(uint8_t*)0x7fff001fefd3 = t947;
    *(uint8_t*)0x7fff001fefd2 = t948;
    *(uint8_t*)0x7fff001fefd1 = t949;
    *(uint64_t*)0x7fff001fefd0 = v8976;

    // 0x18000634b: push rdi
    *(uint8_t*)0x7fff001fefcf = t950;
    *(uint8_t*)0x7fff001fefce = t951;
    *(uint8_t*)0x7fff001fefcd = t952;
    *(uint8_t*)0x7fff001fefcc = t953;
    *(uint8_t*)0x7fff001fefcb = t954;
    *(uint8_t*)0x7fff001fefca = t955;
    *(uint8_t*)0x7fff001fefc9 = t956;
    *(uint64_t*)0x7fff001fefc8 = v8966;

    // 0x18000634c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t957;
    *(uint8_t*)0x7fff001fefc6 = t958;
    *(uint8_t*)0x7fff001fefc5 = t959;
    *(uint8_t*)0x7fff001fefc4 = t960;
    *(uint8_t*)0x7fff001fefc3 = t961;
    *(uint8_t*)0x7fff001fefc2 = t962;
    *(uint8_t*)0x7fff001fefc1 = t963;
    *(uint64_t*)0x7fff001fefc0 = v8980;

    // 0x18000634d: push rbx
    *(uint8_t*)0x7fff001fefbf = t964;
    *(uint8_t*)0x7fff001fefbe = t965;
    *(uint8_t*)0x7fff001fefbd = t966;
    *(uint8_t*)0x7fff001fefbc = t967;
    *(uint8_t*)0x7fff001fefbb = t968;
    *(uint8_t*)0x7fff001fefba = t969;
    *(uint8_t*)0x7fff001fefb9 = t970;
    *(uint64_t*)0x7fff001fefb8 = v8929;

    // 0x1800063cd: cmp rdi, r8
    *(bytes<0>*)<sym> = t971;

    // 0x180006405: cmp r8, r15
    *(bytes<0>*)<sym> = t972;

    // 0x180006408: mov qword ptr [rsp + 0x20], r9
    *(uint8_t*)0x7fff001fefb7 = t973;
    *(uint8_t*)0x7fff001fefb6 = t974;
    *(uint8_t*)0x7fff001fefb5 = t975;
    *(uint8_t*)0x7fff001fefb4 = t976;
    *(uint8_t*)0x7fff001fefb3 = t977;
    *(uint8_t*)0x7fff001fefb2 = t978;
    *(uint8_t*)0x7fff001fefb1 = t979;
    *(uint64_t*)0x7fff001fefb0 = v8988;

    // 0x180006434: mov ecx, r14d
    *(bytes<0>*)<sym> = t980;

    // 0x180006473: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x64;
    *(uint64_t*)0x7fff001fef88 = 0x180006476;

    // 0x68a8d4fa4cd124d5: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t981;
    *(uint8_t*)0x9849bdf1d5800000 = t981;

    // 0x68a8d4fa4cd124d7: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t982;
    *(uint8_t*)0x9849bdf1d5800000 = t982;

    // 0x68a8d4fa4cd124d9: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t983;
    *(uint8_t*)0x9849bdf1d5800000 = t983;

    // 0x68a8d4fa4cd124db: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t984;
    *(uint8_t*)0x9849bdf1d5800000 = t984;

    // 0x68a8d4fa4cd124dd: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t985;
    *(uint8_t*)0x9849bdf1d5800000 = t985;

    // 0x68a8d4fa4cd124df: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t986;
    *(uint8_t*)0x9849bdf1d5800000 = t986;

    // 0x68a8d4fa4cd124e1: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t987;
    *(uint8_t*)0x9849bdf1d5800000 = t987;

    // 0x68a8d4fa4cd124e3: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t988;
    *(uint8_t*)0x9849bdf1d5800000 = t988;

    // 0x68a8d4fa4cd124e5: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t989;
    *(uint8_t*)0x9849bdf1d5800000 = t989;

    // 0x68a8d4fa4cd124e7: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t990;
    *(uint8_t*)0x9849bdf1d5800000 = t990;

    // 0x68a8d4fa4cd124e9: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t991;
    *(uint8_t*)0x9849bdf1d5800000 = t991;

    // 0x68a8d4fa4cd124eb: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t992;
    *(uint8_t*)0x9849bdf1d5800000 = t992;

    // 0x68a8d4fa4cd124ed: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t993;
    *(uint8_t*)0x9849bdf1d5800000 = t993;

    // 0x68a8d4fa4cd124ef: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t994;
    *(uint8_t*)0x9849bdf1d5800000 = t994;

    // 0x68a8d4fa4cd124f1: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t995;
    *(uint8_t*)0x9849bdf1d5800000 = t995;

    // 0x68a8d4fa4cd124f3: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t996;
    *(uint8_t*)0x9849bdf1d5800000 = t996;

    // 0x68a8d4fa4cd124f5: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t997;
    *(uint8_t*)0x9849bdf1d5800000 = t997;

    // 0x68a8d4fa4cd124f7: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t998;
    *(uint8_t*)0x9849bdf1d5800000 = t998;

    // 0x68a8d4fa4cd124f9: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t999;
    *(uint8_t*)0x9849bdf1d5800000 = t999;

    // 0x68a8d4fa4cd124fb: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1000;
    *(uint8_t*)0x9849bdf1d5800000 = t1000;

    // 0x68a8d4fa4cd124fd: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1001;
    *(uint8_t*)0x9849bdf1d5800000 = t1001;

    // 0x68a8d4fa4cd124ff: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1002;
    *(uint8_t*)0x9849bdf1d5800000 = t1002;

    // 0x68a8d4fa4cd12501: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1003;
    *(uint8_t*)0x9849bdf1d5800000 = t1003;

    // 0x68a8d4fa4cd12503: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1004;
    *(uint8_t*)0x9849bdf1d5800000 = t1004;

    // 0x68a8d4fa4cd12505: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1005;
    *(uint8_t*)0x9849bdf1d5800000 = t1005;

    // 0x68a8d4fa4cd12507: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1006;
    *(uint8_t*)0x9849bdf1d5800000 = t1006;

    // 0x68a8d4fa4cd12509: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1007;
    *(uint8_t*)0x9849bdf1d5800000 = t1007;

    // 0x68a8d4fa4cd1250b: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1008;
    *(uint8_t*)0x9849bdf1d5800000 = t1008;

    // 0x68a8d4fa4cd1250d: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1009;
    *(uint8_t*)0x9849bdf1d5800000 = t1009;

    // 0x68a8d4fa4cd1250f: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1010;
    *(uint8_t*)0x9849bdf1d5800000 = t1010;

    // 0x68a8d4fa4cd12511: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1011;
    *(uint8_t*)0x9849bdf1d5800000 = t1011;

    // 0x68a8d4fa4cd12513: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1012;
    *(uint8_t*)0x9849bdf1d5800000 = t1012;

    // 0x68a8d4fa4cd12515: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1013;
    *(uint8_t*)0x9849bdf1d5800000 = t1013;

    // 0x68a8d4fa4cd12517: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1014;
    *(uint8_t*)0x9849bdf1d5800000 = t1014;

    // 0x68a8d4fa4cd12519: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1015;
    *(uint8_t*)0x9849bdf1d5800000 = t1015;

    // 0x68a8d4fa4cd1251b: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1016;
    *(uint8_t*)0x9849bdf1d5800000 = t1016;

    // 0x68a8d4fa4cd1251d: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1017;
    *(uint8_t*)0x9849bdf1d5800000 = t1017;

    // 0x68a8d4fa4cd1251f: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1018;
    *(uint8_t*)0x9849bdf1d5800000 = t1018;

    // 0x68a8d4fa4cd12521: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1019;
    *(uint8_t*)0x9849bdf1d5800000 = t1019;

    // 0x68a8d4fa4cd12523: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1020;
    *(uint8_t*)0x9849bdf1d5800000 = t1020;

    // 0x68a8d4fa4cd12525: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1021;
    *(uint8_t*)0x9849bdf1d5800000 = t1021;

    // 0x68a8d4fa4cd12527: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1022;
    *(uint8_t*)0x9849bdf1d5800000 = t1022;

    // 0x68a8d4fa4cd12529: add byte ptr [rax], al
    *(uint8_t*)0x9849bdf1d5800000 = t1023;
    *(uint8_t*)0x9849bdf1d5800000 = t1023;
```
