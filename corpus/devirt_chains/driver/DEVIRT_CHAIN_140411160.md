# Devirtualized pseudocode — chain driver_140411160

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140411160` |
| seed | `0x5117d973ed880615` |
| insns_emulated | `3717` |
| expected_insns | `1082` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc302c53d555a7eba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1015 |
| raw mem_writes | 6429 |
| stmts after lifting | 2382 |
| constant-only writes before fold | 1219 |
| constant-only writes after fold  | 1219 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 606 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0xc302c53d555a6aa0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc302c53d555a7ebc
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v2848 + v2057)
    t3 = (v2952 - v2942)
    t4 = (v2962 + v2954)
    t5 = (v2972 + v2942)
    t6 = (v3918 - v3900)
    t7 = (v3931 + v3950)
    t8 = (v3988 + v3969)
    t9 = (v4696 ^ v4694)
   t10 = (v4698 * v4694)
   t11 = (v4709 >> 0x3c)
   t12 = (v4718 >> 0x20)
   t13 = (v4720 >> (zext<64>(extract<7:0>(v4711)) & 0x3f))
   t14 = (v4727 ^ v4705)
   t15 = (v4756 * v4694)
   t16 = (v4769 ^ v4767)
   t17 = (v4771 * v4767)
   t18 = (v4782 >> 0x3c)
   t19 = (v4791 >> 0x20)
   t20 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
   t21 = (v4800 ^ v4778)
   t22 = (v4807 * v4767)
   t23 = (v4814 ^ v4763)
   t24 = (v4827 ^ v4825)
   t25 = (v4829 * v4825)
   t26 = (v4840 >> 0x3c)
   t27 = (v4849 >> 0x20)
   t28 = (v4851 >> (zext<64>(extract<7:0>(v4842)) & 0x3f))
   t29 = (v4865 ^ v4818)
   t30 = (v4858 ^ v4836)
   t31 = (v4874 * v4825)
   t32 = (v4881 ^ v4763)
   t33 = (v4892 ^ v4885)
   t34 = (v4894 | v4867)
   t35 = concat(extract<63:8>(v4953), ((v4958 == 1) ? 0x1 : 0x0))
   t36 = (v4964 ^ v4962)
   t37 = (v4966 * v4962)
   t38 = (v4977 >> 0x3c)
   t39 = (v4986 >> 0x20)
   t40 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t41 = (v4995 ^ v4973)
   t42 = (v5002 * v4962)
   t43 = concat(0x0, (0x1 & ((v4958 == 1) ? 0x1 : 0x0)))
   t44 = (v5009 ^ v4763)
   t45 = concat(0x0, ((v5042 == 1) ? 0x1 : 0x0))
   t46 = (v5050 ^ v5048)
   t47 = (v5052 * v5048)
   t48 = (v5063 >> 0x3c)
   t49 = (v5072 >> 0x20)
   t50 = (v5074 >> (zext<64>(extract<7:0>(v5065)) & 0x3f))
   t51 = zext<?>(v5089)
   t52 = zext<?>(v5092)
   t53 = (v5081 ^ v5059)
   t54 = (v5111 * v5048)
   t55 = (v5118 ^ v4763)
   t56 = (v5148 - v5140)
   t57 = (v5158 + v5150)
   t58 = (v5160 * v5093)
   t59 = (v5168 + v5140)
   t60 = (v5184 ^ v5182)
   t61 = (v5186 * v5182)
   t62 = (v5197 >> 0x3c)
   t63 = (v5206 >> 0x20)
   t64 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
   t65 = (v5224 ^ v5222)
   t66 = (v5226 * v5222)
   t67 = (v5237 >> 0x3c)
   t68 = (v5246 >> 0x20)
   t69 = (v5248 >> (zext<64>(extract<7:0>(v5239)) & 0x3f))
   t70 = (v5215 ^ v5193)
   t71 = (v5262 * v5182)
   t72 = (v5255 ^ v5233)
   t73 = (v5273 * v5222)
   t74 = (v5280 ^ v5269)
   t75 = (v5291 ^ v5284)
   t76 = (v5302 ^ v5300)
   t77 = (v5304 * v5300)
   t78 = (v5315 >> 0x3c)
   t79 = (v5324 >> 0x20)
   t80 = (v5326 >> (zext<64>(extract<7:0>(v5317)) & 0x3f))
   t81 = (v5333 ^ v5311)
   t82 = (v5340 * v5300)
   t83 = (v5347 ^ v5269)
   t84 = (v5358 ^ v5351)
   t85 = (v5380 - v5180)
   t86 = (v5360 | v5293)
   t87 = concat(extract<63:8>(v5293), ((v5425 == 1) ? 0x1 : 0x0))
   t88 = (v5431 ^ v5429)
   t89 = (v5444 * v5429)
   t90 = (v5455 >> 0x3c)
   t91 = (v5464 >> 0x20)
   t92 = (v5466 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
   t93 = (v5473 ^ v5451)
   t94 = (v5480 * v5429)
   t95 = concat(extract<63:8>(v5293), (((v5425 == 1) ? 0x1 : 0x0) & 0x1))
   t96 = (v5487 ^ v5269)
   t97 = concat(0x0, ((v5513 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5520)
   t99 = zext<?>(v5523)
  t100 = (v5546 ^ v5544)
  t101 = (v5548 * v5544)
  t102 = (v5559 >> 0x3c)
  t103 = (v5568 >> 0x20)
  t104 = (v5570 >> (zext<64>(extract<7:0>(v5561)) & 0x3f))
  t105 = (v5577 ^ v5555)
  t106 = (v5584 * v5544)
  t107 = (v5591 ^ v5269)
  t108 = (v5613 - v5180)
  t109 = (v5615 - v5418)
  t110 = (v5644 + v5623)
  t111 = (v5660 ^ v5658)
  t112 = (v5662 * v5658)
  t113 = (v5673 >> 0x3c)
  t114 = (v5682 >> 0x20)
  t115 = (v5684 >> (zext<64>(extract<7:0>(v5675)) & 0x3f))
  t116 = (v5700 ^ v5698)
  t117 = (v5702 * v5698)
  t118 = (v5713 >> 0x3c)
  t119 = (v5722 >> 0x20)
  t120 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
  t121 = (v5691 ^ v5669)
  t122 = (v5738 * v5658)
  t123 = (v5731 ^ v5709)
  t124 = (v5749 * v5698)
  t125 = (v5745 ^ v5756)
  t126 = (v5767 ^ v5760)
  t127 = (v5778 ^ v5776)
  t128 = (v5780 * v5776)
  t129 = (v5791 >> 0x3c)
  t130 = (v5800 >> 0x20)
  t131 = (v5802 >> (zext<64>(extract<7:0>(v5793)) & 0x3f))
  t132 = (v5809 ^ v5787)
  t133 = (v5816 * v5776)
  t134 = (v5823 ^ v5756)
  t135 = (v5834 ^ v5827)
  t136 = (v5845 ^ v5843)
  t137 = (v5858 * v5843)
  t138 = (v5869 >> 0x3c)
  t139 = (v5878 >> 0x20)
  t140 = (v5880 >> (zext<64>(extract<7:0>(v5871)) & 0x3f))
  t141 = (v5836 | v5769)
  t142 = (v5887 ^ v5865)
  t143 = (v5901 * v5843)
  t144 = (v5908 ^ v5756)
  t145 = (v5919 ^ v5912)
  t146 = (v5646 * v5531)
  t147 = (v5631 + v5928)
  t148 = (v5943 + v5945)
  t149 = (v5955 - v5947)
  t150 = (v5921 | v5894)
  t151 = concat(0x0, ((v5994 == 1) ? 0x1 : 0x0))
  t152 = (v6094 ^ v6092)
  t153 = (v6096 * v6092)
  t154 = (v6107 >> 0x3c)
  t155 = (v6116 >> 0x20)
  t156 = (v6118 >> (zext<64>(extract<7:0>(v6109)) & 0x3f))
  t157 = zext<?>(v6132)
  t158 = (v6125 ^ v6103)
  t159 = (v6140 * v6092)
  t160 = (v6147 ^ v5756)
  t161 = (v6151 - v5945)
  t162 = (v6158 - v5418)
  t163 = (v6166 - v5928)
  t164 = (v6174 - v5978)
  t165 = (v6190 + v6182)
  t166 = (v5947 + v5998)
  t167 = (v6200 + v5978)
  t168 = (v6192 * v6133)
  t169 = (v6208 + v6216)
  t170 = (v6312 | v6314)
  t171 = (v6352 | v6354)
  t172 = (v6356 * v6302)
  t173 = (v6367 * v6371)
  t174 = (v6377 * v6373)
  t175 = (v6379 + v6371)
  t176 = (v6393 - v6371)
  t177 = (v6408 - v6363)
  t178 = (v6220 | v5965)
  t179 = (v6424 * v6432)
  t180 = (v6439 + v6416)
  t181 = (v6464 * v3918)
  t182 = (v6466 + v6470)
  t183 = (v6470 + v3931)
  t184 = (v6490 - v6488)
  t185 = (v6472 - v6488)
  t186 = (v6500 - v6518)
  t187 = (v6480 - v6518)
  t188 = (v6510 + v6518)
  t189 = (v6548 * v6373)
  t190 = (v6554 + v6400)
  t191 = (v6564 | v6354)
  t192 = (v6556 + v6550)
  t193 = (v6573 * v6566)
  t194 = (v6566 | v6369)
  t195 = (v6522 * v6585)
  t196 = (v6530 - v6603)
  t197 = (v6546 + v6603)
  t198 = (v6623 + v6615)
  t199 = (v6607 * v6443)
  t200 = (v6625 + v6644)
  t201 = (v6383 + v6581)
  t202 = (v6550 - v6581)
  t203 = (v6675 * v6443)
  t204 = (v6683 + v6667)
  t205 = zext<?>(v6710)
  t206 = zext<?>(v6718)
  t207 = (v6740 - v6733)
  t208 = (v6742 + v6750)
  t209 = zext<?>(v6779)
  t210 = zext<?>(v6782)
  t211 = zext<?>(v6790)
  t212 = (v6814 >> 0x1a)
  t213 = zext<?>(v6823)
  t214 = zext<?>(v6826)
  t215 = zext<?>(v6834)
  t216 = zext<?>(v6837)
  t217 = concat(0x0, (((~(v6871) & ~(v6875)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v6889)
  t219 = zext<?>(v6905)
  t220 = zext<?>(v6914)
  t221 = (v6906 << 0x1a)
  t222 = (v6708 >> 0x34)
  t223 = zext<?>(v6952)
  t224 = concat(0x0, (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v7066)
  t226 = zext<?>(v7075)
  t227 = concat(0x0, ((v7096 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v7100)
  t229 = zext<?>(v7108)
  t230 = zext<?>(v7116)
  t231 = zext<?>(v7125)
  t232 = zext<?>(v7142)
  t233 = (v7151 & v6929)
  t234 = (v7153 - v7162)
  t235 = (v7170 + v7178)
  t236 = (v7143 << 0x34)
  t237 = (v7180 + v7188)
  t238 = (v7221 | v6133)
  t239 = (v7237 | v7228)
  t240 = (v7203 - v7213)
  t241 = (v7246 * v7239)
  t242 = (v7213 + v7162)
  t243 = (v7266 + v7258)
  t244 = (v7268 + v7254)
  t245 = (0x1ac1d + (v7312 + v7314))
  t246 = (v7435 | v7235)
  t247 = (v7442 * v7288)
  t248 = (v7455 - v7449)
  t249 = (v7463 * v7471)
  t250 = (v7473 + v7449)
  t251 = (v7477 + v7284)
  t252 = (v7228 | v6334)
  t253 = (v7504 * v7515)
  t254 = (v7548 & v7550)
  t255 = (v7552 + v7552)
  t256 = (v7546 + v7550)
  t257 = (v7567 - v7559)
  t258 = (v7592 >> 0x21)
  t259 = zext<?>(v7601)
  t260 = (v7569 & v7609)
  t261 = (v7632 >> 0x22)
  t262 = zext<?>(v7649)
  t263 = (v7571 & v7609)
  t264 = zext<?>(v7673)
  t265 = (v7674 << 0x22)
  t266 = (v7682 | v7658)
  t267 = (v7696 * v7550)
  t268 = (v7702 - v7689)
  t269 = -(v7718)
  t270 = (v7698 - v7718)
  t271 = (v7752 - v7718)
  t272 = (v7718 + v7736)
  t273 = (v7740 - v7736)
  t274 = (v7759 - v7736)
  t275 = (v7775 * v7791)
  t276 = (v7767 + v7793)
  t277 = (v7783 - v7793)
  t278 = (v7813 + v7805)
  t279 = (v7815 * v7471)
  t280 = (v7823 + v7797)
  t281 = (v7863 + v5122)
  t282 = (v7865 + v7899)
  t283 = (v7907 * v5093)
  t284 = (v7919 - v7915)
  t285 = (v7929 + v7921)
  t286 = (v7899 + v5595)
  t287 = (v7943 - v7915)
  t288 = (v7951 - v7939)
  t289 = (v7967 + v7959)
  t290 = (v7969 * v5524)
  t291 = (v7981 + v7915)
  t292 = (v7989 + v7939)
  t293 = (v8005 + v7997)
  t294 = (v8007 + v7977)
  t295 = (v8232 * v7791)
  t296 = (v8222 - v8240)
  t297 = (v8252 + v8244)
  t298 = (v8244 - v8262)
  t299 = (v8274 + v8266)
  t300 = (v8276 * v6133)
  t301 = (v8296 + v8240)
  t302 = (v8304 + v8262)
  t303 = (v8312 + v8284)
  t304 = (v8328 + v8320)
  t305 = (v8330 + v7316)
  t306 = extract<63:56>(v2048)
  t307 = extract<55:48>(v2048)
  t308 = extract<47:40>(v2048)
  t309 = extract<39:32>(v2048)
  t310 = extract<31:24>(v2048)
  t311 = extract<23:16>(v2048)
  t312 = extract<15:8>(v2048)
  t313 = extract<63:56>(v2050)
  t314 = extract<55:48>(v2050)
  t315 = extract<47:40>(v2050)
  t316 = extract<39:32>(v2050)
  t317 = extract<31:24>(v2050)
  t318 = extract<23:16>(v2050)
  t319 = extract<15:8>(v2050)
  t320 = extract<63:56>(v2054)
  t321 = extract<55:48>(v2054)
  t322 = extract<47:40>(v2054)
  t323 = extract<39:32>(v2054)
  t324 = extract<31:24>(v2054)
  t325 = extract<23:16>(v2054)
  t326 = extract<15:8>(v2054)
  t327 = extract<63:56>(v2058)
  t328 = extract<55:48>(v2058)
  t329 = extract<47:40>(v2058)
  t330 = extract<39:32>(v2058)
  t331 = extract<31:24>(v2058)
  t332 = extract<23:16>(v2058)
  t333 = extract<15:8>(v2058)
  t334 = extract<63:56>(v2056)
  t335 = extract<55:48>(v2056)
  t336 = extract<47:40>(v2056)
  t337 = extract<39:32>(v2056)
  t338 = extract<31:24>(v2056)
  t339 = extract<23:16>(v2056)
  t340 = extract<15:8>(v2056)
  t341 = extract<63:56>(v2051)
  t342 = extract<55:48>(v2051)
  t343 = extract<47:40>(v2051)
  t344 = extract<39:32>(v2051)
  t345 = extract<31:24>(v2051)
  t346 = extract<23:16>(v2051)
  t347 = extract<15:8>(v2051)
  t348 = extract<63:56>(v2053)
  t349 = extract<55:48>(v2053)
  t350 = extract<47:40>(v2053)
  t351 = extract<39:32>(v2053)
  t352 = extract<31:24>(v2053)
  t353 = extract<23:16>(v2053)
  t354 = extract<15:8>(v2053)
  t355 = extract<63:56>(v2055)
  t356 = extract<55:48>(v2055)
  t357 = extract<47:40>(v2055)
  t358 = extract<39:32>(v2055)
  t359 = extract<31:24>(v2055)
  t360 = extract<23:16>(v2055)
  t361 = extract<15:8>(v2055)
  t362 = extract<63:56>(v2057)
  t363 = extract<55:48>(v2057)
  t364 = extract<47:40>(v2057)
  t365 = extract<39:32>(v2057)
  t366 = extract<31:24>(v2057)
  t367 = extract<23:16>(v2057)
  t368 = extract<15:8>(v2057)
  t369 = extract<63:56>(v2403)
  t370 = extract<55:48>(v2403)
  t371 = extract<47:40>(v2403)
  t372 = extract<39:32>(v2403)
  t373 = extract<31:24>(v2403)
  t374 = extract<23:16>(v2403)
  t375 = extract<15:8>(v2403)
  t376 = extract<63:56>(v2059)
  t377 = extract<55:48>(v2059)
  t378 = extract<47:40>(v2059)
  t379 = extract<39:32>(v2059)
  t380 = extract<31:24>(v2059)
  t381 = extract<23:16>(v2059)
  t382 = extract<15:8>(v2059)
  t383 = extract<63:56>(v2049)
  t384 = extract<55:48>(v2049)
  t385 = extract<47:40>(v2049)
  t386 = extract<39:32>(v2049)
  t387 = extract<31:24>(v2049)
  t388 = extract<23:16>(v2049)
  t389 = extract<15:8>(v2049)
  t390 = extract<63:56>(v2976)
  t391 = extract<55:48>(v2976)
  t392 = extract<47:40>(v2976)
  t393 = extract<39:32>(v2976)
  t394 = extract<31:24>(v2976)
  t395 = extract<23:16>(v2976)
  t396 = extract<15:8>(v2976)
  t397 = extract<63:56>(v3918)
  t398 = extract<55:48>(v3918)
  t399 = extract<47:40>(v3918)
  t400 = extract<39:32>(v3918)
  t401 = extract<31:24>(v3918)
  t402 = extract<23:16>(v3918)
  t403 = extract<15:8>(v3918)
  t404 = extract<63:56>(v3931)
  t405 = extract<55:48>(v3931)
  t406 = extract<47:40>(v3931)
  t407 = extract<39:32>(v3931)
  t408 = extract<31:24>(v3931)
  t409 = extract<23:16>(v3931)
  t410 = extract<15:8>(v3931)
  t411 = extract<63:56>(v3990)
  t412 = extract<55:48>(v3990)
  t413 = extract<47:40>(v3990)
  t414 = extract<39:32>(v3990)
  t415 = extract<31:24>(v3990)
  t416 = extract<23:16>(v3990)
  t417 = extract<15:8>(v3990)
  t418 = (v5020 - v5027)
  t419 = (0x1 & ((v4958 == 1) ? 0x1 : 0x0))
  t420 = zext<?>(v5088)
  t421 = (extract<31:0>(v5046) & v5089)
  t422 = extract<63:56>(v5093)
  t423 = extract<55:48>(v5093)
  t424 = extract<47:40>(v5093)
  t425 = extract<39:32>(v5093)
  t426 = extract<31:24>(v5092)
  t427 = extract<23:16>(v5092)
  t428 = extract<15:8>(v5092)
  t429 = extract<63:56>(v5122)
  t430 = extract<55:48>(v5122)
  t431 = extract<47:40>(v5122)
  t432 = extract<39:32>(v5122)
  t433 = extract<31:24>(v5122)
  t434 = extract<23:16>(v5122)
  t435 = extract<15:8>(v5122)
  t436 = extract<63:56>(v5180)
  t437 = extract<55:48>(v5180)
  t438 = extract<47:40>(v5180)
  t439 = extract<39:32>(v5180)
  t440 = extract<31:24>(v5180)
  t441 = extract<23:16>(v5180)
  t442 = extract<15:8>(v5180)
  t443 = extract<63:56>(v4692)
  t444 = extract<55:48>(v4692)
  t445 = extract<47:40>(v4692)
  t446 = extract<39:32>(v4692)
  t447 = extract<31:24>(v4692)
  t448 = extract<23:16>(v4692)
  t449 = extract<15:8>(v4692)
  t450 = (v5498 - v5505)
  t451 = (((v5425 == 1) ? 0x1 : 0x0) & 0x1)
  t452 = zext<?>(v5519)
  t453 = (extract<31:0>(v5517) & v5520)
  t454 = extract<63:56>(v5524)
  t455 = extract<55:48>(v5524)
  t456 = extract<47:40>(v5524)
  t457 = extract<39:32>(v5524)
  t458 = extract<31:24>(v5523)
  t459 = extract<23:16>(v5523)
  t460 = extract<15:8>(v5523)
  t461 = extract<63:56>(v5595)
  t462 = extract<55:48>(v5595)
  t463 = extract<47:40>(v5595)
  t464 = extract<39:32>(v5595)
  t465 = extract<31:24>(v5595)
  t466 = extract<23:16>(v5595)
  t467 = extract<15:8>(v5595)
  t468 = extract<63:56>(v5418)
  t469 = extract<55:48>(v5418)
  t470 = extract<47:40>(v5418)
  t471 = extract<39:32>(v5418)
  t472 = extract<31:24>(v5418)
  t473 = extract<23:16>(v5418)
  t474 = extract<15:8>(v5418)
  t475 = extract<63:56>(v5656)
  t476 = extract<55:48>(v5656)
  t477 = extract<47:40>(v5656)
  t478 = extract<39:32>(v5656)
  t479 = extract<31:24>(v5656)
  t480 = extract<23:16>(v5656)
  t481 = extract<15:8>(v5656)
  t482 = extract<63:56>(v6013)
  t483 = extract<55:48>(v6013)
  t484 = extract<47:40>(v6013)
  t485 = extract<39:32>(v6013)
  t486 = extract<31:24>(v6013)
  t487 = extract<23:16>(v6013)
  t488 = extract<15:8>(v6013)
  t489 = extract<63:56>(v6026)
  t490 = extract<55:48>(v6026)
  t491 = extract<47:40>(v6026)
  t492 = extract<39:32>(v6026)
  t493 = extract<31:24>(v6026)
  t494 = extract<23:16>(v6026)
  t495 = extract<15:8>(v6026)
  t496 = extract<63:56>(v6039)
  t497 = extract<55:48>(v6039)
  t498 = extract<47:40>(v6039)
  t499 = extract<39:32>(v6039)
  t500 = extract<31:24>(v6039)
  t501 = extract<23:16>(v6039)
  t502 = extract<15:8>(v6039)
  t503 = (extract<31:0>(v6090) & 0x1)
  t504 = extract<63:56>(v6133)
  t505 = extract<55:48>(v6133)
  t506 = extract<47:40>(v6133)
  t507 = extract<39:32>(v6133)
  t508 = extract<31:24>(v6132)
  t509 = extract<23:16>(v6132)
  t510 = extract<15:8>(v6132)
  t511 = extract<63:56>(v6233)
  t512 = extract<55:48>(v6233)
  t513 = extract<47:40>(v6233)
  t514 = extract<39:32>(v6233)
  t515 = extract<31:24>(v6233)
  t516 = extract<23:16>(v6233)
  t517 = extract<15:8>(v6233)
  t518 = extract<63:56>(v6316)
  t519 = extract<55:48>(v6316)
  t520 = extract<47:40>(v6316)
  t521 = extract<39:32>(v6316)
  t522 = extract<31:24>(v6316)
  t523 = extract<23:16>(v6316)
  t524 = extract<15:8>(v6316)
  t525 = extract<63:56>(v6334)
  t526 = extract<55:48>(v6334)
  t527 = extract<47:40>(v6334)
  t528 = extract<39:32>(v6334)
  t529 = extract<31:24>(v6334)
  t530 = extract<23:16>(v6334)
  t531 = extract<15:8>(v6334)
  t532 = extract<63:56>(v6445)
  t533 = extract<55:48>(v6445)
  t534 = extract<47:40>(v6445)
  t535 = extract<39:32>(v6445)
  t536 = extract<31:24>(v6445)
  t537 = extract<23:16>(v6445)
  t538 = extract<15:8>(v6445)
  t539 = extract<63:56>(v6585)
  t540 = extract<55:48>(v6585)
  t541 = extract<47:40>(v6585)
  t542 = extract<39:32>(v6585)
  t543 = extract<31:24>(v6585)
  t544 = extract<23:16>(v6585)
  t545 = extract<15:8>(v6585)
  t546 = extract<63:56>(v6443)
  t547 = extract<55:48>(v6443)
  t548 = extract<47:40>(v6443)
  t549 = extract<39:32>(v6443)
  t550 = extract<31:24>(v6443)
  t551 = extract<23:16>(v6443)
  t552 = extract<15:8>(v6443)
  t553 = extract<63:56>(v6648)
  t554 = extract<55:48>(v6648)
  t555 = extract<47:40>(v6648)
  t556 = extract<39:32>(v6648)
  t557 = extract<31:24>(v6648)
  t558 = extract<23:16>(v6648)
  t559 = extract<15:8>(v6648)
  t560 = extract<63:56>(v6687)
  t561 = extract<55:48>(v6687)
  t562 = extract<47:40>(v6687)
  t563 = extract<39:32>(v6687)
  t564 = extract<31:24>(v6687)
  t565 = extract<23:16>(v6687)
  t566 = extract<15:8>(v6687)
  t567 = extract<31:0>(v6708)
  t568 = (v6779 & 0x3ffffff)
  t569 = (v6718 & 0x3ffffff)
  t570 = extract<31:0>(v6816)
  t571 = (v6823 & 0x3ffffff)
  t572 = -(v6790)
  t573 = (v6834 & 0x3ffffff)
  t574 = -(extract<31:0>(v6877))
  t575 = (0x3ffffff & v6905)
  t576 = extract<31:0>(v6943)
  t577 = (v6914 - v6889)
  t578 = (v6837 + extract<31:0>(v6877))
  t579 = -(v7066)
  t580 = (v7075 & 0x3ffffff)
  t581 = (extract<31:0>(v7098) & extract<31:0>(v6877))
  t582 = (v7100 | extract<31:0>(v7047))
  t583 = (v7108 + v6952)
  t584 = (v7125 - v7116)
  t585 = extract<63:56>(v7316)
  t586 = extract<55:48>(v7316)
  t587 = extract<47:40>(v7316)
  t588 = extract<39:32>(v7316)
  t589 = extract<31:24>(v7316)
  t590 = extract<23:16>(v7316)
  t591 = extract<15:8>(v7316)
  t592 = extract<63:56>(v7342)
  t593 = extract<55:48>(v7342)
  t594 = extract<47:40>(v7342)
  t595 = extract<39:32>(v7342)
  t596 = extract<31:24>(v7342)
  t597 = extract<23:16>(v7342)
  t598 = extract<15:8>(v7342)
  t599 = extract<63:56>(v7355)
  t600 = extract<55:48>(v7355)
  t601 = extract<47:40>(v7355)
  t602 = extract<39:32>(v7355)
  t603 = extract<31:24>(v7355)
  t604 = extract<23:16>(v7355)
  t605 = extract<15:8>(v7355)
  t606 = extract<63:56>(v7368)
  t607 = extract<55:48>(v7368)
  t608 = extract<47:40>(v7368)
  t609 = extract<39:32>(v7368)
  t610 = extract<31:24>(v7368)
  t611 = extract<23:16>(v7368)
  t612 = extract<15:8>(v7368)
  t613 = extract<63:56>(v7276)
  t614 = extract<55:48>(v7276)
  t615 = extract<47:40>(v7276)
  t616 = extract<39:32>(v7276)
  t617 = extract<31:24>(v7276)
  t618 = extract<23:16>(v7276)
  t619 = extract<15:8>(v7276)
  t620 = extract<63:56>(v7485)
  t621 = extract<55:48>(v7485)
  t622 = extract<47:40>(v7485)
  t623 = extract<39:32>(v7485)
  t624 = extract<31:24>(v7485)
  t625 = extract<23:16>(v7485)
  t626 = extract<15:8>(v7485)
  t627 = extract<63:56>(v7527)
  t628 = extract<55:48>(v7527)
  t629 = extract<47:40>(v7527)
  t630 = extract<39:32>(v7527)
  t631 = extract<31:24>(v7527)
  t632 = extract<23:16>(v7527)
  t633 = extract<15:8>(v7527)
  t634 = (0x4fc179a & extract<31:0>(v7594))
  t635 = (v7618 - v7611)
  t636 = ((extract<31:0>(v7634) + 0x27e0bcd) + zext<?>(v7643))
  t637 = (v7618 - v7658)
  t638 = (v7649 - (v7601 + zext<?>(v7667)))
  t639 = extract<63:56>(v7827)
  t640 = extract<55:48>(v7827)
  t641 = extract<47:40>(v7827)
  t642 = extract<39:32>(v7827)
  t643 = extract<31:24>(v7827)
  t644 = extract<23:16>(v7827)
  t645 = extract<15:8>(v7827)
  t646 = extract<63:56>(v8015)
  t647 = extract<55:48>(v8015)
  t648 = extract<47:40>(v8015)
  t649 = extract<39:32>(v8015)
  t650 = extract<31:24>(v8015)
  t651 = extract<23:16>(v8015)
  t652 = extract<15:8>(v8015)
  t653 = extract<7:0>(v8404)
  t654 = (0x2 * extract<7:0>(v8404))
  t655 = (0x3 * extract<7:0>(v8404))
  t656 = (0x4 * extract<7:0>(v8404))
  t657 = (0x5 * extract<7:0>(v8404))
  t658 = (0x6 * extract<7:0>(v8404))
  t659 = (0x7 * extract<7:0>(v8404))
  t660 = (0x8 * extract<7:0>(v8404))
  t661 = (0x9 * extract<7:0>(v8404))
  t662 = (0xa * extract<7:0>(v8404))
  t663 = (0xb * extract<7:0>(v8404))
  t664 = (0xc * extract<7:0>(v8404))
  t665 = (0xd * extract<7:0>(v8404))
  t666 = (0xe * extract<7:0>(v8404))
  t667 = (0xf * extract<7:0>(v8404))
  t668 = (0x10 * extract<7:0>(v8404))
  t669 = (0x11 * extract<7:0>(v8404))
  t670 = (0x12 * extract<7:0>(v8404))
  t671 = (0x13 * extract<7:0>(v8404))
  t672 = (0x14 * extract<7:0>(v8404))
  t673 = (0x15 * extract<7:0>(v8404))
  t674 = (0x16 * extract<7:0>(v8404))
  t675 = (0x17 * extract<7:0>(v8404))
  t676 = (0x18 * extract<7:0>(v8404))
  t677 = (0x19 * extract<7:0>(v8404))
  t678 = (0x1a * extract<7:0>(v8404))
  t679 = (0x1b * extract<7:0>(v8404))
  t680 = (0x1c * extract<7:0>(v8404))
  t681 = (0x1d * extract<7:0>(v8404))
  t682 = (0x1e * extract<7:0>(v8404))
  t683 = (0x1f * extract<7:0>(v8404))
  t684 = (0x20 * extract<7:0>(v8404))
  t685 = (0x21 * extract<7:0>(v8404))
  t686 = (0x22 * extract<7:0>(v8404))
  t687 = (0x23 * extract<7:0>(v8404))
  t688 = (0x24 * extract<7:0>(v8404))
  t689 = (0x25 * extract<7:0>(v8404))
  t690 = (0x26 * extract<7:0>(v8404))
  t691 = (0x27 * extract<7:0>(v8404))
  t692 = (0x28 * extract<7:0>(v8404))
  t693 = (0x29 * extract<7:0>(v8404))
  t694 = (0x2a * extract<7:0>(v8404))
  t695 = (0x2b * extract<7:0>(v8404))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f380d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e673ff: mov rbp, rsp
    rbp = v2809;

    // 0x141e67409: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2755;

    // 0x141e67411: mov rdx, qword ptr [r12 + 0x1b0]
    rdx = v2770;

    // 0x141e67437: seta bl
    rbx = t1;

    // 0x141e67478: add rcx, qword ptr [r12 + 0x120]
    rcx = t2;

    // 0x141e67487: mov rsi, rdx
    rsi = v2950;

    // 0x141e6748a: sub rsi, rcx
    rsi = t3;

    // 0x141e67497: add rax, rsi
    rax = t4;

    // 0x141e6749a: imul rax, rdi
    rax = v2964;

    // 0x141e6749e: add rax, rcx
    rax = t5;

    // 0x141e674af: mov rsi, r13
    rsi = v2831;

    // 0x141e674b9: mov rcx, rsi
    rcx = v3006;

    // 0x141e674c0: mov r8, rsi
    r8 = v3006;

    // 0x141e674d7: mov r10, r13
    r10 = v2831;

    // 0x141e674e1: mov rcx, r10
    rcx = v3053;

    // 0x141e674e8: mov rsi, r10
    rsi = v3053;

    // 0x141e67507: mov r10, r13
    r10 = v2831;

    // 0x141e67511: mov rcx, r10
    rcx = v3108;

    // 0x141e67518: mov r9, r10
    r9 = v3108;

    // 0x141e6752f: mov rbx, r13
    rbx = v2831;

    // 0x141e67539: mov rcx, rbx
    rcx = v3155;

    // 0x141e67540: mov r11, rbx
    r11 = v3155;

    // 0x141e67555: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x141e67567: mov rbx, rax
    rbx = v3199;

    // 0x141e67571: mov rcx, rbx
    rcx = v3212;

    // 0x141e67578: mov rdi, rbx
    rdi = v3212;

    // 0x141e6758c: mov r15, rax
    r15 = v3199;

    // 0x141e67596: mov rcx, r15
    rcx = v3252;

    // 0x141e675a1: mov r12, r15
    r12 = v3252;

    // 0x141e67635: mov rbx, rsi
    rbx = v3479;

    // 0x141e67649: mov r9, rax
    r9 = v3199;

    // 0x141e67653: mov rcx, r9
    rcx = v3505;

    // 0x141e6765a: mov r11, r9
    r11 = v3505;

    // 0x141e6767b: mov r14, rcx
    r14 = v3554;

    // 0x141e67696: mov rcx, rax
    rcx = v3583;

    // 0x141e6769d: mov r11, rax
    r11 = v3583;

    // 0x141e676d0: mov r10, rbx
    r10 = v3481;

    // 0x141e676e7: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2833;

    // 0x141e676ee: mov r14, qword ptr [rbp - 0x30]
    r14 = v2673;

    // 0x141e676f2: mov r9, qword ptr [r14 + 0xc0]
    r9 = v2390;

    // 0x141e676f9: mov rcx, rdx
    rcx = v2950;

    // 0x141e676ff: mov rsi, rcx
    rsi = v3710;

    // 0x141e67712: mov r11, qword ptr [rbp - 0x20]
    r11 = v2929;

    // 0x141e67716: imul rdi, r11
    rdi = v3730;

    // 0x141e67731: mov rdi, rbx
    rdi = v3695;

    // 0x141e67744: imul rsi, r11
    rsi = v3792;

    // 0x141e67748: mov rbx, r11
    rbx = v3738;

    // 0x141e67766: mov rsi, rdi
    rsi = v3780;

    // 0x141e6776c: mov rdi, qword ptr [r14 + 0xa8]
    rdi = v2315;

    // 0x141e6778d: imul rcx, rbx
    rcx = v3886;

    // 0x141e677a2: mov rdx, qword ptr [r14 + 0x30]
    rdx = v2050;

    // 0x141e677aa: sub rdx, rax
    rdx = t6;

    // 0x141e677bb: lea rax, [rdx + rbx]
    rax = t7;

    // 0x141e677c7: sub rbx, rax
    rbx = v3950;

    // 0x141e677d1: mov rax, qword ptr [r14 + 0x150]
    rax = v2403;

    // 0x141e677d8: add rax, rbx
    rax = t8;

    // 0x141e677fb: mov r9, rdx
    r9 = v4045;

    // 0x141e6780f: mov r10, rsi
    r10 = v3846;

    // 0x141e6782b: imul rdx, r9
    rdx = v4089;

    // 0x141e67839: mov rax, qword ptr [r14 + 0xf0]
    rax = v2406;

    // 0x141e67840: mov rsi, rax
    rsi = v4136;

    // 0x141e67843: mov r9, rax
    r9 = v4136;

    // 0x141e6785b: mov rax, rsi
    rax = v4153;

    // 0x141e67861: mov rdi, rax
    rdi = v4164;

    // 0x141e67864: mov rcx, rdx
    rcx = v4165;

    // 0x141e67897: mov rbx, r10
    rbx = v4069;

    // 0x141e6789a: add rax, rdi
    rax = v4169;

    // 0x141e678ce: mov rcx, rax
    rcx = v4217;

    // 0x141e678db: mov r11, rax
    r11 = v4217;

    // 0x141e67912: mov r15, rax
    r15 = v4217;

    // 0x141e6796c: mov rdx, rax
    rdx = v4552;

    // 0x141e67976: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4009;

    // 0x141e6799e: mov rdi, rcx
    rdi = v4602;

    // 0x141e679b5: mov rcx, r13
    rcx = v4629;

    // 0x141e679bc: mov rsi, r13
    rsi = v4629;

    // 0x141e679c6: imul rax, qword ptr [rbp - 8]
    rax = v4612;

    // 0x141e679d8: mov r9, rsi
    r9 = v4681;

    // 0x141e679db: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x141e679df: mov r11, qword ptr [rax + 0x158]
    r11 = v2059;

    // 0x141e679f0: mov rdi, r11
    rdi = v4692;

    // 0x141e679f3: xor rdi, rsi
    rdi = t9;

    // 0x141e679f6: imul rdi, rsi
    rdi = t10;

    // 0x141e679fa: mov rcx, rdi
    rcx = v4705;

    // 0x141e679fd: shr rcx, 0x3c
    rcx = t11;

    // 0x141e67a01: mov rax, rdi
    rax = v4705;

    // 0x141e67a04: shr rax, 0x20
    rax = t12;

    // 0x141e67a08: shr rax, cl
    rax = t13;

    // 0x141e67a19: xor rax, rdi
    rax = t14;

    // 0x141e67a1c: imul rax, rsi
    rax = t15;

    // 0x141e67a2a: mov rdi, r11
    rdi = v4692;

    // 0x141e67a2d: xor rdi, rsi
    rdi = t16;

    // 0x141e67a30: imul rdi, rsi
    rdi = t17;

    // 0x141e67a34: mov rcx, rdi
    rcx = v4778;

    // 0x141e67a37: shr rcx, 0x3c
    rcx = t18;

    // 0x141e67a3b: mov rdx, rdi
    rdx = v4778;

    // 0x141e67a3e: shr rdx, 0x20
    rdx = t19;

    // 0x141e67a42: shr rdx, cl
    rdx = t20;

    // 0x141e67a45: xor rdx, rdi
    rdx = t21;

    // 0x141e67a48: imul rdx, rsi
    rdx = t22;

    // 0x141e67a4c: xor rdx, rax
    rdx = t23;

    // 0x141e67a59: mov rdi, r11
    rdi = v4692;

    // 0x141e67a5c: xor rdi, rsi
    rdi = t24;

    // 0x141e67a5f: imul rdi, rsi
    rdi = t25;

    // 0x141e67a63: mov rcx, rdi
    rcx = v4836;

    // 0x141e67a66: shr rcx, 0x3c
    rcx = t26;

    // 0x141e67a6a: mov r8, rdi
    r8 = v4836;

    // 0x141e67a6d: shr r8, 0x20
    r8 = t27;

    // 0x141e67a71: shr r8, cl
    r8 = t28;

    // 0x141e67a7e: xor rcx, rdx
    rcx = t29;

    // 0x141e67a81: xor r8, rdi
    r8 = t30;

    // 0x141e67a84: imul r8, rsi
    r8 = t31;

    // 0x141e67a88: xor r8, rax
    r8 = t32;

    // 0x141e67a95: xor rdi, r8
    rdi = t33;

    // 0x141e67aad: mov r15, rbx
    r15 = v4215;

    // 0x141e67aca: sub rdx, rsi
    rdx = v4939;

    // 0x141e67acd: imul rdx, r8
    rdx = v4941;

    // 0x141e67ad1: or rdi, rcx
    rdi = t34;

    // 0x141e67ad4: sete dil
    rdi = t35;

    // 0x141e67ae2: mov r9, r11
    r9 = v4692;

    // 0x141e67ae5: xor r9, r8
    r9 = t36;

    // 0x141e67ae8: imul r9, r8
    r9 = t37;

    // 0x141e67aec: mov rcx, r9
    rcx = v4973;

    // 0x141e67aef: shr rcx, 0x3c
    rcx = t38;

    // 0x141e67af3: mov r10, r9
    r10 = v4973;

    // 0x141e67af6: shr r10, 0x20
    r10 = t39;

    // 0x141e67afa: shr r10, cl
    r10 = t40;

    // 0x141e67afd: xor r10, r9
    r10 = t41;

    // 0x141e67b00: imul r10, r8
    r10 = t42;

    // 0x141e67b04: and bl, dil
    rbx = t43;

    // 0x141e67b07: xor r10, rax
    r10 = t44;

    // 0x141e67b19: sete dil
    rdi = t45;

    // 0x141e67b1d: mov r9, rdi
    r9 = v5044;

    // 0x141e67b2a: mov r8, r11
    r8 = v4692;

    // 0x141e67b2d: xor r8, rdi
    r8 = t46;

    // 0x141e67b30: imul r8, rdi
    r8 = t47;

    // 0x141e67b34: mov rcx, r8
    rcx = v5059;

    // 0x141e67b37: shr rcx, 0x3c
    rcx = t48;

    // 0x141e67b3b: mov r10, r8
    r10 = v5059;

    // 0x141e67b3e: shr r10, 0x20
    r10 = t49;

    // 0x141e67b42: shr r10, cl
    r10 = t50;

    // 0x141e67b45: movzx ecx, bl
    rcx = t51;

    // 0x141e67b48: and r9d, ecx
    r9 = t52;

    // 0x141e67b52: xor r10, r8
    r10 = t53;

    // 0x141e67b55: imul r10, rdi
    r10 = t54;

    // 0x141e67b59: xor r10, rax
    r10 = t55;

    // 0x141e67b63: add rdx, rsi
    rdx = v4949;

    // 0x141e67b66: mov rax, r10
    rax = v5122;

    // 0x141e67b69: sub rax, rdx
    rax = t56;

    // 0x141e67b76: add rcx, rax
    rcx = t57;

    // 0x141e67b79: imul rcx, r9
    rcx = t58;

    // 0x141e67b7d: add rcx, rdx
    rcx = t59;

    // 0x141e67b80: mov r8, rcx
    r8 = v5172;

    // 0x141e67b8d: mov rsi, r11
    rsi = v4692;

    // 0x141e67b90: xor rsi, rdx
    rsi = t60;

    // 0x141e67b93: imul rsi, rdx
    rsi = t61;

    // 0x141e67b97: mov rcx, rsi
    rcx = v5193;

    // 0x141e67b9a: shr rcx, 0x3c
    rcx = t62;

    // 0x141e67b9e: mov rax, rsi
    rax = v5193;

    // 0x141e67ba1: shr rax, 0x20
    rax = t63;

    // 0x141e67ba5: shr rax, cl
    rax = t64;

    // 0x141e67bb2: mov r9, r11
    r9 = v4692;

    // 0x141e67bb5: xor r9, rdi
    r9 = t65;

    // 0x141e67bb8: imul r9, rdi
    r9 = t66;

    // 0x141e67bbc: mov rcx, r9
    rcx = v5233;

    // 0x141e67bbf: shr rcx, 0x3c
    rcx = t67;

    // 0x141e67bc3: mov r10, r9
    r10 = v5233;

    // 0x141e67bc6: shr r10, 0x20
    r10 = t68;

    // 0x141e67bca: shr r10, cl
    r10 = t69;

    // 0x141e67bcd: xor rax, rsi
    rax = t70;

    // 0x141e67bd0: imul rax, rdx
    rax = t71;

    // 0x141e67bd4: xor r10, r9
    r10 = t72;

    // 0x141e67bd7: imul r10, rdi
    r10 = t73;

    // 0x141e67bdb: xor r10, rax
    r10 = t74;

    // 0x141e67be8: xor rdx, r10
    rdx = t75;

    // 0x141e67bf5: mov rdi, r11
    rdi = v4692;

    // 0x141e67bf8: xor rdi, rsi
    rdi = t76;

    // 0x141e67bfb: imul rdi, rsi
    rdi = t77;

    // 0x141e67bff: mov rcx, rdi
    rcx = v5311;

    // 0x141e67c02: shr rcx, 0x3c
    rcx = t78;

    // 0x141e67c06: mov r9, rdi
    r9 = v5311;

    // 0x141e67c09: shr r9, 0x20
    r9 = t79;

    // 0x141e67c0d: shr r9, cl
    r9 = t80;

    // 0x141e67c10: xor r9, rdi
    r9 = t81;

    // 0x141e67c13: imul r9, rsi
    r9 = t82;

    // 0x141e67c17: xor r9, rax
    r9 = t83;

    // 0x141e67c24: xor rcx, r9
    rcx = t84;

    // 0x141e67c31: mov rdi, r15
    rdi = v4915;

    // 0x141e67c42: sub r9, r8
    r9 = t85;

    // 0x141e67c4d: imul r9, rsi
    r9 = v5393;

    // 0x141e67c51: mov rbx, r9
    rbx = v5414;

    // 0x141e67c54: or rcx, rdx
    rcx = t86;

    // 0x141e67c57: sete dl
    rdx = t87;

    // 0x141e67c64: mov r9, r11
    r9 = v4692;

    // 0x141e67c6e: xor r9, rsi
    r9 = t88;

    // 0x141e67c71: imul r9, rsi
    r9 = t89;

    // 0x141e67c75: mov rcx, r9
    rcx = v5451;

    // 0x141e67c78: shr rcx, 0x3c
    rcx = t90;

    // 0x141e67c7c: mov r10, r9
    r10 = v5451;

    // 0x141e67c7f: shr r10, 0x20
    r10 = t91;

    // 0x141e67c83: shr r10, cl
    r10 = t92;

    // 0x141e67c86: xor r10, r9
    r10 = t93;

    // 0x141e67c89: imul r10, rsi
    r10 = t94;

    // 0x141e67c8d: and dl, r14b
    rdx = t95;

    // 0x141e67c90: xor r10, rax
    r10 = t96;

    // 0x141e67ca5: sete sil
    rsi = t97;

    // 0x141e67ca9: movzx ecx, dl
    rcx = t98;

    // 0x141e67cac: and esi, ecx
    rsi = t99;

    // 0x141e67cae: mov r13, rsi
    r13 = v5524;

    // 0x141e67cc2: mov rsi, r11
    rsi = v4692;

    // 0x141e67cc5: xor rsi, rdx
    rsi = t100;

    // 0x141e67cc8: imul rsi, rdx
    rsi = t101;

    // 0x141e67ccc: mov rcx, rsi
    rcx = v5555;

    // 0x141e67ccf: shr rcx, 0x3c
    rcx = t102;

    // 0x141e67cd3: mov r9, rsi
    r9 = v5555;

    // 0x141e67cd6: shr r9, 0x20
    r9 = t103;

    // 0x141e67cda: shr r9, cl
    r9 = t104;

    // 0x141e67cdd: xor r9, rsi
    r9 = t105;

    // 0x141e67ce0: imul r9, rdx
    r9 = t106;

    // 0x141e67ce4: xor r9, rax
    r9 = t107;

    // 0x141e67cee: mov rax, r9
    rax = v5595;

    // 0x141e67cf1: sub rax, r8
    rax = t108;

    // 0x141e67cf4: sub rax, rbx
    rax = t109;

    // 0x141e67cf7: mov rdx, rbx
    rdx = v5418;

    // 0x141e67d08: add rbx, rax
    rbx = t110;

    // 0x141e67d0b: mov r14, qword ptr [rbp - 0x30]
    r14 = v2673;

    // 0x141e67d0f: mov r12, qword ptr [r14 + 0x88]
    r12 = v2058;

    // 0x141e67d20: mov r10, r12
    r10 = v5656;

    // 0x141e67d23: xor r10, rsi
    r10 = t111;

    // 0x141e67d26: imul r10, rsi
    r10 = t112;

    // 0x141e67d2a: mov rcx, r10
    rcx = v5669;

    // 0x141e67d2d: shr rcx, 0x3c
    rcx = t113;

    // 0x141e67d31: mov r9, r10
    r9 = v5669;

    // 0x141e67d34: shr r9, 0x20
    r9 = t114;

    // 0x141e67d38: shr r9, cl
    r9 = t115;

    // 0x141e67d45: mov r15, r12
    r15 = v5656;

    // 0x141e67d48: xor r15, r11
    r15 = t116;

    // 0x141e67d4b: imul r15, r11
    r15 = t117;

    // 0x141e67d4f: mov rcx, r15
    rcx = v5709;

    // 0x141e67d52: shr rcx, 0x3c
    rcx = t118;

    // 0x141e67d56: mov rax, r15
    rax = v5709;

    // 0x141e67d59: shr rax, 0x20
    rax = t119;

    // 0x141e67d5d: shr rax, cl
    rax = t120;

    // 0x141e67d60: xor r9, r10
    r9 = t121;

    // 0x141e67d63: imul r9, rsi
    r9 = t122;

    // 0x141e67d67: xor rax, r15
    rax = t123;

    // 0x141e67d6a: imul rax, r11
    rax = t124;

    // 0x141e67d6e: xor r9, rax
    r9 = t125;

    // 0x141e67d7b: xor rsi, r9
    rsi = t126;

    // 0x141e67d88: mov r10, r12
    r10 = v5656;

    // 0x141e67d8b: xor r10, r9
    r10 = t127;

    // 0x141e67d8e: imul r10, r9
    r10 = t128;

    // 0x141e67d92: mov rcx, r10
    rcx = v5787;

    // 0x141e67d95: shr rcx, 0x3c
    rcx = t129;

    // 0x141e67d99: mov r11, r10
    r11 = v5787;

    // 0x141e67d9c: shr r11, 0x20
    r11 = t130;

    // 0x141e67da0: shr r11, cl
    r11 = t131;

    // 0x141e67da3: xor r11, r10
    r11 = t132;

    // 0x141e67da6: imul r11, r9
    r11 = t133;

    // 0x141e67daa: xor r11, rax
    r11 = t134;

    // 0x141e67db7: xor r9, r11
    r9 = t135;

    // 0x141e67dc4: mov r11, r12
    r11 = v5656;

    // 0x141e67dcb: xor r11, r10
    r11 = t136;

    // 0x141e67dce: imul r11, r10
    r11 = t137;

    // 0x141e67dd2: mov rcx, r11
    rcx = v5865;

    // 0x141e67dd5: shr rcx, 0x3c
    rcx = t138;

    // 0x141e67dd9: mov r15, r11
    r15 = v5865;

    // 0x141e67ddc: shr r15, 0x20
    r15 = t139;

    // 0x141e67de0: shr r15, cl
    r15 = t140;

    // 0x141e67de3: or r9, rsi
    r9 = t141;

    // 0x141e67de6: xor r15, r11
    r15 = t142;

    // 0x141e67de9: imul r15, r10
    r15 = t143;

    // 0x141e67ded: xor r15, rax
    r15 = t144;

    // 0x141e67dfa: xor rcx, r15
    rcx = t145;

    // 0x141e67dfd: imul rbx, r13
    rbx = t146;

    // 0x141e67e01: mov r8, qword ptr [rbp - 8]
    r8 = v4045;

    // 0x141e67e0b: lea rdi, [rdx + rbx]
    rdi = t147;

    // 0x141e67e0f: mov r11, qword ptr [rbp - 0x48]
    r11 = v5180;

    // 0x141e67e13: add rdi, r11
    rdi = t148;

    // 0x141e67e20: sub r15, rdi
    r15 = t149;

    // 0x141e67e2b: imul r15, rsi
    r15 = v5957;

    // 0x141e67e32: or rcx, r9
    rcx = t150;

    // 0x141e67e35: mov rcx, r14
    rcx = v5654;

    // 0x141e67e38: mov rsi, qword ptr [r14]
    rsi = v2710;

    // 0x141e67e42: mov r14, qword ptr [r14 + 8]
    r14 = v2048;

    // 0x141e67e46: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x141e67e51: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x141e67e5f: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x141e67e6d: mov rdx, qword ptr [rcx + 0x198]
    rdx = v2729;

    // 0x141e67e85: mov r9, qword ptr [rbp - 0x78]
    r9 = v2976;

    // 0x141e67e9b: mov r9, qword ptr [rbp - 0x50]
    r9 = v3752;

    // 0x141e67ea3: sete r10b
    r10 = t151;

    // 0x141e67ea7: mov rdx, r10
    rdx = v6088;

    // 0x141e67eb4: mov r10, r12
    r10 = v5656;

    // 0x141e67eb7: xor r10, r9
    r10 = t152;

    // 0x141e67eba: imul r10, r9
    r10 = t153;

    // 0x141e67ebe: mov rcx, r10
    rcx = v6103;

    // 0x141e67ec1: shr rcx, 0x3c
    rcx = t154;

    // 0x141e67ec5: mov r12, r10
    r12 = v6103;

    // 0x141e67ec8: shr r12, 0x20
    r12 = t155;

    // 0x141e67ecc: shr r12, cl
    r12 = t156;

    // 0x141e67ecf: and edx, r8d
    rdx = t157;

    // 0x141e67ed2: xor r12, r10
    r12 = t158;

    // 0x141e67ed5: imul r12, r9
    r12 = t159;

    // 0x141e67ed9: xor r12, rax
    r12 = t160;

    // 0x141e67edc: sub r12, r11
    r12 = t161;

    // 0x141e67edf: sub r12, qword ptr [rbp - 0x38]
    r12 = t162;

    // 0x141e67ee3: sub r12, rbx
    r12 = t163;

    // 0x141e67ee6: sub r12, r15
    r12 = t164;

    // 0x141e67ef3: add rax, r12
    rax = t165;

    // 0x141e67ef6: add rdi, rsi
    rdi = t166;

    // 0x141e67ef9: add rdi, r15
    rdi = t167;

    // 0x141e67efc: imul rax, rdx
    rax = t168;

    // 0x141e67f00: mov r8, rdx
    r8 = v6133;

    // 0x141e67f07: add rdi, rax
    rdi = t169;

    // 0x141e67f0e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2833;

    // 0x141e67f1c: or rsi, qword ptr [rbp - 0x88]
    rsi = v2909;

    // 0x141e67f25: mov r9, rdx
    r9 = v6252;

    // 0x141e67f2e: mov rax, r13
    rax = v6086;

    // 0x141e67f34: sub r14, rax
    r14 = v6011;

    // 0x141e67f37: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5093;

    // 0x141e67f3e: mov rcx, rdx
    rcx = v6310;

    // 0x141e67f41: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5524;

    // 0x141e67f48: or rcx, r10
    rcx = t170;

    // 0x141e67f4f: or rsi, rcx
    rsi = v6316;

    // 0x141e67f59: mov rcx, rsi
    rcx = v6334;

    // 0x141e67f5c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5401;

    // 0x141e67f60: or rcx, rbx
    rcx = t171;

    // 0x141e67f63: imul rcx, r14
    rcx = t172;

    // 0x141e67f67: mov rsi, rdx
    rsi = v6310;

    // 0x141e67f6a: mov r15, rdx
    r15 = v6310;

    // 0x141e67f6d: mov r14, qword ptr [rbp - 0x40]
    r14 = v5656;

    // 0x141e67f71: imul rsi, r14
    rsi = t173;

    // 0x141e67f7f: imul rdx, rsi
    rdx = t174;

    // 0x141e67f83: add rdx, r14
    rdx = t175;

    // 0x141e67f93: sub rdi, r14
    rdi = t176;

    // 0x141e67f96: sub r14, rax
    r14 = v6371;

    // 0x141e67f99: add rax, rcx
    rax = v6363;

    // 0x141e67f9c: sub r14, rcx
    r14 = t177;

    // 0x141e67f9f: or r8, qword ptr [rbp - 0x18]
    r8 = t178;

    // 0x141e67fa3: imul r14, r8
    r14 = t179;

    // 0x141e67fa7: mov r12, r8
    r12 = v6432;

    // 0x141e67faa: add r14, rax
    r14 = t180;

    // 0x141e67fbb: imul rax, qword ptr [rbp - 0x68]
    rax = t181;

    // 0x141e67fc0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3969;

    // 0x141e67fc7: add rax, r11
    rax = t182;

    // 0x141e67fca: add r11, qword ptr [rbp - 0x58]
    r11 = t183;

    // 0x141e67fce: mov r8, qword ptr [rbp - 0x70]
    r8 = v3900;

    // 0x141e67fd2: mov r9, qword ptr [rbp - 0x108]
    r9 = v3990;

    // 0x141e67fd9: sub r9, r8
    r9 = t184;

    // 0x141e67fdc: sub rax, r8
    rax = t185;

    // 0x141e67fdf: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3954;

    // 0x141e67fe3: add rcx, r8
    rcx = v6488;

    // 0x141e67fe6: imul r9, qword ptr [rbp - 0xb0]
    r9 = v6492;

    // 0x141e67fee: sub rax, r9
    rax = t186;

    // 0x141e67ff1: sub r11, r9
    r11 = t187;

    // 0x141e67ff4: add rcx, r9
    rcx = t188;

    // 0x141e67ff7: mov r8, rcx
    r8 = v6538;

    // 0x141e68004: imul r9, rsi
    r9 = t189;

    // 0x141e68012: add rcx, rdi
    rcx = t190;

    // 0x141e68015: mov rsi, r10
    rsi = v6314;

    // 0x141e68018: or rsi, rbx
    rsi = t191;

    // 0x141e6801b: add rcx, r9
    rcx = t192;

    // 0x141e6801e: imul rcx, rsi
    rcx = t193;

    // 0x141e68022: or rsi, r15
    rsi = t194;

    // 0x141e68029: imul rax, rsi
    rax = t195;

    // 0x141e6802d: sub r11, rax
    r11 = t196;

    // 0x141e68030: add r8, rax
    r8 = t197;

    // 0x141e6803d: add rax, r8
    rax = t198;

    // 0x141e68044: imul r11, r12
    r11 = t199;

    // 0x141e68048: add rax, r11
    rax = t200;

    // 0x141e6804f: add rdx, rcx
    rdx = t201;

    // 0x141e68052: sub r9, rcx
    r9 = t202;

    // 0x141e68055: imul r9, r12
    r9 = t203;

    // 0x141e68059: add r9, rdx
    r9 = t204;

    // 0x141e68063: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6013;

    // 0x141e6806a: or eax, r14d
    rax = t205;

    // 0x141e6806d: lea r10d, [r14 + r13]
    r10 = t206;

    // 0x141e68071: mov ecx, r10d
    rcx = t206;

    // 0x141e68085: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6026;

    // 0x141e6808c: sub r11, r12
    r11 = t207;

    // 0x141e68099: add r11, rax
    r11 = t208;

    // 0x141e6809c: mov rax, qword ptr [rbp - 0x98]
    rax = v3675;

    // 0x141e680b0: mov edi, r14d
    rdi = t209;

    // 0x141e680b3: and edi, ebx
    rdi = t210;

    // 0x141e680b5: and ecx, ebx
    rcx = t211;

    // 0x141e680ba: mov rsi, r13
    rsi = v6086;

    // 0x141e680c1: mov r15, r14
    r15 = v6708;

    // 0x141e680c4: shr r15, 0x1a
    r15 = t212;

    // 0x141e680c8: mov r9d, r15d
    r9 = t213;

    // 0x141e680cb: and r9d, ebx
    r9 = t214;

    // 0x141e680ce: lea r8d, [rsi + r15]
    r8 = t215;

    // 0x141e680d2: or r15d, esi
    r15 = t216;

    // 0x141e680e1: seta dil
    rdi = t217;

    // 0x141e680e5: add r8d, edx
    r8 = t215;

    // 0x141e680e8: mov ecx, r8d
    rcx = t215;

    // 0x141e680eb: and ecx, ebx
    rcx = t218;

    // 0x141e680f0: sub r8d, edi
    r8 = t219;

    // 0x141e680f3: and ebx, r8d
    rbx = t220;

    // 0x141e680f6: shl r8, 0x1a
    r8 = t221;

    // 0x141e680fa: or r10, r8
    r10 = v6922;

    // 0x141e68101: shr r14, 0x34
    r14 = t222;

    // 0x141e68108: or r8d, r14d
    r8 = t223;

    // 0x141e68136: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3825;

    // 0x141e68142: seta al
    rax = t224;

    // 0x141e6814f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4117;

    // 0x141e68156: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4662;

    // 0x141e68161: add r15d, edi
    r15 = t225;

    // 0x141e68164: neg r15d
    r15 = t226;

    // 0x141e68170: sete cl
    rcx = t227;

    // 0x141e68173: and ecx, edi
    rcx = t228;

    // 0x141e68175: or ecx, eax
    rcx = t229;

    // 0x141e68177: add ecx, r8d
    rcx = t230;

    // 0x141e6817a: add r13d, r14d
    r13 = t231;

    // 0x141e6817d: add r13d, r9d
    r13 = t231;

    // 0x141e68180: sub r13d, ecx
    r13 = t232;

    // 0x141e6818d: and rax, r10
    rax = t233;

    // 0x141e68190: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6762;

    // 0x141e68194: add r12, rcx
    r12 = v6733;

    // 0x141e68197: sub rax, r12
    rax = t234;

    // 0x141e681a4: add rax, rdx
    rax = t235;

    // 0x141e681a7: shl r13, 0x34
    r13 = t236;

    // 0x141e681ab: add rax, r13
    rax = t237;

    // 0x141e681ae: sub r11, rcx
    r11 = v6752;

    // 0x141e681b1: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4921;

    // 0x141e681b8: imul rax, r14
    rax = v7195;

    // 0x141e681bc: mov r15, qword ptr [rbp - 0x10]
    r15 = v5401;

    // 0x141e681c0: mov rdi, r15
    rdi = v7217;

    // 0x141e681c7: or rdi, qword ptr [rbp - 8]
    rdi = t238;

    // 0x141e681cb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6316;

    // 0x141e681cf: mov rcx, rbx
    rcx = v7235;

    // 0x141e681d2: or rcx, rdi
    rcx = t239;

    // 0x141e681d5: sub r11, rax
    r11 = t240;

    // 0x141e681d8: imul r11, rcx
    r11 = t241;

    // 0x141e681dc: add rax, r12
    rax = t242;

    // 0x141e681e9: add rcx, rax
    rcx = t243;

    // 0x141e681ec: add rcx, r11
    rcx = t244;

    // 0x141e681ef: mov r9, qword ptr [rbp - 0x140]
    r9 = v3199;

    // 0x141e681f6: mov r10, qword ptr [rbp - 0x128]
    r10 = v4136;

    // 0x141e68202: mov rax, qword ptr [rbp - 0x138]
    rax = v3632;

    // 0x141e6821a: mov rax, qword ptr [rbp - 0x50]
    rax = v6233;

    // 0x141e6821e: lea rax, [rdx + rax + 0x1ac1d]
    rax = t245;

    // 0x141e6822d: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x141e68235: mov rax, qword ptr [rbp - 0x40]
    rax = v6445;

    // 0x141e6823e: mov rax, qword ptr [rbp - 0x68]
    rax = v6648;

    // 0x141e68247: mov rax, qword ptr [rbp - 0x60]
    rax = v6687;

    // 0x141e6825f: mov r8, qword ptr [rbp - 0x160]
    r8 = v3358;

    // 0x141e68269: mov rcx, r15
    rcx = v7217;

    // 0x141e6826f: mov r15, r14
    r15 = v7211;

    // 0x141e68272: or rcx, qword ptr [rbp - 0x168]
    rcx = v7405;

    // 0x141e68280: or rcx, qword ptr [rbp - 0x150]
    rcx = v7421;

    // 0x141e68287: or rcx, r8
    rcx = v7428;

    // 0x141e6828a: or rcx, rbx
    rcx = t246;

    // 0x141e6828d: imul rcx, r10
    rcx = t247;

    // 0x141e68291: mov r8, qword ptr [rbp - 0x118]
    r8 = v4552;

    // 0x141e6829b: sub r8, rcx
    r8 = t248;

    // 0x141e6829e: mov r14, qword ptr [rbp - 0x38]
    r14 = v6443;

    // 0x141e682a2: imul r8, r14
    r8 = t249;

    // 0x141e682a6: add r8, rcx
    r8 = t250;

    // 0x141e682a9: add r8, r9
    r8 = t251;

    // 0x141e682b4: or rdi, qword ptr [rbp - 0x88]
    rdi = t252;

    // 0x141e682bb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4692;

    // 0x141e682c2: mov rax, qword ptr [rbp - 0x78]
    rax = v6069;

    // 0x141e682c6: sub rcx, rax
    rcx = v7511;

    // 0x141e682c9: imul rdi, rcx
    rdi = t253;

    // 0x141e682cd: add rdi, rax
    rdi = v7523;

    // 0x141e682d8: mov r10, qword ptr [rbp - 0xd0]
    r10 = v6052;

    // 0x141e682df: mov rsi, r10
    rsi = v7546;

    // 0x141e682e2: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6039;

    // 0x141e682e9: and rsi, r11
    rsi = t254;

    // 0x141e682ec: add rsi, rsi
    rsi = t255;

    // 0x141e682ef: lea rcx, [r10 + r11]
    rcx = t256;

    // 0x141e682f3: mov rdi, rcx
    rdi = v7567;

    // 0x141e682f6: sub rcx, rsi
    rcx = t257;

    // 0x141e682f9: mov r8, r10
    r8 = v7546;

    // 0x141e682fc: mov r9, r10
    r9 = v7546;

    // 0x141e682ff: mov r13, r10
    r13 = v7546;

    // 0x141e68306: mov rsi, r11
    rsi = v7550;

    // 0x141e68309: shr rsi, 0x21
    rsi = t258;

    // 0x141e6830d: and r13d, esi
    r13 = t259;

    // 0x141e6831d: and rdi, r10
    rdi = t260;

    // 0x141e68324: mov rsi, r11
    rsi = v7550;

    // 0x141e68327: shr rsi, 0x22
    rsi = t261;

    // 0x141e6832e: adc esi, r9d
    rsi = t262;

    // 0x141e68331: and rcx, r10
    rcx = t263;

    // 0x141e68337: sbb esi, r13d
    rsi = t264;

    // 0x141e6833a: shl rsi, 0x22
    rsi = t265;

    // 0x141e6833e: or rsi, rcx
    rsi = t266;

    // 0x141e6834b: imul rcx, r11
    rcx = t267;

    // 0x141e6834f: mov rdi, r11
    rdi = v7550;

    // 0x141e68352: sub rdi, rsi
    rdi = t268;

    // 0x141e68355: mov r11, qword ptr [rbp - 0x98]
    r11 = v3675;

    // 0x141e68360: add rdi, rsi
    rdi = v7689;

    // 0x141e68363: mov rax, qword ptr [rbp - 0x80]
    rax = v7034;

    // 0x141e68367: sub rax, rdi
    rax = t269;

    // 0x141e6836a: imul rax, r15
    rax = v7728;

    // 0x141e6836e: sub rcx, rdi
    rcx = t270;

    // 0x141e6837b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2833;

    // 0x141e68382: sub rsi, rdi
    rsi = t271;

    // 0x141e68385: add rdi, rax
    rdi = t272;

    // 0x141e68388: sub rcx, rax
    rcx = t273;

    // 0x141e6838b: sub rsi, rax
    rsi = t274;

    // 0x141e6838e: mov rax, qword ptr [rbp - 0x70]
    rax = v6585;

    // 0x141e68392: imul rcx, rax
    rcx = t275;

    // 0x141e68396: add rdi, rcx
    rdi = t276;

    // 0x141e68399: sub rsi, rcx
    rsi = t277;

    // 0x141e683a6: add rcx, rsi
    rcx = t278;

    // 0x141e683a9: imul rcx, r14
    rcx = t279;

    // 0x141e683ad: add rcx, rdi
    rcx = t280;

    // 0x141e683d6: add rdi, qword ptr [rbp - 0x110]
    rdi = t281;

    // 0x141e683ee: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5998;

    // 0x141e683f5: mov r8, r13
    r8 = v7887;

    // 0x141e683fb: sub r8, rsi
    r8 = v7891;

    // 0x141e683fe: add rdi, r8
    rdi = t282;

    // 0x141e68401: imul rdi, qword ptr [rbp - 0xa0]
    rdi = t283;

    // 0x141e68409: mov r9, r8
    r9 = v7899;

    // 0x141e6840c: sub r9, rdi
    r9 = t284;

    // 0x141e68419: add r10, r9
    r10 = t285;

    // 0x141e6841c: imul r10, qword ptr [rbp - 0x10]
    r10 = v7931;

    // 0x141e68421: add r8, qword ptr [rbp - 0xf8]
    r8 = t286;

    // 0x141e68428: sub r8, rdi
    r8 = t287;

    // 0x141e6842b: sub r8, r10
    r8 = t288;

    // 0x141e68438: add r9, r8
    r9 = t289;

    // 0x141e6843b: imul r9, qword ptr [rbp - 0xa8]
    r9 = t290;

    // 0x141e68443: add rsi, rcx
    rsi = v7855;

    // 0x141e68446: add rsi, rdi
    rsi = t291;

    // 0x141e68449: add rsi, r10
    rsi = t292;

    // 0x141e68456: add rcx, rsi
    rcx = t293;

    // 0x141e68459: add rcx, r9
    rcx = t294;

    // 0x141e68471: mov r8, qword ptr [rbp - 0x20]
    r8 = v4009;

    // 0x141e68475: mov rsi, r8
    rsi = v8043;

    // 0x141e68488: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3706;

    // 0x141e684a3: add rsi, rdi
    rsi = v8077;

    // 0x141e684a6: mov rdi, r8
    rdi = v8043;

    // 0x141e684e2: add r8, rcx
    r8 = v8148;

    // 0x141e68518: add rcx, rsi
    rcx = v8208;

    // 0x141e6851b: imul rcx, r15
    rcx = v8210;

    // 0x141e6852f: imul rdi, rax
    rdi = t295;

    // 0x141e68533: sub rsi, rdi
    rsi = t296;

    // 0x141e68540: add r8, rsi
    r8 = t297;

    // 0x141e68543: imul r8, qword ptr [rbp - 0x18]
    r8 = v8254;

    // 0x141e68548: sub rsi, r8
    rsi = t298;

    // 0x141e68555: add r9, rsi
    r9 = t299;

    // 0x141e68558: imul r9, qword ptr [rbp - 8]
    r9 = t300;

    // 0x141e6855d: add rdx, r10
    rdx = v8065;

    // 0x141e68563: add rdx, rdi
    rdx = t301;

    // 0x141e68566: add rdx, r8
    rdx = t302;

    // 0x141e68569: add rdx, r9
    rdx = t303;

    // 0x141e68576: add rcx, rdx
    rcx = t304;

    // 0x141e68579: add rcx, qword ptr [rbp - 0x90]
    rcx = t305;

    // 0x141e68587: pop rbp
    rbp = v2057;

    // 0x14046aa9e: mov rsp, r12
    rsp = v7329;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7342;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7355;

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
    rsi = v7368;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7276;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7485;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7527;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7827;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046aaae: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t306;
    *(uint8_t*)0x7fff001fee4e = t307;
    *(uint8_t*)0x7fff001fee4d = t308;
    *(uint8_t*)0x7fff001fee4c = t309;
    *(uint8_t*)0x7fff001fee4b = t310;
    *(uint8_t*)0x7fff001fee4a = t311;
    *(uint8_t*)0x7fff001fee49 = t312;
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
    *(uint8_t*)0x7fff001fee77 = t313;
    *(uint8_t*)0x7fff001fee76 = t314;
    *(uint8_t*)0x7fff001fee75 = t315;
    *(uint8_t*)0x7fff001fee74 = t316;
    *(uint8_t*)0x7fff001fee73 = t317;
    *(uint8_t*)0x7fff001fee72 = t318;
    *(uint8_t*)0x7fff001fee71 = t319;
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
    *(uint8_t*)0x7fff001fee97 = t320;
    *(uint8_t*)0x7fff001fee96 = t321;
    *(uint8_t*)0x7fff001fee95 = t322;
    *(uint8_t*)0x7fff001fee94 = t323;
    *(uint8_t*)0x7fff001fee93 = t324;
    *(uint8_t*)0x7fff001fee92 = t325;
    *(uint8_t*)0x7fff001fee91 = t326;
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
    *(uint8_t*)0x7fff001feecf = t327;
    *(uint8_t*)0x7fff001feece = t328;
    *(uint8_t*)0x7fff001feecd = t329;
    *(uint8_t*)0x7fff001feecc = t330;
    *(uint8_t*)0x7fff001feecb = t331;
    *(uint8_t*)0x7fff001feeca = t332;
    *(uint8_t*)0x7fff001feec9 = t333;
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
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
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
    *(uint8_t*)0x7fff001fef2f = t341;
    *(uint8_t*)0x7fff001fef2e = t342;
    *(uint8_t*)0x7fff001fef2d = t343;
    *(uint8_t*)0x7fff001fef2c = t344;
    *(uint8_t*)0x7fff001fef2b = t345;
    *(uint8_t*)0x7fff001fef2a = t346;
    *(uint8_t*)0x7fff001fef29 = t347;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t348;
    *(uint8_t*)0x7fff001fef3e = t349;
    *(uint8_t*)0x7fff001fef3d = t350;
    *(uint8_t*)0x7fff001fef3c = t351;
    *(uint8_t*)0x7fff001fef3b = t352;
    *(uint8_t*)0x7fff001fef3a = t353;
    *(uint8_t*)0x7fff001fef39 = t354;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t355;
    *(uint8_t*)0x7fff001fef46 = t356;
    *(uint8_t*)0x7fff001fef45 = t357;
    *(uint8_t*)0x7fff001fef44 = t358;
    *(uint8_t*)0x7fff001fef43 = t359;
    *(uint8_t*)0x7fff001fef42 = t360;
    *(uint8_t*)0x7fff001fef41 = t361;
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
    *(uint8_t*)0x7fff001fef67 = t362;
    *(uint8_t*)0x7fff001fef66 = t363;
    *(uint8_t*)0x7fff001fef65 = t364;
    *(uint8_t*)0x7fff001fef64 = t365;
    *(uint8_t*)0x7fff001fef63 = t366;
    *(uint8_t*)0x7fff001fef62 = t367;
    *(uint8_t*)0x7fff001fef61 = t368;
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
    *(uint8_t*)0x7fff001fef97 = t369;
    *(uint8_t*)0x7fff001fef96 = t370;
    *(uint8_t*)0x7fff001fef95 = t371;
    *(uint8_t*)0x7fff001fef94 = t372;
    *(uint8_t*)0x7fff001fef93 = t373;
    *(uint8_t*)0x7fff001fef92 = t374;
    *(uint8_t*)0x7fff001fef91 = t375;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t376;
    *(uint8_t*)0x7fff001fef9e = t377;
    *(uint8_t*)0x7fff001fef9d = t378;
    *(uint8_t*)0x7fff001fef9c = t379;
    *(uint8_t*)0x7fff001fef9b = t380;
    *(uint8_t*)0x7fff001fef9a = t381;
    *(uint8_t*)0x7fff001fef99 = t382;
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
    *(uint8_t*)0x7fff001fefb7 = t383;
    *(uint8_t*)0x7fff001fefb6 = t384;
    *(uint8_t*)0x7fff001fefb5 = t385;
    *(uint8_t*)0x7fff001fefb4 = t386;
    *(uint8_t*)0x7fff001fefb3 = t387;
    *(uint8_t*)0x7fff001fefb2 = t388;
    *(uint8_t*)0x7fff001fefb1 = t389;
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

    // 0x140411177: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f381e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f382c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400f383e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1400f3850: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1400f3865: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141e673fe: push rbp
    *(uint8_t*)0x7fff001fee37 = t362;
    *(uint8_t*)0x7fff001fee36 = t363;
    *(uint8_t*)0x7fff001fee35 = t364;
    *(uint8_t*)0x7fff001fee34 = t365;
    *(uint8_t*)0x7fff001fee33 = t366;
    *(uint8_t*)0x7fff001fee32 = t367;
    *(uint8_t*)0x7fff001fee31 = t368;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e67419: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xe2;
    *(uint8_t*)0x7fff001fee0e = 0x92;
    *(uint8_t*)0x7fff001fee0d = 0x2b;
    *(uint8_t*)0x7fff001fee0c = 0xc5;
    *(uint8_t*)0x7fff001fee0b = 0x44;
    *(uint8_t*)0x7fff001fee0a = 0xdd;
    *(uint8_t*)0x7fff001fee09 = 0x4b;
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x141e67434: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4b840e378c5d7236;

    // 0x141e67449: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x89543ffb712c5ab2;

    // 0x141e67450: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x141e6745d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x89543ffb712c5ab1;

    // 0x141e67468: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2909;

    // 0x141e67474: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2929;

    // 0x141e674a1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t390;
    *(uint8_t*)0x7fff001fedbe = t391;
    *(uint8_t*)0x7fff001fedbd = t392;
    *(uint8_t*)0x7fff001fedbc = t393;
    *(uint8_t*)0x7fff001fedbb = t394;
    *(uint8_t*)0x7fff001fedba = t395;
    *(uint8_t*)0x7fff001fedb9 = t396;
    *(uint64_t*)0x7fff001fedb8 = v2976;

    // 0x141e6759d: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x141e675d7: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3358;

    // 0x141e675f0: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3387;

    // 0x141e67609: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3416;

    // 0x141e67622: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3445;

    // 0x141e67642: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x5e;
    *(uint8_t*)0x7fff001fecf6 = 0x7f;
    *(uint8_t*)0x7fff001fecf5 = 0xa1;
    *(uint8_t*)0x7fff001fecf4 = 0x49;
    *(uint8_t*)0x7fff001fecf3 = 0x33;
    *(uint8_t*)0x7fff001fecf2 = 0xea;
    *(uint8_t*)0x7fff001fecf1 = 0x38;
    *(uint64_t*)0x7fff001fecf0 = v3199;

    // 0x141e6767e: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3554;

    // 0x141e676be: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x2d;
    *(uint8_t*)0x7fff001fecfe = 0xd5;
    *(uint8_t*)0x7fff001fecfd = 0xca;
    *(uint8_t*)0x7fff001fecfc = 0xa5;
    *(uint8_t*)0x7fff001fecfb = 0x22;
    *(uint8_t*)0x7fff001fecfa = 0xcb;
    *(uint8_t*)0x7fff001fecf9 = 0x3;
    *(uint64_t*)0x7fff001fecf8 = v3632;

    // 0x141e676d6: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3675;

    // 0x141e67720: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3752;

    // 0x141e6774e: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3706;

    // 0x141e67758: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3825;

    // 0x141e67776: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v3855;

    // 0x141e6779e: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3900;

    // 0x141e677a6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t397;
    *(uint8_t*)0x7fff001fedce = t398;
    *(uint8_t*)0x7fff001fedcd = t399;
    *(uint8_t*)0x7fff001fedcc = t400;
    *(uint8_t*)0x7fff001fedcb = t401;
    *(uint8_t*)0x7fff001fedca = t402;
    *(uint8_t*)0x7fff001fedc9 = t403;
    *(uint64_t*)0x7fff001fedc8 = v3918;

    // 0x141e677ad: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t404;
    *(uint8_t*)0x7fff001fedde = t405;
    *(uint8_t*)0x7fff001feddd = t406;
    *(uint8_t*)0x7fff001feddc = t407;
    *(uint8_t*)0x7fff001feddb = t408;
    *(uint8_t*)0x7fff001fedda = t409;
    *(uint8_t*)0x7fff001fedd9 = t410;
    *(uint64_t*)0x7fff001fedd8 = v3931;

    // 0x141e677c3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3954;

    // 0x141e677ca: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0xac;
    *(uint8_t*)0x7fff001fed46 = 0xcc;
    *(uint8_t*)0x7fff001fed45 = 0x37;
    *(uint8_t*)0x7fff001fed44 = 0xa8;
    *(uint8_t*)0x7fff001fed43 = 0xda;
    *(uint8_t*)0x7fff001fed42 = 0x75;
    *(uint8_t*)0x7fff001fed41 = 0x78;
    *(uint64_t*)0x7fff001fed40 = v3969;

    // 0x141e677db: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t411;
    *(uint8_t*)0x7fff001fed2e = t412;
    *(uint8_t*)0x7fff001fed2d = t413;
    *(uint8_t*)0x7fff001fed2c = t414;
    *(uint8_t*)0x7fff001fed2b = t415;
    *(uint8_t*)0x7fff001fed2a = t416;
    *(uint8_t*)0x7fff001fed29 = t417;
    *(uint64_t*)0x7fff001fed28 = v3990;

    // 0x141e677e5: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xfe;
    *(uint8_t*)0x7fff001fee13 = 0xbf;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xc2;
    *(uint64_t*)0x7fff001fee10 = v4009;

    // 0x141e677f5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2e8990f8eb88fdc;

    // 0x141e677fe: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4045;

    // 0x141e67832: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x34;
    *(uint8_t*)0x7fff001fed16 = 0x14;
    *(uint8_t*)0x7fff001fed15 = 0x26;
    *(uint8_t*)0x7fff001fed14 = 0x79;
    *(uint8_t*)0x7fff001fed13 = 0xe;
    *(uint8_t*)0x7fff001fed12 = 0x68;
    *(uint8_t*)0x7fff001fed11 = 0x7a;
    *(uint64_t*)0x7fff001fed10 = v4117;

    // 0x141e67846: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4136;

    // 0x141e678ec: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e678f3: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x5a6aa0;

    // 0x141e6792f: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e67949: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xa7aaa;

    // 0x141e6796f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xc3;
    *(uint8_t*)0x7fff001fed1e = 0x2;
    *(uint8_t*)0x7fff001fed1d = 0xc5;
    *(uint8_t*)0x7fff001fed1c = 0x3d;
    *(uint8_t*)0x7fff001fed1b = 0x55;
    *(uint8_t*)0x7fff001fed1a = 0x5a;
    *(uint8_t*)0x7fff001fed19 = 0x6a;
    *(uint64_t*)0x7fff001fed18 = v4552;

    // 0x141e679ce: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xc3;
    *(uint8_t*)0x7fff001fed36 = 0x2;
    *(uint8_t*)0x7fff001fed35 = 0xc5;
    *(uint8_t*)0x7fff001fed34 = 0x3d;
    *(uint8_t*)0x7fff001fed33 = 0x55;
    *(uint8_t*)0x7fff001fed32 = 0x5a;
    *(uint8_t*)0x7fff001fed31 = 0x6a;
    *(uint64_t*)0x7fff001fed30 = v4662;

    // 0x141e67a12: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x9d;
    *(uint8_t*)0x7fff001fed06 = 0x74;
    *(uint8_t*)0x7fff001fed05 = 0x93;
    *(uint8_t*)0x7fff001fed04 = 0xf2;
    *(uint8_t*)0x7fff001fed03 = 0x61;
    *(uint8_t*)0x7fff001fed02 = 0x29;
    *(uint8_t*)0x7fff001fed01 = 0x99;
    *(uint64_t*)0x7fff001fed00 = v4738;

    // 0x141e67ab9: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4921;

    // 0x141e67b16: cmp r10, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x141e67b45: movzx ecx, bl
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x141e67b48: and r9d, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x141e67b4b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t422;
    *(uint8_t*)0x7fff001fed96 = t423;
    *(uint8_t*)0x7fff001fed95 = t424;
    *(uint8_t*)0x7fff001fed94 = t425;
    *(uint8_t*)0x7fff001fed93 = t426;
    *(uint8_t*)0x7fff001fed92 = t427;
    *(uint8_t*)0x7fff001fed91 = t428;
    *(uint64_t*)0x7fff001fed90 = v5093;

    // 0x141e67b5c: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t429;
    *(uint8_t*)0x7fff001fed26 = t430;
    *(uint8_t*)0x7fff001fed25 = t431;
    *(uint8_t*)0x7fff001fed24 = t432;
    *(uint8_t*)0x7fff001fed23 = t433;
    *(uint8_t*)0x7fff001fed22 = t434;
    *(uint8_t*)0x7fff001fed21 = t435;
    *(uint64_t*)0x7fff001fed20 = v5122;

    // 0x141e67c3e: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t436;
    *(uint8_t*)0x7fff001fedee = t437;
    *(uint8_t*)0x7fff001feded = t438;
    *(uint8_t*)0x7fff001fedec = t439;
    *(uint8_t*)0x7fff001fedeb = t440;
    *(uint8_t*)0x7fff001fedea = t441;
    *(uint8_t*)0x7fff001fede9 = t442;
    *(uint64_t*)0x7fff001fede8 = v5180;

    // 0x141e67c49: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5401;

    // 0x141e67c67: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t443;
    *(uint8_t*)0x7fff001fed4e = t444;
    *(uint8_t*)0x7fff001fed4d = t445;
    *(uint8_t*)0x7fff001fed4c = t446;
    *(uint8_t*)0x7fff001fed4b = t447;
    *(uint8_t*)0x7fff001fed4a = t448;
    *(uint8_t*)0x7fff001fed49 = t449;
    *(uint64_t*)0x7fff001fed48 = v4692;

    // 0x141e67c9d: cmp r10, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x141e67ca9: movzx ecx, dl
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x141e67cac: and esi, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x141e67cb1: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t454;
    *(uint8_t*)0x7fff001fed8e = t455;
    *(uint8_t*)0x7fff001fed8d = t456;
    *(uint8_t*)0x7fff001fed8c = t457;
    *(uint8_t*)0x7fff001fed8b = t458;
    *(uint8_t*)0x7fff001fed8a = t459;
    *(uint8_t*)0x7fff001fed89 = t460;
    *(uint64_t*)0x7fff001fed88 = v5524;

    // 0x141e67ce7: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t461;
    *(uint8_t*)0x7fff001fed3e = t462;
    *(uint8_t*)0x7fff001fed3d = t463;
    *(uint8_t*)0x7fff001fed3c = t464;
    *(uint8_t*)0x7fff001fed3b = t465;
    *(uint8_t*)0x7fff001fed3a = t466;
    *(uint8_t*)0x7fff001fed39 = t467;
    *(uint64_t*)0x7fff001fed38 = v5595;

    // 0x141e67cfa: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t468;
    *(uint8_t*)0x7fff001fedfe = t469;
    *(uint8_t*)0x7fff001fedfd = t470;
    *(uint8_t*)0x7fff001fedfc = t471;
    *(uint8_t*)0x7fff001fedfb = t472;
    *(uint8_t*)0x7fff001fedfa = t473;
    *(uint8_t*)0x7fff001fedf9 = t474;
    *(uint64_t*)0x7fff001fedf8 = v5418;

    // 0x141e67dc7: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t475;
    *(uint8_t*)0x7fff001fedf6 = t476;
    *(uint8_t*)0x7fff001fedf5 = t477;
    *(uint8_t*)0x7fff001fedf4 = t478;
    *(uint8_t*)0x7fff001fedf3 = t479;
    *(uint8_t*)0x7fff001fedf2 = t480;
    *(uint8_t*)0x7fff001fedf1 = t481;
    *(uint64_t*)0x7fff001fedf0 = v5656;

    // 0x141e67e27: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5965;

    // 0x141e67e3b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x2e;
    *(uint8_t*)0x7fff001fed56 = 0xaa;
    *(uint8_t*)0x7fff001fed55 = 0xf5;
    *(uint8_t*)0x7fff001fed54 = 0x38;
    *(uint8_t*)0x7fff001fed53 = 0x7c;
    *(uint8_t*)0x7fff001fed52 = 0x24;
    *(uint8_t*)0x7fff001fed51 = 0xcd;
    *(uint64_t*)0x7fff001fed50 = v5998;

    // 0x141e67e4a: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t482;
    *(uint8_t*)0x7fff001fed76 = t483;
    *(uint8_t*)0x7fff001fed75 = t484;
    *(uint8_t*)0x7fff001fed74 = t485;
    *(uint8_t*)0x7fff001fed73 = t486;
    *(uint8_t*)0x7fff001fed72 = t487;
    *(uint8_t*)0x7fff001fed71 = t488;
    *(uint64_t*)0x7fff001fed70 = v6013;

    // 0x141e67e58: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t489;
    *(uint8_t*)0x7fff001fed6e = t490;
    *(uint8_t*)0x7fff001fed6d = t491;
    *(uint8_t*)0x7fff001fed6c = t492;
    *(uint8_t*)0x7fff001fed6b = t493;
    *(uint8_t*)0x7fff001fed6a = t494;
    *(uint8_t*)0x7fff001fed69 = t495;
    *(uint64_t*)0x7fff001fed68 = v6026;

    // 0x141e67e66: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t496;
    *(uint8_t*)0x7fff001fed5e = t497;
    *(uint8_t*)0x7fff001fed5d = t498;
    *(uint8_t*)0x7fff001fed5c = t499;
    *(uint8_t*)0x7fff001fed5b = t500;
    *(uint8_t*)0x7fff001fed5a = t501;
    *(uint8_t*)0x7fff001fed59 = t502;
    *(uint64_t*)0x7fff001fed58 = v6039;

    // 0x141e67e74: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x9;
    *(uint8_t*)0x7fff001fed66 = 0xf8;
    *(uint8_t*)0x7fff001fed65 = 0x2f;
    *(uint8_t*)0x7fff001fed64 = 0x34;
    *(uint8_t*)0x7fff001fed63 = 0xf7;
    *(uint8_t*)0x7fff001fed62 = 0xc7;
    *(uint8_t*)0x7fff001fed61 = 0x43;
    *(uint64_t*)0x7fff001fed60 = v6052;

    // 0x141e67e8d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6069;

    // 0x141e67ecf: and edx, r8d
    *(bytes<0>*)<sym> = t503;

    // 0x141e67f03: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t504;
    *(uint8_t*)0x7fff001fee2e = t505;
    *(uint8_t*)0x7fff001fee2d = t506;
    *(uint8_t*)0x7fff001fee2c = t507;
    *(uint8_t*)0x7fff001fee2b = t508;
    *(uint8_t*)0x7fff001fee2a = t509;
    *(uint8_t*)0x7fff001fee29 = t510;
    *(uint64_t*)0x7fff001fee28 = v6133;

    // 0x141e67f0a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t511;
    *(uint8_t*)0x7fff001fede6 = t512;
    *(uint8_t*)0x7fff001fede5 = t513;
    *(uint8_t*)0x7fff001fede4 = t514;
    *(uint8_t*)0x7fff001fede3 = t515;
    *(uint8_t*)0x7fff001fede2 = t516;
    *(uint8_t*)0x7fff001fede1 = t517;
    *(uint64_t*)0x7fff001fede0 = v6233;

    // 0x141e67f4b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t518;
    *(uint8_t*)0x7fff001fedee = t519;
    *(uint8_t*)0x7fff001feded = t520;
    *(uint8_t*)0x7fff001fedec = t521;
    *(uint8_t*)0x7fff001fedeb = t522;
    *(uint8_t*)0x7fff001fedea = t523;
    *(uint8_t*)0x7fff001fede9 = t524;
    *(uint64_t*)0x7fff001fede8 = v6316;

    // 0x141e67f52: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t525;
    *(uint8_t*)0x7fff001fedae = t526;
    *(uint8_t*)0x7fff001fedad = t527;
    *(uint8_t*)0x7fff001fedac = t528;
    *(uint8_t*)0x7fff001fedab = t529;
    *(uint8_t*)0x7fff001fedaa = t530;
    *(uint8_t*)0x7fff001feda9 = t531;
    *(uint64_t*)0x7fff001feda8 = v6334;

    // 0x141e67fad: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t532;
    *(uint8_t*)0x7fff001fedf6 = t533;
    *(uint8_t*)0x7fff001fedf5 = t534;
    *(uint8_t*)0x7fff001fedf4 = t535;
    *(uint8_t*)0x7fff001fedf3 = t536;
    *(uint8_t*)0x7fff001fedf2 = t537;
    *(uint8_t*)0x7fff001fedf1 = t538;
    *(uint64_t*)0x7fff001fedf0 = v6445;

    // 0x141e68025: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t539;
    *(uint8_t*)0x7fff001fedc6 = t540;
    *(uint8_t*)0x7fff001fedc5 = t541;
    *(uint8_t*)0x7fff001fedc4 = t542;
    *(uint8_t*)0x7fff001fedc3 = t543;
    *(uint8_t*)0x7fff001fedc2 = t544;
    *(uint8_t*)0x7fff001fedc1 = t545;
    *(uint64_t*)0x7fff001fedc0 = v6585;

    // 0x141e68040: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t546;
    *(uint8_t*)0x7fff001fedfe = t547;
    *(uint8_t*)0x7fff001fedfd = t548;
    *(uint8_t*)0x7fff001fedfc = t549;
    *(uint8_t*)0x7fff001fedfb = t550;
    *(uint8_t*)0x7fff001fedfa = t551;
    *(uint8_t*)0x7fff001fedf9 = t552;
    *(uint64_t*)0x7fff001fedf8 = v6443;

    // 0x141e6804b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t553;
    *(uint8_t*)0x7fff001fedce = t554;
    *(uint8_t*)0x7fff001fedcd = t555;
    *(uint8_t*)0x7fff001fedcc = t556;
    *(uint8_t*)0x7fff001fedcb = t557;
    *(uint8_t*)0x7fff001fedca = t558;
    *(uint8_t*)0x7fff001fedc9 = t559;
    *(uint64_t*)0x7fff001fedc8 = v6648;

    // 0x141e6805c: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t560;
    *(uint8_t*)0x7fff001fedd6 = t561;
    *(uint8_t*)0x7fff001fedd5 = t562;
    *(uint8_t*)0x7fff001fedd4 = t563;
    *(uint8_t*)0x7fff001fedd3 = t564;
    *(uint8_t*)0x7fff001fedd2 = t565;
    *(uint8_t*)0x7fff001fedd1 = t566;
    *(uint64_t*)0x7fff001fedd0 = v6687;

    // 0x141e6806a: or eax, r14d
    *(bytes<0>*)<sym> = t567;

    // 0x141e6806d: lea r10d, [r14 + r13]
    *(bytes<0>*)<sym> = t567;

    // 0x141e680a7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6762;

    // 0x141e680b0: mov edi, r14d
    *(bytes<0>*)<sym> = t567;

    // 0x141e680b3: and edi, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x141e680b5: and ecx, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x141e680c8: mov r9d, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x141e680cb: and r9d, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x141e680ce: lea r8d, [rsi + r15]
    *(bytes<0>*)<sym> = t570;

    // 0x141e680d2: or r15d, esi
    *(bytes<0>*)<sym> = t570;

    // 0x141e680d7: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e680de: cmp r10d, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x141e680eb: and ecx, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x141e680f0: sub r8d, edi
    *(bytes<0>*)<sym> = t574;

    // 0x141e680f3: and ebx, r8d
    *(bytes<0>*)<sym> = t575;

    // 0x141e68108: or r8d, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x141e6810d: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e68118: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e6812a: cmp ebx, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x141e6813e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7034;

    // 0x141e6815d: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xc3;
    *(uint8_t*)0x7fff001ff00e = 0x2;
    *(uint8_t*)0x7fff001ff00d = 0xc5;
    *(uint8_t*)0x7fff001ff00c = 0x3d;
    *(uint8_t*)0x7fff001ff00b = 0x55;
    *(uint8_t*)0x7fff001ff00a = 0x5a;
    *(uint8_t*)0x7fff001ff009 = 0x6a;
    *(uint64_t*)0x7fff001ff008 = v7053;

    // 0x141e68161: add r15d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x141e68164: neg r15d
    *(bytes<0>*)<sym> = t579;

    // 0x141e68169: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t580;

    // 0x141e68173: and ecx, edi
    *(bytes<0>*)<sym> = t581;

    // 0x141e68175: or ecx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x141e68177: add ecx, r8d
    *(bytes<0>*)<sym> = t583;

    // 0x141e6817a: add r13d, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x141e68180: sub r13d, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x141e68226: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t585;
    *(uint8_t*)0x7fff001feda6 = t586;
    *(uint8_t*)0x7fff001feda5 = t587;
    *(uint8_t*)0x7fff001feda4 = t588;
    *(uint8_t*)0x7fff001feda3 = t589;
    *(uint8_t*)0x7fff001feda2 = t590;
    *(uint8_t*)0x7fff001feda1 = t591;
    *(uint64_t*)0x7fff001feda0 = v7316;

    // 0x141e68231: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t585;
    *(uint8_t*)0x7fff001fee46 = t586;
    *(uint8_t*)0x7fff001fee45 = t587;
    *(uint8_t*)0x7fff001fee44 = t588;
    *(uint8_t*)0x7fff001fee43 = t589;
    *(uint8_t*)0x7fff001fee42 = t590;
    *(uint8_t*)0x7fff001fee41 = t591;
    *(uint64_t*)0x7fff001fee40 = v7316;

    // 0x141e68239: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t592;
    *(uint8_t*)0x7fff001fee4e = t593;
    *(uint8_t*)0x7fff001fee4d = t594;
    *(uint8_t*)0x7fff001fee4c = t595;
    *(uint8_t*)0x7fff001fee4b = t596;
    *(uint8_t*)0x7fff001fee4a = t597;
    *(uint8_t*)0x7fff001fee49 = t598;
    *(uint64_t*)0x7fff001fee48 = v7342;

    // 0x141e68242: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t599;
    *(uint8_t*)0x7fff001fee76 = t600;
    *(uint8_t*)0x7fff001fee75 = t601;
    *(uint8_t*)0x7fff001fee74 = t602;
    *(uint8_t*)0x7fff001fee73 = t603;
    *(uint8_t*)0x7fff001fee72 = t604;
    *(uint8_t*)0x7fff001fee71 = t605;
    *(uint64_t*)0x7fff001fee70 = v7355;

    // 0x141e6824b: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t606;
    *(uint8_t*)0x7fff001feece = t607;
    *(uint8_t*)0x7fff001feecd = t608;
    *(uint8_t*)0x7fff001feecc = t609;
    *(uint8_t*)0x7fff001feecb = t610;
    *(uint8_t*)0x7fff001feeca = t611;
    *(uint8_t*)0x7fff001feec9 = t612;
    *(uint64_t*)0x7fff001feec8 = v7368;

    // 0x141e68253: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t613;
    *(uint8_t*)0x7fff001fef2e = t614;
    *(uint8_t*)0x7fff001fef2d = t615;
    *(uint8_t*)0x7fff001fef2c = t616;
    *(uint8_t*)0x7fff001fef2b = t617;
    *(uint8_t*)0x7fff001fef2a = t618;
    *(uint8_t*)0x7fff001fef29 = t619;
    *(uint64_t*)0x7fff001fef28 = v7276;

    // 0x141e682ac: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t620;
    *(uint8_t*)0x7fff001fef36 = t621;
    *(uint8_t*)0x7fff001fef35 = t622;
    *(uint8_t*)0x7fff001fef34 = t623;
    *(uint8_t*)0x7fff001fef33 = t624;
    *(uint8_t*)0x7fff001fef32 = t625;
    *(uint8_t*)0x7fff001fef31 = t626;
    *(uint64_t*)0x7fff001fef30 = v7485;

    // 0x141e682d0: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t627;
    *(uint8_t*)0x7fff001fef9e = t628;
    *(uint8_t*)0x7fff001fef9d = t629;
    *(uint8_t*)0x7fff001fef9c = t630;
    *(uint8_t*)0x7fff001fef9b = t631;
    *(uint8_t*)0x7fff001fef9a = t632;
    *(uint8_t*)0x7fff001fef99 = t633;
    *(uint64_t*)0x7fff001fef98 = v7527;

    // 0x141e6830d: and r13d, esi
    *(bytes<0>*)<sym> = t634;

    // 0x141e6832b: cmp rdi, r8
    *(bytes<0>*)<sym> = t635;

    // 0x141e6832e: adc esi, r9d
    *(bytes<0>*)<sym> = t636;

    // 0x141e68334: cmp rdi, rcx
    *(bytes<0>*)<sym> = t637;

    // 0x141e68337: sbb esi, r13d
    *(bytes<0>*)<sym> = t638;

    // 0x141e683b0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t639;
    *(uint8_t*)0x7fff001fefb6 = t640;
    *(uint8_t*)0x7fff001fefb5 = t641;
    *(uint8_t*)0x7fff001fefb4 = t642;
    *(uint8_t*)0x7fff001fefb3 = t643;
    *(uint8_t*)0x7fff001fefb2 = t644;
    *(uint8_t*)0x7fff001fefb1 = t645;
    *(uint64_t*)0x7fff001fefb0 = v7827;

    // 0x141e6845c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t646;
    *(uint8_t*)0x7fff001fefde = t647;
    *(uint8_t*)0x7fff001fefdd = t648;
    *(uint8_t*)0x7fff001fefdc = t649;
    *(uint8_t*)0x7fff001fefdb = t650;
    *(uint8_t*)0x7fff001fefda = t651;
    *(uint8_t*)0x7fff001fefd9 = t652;
    *(uint64_t*)0x7fff001fefd8 = v8015;

    // 0x141e684ac: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x2a;
    *(uint8_t*)0x7fff001fefe6 = 0x8b;
    *(uint8_t*)0x7fff001fefe5 = 0xc9;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x82;
    *(uint8_t*)0x7fff001fefe2 = 0xfc;
    *(uint8_t*)0x7fff001fefe1 = 0xcd;
    *(uint64_t*)0x7fff001fefe0 = v8089;

    // 0x141e684e5: mov qword ptr [r12 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x48;
    *(uint8_t*)0x7fff001fefe9 = 0xd5;
    *(uint64_t*)0x7fff001fefe8 = v8160;

    // 0x141e684f4: mov qword ptr [r12 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = 0x72;
    *(uint8_t*)0x7fff001feff6 = 0x9d;
    *(uint8_t*)0x7fff001feff5 = 0x75;
    *(uint8_t*)0x7fff001feff4 = 0x2;
    *(uint8_t*)0x7fff001feff3 = 0x44;
    *(uint8_t*)0x7fff001feff2 = 0xc;
    *(uint8_t*)0x7fff001feff1 = 0xe0;
    *(uint64_t*)0x7fff001feff0 = v8179;

    // 0x14046aaa1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x14046aaa6;

    // 0x14046aaae: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x14046aab2;

    // 0xc302c53d555a6aa0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t653;
    *(uint8_t*)0xc302c53d555a6aa0 = t653;

    // 0xc302c53d555a6aa2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t654;
    *(uint8_t*)0xc302c53d555a6aa0 = t654;

    // 0xc302c53d555a6aa4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t655;
    *(uint8_t*)0xc302c53d555a6aa0 = t655;

    // 0xc302c53d555a6aa6: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t656;
    *(uint8_t*)0xc302c53d555a6aa0 = t656;

    // 0xc302c53d555a6aa8: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t657;
    *(uint8_t*)0xc302c53d555a6aa0 = t657;

    // 0xc302c53d555a6aaa: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t658;
    *(uint8_t*)0xc302c53d555a6aa0 = t658;

    // 0xc302c53d555a6aac: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t659;
    *(uint8_t*)0xc302c53d555a6aa0 = t659;

    // 0xc302c53d555a6aae: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t660;
    *(uint8_t*)0xc302c53d555a6aa0 = t660;

    // 0xc302c53d555a6ab0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t661;
    *(uint8_t*)0xc302c53d555a6aa0 = t661;

    // 0xc302c53d555a6ab2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t662;
    *(uint8_t*)0xc302c53d555a6aa0 = t662;

    // 0xc302c53d555a6ab4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t663;
    *(uint8_t*)0xc302c53d555a6aa0 = t663;

    // 0xc302c53d555a6ab6: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t664;
    *(uint8_t*)0xc302c53d555a6aa0 = t664;

    // 0xc302c53d555a6ab8: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t665;
    *(uint8_t*)0xc302c53d555a6aa0 = t665;

    // 0xc302c53d555a6aba: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t666;
    *(uint8_t*)0xc302c53d555a6aa0 = t666;

    // 0xc302c53d555a6abc: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t667;
    *(uint8_t*)0xc302c53d555a6aa0 = t667;

    // 0xc302c53d555a6abe: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t668;
    *(uint8_t*)0xc302c53d555a6aa0 = t668;

    // 0xc302c53d555a6ac0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t669;
    *(uint8_t*)0xc302c53d555a6aa0 = t669;

    // 0xc302c53d555a6ac2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t670;
    *(uint8_t*)0xc302c53d555a6aa0 = t670;

    // 0xc302c53d555a6ac4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t671;
    *(uint8_t*)0xc302c53d555a6aa0 = t671;

    // 0xc302c53d555a6ac6: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t672;
    *(uint8_t*)0xc302c53d555a6aa0 = t672;

    // 0xc302c53d555a6ac8: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t673;
    *(uint8_t*)0xc302c53d555a6aa0 = t673;

    // 0xc302c53d555a6aca: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t674;
    *(uint8_t*)0xc302c53d555a6aa0 = t674;

    // 0xc302c53d555a6acc: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t675;
    *(uint8_t*)0xc302c53d555a6aa0 = t675;

    // 0xc302c53d555a6ace: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t676;
    *(uint8_t*)0xc302c53d555a6aa0 = t676;

    // 0xc302c53d555a6ad0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t677;
    *(uint8_t*)0xc302c53d555a6aa0 = t677;

    // 0xc302c53d555a6ad2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t678;
    *(uint8_t*)0xc302c53d555a6aa0 = t678;

    // 0xc302c53d555a6ad4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t679;
    *(uint8_t*)0xc302c53d555a6aa0 = t679;

    // 0xc302c53d555a6ad6: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t680;
    *(uint8_t*)0xc302c53d555a6aa0 = t680;

    // 0xc302c53d555a6ad8: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t681;
    *(uint8_t*)0xc302c53d555a6aa0 = t681;

    // 0xc302c53d555a6ada: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t682;
    *(uint8_t*)0xc302c53d555a6aa0 = t682;

    // 0xc302c53d555a6adc: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t683;
    *(uint8_t*)0xc302c53d555a6aa0 = t683;

    // 0xc302c53d555a6ade: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t684;
    *(uint8_t*)0xc302c53d555a6aa0 = t684;

    // 0xc302c53d555a6ae0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t685;
    *(uint8_t*)0xc302c53d555a6aa0 = t685;

    // 0xc302c53d555a6ae2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t686;
    *(uint8_t*)0xc302c53d555a6aa0 = t686;

    // 0xc302c53d555a6ae4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t687;
    *(uint8_t*)0xc302c53d555a6aa0 = t687;

    // 0xc302c53d555a6ae6: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t688;
    *(uint8_t*)0xc302c53d555a6aa0 = t688;

    // 0xc302c53d555a6ae8: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t689;
    *(uint8_t*)0xc302c53d555a6aa0 = t689;

    // 0xc302c53d555a6aea: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t690;
    *(uint8_t*)0xc302c53d555a6aa0 = t690;

    // 0xc302c53d555a6aec: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t691;
    *(uint8_t*)0xc302c53d555a6aa0 = t691;

    // 0xc302c53d555a6aee: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t692;
    *(uint8_t*)0xc302c53d555a6aa0 = t692;

    // 0xc302c53d555a6af0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t693;
    *(uint8_t*)0xc302c53d555a6aa0 = t693;

    // 0xc302c53d555a6af2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t694;
    *(uint8_t*)0xc302c53d555a6aa0 = t694;

    // 0xc302c53d555a6af4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t695;
    *(uint8_t*)0xc302c53d555a6aa0 = t695;
```
