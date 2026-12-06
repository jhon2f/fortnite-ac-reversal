# Devirtualized pseudocode — chain driver_1403eb7fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eb7fa` |
| seed | `0x8a45608cbaef66cf` |
| insns_emulated | `2373` |
| expected_insns | `2312` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404564da` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2082 |
| raw mem_writes | 2478 |
| stmts after lifting | 4560 |
| constant-only writes before fold | 2741 |
| constant-only writes after fold  | 2741 |
| byte-stores coalesced | 254 |
| stmts killed by DCE | 1856 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0e0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v5087 ^ v5083)
    t2 = (v5089 * v5083)
    t3 = (v5100 >> 0x3c)
    t4 = (v5109 >> 0x20)
    t5 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
    t6 = (v5118 ^ v5096)
    t7 = (v5137 * v5083)
    t8 = (v5150 ^ v5148)
    t9 = (v5152 * v5148)
   t10 = (v5163 >> 0x3c)
   t11 = (v5172 >> 0x20)
   t12 = (v5174 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
   t13 = (v5181 ^ v5159)
   t14 = (v5188 * v5148)
   t15 = (v5144 ^ v5195)
   t16 = (v5208 ^ v5206)
   t17 = (v5212 * v5206)
   t18 = (v5223 >> 0x3c)
   t19 = (v5232 >> 0x20)
   t20 = (v5234 >> (zext<64>(extract<7:0>(v5225)) & 0x3f))
   t21 = (v5248 ^ v5199)
   t22 = (v5241 ^ v5219)
   t23 = (v5257 * v5206)
   t24 = (v5264 ^ v5195)
   t25 = (v5275 ^ v5268)
   t26 = (v5277 | v5250)
   t27 = concat(extract<63:8>(v5324), ((v5329 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v5324), 0x0)
   t29 = (v5342 ^ v5340)
   t30 = (v5344 * v5340)
   t31 = (v5355 >> 0x3c)
   t32 = (v5364 >> 0x20)
   t33 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
   t34 = (v5373 ^ v5351)
   t35 = (v5380 * v5340)
   t36 = (v5387 ^ v5195)
   t37 = concat(0x0, ((v5406 == 1) ? 0x1 : 0x0))
   t38 = (v5425 ^ v5423)
   t39 = (v5427 * v5423)
   t40 = (v5438 >> 0x3c)
   t41 = (v5447 >> 0x20)
   t42 = (v5449 >> (zext<64>(extract<7:0>(v5440)) & 0x3f))
   t43 = (v5456 ^ v5434)
   t44 = (v5463 * v5423)
   t45 = (v5470 ^ v5195)
   t46 = (v5492 - v5129)
   t47 = (v5510 + v5502)
   t48 = (v5524 ^ v5520)
   t49 = (v5526 * v5520)
   t50 = (v5537 >> 0x3c)
   t51 = (v5546 >> 0x20)
   t52 = (v5548 >> (zext<64>(extract<7:0>(v5539)) & 0x3f))
   t53 = (v5564 ^ v5562)
   t54 = (v5568 * v5562)
   t55 = (v5579 >> 0x3c)
   t56 = (v5588 >> 0x20)
   t57 = (v5590 >> (zext<64>(extract<7:0>(v5581)) & 0x3f))
   t58 = (v5555 ^ v5533)
   t59 = (v5604 * v5520)
   t60 = (v5597 ^ v5575)
   t61 = (v5615 * v5562)
   t62 = (v5611 ^ v5622)
   t63 = (v5633 ^ v5626)
   t64 = (v5644 ^ v5642)
   t65 = (v5646 * v5642)
   t66 = (v5657 >> 0x3c)
   t67 = (v5666 >> 0x20)
   t68 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
   t69 = (v5675 ^ v5653)
   t70 = (v5682 * v5642)
   t71 = (v5689 ^ v5622)
   t72 = (v5700 ^ v5693)
   t73 = (v5711 ^ v5709)
   t74 = (v5715 * v5709)
   t75 = (v5726 >> 0x3c)
   t76 = (v5735 >> 0x20)
   t77 = (v5737 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
   t78 = (v5702 | v5635)
   t79 = (v5744 ^ v5722)
   t80 = (v5758 * v5709)
   t81 = (v5765 ^ v5622)
   t82 = (v5776 ^ v5769)
   t83 = (v5778 | v5751)
   t84 = concat(0x0, ((v5855 == 1) ? 0x1 : 0x0))
   t85 = (v5872 ^ v5870)
   t86 = (v5874 * v5870)
   t87 = (v5885 >> 0x3c)
   t88 = (v5894 >> 0x20)
   t89 = (v5896 >> (zext<64>(extract<7:0>(v5887)) & 0x3f))
   t90 = (v5903 ^ v5881)
   t91 = (v5910 * v5870)
   t92 = (v5917 ^ v5622)
   t93 = (v5939 - v5129)
   t94 = (v5973 + v5965)
   t95 = (v6041 * v6037)
   t96 = (v6047 * v6037)
   t97 = (v6043 + v6035)
   t98 = (v6100 - v6035)
   t99 = (v6093 + v6102)
  t100 = (v6102 + v6118)
  t101 = (v6214 & v6035)
  t102 = (v6216 + v6216)
  t103 = (v6231 + v6035)
  t104 = (v6233 - v6223)
  t105 = (v6241 & v6251)
  t106 = (v6262 >> 0x28)
  t107 = (v6271 >> 0x27)
  t108 = zext<?>(v6280)
  t109 = zext<?>(v6298)
  t110 = (v6243 & v6251)
  t111 = zext<?>(v6322)
  t112 = zext<?>(v6365)
  t113 = (v6366 << 0x28)
  t114 = (v6374 | v6307)
  t115 = concat(extract<63:8>(v6307), 0x1)
  t116 = concat(extract<63:8>(v6307), 0x6b)
  t117 = (v6426 - v6260)
  t118 = (v6436 + v6260)
  t119 = (v6470 - v6461)
  t120 = (v6480 + v6472)
  t121 = (v6492 + v6500)
  t122 = (v6523 - v6525)
  t123 = (v6535 + v6525)
  t124 = (v6525 - v6381)
  t125 = (v6566 + v6381)
  t126 = (v6679 - v6672)
  t127 = (v6689 + v6672)
  t128 = (v6879 - v6872)
  t129 = (v6889 + v6881)
  t130 = (v6901 + v6909)
  t131 = (v6930 - v6932)
  t132 = (v6960 - v6956)
  t133 = (v6976 + v6968)
  t134 = (v6934 - v6956)
  t135 = (v6956 + v6932)
  t136 = (v7043 - v7041)
  t137 = (v7053 + v7041)
  t138 = concat(extract<63:8>(v7002), 0x0)
  t139 = (v7288 * v3052)
  t140 = (v7311 - v6381)
  t141 = (v7321 + v6381)
  t142 = (v7353 * v7041)
  t143 = (v7379 * v7041)
  t144 = (v7381 + v4247)
  t145 = (v7041 * v7363)
  t146 = (v7520 - v7488)
  t147 = (v7538 + v7530)
  t148 = (v7554 - v7488)
  t149 = (v7580 + v7572)
  t150 = (v9808 ^ v9804)
  t151 = (v9810 * v9804)
  t152 = (v9821 >> 0x3c)
  t153 = (v9830 >> 0x20)
  t154 = (v9832 >> (zext<64>(extract<7:0>(v9823)) & 0x3f))
  t155 = (v9839 ^ v9817)
  t156 = (v9857 * v9804)
  t157 = (v9870 ^ v9868)
  t158 = (v9872 * v9868)
  t159 = (v9883 >> 0x3c)
  t160 = (v9892 >> 0x20)
  t161 = (v9894 >> (zext<64>(extract<7:0>(v9885)) & 0x3f))
  t162 = (v9901 ^ v9879)
  t163 = (v9908 * v9868)
  t164 = (v9864 ^ v9915)
  t165 = concat(0x7fff001ff0, ((v9983 == 1) ? 0x1 : 0x0))
  t166 = (v9993 ^ v9991)
  t167 = (v9995 * v9991)
  t168 = (v10006 >> 0x3c)
  t169 = (v10015 >> 0x20)
  t170 = (v10017 >> (zext<64>(extract<7:0>(v10008)) & 0x3f))
  t171 = (v10024 ^ v10002)
  t172 = (v10031 * v9991)
  t173 = (v10038 ^ v9915)
  t174 = concat(0xfffffffffffffc, ((v10057 == 1) ? 0x1 : 0x0))
  t175 = (v10067 ^ v10065)
  t176 = (v10069 * v10065)
  t177 = (v10080 >> 0x3c)
  t178 = (v10089 >> 0x20)
  t179 = (v10091 >> (zext<64>(extract<7:0>(v10082)) & 0x3f))
  t180 = (v10098 ^ v10076)
  t181 = (v10105 * v10065)
  t182 = (v10112 ^ v9915)
  t183 = concat(0x63051f5673dfb8, ((v10131 == 1) ? 0x1 : 0x0))
  t184 = (v9806 ^ v10139)
  t185 = (v10141 * v10139)
  t186 = (v10152 >> 0x3c)
  t187 = (v10161 >> 0x20)
  t188 = (v10163 >> (zext<64>(extract<7:0>(v10154)) & 0x3f))
  t189 = (v10170 ^ v10148)
  t190 = (v10177 * v10139)
  t191 = (v10184 ^ v9915)
  t192 = (v10224 + v10216)
  t193 = concat(0xfffffffffffffc, (((v10057 == 1) ? 0x1 : 0x0) & ((v9983 == 1) ? 0x1 : 0x0)))
  t194 = concat(0xfffffffffffffc, ((((v10057 == 1) ? 0x1 : 0x0) & ((v9983 == 1) ? 0x1 : 0x0)) & ((v10131 == 1) ? 0x1 : 0x0)))
  t195 = zext<?>(v10249)
  t196 = (v10741 ^ v10737)
  t197 = (v10743 * v10737)
  t198 = (v10754 >> 0x3c)
  t199 = (v10763 >> 0x20)
  t200 = (v10765 >> (zext<64>(extract<7:0>(v10756)) & 0x3f))
  t201 = (v10772 ^ v10750)
  t202 = (v10789 * v10737)
  t203 = (v10802 ^ v10800)
  t204 = (v10806 * v10800)
  t205 = (v10817 >> 0x3c)
  t206 = (v10826 >> 0x20)
  t207 = (v10828 >> (zext<64>(extract<7:0>(v10819)) & 0x3f))
  t208 = (v10835 ^ v10813)
  t209 = (v10842 * v10800)
  t210 = (v10849 ^ v10796)
  t211 = concat(0x0, ((v10938 == 1) ? 0x1 : 0x0))
  t212 = (v10948 ^ v10946)
  t213 = (v10952 * v10946)
  t214 = (v10963 >> 0x3c)
  t215 = (v10972 >> 0x20)
  t216 = (v10974 >> (zext<64>(extract<7:0>(v10965)) & 0x3f))
  t217 = (v10981 ^ v10959)
  t218 = (v10988 * v10946)
  t219 = (v10995 ^ v10796)
  t220 = concat(0x0, ((v11021 == 1) ? 0x1 : 0x0))
  t221 = (v11044 ^ v11042)
  t222 = (v11046 * v11042)
  t223 = (v11057 >> 0x3c)
  t224 = (v11066 >> 0x20)
  t225 = (v11068 >> (zext<64>(extract<7:0>(v11059)) & 0x3f))
  t226 = (v11075 ^ v11053)
  t227 = (v11099 * v11042)
  t228 = concat(0x0, (((v10938 == 1) ? 0x1 : 0x0) & ((v11021 == 1) ? 0x1 : 0x0)))
  t229 = (v11106 ^ v10796)
  t230 = concat(0x0, ((v11146 == 1) ? 0x1 : 0x0))
  t231 = (v10950 ^ v11150)
  t232 = (v11152 * v11150)
  t233 = (v11163 >> 0x3c)
  t234 = (v11172 >> 0x20)
  t235 = (v11174 >> (zext<64>(extract<7:0>(v11165)) & 0x3f))
  t236 = (v11181 ^ v11159)
  t237 = (v11188 * v11150)
  t238 = (v11195 ^ v10796)
  t239 = (v11240 + v11232)
  t240 = (v11314 * v11316)
  t241 = (v11372 * v11316)
  t242 = (v11316 * v11352)
  t243 = concat(0x0, (((v11146 == 1) ? 0x1 : 0x0) & ((v10938 == 1) ? 0x1 : 0x0)))
  t244 = concat(0x2387ca0eb20767, ((v10057 == 1) ? 0x1 : 0x0))
  t245 = concat(0x2387ca0eb20767, (((v10057 == 1) ? 0x1 : 0x0) & ((v10131 == 1) ? 0x1 : 0x0)))
  t246 = concat(0x2387ca0eb20767, ((((v10057 == 1) ? 0x1 : 0x0) & ((v10131 == 1) ? 0x1 : 0x0)) & ((v9983 == 1) ? 0x1 : 0x0)))
  t247 = zext<?>(v11806)
  t248 = zext<?>(v11916)
  t249 = -(v11917)
  t250 = (v12127 * v12129)
  t251 = (v12185 * v12129)
  t252 = (v12129 * v12165)
  t253 = (v12286 + v11199)
  t254 = (v12382 + v12374)
  t255 = (v12446 + v10188)
  t256 = (v12484 + v12476)
  t257 = zext<?>(v12764)
  t258 = zext<?>(v12975)
  t259 = zext<?>(v13006)
  t260 = zext<?>(v13037)
  t261 = zext<?>(v13368)
  t262 = zext<?>(v13459)
  t263 = concat(v13018, v13019, v13020, v13021, v13022, v13023, v13024, v13025)
  t264 = (v13696 & v13683)
  t265 = (v13717 >> 0x23)
  t266 = (v13803 & v13788)
  t267 = (v13871 >> 0x29)
  t268 = (v13894 >> 0x2a)
  t269 = zext<?>(v13913)
  t270 = (v13840 & v13788)
  t271 = (v13937 << 0x2a)
  t272 = (v13945 | v13922)
  t273 = (v14842 - v13992)
  t274 = (v14852 + v13992)
  t275 = -(v14875)
  t276 = (v14885 + v14875)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2403)
  t341 = extract<55:48>(v2403)
  t342 = extract<47:40>(v2403)
  t343 = extract<39:32>(v2403)
  t344 = extract<31:24>(v2403)
  t345 = extract<23:16>(v2403)
  t346 = extract<15:8>(v2403)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2807)
  t362 = extract<55:48>(v2807)
  t363 = extract<47:40>(v2807)
  t364 = extract<39:32>(v2807)
  t365 = extract<31:24>(v2807)
  t366 = extract<23:16>(v2807)
  t367 = extract<15:8>(v2807)
  t368 = extract<63:56>(v2820)
  t369 = extract<55:48>(v2820)
  t370 = extract<47:40>(v2820)
  t371 = extract<39:32>(v2820)
  t372 = extract<31:24>(v2820)
  t373 = extract<23:16>(v2820)
  t374 = extract<15:8>(v2820)
  t375 = extract<63:56>(v2942)
  t376 = extract<55:48>(v2942)
  t377 = extract<47:40>(v2942)
  t378 = extract<39:32>(v2942)
  t379 = extract<31:24>(v2942)
  t380 = extract<23:16>(v2942)
  t381 = extract<15:8>(v2942)
  t382 = extract<63:56>(v2961)
  t383 = extract<55:48>(v2961)
  t384 = extract<47:40>(v2961)
  t385 = extract<39:32>(v2961)
  t386 = extract<31:24>(v2961)
  t387 = extract<23:16>(v2961)
  t388 = extract<15:8>(v2961)
  t389 = extract<63:56>(v2987)
  t390 = extract<55:48>(v2987)
  t391 = extract<47:40>(v2987)
  t392 = extract<39:32>(v2987)
  t393 = extract<31:24>(v2987)
  t394 = extract<23:16>(v2987)
  t395 = extract<15:8>(v2987)
  t396 = extract<63:56>(v3013)
  t397 = extract<55:48>(v3013)
  t398 = extract<47:40>(v3013)
  t399 = extract<39:32>(v3013)
  t400 = extract<31:24>(v3013)
  t401 = extract<23:16>(v3013)
  t402 = extract<15:8>(v3013)
  t403 = extract<63:56>(v3026)
  t404 = extract<55:48>(v3026)
  t405 = extract<47:40>(v3026)
  t406 = extract<39:32>(v3026)
  t407 = extract<31:24>(v3026)
  t408 = extract<23:16>(v3026)
  t409 = extract<15:8>(v3026)
  t410 = extract<63:56>(v3039)
  t411 = extract<55:48>(v3039)
  t412 = extract<47:40>(v3039)
  t413 = extract<39:32>(v3039)
  t414 = extract<31:24>(v3039)
  t415 = extract<23:16>(v3039)
  t416 = extract<15:8>(v3039)
  t417 = extract<63:56>(v3052)
  t418 = extract<55:48>(v3052)
  t419 = extract<47:40>(v3052)
  t420 = extract<39:32>(v3052)
  t421 = extract<31:24>(v3052)
  t422 = extract<23:16>(v3052)
  t423 = extract<15:8>(v3052)
  t424 = extract<63:56>(v3065)
  t425 = extract<55:48>(v3065)
  t426 = extract<47:40>(v3065)
  t427 = extract<39:32>(v3065)
  t428 = extract<31:24>(v3065)
  t429 = extract<23:16>(v3065)
  t430 = extract<15:8>(v3065)
  t431 = extract<63:56>(v3078)
  t432 = extract<55:48>(v3078)
  t433 = extract<47:40>(v3078)
  t434 = extract<39:32>(v3078)
  t435 = extract<31:24>(v3078)
  t436 = extract<23:16>(v3078)
  t437 = extract<15:8>(v3078)
  t438 = (v5391 - v5398)
  t439 = extract<63:56>(v5474)
  t440 = extract<55:48>(v5474)
  t441 = extract<47:40>(v5474)
  t442 = extract<39:32>(v5474)
  t443 = extract<31:24>(v5474)
  t444 = extract<23:16>(v5474)
  t445 = extract<15:8>(v5474)
  t446 = extract<63:56>(v5921)
  t447 = extract<55:48>(v5921)
  t448 = extract<47:40>(v5921)
  t449 = extract<39:32>(v5921)
  t450 = extract<31:24>(v5921)
  t451 = extract<23:16>(v5921)
  t452 = extract<15:8>(v5921)
  t453 = extract<63:56>(v6195)
  t454 = extract<55:48>(v6195)
  t455 = extract<47:40>(v6195)
  t456 = extract<39:32>(v6195)
  t457 = extract<31:24>(v6195)
  t458 = extract<23:16>(v6195)
  t459 = extract<15:8>(v6195)
  t460 = (extract<31:0>(v6273) & 0xfb832f)
  t461 = (v6253 - v6288)
  t462 = (extract<31:0>(v6264) + zext<?>(v6292))
  t463 = (v6253 - v6307)
  t464 = (v6298 - (v6280 + zext<?>(v6316)))
  t465 = (v6322 + 0x7dc197)
  t466 = extract<63:56>(v6440)
  t467 = extract<55:48>(v6440)
  t468 = extract<47:40>(v6440)
  t469 = extract<39:32>(v6440)
  t470 = extract<31:24>(v6440)
  t471 = extract<23:16>(v6440)
  t472 = extract<15:8>(v6440)
  t473 = extract<63:56>(v6504)
  t474 = extract<55:48>(v6504)
  t475 = extract<47:40>(v6504)
  t476 = extract<39:32>(v6504)
  t477 = extract<31:24>(v6504)
  t478 = extract<23:16>(v6504)
  t479 = extract<15:8>(v6504)
  t480 = extract<63:56>(v6539)
  t481 = extract<55:48>(v6539)
  t482 = extract<47:40>(v6539)
  t483 = extract<39:32>(v6539)
  t484 = extract<31:24>(v6539)
  t485 = extract<23:16>(v6539)
  t486 = extract<15:8>(v6539)
  t487 = extract<63:56>(v6693)
  t488 = extract<55:48>(v6693)
  t489 = extract<47:40>(v6693)
  t490 = extract<39:32>(v6693)
  t491 = extract<31:24>(v6693)
  t492 = extract<23:16>(v6693)
  t493 = extract<15:8>(v6693)
  t494 = extract<63:56>(v7113)
  t495 = extract<55:48>(v7113)
  t496 = extract<47:40>(v7113)
  t497 = extract<39:32>(v7113)
  t498 = extract<31:24>(v7113)
  t499 = extract<23:16>(v7113)
  t500 = extract<15:8>(v7113)
  t501 = extract<63:56>(v6570)
  t502 = extract<55:48>(v6570)
  t503 = extract<47:40>(v6570)
  t504 = extract<39:32>(v6570)
  t505 = extract<31:24>(v6570)
  t506 = extract<23:16>(v6570)
  t507 = extract<15:8>(v6570)
  t508 = extract<63:56>(v7137)
  t509 = extract<55:48>(v7137)
  t510 = extract<47:40>(v7137)
  t511 = extract<39:32>(v7137)
  t512 = extract<31:24>(v7137)
  t513 = extract<23:16>(v7137)
  t514 = extract<15:8>(v7137)
  t515 = extract<63:56>(v7150)
  t516 = extract<55:48>(v7150)
  t517 = extract<47:40>(v7150)
  t518 = extract<39:32>(v7150)
  t519 = extract<31:24>(v7150)
  t520 = extract<23:16>(v7150)
  t521 = extract<15:8>(v7150)
  t522 = extract<63:56>(v7163)
  t523 = extract<55:48>(v7163)
  t524 = extract<47:40>(v7163)
  t525 = extract<39:32>(v7163)
  t526 = extract<31:24>(v7163)
  t527 = extract<23:16>(v7163)
  t528 = extract<15:8>(v7163)
  t529 = extract<63:56>(v7176)
  t530 = extract<55:48>(v7176)
  t531 = extract<47:40>(v7176)
  t532 = extract<39:32>(v7176)
  t533 = extract<31:24>(v7176)
  t534 = extract<23:16>(v7176)
  t535 = extract<15:8>(v7176)
  t536 = extract<63:56>(v6913)
  t537 = extract<55:48>(v6913)
  t538 = extract<47:40>(v6913)
  t539 = extract<39:32>(v6913)
  t540 = extract<31:24>(v6913)
  t541 = extract<23:16>(v6913)
  t542 = extract<15:8>(v6913)
  t543 = extract<63:56>(v7030)
  t544 = extract<55:48>(v7030)
  t545 = extract<47:40>(v7030)
  t546 = extract<39:32>(v7030)
  t547 = extract<31:24>(v7030)
  t548 = extract<23:16>(v7030)
  t549 = extract<15:8>(v7030)
  t550 = extract<63:56>(v7057)
  t551 = extract<55:48>(v7057)
  t552 = extract<47:40>(v7057)
  t553 = extract<39:32>(v7057)
  t554 = extract<31:24>(v7057)
  t555 = extract<23:16>(v7057)
  t556 = extract<15:8>(v7057)
  t557 = extract<63:56>(v7296)
  t558 = extract<55:48>(v7296)
  t559 = extract<47:40>(v7296)
  t560 = extract<39:32>(v7296)
  t561 = extract<31:24>(v7296)
  t562 = extract<23:16>(v7296)
  t563 = extract<15:8>(v7296)
  t564 = extract<63:56>(v7325)
  t565 = extract<55:48>(v7325)
  t566 = extract<47:40>(v7325)
  t567 = extract<39:32>(v7325)
  t568 = extract<31:24>(v7325)
  t569 = extract<23:16>(v7325)
  t570 = extract<15:8>(v7325)
  t571 = extract<63:56>(v7441)
  t572 = extract<55:48>(v7441)
  t573 = extract<47:40>(v7441)
  t574 = extract<39:32>(v7441)
  t575 = extract<31:24>(v7441)
  t576 = extract<23:16>(v7441)
  t577 = extract<15:8>(v7441)
  t578 = extract<63:56>(v7801)
  t579 = extract<55:48>(v7801)
  t580 = extract<47:40>(v7801)
  t581 = extract<39:32>(v7801)
  t582 = extract<31:24>(v7801)
  t583 = extract<23:16>(v7801)
  t584 = extract<15:8>(v7801)
  t585 = extract<63:56>(v7841)
  t586 = extract<55:48>(v7841)
  t587 = extract<47:40>(v7841)
  t588 = extract<39:32>(v7841)
  t589 = extract<31:24>(v7841)
  t590 = extract<23:16>(v7841)
  t591 = extract<15:8>(v7841)
  t592 = extract<63:56>(v7854)
  t593 = extract<55:48>(v7854)
  t594 = extract<47:40>(v7854)
  t595 = extract<39:32>(v7854)
  t596 = extract<31:24>(v7854)
  t597 = extract<23:16>(v7854)
  t598 = extract<15:8>(v7854)
  t599 = extract<63:56>(v7867)
  t600 = extract<55:48>(v7867)
  t601 = extract<47:40>(v7867)
  t602 = extract<39:32>(v7867)
  t603 = extract<31:24>(v7867)
  t604 = extract<23:16>(v7867)
  t605 = extract<15:8>(v7867)
  t606 = extract<63:56>(v7880)
  t607 = extract<55:48>(v7880)
  t608 = extract<47:40>(v7880)
  t609 = extract<39:32>(v7880)
  t610 = extract<31:24>(v7880)
  t611 = extract<23:16>(v7880)
  t612 = extract<15:8>(v7880)
  t613 = extract<63:56>(v8059)
  t614 = extract<55:48>(v8059)
  t615 = extract<47:40>(v8059)
  t616 = extract<39:32>(v8059)
  t617 = extract<31:24>(v8059)
  t618 = extract<23:16>(v8059)
  t619 = extract<15:8>(v8059)
  t620 = extract<63:56>(v8072)
  t621 = extract<55:48>(v8072)
  t622 = extract<47:40>(v8072)
  t623 = extract<39:32>(v8072)
  t624 = extract<31:24>(v8072)
  t625 = extract<23:16>(v8072)
  t626 = extract<15:8>(v8072)
  t627 = extract<63:56>(v8085)
  t628 = extract<55:48>(v8085)
  t629 = extract<47:40>(v8085)
  t630 = extract<39:32>(v8085)
  t631 = extract<31:24>(v8085)
  t632 = extract<23:16>(v8085)
  t633 = extract<15:8>(v8085)
  t634 = extract<63:56>(v8098)
  t635 = extract<55:48>(v8098)
  t636 = extract<47:40>(v8098)
  t637 = extract<39:32>(v8098)
  t638 = extract<31:24>(v8098)
  t639 = extract<23:16>(v8098)
  t640 = extract<15:8>(v8098)
  t641 = extract<63:56>(v8111)
  t642 = extract<55:48>(v8111)
  t643 = extract<47:40>(v8111)
  t644 = extract<39:32>(v8111)
  t645 = extract<31:24>(v8111)
  t646 = extract<23:16>(v8111)
  t647 = extract<15:8>(v8111)
  t648 = (v9968 - v9975)
  t649 = ((v9983 == 1) ? 0x1 : 0x0)
  t650 = (v10042 - v10049)
  t651 = ((v10057 == 1) ? 0x1 : 0x0)
  t652 = (v10116 - v10123)
  t653 = ((v10131 == 1) ? 0x1 : 0x0)
  t654 = extract<63:56>(v10188)
  t655 = extract<55:48>(v10188)
  t656 = extract<47:40>(v10188)
  t657 = extract<39:32>(v10188)
  t658 = extract<31:24>(v10188)
  t659 = extract<23:16>(v10188)
  t660 = extract<15:8>(v10188)
  t661 = ((((v10057 == 1) ? 0x1 : 0x0) & ((v9983 == 1) ? 0x1 : 0x0)) & ((v10131 == 1) ? 0x1 : 0x0))
  t662 = zext<?>(v10248)
  t663 = (v10923 - v10930)
  t664 = ((v10938 == 1) ? 0x1 : 0x0)
  t665 = (v10999 - v11006)
  t666 = (v11124 - v11131)
  t667 = extract<63:56>(v11489)
  t668 = extract<55:48>(v11489)
  t669 = extract<47:40>(v11489)
  t670 = extract<39:32>(v11489)
  t671 = extract<31:24>(v11489)
  t672 = extract<23:16>(v11489)
  t673 = extract<15:8>(v11489)
  t674 = ((((v10057 == 1) ? 0x1 : 0x0) & ((v10131 == 1) ? 0x1 : 0x0)) & ((v9983 == 1) ? 0x1 : 0x0))
  t675 = zext<?>(v11805)
  t676 = (extract<31:0>(v11914) * 0xeb94a415)
  t677 = extract<63:56>(v11935)
  t678 = extract<55:48>(v11935)
  t679 = extract<47:40>(v11935)
  t680 = extract<39:32>(v11935)
  t681 = extract<31:24>(v11916)
  t682 = extract<23:16>(v11916)
  t683 = extract<15:8>(v11916)
  t684 = extract<63:56>(v12247)
  t685 = extract<55:48>(v12247)
  t686 = extract<47:40>(v12247)
  t687 = extract<39:32>(v12247)
  t688 = extract<31:24>(v12247)
  t689 = extract<23:16>(v12247)
  t690 = extract<15:8>(v12247)
  t691 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v12256, v12257, v12258, v12259, v12260, v12261, v12262, v12263)
  t692 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v7214, v7215, v7216, v7217, v7218, v7219, v7220, v7221)
  t693 = concat(v11979, v11980, v11981, v11982, v11983, v11984, v11985, v11986, v11944, v11945, v11946, v11947, v11948, v11949, v11950, v11951)
  t694 = concat(v7179, v7180, v7181, v7182, v7183, v7184, v7185, v7186, v11893, v11894, v11895, v11896, v11897, v11898, v11899, v11900)
  t695 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7127, v7128, v7129, v7130, v7131, v7132, v7133, v7134)
  t696 = concat(v11509, v11510, v11511, v11512, v11513, v11514, v11515, v11516, v11498, v11499, v11500, v11501, v11502, v11503, v11504, v11505)
  t697 = extract<63:56>(v12674)
  t698 = extract<55:48>(v12674)
  t699 = extract<47:40>(v12674)
  t700 = extract<39:32>(v12674)
  t701 = extract<31:24>(v12674)
  t702 = extract<23:16>(v12674)
  t703 = extract<15:8>(v12674)
  t704 = extract<63:56>(v13799)
  t705 = extract<55:48>(v13799)
  t706 = extract<47:40>(v13799)
  t707 = extract<39:32>(v13799)
  t708 = extract<31:24>(v13799)
  t709 = extract<23:16>(v13799)
  t710 = extract<15:8>(v13799)
  t711 = (extract<31:0>(v13896) + zext<?>(v13905))
  t712 = extract<63:56>(v13992)
  t713 = extract<55:48>(v13992)
  t714 = extract<47:40>(v13992)
  t715 = extract<39:32>(v13992)
  t716 = extract<31:24>(v13992)
  t717 = extract<23:16>(v13992)
  t718 = extract<15:8>(v13992)
  t719 = extract<63:56>(v14823)
  t720 = extract<55:48>(v14823)
  t721 = extract<47:40>(v14823)
  t722 = extract<39:32>(v14823)
  t723 = extract<31:24>(v14823)
  t724 = extract<23:16>(v14823)
  t725 = extract<15:8>(v14823)
  t726 = extract<63:56>(v14856)
  t727 = extract<55:48>(v14856)
  t728 = extract<47:40>(v14856)
  t729 = extract<39:32>(v14856)
  t730 = extract<31:24>(v14856)
  t731 = extract<23:16>(v14856)
  t732 = extract<15:8>(v14856)
  t733 = extract<63:56>(v14889)
  t734 = extract<55:48>(v14889)
  t735 = extract<47:40>(v14889)
  t736 = extract<39:32>(v14889)
  t737 = extract<31:24>(v14889)
  t738 = extract<23:16>(v14889)
  t739 = extract<15:8>(v14889)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429597a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b1a546: mov rbp, rsp
    rbp = v2770;

    // 0x141b1a550: mov rdi, r12
    rdi = v2673;

    // 0x141b1a553: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b1a55e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b1a56a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b1a57f: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141b1a58b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141b1a5e4: mov rax, qword ptr [rdi + 0x50]
    rax = v2054;

    // 0x141b1a5f7: mov r8, qword ptr [rdi + 0x88]
    r8 = v2058;

    // 0x141b1a605: mov rdx, qword ptr [rdi + 0xc0]
    rdx = v2390;

    // 0x141b1a613: mov rdx, qword ptr [rdi + 0xe8]
    rdx = v2051;

    // 0x141b1a61e: mov rdx, qword ptr [rdi + 0xf0]
    rdx = v2406;

    // 0x141b1a629: mov r15, qword ptr [rdi + 0xf8]
    r15 = v2053;

    // 0x141b1a637: mov r14, qword ptr [rdi + 0x100]
    r14 = v2055;

    // 0x141b1a642: mov r10, qword ptr [rdi + 0x120]
    r10 = v2057;

    // 0x141b1a650: mov r11, qword ptr [rdi + 0x150]
    r11 = v2403;

    // 0x141b1a65e: mov r9, qword ptr [rdi + 0x158]
    r9 = v2059;

    // 0x141b1a669: mov rdx, qword ptr [rdi + 0x170]
    rdx = v2049;

    // 0x141b1a6e6: mov rax, qword ptr [rbp - 0x40]
    rax = v2833;

    // 0x141b1a7a3: mov r15, rcx
    r15 = v2892;

    // 0x141b1a7eb: mov r11, qword ptr [rbp - 0x88]
    r11 = v2974;

    // 0x141b1a7f2: mov rsi, r11
    rsi = v3505;

    // 0x141b1a815: mov r8, qword ptr [rbp - 0x18]
    r8 = v2846;

    // 0x141b1a884: mov rcx, r12
    rcx = v2894;

    // 0x141b1a8a4: mov r10, r11
    r10 = v3505;

    // 0x141b1a8ad: imul rdi, r14
    rdi = v3681;

    // 0x141b1a8c8: add rdi, rcx
    rdi = v3738;

    // 0x141b1a8cb: mov rcx, qword ptr [rdx + r12]
    rcx = v3554;

    // 0x141b1a8e0: mov r8, qword ptr [rcx + rdi]
    r8 = v3554;

    // 0x141b1a8e4: mov rdx, r12
    rdx = v2894;

    // 0x141b1a8e7: mov rsi, r12
    rsi = v2894;

    // 0x141b1a8ed: imul rdx, r14
    rdx = v3779;

    // 0x141b1a93e: add rsi, rdx
    rsi = v3777;

    // 0x141b1a948: sub rcx, rdx
    rcx = v3868;

    // 0x141b1a967: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3000;

    // 0x141b1a96b: mov rax, rdi
    rax = v3943;

    // 0x141b1a97f: mov rcx, rax
    rcx = v3956;

    // 0x141b1a982: mov rsi, rdx
    rsi = v3957;

    // 0x141b1a99f: add rax, rcx
    rax = v3961;

    // 0x141b1a9b1: add r10, r10
    r10 = v3999;

    // 0x141b1a9be: lea rcx, [rax + rsi]
    rcx = v4014;

    // 0x141b1a9c2: mov rdi, rcx
    rdi = v4016;

    // 0x141b1a9c5: sub rcx, r10
    rcx = v4016;

    // 0x141b1a9cb: mov r10, rax
    r10 = v3981;

    // 0x141b1aa16: mov r12, rbx
    r12 = v2859;

    // 0x141b1aa1f: mov rbx, rdx
    rbx = v4135;

    // 0x141b1aa33: mov rdi, r8
    rdi = v3773;

    // 0x141b1aa3d: mov rcx, rdi
    rcx = v4193;

    // 0x141b1aa44: mov rdx, rdi
    rdx = v4193;

    // 0x141b1aa6c: mov rsi, r8
    rsi = v3773;

    // 0x141b1aa6f: mov r13, r8
    r13 = v3773;

    // 0x141b1aa79: mov rcx, rsi
    rcx = v4256;

    // 0x141b1aa80: mov r8, rsi
    r8 = v4256;

    // 0x141b1aa94: mov r10, r13
    r10 = v4247;

    // 0x141b1aa9e: mov rcx, r10
    rcx = v4296;

    // 0x141b1aaa5: mov r11, r10
    r11 = v4296;

    // 0x141b1aadb: mov rsi, r13
    rsi = v4247;

    // 0x141b1aae5: mov rcx, rsi
    rcx = v4385;

    // 0x141b1aaec: mov r10, rsi
    r10 = v4385;

    // 0x141b1ab11: add r9, rbx
    r9 = v4169;

    // 0x141b1ab45: mov r10, r13
    r10 = v4247;

    // 0x141b1ab4f: mov rcx, r10
    rcx = v4519;

    // 0x141b1ab56: mov r11, r10
    r11 = v4519;

    // 0x141b1ab7c: mov r8, rdx
    r8 = v4583;

    // 0x141b1ab89: mov r15, qword ptr [rbp - 0x20]
    r15 = v3000;

    // 0x141b1ab8d: mov r10, r15
    r10 = v4589;

    // 0x141b1ab90: xor r10, rdx
    r10 = v4587;

    // 0x141b1ab97: mov rcx, r10
    rcx = v4600;

    // 0x141b1ab9e: mov rdi, r10
    rdi = v4600;

    // 0x141b1abc0: mov r10, r15
    r10 = v4589;

    // 0x141b1abc3: xor r10, rsi
    r10 = v4658;

    // 0x141b1abca: mov rcx, r10
    rcx = v4669;

    // 0x141b1abd1: mov rdx, r10
    rdx = v4669;

    // 0x141b1abf2: mov r9, rcx
    r9 = v4718;

    // 0x141b1ac06: mov rdi, r15
    rdi = v4589;

    // 0x141b1ac09: xor rdi, rsi
    rdi = v4738;

    // 0x141b1ac10: mov rcx, rdi
    rcx = v4749;

    // 0x141b1ac17: mov r10, rdi
    r10 = v4749;

    // 0x141b1ac57: sub rsi, rax
    rsi = v4840;

    // 0x141b1ac61: imul rsi, rcx
    rsi = v4850;

    // 0x141b1ac65: mov rcx, r9
    rcx = v4725;

    // 0x141b1ac79: mov r9, r15
    r9 = v4589;

    // 0x141b1ac7c: mov r11, r15
    r11 = v4589;

    // 0x141b1ac7f: xor r11, r10
    r11 = v4873;

    // 0x141b1ac86: mov rcx, r11
    rcx = v4886;

    // 0x141b1ac8d: mov r15, r11
    r15 = v4886;

    // 0x141b1acc7: mov r8, rdi
    r8 = v4966;

    // 0x141b1acd8: mov r10, r9
    r10 = v4875;

    // 0x141b1acdb: xor r10, rdi
    r10 = v4986;

    // 0x141b1ace2: mov rcx, r10
    rcx = v4997;

    // 0x141b1ace9: mov r9, r10
    r9 = v4997;

    // 0x141b1ad04: add rsi, rax
    rsi = v4858;

    // 0x141b1ad07: mov rax, r9
    rax = v5037;

    // 0x141b1ad24: mov r10, qword ptr [rbp - 0x60]
    r10 = v3065;

    // 0x141b1ad28: mov rdi, r10
    rdi = v5085;

    // 0x141b1ad2b: xor rdi, rax
    rdi = t1;

    // 0x141b1ad2e: imul rdi, rax
    rdi = t2;

    // 0x141b1ad32: mov rcx, rdi
    rcx = v5096;

    // 0x141b1ad35: shr rcx, 0x3c
    rcx = t3;

    // 0x141b1ad39: mov rdx, rdi
    rdx = v5096;

    // 0x141b1ad3c: shr rdx, 0x20
    rdx = t4;

    // 0x141b1ad40: shr rdx, cl
    rdx = t5;

    // 0x141b1ad47: add r14, rsi
    r14 = v5055;

    // 0x141b1ad4a: xor rdx, rdi
    rdx = t6;

    // 0x141b1ad4d: imul rdx, rax
    rdx = t7;

    // 0x141b1ad5b: mov rdi, r10
    rdi = v5085;

    // 0x141b1ad5e: xor rdi, rsi
    rdi = t8;

    // 0x141b1ad61: imul rdi, rsi
    rdi = t9;

    // 0x141b1ad65: mov rcx, rdi
    rcx = v5159;

    // 0x141b1ad68: shr rcx, 0x3c
    rcx = t10;

    // 0x141b1ad6c: mov rax, rdi
    rax = v5159;

    // 0x141b1ad6f: shr rax, 0x20
    rax = t11;

    // 0x141b1ad73: shr rax, cl
    rax = t12;

    // 0x141b1ad76: xor rax, rdi
    rax = t13;

    // 0x141b1ad79: imul rax, rsi
    rax = t14;

    // 0x141b1ad7d: xor rdx, rax
    rdx = t15;

    // 0x141b1ad8a: mov rdi, r10
    rdi = v5085;

    // 0x141b1ad8d: mov r8, r10
    r8 = v5085;

    // 0x141b1ad90: xor rdi, rsi
    rdi = t16;

    // 0x141b1ad93: imul rdi, rsi
    rdi = t17;

    // 0x141b1ad97: mov rcx, rdi
    rcx = v5219;

    // 0x141b1ad9a: shr rcx, 0x3c
    rcx = t18;

    // 0x141b1ad9e: mov r10, rdi
    r10 = v5219;

    // 0x141b1ada1: shr r10, 0x20
    r10 = t19;

    // 0x141b1ada5: shr r10, cl
    r10 = t20;

    // 0x141b1adb2: xor rcx, rdx
    rcx = t21;

    // 0x141b1adb5: xor r10, rdi
    r10 = t22;

    // 0x141b1adb8: imul r10, rsi
    r10 = t23;

    // 0x141b1adbc: xor r10, rax
    r10 = t24;

    // 0x141b1adc9: xor rdx, r10
    rdx = t25;

    // 0x141b1adcc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3819;

    // 0x141b1add5: mov r9, r12
    r9 = v4151;

    // 0x141b1adf1: or rdx, rcx
    rdx = t26;

    // 0x141b1adf4: sete dl
    rdx = t27;

    // 0x141b1adf7: and dl, dil
    rdx = t28;

    // 0x141b1ae04: mov rdi, r8
    rdi = v5210;

    // 0x141b1ae07: xor rdi, rsi
    rdi = t29;

    // 0x141b1ae0a: imul rdi, rsi
    rdi = t30;

    // 0x141b1ae0e: mov rcx, rdi
    rcx = v5351;

    // 0x141b1ae11: shr rcx, 0x3c
    rcx = t31;

    // 0x141b1ae15: mov r11, rdi
    r11 = v5351;

    // 0x141b1ae18: shr r11, 0x20
    r11 = t32;

    // 0x141b1ae1c: shr r11, cl
    r11 = t33;

    // 0x141b1ae1f: xor r11, rdi
    r11 = t34;

    // 0x141b1ae22: imul r11, rsi
    r11 = t35;

    // 0x141b1ae26: xor r11, rax
    r11 = t36;

    // 0x141b1ae3b: sete sil
    rsi = t37;

    // 0x141b1ae44: mov rdi, rsi
    rdi = v5414;

    // 0x141b1ae51: mov rsi, r8
    rsi = v5210;

    // 0x141b1ae54: xor rsi, rdx
    rsi = t38;

    // 0x141b1ae57: imul rsi, rdx
    rsi = t39;

    // 0x141b1ae5b: mov rcx, rsi
    rcx = v5434;

    // 0x141b1ae5e: shr rcx, 0x3c
    rcx = t40;

    // 0x141b1ae62: mov r8, rsi
    r8 = v5434;

    // 0x141b1ae65: shr r8, 0x20
    r8 = t41;

    // 0x141b1ae69: shr r8, cl
    r8 = t42;

    // 0x141b1ae6c: xor r8, rsi
    r8 = t43;

    // 0x141b1ae6f: imul r8, rdx
    r8 = t44;

    // 0x141b1ae73: xor r8, rax
    r8 = t45;

    // 0x141b1ae7d: mov rcx, r8
    rcx = v5474;

    // 0x141b1ae80: sub rcx, r14
    rcx = t46;

    // 0x141b1ae83: sub rcx, r10
    rcx = v5494;

    // 0x141b1ae90: add rax, rcx
    rax = t47;

    // 0x141b1ae9d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2987;

    // 0x141b1aea1: mov rbx, rdx
    rbx = v5522;

    // 0x141b1aea4: xor rbx, rsi
    rbx = t48;

    // 0x141b1aea7: imul rbx, rsi
    rbx = t49;

    // 0x141b1aeab: mov rcx, rbx
    rcx = v5533;

    // 0x141b1aeae: shr rcx, 0x3c
    rcx = t50;

    // 0x141b1aeb2: mov r11, rbx
    r11 = v5533;

    // 0x141b1aeb5: shr r11, 0x20
    r11 = t51;

    // 0x141b1aeb9: shr r11, cl
    r11 = t52;

    // 0x141b1aec6: mov r13, rdx
    r13 = v5522;

    // 0x141b1aec9: mov r8, rdx
    r8 = v5522;

    // 0x141b1aecc: xor r13, r15
    r13 = t53;

    // 0x141b1aecf: imul r13, r15
    r13 = t54;

    // 0x141b1aed3: mov rcx, r13
    rcx = v5575;

    // 0x141b1aed6: shr rcx, 0x3c
    rcx = t55;

    // 0x141b1aeda: mov rdx, r13
    rdx = v5575;

    // 0x141b1aedd: shr rdx, 0x20
    rdx = t56;

    // 0x141b1aee1: shr rdx, cl
    rdx = t57;

    // 0x141b1aee4: xor r11, rbx
    r11 = t58;

    // 0x141b1aee7: imul r11, rsi
    r11 = t59;

    // 0x141b1aeeb: xor rdx, r13
    rdx = t60;

    // 0x141b1aeee: imul rdx, r15
    rdx = t61;

    // 0x141b1aef2: xor r11, rdx
    r11 = t62;

    // 0x141b1aeff: xor rsi, r11
    rsi = t63;

    // 0x141b1af0c: mov rbx, r8
    rbx = v5566;

    // 0x141b1af0f: xor rbx, r11
    rbx = t64;

    // 0x141b1af12: imul rbx, r11
    rbx = t65;

    // 0x141b1af16: mov rcx, rbx
    rcx = v5653;

    // 0x141b1af19: shr rcx, 0x3c
    rcx = t66;

    // 0x141b1af1d: mov r15, rbx
    r15 = v5653;

    // 0x141b1af20: shr r15, 0x20
    r15 = t67;

    // 0x141b1af24: shr r15, cl
    r15 = t68;

    // 0x141b1af27: xor r15, rbx
    r15 = t69;

    // 0x141b1af2a: imul r15, r11
    r15 = t70;

    // 0x141b1af2e: xor r15, rdx
    r15 = t71;

    // 0x141b1af3b: xor r11, r15
    r11 = t72;

    // 0x141b1af48: mov r15, r8
    r15 = v5566;

    // 0x141b1af4b: mov r12, r8
    r12 = v5566;

    // 0x141b1af4e: xor r15, rbx
    r15 = t73;

    // 0x141b1af51: imul r15, rbx
    r15 = t74;

    // 0x141b1af55: mov rcx, r15
    rcx = v5722;

    // 0x141b1af58: shr rcx, 0x3c
    rcx = t75;

    // 0x141b1af5c: mov r13, r15
    r13 = v5722;

    // 0x141b1af5f: shr r13, 0x20
    r13 = t76;

    // 0x141b1af63: shr r13, cl
    r13 = t77;

    // 0x141b1af66: or r11, rsi
    r11 = t78;

    // 0x141b1af69: xor r13, r15
    r13 = t79;

    // 0x141b1af6c: imul r13, rbx
    r13 = t80;

    // 0x141b1af70: xor r13, rdx
    r13 = t81;

    // 0x141b1af7d: xor rcx, r13
    rcx = t82;

    // 0x141b1af80: mov r13, rdi
    r13 = v5421;

    // 0x141b1af8e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3429;

    // 0x141b1af9b: add r15, r14
    r15 = v5129;

    // 0x141b1afb7: or rcx, r11
    rcx = t83;

    // 0x141b1afbf: sete cl
    rcx = t84;

    // 0x141b1afc4: mov rdi, rcx
    rdi = v5861;

    // 0x141b1afd1: mov rbx, r12
    rbx = v5713;

    // 0x141b1afd4: xor rbx, r11
    rbx = t85;

    // 0x141b1afd7: imul rbx, r11
    rbx = t86;

    // 0x141b1afdb: mov rcx, rbx
    rcx = v5881;

    // 0x141b1afde: shr rcx, 0x3c
    rcx = t87;

    // 0x141b1afe2: mov r8, rbx
    r8 = v5881;

    // 0x141b1afe5: shr r8, 0x20
    r8 = t88;

    // 0x141b1afe9: shr r8, cl
    r8 = t89;

    // 0x141b1afec: xor r8, rbx
    r8 = t90;

    // 0x141b1afef: imul r8, r11
    r8 = t91;

    // 0x141b1aff3: xor r8, rdx
    r8 = t92;

    // 0x141b1affd: mov rcx, r8
    rcx = v5921;

    // 0x141b1b000: sub rcx, r14
    rcx = t93;

    // 0x141b1b003: sub rcx, r10
    rcx = v5941;

    // 0x141b1b006: sub rcx, rax
    rcx = v5949;

    // 0x141b1b009: sub rcx, rsi
    rcx = v5957;

    // 0x141b1b016: add rax, rcx
    rax = t94;

    // 0x141b1b020: add r15, rsi
    r15 = v5983;

    // 0x141b1b027: mov r10, rdi
    r10 = v5868;

    // 0x141b1b02a: add r15, rax
    r15 = v5991;

    // 0x141b1b034: mov r15, qword ptr [rbp - 0x78]
    r15 = v4966;

    // 0x141b1b038: or r15, qword ptr [rbp - 0x80]
    r15 = v4822;

    // 0x141b1b03c: mov rcx, r15
    rcx = v6026;

    // 0x141b1b03f: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2807;

    // 0x141b1b046: imul rcx, rdi
    rcx = v6035;

    // 0x141b1b054: imul rax, rcx
    rax = t95;

    // 0x141b1b062: imul r8, rcx
    r8 = t96;

    // 0x141b1b066: add rax, rdi
    rax = t97;

    // 0x141b1b069: mov r12, r13
    r12 = v5785;

    // 0x141b1b06c: or r12, qword ptr [rbp - 0x70]
    r12 = v5307;

    // 0x141b1b073: mov rbx, r9
    rbx = v5295;

    // 0x141b1b07c: mov r11, qword ptr [rbp - 0x100]
    r11 = v3758;

    // 0x141b1b083: mov rdx, r11
    rdx = v6089;

    // 0x141b1b089: mov rcx, r8
    rcx = v6049;

    // 0x141b1b08c: sub rcx, rdi
    rcx = t98;

    // 0x141b1b08f: add rdx, rcx
    rdx = t99;

    // 0x141b1b092: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3026;

    // 0x141b1b096: add rcx, rsi
    rcx = t100;

    // 0x141b1b09d: add rax, rcx
    rax = v6053;

    // 0x141b1b0a0: sub rdx, rcx
    rdx = v6110;

    // 0x141b1b0a3: mov rsi, r8
    rsi = v6049;

    // 0x141b1b0a6: sub rsi, rcx
    rsi = v6148;

    // 0x141b1b0ae: add rax, rdx
    rax = v6132;

    // 0x141b1b0b1: sub rsi, rdx
    rsi = v6150;

    // 0x141b1b0b8: mov r9, r10
    r9 = v6003;

    // 0x141b1b0bf: add rsi, rax
    rsi = v6162;

    // 0x141b1b0d3: and rcx, rdi
    rcx = t101;

    // 0x141b1b0d6: add rcx, rcx
    rcx = t102;

    // 0x141b1b0e3: add rax, rdi
    rax = t103;

    // 0x141b1b0e6: mov rdx, rax
    rdx = v6233;

    // 0x141b1b0e9: sub rax, rcx
    rax = t104;

    // 0x141b1b0f6: and rdx, r8
    rdx = t105;

    // 0x141b1b0f9: mov rcx, rdi
    rcx = v6035;

    // 0x141b1b0fc: mov r13, rdi
    r13 = v6035;

    // 0x141b1b0ff: shr r13, 0x28
    r13 = t106;

    // 0x141b1b103: mov rsi, rdi
    rsi = v6035;

    // 0x141b1b106: shr rsi, 0x27
    rsi = t107;

    // 0x141b1b10a: and esi, 0xfb832f
    rsi = t108;

    // 0x141b1b11d: adc r13d, 0
    r13 = t109;

    // 0x141b1b121: and rax, r8
    rax = t110;

    // 0x141b1b127: sbb r13d, esi
    r13 = t111;

    // 0x141b1b12a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3787;

    // 0x141b1b12e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4247;

    // 0x141b1b13c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3880;

    // 0x141b1b143: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3917;

    // 0x141b1b14a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4445;

    // 0x141b1b155: add r13d, 0x7dc197
    r13 = t112;

    // 0x141b1b15c: shl r13, 0x28
    r13 = t113;

    // 0x141b1b160: or r13, rax
    r13 = t114;

    // 0x141b1b163: mov rdx, rbx
    rdx = v6072;

    // 0x141b1b16c: mov al, byte ptr [rbp - 0x50]
    rax = t115;

    // 0x141b1b16f: or al, bl
    rax = t116;

    // 0x141b1b179: or r14, r9
    r14 = v6412;

    // 0x141b1b17c: mov rax, qword ptr [rbp - 0x40]
    rax = v2833;

    // 0x141b1b180: sub rax, rcx
    rax = t117;

    // 0x141b1b183: imul rax, r14
    rax = v6428;

    // 0x141b1b187: add rax, rcx
    rax = t118;

    // 0x141b1b19b: mov r9, rdx
    r9 = v6388;

    // 0x141b1b19e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2961;

    // 0x141b1b1a5: sub rcx, rax
    rcx = t119;

    // 0x141b1b1b2: add rdx, rcx
    rdx = t120;

    // 0x141b1b1c2: imul rdx, r14
    rdx = v6482;

    // 0x141b1b1c6: add rcx, rdx
    rcx = t121;

    // 0x141b1b1cd: mov rax, qword ptr [rbp - 0x58]
    rax = v2942;

    // 0x141b1b1d1: mov rbx, qword ptr [rbp - 0x138]
    rbx = v2820;

    // 0x141b1b1d8: sub rax, rbx
    rax = t122;

    // 0x141b1b1db: imul rax, r14
    rax = v6527;

    // 0x141b1b1df: add rax, rbx
    rax = t123;

    // 0x141b1b1e6: sub rbx, r13
    rbx = t124;

    // 0x141b1b1e9: imul rbx, r14
    rbx = v6558;

    // 0x141b1b1ed: add rbx, r13
    rbx = t125;

    // 0x141b1b1f0: mov rdx, r11
    rdx = v6089;

    // 0x141b1b213: mov rdx, r11
    rdx = v6089;

    // 0x141b1b228: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2987;

    // 0x141b1b22c: sub rcx, rax
    rcx = t126;

    // 0x141b1b22f: imul rcx, r14
    rcx = v6681;

    // 0x141b1b233: add rcx, rax
    rcx = t127;

    // 0x141b1b244: mov r8, qword ptr [rbp - 0x98]
    r8 = v6335;

    // 0x141b1b25d: mov r10, qword ptr [rbp - 0x20]
    r10 = v3000;

    // 0x141b1b261: add r10, rdx
    r10 = v6722;

    // 0x141b1b264: mov r11, r15
    r11 = v6026;

    // 0x141b1b267: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4629;

    // 0x141b1b26b: or r11, rdi
    r11 = v6736;

    // 0x141b1b26e: mov rsi, r11
    rsi = v6740;

    // 0x141b1b271: imul rsi, r10
    rsi = v6728;

    // 0x141b1b275: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3554;

    // 0x141b1b282: add rdx, qword ptr [rbp - 0xf0]
    rdx = v4135;

    // 0x141b1b290: add rsi, rdx
    rsi = v6749;

    // 0x141b1b293: sub rcx, rdx
    rcx = v6783;

    // 0x141b1b299: mov rdx, r10
    rdx = v6728;

    // 0x141b1b2a4: add rax, rcx
    rax = v6825;

    // 0x141b1b2a7: sub rdx, rcx
    rdx = v6817;

    // 0x141b1b2aa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6003;

    // 0x141b1b2b2: add rdx, rax
    rdx = v6829;

    // 0x141b1b2c6: mov rax, qword ptr [rbp - 0x140]
    rax = v3013;

    // 0x141b1b2cd: sub rax, rdx
    rax = t128;

    // 0x141b1b2da: add rsi, rax
    rsi = t129;

    // 0x141b1b2ea: imul rsi, r14
    rsi = v6891;

    // 0x141b1b2ee: add r8, rsi
    r8 = t130;

    // 0x141b1b2fe: mov r10, qword ptr [rbp - 0x30]
    r10 = v3026;

    // 0x141b1b302: mov rax, qword ptr [rbp - 0x18]
    rax = v4247;

    // 0x141b1b306: sub r10, rax
    r10 = t131;

    // 0x141b1b309: or r15, r12
    r15 = v6026;

    // 0x141b1b30c: or r15, rdi
    r15 = v6942;

    // 0x141b1b30f: imul r15, r10
    r15 = v6934;

    // 0x141b1b316: sub rdx, r15
    rdx = t132;

    // 0x141b1b323: add rsi, rdx
    rsi = t133;

    // 0x141b1b326: sub r10, r15
    r10 = t134;

    // 0x141b1b329: lea rdx, [r15 + rax]
    rdx = t135;

    // 0x141b1b32d: mov r15, qword ptr [rbp - 0x10]
    r15 = v5833;

    // 0x141b1b335: add rdx, rsi
    rdx = v6994;

    // 0x141b1b338: sub r10, rsi
    r10 = v6986;

    // 0x141b1b33f: add r10, rdx
    r10 = v7002;

    // 0x141b1b342: mov rsi, r10
    rsi = v7022;

    // 0x141b1b345: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4942;

    // 0x141b1b353: mov r10, qword ptr [rbp - 0x158]
    r10 = v3078;

    // 0x141b1b35a: mov r9, qword ptr [rbp - 0x148]
    r9 = v3039;

    // 0x141b1b361: sub r9, r10
    r9 = t136;

    // 0x141b1b364: imul r9, r14
    r9 = v7045;

    // 0x141b1b368: add r9, r10
    r9 = t137;

    // 0x141b1b36b: mov dl, byte ptr [rbp - 1]
    rdx = t138;

    // 0x141b1b384: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6005;

    // 0x141b1b397: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2792;

    // 0x141b1b3a1: mov rax, qword ptr [rbp - 0xa0]
    rax = v6195;

    // 0x141b1b3b0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6440;

    // 0x141b1b3b8: mov rax, qword ptr [rbp - 0x58]
    rax = v6539;

    // 0x141b1b3c0: mov rax, qword ptr [rbp - 0x50]
    rax = v6504;

    // 0x141b1b3cb: mov rax, qword ptr [rbp - 0x38]
    rax = v6693;

    // 0x141b1b3d6: mov rax, qword ptr [rbp - 0x20]
    rax = v6851;

    // 0x141b1b3f6: mov rbx, rdi
    rbx = v7100;

    // 0x141b1b400: mov rsi, r15
    rsi = v6996;

    // 0x141b1b403: mov r8, qword ptr [rbp - 0x28]
    r8 = v6003;

    // 0x141b1b407: or rsi, r8
    rsi = v7255;

    // 0x141b1b40a: or rsi, r12
    rsi = v6063;

    // 0x141b1b410: or rsi, rax
    rsi = v7271;

    // 0x141b1b42b: add rsi, rdi
    rsi = v7286;

    // 0x141b1b42e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t139;

    // 0x141b1b43d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3065;

    // 0x141b1b441: sub rsi, r13
    rsi = t140;

    // 0x141b1b444: imul rsi, r14
    rsi = v7313;

    // 0x141b1b448: add rsi, r13
    rsi = t141;

    // 0x141b1b452: or r12, rax
    r12 = v7271;

    // 0x141b1b463: imul rdi, r10
    rdi = t142;

    // 0x141b1b475: mov rax, r12
    rax = v7359;

    // 0x141b1b47c: add rax, rdi
    rax = v7355;

    // 0x141b1b483: imul rdi, r10
    rdi = t143;

    // 0x141b1b487: add rdi, qword ptr [rbp - 0x18]
    rdi = t144;

    // 0x141b1b48f: imul r10, r9
    r10 = t145;

    // 0x141b1b493: add rdi, r12
    rdi = v7385;

    // 0x141b1b496: add r10, r12
    r10 = v7397;

    // 0x141b1b49d: add rax, rdi
    rax = v7371;

    // 0x141b1b4a0: sub r10, rdi
    r10 = v7409;

    // 0x141b1b4a7: add r10, rax
    r10 = v7421;

    // 0x141b1b4d1: sub rax, rsi
    rax = v7474;

    // 0x141b1b4d4: imul rax, qword ptr [rbp - 0x80]
    rax = v7476;

    // 0x141b1b4d9: add rax, rsi
    rax = v7484;

    // 0x141b1b4dc: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5037;

    // 0x141b1b4f8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5474;

    // 0x141b1b4ff: sub rcx, rax
    rcx = t146;

    // 0x141b1b502: sub rcx, rsi
    rcx = v7522;

    // 0x141b1b50f: add rdi, rcx
    rdi = t147;

    // 0x141b1b512: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5421;

    // 0x141b1b51d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5921;

    // 0x141b1b524: sub rcx, rax
    rcx = t148;

    // 0x141b1b527: sub rcx, rsi
    rcx = v7556;

    // 0x141b1b52a: sub rcx, rdi
    rcx = v7564;

    // 0x141b1b537: add r9, rcx
    r9 = t149;

    // 0x141b1b541: add rax, rsi
    rax = v7590;

    // 0x141b1b544: add rax, rdi
    rax = v7598;

    // 0x141b1b554: mov r10, r8
    r10 = v7255;

    // 0x141b1b55b: add rsi, r9
    rsi = v7616;

    // 0x141b1b56f: imul rax, r11
    rax = v7649;

    // 0x141b1b57d: imul r11, rcx
    r11 = v7655;

    // 0x141b1b593: sub r11, rsi
    r11 = v7657;

    // 0x141b1b5a8: sub r11, rdi
    r11 = v7675;

    // 0x141b1b5bc: sub r11, r8
    r11 = v7691;

    // 0x141b1b5cd: add rax, rsi
    rax = v7733;

    // 0x141b1b5d0: add rax, rdi
    rax = v7741;

    // 0x141b1b5d3: add rax, r8
    rax = v7749;

    // 0x141b1b5d6: add rax, r11
    rax = v7757;

    // 0x141b1b5ea: mov r12, rbx
    r12 = v7235;

    // 0x141b1b5f4: pop rbp
    rbp = v2057;

    // 0x141771f36: mov rbp, rsp
    rbp = v7806;

    // 0x141771f40: mov rax, qword ptr [r12]
    rax = v7087;

    // 0x141771f4b: mov rax, qword ptr [r12 + 8]
    rax = v7113;

    // 0x141771f54: mov rax, qword ptr [r12 + 0x48]
    rax = v7137;

    // 0x141771f60: mov rax, qword ptr [r12 + 0x50]
    rax = v7150;

    // 0x141771f6c: mov rax, qword ptr [r12 + 0x88]
    rax = v7163;

    // 0x141771f78: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141771f80: mov r9, qword ptr [r12 + 0x198]
    r9 = v7630;

    // 0x141771fb2: mov rcx, r10
    rcx = v7927;

    // 0x141771fc9: mov r8, rdi
    r8 = v7923;

    // 0x141771fcf: add rax, rdx
    rax = v7961;

    // 0x141771ff3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141772020: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7189;

    // 0x14177202f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v6913;

    // 0x14177203e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7057;

    // 0x14177204d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v7296;

    // 0x14177205c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v7325;

    // 0x14177206b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7441;

    // 0x141772095: mov rcx, r10
    rcx = v7927;

    // 0x1417720af: add rax, rdx
    rax = v8170;

    // 0x1417720ce: mov rcx, r10
    rcx = v7927;

    // 0x1417720e8: add rax, rdx
    rax = v8223;

    // 0x14177210d: mov rcx, r10
    rcx = v7927;

    // 0x141772127: add rax, rdx
    rax = v8287;

    // 0x14177214c: mov rcx, r10
    rcx = v7927;

    // 0x141772166: add rax, rdx
    rax = v8351;

    // 0x14177218b: mov rcx, r10
    rcx = v7927;

    // 0x1417721a5: add rax, rdx
    rax = v8415;

    // 0x1417721ca: mov rcx, r10
    rcx = v7927;

    // 0x1417721e4: add rax, rdx
    rax = v8479;

    // 0x141772209: mov rcx, r10
    rcx = v7927;

    // 0x141772223: add rax, rdx
    rax = v8543;

    // 0x141772248: mov rax, r10
    rax = v7927;

    // 0x14177225b: mov rdi, rdx
    rdi = v8595;

    // 0x141772262: mov rsi, r8
    rsi = v7959;

    // 0x14177228f: mov r11, rax
    r11 = v8653;

    // 0x1417722a3: mov rax, r9
    rax = v7895;

    // 0x1417722a9: sub r8, rdi
    r8 = v8679;

    // 0x1417722d5: sub rdx, rdi
    rdx = v8595;

    // 0x1417722db: add rcx, rdi
    rcx = v8747;

    // 0x1417722de: sub rdx, r9
    rdx = v8739;

    // 0x1417722e1: add rcx, r9
    rcx = v8755;

    // 0x1417722e8: add rcx, rdx
    rcx = v8771;

    // 0x14177230e: mov rcx, r10
    rcx = v7927;

    // 0x141772338: mov rcx, r8
    rcx = v8857;

    // 0x141772355: mov rdx, r12
    rdx = v8793;

    // 0x141772358: xor rdx, r14
    rdx = v8885;

    // 0x14177235f: mov rcx, rdx
    rcx = v8896;

    // 0x141772366: mov rbx, rdx
    rbx = v8896;

    // 0x14177237d: mov rdx, r12
    rdx = v8793;

    // 0x141772380: xor rdx, rax
    rdx = v8932;

    // 0x141772387: mov rcx, rdx
    rcx = v8943;

    // 0x14177238e: mov r13, rdx
    r13 = v8943;

    // 0x1417723b0: mov rdx, r12
    rdx = v8793;

    // 0x1417723b3: xor rdx, rax
    rdx = v8994;

    // 0x1417723ba: mov rcx, rdx
    rcx = v9005;

    // 0x1417723c1: mov r14, rdx
    r14 = v9005;

    // 0x1417723ef: mov rbx, rdi
    rbx = v8838;

    // 0x1417723f8: or rax, rcx
    rax = v9036;

    // 0x14177240c: mov rdx, r12
    rdx = v8793;

    // 0x14177240f: xor rdx, rax
    rdx = v9099;

    // 0x141772416: mov rcx, rdx
    rcx = v9110;

    // 0x14177241d: mov r14, rdx
    r14 = v9110;

    // 0x141772446: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8808;

    // 0x14177244d: sub r9, rbx
    r9 = v9185;

    // 0x14177245f: imul r11, rsi
    r11 = v8877;

    // 0x141772463: mov r9, rsi
    r9 = v9211;

    // 0x14177246d: sub rdi, rbx
    rdi = v8838;

    // 0x141772473: add rdx, rbx
    rdx = v9251;

    // 0x14177247b: sub rdi, rax
    rdi = v9243;

    // 0x14177247e: add rdx, rax
    rdx = v9259;

    // 0x141772481: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8726;

    // 0x141772489: add rdx, rdi
    rdx = v9279;

    // 0x14177249a: mov r11, qword ptr [rbp - 0x50]
    r11 = v8677;

    // 0x1417724b4: imul r8, r9
    r8 = v9333;

    // 0x1417724c3: imul rax, rcx
    rax = v9362;

    // 0x141772503: mov r8, r12
    r8 = v8793;

    // 0x141772506: xor r8, rax
    r8 = v9449;

    // 0x14177250d: mov rcx, r8
    rcx = v9460;

    // 0x141772514: mov rdi, r8
    rdi = v9460;

    // 0x14177251b: shr rdi, cl
    rdi = v9475;

    // 0x141772528: mov r9, r12
    r9 = v8793;

    // 0x14177252b: xor r9, rdx
    r9 = v9489;

    // 0x141772532: mov rcx, r9
    rcx = v9500;

    // 0x141772539: mov rsi, r9
    rsi = v9500;

    // 0x14177256b: mov rdi, r12
    rdi = v8793;

    // 0x14177256e: xor rdi, rdx
    rdi = v9568;

    // 0x141772575: mov rcx, rdi
    rcx = v9579;

    // 0x14177257c: mov r8, rdi
    r8 = v9579;

    // 0x1417725a7: mov r8, r12
    r8 = v8793;

    // 0x1417725ae: xor r8, rdi
    r8 = v9635;

    // 0x1417725b5: mov rcx, r8
    rcx = v9657;

    // 0x1417725bc: mov r9, r8
    r9 = v9657;

    // 0x1417725c3: shr r9, cl
    r9 = v9672;

    // 0x1417725f0: xor r12, rdx
    r12 = v9729;

    // 0x1417725f7: mov rcx, r12
    rcx = v9738;

    // 0x1417725fe: mov r9, r12
    r9 = v9738;

    // 0x141772630: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7841;

    // 0x141772634: mov rsi, rbx
    rsi = v9806;

    // 0x141772637: xor rsi, rdx
    rsi = t150;

    // 0x14177263a: imul rsi, rdx
    rsi = t151;

    // 0x14177263e: mov rcx, rsi
    rcx = v9817;

    // 0x141772641: shr rcx, 0x3c
    rcx = t152;

    // 0x141772645: mov r8, rsi
    r8 = v9817;

    // 0x141772648: shr r8, 0x20
    r8 = t153;

    // 0x14177264c: shr r8, cl
    r8 = t154;

    // 0x141772656: xor r8, rsi
    r8 = t155;

    // 0x141772659: imul r8, rdx
    r8 = t156;

    // 0x141772667: mov rdx, rbx
    rdx = v9806;

    // 0x14177266a: xor rdx, rax
    rdx = t157;

    // 0x14177266d: imul rdx, rax
    rdx = t158;

    // 0x141772671: mov rcx, rdx
    rcx = v9879;

    // 0x141772674: shr rcx, 0x3c
    rcx = t159;

    // 0x141772678: mov rsi, rdx
    rsi = v9879;

    // 0x14177267b: shr rsi, 0x20
    rsi = t160;

    // 0x14177267f: shr rsi, cl
    rsi = t161;

    // 0x141772682: xor rsi, rdx
    rsi = t162;

    // 0x141772685: imul rsi, rax
    rsi = t163;

    // 0x141772689: mov r12, r11
    r12 = v9314;

    // 0x14177268f: mov r11, qword ptr [rbp - 0x90]
    r11 = v7959;

    // 0x1417726a7: sub rax, r14
    rax = v9943;

    // 0x1417726b5: xor r8, rsi
    r8 = t164;

    // 0x1417726c5: sete r15b
    r15 = t165;

    // 0x1417726d7: mov rdi, rbx
    rdi = v9806;

    // 0x1417726da: xor rdi, rdx
    rdi = t166;

    // 0x1417726dd: imul rdi, rdx
    rdi = t167;

    // 0x1417726e1: mov rcx, rdi
    rcx = v10002;

    // 0x1417726e4: shr rcx, 0x3c
    rcx = t168;

    // 0x1417726e8: mov r8, rdi
    r8 = v10002;

    // 0x1417726eb: shr r8, 0x20
    r8 = t169;

    // 0x1417726ef: shr r8, cl
    r8 = t170;

    // 0x1417726f2: xor r8, rdi
    r8 = t171;

    // 0x1417726f5: imul r8, rdx
    r8 = t172;

    // 0x1417726f9: xor r8, rsi
    r8 = t173;

    // 0x141772709: sete r10b
    r10 = t174;

    // 0x14177271b: mov rdi, rbx
    rdi = v9806;

    // 0x14177271e: xor rdi, rdx
    rdi = t175;

    // 0x141772721: imul rdi, rdx
    rdi = t176;

    // 0x141772725: mov rcx, rdi
    rcx = v10076;

    // 0x141772728: shr rcx, 0x3c
    rcx = t177;

    // 0x14177272c: mov r8, rdi
    r8 = v10076;

    // 0x14177272f: shr r8, 0x20
    r8 = t178;

    // 0x141772733: shr r8, cl
    r8 = t179;

    // 0x141772736: xor r8, rdi
    r8 = t180;

    // 0x141772739: imul r8, rdx
    r8 = t181;

    // 0x14177273d: xor r8, rsi
    r8 = t182;

    // 0x14177274d: sete r9b
    r9 = t183;

    // 0x14177275f: xor rbx, rdx
    rbx = t184;

    // 0x141772762: imul rbx, rdx
    rbx = t185;

    // 0x141772766: mov rcx, rbx
    rcx = v10148;

    // 0x141772769: shr rcx, 0x3c
    rcx = t186;

    // 0x14177276d: mov r8, rbx
    r8 = v10148;

    // 0x141772770: shr r8, 0x20
    r8 = t187;

    // 0x141772774: shr r8, cl
    r8 = t188;

    // 0x141772777: xor r8, rbx
    r8 = t189;

    // 0x14177277a: imul r8, rdx
    r8 = t190;

    // 0x14177277e: xor r8, rsi
    r8 = t191;

    // 0x141772788: add rax, r14
    rax = v9853;

    // 0x14177278b: mov rcx, r8
    rcx = v10188;

    // 0x14177278e: sub rcx, rax
    rcx = v10214;

    // 0x14177279b: add rbx, rcx
    rbx = t192;

    // 0x14177279e: and r10b, r15b
    r10 = t193;

    // 0x1417727a1: and r10b, r9b
    r10 = t194;

    // 0x1417727a4: movzx ecx, r10b
    rcx = t195;

    // 0x1417727ab: mov r10, rcx
    r10 = v10252;

    // 0x1417727bf: mov r8, qword ptr [rbp - 0x98]
    r8 = v8046;

    // 0x1417727c6: mov rdi, r8
    rdi = v10274;

    // 0x1417727c9: xor rdi, rdx
    rdi = v10272;

    // 0x1417727d0: mov rcx, rdi
    rcx = v10285;

    // 0x1417727d7: mov rsi, rdi
    rsi = v10285;

    // 0x1417727e5: add rbx, rax
    rbx = v10206;

    // 0x1417727f9: mov rdi, r8
    rdi = v10274;

    // 0x1417727fc: xor rdi, rdx
    rdi = v10337;

    // 0x141772803: mov rcx, rdi
    rcx = v10348;

    // 0x14177280a: mov rax, rdi
    rax = v10348;

    // 0x14177281b: mov r15, qword ptr [rbp - 0x58]
    r15 = v8653;

    // 0x14177282f: sub rdx, rbx
    rdx = v10399;

    // 0x141772832: mov r11, rbx
    r11 = v10318;

    // 0x141772840: mov r9, rdx
    r9 = v10424;

    // 0x141772863: mov rsi, r8
    rsi = v10274;

    // 0x141772866: xor rsi, rdx
    rsi = v10453;

    // 0x14177286d: mov rcx, rsi
    rcx = v10464;

    // 0x141772874: mov rdi, rsi
    rdi = v10464;

    // 0x1417728a7: mov rsi, r8
    rsi = v10274;

    // 0x1417728aa: xor rsi, rdx
    rsi = v10527;

    // 0x1417728b1: mov rcx, rsi
    rcx = v10538;

    // 0x1417728b8: mov rdi, rsi
    rdi = v10538;

    // 0x1417728f0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8793;

    // 0x1417728f4: xor rsi, rdx
    rsi = v10617;

    // 0x1417728fb: mov rcx, rsi
    rcx = v10628;

    // 0x141772902: mov rdi, rsi
    rdi = v10628;

    // 0x141772923: mov rdx, rdi
    rdx = v10677;

    // 0x14177292a: sub rdx, r11
    rdx = v10695;

    // 0x14177292d: mov rdi, r9
    rdi = v10428;

    // 0x141772934: sub rdx, r9
    rdx = v10708;

    // 0x141772941: mov r10, qword ptr [rbp - 0xa8]
    r10 = v8098;

    // 0x141772948: mov r8, r10
    r8 = v10739;

    // 0x14177294b: xor r8, rsi
    r8 = t196;

    // 0x14177294e: imul r8, rsi
    r8 = t197;

    // 0x141772952: mov rcx, r8
    rcx = v10750;

    // 0x141772955: shr rcx, 0x3c
    rcx = t198;

    // 0x141772959: mov rax, r8
    rax = v10750;

    // 0x14177295c: shr rax, 0x20
    rax = t199;

    // 0x141772960: shr rax, cl
    rax = t200;

    // 0x141772970: xor rax, r8
    rax = t201;

    // 0x141772973: imul rax, rsi
    rax = t202;

    // 0x141772981: mov rsi, r10
    rsi = v10739;

    // 0x141772984: mov r14, r10
    r14 = v10739;

    // 0x141772987: xor rsi, rdx
    rsi = t203;

    // 0x14177298a: imul rsi, rdx
    rsi = t204;

    // 0x14177298e: mov rcx, rsi
    rcx = v10813;

    // 0x141772991: shr rcx, 0x3c
    rcx = t205;

    // 0x141772995: mov r8, rsi
    r8 = v10813;

    // 0x141772998: shr r8, 0x20
    r8 = t206;

    // 0x14177299c: shr r8, cl
    r8 = t207;

    // 0x14177299f: xor r8, rsi
    r8 = t208;

    // 0x1417729a2: imul r8, rdx
    r8 = t209;

    // 0x1417729b7: mov r10, qword ptr [rbp - 0x68]
    r10 = v8726;

    // 0x1417729c2: add rdx, r11
    rdx = v10409;

    // 0x1417729cf: sub rsi, rdx
    rsi = v10896;

    // 0x1417729dd: xor r8, rax
    r8 = t210;

    // 0x1417729ed: sete r11b
    r11 = t211;

    // 0x1417729ff: mov rbx, r14
    rbx = v10804;

    // 0x141772a02: mov rdi, r14
    rdi = v10804;

    // 0x141772a05: xor rbx, r8
    rbx = t212;

    // 0x141772a08: imul rbx, r8
    rbx = t213;

    // 0x141772a0c: mov rcx, rbx
    rcx = v10959;

    // 0x141772a0f: shr rcx, 0x3c
    rcx = t214;

    // 0x141772a13: mov r15, rbx
    r15 = v10959;

    // 0x141772a16: shr r15, 0x20
    r15 = t215;

    // 0x141772a1a: shr r15, cl
    r15 = t216;

    // 0x141772a1d: xor r15, rbx
    r15 = t217;

    // 0x141772a20: imul r15, r8
    r15 = t218;

    // 0x141772a24: xor r15, rax
    r15 = t219;

    // 0x141772a40: mov r8, qword ptr [rbp - 0x10]
    r8 = v9293;

    // 0x141772a4c: sete bl
    rbx = t220;

    // 0x141772a59: mov r13, r14
    r13 = v10804;

    // 0x141772a5c: xor r13, r8
    r13 = t221;

    // 0x141772a5f: imul r13, r8
    r13 = t222;

    // 0x141772a63: mov rcx, r13
    rcx = v11053;

    // 0x141772a66: shr rcx, 0x3c
    rcx = t223;

    // 0x141772a6a: mov r15, r13
    r15 = v11053;

    // 0x141772a6d: shr r15, 0x20
    r15 = t224;

    // 0x141772a71: shr r15, cl
    r15 = t225;

    // 0x141772a7e: mov r14, qword ptr [rbp - 0x48]
    r14 = v9392;

    // 0x141772a82: mov r12, qword ptr [rbp - 0x40]
    r12 = v9430;

    // 0x141772a8a: xor r15, r13
    r15 = t226;

    // 0x141772a8d: imul r15, r8
    r15 = t227;

    // 0x141772a91: and r11b, bl
    r11 = t228;

    // 0x141772a97: xor r15, rax
    r15 = t229;

    // 0x141772aaa: sete r13b
    r13 = t230;

    // 0x141772ab8: xor rdi, r15
    rdi = t231;

    // 0x141772abb: imul rdi, r15
    rdi = t232;

    // 0x141772abf: mov rcx, rdi
    rcx = v11159;

    // 0x141772ac2: shr rcx, 0x3c
    rcx = t233;

    // 0x141772ac6: mov r10, rdi
    r10 = v11159;

    // 0x141772ac9: shr r10, 0x20
    r10 = t234;

    // 0x141772acd: shr r10, cl
    r10 = t235;

    // 0x141772ad0: xor r10, rdi
    r10 = t236;

    // 0x141772ad3: imul r10, r15
    r10 = t237;

    // 0x141772ad7: xor r10, rax
    r10 = t238;

    // 0x141772ada: mov rax, r10
    rax = v11199;

    // 0x141772add: sub rax, qword ptr [rbp - 0x30]
    rax = v11206;

    // 0x141772ae1: sub rax, qword ptr [rbp - 0x38]
    rax = v11208;

    // 0x141772ae5: sub rax, r9
    rax = v11216;

    // 0x141772ae8: sub rax, rsi
    rax = v11224;

    // 0x141772af5: add rcx, rax
    rcx = t239;

    // 0x141772af8: add rdx, qword ptr [rbp - 0xb0]
    rdx = v7828;

    // 0x141772aff: add rdx, rsi
    rdx = v11250;

    // 0x141772b1a: mov r14, rdx
    r14 = v11278;

    // 0x141772b1d: add rax, rcx
    rax = v11268;

    // 0x141772b20: mov r9, rax
    r9 = v11291;

    // 0x141772b35: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7841;

    // 0x141772b39: imul rdi, rcx
    rdi = t240;

    // 0x141772b3d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v7791;

    // 0x141772b44: mov rax, qword ptr [rbp - 0xa0]
    rax = v10252;

    // 0x141772b4b: or rax, qword ptr [rbp - 0x28]
    rax = v9925;

    // 0x141772b4f: mov rdx, rax
    rdx = v11326;

    // 0x141772b52: mov r15, rax
    r15 = v11326;

    // 0x141772b67: mov rax, rdx
    rax = v11348;

    // 0x141772b6e: add rax, rdi
    rax = v11318;

    // 0x141772b79: imul rsi, rcx
    rsi = t241;

    // 0x141772b7d: imul rcx, r8
    rcx = t242;

    // 0x141772b81: add rsi, rdx
    rsi = v11374;

    // 0x141772b84: add rcx, rdx
    rcx = v11378;

    // 0x141772b87: add rsi, qword ptr [rbp - 0x10]
    rsi = v11382;

    // 0x141772b8b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10411;

    // 0x141772b93: add rax, rsi
    rax = v11360;

    // 0x141772b96: sub rcx, rsi
    rcx = v11390;

    // 0x141772b99: mov rdi, r14
    rdi = v11289;

    // 0x141772ba0: mov r8, r14
    r8 = v11289;

    // 0x141772ba3: mov r11, qword ptr [rbp - 0x18]
    r11 = v10906;

    // 0x141772ba7: or r8, r11
    r8 = v11443;

    // 0x141772bae: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10853;

    // 0x141772bb5: mov r14, rsi
    r14 = v11463;

    // 0x141772bb8: or r14, r8
    r14 = v11445;

    // 0x141772bc3: add rcx, rax
    rcx = v11412;

    // 0x141772bcf: mov rax, qword ptr [rbp - 0x108]
    rax = v7854;

    // 0x141772bd6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8497;

    // 0x141772bdd: sub rax, rcx
    rax = v11519;

    // 0x141772be0: mov r14, rdx
    r14 = v11406;

    // 0x141772be3: or r14, r11
    r14 = v11443;

    // 0x141772be6: or r14, rdi
    r14 = v11428;

    // 0x141772be9: or r14, r15
    r14 = v11335;

    // 0x141772bec: or r14, rsi
    r14 = v11463;

    // 0x141772bf3: add rax, rcx
    rax = v11521;

    // 0x141772bfb: mov rax, qword ptr [rbp - 0x60]
    rax = v8793;

    // 0x141772bff: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7867;

    // 0x141772c06: sub rcx, rax
    rcx = v11586;

    // 0x141772c0d: add rcx, rax
    rcx = v11584;

    // 0x141772c15: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7880;

    // 0x141772c19: mov rax, qword ptr [rbp - 0xe8]
    rax = v8433;

    // 0x141772c20: sub rcx, rax
    rcx = v11619;

    // 0x141772c27: add rcx, rax
    rcx = v11621;

    // 0x141772c38: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8033;

    // 0x141772c3f: sub r9, r15
    r9 = v11658;

    // 0x141772c47: mov rdi, qword ptr [rbp - 0x100]
    rdi = v8020;

    // 0x141772c4e: sbb rdi, r11
    rdi = v11670;

    // 0x141772c62: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8677;

    // 0x141772c6e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8653;

    // 0x141772c7a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7959;

    // 0x141772c86: and r13b, byte ptr [rbp - 1]
    r13 = t243;

    // 0x141772c8a: mov r8, qword ptr [rbp - 0x68]
    r8 = v8726;

    // 0x141772c97: mov cl, byte ptr [rbp - 6]
    rcx = t244;

    // 0x141772c9a: and cl, byte ptr [rbp - 5]
    rcx = t245;

    // 0x141772c9d: and cl, byte ptr [rbp - 7]
    rcx = t246;

    // 0x141772ca0: movzx edx, cl
    rdx = t247;

    // 0x141772cba: add rdx, rdi
    rdx = v11846;

    // 0x141772cbd: add rax, r15
    rax = v11656;

    // 0x141772cc3: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11635;

    // 0x141772cdf: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8085;

    // 0x141772ce6: imul eax, edx, 0xeb94a415
    rax = t248;

    // 0x141772cec: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8046;

    // 0x141772cf3: sub rcx, rax
    rcx = t249;

    // 0x141772cfa: add rcx, rax
    rcx = v11917;

    // 0x141772d05: mov rax, qword ptr [rbp - 0x138]
    rax = v8059;

    // 0x141772d0c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8561;

    // 0x141772d13: sub rax, rcx
    rax = v11954;

    // 0x141772d1a: add rax, rcx
    rax = v11956;

    // 0x141772d25: mov rax, qword ptr [rbp - 0x140]
    rax = v8072;

    // 0x141772d2c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8305;

    // 0x141772d33: sub rax, rcx
    rax = v11989;

    // 0x141772d3a: add rax, rcx
    rax = v11991;

    // 0x141772d45: mov rax, rdx
    rax = v11914;

    // 0x141772d48: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8241;

    // 0x141772d4f: sub rax, rcx
    rax = v12024;

    // 0x141772d56: add rax, rcx
    rax = v12026;

    // 0x141772d61: mov rax, qword ptr [rbp - 0xa8]
    rax = v8098;

    // 0x141772d68: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8369;

    // 0x141772d6f: sub rax, rcx
    rax = v12059;

    // 0x141772d76: add rax, rcx
    rax = v12061;

    // 0x141772d8b: mov r15, qword ptr [rbp - 0x50]
    r15 = v8677;

    // 0x141772d92: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11027;

    // 0x141772d96: sub rdx, rsi
    rdx = v12098;

    // 0x141772db4: mov r14, qword ptr [rbp - 0x148]
    r14 = v8111;

    // 0x141772dbb: imul r9, r14
    r9 = t250;

    // 0x141772dbf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11326;

    // 0x141772df8: mov rbx, rcx
    rbx = v12161;

    // 0x141772dff: add rbx, r9
    rbx = v12131;

    // 0x141772e0a: imul rdi, r14
    rdi = t251;

    // 0x141772e0e: add rdi, qword ptr [rbp - 0x60]
    rdi = v12187;

    // 0x141772e12: imul r14, r8
    r14 = t252;

    // 0x141772e16: add rdi, rcx
    rdi = v12191;

    // 0x141772e19: add r14, rcx
    r14 = v12199;

    // 0x141772e1c: mov rcx, r14
    rcx = v12211;

    // 0x141772e1f: mov r14, qword ptr [rbp - 0x80]
    r14 = v10411;

    // 0x141772e27: add rbx, rdi
    rbx = v12173;

    // 0x141772e2a: sub rcx, rdi
    rcx = v12219;

    // 0x141772e32: add rcx, rbx
    rcx = v12227;

    // 0x141772e3d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7828;

    // 0x141772e44: mov rcx, r9
    rcx = v12266;

    // 0x141772e47: sub rcx, rsi
    rcx = v12268;

    // 0x141772e4a: add rsi, rax
    rsi = v12137;

    // 0x141772e4d: sub rcx, rax
    rcx = v12270;

    // 0x141772e64: mov rbx, qword ptr [rbp - 0x88]
    rbx = v10853;

    // 0x141772e6f: mov rdi, rcx
    rdi = v12286;

    // 0x141772e72: sub rdi, rax
    rdi = v12318;

    // 0x141772e87: add rcx, r10
    rcx = t253;

    // 0x141772e8a: add rsi, rax
    rsi = v12314;

    // 0x141772e8d: sub rcx, rax
    rcx = v12342;

    // 0x141772e90: add rsi, r8
    rsi = v12338;

    // 0x141772e93: sub rcx, r8
    rcx = v12358;

    // 0x141772ea0: add rax, rcx
    rax = t254;

    // 0x141772ea8: add rax, rsi
    rax = v12366;

    // 0x141772ec0: mov rsi, r9
    rsi = v12266;

    // 0x141772ec3: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8007;

    // 0x141772eef: add rsi, qword ptr [rbp - 0xc8]
    rsi = t255;

    // 0x141772ef6: sub rsi, rdi
    rsi = v12468;

    // 0x141772f03: add r8, rsi
    r8 = t256;

    // 0x141772f0e: add rdi, rax
    rdi = v12417;

    // 0x141772f1e: add rax, r8
    rax = v12508;

    // 0x141772f29: add rcx, qword ptr [rbp - 0xd0]
    rcx = v12438;

    // 0x141772f42: mov rsi, r11
    rsi = v12157;

    // 0x141772f45: add rax, r11
    rax = v12554;

    // 0x141772f4c: sub rsi, rax
    rsi = v12556;

    // 0x141772f59: add rcx, rsi
    rcx = v12578;

    // 0x141772f60: sub rsi, rcx
    rsi = v12570;

    // 0x141772f63: mov rdi, rsi
    rdi = v12592;

    // 0x141772f70: add rsi, rdi
    rsi = v12602;

    // 0x141772f78: add rdx, r9
    rdx = v12426;

    // 0x141772f7b: add rdx, rax
    rdx = v12616;

    // 0x141772f7e: add rdx, rcx
    rdx = v12624;

    // 0x141772f81: add rdx, rsi
    rdx = v12632;

    // 0x141772f9c: pop rbp
    rbp = v7801;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v12516;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v12535;

    // 0x14038d65a: mov rsp, r12
    rsp = v11322;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t257;
    zmm0 = t258;
    zmm0 = t259;
    zmm0 = t260;
    zmm0 = t261;
    zmm0 = t262;

    // 0x14038d691: mov r12, rsp
    r12 = v13482;

    // 0x141ca0877: mov rbp, rsp
    rbp = v13574;

    // 0x141ca087e: mov r9, qword ptr [r12 + 0xf0]
    r9 = t263;

    // 0x141ca088e: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v13535;

    // 0x141ca08b7: mov r8, qword ptr [r12 + 0x100]
    r8 = v7030;

    // 0x141ca08db: imul rsi, r11
    rsi = v13652;

    // 0x141ca08f4: mov rcx, r9
    rcx = v13596;

    // 0x141ca08f7: and rcx, rax
    rcx = t264;

    // 0x141ca0900: mov rcx, r9
    rcx = v13596;

    // 0x141ca0903: shr rcx, 0x23
    rcx = t265;

    // 0x141ca0913: add rdi, rcx
    rdi = v13726;

    // 0x141ca0916: mov rcx, rdi
    rcx = v13741;

    // 0x141ca0921: add rcx, rax
    rcx = v13712;

    // 0x141ca0933: mov rdx, rcx
    rdx = v13765;

    // 0x141ca0939: mov r9, r8
    r9 = v13630;

    // 0x141ca093c: lea rax, [rcx + r8]
    rax = v13630;

    // 0x141ca0940: mov r8, rax
    r8 = v13801;

    // 0x141ca0943: and r8, rsi
    r8 = t266;

    // 0x141ca0946: mov rbx, rcx
    rbx = v13765;

    // 0x141ca0950: add rbx, rbx
    rbx = v13814;

    // 0x141ca0953: sub rax, rbx
    rax = v13801;

    // 0x141ca0956: mov rbx, rcx
    rbx = v13765;

    // 0x141ca0962: mov rbx, r9
    rbx = v13799;

    // 0x141ca0965: shr rbx, 0x29
    rbx = t267;

    // 0x141ca096f: mov rbx, r9
    rbx = v13799;

    // 0x141ca0972: shr rbx, 0x2a
    rbx = t268;

    // 0x141ca097e: adc edi, ebx
    rdi = t269;

    // 0x141ca0980: and rax, rsi
    rax = t270;

    // 0x141ca0986: sbb edi, ecx
    rdi = t269;

    // 0x141ca0988: shl rdi, 0x2a
    rdi = t271;

    // 0x141ca0996: mov rbx, rdx
    rbx = v13911;

    // 0x141ca0999: xor rbx, rsi
    rbx = v13952;

    // 0x141ca09a0: mov rcx, rbx
    rcx = v13963;

    // 0x141ca09a7: mov r8, rbx
    r8 = v13963;

    // 0x141ca09b1: or rdi, rax
    rdi = t272;

    // 0x141ca09c5: mov rsi, rdx
    rsi = v13911;

    // 0x141ca09c8: xor rsi, rax
    rsi = v14010;

    // 0x141ca09cf: mov rcx, rsi
    rcx = v14021;

    // 0x141ca09d6: mov rbx, rsi
    rbx = v14021;

    // 0x141ca0a01: mov r14, rdx
    r14 = v13911;

    // 0x141ca0a04: xor r14, r8
    r14 = v14078;

    // 0x141ca0a0b: mov rcx, r14
    rcx = v14089;

    // 0x141ca0a12: mov rax, r14
    rax = v14089;

    // 0x141ca0a30: mov r14, rdx
    r14 = v13911;

    // 0x141ca0a33: xor r14, r8
    r14 = v14136;

    // 0x141ca0a3a: mov rcx, r14
    rcx = v14147;

    // 0x141ca0a41: mov r15, r14
    r15 = v14147;

    // 0x141ca0a83: xor rdx, rax
    rdx = v14228;

    // 0x141ca0a8a: mov rcx, rdx
    rcx = v14237;

    // 0x141ca0a91: mov r15, rdx
    r15 = v14237;

    // 0x141ca0ac9: mov r15, r9
    r15 = v14273;

    // 0x141ca0acc: xor r15, rdx
    r15 = v14305;

    // 0x141ca0ad3: mov rcx, r15
    rcx = v14316;

    // 0x141ca0ada: mov rax, r15
    rax = v14316;

    // 0x141ca0af8: mov r15, r9
    r15 = v14273;

    // 0x141ca0afb: xor r15, rdx
    r15 = v14363;

    // 0x141ca0b02: mov rcx, r15
    rcx = v14374;

    // 0x141ca0b09: mov r14, r15
    r14 = v14374;

    // 0x141ca0b34: mov r15, r9
    r15 = v14273;

    // 0x141ca0b37: xor r15, rax
    r15 = v14430;

    // 0x141ca0b3e: mov rcx, r15
    rcx = v14441;

    // 0x141ca0b45: mov r13, r15
    r13 = v14441;

    // 0x141ca0b7b: sub r13, rsi
    r13 = v14519;

    // 0x141ca0b7e: imul r13, r10
    r13 = v14521;

    // 0x141ca0b92: mov r8, r9
    r8 = v14273;

    // 0x141ca0b95: xor r8, rdx
    r8 = v14542;

    // 0x141ca0b9c: mov rcx, r8
    rcx = v14553;

    // 0x141ca0ba3: mov r15, r8
    r15 = v14553;

    // 0x141ca0bd8: mov r15, r9
    r15 = v14273;

    // 0x141ca0bdb: xor r15, rdx
    r15 = v14626;

    // 0x141ca0be2: mov rcx, r15
    rcx = v14637;

    // 0x141ca0be9: mov rax, r15
    rax = v14637;

    // 0x141ca0bfd: sub rax, rsi
    rax = v14677;

    // 0x141ca0c00: add rsi, qword ptr [r12]
    rsi = v13514;

    // 0x141ca0c04: mov rcx, qword ptr [r12 + 8]
    rcx = v11489;

    // 0x141ca0c23: mov r10, qword ptr [rbp - 0x20]
    r10 = v13664;

    // 0x141ca0c56: add rax, r11
    rax = v14758;

    // 0x141ca0c60: or r8, qword ptr [rbp - 8]
    r8 = v14501;

    // 0x141ca0c64: sub rcx, r9
    rcx = v14700;

    // 0x141ca0c67: or rbx, r8
    rbx = v14797;

    // 0x141ca0c6a: imul rcx, rbx
    rcx = v14804;

    // 0x141ca0c6e: add rcx, r9
    rcx = v14819;

    // 0x141ca0c76: mov rax, qword ptr [rbp - 0x18]
    rax = v13596;

    // 0x141ca0c7a: sub rax, rdi
    rax = t273;

    // 0x141ca0c7d: imul rax, rbx
    rax = v14844;

    // 0x141ca0c81: add rax, rdi
    rax = t274;

    // 0x141ca0c8c: mov rax, qword ptr [rbp - 0x10]
    rax = v13799;

    // 0x141ca0c90: sub r14, rax
    r14 = t275;

    // 0x141ca0c93: imul r14, r8
    r14 = v14877;

    // 0x141ca0c97: add r14, rax
    r14 = t276;

    // 0x141ca0cac: imul rax, r8
    rax = v14908;

    // 0x141ca0cc4: pop rbp
    rbp = v12674;

    // 0x1404564ca: mov rsp, r12
    rsp = v13491;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14823;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6570;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7176;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14856;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14889;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12247;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404564da: ret
    rsp = 0x7fff001ff0e0;

    // 0x1403eb802: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb8;
    *(uint64_t*)0x7fff001fee38 = 0x1403eb807;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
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
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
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
    *(uint8_t*)0x7fff001fee97 = t291;
    *(uint8_t*)0x7fff001fee96 = t292;
    *(uint8_t*)0x7fff001fee95 = t293;
    *(uint8_t*)0x7fff001fee94 = t294;
    *(uint8_t*)0x7fff001fee93 = t295;
    *(uint8_t*)0x7fff001fee92 = t296;
    *(uint8_t*)0x7fff001fee91 = t297;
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
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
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
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t319;
    *(uint8_t*)0x7fff001fef3e = t320;
    *(uint8_t*)0x7fff001fef3d = t321;
    *(uint8_t*)0x7fff001fef3c = t322;
    *(uint8_t*)0x7fff001fef3b = t323;
    *(uint8_t*)0x7fff001fef3a = t324;
    *(uint8_t*)0x7fff001fef39 = t325;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403eb811: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429597b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429597c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b1a545: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b1a557: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x141b1a563: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t361;
    *(uint8_t*)0x7fff001fed16 = t362;
    *(uint8_t*)0x7fff001fed15 = t363;
    *(uint8_t*)0x7fff001fed14 = t364;
    *(uint8_t*)0x7fff001fed13 = t365;
    *(uint8_t*)0x7fff001fed12 = t366;
    *(uint8_t*)0x7fff001fed11 = t367;
    *(uint64_t*)0x7fff001fed10 = v2807;

    // 0x141b1a56f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t368;
    *(uint8_t*)0x7fff001fecfe = t369;
    *(uint8_t*)0x7fff001fecfd = t370;
    *(uint8_t*)0x7fff001fecfc = t371;
    *(uint8_t*)0x7fff001fecfb = t372;
    *(uint8_t*)0x7fff001fecfa = t373;
    *(uint8_t*)0x7fff001fecf9 = t374;
    *(uint64_t*)0x7fff001fecf8 = v2820;

    // 0x141b1a57b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x141b1a587: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x141b1a59d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x90097b8a2b439cef;

    // 0x141b1a5b0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x90097b8a2b439cf0;

    // 0x141b1a5dd: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141b1a5e8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t375;
    *(uint8_t*)0x7fff001fedde = t376;
    *(uint8_t*)0x7fff001feddd = t377;
    *(uint8_t*)0x7fff001feddc = t378;
    *(uint8_t*)0x7fff001feddb = t379;
    *(uint8_t*)0x7fff001fedda = t380;
    *(uint8_t*)0x7fff001fedd9 = t381;
    *(uint64_t*)0x7fff001fedd8 = v2942;

    // 0x141b1a5fe: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t382;
    *(uint8_t*)0x7fff001fed06 = t383;
    *(uint8_t*)0x7fff001fed05 = t384;
    *(uint8_t*)0x7fff001fed04 = t385;
    *(uint8_t*)0x7fff001fed03 = t386;
    *(uint8_t*)0x7fff001fed02 = t387;
    *(uint8_t*)0x7fff001fed01 = t388;
    *(uint64_t*)0x7fff001fed00 = v2961;

    // 0x141b1a60c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2974;

    // 0x141b1a61a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t389;
    *(uint8_t*)0x7fff001fedfe = t390;
    *(uint8_t*)0x7fff001fedfd = t391;
    *(uint8_t*)0x7fff001fedfc = t392;
    *(uint8_t*)0x7fff001fedfb = t393;
    *(uint8_t*)0x7fff001fedfa = t394;
    *(uint8_t*)0x7fff001fedf9 = t395;
    *(uint64_t*)0x7fff001fedf8 = v2987;

    // 0x141b1a625: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3000;

    // 0x141b1a630: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t396;
    *(uint8_t*)0x7fff001fecf6 = t397;
    *(uint8_t*)0x7fff001fecf5 = t398;
    *(uint8_t*)0x7fff001fecf4 = t399;
    *(uint8_t*)0x7fff001fecf3 = t400;
    *(uint8_t*)0x7fff001fecf2 = t401;
    *(uint8_t*)0x7fff001fecf1 = t402;
    *(uint64_t*)0x7fff001fecf0 = v3013;

    // 0x141b1a63e: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t403;
    *(uint8_t*)0x7fff001fee06 = t404;
    *(uint8_t*)0x7fff001fee05 = t405;
    *(uint8_t*)0x7fff001fee04 = t406;
    *(uint8_t*)0x7fff001fee03 = t407;
    *(uint8_t*)0x7fff001fee02 = t408;
    *(uint8_t*)0x7fff001fee01 = t409;
    *(uint64_t*)0x7fff001fee00 = v3026;

    // 0x141b1a649: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t410;
    *(uint8_t*)0x7fff001fecee = t411;
    *(uint8_t*)0x7fff001feced = t412;
    *(uint8_t*)0x7fff001fecec = t413;
    *(uint8_t*)0x7fff001feceb = t414;
    *(uint8_t*)0x7fff001fecea = t415;
    *(uint8_t*)0x7fff001fece9 = t416;
    *(uint64_t*)0x7fff001fece8 = v3039;

    // 0x141b1a657: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t417;
    *(uint8_t*)0x7fff001fece6 = t418;
    *(uint8_t*)0x7fff001fece5 = t419;
    *(uint8_t*)0x7fff001fece4 = t420;
    *(uint8_t*)0x7fff001fece3 = t421;
    *(uint8_t*)0x7fff001fece2 = t422;
    *(uint8_t*)0x7fff001fece1 = t423;
    *(uint64_t*)0x7fff001fece0 = v3052;

    // 0x141b1a665: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t424;
    *(uint8_t*)0x7fff001fedd6 = t425;
    *(uint8_t*)0x7fff001fedd5 = t426;
    *(uint8_t*)0x7fff001fedd4 = t427;
    *(uint8_t*)0x7fff001fedd3 = t428;
    *(uint8_t*)0x7fff001fedd2 = t429;
    *(uint8_t*)0x7fff001fedd1 = t430;
    *(uint64_t*)0x7fff001fedd0 = v3065;

    // 0x141b1a670: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t431;
    *(uint8_t*)0x7fff001fecde = t432;
    *(uint8_t*)0x7fff001fecdd = t433;
    *(uint8_t*)0x7fff001fecdc = t434;
    *(uint8_t*)0x7fff001fecdb = t435;
    *(uint8_t*)0x7fff001fecda = t436;
    *(uint8_t*)0x7fff001fecd9 = t437;
    *(uint64_t*)0x7fff001fecd8 = v3078;

    // 0x141b1a677: mov qword ptr [rsi + r12], r14
    *(uint8_t*)0x7fff001fecc7 = t403;
    *(uint8_t*)0x7fff001fecc6 = t404;
    *(uint8_t*)0x7fff001fecc5 = t405;
    *(uint8_t*)0x7fff001fecc4 = t406;
    *(uint8_t*)0x7fff001fecc3 = t407;
    *(uint8_t*)0x7fff001fecc2 = t408;
    *(uint8_t*)0x7fff001fecc1 = t409;
    *(uint64_t*)0x7fff001fecc0 = v3026;

    // 0x141b1a69c: mov qword ptr [rsi + r12], rax
    *(uint8_t*)0x7fff001fecc7 = t375;
    *(uint8_t*)0x7fff001fecc6 = t376;
    *(uint8_t*)0x7fff001fecc5 = t377;
    *(uint8_t*)0x7fff001fecc4 = t378;
    *(uint8_t*)0x7fff001fecc3 = t379;
    *(uint8_t*)0x7fff001fecc2 = t380;
    *(uint8_t*)0x7fff001fecc1 = t381;
    *(uint64_t*)0x7fff001fecc0 = v2942;

    // 0x141b1a6c1: mov qword ptr [rsi + r12], r15
    *(uint8_t*)0x7fff001fecc7 = t396;
    *(uint8_t*)0x7fff001fecc6 = t397;
    *(uint8_t*)0x7fff001fecc5 = t398;
    *(uint8_t*)0x7fff001fecc4 = t399;
    *(uint8_t*)0x7fff001fecc3 = t400;
    *(uint8_t*)0x7fff001fecc2 = t401;
    *(uint8_t*)0x7fff001fecc1 = t402;
    *(uint64_t*)0x7fff001fecc0 = v3013;

    // 0x141b1a6ea: mov qword ptr [rsi + r12], rax
    *(uint64_t*)0x7fff001fecc0 = v3217;

    // 0x141b1a70f: mov qword ptr [rsi + r12], r8
    *(uint8_t*)0x7fff001fecc7 = t382;
    *(uint8_t*)0x7fff001fecc6 = t383;
    *(uint8_t*)0x7fff001fecc5 = t384;
    *(uint8_t*)0x7fff001fecc4 = t385;
    *(uint8_t*)0x7fff001fecc3 = t386;
    *(uint8_t*)0x7fff001fecc2 = t387;
    *(uint8_t*)0x7fff001fecc1 = t388;
    *(uint64_t*)0x7fff001fecc0 = v2961;

    // 0x141b1a734: mov qword ptr [rsi + r12], r9
    *(uint8_t*)0x7fff001fecc7 = t424;
    *(uint8_t*)0x7fff001fecc6 = t425;
    *(uint8_t*)0x7fff001fecc5 = t426;
    *(uint8_t*)0x7fff001fecc4 = t427;
    *(uint8_t*)0x7fff001fecc3 = t428;
    *(uint8_t*)0x7fff001fecc2 = t429;
    *(uint8_t*)0x7fff001fecc1 = t430;
    *(uint64_t*)0x7fff001fecc0 = v3065;

    // 0x141b1a759: mov qword ptr [rsi + r12], r10
    *(uint8_t*)0x7fff001fecc7 = t410;
    *(uint8_t*)0x7fff001fecc6 = t411;
    *(uint8_t*)0x7fff001fecc5 = t412;
    *(uint8_t*)0x7fff001fecc4 = t413;
    *(uint8_t*)0x7fff001fecc3 = t414;
    *(uint8_t*)0x7fff001fecc2 = t415;
    *(uint8_t*)0x7fff001fecc1 = t416;
    *(uint64_t*)0x7fff001fecc0 = v3039;

    // 0x141b1a77e: mov qword ptr [rsi + r12], r11
    *(uint8_t*)0x7fff001fecc7 = t417;
    *(uint8_t*)0x7fff001fecc6 = t418;
    *(uint8_t*)0x7fff001fecc5 = t419;
    *(uint8_t*)0x7fff001fecc4 = t420;
    *(uint8_t*)0x7fff001fecc3 = t421;
    *(uint8_t*)0x7fff001fecc2 = t422;
    *(uint8_t*)0x7fff001fecc1 = t423;
    *(uint64_t*)0x7fff001fecc0 = v3052;

    // 0x141b1a7a6: movups xmmword ptr [rsi + r12], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x141b1a7e7: mov qword ptr [rdi + r12], rsi
    *(uint64_t*)0x7fff001fecc0 = v3461;

    // 0x141b1a81f: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3554;

    // 0x141b1a82a: mov qword ptr [r10 + r12], rax
    *(uint64_t*)0x7fff001fecc0 = v3554;

    // 0x141b1a866: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x11cd1d309eda0929;

    // 0x141b1a87a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x11cd1d309eda092a;

    // 0x141b1a8cf: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3758;

    // 0x141b1a8f1: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3787;

    // 0x141b1a902: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf5e41b1f9c5ab564;

    // 0x141b1a909: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3819;

    // 0x141b1a941: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v3880;

    // 0x141b1a95c: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3429;

    // 0x141b1a960: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3917;

    // 0x141b1a9ee: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1a9f7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1aa22: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v4135;

    // 0x141b1aad7: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4247;

    // 0x141b1ab14: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v4445;

    // 0x141b1ab1e: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v4464;

    // 0x141b1ab76: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe8f19564add2c050;

    // 0x141b1abab: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4629;

    // 0x141b1abf5: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4718;

    // 0x141b1ac38: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v4798;

    // 0x141b1ac49: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4822;

    // 0x141b1acb1: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4942;

    // 0x141b1acca: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4966;

    // 0x141b1acfd: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v5037;

    // 0x141b1ade9: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5307;

    // 0x141b1ae33: cmp r11, rcx
    *(bytes<0>*)<sym> = t438;

    // 0x141b1ae76: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t439;
    *(uint8_t*)0x7fff001fed76 = t440;
    *(uint8_t*)0x7fff001fed75 = t441;
    *(uint8_t*)0x7fff001fed74 = t442;
    *(uint8_t*)0x7fff001fed73 = t443;
    *(uint8_t*)0x7fff001fed72 = t444;
    *(uint8_t*)0x7fff001fed71 = t445;
    *(uint64_t*)0x7fff001fed70 = v5474;

    // 0x141b1af83: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5421;

    // 0x141b1afaf: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5833;

    // 0x141b1aff6: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t446;
    *(uint8_t*)0x7fff001fed8e = t447;
    *(uint8_t*)0x7fff001fed8d = t448;
    *(uint8_t*)0x7fff001fed8c = t449;
    *(uint8_t*)0x7fff001fed8b = t450;
    *(uint8_t*)0x7fff001fed8a = t451;
    *(uint8_t*)0x7fff001fed89 = t452;
    *(uint64_t*)0x7fff001fed88 = v5921;

    // 0x141b1b02d: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v6005;

    // 0x141b1b0bb: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6003;

    // 0x141b1b0c2: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t453;
    *(uint8_t*)0x7fff001fed96 = t454;
    *(uint8_t*)0x7fff001fed95 = t455;
    *(uint8_t*)0x7fff001fed94 = t456;
    *(uint8_t*)0x7fff001fed93 = t457;
    *(uint8_t*)0x7fff001fed92 = t458;
    *(uint8_t*)0x7fff001fed91 = t459;
    *(uint64_t*)0x7fff001fed90 = v6195;

    // 0x141b1b10a: and esi, 0xfb832f
    *(bytes<0>*)<sym> = t460;

    // 0x141b1b11a: cmp rdx, r10
    *(bytes<0>*)<sym> = t461;

    // 0x141b1b11d: adc r13d, 0
    *(bytes<0>*)<sym> = t462;

    // 0x141b1b124: cmp rdx, rax
    *(bytes<0>*)<sym> = t463;

    // 0x141b1b127: sbb r13d, esi
    *(bytes<0>*)<sym> = t464;

    // 0x141b1b135: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v6335;

    // 0x141b1b151: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x72;
    *(uint8_t*)0x7fff001fecc6 = 0x2a;
    *(uint8_t*)0x7fff001fecc5 = 0x86;
    *(uint8_t*)0x7fff001fecc4 = 0xcd;
    *(uint8_t*)0x7fff001fecc3 = 0x38;
    *(uint8_t*)0x7fff001fecc2 = 0x65;
    *(uint8_t*)0x7fff001fecc1 = 0x73;
    *(uint64_t*)0x7fff001fecc0 = v6352;

    // 0x141b1b155: add r13d, 0x7dc197
    *(bytes<0>*)<sym> = t465;

    // 0x141b1b18a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t466;
    *(uint8_t*)0x7fff001fedf6 = t467;
    *(uint8_t*)0x7fff001fedf5 = t468;
    *(uint8_t*)0x7fff001fedf4 = t469;
    *(uint8_t*)0x7fff001fedf3 = t470;
    *(uint8_t*)0x7fff001fedf2 = t471;
    *(uint8_t*)0x7fff001fedf1 = t472;
    *(uint64_t*)0x7fff001fedf0 = v6440;

    // 0x141b1b1c9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t473;
    *(uint8_t*)0x7fff001fede6 = t474;
    *(uint8_t*)0x7fff001fede5 = t475;
    *(uint8_t*)0x7fff001fede4 = t476;
    *(uint8_t*)0x7fff001fede3 = t477;
    *(uint8_t*)0x7fff001fede2 = t478;
    *(uint8_t*)0x7fff001fede1 = t479;
    *(uint64_t*)0x7fff001fede0 = v6504;

    // 0x141b1b1e2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t480;
    *(uint8_t*)0x7fff001fedde = t481;
    *(uint8_t*)0x7fff001feddd = t482;
    *(uint8_t*)0x7fff001feddc = t483;
    *(uint8_t*)0x7fff001feddb = t484;
    *(uint8_t*)0x7fff001fedda = t485;
    *(uint8_t*)0x7fff001fedd9 = t486;
    *(uint64_t*)0x7fff001fedd8 = v6539;

    // 0x141b1b20b: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xffffff6e7ff0e9c0;

    // 0x141b1b219: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141b1b236: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t487;
    *(uint8_t*)0x7fff001fedfe = t488;
    *(uint8_t*)0x7fff001fedfd = t489;
    *(uint8_t*)0x7fff001fedfc = t490;
    *(uint8_t*)0x7fff001fedfb = t491;
    *(uint8_t*)0x7fff001fedfa = t492;
    *(uint8_t*)0x7fff001fedf9 = t493;
    *(uint64_t*)0x7fff001fedf8 = v6693;

    // 0x141b1b2b5: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6851;

    // 0x141b1b393: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7087;

    // 0x141b1b39e: mov qword ptr [rdi], rax
    *(uint64_t*)0x7fff001fee40 = v7087;

    // 0x141b1b3a8: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v7113;

    // 0x141b1b3ac: mov qword ptr [rdi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t501;
    *(uint8_t*)0x7fff001fee76 = t502;
    *(uint8_t*)0x7fff001fee75 = t503;
    *(uint8_t*)0x7fff001fee74 = t504;
    *(uint8_t*)0x7fff001fee73 = t505;
    *(uint8_t*)0x7fff001fee72 = t506;
    *(uint8_t*)0x7fff001fee71 = t507;
    *(uint64_t*)0x7fff001fee70 = v6570;

    // 0x141b1b3b4: mov qword ptr [rdi + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t508;
    *(uint8_t*)0x7fff001fee8e = t509;
    *(uint8_t*)0x7fff001fee8d = t510;
    *(uint8_t*)0x7fff001fee8c = t511;
    *(uint8_t*)0x7fff001fee8b = t512;
    *(uint8_t*)0x7fff001fee8a = t513;
    *(uint8_t*)0x7fff001fee89 = t514;
    *(uint64_t*)0x7fff001fee88 = v7137;

    // 0x141b1b3bc: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t515;
    *(uint8_t*)0x7fff001fee96 = t516;
    *(uint8_t*)0x7fff001fee95 = t517;
    *(uint8_t*)0x7fff001fee94 = t518;
    *(uint8_t*)0x7fff001fee93 = t519;
    *(uint8_t*)0x7fff001fee92 = t520;
    *(uint8_t*)0x7fff001fee91 = t521;
    *(uint64_t*)0x7fff001fee90 = v7150;

    // 0x141b1b3c4: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t522;
    *(uint8_t*)0x7fff001feece = t523;
    *(uint8_t*)0x7fff001feecd = t524;
    *(uint8_t*)0x7fff001feecc = t525;
    *(uint8_t*)0x7fff001feecb = t526;
    *(uint8_t*)0x7fff001feeca = t527;
    *(uint8_t*)0x7fff001feec9 = t528;
    *(uint64_t*)0x7fff001feec8 = v7163;

    // 0x141b1b3cf: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t529;
    *(uint8_t*)0x7fff001fef2e = t530;
    *(uint8_t*)0x7fff001fef2d = t531;
    *(uint8_t*)0x7fff001fef2c = t532;
    *(uint8_t*)0x7fff001fef2b = t533;
    *(uint8_t*)0x7fff001fef2a = t534;
    *(uint8_t*)0x7fff001fef29 = t535;
    *(uint64_t*)0x7fff001fef28 = v7176;

    // 0x141b1b3da: mov qword ptr [rdi + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7189;

    // 0x141b1b3e1: mov qword ptr [rdi + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t536;
    *(uint8_t*)0x7fff001fef3e = t537;
    *(uint8_t*)0x7fff001fef3d = t538;
    *(uint8_t*)0x7fff001fef3c = t539;
    *(uint8_t*)0x7fff001fef3b = t540;
    *(uint8_t*)0x7fff001fef3a = t541;
    *(uint8_t*)0x7fff001fef39 = t542;
    *(uint64_t*)0x7fff001fef38 = v6913;

    // 0x141b1b3e8: mov qword ptr [rdi + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t543;
    *(uint8_t*)0x7fff001fef46 = t544;
    *(uint8_t*)0x7fff001fef45 = t545;
    *(uint8_t*)0x7fff001fef44 = t546;
    *(uint8_t*)0x7fff001fef43 = t547;
    *(uint8_t*)0x7fff001fef42 = t548;
    *(uint8_t*)0x7fff001fef41 = t549;
    *(uint64_t*)0x7fff001fef40 = v7030;

    // 0x141b1b3ef: mov qword ptr [rdi + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t550;
    *(uint8_t*)0x7fff001fef66 = t551;
    *(uint8_t*)0x7fff001fef65 = t552;
    *(uint8_t*)0x7fff001fef64 = t553;
    *(uint8_t*)0x7fff001fef63 = t554;
    *(uint8_t*)0x7fff001fef62 = t555;
    *(uint8_t*)0x7fff001fef61 = t556;
    *(uint64_t*)0x7fff001fef60 = v7057;

    // 0x141b1b436: mov qword ptr [rbx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t557;
    *(uint8_t*)0x7fff001fef96 = t558;
    *(uint8_t*)0x7fff001fef95 = t559;
    *(uint8_t*)0x7fff001fef94 = t560;
    *(uint8_t*)0x7fff001fef93 = t561;
    *(uint8_t*)0x7fff001fef92 = t562;
    *(uint8_t*)0x7fff001fef91 = t563;
    *(uint64_t*)0x7fff001fef90 = v7296;

    // 0x141b1b44b: mov qword ptr [rbx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t564;
    *(uint8_t*)0x7fff001fef9e = t565;
    *(uint8_t*)0x7fff001fef9d = t566;
    *(uint8_t*)0x7fff001fef9c = t567;
    *(uint8_t*)0x7fff001fef9b = t568;
    *(uint8_t*)0x7fff001fef9a = t569;
    *(uint8_t*)0x7fff001fef99 = t570;
    *(uint64_t*)0x7fff001fef98 = v7325;

    // 0x141b1b4aa: mov qword ptr [rbx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t571;
    *(uint8_t*)0x7fff001fefb6 = t572;
    *(uint8_t*)0x7fff001fefb5 = t573;
    *(uint8_t*)0x7fff001fefb4 = t574;
    *(uint8_t*)0x7fff001fefb3 = t575;
    *(uint8_t*)0x7fff001fefb2 = t576;
    *(uint8_t*)0x7fff001fefb1 = t577;
    *(uint64_t*)0x7fff001fefb0 = v7441;

    // 0x141b1b55e: mov qword ptr [rbx + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7630;

    // 0x141771f35: push rbp
    *(uint8_t*)0x7fff001fee37 = t578;
    *(uint8_t*)0x7fff001fee36 = t579;
    *(uint8_t*)0x7fff001fee35 = t580;
    *(uint8_t*)0x7fff001fee34 = t581;
    *(uint8_t*)0x7fff001fee33 = t582;
    *(uint8_t*)0x7fff001fee32 = t583;
    *(uint8_t*)0x7fff001fee31 = t584;
    *(uint64_t*)0x7fff001fee30 = v7801;

    // 0x141771f44: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x85;
    *(uint8_t*)0x7fff001fed86 = 0x94;
    *(uint8_t*)0x7fff001fed85 = 0xbb;
    *(uint8_t*)0x7fff001fed84 = 0xcb;
    *(uint8_t*)0x7fff001fed83 = 0xae;
    *(uint8_t*)0x7fff001fed82 = 0x34;
    *(uint8_t*)0x7fff001fed81 = 0xda;
    *(uint64_t*)0x7fff001fed80 = v7828;

    // 0x141771f50: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t585;
    *(uint8_t*)0x7fff001fee16 = t586;
    *(uint8_t*)0x7fff001fee15 = t587;
    *(uint8_t*)0x7fff001fee14 = t588;
    *(uint8_t*)0x7fff001fee13 = t589;
    *(uint8_t*)0x7fff001fee12 = t590;
    *(uint8_t*)0x7fff001fee11 = t591;
    *(uint64_t*)0x7fff001fee10 = v7841;

    // 0x141771f59: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t592;
    *(uint8_t*)0x7fff001fed2e = t593;
    *(uint8_t*)0x7fff001fed2d = t594;
    *(uint8_t*)0x7fff001fed2c = t595;
    *(uint8_t*)0x7fff001fed2b = t596;
    *(uint8_t*)0x7fff001fed2a = t597;
    *(uint8_t*)0x7fff001fed29 = t598;
    *(uint64_t*)0x7fff001fed28 = v7854;

    // 0x141771f65: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t599;
    *(uint8_t*)0x7fff001fed26 = t600;
    *(uint8_t*)0x7fff001fed25 = t601;
    *(uint8_t*)0x7fff001fed24 = t602;
    *(uint8_t*)0x7fff001fed23 = t603;
    *(uint8_t*)0x7fff001fed22 = t604;
    *(uint8_t*)0x7fff001fed21 = t605;
    *(uint64_t*)0x7fff001fed20 = v7867;

    // 0x141771f74: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t606;
    *(uint8_t*)0x7fff001fedc6 = t607;
    *(uint8_t*)0x7fff001fedc5 = t608;
    *(uint8_t*)0x7fff001fedc4 = t609;
    *(uint8_t*)0x7fff001fedc3 = t610;
    *(uint8_t*)0x7fff001fedc2 = t611;
    *(uint8_t*)0x7fff001fedc1 = t612;
    *(uint64_t*)0x7fff001fedc0 = v7880;

    // 0x141771fa1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcd2cf7597f062c20;

    // 0x141771fec: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v7791;

    // 0x141771ffb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v8007;

    // 0x14177200a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8020;

    // 0x141772019: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8033;

    // 0x141772028: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8046;

    // 0x141772037: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t613;
    *(uint8_t*)0x7fff001fecfe = t614;
    *(uint8_t*)0x7fff001fecfd = t615;
    *(uint8_t*)0x7fff001fecfc = t616;
    *(uint8_t*)0x7fff001fecfb = t617;
    *(uint8_t*)0x7fff001fecfa = t618;
    *(uint8_t*)0x7fff001fecf9 = t619;
    *(uint64_t*)0x7fff001fecf8 = v8059;

    // 0x141772046: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t620;
    *(uint8_t*)0x7fff001fecf6 = t621;
    *(uint8_t*)0x7fff001fecf5 = t622;
    *(uint8_t*)0x7fff001fecf4 = t623;
    *(uint8_t*)0x7fff001fecf3 = t624;
    *(uint8_t*)0x7fff001fecf2 = t625;
    *(uint8_t*)0x7fff001fecf1 = t626;
    *(uint64_t*)0x7fff001fecf0 = v8072;

    // 0x141772055: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t627;
    *(uint8_t*)0x7fff001fed06 = t628;
    *(uint8_t*)0x7fff001fed05 = t629;
    *(uint8_t*)0x7fff001fed04 = t630;
    *(uint8_t*)0x7fff001fed03 = t631;
    *(uint8_t*)0x7fff001fed02 = t632;
    *(uint8_t*)0x7fff001fed01 = t633;
    *(uint64_t*)0x7fff001fed00 = v8085;

    // 0x141772064: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t634;
    *(uint8_t*)0x7fff001fed8e = t635;
    *(uint8_t*)0x7fff001fed8d = t636;
    *(uint8_t*)0x7fff001fed8c = t637;
    *(uint8_t*)0x7fff001fed8b = t638;
    *(uint8_t*)0x7fff001fed8a = t639;
    *(uint8_t*)0x7fff001fed89 = t640;
    *(uint64_t*)0x7fff001fed88 = v8098;

    // 0x141772073: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t641;
    *(uint8_t*)0x7fff001fecee = t642;
    *(uint8_t*)0x7fff001feced = t643;
    *(uint8_t*)0x7fff001fecec = t644;
    *(uint8_t*)0x7fff001feceb = t645;
    *(uint8_t*)0x7fff001fecea = t646;
    *(uint8_t*)0x7fff001fece9 = t647;
    *(uint64_t*)0x7fff001fece8 = v8111;

    // 0x141772084: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001ff078 = v7988;

    // 0x1417720f9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8241;

    // 0x141772138: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8305;

    // 0x141772177: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8369;

    // 0x1417721b6: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8433;

    // 0x1417721f5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8497;

    // 0x141772234: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8561;

    // 0x141772265: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7959;

    // 0x141772276: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9872bc1e3e3b7735;

    // 0x141772289: cmp r9, r8
    *(bytes<0>*)<sym> = 0x9872bc1e3e3b7736;

    // 0x141772292: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8653;

    // 0x1417722ca: cmp rax, r8
    *(bytes<0>*)<sym> = 0x80f0b58488c43f88;

    // 0x1417722d1: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8726;

    // 0x141772303: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x23;
    *(uint8_t*)0x7fff001fede6 = 0x87;
    *(uint8_t*)0x7fff001fede5 = 0xca;
    *(uint8_t*)0x7fff001fede4 = 0xe;
    *(uint8_t*)0x7fff001fede3 = 0xb2;
    *(uint8_t*)0x7fff001fede2 = 0x7;
    *(uint8_t*)0x7fff001fede1 = 0x67;
    *(uint64_t*)0x7fff001fede0 = v8677;

    // 0x14177230a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8808;

    // 0x1417723ff: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x14177243d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141772443: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x141772466: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9211;

    // 0x14177248c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9293;

    // 0x1417724d0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9392;

    // 0x1417724f5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9430;

    // 0x1417725aa: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8793;

    // 0x14177261f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc211f307fa9d5ed9;

    // 0x141772699: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9925;

    // 0x1417726aa: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9853;

    // 0x1417726c2: cmp r8, rcx
    *(bytes<0>*)<sym> = t648;

    // 0x1417726c9: mov byte ptr [rbp - 7], r15b
    *(uint8_t*)0x7fff001fee29 = t649;
    *(uint8_t*)0x7fff001fee29 = t649;

    // 0x141772706: cmp r8, rcx
    *(bytes<0>*)<sym> = t650;

    // 0x14177270d: mov byte ptr [rbp - 6], r10b
    *(uint8_t*)0x7fff001fee2a = t651;
    *(uint8_t*)0x7fff001fee2a = t651;

    // 0x14177274a: cmp r8, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x141772751: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = t653;
    *(uint8_t*)0x7fff001fee2b = t653;

    // 0x141772781: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t654;
    *(uint8_t*)0x7fff001fed6e = t655;
    *(uint8_t*)0x7fff001fed6d = t656;
    *(uint8_t*)0x7fff001fed6c = t657;
    *(uint8_t*)0x7fff001fed6b = t658;
    *(uint8_t*)0x7fff001fed6a = t659;
    *(uint8_t*)0x7fff001fed69 = t660;
    *(uint64_t*)0x7fff001fed68 = v10188;

    // 0x1417727a4: movzx ecx, r10b
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x1417727ae: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10252;

    // 0x141772838: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10411;

    // 0x141772850: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf54a0b50494d6e66;

    // 0x141772856: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141772892: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfc8463f456d942d9;

    // 0x141772899: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1417728db: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x40c973d6262232e1;

    // 0x1417728e1: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14177291c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x5e;
    *(uint8_t*)0x7fff001fed76 = 0xaa;
    *(uint8_t*)0x7fff001fed75 = 0x56;
    *(uint8_t*)0x7fff001fed74 = 0x4;
    *(uint8_t*)0x7fff001fed73 = 0xe2;
    *(uint8_t*)0x7fff001fed72 = 0x89;
    *(uint8_t*)0x7fff001fed71 = 0x95;
    *(uint64_t*)0x7fff001fed70 = v10677;

    // 0x141772926: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v10409;

    // 0x141772930: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v10428;

    // 0x1417729a9: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10853;

    // 0x1417729d5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10906;

    // 0x1417729ea: cmp r8, rcx
    *(bytes<0>*)<sym> = t663;

    // 0x1417729f1: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = t664;
    *(uint8_t*)0x7fff001fee2f = t664;

    // 0x141772a33: cmp r15, rcx
    *(bytes<0>*)<sym> = t665;

    // 0x141772a48: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11027;

    // 0x141772a86: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001fecd7 = 0x8b;
    *(uint8_t*)0x7fff001fecd6 = 0x74;
    *(uint8_t*)0x7fff001fecd5 = 0x9f;
    *(uint8_t*)0x7fff001fecd4 = 0x97;
    *(uint8_t*)0x7fff001fecd3 = 0x3e;
    *(uint8_t*)0x7fff001fecd2 = 0x1b;
    *(uint8_t*)0x7fff001fecd1 = 0x29;
    *(uint64_t*)0x7fff001fecd0 = v11086;

    // 0x141772aa7: cmp r15, rcx
    *(bytes<0>*)<sym> = t666;

    // 0x141772b23: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xf9;
    *(uint8_t*)0x7fff001fedee = 0xbe;
    *(uint8_t*)0x7fff001feded = 0xcc;
    *(uint8_t*)0x7fff001fedec = 0x9a;
    *(uint8_t*)0x7fff001fedeb = 0xd9;
    *(uint8_t*)0x7fff001fedea = 0xdb;
    *(uint8_t*)0x7fff001fede9 = 0xfd;
    *(uint64_t*)0x7fff001fede8 = v11291;

    // 0x141772b55: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11326;

    // 0x141772b9c: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11289;

    // 0x141772baa: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11445;

    // 0x141772bbb: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11467;

    // 0x141772bc6: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0xf9;
    *(uint8_t*)0x7fff001fee46 = 0xbe;
    *(uint8_t*)0x7fff001fee45 = 0xcc;
    *(uint8_t*)0x7fff001fee44 = 0x9a;
    *(uint8_t*)0x7fff001fee43 = 0xd9;
    *(uint8_t*)0x7fff001fee42 = 0xdb;
    *(uint8_t*)0x7fff001fee41 = 0xfd;
    *(uint64_t*)0x7fff001fee40 = v11299;

    // 0x141772bca: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t667;
    *(uint8_t*)0x7fff001fee4e = t668;
    *(uint8_t*)0x7fff001fee4d = t669;
    *(uint8_t*)0x7fff001fee4c = t670;
    *(uint8_t*)0x7fff001fee4b = t671;
    *(uint8_t*)0x7fff001fee4a = t672;
    *(uint8_t*)0x7fff001fee49 = t673;
    *(uint64_t*)0x7fff001fee48 = v11489;

    // 0x141772bf6: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v11565;

    // 0x141772c10: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v11600;

    // 0x141772c2a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11635;

    // 0x141772ca0: movzx edx, cl
    *(bytes<0>*)<sym> = t674;
    *(bytes<0>*)<sym> = t675;

    // 0x141772cc7: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11879;

    // 0x141772ccf: mov qword ptr [r12 + 0xe0], rdx
    *(uint64_t*)0x7fff001fef20 = v11871;

    // 0x141772cd7: mov qword ptr [r12 + 0xd8], rax
    *(uint64_t*)0x7fff001fef18 = v11863;

    // 0x141772ce6: imul eax, edx, 0xeb94a415
    *(bytes<0>*)<sym> = t676;

    // 0x141772cfd: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t677;
    *(uint8_t*)0x7fff001fef36 = t678;
    *(uint8_t*)0x7fff001fef35 = t679;
    *(uint8_t*)0x7fff001fef34 = t680;
    *(uint8_t*)0x7fff001fef33 = t681;
    *(uint8_t*)0x7fff001fef32 = t682;
    *(uint8_t*)0x7fff001fef31 = t683;
    *(uint64_t*)0x7fff001fef30 = v11935;

    // 0x141772d1d: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v11970;

    // 0x141772d3d: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v12005;

    // 0x141772d59: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v12040;

    // 0x141772d79: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v12075;

    // 0x141772e35: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t684;
    *(uint8_t*)0x7fff001fefb6 = t685;
    *(uint8_t*)0x7fff001fefb5 = t686;
    *(uint8_t*)0x7fff001fefb4 = t687;
    *(uint8_t*)0x7fff001fefb3 = t688;
    *(uint8_t*)0x7fff001fefb2 = t689;
    *(uint8_t*)0x7fff001fefb1 = t690;
    *(uint64_t*)0x7fff001fefb0 = v12247;

    // 0x141772eab: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12396;

    // 0x141772f21: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12516;

    // 0x141772f30: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v12535;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v12678;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t691;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2644;
    *(uint8_t*)0x7fff001ff096 = v2645;
    *(uint8_t*)0x7fff001ff095 = v2646;
    *(uint8_t*)0x7fff001ff094 = v2647;
    *(uint8_t*)0x7fff001ff093 = v2648;
    *(uint8_t*)0x7fff001ff092 = v2649;
    *(uint8_t*)0x7fff001ff091 = v2650;
    *(uint8_t*)0x7fff001ff090 = v2651;
    *(uint8_t*)0x7fff001ff08f = v12256;
    *(uint8_t*)0x7fff001ff08e = v12257;
    *(uint8_t*)0x7fff001ff08d = v12258;
    *(uint8_t*)0x7fff001ff08c = v12259;
    *(uint8_t*)0x7fff001ff08b = v12260;
    *(uint8_t*)0x7fff001ff08a = v12261;
    *(uint8_t*)0x7fff001ff089 = v12262;
    *(uint128_t*)0x7fff001ff088 = v12764;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t692;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2494;
    *(uint8_t*)0x7fff001ff026 = v2495;
    *(uint8_t*)0x7fff001ff025 = v2496;
    *(uint8_t*)0x7fff001ff024 = v2497;
    *(uint8_t*)0x7fff001ff023 = v2498;
    *(uint8_t*)0x7fff001ff022 = v2499;
    *(uint8_t*)0x7fff001ff021 = v2500;
    *(uint8_t*)0x7fff001ff020 = v2501;
    *(uint8_t*)0x7fff001ff01f = v7214;
    *(uint8_t*)0x7fff001ff01e = v7215;
    *(uint8_t*)0x7fff001ff01d = v7216;
    *(uint8_t*)0x7fff001ff01c = v7217;
    *(uint8_t*)0x7fff001ff01b = v7218;
    *(uint8_t*)0x7fff001ff01a = v7219;
    *(uint8_t*)0x7fff001ff019 = v7220;
    *(uint128_t*)0x7fff001ff018 = v12975;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t693;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v11979;
    *(uint8_t*)0x7fff001ff016 = v11980;
    *(uint8_t*)0x7fff001ff015 = v11981;
    *(uint8_t*)0x7fff001ff014 = v11982;
    *(uint8_t*)0x7fff001ff013 = v11983;
    *(uint8_t*)0x7fff001ff012 = v11984;
    *(uint8_t*)0x7fff001ff011 = v11985;
    *(uint8_t*)0x7fff001ff010 = v11986;
    *(uint8_t*)0x7fff001ff00f = v11944;
    *(uint8_t*)0x7fff001ff00e = v11945;
    *(uint8_t*)0x7fff001ff00d = v11946;
    *(uint8_t*)0x7fff001ff00c = v11947;
    *(uint8_t*)0x7fff001ff00b = v11948;
    *(uint8_t*)0x7fff001ff00a = v11949;
    *(uint8_t*)0x7fff001ff009 = v11950;
    *(uint128_t*)0x7fff001ff008 = v13006;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t694;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v7179;
    *(uint8_t*)0x7fff001ff006 = v7180;
    *(uint8_t*)0x7fff001ff005 = v7181;
    *(uint8_t*)0x7fff001ff004 = v7182;
    *(uint8_t*)0x7fff001ff003 = v7183;
    *(uint8_t*)0x7fff001ff002 = v7184;
    *(uint8_t*)0x7fff001ff001 = v7185;
    *(uint8_t*)0x7fff001ff000 = v7186;
    *(uint8_t*)0x7fff001fefff = v11893;
    *(uint8_t*)0x7fff001feffe = v11894;
    *(uint8_t*)0x7fff001feffd = v11895;
    *(uint8_t*)0x7fff001feffc = v11896;
    *(uint8_t*)0x7fff001feffb = v11897;
    *(uint8_t*)0x7fff001feffa = v11898;
    *(uint8_t*)0x7fff001feff9 = v11899;
    *(uint128_t*)0x7fff001feff8 = v13037;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x3d;
    *(uint128_t*)0x7fff001fefd8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x2;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t695;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2143;
    *(uint8_t*)0x7fff001fef56 = v2144;
    *(uint8_t*)0x7fff001fef55 = v2145;
    *(uint8_t*)0x7fff001fef54 = v2146;
    *(uint8_t*)0x7fff001fef53 = v2147;
    *(uint8_t*)0x7fff001fef52 = v2148;
    *(uint8_t*)0x7fff001fef51 = v2149;
    *(uint8_t*)0x7fff001fef4f = v7127;
    *(uint8_t*)0x7fff001fef4e = v7128;
    *(uint8_t*)0x7fff001fef4d = v7129;
    *(uint8_t*)0x7fff001fef4c = v7130;
    *(uint8_t*)0x7fff001fef4b = v7131;
    *(uint8_t*)0x7fff001fef4a = v7132;
    *(uint8_t*)0x7fff001fef49 = v7133;
    *(uint128_t*)0x7fff001fef48 = v13368;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t696;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v11509;
    *(uint8_t*)0x7fff001fef26 = v11510;
    *(uint8_t*)0x7fff001fef25 = v11511;
    *(uint8_t*)0x7fff001fef24 = v11512;
    *(uint8_t*)0x7fff001fef23 = v11513;
    *(uint8_t*)0x7fff001fef22 = v11514;
    *(uint8_t*)0x7fff001fef21 = v11515;
    *(uint8_t*)0x7fff001fef1f = v11498;
    *(uint8_t*)0x7fff001fef1e = v11499;
    *(uint8_t*)0x7fff001fef1d = v11500;
    *(uint8_t*)0x7fff001fef1c = v11501;
    *(uint8_t*)0x7fff001fef1b = v11502;
    *(uint8_t*)0x7fff001fef1a = v11503;
    *(uint8_t*)0x7fff001fef19 = v11504;
    *(uint128_t*)0x7fff001fef18 = v13459;

    // 0x1428751d0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef18 = v13514;

    // 0x1428751e1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0bf = 0xe1;
    *(uint8_t*)0x7fff001ff0be = 0x6e;
    *(uint8_t*)0x7fff001ff0bd = 0x3a;
    *(uint8_t*)0x7fff001ff0bc = 0xc2;
    *(uint8_t*)0x7fff001ff0bb = 0x8b;
    *(uint8_t*)0x7fff001ff0ba = 0xd8;
    *(uint8_t*)0x7fff001ff0b9 = 0x27;
    *(uint64_t*)0x7fff001ff0b8 = v13535;

    // 0x141ca0876: push rbp
    *(uint8_t*)0x7fff001fef07 = t697;
    *(uint8_t*)0x7fff001fef06 = t698;
    *(uint8_t*)0x7fff001fef05 = t699;
    *(uint8_t*)0x7fff001fef04 = t700;
    *(uint8_t*)0x7fff001fef03 = t701;
    *(uint8_t*)0x7fff001fef02 = t702;
    *(uint8_t*)0x7fff001fef01 = t703;
    *(uint64_t*)0x7fff001fef00 = v12674;

    // 0x141ca08b0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x634c11809fb9ae12;

    // 0x141ca08e2: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001feee7 = 0xf7;
    *(uint8_t*)0x7fff001feee6 = 0xd0;
    *(uint8_t*)0x7fff001feee5 = 0x2;
    *(uint8_t*)0x7fff001feee4 = 0xc9;
    *(uint8_t*)0x7fff001feee3 = 0x25;
    *(uint8_t*)0x7fff001feee2 = 0x11;
    *(uint8_t*)0x7fff001feee1 = 0xbc;
    *(uint64_t*)0x7fff001feee0 = v13664;

    // 0x141ca08f0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001feeef = v13018;
    *(uint8_t*)0x7fff001feeee = v13019;
    *(uint8_t*)0x7fff001feeed = v13020;
    *(uint8_t*)0x7fff001feeec = v13021;
    *(uint8_t*)0x7fff001feeeb = v13022;
    *(uint8_t*)0x7fff001feeea = v13023;
    *(uint8_t*)0x7fff001feee9 = v13024;
    *(uint64_t*)0x7fff001feee8 = v13596;

    // 0x141ca094c: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001feef7 = t704;
    *(uint8_t*)0x7fff001feef6 = t705;
    *(uint8_t*)0x7fff001feef5 = t706;
    *(uint8_t*)0x7fff001feef4 = t707;
    *(uint8_t*)0x7fff001feef3 = t708;
    *(uint8_t*)0x7fff001feef2 = t709;
    *(uint8_t*)0x7fff001feef1 = t710;
    *(uint64_t*)0x7fff001feef0 = v13799;

    // 0x141ca0976: cmp r8, rdx
    *(bytes<0>*)<sym> = v13805;

    // 0x141ca097e: adc edi, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x141ca0983: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ca0ab9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xda72304ab06fccc7;

    // 0x141ca0b6d: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v14501;

    // 0x141ca0bc7: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf43f76e8c97c6580;

    // 0x141ca0c27: mov qword ptr [r15 + r10], rdi
    *(uint8_t*)0x7fff001feedf = t712;
    *(uint8_t*)0x7fff001feede = t713;
    *(uint8_t*)0x7fff001feedd = t714;
    *(uint8_t*)0x7fff001feedc = t715;
    *(uint8_t*)0x7fff001feedb = t716;
    *(uint8_t*)0x7fff001feeda = t717;
    *(uint8_t*)0x7fff001feed9 = t718;
    *(uint64_t*)0x7fff001feed8 = v13992;

    // 0x141ca0c5c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fef1f = 0xf0;
    *(uint8_t*)0x7fff001fef1e = 0xf9;
    *(uint8_t*)0x7fff001fef1d = 0xe3;
    *(uint8_t*)0x7fff001fef1c = 0x5b;
    *(uint8_t*)0x7fff001fef1b = 0x14;
    *(uint8_t*)0x7fff001fef1a = 0x32;
    *(uint8_t*)0x7fff001fef19 = 0x4e;
    *(uint64_t*)0x7fff001fef18 = v14770;

    // 0x141ca0c71: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fef27 = t719;
    *(uint8_t*)0x7fff001fef26 = t720;
    *(uint8_t*)0x7fff001fef25 = t721;
    *(uint8_t*)0x7fff001fef24 = t722;
    *(uint8_t*)0x7fff001fef23 = t723;
    *(uint8_t*)0x7fff001fef22 = t724;
    *(uint8_t*)0x7fff001fef21 = t725;
    *(uint64_t*)0x7fff001fef20 = v14823;

    // 0x141ca0c84: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001ff00f = t726;
    *(uint8_t*)0x7fff001ff00e = t727;
    *(uint8_t*)0x7fff001ff00d = t728;
    *(uint8_t*)0x7fff001ff00c = t729;
    *(uint8_t*)0x7fff001ff00b = t730;
    *(uint8_t*)0x7fff001ff00a = t731;
    *(uint8_t*)0x7fff001ff009 = t732;
    *(uint64_t*)0x7fff001ff008 = v14856;

    // 0x141ca0c9a: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001ff01f = t733;
    *(uint8_t*)0x7fff001ff01e = t734;
    *(uint8_t*)0x7fff001ff01d = t735;
    *(uint8_t*)0x7fff001ff01c = t736;
    *(uint8_t*)0x7fff001ff01b = t737;
    *(uint8_t*)0x7fff001ff01a = t738;
    *(uint8_t*)0x7fff001ff019 = t739;
    *(uint64_t*)0x7fff001ff018 = v14889;

    // 0x1404564cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x1;
    *(uint8_t*)0x7fff001fef13 = 0x40;
    *(uint8_t*)0x7fff001fef12 = 0x45;
    *(uint8_t*)0x7fff001fef11 = 0x64;
    *(uint64_t*)0x7fff001fef10 = 0x1404564d2;
```
