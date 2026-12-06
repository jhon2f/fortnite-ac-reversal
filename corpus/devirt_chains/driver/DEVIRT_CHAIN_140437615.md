# Devirtualized pseudocode — chain driver_140437615

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140437615` |
| seed | `0x300ce692151ac944` |
| insns_emulated | `4000` |
| expected_insns | `1530` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25898` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1470 |
| raw mem_writes | 6163 |
| stmts after lifting | 2971 |
| constant-only writes before fold | 1512 |
| constant-only writes after fold  | 1512 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 841 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.25 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xa56ece93330ff450
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2589a
```

## CSE common sub-expressions

```
    t1 = (v3763 & v3750)
    t2 = (v3776 >> 0x29)
    t3 = zext<?>(v3836)
    t4 = zext<?>(v3841)
    t5 = zext<?>(v3849)
    t6 = zext<?>(v3858)
    t7 = zext<?>(v3866)
    t8 = zext<?>(v3869)
    t9 = zext<?>(v3878)
   t10 = (v3886 >> 0x18)
   t11 = zext<?>(v3908)
   t12 = zext<?>(v3911)
   t13 = concat(0x0, (((~(v3939) & ~(v3943)) == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3947)
   t15 = zext<?>(v3956)
   t16 = zext<?>(v3959)
   t17 = zext<?>(v3975)
   t18 = (v3976 << 0x18)
   t19 = (v3879 | v3986)
   t20 = zext<?>(v4000)
   t21 = (v4008 >> 0x30)
   t22 = concat(0x0, (extract<15:0>(v4010) + zext<?>(v4026)))
   t23 = concat(0x0, (((~(v4049) & ~(v4053)) == 1) ? 0x1 : 0x0))
   t24 = concat(0x0, ((v4069 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v4073)
   t26 = zext<?>(v4081)
   t27 = zext<?>(v4089)
   t28 = (v4090 << 0x30)
   t29 = (v3993 & v4105)
   t30 = (v4107 | v4098)
   t31 = (v4121 - v4114)
   t32 = (v4146 - v4114)
   t33 = (v4148 - v4131)
   t34 = (v4131 + v4114)
   t35 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
   t36 = (v5039 * v3503)
   t37 = (v5063 + 0xc)
   t38 = (v5046 >> 0x27)
   t39 = zext<?>(v5086)
   t40 = (v5059 & v4904)
   t41 = (v5061 & v4904)
   t42 = (v5071 & v4904)
   t43 = zext<?>(v5165)
   t44 = (v5166 << 0x27)
   t45 = (v5137 - v4787)
   t46 = (v5181 + v5174)
   t47 = (v6170 ^ v6166)
   t48 = (v6172 * v6166)
   t49 = (v6183 >> 0x3c)
   t50 = (v6192 >> 0x20)
   t51 = (v6194 >> (zext<64>(extract<7:0>(v6185)) & 0x3f))
   t52 = (v6210 ^ v6208)
   t53 = (v6214 * v6208)
   t54 = (v6225 >> 0x3c)
   t55 = (v6234 >> 0x20)
   t56 = (v6236 >> (zext<64>(extract<7:0>(v6227)) & 0x3f))
   t57 = (v6201 ^ v6179)
   t58 = (v6250 * v6166)
   t59 = (v6243 ^ v6221)
   t60 = (v6261 * v6208)
   t61 = (v6257 ^ v6268)
   t62 = (v6279 ^ v6272)
   t63 = (v6290 ^ v6288)
   t64 = (v6292 * v6288)
   t65 = (v6303 >> 0x3c)
   t66 = (v6312 >> 0x20)
   t67 = (v6314 >> (zext<64>(extract<7:0>(v6305)) & 0x3f))
   t68 = (v6321 ^ v6299)
   t69 = (v6328 * v6288)
   t70 = (v6335 ^ v6268)
   t71 = (v6346 ^ v6339)
   t72 = (v6357 ^ v6355)
   t73 = (v6361 * v6355)
   t74 = (v6372 >> 0x3c)
   t75 = (v6381 >> 0x20)
   t76 = (v6383 >> (zext<64>(extract<7:0>(v6374)) & 0x3f))
   t77 = (v6348 | v6281)
   t78 = (v6390 ^ v6368)
   t79 = (v6404 * v6355)
   t80 = (v6411 ^ v6268)
   t81 = (v6422 ^ v6415)
   t82 = (v6424 | v6397)
   t83 = concat(0x0, ((v6483 == 1) ? 0x1 : 0x0))
   t84 = (v6489 ^ v6487)
   t85 = (v6491 * v6487)
   t86 = (v6502 >> 0x3c)
   t87 = (v6511 >> 0x20)
   t88 = (v6513 >> (zext<64>(extract<7:0>(v6504)) & 0x3f))
   t89 = (v6520 ^ v6498)
   t90 = (v6527 * v6487)
   t91 = (v6534 ^ v6268)
   t92 = (v6574 + v6566)
   t93 = (v6588 ^ v6584)
   t94 = (v6590 * v6584)
   t95 = (v6601 >> 0x3c)
   t96 = (v6610 >> 0x20)
   t97 = (v6612 >> (zext<64>(extract<7:0>(v6603)) & 0x3f))
   t98 = (v6619 ^ v6597)
   t99 = (v6635 ^ v6633)
  t100 = (v6637 * v6633)
  t101 = (v6648 >> 0x3c)
  t102 = (v6657 >> 0x20)
  t103 = (v6659 >> (zext<64>(extract<7:0>(v6650)) & 0x3f))
  t104 = (v6626 * v6584)
  t105 = (v6666 ^ v6644)
  t106 = (v6677 * v6633)
  t107 = (v6673 ^ v6684)
  t108 = (v6697 ^ v6695)
  t109 = (v6699 * v6695)
  t110 = (v6710 >> 0x3c)
  t111 = (v6719 >> 0x20)
  t112 = (v6721 >> (zext<64>(extract<7:0>(v6712)) & 0x3f))
  t113 = (v6735 ^ v6688)
  t114 = (v6728 ^ v6706)
  t115 = (v6744 * v6695)
  t116 = (v6751 ^ v6684)
  t117 = (v6762 ^ v6755)
  t118 = (v6764 | v6737)
  t119 = (v6780 ^ v6778)
  t120 = (v6782 * v6778)
  t121 = (v6793 >> 0x3c)
  t122 = (v6802 >> 0x20)
  t123 = (v6804 >> (zext<64>(extract<7:0>(v6795)) & 0x3f))
  t124 = (v6811 ^ v6789)
  t125 = (v6818 * v6778)
  t126 = (v6825 ^ v6684)
  t127 = (v6836 ^ v6829)
  t128 = (v6838 | v6771)
  t129 = concat(0x0, ((v6872 == 1) ? 0x1 : 0x0))
  t130 = (v6898 ^ v6896)
  t131 = (v6900 * v6896)
  t132 = (v6911 >> 0x3c)
  t133 = (v6920 >> 0x20)
  t134 = (v6922 >> (zext<64>(extract<7:0>(v6913)) & 0x3f))
  t135 = (v6929 ^ v6907)
  t136 = (v6936 * v6896)
  t137 = (v6943 ^ v6684)
  t138 = (v6983 + v6975)
  t139 = (v7001 ^ v6997)
  t140 = (v7003 * v6997)
  t141 = (v7014 >> 0x3c)
  t142 = (v7023 >> 0x20)
  t143 = (v7025 >> (zext<64>(extract<7:0>(v7016)) & 0x3f))
  t144 = (v7032 ^ v7010)
  t145 = (v7047 * v6997)
  t146 = (v7060 ^ v7058)
  t147 = (v7062 * v7058)
  t148 = (v7073 >> 0x3c)
  t149 = (v7082 >> 0x20)
  t150 = (v7084 >> (zext<64>(extract<7:0>(v7075)) & 0x3f))
  t151 = (v7091 ^ v7069)
  t152 = (v7098 * v7058)
  t153 = (v7054 ^ v7105)
  t154 = (v7116 ^ v7109)
  t155 = (v7127 ^ v7125)
  t156 = (v7129 * v7125)
  t157 = (v7140 >> 0x3c)
  t158 = (v7149 >> 0x20)
  t159 = (v7151 >> (zext<64>(extract<7:0>(v7142)) & 0x3f))
  t160 = (v7158 ^ v7136)
  t161 = (v7165 * v7125)
  t162 = (v7172 ^ v7105)
  t163 = (v7185 ^ v7183)
  t164 = (v7187 * v7183)
  t165 = (v7198 >> 0x3c)
  t166 = (v7207 >> 0x20)
  t167 = (v7209 >> (zext<64>(extract<7:0>(v7200)) & 0x3f))
  t168 = (v7223 ^ v7176)
  t169 = (v7225 | v7118)
  t170 = (v7216 ^ v7194)
  t171 = (v7239 * v7183)
  t172 = (v7246 ^ v7105)
  t173 = (v7257 ^ v7250)
  t174 = (v7259 | v7232)
  t175 = concat(0x0, ((v7309 == 1) ? 0x1 : 0x0))
  t176 = (v7315 ^ v7313)
  t177 = (v7317 * v7313)
  t178 = (v7328 >> 0x3c)
  t179 = (v7337 >> 0x20)
  t180 = (v7339 >> (zext<64>(extract<7:0>(v7330)) & 0x3f))
  t181 = (v7346 ^ v7324)
  t182 = (v7353 * v7313)
  t183 = (v7360 ^ v7105)
  t184 = (v7387 + v7379)
  t185 = (v7580 * v6999)
  t186 = (v7610 * v6999)
  t187 = (v7828 * v7830)
  t188 = (v7832 - v7836)
  t189 = (v7830 - v7850)
  t190 = (v7915 - v7850)
  t191 = (v7973 * v7975)
  t192 = (v8019 >> 0x25)
  t193 = (0xffffffffffffffff + v8017)
  t194 = (v8028 & v8032)
  t195 = concat(0x0, ((v8054 == 0) ? 0x1 : 0x0))
  t196 = zext<?>(v8058)
  t197 = zext<?>(v8067)
  t198 = (v8068 << 0x25)
  t199 = (v8075 | v8034)
  t200 = (v8089 * v8082)
  t201 = (v8091 - v8030)
  t202 = (v8082 - v8030)
  t203 = zext<?>(v8183)
  t204 = zext<?>(v8191)
  t205 = zext<?>(v8215)
  t206 = (v8230 >> 0x18)
  t207 = zext<?>(v8257)
  t208 = zext<?>(v8260)
  t209 = concat(0x0, (((~(v8277) & ~(v8281)) == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v8302)
  t212 = zext<?>(v8313)
  t213 = zext<?>(v8322)
  t214 = (v8323 << 0x18)
  t215 = zext<?>(v8349)
  t216 = zext<?>(v8357)
  t217 = (v8181 >> 0x30)
  t218 = zext<?>(v8381)
  t219 = concat(0x0, (((~(v8398) & ~(v8402)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v8423)
  t221 = concat(0x0, ((v8444 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v8448)
  t223 = zext<?>(v8456)
  t224 = concat(0x0, (((~(v8473) & ~(v8477)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v8481)
  t226 = zext<?>(v8490)
  t227 = concat(0x0, ((v8511 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v8515)
  t229 = zext<?>(v8523)
  t230 = zext<?>(v8531)
  t231 = zext<?>(v8540)
  t232 = zext<?>(v8549)
  t233 = zext<?>(v8558)
  t234 = (v8559 << 0x30)
  t235 = (v8340 & v8574)
  t236 = (v8576 | v8567)
  t237 = (v8590 * v8592)
  t238 = (v8594 - v8583)
  t239 = (v8592 - v8583)
  t240 = zext<?>(v8846)
  t241 = zext<?>(v8853)
  t242 = zext<?>(v8861)
  t243 = zext<?>(v8869)
  t244 = zext<?>(v8878)
  t245 = zext<?>(v8881)
  t246 = zext<?>(v8889)
  t247 = zext<?>(v8898)
  t248 = zext<?>(v8907)
  t249 = zext<?>(v8916)
  t250 = (v8924 >> 0x18)
  t251 = concat(0x0, ((v8944 == 1) ? 0x1 : 0x0))
  t252 = concat(0x0, ((v8961 == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v8969)
  t254 = zext<?>(v8972)
  t255 = zext<?>(v8975)
  t256 = zext<?>(v8983)
  t257 = zext<?>(v8991)
  t258 = zext<?>(v8994)
  t259 = zext<?>(v9003)
  t260 = zext<?>(v9011)
  t261 = zext<?>(v9014)
  t262 = zext<?>(v9023)
  t263 = concat(0x0, (((~(v9040) & ~(v9044)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v9048)
  t265 = zext<?>(v9051)
  t266 = zext<?>(v9062)
  t267 = zext<?>(v9070)
  t268 = zext<?>(v9079)
  t269 = zext<?>(v9088)
  t270 = (v9080 << 0x18)
  t271 = (v8917 | v9096)
  t272 = (v8926 >> 0x30)
  t273 = concat(0x0, ((v9129 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v9133)
  t275 = concat(0x0, ((v9150 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v9158)
  t277 = zext<?>(v9166)
  t278 = concat(0x0, ((v9188 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v9192)
  t280 = concat(0x0, ((v9209 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v9217)
  t282 = zext<?>(v9225)
  t283 = zext<?>(v9233)
  t284 = zext<?>(v9236)
  t285 = zext<?>(v9244)
  t286 = zext<?>(v9253)
  t287 = concat(0x0, ((v9274 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v9278)
  t289 = concat(0x0, (((~(v9295) & ~(v9299)) == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v9394)
  t291 = zext<?>(v9402)
  t292 = zext<?>(v9411)
  t293 = zext<?>(v9420)
  t294 = (v9103 & v9429)
  t295 = zext<?>(v9438)
  t296 = (v9439 << 0x30)
  t297 = (v9431 | v9447)
  t298 = (v9461 & v9454)
  t299 = (v9454 >> 0x29)
  t300 = (v9477 * v9470)
  t301 = (v9483 * v9463)
  t302 = (v9485 + v9479)
  t303 = (v9515 * v9517)
  t304 = (v9517 - v9489)
  t305 = (v9519 - v9489)
  t306 = (v9575 & v9577)
  t307 = (v9586 + v9573)
  t308 = (v9588 & v9577)
  t309 = (v9603 >> 0x25)
  t310 = zext<?>(v9620)
  t311 = zext<?>(v9623)
  t312 = (v9624 << 0x25)
  t313 = (v9643 ^ v9639)
  t314 = (v9645 * v9639)
  t315 = (v9656 >> 0x3c)
  t316 = (v9665 >> 0x20)
  t317 = (v9667 >> (zext<64>(extract<7:0>(v9658)) & 0x3f))
  t318 = (v9632 | v9596)
  t319 = (v9641 ^ v9688)
  t320 = (v9690 * v9688)
  t321 = (v9701 >> 0x3c)
  t322 = (v9710 >> 0x20)
  t323 = (v9712 >> (zext<64>(extract<7:0>(v9703)) & 0x3f))
  t324 = (v9674 ^ v9652)
  t325 = (v9726 * v9639)
  t326 = (v9719 ^ v9697)
  t327 = (v9737 * v9688)
  t328 = (v9744 ^ v9733)
  t329 = (v9755 ^ v9748)
  t330 = (v9764 + v9757)
  t331 = (v9774 & v9776)
  t332 = (v9766 + v9573)
  t333 = (v9785 & v9776)
  t334 = (v9794 * v9681)
  t335 = (v9796 - v9573)
  t336 = (v9681 - v9812)
  t337 = (v9766 >> 0x25)
  t338 = zext<?>(v9843)
  t339 = (v9844 << 0x25)
  t340 = (v9865 | v9787)
  t341 = (v9879 * v9872)
  t342 = (v9573 * v9885)
  t343 = (v9881 - v9812)
  t344 = (v10223 + v6947)
  t345 = (v10225 + v10279)
  t346 = (v10341 * v10321)
  t347 = (v10384 * v10386)
  t348 = (v10452 << 0x27)
  t349 = (v10444 + v10454)
  t350 = (v10577 + v6538)
  t351 = (v10916 * v10914)
  t352 = (v10922 >> 0x20)
  t353 = (v10931 >> 0x3c)
  t354 = (v10924 >> (zext<64>(extract<7:0>(v10933)) & 0x3f))
  t355 = (v10940 ^ v10918)
  t356 = (v10949 * v10914)
  t357 = (v10956 ^ v10910)
  t358 = (v10981 * v10960)
  t359 = -(v10983)
  t360 = (v10999 * v10960)
  t361 = (v11005 ^ v10910)
  t362 = (v11007 ^ v11001)
  t363 = (v11021 * v10960)
  t364 = (v11027 - v11023)
  t365 = extract<63:56>(v2048)
  t366 = extract<55:48>(v2048)
  t367 = extract<47:40>(v2048)
  t368 = extract<39:32>(v2048)
  t369 = extract<31:24>(v2048)
  t370 = extract<23:16>(v2048)
  t371 = extract<15:8>(v2048)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2058)
  t387 = extract<55:48>(v2058)
  t388 = extract<47:40>(v2058)
  t389 = extract<39:32>(v2058)
  t390 = extract<31:24>(v2058)
  t391 = extract<23:16>(v2058)
  t392 = extract<15:8>(v2058)
  t393 = extract<63:56>(v2056)
  t394 = extract<55:48>(v2056)
  t395 = extract<47:40>(v2056)
  t396 = extract<39:32>(v2056)
  t397 = extract<31:24>(v2056)
  t398 = extract<23:16>(v2056)
  t399 = extract<15:8>(v2056)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2055)
  t415 = extract<55:48>(v2055)
  t416 = extract<47:40>(v2055)
  t417 = extract<39:32>(v2055)
  t418 = extract<31:24>(v2055)
  t419 = extract<23:16>(v2055)
  t420 = extract<15:8>(v2055)
  t421 = extract<63:56>(v2057)
  t422 = extract<55:48>(v2057)
  t423 = extract<47:40>(v2057)
  t424 = extract<39:32>(v2057)
  t425 = extract<31:24>(v2057)
  t426 = extract<23:16>(v2057)
  t427 = extract<15:8>(v2057)
  t428 = extract<63:56>(v2403)
  t429 = extract<55:48>(v2403)
  t430 = extract<47:40>(v2403)
  t431 = extract<39:32>(v2403)
  t432 = extract<31:24>(v2403)
  t433 = extract<23:16>(v2403)
  t434 = extract<15:8>(v2403)
  t435 = extract<63:56>(v2059)
  t436 = extract<55:48>(v2059)
  t437 = extract<47:40>(v2059)
  t438 = extract<39:32>(v2059)
  t439 = extract<31:24>(v2059)
  t440 = extract<23:16>(v2059)
  t441 = extract<15:8>(v2059)
  t442 = extract<63:56>(v2049)
  t443 = extract<55:48>(v2049)
  t444 = extract<47:40>(v2049)
  t445 = extract<39:32>(v2049)
  t446 = extract<31:24>(v2049)
  t447 = extract<23:16>(v2049)
  t448 = extract<15:8>(v2049)
  t449 = extract<63:56>(v3410)
  t450 = extract<55:48>(v3410)
  t451 = extract<47:40>(v3410)
  t452 = extract<39:32>(v3410)
  t453 = extract<31:24>(v3410)
  t454 = extract<23:16>(v3410)
  t455 = extract<15:8>(v3410)
  t456 = extract<63:56>(v3423)
  t457 = extract<55:48>(v3423)
  t458 = extract<47:40>(v3423)
  t459 = extract<39:32>(v3423)
  t460 = extract<31:24>(v3423)
  t461 = extract<23:16>(v3423)
  t462 = extract<15:8>(v3423)
  t463 = extract<63:56>(v3436)
  t464 = extract<55:48>(v3436)
  t465 = extract<47:40>(v3436)
  t466 = extract<39:32>(v3436)
  t467 = extract<31:24>(v3436)
  t468 = extract<23:16>(v3436)
  t469 = extract<15:8>(v3436)
  t470 = extract<63:56>(v3477)
  t471 = extract<55:48>(v3477)
  t472 = extract<47:40>(v3477)
  t473 = extract<39:32>(v3477)
  t474 = extract<31:24>(v3477)
  t475 = extract<23:16>(v3477)
  t476 = extract<15:8>(v3477)
  t477 = extract<63:56>(v3490)
  t478 = extract<55:48>(v3490)
  t479 = extract<47:40>(v3490)
  t480 = extract<39:32>(v3490)
  t481 = extract<31:24>(v3490)
  t482 = extract<23:16>(v3490)
  t483 = extract<15:8>(v3490)
  t484 = extract<63:56>(v3503)
  t485 = extract<55:48>(v3503)
  t486 = extract<47:40>(v3503)
  t487 = extract<39:32>(v3503)
  t488 = extract<31:24>(v3503)
  t489 = extract<23:16>(v3503)
  t490 = extract<15:8>(v3503)
  t491 = extract<63:56>(v3529)
  t492 = extract<55:48>(v3529)
  t493 = extract<47:40>(v3529)
  t494 = extract<39:32>(v3529)
  t495 = extract<31:24>(v3529)
  t496 = extract<23:16>(v3529)
  t497 = extract<15:8>(v3529)
  t498 = extract<63:56>(v3555)
  t499 = extract<55:48>(v3555)
  t500 = extract<47:40>(v3555)
  t501 = extract<39:32>(v3555)
  t502 = extract<31:24>(v3555)
  t503 = extract<23:16>(v3555)
  t504 = extract<15:8>(v3555)
  t505 = extract<63:56>(v3570)
  t506 = extract<55:48>(v3570)
  t507 = extract<47:40>(v3570)
  t508 = extract<39:32>(v3570)
  t509 = extract<31:24>(v3570)
  t510 = extract<23:16>(v3570)
  t511 = extract<15:8>(v3570)
  t512 = extract<63:56>(v3568)
  t513 = extract<55:48>(v3568)
  t514 = extract<47:40>(v3568)
  t515 = extract<39:32>(v3568)
  t516 = extract<31:24>(v3568)
  t517 = extract<23:16>(v3568)
  t518 = extract<15:8>(v3568)
  t519 = extract<31:0>(v3834)
  t520 = (v3836 & 0xffffff)
  t521 = extract<31:0>(v3449)
  t522 = (v3849 & 0xffffff)
  t523 = (v3866 + 0x8)
  t524 = (v3869 & 0xffffff)
  t525 = extract<63:56>(v3834)
  t526 = extract<55:48>(v3834)
  t527 = extract<47:40>(v3834)
  t528 = extract<39:32>(v3834)
  t529 = extract<31:24>(v3834)
  t530 = extract<23:16>(v3834)
  t531 = extract<15:8>(v3834)
  t532 = extract<31:0>(v3901)
  t533 = (v3908 & 0xffffff)
  t534 = (v3841 - v3858)
  t535 = extract<31:0>(v3945)
  t536 = extract<31:0>((v3948 + v3901))
  t537 = (v3956 & 0xffffff)
  t538 = (v3878 - v3858)
  t539 = ((extract<31:0>(v3901) + v3947) + zext<?>(v3969))
  t540 = (v3975 & 0xffffff)
  t541 = (v4000 - v3959)
  t542 = (v3911 - v3959)
  t543 = (v3947 & 0xffffff)
  t544 = (extract<31:0>(v4071) & extract<31:0>(v3945))
  t545 = (v4073 | extract<31:0>(v4055))
  t546 = (v4081 + extract<31:0>(v4032))
  t547 = extract<31:0>(v5079)
  t548 = extract<63:56>(v5102)
  t549 = extract<55:48>(v5102)
  t550 = extract<47:40>(v5102)
  t551 = extract<39:32>(v5102)
  t552 = extract<31:24>(v5102)
  t553 = extract<23:16>(v5102)
  t554 = extract<15:8>(v5102)
  t555 = (v5137 - 0xc)
  t556 = extract<63:56>(v5152)
  t557 = extract<55:48>(v5152)
  t558 = extract<47:40>(v5152)
  t559 = extract<39:32>(v5152)
  t560 = extract<31:24>(v5079)
  t561 = extract<23:16>(v5079)
  t562 = extract<15:8>(v5079)
  t563 = (v5086 + zext<?>(v5146))
  t564 = extract<63:56>(v6538)
  t565 = extract<55:48>(v6538)
  t566 = extract<47:40>(v6538)
  t567 = extract<39:32>(v6538)
  t568 = extract<31:24>(v6538)
  t569 = extract<23:16>(v6538)
  t570 = extract<15:8>(v6538)
  t571 = extract<63:56>(v6947)
  t572 = extract<55:48>(v6947)
  t573 = extract<47:40>(v6947)
  t574 = extract<39:32>(v6947)
  t575 = extract<31:24>(v6947)
  t576 = extract<23:16>(v6947)
  t577 = extract<15:8>(v6947)
  t578 = extract<63:56>(v7945)
  t579 = extract<55:48>(v7945)
  t580 = extract<47:40>(v7945)
  t581 = extract<39:32>(v7945)
  t582 = extract<31:24>(v7945)
  t583 = extract<23:16>(v7945)
  t584 = extract<15:8>(v7945)
  t585 = extract<63:56>(v7998)
  t586 = extract<55:48>(v7998)
  t587 = extract<47:40>(v7998)
  t588 = extract<39:32>(v7998)
  t589 = extract<31:24>(v7998)
  t590 = extract<23:16>(v7998)
  t591 = extract<15:8>(v7998)
  t592 = (v8034 - v8032)
  t593 = (extract<31:0>(v8021) + extract<31:0>(v8056))
  t594 = (v8058 - 0x1)
  t595 = extract<63:56>(v8158)
  t596 = extract<55:48>(v8158)
  t597 = extract<47:40>(v8158)
  t598 = extract<39:32>(v8158)
  t599 = extract<31:24>(v8158)
  t600 = extract<23:16>(v8158)
  t601 = extract<15:8>(v8158)
  t602 = extract<31:0>(v8181)
  t603 = (v8191 & 0xffffff)
  t604 = extract<31:0>(v8232)
  t605 = -(v8215)
  t606 = (v8257 + extract<31:0>(v8283))
  t607 = (v8302 - v8260)
  t608 = (v8313 - extract<31:0>(v8300))
  t609 = (v8302 & 0xffffff)
  t610 = (v8322 & 0xffffff)
  t611 = extract<31:0>(v8372)
  t612 = -(v8349)
  t613 = (extract<31:0>(v8232) + extract<31:0>(v8283))
  t614 = (v8423 & 0xffffff)
  t615 = (extract<31:0>(v8446) & extract<31:0>(v8283))
  t616 = (v8448 | extract<31:0>(v8404))
  t617 = (v8357 - v8349)
  t618 = (v8260 + extract<31:0>(v8300))
  t619 = -(v8481)
  t620 = (v8490 & 0xffffff)
  t621 = (extract<31:0>(v8513) & extract<31:0>(v8300))
  t622 = (v8515 | extract<31:0>(v8479))
  t623 = (v8523 + v8381)
  t624 = (v8540 + v8456)
  t625 = (v8549 - v8531)
  t626 = extract<63:56>(v8643)
  t627 = extract<55:48>(v8643)
  t628 = extract<47:40>(v8643)
  t629 = extract<39:32>(v8643)
  t630 = extract<31:24>(v8643)
  t631 = extract<23:16>(v8643)
  t632 = extract<15:8>(v8643)
  t633 = extract<31:0>((v8844 + v8842))
  t634 = (v8846 & 0xffffff)
  t635 = (v8846 & 0x6cf2d3)
  t636 = (v8861 + v8861)
  t637 = extract<31:0>((0x57e496 + v8844))
  t638 = (v8878 & 0xffffff)
  t639 = -(v8869)
  t640 = (v8889 + extract<31:0>(v8844))
  t641 = (v8898 + 0x57e496)
  t642 = (v8907 & 0xffffff)
  t643 = (v8881 - 0xecf2d3)
  t644 = (v8853 - 0x6af1c3)
  t645 = extract<31:0>((v8967 + v8928))
  t646 = extract<31:0>((v8970 + v8950))
  t647 = (v8972 & 0xffffff)
  t648 = (v8853 >> 0x17)
  t649 = (v8991 + 0xffdc3a46)
  t650 = (v8994 & 0xffffff)
  t651 = extract<31:0>((v8984 + (v8970 * 0x2)))
  t652 = (v9011 + 0xffb8748c)
  t653 = (v9014 & 0x4f70d7)
  t654 = (v8916 - v8881)
  t655 = extract<31:0>((v8950 + v8970))
  t656 = (v9048 + 0xff83f2b1)
  t657 = (v9051 & 0xffffff)
  t658 = (v9051 - extract<31:0>(v9046))
  t659 = (v9070 - v9023)
  t660 = (0xffffff & v9079)
  t661 = (v8969 & 0xffffff)
  t662 = (extract<31:0>(v9131) & extract<31:0>(v8967))
  t663 = (v9003 - 0xdc3a46)
  t664 = (extract<31:0>(v9156) | v9133)
  t665 = (v9158 + extract<31:0>(v9110))
  t666 = (v8975 - 0x23c5ba)
  t667 = (extract<31:0>(v9190) & extract<31:0>(v8950))
  t668 = (v9062 - 0xa7b86b)
  t669 = (extract<31:0>(v9215) | v9192)
  t670 = (v9003 >> 0x17)
  t671 = extract<31:0>((0x7034 + (v9226 + (v9167 * 0x2))))
  t672 = (v9233 & 0x1251)
  t673 = (v9023 + extract<31:0>(v9046))
  t674 = -(v9244)
  t675 = (v9253 & 0xffffff)
  t676 = (extract<31:0>(v9276) & extract<31:0>(v9046))
  t677 = (v9088 - v9062)
  t678 = extract<63:56>(v9329)
  t679 = extract<55:48>(v9329)
  t680 = extract<47:40>(v9329)
  t681 = extract<39:32>(v9329)
  t682 = extract<31:24>(v9329)
  t683 = extract<23:16>(v9329)
  t684 = extract<15:8>(v9329)
  t685 = extract<63:56>(v9342)
  t686 = extract<55:48>(v9342)
  t687 = extract<47:40>(v9342)
  t688 = extract<39:32>(v9342)
  t689 = extract<31:24>(v9342)
  t690 = extract<23:16>(v9342)
  t691 = extract<15:8>(v9342)
  t692 = extract<63:56>(v9355)
  t693 = extract<55:48>(v9355)
  t694 = extract<47:40>(v9355)
  t695 = extract<39:32>(v9355)
  t696 = extract<31:24>(v9355)
  t697 = extract<23:16>(v9355)
  t698 = extract<15:8>(v9355)
  t699 = extract<63:56>(v9368)
  t700 = extract<55:48>(v9368)
  t701 = extract<47:40>(v9368)
  t702 = extract<39:32>(v9368)
  t703 = extract<31:24>(v9368)
  t704 = extract<23:16>(v9368)
  t705 = extract<15:8>(v9368)
  t706 = (extract<31:0>(v9392) | v9278)
  t707 = (v9394 + v9236)
  t708 = (v9217 + v9166)
  t709 = (v9411 - v9402)
  t710 = (v9420 + 0x4142)
  t711 = (v9596 - v9579)
  t712 = extract<31:0>(v9605)
  t713 = ((v9620 + 0xffffffff) + zext<?>(v9614))
  t714 = (v9787 - v9778)
  t715 = ((extract<31:0>(v9828) + extract<31:0>(v9605)) + zext<?>(v9837))
  t716 = extract<63:56>(v9565)
  t717 = extract<55:48>(v9565)
  t718 = extract<47:40>(v9565)
  t719 = extract<39:32>(v9565)
  t720 = extract<31:24>(v9565)
  t721 = extract<23:16>(v9565)
  t722 = extract<15:8>(v9565)
  t723 = extract<63:56>(v9953)
  t724 = extract<55:48>(v9953)
  t725 = extract<47:40>(v9953)
  t726 = extract<39:32>(v9953)
  t727 = extract<31:24>(v9953)
  t728 = extract<23:16>(v9953)
  t729 = extract<15:8>(v9953)
  t730 = extract<63:56>(v10119)
  t731 = extract<55:48>(v10119)
  t732 = extract<47:40>(v10119)
  t733 = extract<39:32>(v10119)
  t734 = extract<31:24>(v10119)
  t735 = extract<23:16>(v10119)
  t736 = extract<15:8>(v10119)
  t737 = extract<63:56>(v10365)
  t738 = extract<55:48>(v10365)
  t739 = extract<47:40>(v10365)
  t740 = extract<39:32>(v10365)
  t741 = extract<31:24>(v10365)
  t742 = extract<23:16>(v10365)
  t743 = extract<15:8>(v10365)
  t744 = extract<63:56>(v10585)
  t745 = extract<55:48>(v10585)
  t746 = extract<47:40>(v10585)
  t747 = extract<39:32>(v10585)
  t748 = extract<31:24>(v10585)
  t749 = extract<23:16>(v10585)
  t750 = extract<15:8>(v10585)
  t751 = extract<63:56>(v10788)
  t752 = extract<55:48>(v10788)
  t753 = extract<47:40>(v10788)
  t754 = extract<39:32>(v10788)
  t755 = extract<31:24>(v10788)
  t756 = extract<23:16>(v10788)
  t757 = extract<15:8>(v10788)
  t758 = extract<63:56>(v10796)
  t759 = extract<55:48>(v10796)
  t760 = extract<47:40>(v10796)
  t761 = extract<39:32>(v10796)
  t762 = extract<31:24>(v10796)
  t763 = extract<23:16>(v10796)
  t764 = extract<15:8>(v10796)
  t765 = extract<63:56>(v10828)
  t766 = extract<55:48>(v10828)
  t767 = extract<47:40>(v10828)
  t768 = extract<39:32>(v10828)
  t769 = extract<31:24>(v10828)
  t770 = extract<23:16>(v10828)
  t771 = extract<15:8>(v10828)
  t772 = extract<63:56>(v10826)
  t773 = extract<55:48>(v10826)
  t774 = extract<47:40>(v10826)
  t775 = extract<39:32>(v10826)
  t776 = extract<31:24>(v10826)
  t777 = extract<23:16>(v10826)
  t778 = extract<15:8>(v10826)
  t779 = extract<7:0>(v10974)
  t780 = (0x2 * extract<7:0>(v10974))
  t781 = (0x3 * extract<7:0>(v10974))
  t782 = (0x4 * extract<7:0>(v10974))
  t783 = (0x5 * extract<7:0>(v10974))
  t784 = (0x6 * extract<7:0>(v10974))
  t785 = (0x7 * extract<7:0>(v10974))
  t786 = (0x8 * extract<7:0>(v10974))
  t787 = (0x9 * extract<7:0>(v10974))
  t788 = (0xa * extract<7:0>(v10974))
  t789 = (0xb * extract<7:0>(v10974))
  t790 = (0xc * extract<7:0>(v10974))
  t791 = (0xd * extract<7:0>(v10974))
  t792 = (0xe * extract<7:0>(v10974))
  t793 = (0xf * extract<7:0>(v10974))
  t794 = (0x10 * extract<7:0>(v10974))
  t795 = (0x11 * extract<7:0>(v10974))
  t796 = (0x12 * extract<7:0>(v10974))
  t797 = (0x13 * extract<7:0>(v10974))
  t798 = (0x14 * extract<7:0>(v10974))
  t799 = (0x15 * extract<7:0>(v10974))
  t800 = (0x16 * extract<7:0>(v10974))
  t801 = (0x17 * extract<7:0>(v10974))
  t802 = (0x18 * extract<7:0>(v10974))
  t803 = (0x19 * extract<7:0>(v10974))
  t804 = (0x1a * extract<7:0>(v10974))
  t805 = (0x1b * extract<7:0>(v10974))
  t806 = (0x1c * extract<7:0>(v10974))
  t807 = (0x1d * extract<7:0>(v10974))
  t808 = (0x1e * extract<7:0>(v10974))
  t809 = (0x1f * extract<7:0>(v10974))
  t810 = (0x20 * extract<7:0>(v10974))
  t811 = (0x21 * extract<7:0>(v10974))
  t812 = (0x22 * extract<7:0>(v10974))
  t813 = (0x23 * extract<7:0>(v10974))
  t814 = (0x24 * extract<7:0>(v10974))
  t815 = (0x25 * extract<7:0>(v10974))
  t816 = (0x26 * extract<7:0>(v10974))
  t817 = (0x27 * extract<7:0>(v10974))
  t818 = (0x28 * extract<7:0>(v10974))
  t819 = (0x29 * extract<7:0>(v10974))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418f782e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ed4f74: mov rbp, rsp
    rbp = v2770;

    // 0x140ed4f83: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140ed4fa5: mov rcx, rax
    rcx = v2792;

    // 0x140ed4fa8: mov rdi, rax
    rdi = v2792;

    // 0x140ed4fc5: mov rdx, rcx
    rdx = v2889;

    // 0x140ed4fcf: mov rdx, rdi
    rdx = v2836;

    // 0x140ed4fd2: mov r13, rdi
    r13 = v2836;

    // 0x140ed4fdd: mov rdi, rdx
    rdi = v2928;

    // 0x140ed4fef: mov r14, rdi
    r14 = v2935;

    // 0x140ed5008: mov r8, rax
    r8 = v2988;

    // 0x140ed500b: xor r8, rdi
    r8 = v2990;

    // 0x140ed5012: mov rcx, r8
    rcx = v3001;

    // 0x140ed5019: mov rsi, r8
    rsi = v3001;

    // 0x140ed5030: or r10, rdx
    r10 = v3032;

    // 0x140ed5044: mov r8, rax
    r8 = v2988;

    // 0x140ed5047: xor r8, rdi
    r8 = v3057;

    // 0x140ed504e: mov rcx, r8
    rcx = v3068;

    // 0x140ed5055: mov rdx, r8
    rdx = v3068;

    // 0x140ed5073: mov r8, rax
    r8 = v2988;

    // 0x140ed5076: xor r8, rdi
    r8 = v3115;

    // 0x140ed507d: mov rcx, r8
    rcx = v3126;

    // 0x140ed5084: mov r9, r8
    r9 = v3126;

    // 0x140ed50b4: or rdi, rcx
    rdi = v3157;

    // 0x140ed50c5: xor rax, rdi
    rax = v3207;

    // 0x140ed50cc: mov rcx, rax
    rcx = v3216;

    // 0x140ed50d3: mov r8, rax
    r8 = v3216;

    // 0x140ed5102: mov rcx, rbx
    rcx = v3289;

    // 0x140ed5108: imul rcx, rax
    rcx = v3293;

    // 0x140ed510c: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140ed5145: mov rdi, rsi
    rdi = v3365;

    // 0x140ed514f: mov rdx, r9
    rdx = v3369;

    // 0x140ed5160: mov r10, rdi
    r10 = v3367;

    // 0x140ed5163: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140ed516e: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140ed5177: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140ed5180: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140ed5189: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x140ed5191: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140ed519d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140ed51ac: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140ed51b8: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140ed51c7: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140ed51e2: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140ed5200: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140ed520c: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x140ed5214: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140ed523a: mov rsi, qword ptr [rbp - 8]
    rsi = v2838;

    // 0x140ed5240: mov rdi, rsi
    rdi = v3615;

    // 0x140ed526c: or rcx, rdi
    rcx = v3679;

    // 0x140ed5272: imul rbx, rax
    rbx = v3693;

    // 0x140ed5276: mov rsi, r9
    rsi = v3369;

    // 0x140ed5286: mov r9, r10
    r9 = v3395;

    // 0x140ed529b: mov rcx, rdx
    rcx = v3748;

    // 0x140ed52a1: mov rdi, r8
    rdi = v3568;

    // 0x140ed52a4: mov rsi, r8
    rsi = v3568;

    // 0x140ed52a7: and rsi, r10
    rsi = t1;

    // 0x140ed52ae: mov rcx, r8
    rcx = v3568;

    // 0x140ed52b8: shr rcx, 0x29
    rcx = t2;

    // 0x140ed52cc: add rcx, rsi
    rcx = v3772;

    // 0x140ed52cf: mov rdx, r11
    rdx = v3449;

    // 0x140ed52d2: mov ebx, edx
    rbx = t3;

    // 0x140ed52d9: and ebx, esi
    rbx = t4;

    // 0x140ed52db: add r11d, ecx
    r11 = t5;

    // 0x140ed52de: and r11d, esi
    r11 = t6;

    // 0x140ed52e1: lea r14d, [rcx + rdx]
    r14 = t7;

    // 0x140ed52e5: add r14d, 8
    r14 = t8;

    // 0x140ed52e9: and r14d, esi
    r14 = t9;

    // 0x140ed52ec: mov r10, rdx
    r10 = v3834;

    // 0x140ed52ef: mov r8, rdx
    r8 = v3834;

    // 0x140ed52f6: shr r10, 0x18
    r10 = t10;

    // 0x140ed52fa: mov edi, r10d
    rdi = t11;

    // 0x140ed52fd: and edi, esi
    rdi = t12;

    // 0x140ed5305: mov rsi, rcx
    rsi = v3826;

    // 0x140ed5311: seta dl
    rdx = t13;

    // 0x140ed5314: add esi, edx
    rsi = t14;

    // 0x140ed5316: lea ebx, [rsi + r10]
    rbx = t15;

    // 0x140ed531a: and ebx, r13d
    rbx = t16;

    // 0x140ed5320: adc r10d, esi
    r10 = t17;

    // 0x140ed5323: mov r11d, r10d
    r11 = t17;

    // 0x140ed5326: shl r10, 0x18
    r10 = t18;

    // 0x140ed532a: or r14, r10
    r14 = t19;

    // 0x140ed532d: and r11d, r13d
    r11 = t20;

    // 0x140ed5330: mov r10, r8
    r10 = v3888;

    // 0x140ed5333: shr r10, 0x30
    r10 = t21;

    // 0x140ed533e: adc cx, r10w
    rcx = t22;

    // 0x140ed5347: seta r10b
    r10 = t23;

    // 0x140ed5353: sete dil
    rdi = t24;

    // 0x140ed5357: and edi, edx
    rdi = t25;

    // 0x140ed5359: or edi, r10d
    rdi = t26;

    // 0x140ed535c: add edi, ecx
    rdi = t27;

    // 0x140ed535e: shl rdi, 0x30
    rdi = t28;

    // 0x140ed536c: and r14, rcx
    r14 = t29;

    // 0x140ed536f: or r14, rdi
    r14 = t30;

    // 0x140ed5379: sub r11, r14
    r11 = t31;

    // 0x140ed537c: imul r11, rax
    r11 = v4123;

    // 0x140ed538e: sub r12, r14
    r12 = t32;

    // 0x140ed5391: sub r12, r11
    r12 = t33;

    // 0x140ed53c3: mov rdx, r15
    rdx = v3583;

    // 0x140ed53d1: mov r9, r15
    r9 = v3583;

    // 0x140ed542f: mov r13, r15
    r13 = v3583;

    // 0x140ed54b9: mov r9, qword ptr [rbp - 0x30]
    r9 = v2836;

    // 0x140ed54cb: mov rsi, qword ptr [rbp - 8]
    rsi = v2838;

    // 0x140ed54e0: lea rcx, [r11 + r14]
    rcx = t34;

    // 0x140ed54e4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2935;

    // 0x140ed54fa: or rax, rcx
    rax = v4729;

    // 0x140ed5504: mov rcx, rbx
    rcx = v4743;

    // 0x140ed550a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3395;

    // 0x140ed5512: mov rax, qword ptr [rcx + rax]
    rax = t35;

    // 0x140ed5527: mov r13, qword ptr [rbp - 0x48]
    r13 = v3305;

    // 0x140ed552e: mov rcx, rbx
    rcx = v4743;

    // 0x140ed5531: mov r12, rbx
    r12 = v4743;

    // 0x140ed5534: mov r11, qword ptr [rbp - 0x88]
    r11 = v3464;

    // 0x140ed553e: mov rax, rcx
    rax = v4791;

    // 0x140ed5555: mov rbx, rdi
    rbx = v4755;

    // 0x140ed555b: add rsi, rdx
    rsi = v4825;

    // 0x140ed5593: mov r15, r8
    r15 = v4889;

    // 0x140ed5596: mov r14, r9
    r14 = v4635;

    // 0x140ed55d8: sub r8, rcx
    r8 = v4967;

    // 0x140ed55de: add rdx, rcx
    rdx = v4983;

    // 0x140ed55e9: add rdx, r8
    rdx = v4991;

    // 0x140ed560e: imul rdx, qword ptr [rbp - 0x78]
    rdx = t36;

    // 0x140ed5613: mov rsi, rcx
    rsi = v5024;

    // 0x140ed561a: mov rdi, rdx
    rdi = v5046;

    // 0x140ed561d: lea r9, [rcx + rdx]
    r9 = v5046;

    // 0x140ed5621: add rcx, rdx
    rcx = v5046;

    // 0x140ed5624: add rcx, 0xc
    rcx = t37;

    // 0x140ed5628: shr rdx, 0x27
    rdx = t38;

    // 0x140ed562c: add edx, esi
    rdx = t39;

    // 0x140ed562e: and rdi, rax
    rdi = t40;

    // 0x140ed5631: and r9, rax
    r9 = t41;

    // 0x140ed5644: and rcx, rax
    rcx = t42;

    // 0x140ed564b: lea eax, [rdx + rsi]
    rax = t39;

    // 0x140ed5655: adc edx, esi
    rdx = t43;

    // 0x140ed5657: shl rdx, 0x27
    rdx = t44;

    // 0x140ed565b: sub rcx, r12
    rcx = t45;

    // 0x140ed565e: add rcx, rdx
    rcx = t46;

    // 0x140ed566e: mov r11, qword ptr [rbp - 0x28]
    r11 = v3451;

    // 0x140ed5672: mov r8, r11
    r8 = v5206;

    // 0x140ed5695: mov r9, r12
    r9 = v5232;

    // 0x140ed5698: xor r9, rax
    r9 = v5234;

    // 0x140ed569f: mov rcx, r9
    rcx = v5245;

    // 0x140ed56a6: mov rsi, r9
    rsi = v5245;

    // 0x140ed56ce: mov r9, r12
    r9 = v5232;

    // 0x140ed56d1: xor r9, r8
    r9 = v5295;

    // 0x140ed56d8: mov rcx, r9
    rcx = v5306;

    // 0x140ed56df: mov r15, r9
    r15 = v5306;

    // 0x140ed56fd: mov r9, r12
    r9 = v5232;

    // 0x140ed5700: xor r9, r8
    r9 = v5353;

    // 0x140ed5707: mov rcx, r9
    rcx = v5364;

    // 0x140ed570e: mov r10, r9
    r10 = v5364;

    // 0x140ed5756: mov rdi, r11
    rdi = v5206;

    // 0x140ed576c: or r8, rcx
    r8 = v5395;

    // 0x140ed577c: mov r9, r12
    r9 = v5232;

    // 0x140ed577f: xor r9, r8
    r9 = v5488;

    // 0x140ed5786: mov rcx, r9
    rcx = v5499;

    // 0x140ed578d: mov r11, r9
    r11 = v5499;

    // 0x140ed57c6: imul rdx, rcx
    rdx = v5276;

    // 0x140ed57cd: sub rsi, r10
    rsi = v5592;

    // 0x140ed57d6: add rax, r10
    rax = v5616;

    // 0x140ed57d9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4891;

    // 0x140ed57e1: add rax, rsi
    rax = v5624;

    // 0x140ed5837: mov r8, r14
    r8 = v4893;

    // 0x140ed5841: mov rcx, r8
    rcx = v5726;

    // 0x140ed5848: mov r9, r8
    r9 = v5726;

    // 0x140ed5852: add rax, rsi
    rax = v5703;

    // 0x140ed5863: mov rbx, r9
    rbx = v5781;

    // 0x140ed5870: mov r8, r14
    r8 = v4893;

    // 0x140ed587a: mov rcx, r8
    rcx = v5798;

    // 0x140ed5881: mov rsi, r8
    rsi = v5798;

    // 0x140ed5898: mov r9, r14
    r9 = v4893;

    // 0x140ed58a2: mov rcx, r9
    rcx = v5845;

    // 0x140ed58a9: mov r11, r9
    r11 = v5845;

    // 0x140ed58fb: mov r11, r14
    r11 = v4893;

    // 0x140ed5905: mov rcx, r11
    rcx = v5964;

    // 0x140ed590c: mov rbx, r11
    rbx = v5964;

    // 0x140ed5913: shr rbx, cl
    rbx = v5979;

    // 0x140ed5952: mov rcx, r14
    rcx = v6065;

    // 0x140ed5959: mov r9, r14
    r9 = v6065;

    // 0x140ed5960: shr r9, cl
    r9 = v6080;

    // 0x140ed5990: mov r10, rcx
    r10 = v6146;

    // 0x140ed59a1: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3490;

    // 0x140ed59a8: mov r11, r8
    r11 = v6168;

    // 0x140ed59ab: xor r11, rsi
    r11 = t47;

    // 0x140ed59ae: imul r11, rsi
    r11 = t48;

    // 0x140ed59b2: mov rcx, r11
    rcx = v6179;

    // 0x140ed59b5: shr rcx, 0x3c
    rcx = t49;

    // 0x140ed59b9: mov r9, r11
    r9 = v6179;

    // 0x140ed59bc: shr r9, 0x20
    r9 = t50;

    // 0x140ed59c0: shr r9, cl
    r9 = t51;

    // 0x140ed59cd: mov r14, r8
    r14 = v6168;

    // 0x140ed59d0: mov rax, r8
    rax = v6168;

    // 0x140ed59d3: xor r14, rbx
    r14 = t52;

    // 0x140ed59d6: imul r14, rbx
    r14 = t53;

    // 0x140ed59da: mov rcx, r14
    rcx = v6221;

    // 0x140ed59dd: shr rcx, 0x3c
    rcx = t54;

    // 0x140ed59e1: mov r8, r14
    r8 = v6221;

    // 0x140ed59e4: shr r8, 0x20
    r8 = t55;

    // 0x140ed59e8: shr r8, cl
    r8 = t56;

    // 0x140ed59eb: xor r9, r11
    r9 = t57;

    // 0x140ed59ee: imul r9, rsi
    r9 = t58;

    // 0x140ed59f2: xor r8, r14
    r8 = t59;

    // 0x140ed59f5: imul r8, rbx
    r8 = t60;

    // 0x140ed59f9: xor r9, r8
    r9 = t61;

    // 0x140ed5a06: xor rsi, r9
    rsi = t62;

    // 0x140ed5a13: mov r11, rax
    r11 = v6212;

    // 0x140ed5a16: xor r11, r9
    r11 = t63;

    // 0x140ed5a19: imul r11, r9
    r11 = t64;

    // 0x140ed5a1d: mov rcx, r11
    rcx = v6299;

    // 0x140ed5a20: shr rcx, 0x3c
    rcx = t65;

    // 0x140ed5a24: mov rbx, r11
    rbx = v6299;

    // 0x140ed5a27: shr rbx, 0x20
    rbx = t66;

    // 0x140ed5a2b: shr rbx, cl
    rbx = t67;

    // 0x140ed5a2e: xor rbx, r11
    rbx = t68;

    // 0x140ed5a31: imul rbx, r9
    rbx = t69;

    // 0x140ed5a35: xor rbx, r8
    rbx = t70;

    // 0x140ed5a42: xor r9, rbx
    r9 = t71;

    // 0x140ed5a4f: mov rbx, rax
    rbx = v6212;

    // 0x140ed5a52: mov rdi, rax
    rdi = v6212;

    // 0x140ed5a55: xor rbx, r11
    rbx = t72;

    // 0x140ed5a58: imul rbx, r11
    rbx = t73;

    // 0x140ed5a5c: mov rcx, rbx
    rcx = v6368;

    // 0x140ed5a5f: shr rcx, 0x3c
    rcx = t74;

    // 0x140ed5a63: mov r14, rbx
    r14 = v6368;

    // 0x140ed5a66: shr r14, 0x20
    r14 = t75;

    // 0x140ed5a6a: shr r14, cl
    r14 = t76;

    // 0x140ed5a6d: or r9, rsi
    r9 = t77;

    // 0x140ed5a70: xor r14, rbx
    r14 = t78;

    // 0x140ed5a73: imul r14, r11
    r14 = t79;

    // 0x140ed5a77: xor r14, r8
    r14 = t80;

    // 0x140ed5a84: xor rcx, r14
    rcx = t81;

    // 0x140ed5a8e: mov r13, qword ptr [rbp - 0x18]
    r13 = v3395;

    // 0x140ed5aa3: sub rsi, rdx
    rsi = v6457;

    // 0x140ed5aac: or rcx, r9
    rcx = t82;

    // 0x140ed5aaf: sete al
    rax = t83;

    // 0x140ed5abc: mov r11, rdi
    r11 = v6359;

    // 0x140ed5abf: xor r11, r9
    r11 = t84;

    // 0x140ed5ac2: imul r11, r9
    r11 = t85;

    // 0x140ed5ac6: mov rcx, r11
    rcx = v6498;

    // 0x140ed5ac9: shr rcx, 0x3c
    rcx = t86;

    // 0x140ed5acd: mov rdi, r11
    rdi = v6498;

    // 0x140ed5ad0: shr rdi, 0x20
    rdi = t87;

    // 0x140ed5ad4: shr rdi, cl
    rdi = t88;

    // 0x140ed5ad7: xor rdi, r11
    rdi = t89;

    // 0x140ed5ada: imul rdi, r9
    rdi = t90;

    // 0x140ed5ade: xor rdi, r8
    rdi = t91;

    // 0x140ed5ae8: add rsi, rdx
    rsi = v6431;

    // 0x140ed5aeb: mov rcx, rdi
    rcx = v6538;

    // 0x140ed5aee: sub rcx, rsi
    rcx = v6564;

    // 0x140ed5afb: add rdx, rcx
    rdx = t92;

    // 0x140ed5b08: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3834;

    // 0x140ed5b0c: mov r11, rdi
    r11 = v6586;

    // 0x140ed5b0f: xor r11, r9
    r11 = t93;

    // 0x140ed5b12: imul r11, r9
    r11 = t94;

    // 0x140ed5b16: mov rcx, r11
    rcx = v6597;

    // 0x140ed5b19: shr rcx, 0x3c
    rcx = t95;

    // 0x140ed5b1d: mov r8, r11
    r8 = v6597;

    // 0x140ed5b20: shr r8, 0x20
    r8 = t96;

    // 0x140ed5b24: shr r8, cl
    r8 = t97;

    // 0x140ed5b27: xor r8, r11
    r8 = t98;

    // 0x140ed5b34: mov r14, rdi
    r14 = v6586;

    // 0x140ed5b37: xor r14, rbx
    r14 = t99;

    // 0x140ed5b3a: imul r14, rbx
    r14 = t100;

    // 0x140ed5b3e: mov rcx, r14
    rcx = v6644;

    // 0x140ed5b41: shr rcx, 0x3c
    rcx = t101;

    // 0x140ed5b45: mov r11, r14
    r11 = v6644;

    // 0x140ed5b48: shr r11, 0x20
    r11 = t102;

    // 0x140ed5b4c: shr r11, cl
    r11 = t103;

    // 0x140ed5b4f: imul r8, r9
    r8 = t104;

    // 0x140ed5b53: xor r11, r14
    r11 = t105;

    // 0x140ed5b56: imul r11, rbx
    r11 = t106;

    // 0x140ed5b5a: xor r8, r11
    r8 = t107;

    // 0x140ed5b67: mov rbx, rdi
    rbx = v6586;

    // 0x140ed5b6a: xor rbx, r9
    rbx = t108;

    // 0x140ed5b6d: imul rbx, r9
    rbx = t109;

    // 0x140ed5b71: mov rcx, rbx
    rcx = v6706;

    // 0x140ed5b74: shr rcx, 0x3c
    rcx = t110;

    // 0x140ed5b78: mov r14, rbx
    r14 = v6706;

    // 0x140ed5b7b: shr r14, 0x20
    r14 = t111;

    // 0x140ed5b7f: shr r14, cl
    r14 = t112;

    // 0x140ed5b8c: xor rcx, r8
    rcx = t113;

    // 0x140ed5b8f: xor r14, rbx
    r14 = t114;

    // 0x140ed5b92: imul r14, r9
    r14 = t115;

    // 0x140ed5b96: xor r14, r11
    r14 = t116;

    // 0x140ed5ba3: xor r8, r14
    r8 = t117;

    // 0x140ed5ba6: or r8, rcx
    r8 = t118;

    // 0x140ed5bb3: mov rbx, rdi
    rbx = v6586;

    // 0x140ed5bb6: xor rbx, r9
    rbx = t119;

    // 0x140ed5bb9: imul rbx, r9
    rbx = t120;

    // 0x140ed5bbd: mov rcx, rbx
    rcx = v6789;

    // 0x140ed5bc0: shr rcx, 0x3c
    rcx = t121;

    // 0x140ed5bc4: mov r14, rbx
    r14 = v6789;

    // 0x140ed5bc7: shr r14, 0x20
    r14 = t122;

    // 0x140ed5bcb: shr r14, cl
    r14 = t123;

    // 0x140ed5bce: xor r14, rbx
    r14 = t124;

    // 0x140ed5bd1: imul r14, r9
    r14 = t125;

    // 0x140ed5bd5: xor r14, r11
    r14 = t126;

    // 0x140ed5be2: xor rcx, r14
    rcx = t127;

    // 0x140ed5bf0: or rcx, r8
    rcx = t128;

    // 0x140ed5bf8: sete al
    rax = t129;

    // 0x140ed5c0c: mov r9, rdi
    r9 = v6586;

    // 0x140ed5c0f: xor r9, r8
    r9 = t130;

    // 0x140ed5c12: imul r9, r8
    r9 = t131;

    // 0x140ed5c16: mov rcx, r9
    rcx = v6907;

    // 0x140ed5c19: shr rcx, 0x3c
    rcx = t132;

    // 0x140ed5c1d: mov rdi, r9
    rdi = v6907;

    // 0x140ed5c20: shr rdi, 0x20
    rdi = t133;

    // 0x140ed5c24: shr rdi, cl
    rdi = t134;

    // 0x140ed5c27: xor rdi, r9
    rdi = t135;

    // 0x140ed5c2a: imul rdi, r8
    rdi = t136;

    // 0x140ed5c2e: xor rdi, r11
    rdi = t137;

    // 0x140ed5c38: add rdx, rsi
    rdx = v6556;

    // 0x140ed5c3b: mov rcx, rdi
    rcx = v6947;

    // 0x140ed5c3e: sub rcx, rdx
    rcx = v6973;

    // 0x140ed5c4b: add rsi, rcx
    rsi = t138;

    // 0x140ed5c5c: mov r10, qword ptr [rbp - 0x50]
    r10 = v3410;

    // 0x140ed5c60: mov r11, r10
    r11 = v6999;

    // 0x140ed5c63: xor r11, r8
    r11 = t139;

    // 0x140ed5c66: imul r11, r8
    r11 = t140;

    // 0x140ed5c6a: mov rcx, r11
    rcx = v7010;

    // 0x140ed5c6d: shr rcx, 0x3c
    rcx = t141;

    // 0x140ed5c71: mov r9, r11
    r9 = v7010;

    // 0x140ed5c74: shr r9, 0x20
    r9 = t142;

    // 0x140ed5c78: shr r9, cl
    r9 = t143;

    // 0x140ed5c7b: add rsi, rdx
    rsi = v6965;

    // 0x140ed5c7e: xor r9, r11
    r9 = t144;

    // 0x140ed5c81: imul r9, r8
    r9 = t145;

    // 0x140ed5c8f: mov r11, r10
    r11 = v6999;

    // 0x140ed5c92: xor r11, r8
    r11 = t146;

    // 0x140ed5c95: imul r11, r8
    r11 = t147;

    // 0x140ed5c99: mov rcx, r11
    rcx = v7069;

    // 0x140ed5c9c: shr rcx, 0x3c
    rcx = t148;

    // 0x140ed5ca0: mov rdx, r11
    rdx = v7069;

    // 0x140ed5ca3: shr rdx, 0x20
    rdx = t149;

    // 0x140ed5ca7: shr rdx, cl
    rdx = t150;

    // 0x140ed5caa: xor rdx, r11
    rdx = t151;

    // 0x140ed5cad: imul rdx, r8
    rdx = t152;

    // 0x140ed5cb1: xor r9, rdx
    r9 = t153;

    // 0x140ed5cbe: xor r8, r9
    r8 = t154;

    // 0x140ed5ccb: mov rbx, r10
    rbx = v6999;

    // 0x140ed5cce: xor rbx, r11
    rbx = t155;

    // 0x140ed5cd1: imul rbx, r11
    rbx = t156;

    // 0x140ed5cd5: mov rcx, rbx
    rcx = v7136;

    // 0x140ed5cd8: shr rcx, 0x3c
    rcx = t157;

    // 0x140ed5cdc: mov r9, rbx
    r9 = v7136;

    // 0x140ed5cdf: shr r9, 0x20
    r9 = t158;

    // 0x140ed5ce3: shr r9, cl
    r9 = t159;

    // 0x140ed5ce6: xor r9, rbx
    r9 = t160;

    // 0x140ed5ce9: imul r9, r11
    r9 = t161;

    // 0x140ed5ced: xor r9, rdx
    r9 = t162;

    // 0x140ed5cfa: mov rbx, r10
    rbx = v6999;

    // 0x140ed5cfd: xor rbx, r11
    rbx = t163;

    // 0x140ed5d00: imul rbx, r11
    rbx = t164;

    // 0x140ed5d04: mov rcx, rbx
    rcx = v7194;

    // 0x140ed5d07: shr rcx, 0x3c
    rcx = t165;

    // 0x140ed5d0b: mov r14, rbx
    r14 = v7194;

    // 0x140ed5d0e: shr r14, 0x20
    r14 = t166;

    // 0x140ed5d12: shr r14, cl
    r14 = t167;

    // 0x140ed5d1f: xor rcx, r9
    rcx = t168;

    // 0x140ed5d22: or rcx, r8
    rcx = t169;

    // 0x140ed5d25: xor r14, rbx
    r14 = t170;

    // 0x140ed5d28: imul r14, r11
    r14 = t171;

    // 0x140ed5d2c: xor r14, rdx
    r14 = t172;

    // 0x140ed5d39: xor r8, r14
    r8 = t173;

    // 0x140ed5d3c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4891;

    // 0x140ed5d42: mov r13, qword ptr [rbp - 0x48]
    r13 = v3305;

    // 0x140ed5d53: sub r11, rsi
    r11 = v7279;

    // 0x140ed5d5d: mov r14, rax
    r14 = v7289;

    // 0x140ed5d62: or r8, rcx
    r8 = t174;

    // 0x140ed5d65: sete al
    rax = t175;

    // 0x140ed5d72: mov r9, r10
    r9 = v6999;

    // 0x140ed5d75: xor r9, r8
    r9 = t176;

    // 0x140ed5d78: imul r9, r8
    r9 = t177;

    // 0x140ed5d7c: mov rcx, r9
    rcx = v7324;

    // 0x140ed5d7f: shr rcx, 0x3c
    rcx = t178;

    // 0x140ed5d83: mov rbx, r9
    rbx = v7324;

    // 0x140ed5d86: shr rbx, 0x20
    rbx = t179;

    // 0x140ed5d8a: shr rbx, cl
    rbx = t180;

    // 0x140ed5d8d: xor rbx, r9
    rbx = t181;

    // 0x140ed5d90: imul rbx, r8
    rbx = t182;

    // 0x140ed5d94: xor rbx, rdx
    rbx = t183;

    // 0x140ed5d97: add r11, rsi
    r11 = v7039;

    // 0x140ed5d9a: sub rbx, r11
    rbx = v7364;

    // 0x140ed5da7: add rdx, rbx
    rdx = t184;

    // 0x140ed5db4: xor r12, rsi
    r12 = v7397;

    // 0x140ed5dbb: mov rcx, r12
    rcx = v7406;

    // 0x140ed5dc2: mov r8, r12
    r8 = v7406;

    // 0x140ed5dce: mov rbx, qword ptr [rbp - 8]
    rbx = v5560;

    // 0x140ed5de2: mov r9, rax
    r9 = v7435;

    // 0x140ed5de5: sub r8, r11
    r8 = v7462;

    // 0x140ed5de8: sub r8, rdx
    r8 = v7475;

    // 0x140ed5df8: add r11, qword ptr [rbp - 0x90]
    r11 = v3397;

    // 0x140ed5dff: add r11, rdx
    r11 = v7501;

    // 0x140ed5e13: mov r15, rbx
    r15 = v7444;

    // 0x140ed5e16: add rcx, rax
    rcx = v7519;

    // 0x140ed5e1d: mov r12, r13
    r12 = v7270;

    // 0x140ed5e29: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4931;

    // 0x140ed5e3d: mov rsi, r10
    rsi = v6999;

    // 0x140ed5e40: imul rax, r10
    rax = t185;

    // 0x140ed5e44: sub rax, rdx
    rax = v7584;

    // 0x140ed5e47: mov r11, qword ptr [rbp - 0x20]
    r11 = v6146;

    // 0x140ed5e4f: add rax, rdx
    rax = v7573;

    // 0x140ed5e5c: imul rcx, r10
    rcx = t186;

    // 0x140ed5e60: sub rcx, rax
    rcx = v7612;

    // 0x140ed5e63: mov r8, qword ptr [rbp - 0x30]
    r8 = v6439;

    // 0x140ed5e6b: mov rbx, r9
    rbx = v7473;

    // 0x140ed5e6e: mov r10, r9
    r10 = v7473;

    // 0x140ed5e7c: or rbx, r14
    rbx = v7295;

    // 0x140ed5e7f: mov r9, qword ptr [rbp - 0x18]
    r9 = v6878;

    // 0x140ed5e83: mov r13, qword ptr [rbp - 0x38]
    r13 = v6845;

    // 0x140ed5e87: or r9, r13
    r9 = v7665;

    // 0x140ed5e8a: mov rdx, r9
    rdx = v7667;

    // 0x140ed5e94: or rdx, rbx
    rdx = v7656;

    // 0x140ed5e9e: sub rsi, rax
    rsi = v7582;

    // 0x140ed5ea1: sub rsi, rcx
    rsi = v7705;

    // 0x140ed5eb5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3451;

    // 0x140ed5eb9: sub rdi, rax
    rdi = v7734;

    // 0x140ed5ebf: add rax, rcx
    rax = v7626;

    // 0x140ed5ec2: sub rdi, rcx
    rdi = v7744;

    // 0x140ed5ec5: add rax, rsi
    rax = v7721;

    // 0x140ed5ec8: sub rdi, rsi
    rdi = v7760;

    // 0x140ed5ee0: add rcx, rax
    rcx = v7768;

    // 0x140ed5ef1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3423;

    // 0x140ed5ef5: imul rax, rcx
    rax = t187;

    // 0x140ed5ef9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3555;

    // 0x140ed5efd: sub rax, rdx
    rax = t188;

    // 0x140ed5f04: add rax, rdx
    rax = v7836;

    // 0x140ed5f07: sub rcx, rax
    rcx = t189;

    // 0x140ed5f0a: mov rdx, r8
    rdx = v7624;

    // 0x140ed5f0d: or rdx, r14
    rdx = v7295;

    // 0x140ed5f14: or rdx, r10
    rdx = v7632;

    // 0x140ed5f17: or rdx, r9
    rdx = v7667;

    // 0x140ed5f25: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3529;

    // 0x140ed5f2c: sub rdx, rax
    rdx = t190;

    // 0x140ed5f2f: add rax, rcx
    rax = v7850;

    // 0x140ed5f32: sub rdx, rcx
    rdx = v7917;

    // 0x140ed5f39: add rdx, rax
    rdx = v7925;

    // 0x140ed5f40: mov rcx, r15
    rcx = v7531;

    // 0x140ed5f43: or rcx, rbx
    rcx = v7656;

    // 0x140ed5f50: mov rax, qword ptr [rbp - 0x68]
    rax = v3436;

    // 0x140ed5f54: imul rdx, rax
    rdx = t191;

    // 0x140ed5f5c: mov rsi, rcx
    rsi = v7966;

    // 0x140ed5f63: add rdx, rax
    rdx = v7975;

    // 0x140ed5f6a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3834;

    // 0x140ed5f6e: mov rax, rdx
    rax = v8017;

    // 0x140ed5f71: shr rax, 0x25
    rax = t192;

    // 0x140ed5f75: lea rcx, [rdx - 1]
    rcx = t193;

    // 0x140ed5f79: mov r9, rdx
    r9 = v8017;

    // 0x140ed5f86: and rcx, rdi
    rcx = t194;

    // 0x140ed5f8e: setne dl
    rdx = t195;

    // 0x140ed5f91: add eax, edx
    rax = t196;

    // 0x140ed5f93: dec eax
    rax = t197;

    // 0x140ed5f95: shl rax, 0x25
    rax = t198;

    // 0x140ed5f99: or rax, rcx
    rax = t199;

    // 0x140ed5fa6: imul rcx, rax
    rcx = t200;

    // 0x140ed5faa: sub rcx, r9
    rcx = t201;

    // 0x140ed5fb1: sub rax, r9
    rax = t202;

    // 0x140ed5fb4: sub rax, rcx
    rax = v8107;

    // 0x140ed5fbb: add rax, rcx
    rax = v8103;

    // 0x140ed5fbe: lea rcx, [rax + r9]
    rcx = v8030;

    // 0x140ed5fc5: mov rdx, rsi
    rdx = v7985;

    // 0x140ed5fc8: or rdx, qword ptr [rbp - 0x18]
    rdx = v6878;

    // 0x140ed5fd0: add rdx, rcx
    rdx = v8135;

    // 0x140ed5fda: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4931;

    // 0x140ed5fe4: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3503;

    // 0x140ed5fe8: or eax, esi
    rax = t203;

    // 0x140ed5fea: lea edi, [r11 + rsi]
    rdi = t204;

    // 0x140ed5fee: mov edx, edi
    rdx = t204;

    // 0x140ed5ffc: and edx, ecx
    rdx = t205;

    // 0x140ed6000: mov r14, rsi
    r14 = v8181;

    // 0x140ed6003: shr r14, 0x18
    r14 = t206;

    // 0x140ed6007: mov r9, r11
    r9 = v8177;

    // 0x140ed6014: lea ebx, [r9 + r14]
    rbx = t207;

    // 0x140ed6018: or r9d, r14d
    r9 = t208;

    // 0x140ed601f: seta cl
    rcx = t209;

    // 0x140ed6027: seta r12b
    r12 = t210;

    // 0x140ed602b: add ebx, ecx
    rbx = t211;

    // 0x140ed602d: mov edx, ebx
    rdx = t211;

    // 0x140ed602f: sub ebx, r9d
    rbx = t212;

    // 0x140ed6032: sub ebx, r12d
    rbx = t213;

    // 0x140ed6035: mov r8d, ebx
    r8 = t213;

    // 0x140ed6038: shl rbx, 0x18
    rbx = t214;

    // 0x140ed603c: or rdi, rbx
    rdi = v8333;

    // 0x140ed6044: and edx, eax
    rdx = t215;

    // 0x140ed6046: and r8d, eax
    r8 = t216;

    // 0x140ed604d: shr rsi, 0x30
    rsi = t217;

    // 0x140ed6054: or ebx, esi
    rbx = t218;

    // 0x140ed605b: seta al
    rax = t219;

    // 0x140ed6068: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5638;

    // 0x140ed606f: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5755;

    // 0x140ed607a: add r14d, ecx
    r14 = t220;

    // 0x140ed6087: sete r10b
    r10 = t221;

    // 0x140ed608b: and r10d, ecx
    r10 = t222;

    // 0x140ed608e: or r10d, eax
    r10 = t223;

    // 0x140ed6096: seta al
    rax = t224;

    // 0x140ed6099: add r9d, r12d
    r9 = t225;

    // 0x140ed609c: neg r9d
    r9 = t226;

    // 0x140ed60a8: sete cl
    rcx = t227;

    // 0x140ed60ab: and ecx, r12d
    rcx = t228;

    // 0x140ed60ae: or ecx, eax
    rcx = t229;

    // 0x140ed60b0: add ecx, ebx
    rcx = t230;

    // 0x140ed60b2: add r11d, esi
    r11 = t231;

    // 0x140ed60b5: add r11d, r10d
    r11 = t232;

    // 0x140ed60b8: sub r11d, ecx
    r11 = t233;

    // 0x140ed60bb: shl r11, 0x30
    r11 = t234;

    // 0x140ed60c9: and rdi, rax
    rdi = t235;

    // 0x140ed60cc: or rdi, r11
    rdi = t236;

    // 0x140ed60d9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3477;

    // 0x140ed60dd: imul rax, rdx
    rax = t237;

    // 0x140ed60e1: sub rax, rdi
    rax = t238;

    // 0x140ed60e4: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6146;

    // 0x140ed60ec: sub rdx, rdi
    rdx = t239;

    // 0x140ed60ef: lea rcx, [rax + rdi]
    rcx = v8583;

    // 0x140ed60f3: sub rdx, rax
    rdx = v8612;

    // 0x140ed60f6: mov rax, qword ptr [rbp - 0xd8]
    rax = v7893;

    // 0x140ed60fd: or rax, qword ptr [rbp - 8]
    rax = v7531;

    // 0x140ed6105: add rdx, rcx
    rdx = v8620;

    // 0x140ed6124: mov r9, qword ptr [rbp - 0x138]
    r9 = v2794;

    // 0x140ed613c: add rax, rdi
    rax = v8681;

    // 0x140ed6143: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6845;

    // 0x140ed6147: or rsi, qword ptr [rbp - 0x30]
    rsi = v6439;

    // 0x140ed614b: lea rdx, [rdi + r9]
    rdx = v8681;

    // 0x140ed614f: sub rdx, rax
    rdx = v8710;

    // 0x140ed6172: add rsi, rdi
    rsi = v8681;

    // 0x140ed6175: add r8, rdi
    r8 = v8681;

    // 0x140ed6178: sub rsi, rax
    rsi = v8736;

    // 0x140ed617b: sub r8, rax
    r8 = v8744;

    // 0x140ed617e: add rax, rcx
    rax = v8664;

    // 0x140ed6181: sub rsi, rdx
    rsi = v8752;

    // 0x140ed6184: sub r8, rdx
    r8 = v8760;

    // 0x140ed6187: add rax, rdx
    rax = v8768;

    // 0x140ed618f: sub r8, rsi
    r8 = v8784;

    // 0x140ed6192: add rax, rsi
    rax = v8792;

    // 0x140ed61a7: add r11, r8
    r11 = v8822;

    // 0x140ed61af: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4761;

    // 0x140ed61b6: lea eax, [rsi + rcx]
    rax = t240;

    // 0x140ed61b9: mov r10d, eax
    r10 = t240;

    // 0x140ed61c1: and r10d, edi
    r10 = t241;

    // 0x140ed61c4: and eax, 0x6cf2d3
    rax = t242;

    // 0x140ed61c9: add eax, eax
    rax = t243;

    // 0x140ed61cb: lea edx, [rsi + 0x57e496]
    rdx = t244;

    // 0x140ed61d1: and edx, edi
    rdx = t245;

    // 0x140ed61d3: neg eax
    rax = t246;

    // 0x140ed61d5: add eax, esi
    rax = t247;

    // 0x140ed61d7: add eax, 0x57e496
    rax = t248;

    // 0x140ed61dc: and eax, edi
    rax = t249;

    // 0x140ed61de: mov r8, rsi
    r8 = v8844;

    // 0x140ed61e1: mov rbx, rsi
    rbx = v8844;

    // 0x140ed61e4: shr r8, 0x18
    r8 = t250;

    // 0x140ed61f1: setb r9b
    r9 = t251;

    // 0x140ed61fb: setb r15b
    r15 = t252;

    // 0x140ed61ff: lea esi, [r15 + r8]
    rsi = t253;

    // 0x140ed6203: lea ecx, [rsi + r9]
    rcx = t254;

    // 0x140ed6207: and ecx, edi
    rcx = t255;

    // 0x140ed6209: shr r10d, 0x17
    r10 = t256;

    // 0x140ed620d: lea r13d, [r15 + r8]
    r13 = t257;

    // 0x140ed6211: add r13d, 0xffdc3a46
    r13 = t258;

    // 0x140ed6218: and r13d, edi
    r13 = t259;

    // 0x140ed621b: lea r14d, [r10 + rsi*2]
    r14 = t260;

    // 0x140ed621f: add r14d, 0xffb8748c
    r14 = t261;

    // 0x140ed6226: and r14d, 0x4f70d7
    r14 = t262;

    // 0x140ed6232: seta r10b
    r10 = t263;

    // 0x140ed6236: lea edx, [r9 + rsi]
    rdx = t264;

    // 0x140ed623a: add edx, 0xff83f2b1
    rdx = t265;

    // 0x140ed6240: mov r12d, edx
    r12 = t265;

    // 0x140ed6243: and r12d, edi
    r12 = t266;

    // 0x140ed6246: sub edx, r10d
    rdx = t267;

    // 0x140ed6249: sub edx, r14d
    rdx = t268;

    // 0x140ed624c: and edi, edx
    rdi = t269;

    // 0x140ed624e: shl rdx, 0x18
    rdx = t270;

    // 0x140ed6252: or rax, rdx
    rax = t271;

    // 0x140ed6255: shr rbx, 0x30
    rbx = t272;

    // 0x140ed6261: sete dl
    rdx = t273;

    // 0x140ed6264: and edx, r15d
    rdx = t274;

    // 0x140ed6271: setb r15b
    r15 = t275;

    // 0x140ed6275: or r15d, edx
    r15 = t276;

    // 0x140ed6278: add r15d, ebx
    r15 = t277;

    // 0x140ed6283: sete dl
    rdx = t278;

    // 0x140ed6286: and edx, r9d
    rdx = t279;

    // 0x140ed6292: setb cl
    rcx = t280;

    // 0x140ed6295: or ecx, edx
    rcx = t281;

    // 0x140ed6297: shr r13d, 0x17
    r13 = t282;

    // 0x140ed629b: lea edx, [r13 + r15*2 + 0x7034]
    rdx = t283;

    // 0x140ed62a3: and edx, 0x1251
    rdx = t284;

    // 0x140ed62a9: add r14d, r10d
    r14 = t285;

    // 0x140ed62ac: neg r14d
    r14 = t286;

    // 0x140ed62b8: sete sil
    rsi = t287;

    // 0x140ed62bc: and esi, r10d
    rsi = t288;

    // 0x140ed62c4: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2673;

    // 0x140ed62cb: mov r9, qword ptr [rbp - 0x10]
    r9 = v7533;

    // 0x140ed62d2: mov r9, qword ptr [rbp - 0x50]
    r9 = v7809;

    // 0x140ed62da: mov r9, qword ptr [rbp - 0x58]
    r9 = v7945;

    // 0x140ed62e2: mov r9, qword ptr [rbp - 0x68]
    r9 = v7998;

    // 0x140ed62ea: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8158;

    // 0x140ed62f8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8643;

    // 0x140ed630a: seta bl
    rbx = t289;

    // 0x140ed630d: or ebx, esi
    rbx = t290;

    // 0x140ed630f: add ebx, edx
    rbx = t291;

    // 0x140ed6311: add ecx, r15d
    rcx = t292;

    // 0x140ed6314: sub ecx, ebx
    rcx = t293;

    // 0x140ed6320: and rax, rdx
    rax = t294;

    // 0x140ed6323: add ecx, 0x4142
    rcx = t295;

    // 0x140ed6329: shl rcx, 0x30
    rcx = t296;

    // 0x140ed632d: or rax, rcx
    rax = t297;

    // 0x140ed633a: and rdx, rax
    rdx = t298;

    // 0x140ed633d: shr rax, 0x29
    rax = t299;

    // 0x140ed634b: imul rcx, rax
    rcx = t300;

    // 0x140ed6359: imul rsi, rdx
    rsi = t301;

    // 0x140ed635d: add rsi, rcx
    rsi = t302;

    // 0x140ed6360: mov rax, qword ptr [rbp - 0x20]
    rax = v6146;

    // 0x140ed6364: mov r13, qword ptr [rbp - 0x30]
    r13 = v6439;

    // 0x140ed6368: or rax, r13
    rax = v9499;

    // 0x140ed636b: or rax, qword ptr [rbp - 0xa8]
    rax = v7667;

    // 0x140ed637c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3490;

    // 0x140ed6383: imul rdx, rcx
    rdx = t303;

    // 0x140ed6387: sub rcx, rsi
    rcx = t304;

    // 0x140ed638e: sub rdx, rsi
    rdx = t305;

    // 0x140ed6391: add rsi, rcx
    rsi = v9489;

    // 0x140ed6394: sub rdx, rcx
    rdx = v9535;

    // 0x140ed6397: mov r12, qword ptr [rbp - 0x28]
    r12 = v7966;

    // 0x140ed639f: add rdx, rsi
    rdx = v9543;

    // 0x140ed63a2: mov r14, qword ptr [rbp - 0x78]
    r14 = v3503;

    // 0x140ed63a6: mov rcx, r14
    rcx = v9573;

    // 0x140ed63b3: and rcx, rsi
    rcx = t306;

    // 0x140ed63c0: add r8, r14
    r8 = t307;

    // 0x140ed63c3: and r8, rsi
    r8 = t308;

    // 0x140ed63c6: mov rdi, r14
    rdi = v9573;

    // 0x140ed63c9: shr rdi, 0x25
    rdi = t309;

    // 0x140ed63d0: mov esi, edi
    rsi = t310;

    // 0x140ed63d2: adc esi, -1
    rsi = t311;

    // 0x140ed63d5: shl rsi, 0x25
    rsi = t312;

    // 0x140ed63e3: mov r15, qword ptr [rbp - 0x70]
    r15 = v3834;

    // 0x140ed63e7: mov r11, r15
    r11 = v9641;

    // 0x140ed63ea: xor r11, r9
    r11 = t313;

    // 0x140ed63ed: imul r11, r9
    r11 = t314;

    // 0x140ed63f1: mov rcx, r11
    rcx = v9652;

    // 0x140ed63f4: shr rcx, 0x3c
    rcx = t315;

    // 0x140ed63f8: mov r10, r11
    r10 = v9652;

    // 0x140ed63fb: shr r10, 0x20
    r10 = t316;

    // 0x140ed63ff: shr r10, cl
    r10 = t317;

    // 0x140ed6402: or rsi, r8
    rsi = t318;

    // 0x140ed640f: xor r15, r8
    r15 = t319;

    // 0x140ed6412: imul r15, r8
    r15 = t320;

    // 0x140ed6416: mov rcx, r15
    rcx = v9697;

    // 0x140ed6419: shr rcx, 0x3c
    rcx = t321;

    // 0x140ed641d: mov rbx, r15
    rbx = v9697;

    // 0x140ed6420: shr rbx, 0x20
    rbx = t322;

    // 0x140ed6424: shr rbx, cl
    rbx = t323;

    // 0x140ed6427: xor r10, r11
    r10 = t324;

    // 0x140ed642a: imul r10, r9
    r10 = t325;

    // 0x140ed642e: xor rbx, r15
    rbx = t326;

    // 0x140ed6431: imul rbx, r8
    rbx = t327;

    // 0x140ed6435: xor rbx, r10
    rbx = t328;

    // 0x140ed6442: xor rcx, rbx
    rcx = t329;

    // 0x140ed644f: add r9, rcx
    r9 = t330;

    // 0x140ed6452: mov r10, r9
    r10 = v9766;

    // 0x140ed645f: and r10, rcx
    r10 = t331;

    // 0x140ed6462: lea r11, [r9 + r14]
    r11 = t332;

    // 0x140ed6466: and r11, rcx
    r11 = t333;

    // 0x140ed6473: imul rcx, rsi
    rcx = t334;

    // 0x140ed6477: sub rcx, r14
    rcx = t335;

    // 0x140ed647e: lea r8, [rcx + r14]
    r8 = v9573;

    // 0x140ed6482: sub rsi, r8
    rsi = t336;

    // 0x140ed6485: mov r15, qword ptr [rbp - 0x38]
    r15 = v6845;

    // 0x140ed648d: shr r9, 0x25
    r9 = t337;

    // 0x140ed6494: adc r9d, edi
    r9 = t338;

    // 0x140ed6497: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2673;

    // 0x140ed64a5: shl r9, 0x25
    r9 = t339;

    // 0x140ed64a9: or r9, r11
    r9 = t340;

    // 0x140ed64b6: imul rdx, r9
    rdx = t341;

    // 0x140ed64c4: imul r14, rdi
    r14 = t342;

    // 0x140ed64c8: sub rdx, r8
    rdx = t343;

    // 0x140ed64cb: lea rdi, [r8 + rsi]
    rdi = v9812;

    // 0x140ed64cf: sub rdx, rsi
    rdx = v9891;

    // 0x140ed64d2: add rsi, rcx
    rsi = v9808;

    // 0x140ed64d5: mov rcx, r14
    rcx = v9887;

    // 0x140ed64d8: sub rcx, rsi
    rcx = v9917;

    // 0x140ed64db: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6878;

    // 0x140ed64e3: add rdi, rdx
    rdi = v9899;

    // 0x140ed64e6: sub rcx, rdx
    rcx = v9919;

    // 0x140ed64ed: add rcx, rdi
    rcx = v9933;

    // 0x140ed64f7: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5940;

    // 0x140ed6505: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6027;

    // 0x140ed650f: or rsi, qword ptr [rbp - 0x60]
    rsi = v9983;

    // 0x140ed6513: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7473;

    // 0x140ed651a: or rsi, rdi
    rsi = v9990;

    // 0x140ed651d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7667;

    // 0x140ed6524: or rsi, r9
    rsi = v9999;

    // 0x140ed6527: mov r8, qword ptr [rbp - 8]
    r8 = v7531;

    // 0x140ed652b: or rsi, r8
    rsi = v10008;

    // 0x140ed6538: imul rcx, rsi
    rcx = v10024;

    // 0x140ed6558: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3305;

    // 0x140ed6564: or rcx, qword ptr [rbp - 0x168]
    rcx = v3335;

    // 0x140ed656b: or rcx, qword ptr [rbp - 0x40]
    rcx = v10068;

    // 0x140ed656f: or rcx, rdi
    rcx = v10075;

    // 0x140ed6572: or rcx, r9
    rcx = v10082;

    // 0x140ed6575: or rcx, r8
    rcx = v10089;

    // 0x140ed6582: imul rdx, rcx
    rdx = v10103;

    // 0x140ed6593: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v3529;

    // 0x140ed65ac: imul rcx, rsi
    rcx = v10134;

    // 0x140ed65cc: mov rsi, r10
    rsi = v9852;

    // 0x140ed65d9: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5889;

    // 0x140ed65e3: mov r10, r13
    r10 = v9499;

    // 0x140ed65ea: add rcx, rdx
    rcx = v10169;

    // 0x140ed65ed: mov rdx, rcx
    rdx = v10185;

    // 0x140ed65f3: mov rdi, rdx
    rdi = v10195;

    // 0x140ed6614: add rdi, qword ptr [rbp - 0x100]
    rdi = t344;

    // 0x140ed6634: add r8, r9
    r8 = v10239;

    // 0x140ed663f: sub r9, r8
    r9 = v10235;

    // 0x140ed664c: add r10, r9
    r10 = v10265;

    // 0x140ed6653: sub rdx, r13
    rdx = v10195;

    // 0x140ed6656: add rdi, rdx
    rdi = t345;

    // 0x140ed665d: sub r9, r10
    r9 = v10257;

    // 0x140ed666a: add r11, r9
    r11 = v10307;

    // 0x140ed6671: mov r12, qword ptr [rbp - 0x170]
    r12 = v3568;

    // 0x140ed668a: add r14, r12
    r14 = v10321;

    // 0x140ed6697: imul r15, r12
    r15 = t346;

    // 0x140ed66a9: add r12, r15
    r12 = v10343;

    // 0x140ed66b1: add r12, r14
    r12 = v10333;

    // 0x140ed66c5: mov r14, qword ptr [rbp - 0x178]
    r14 = v3570;

    // 0x140ed66cc: imul rbx, r14
    rbx = t347;

    // 0x140ed66d0: mov r15, qword ptr [rbp - 0x150]
    r15 = v5024;

    // 0x140ed66d7: sub r14, r15
    r14 = v10386;

    // 0x140ed66de: add r14, r15
    r14 = v10392;

    // 0x140ed66e1: sub rbx, r14
    rbx = v10388;

    // 0x140ed66ec: mov rax, qword ptr [rbp - 0x148]
    rax = v5102;

    // 0x140ed66f3: sub rax, r14
    rax = v10426;

    // 0x140ed66f6: add r14, rbx
    r14 = v10422;

    // 0x140ed66f9: sub rax, rbx
    rax = v10428;

    // 0x140ed66fc: mov rbx, qword ptr [rbp - 0x140]
    rbx = v5152;

    // 0x140ed6703: shl rbx, 0x27
    rbx = t348;

    // 0x140ed6707: add rax, rbx
    rax = t349;

    // 0x140ed670a: mov r15, qword ptr [rbp - 8]
    r15 = v7531;

    // 0x140ed6712: add rax, r14
    rax = v10436;

    // 0x140ed6715: mov r12, rsi
    r12 = v10165;

    // 0x140ed671f: sub rdx, rdi
    rdx = v10279;

    // 0x140ed672f: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3397;

    // 0x140ed6739: add rcx, r13
    rcx = v10516;

    // 0x140ed673c: add rcx, rdi
    rcx = v10524;

    // 0x140ed674c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7295;

    // 0x140ed6754: add rdx, rax
    rdx = v10542;

    // 0x140ed676c: add rax, qword ptr [rbp - 0x120]
    rax = t350;

    // 0x140ed678a: sub r9, r11
    r9 = v10299;

    // 0x140ed6797: add rcx, r9
    rcx = v10618;

    // 0x140ed679e: sub r9, rcx
    r9 = v10610;

    // 0x140ed67ab: add rdx, r9
    rdx = v10640;

    // 0x140ed67b6: sub r9, rdx
    r9 = v10632;

    // 0x140ed67c3: add rsi, r9
    rsi = v10662;

    // 0x140ed67ca: add rax, qword ptr [rbp - 0x88]
    rax = v3464;

    // 0x140ed67d1: add rax, r8
    rax = v10676;

    // 0x140ed67d4: add rax, r10
    rax = v10684;

    // 0x140ed67d7: add rax, r11
    rax = v10692;

    // 0x140ed67da: add rax, rcx
    rax = v10700;

    // 0x140ed67dd: add rax, rdx
    rax = v10708;

    // 0x140ed67e0: add rax, rsi
    rax = v10716;

    // 0x140ed67fb: pop rbp
    rbp = v2057;

    // 0x1403ae49b: mov rsp, r12
    rsp = v10483;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9316;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9329;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9342;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9355;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9368;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8834;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9565;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9953;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10040;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10119;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10150;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10365;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10475;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10782;

    // 0x14014ff7b: mov rax, rcx
    rax = v10776;

    // 0x14014ff88: mov r10, rsi
    r10 = v10910;

    // 0x14014ff8b: imul r10, r8
    r10 = t351;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10918;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t352;

    // 0x14014ff96: mov rcx, r10
    rcx = v10918;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t353;

    // 0x14014ff9d: shr rbx, cl
    rbx = t354;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10832;

    // 0x14014ffa3: xor rbx, r10
    rbx = t355;

    // 0x14014ffa6: imul rbx, r8
    rbx = t356;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t357;

    // 0x14014ffb1: or rax, r9
    rax = v10806;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t358;

    // 0x14014ffc9: neg rcx
    rcx = t359;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t360;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t361;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t362;

    // 0x14014fff8: imul rdx, rbx
    rdx = t363;

    // 0x140150003: sub r9, rdx
    r9 = t364;

    // 0x140150006: mov rdx, rax
    rdx = v10974;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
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
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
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
    *(uint8_t*)0x7fff001fee97 = t379;
    *(uint8_t*)0x7fff001fee96 = t380;
    *(uint8_t*)0x7fff001fee95 = t381;
    *(uint8_t*)0x7fff001fee94 = t382;
    *(uint8_t*)0x7fff001fee93 = t383;
    *(uint8_t*)0x7fff001fee92 = t384;
    *(uint8_t*)0x7fff001fee91 = t385;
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
    *(uint8_t*)0x7fff001feecf = t386;
    *(uint8_t*)0x7fff001feece = t387;
    *(uint8_t*)0x7fff001feecd = t388;
    *(uint8_t*)0x7fff001feecc = t389;
    *(uint8_t*)0x7fff001feecb = t390;
    *(uint8_t*)0x7fff001feeca = t391;
    *(uint8_t*)0x7fff001feec9 = t392;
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
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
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
    *(uint8_t*)0x7fff001fef2f = t400;
    *(uint8_t*)0x7fff001fef2e = t401;
    *(uint8_t*)0x7fff001fef2d = t402;
    *(uint8_t*)0x7fff001fef2c = t403;
    *(uint8_t*)0x7fff001fef2b = t404;
    *(uint8_t*)0x7fff001fef2a = t405;
    *(uint8_t*)0x7fff001fef29 = t406;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t414;
    *(uint8_t*)0x7fff001fef46 = t415;
    *(uint8_t*)0x7fff001fef45 = t416;
    *(uint8_t*)0x7fff001fef44 = t417;
    *(uint8_t*)0x7fff001fef43 = t418;
    *(uint8_t*)0x7fff001fef42 = t419;
    *(uint8_t*)0x7fff001fef41 = t420;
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
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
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
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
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
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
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

    // 0x14043762c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418f783f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418f7850: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ed4f73: push rbp
    *(uint8_t*)0x7fff001fee37 = t421;
    *(uint8_t*)0x7fff001fee36 = t422;
    *(uint8_t*)0x7fff001fee35 = t423;
    *(uint8_t*)0x7fff001fee34 = t424;
    *(uint8_t*)0x7fff001fee33 = t425;
    *(uint8_t*)0x7fff001fee32 = t426;
    *(uint8_t*)0x7fff001fee31 = t427;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ed4f8b: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2794;

    // 0x140ed4f9b: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x400;

    // 0x140ed4fb1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2838;

    // 0x140ed4fb7: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x600000;

    // 0x140ed4fbc: cmp r10d, 0x30
    *(bytes<0>*)<sym> = 0x400;

    // 0x140ed4fd5: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2836;

    // 0x140ed4fe2: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x140ed4ff2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2935;

    // 0x140ed50f3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed5114: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x2c;
    *(uint8_t*)0x7fff001fedee = 0xcf;
    *(uint8_t*)0x7fff001feded = 0xe6;
    *(uint8_t*)0x7fff001fedec = 0xa0;
    *(uint8_t*)0x7fff001fedeb = 0xd;
    *(uint8_t*)0x7fff001fedea = 0x8f;
    *(uint8_t*)0x7fff001fede9 = 0x79;
    *(uint64_t*)0x7fff001fede8 = v3305;

    // 0x140ed5124: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xcb2c21b852b4b6a5;

    // 0x140ed512b: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3335;

    // 0x140ed513e: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xcb2c21b852b4b6a6;

    // 0x140ed5167: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x26;
    *(uint8_t*)0x7fff001feda6 = 0xa8;
    *(uint8_t*)0x7fff001feda5 = 0xaf;
    *(uint8_t*)0x7fff001feda4 = 0xbb;
    *(uint8_t*)0x7fff001feda3 = 0x89;
    *(uint8_t*)0x7fff001feda2 = 0x64;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3397;

    // 0x140ed5173: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t449;
    *(uint8_t*)0x7fff001fede6 = t450;
    *(uint8_t*)0x7fff001fede5 = t451;
    *(uint8_t*)0x7fff001fede4 = t452;
    *(uint8_t*)0x7fff001fede3 = t453;
    *(uint8_t*)0x7fff001fede2 = t454;
    *(uint8_t*)0x7fff001fede1 = t455;
    *(uint64_t*)0x7fff001fede0 = v3410;

    // 0x140ed517c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t456;
    *(uint8_t*)0x7fff001fedd6 = t457;
    *(uint8_t*)0x7fff001fedd5 = t458;
    *(uint8_t*)0x7fff001fedd4 = t459;
    *(uint8_t*)0x7fff001fedd3 = t460;
    *(uint8_t*)0x7fff001fedd2 = t461;
    *(uint8_t*)0x7fff001fedd1 = t462;
    *(uint64_t*)0x7fff001fedd0 = v3423;

    // 0x140ed5185: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t463;
    *(uint8_t*)0x7fff001fedce = t464;
    *(uint8_t*)0x7fff001fedcd = t465;
    *(uint8_t*)0x7fff001fedcc = t466;
    *(uint8_t*)0x7fff001fedcb = t467;
    *(uint8_t*)0x7fff001fedca = t468;
    *(uint8_t*)0x7fff001fedc9 = t469;
    *(uint64_t*)0x7fff001fedc8 = v3436;

    // 0x140ed5199: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3451;

    // 0x140ed51a5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3464;

    // 0x140ed51b4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t470;
    *(uint8_t*)0x7fff001fedb6 = t471;
    *(uint8_t*)0x7fff001fedb5 = t472;
    *(uint8_t*)0x7fff001fedb4 = t473;
    *(uint8_t*)0x7fff001fedb3 = t474;
    *(uint8_t*)0x7fff001fedb2 = t475;
    *(uint8_t*)0x7fff001fedb1 = t476;
    *(uint64_t*)0x7fff001fedb0 = v3477;

    // 0x140ed51c0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t477;
    *(uint8_t*)0x7fff001fed76 = t478;
    *(uint8_t*)0x7fff001fed75 = t479;
    *(uint8_t*)0x7fff001fed74 = t480;
    *(uint8_t*)0x7fff001fed73 = t481;
    *(uint8_t*)0x7fff001fed72 = t482;
    *(uint8_t*)0x7fff001fed71 = t483;
    *(uint64_t*)0x7fff001fed70 = v3490;

    // 0x140ed51cf: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t484;
    *(uint8_t*)0x7fff001fedbe = t485;
    *(uint8_t*)0x7fff001fedbd = t486;
    *(uint8_t*)0x7fff001fedbc = t487;
    *(uint8_t*)0x7fff001fedbb = t488;
    *(uint8_t*)0x7fff001fedba = t489;
    *(uint8_t*)0x7fff001fedb9 = t490;
    *(uint64_t*)0x7fff001fedb8 = v3503;

    // 0x140ed51db: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3516;

    // 0x140ed51ea: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t491;
    *(uint8_t*)0x7fff001fed66 = t492;
    *(uint8_t*)0x7fff001fed65 = t493;
    *(uint8_t*)0x7fff001fed64 = t494;
    *(uint8_t*)0x7fff001fed63 = t495;
    *(uint8_t*)0x7fff001fed62 = t496;
    *(uint8_t*)0x7fff001fed61 = t497;
    *(uint64_t*)0x7fff001fed60 = v3529;

    // 0x140ed51f9: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3542;

    // 0x140ed5208: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t498;
    *(uint8_t*)0x7fff001fedde = t499;
    *(uint8_t*)0x7fff001feddd = t500;
    *(uint8_t*)0x7fff001feddc = t501;
    *(uint8_t*)0x7fff001feddb = t502;
    *(uint8_t*)0x7fff001fedda = t503;
    *(uint8_t*)0x7fff001fedd9 = t504;
    *(uint64_t*)0x7fff001fedd8 = v3555;

    // 0x140ed521c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t505;
    *(uint8_t*)0x7fff001fecbe = t506;
    *(uint8_t*)0x7fff001fecbd = t507;
    *(uint8_t*)0x7fff001fecbc = t508;
    *(uint8_t*)0x7fff001fecbb = t509;
    *(uint8_t*)0x7fff001fecba = t510;
    *(uint8_t*)0x7fff001fecb9 = t511;
    *(uint64_t*)0x7fff001fecb8 = v3570;

    // 0x140ed5234: cmp ecx, 0x28
    *(bytes<0>*)<sym> = 0x400;

    // 0x140ed524c: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x140ed5289: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3395;

    // 0x140ed52b1: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t512;
    *(uint8_t*)0x7fff001fecc6 = t513;
    *(uint8_t*)0x7fff001fecc5 = t514;
    *(uint8_t*)0x7fff001fecc4 = t515;
    *(uint8_t*)0x7fff001fecc3 = t516;
    *(uint8_t*)0x7fff001fecc2 = t517;
    *(uint8_t*)0x7fff001fecc1 = t518;
    *(uint64_t*)0x7fff001fecc0 = v3568;

    // 0x140ed52d2: mov ebx, edx
    *(bytes<0>*)<sym> = t519;

    // 0x140ed52d9: and ebx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x140ed52db: add r11d, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x140ed52de: and r11d, esi
    *(bytes<0>*)<sym> = t522;

    // 0x140ed52e1: lea r14d, [rcx + rdx]
    *(bytes<0>*)<sym> = t519;

    // 0x140ed52e5: add r14d, 8
    *(bytes<0>*)<sym> = t523;

    // 0x140ed52e9: and r14d, esi
    *(bytes<0>*)<sym> = t524;

    // 0x140ed52f2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t525;
    *(uint8_t*)0x7fff001fedc6 = t526;
    *(uint8_t*)0x7fff001fedc5 = t527;
    *(uint8_t*)0x7fff001fedc4 = t528;
    *(uint8_t*)0x7fff001fedc3 = t529;
    *(uint8_t*)0x7fff001fedc2 = t530;
    *(uint8_t*)0x7fff001fedc1 = t531;
    *(uint64_t*)0x7fff001fedc0 = v3834;

    // 0x140ed52fa: mov edi, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x140ed52fd: and edi, esi
    *(bytes<0>*)<sym> = t533;

    // 0x140ed530e: cmp ebx, r11d
    *(bytes<0>*)<sym> = t534;

    // 0x140ed5314: add esi, edx
    *(bytes<0>*)<sym> = t535;

    // 0x140ed5316: lea ebx, [rsi + r10]
    *(bytes<0>*)<sym> = t536;

    // 0x140ed531a: and ebx, r13d
    *(bytes<0>*)<sym> = t537;

    // 0x140ed531d: cmp r14d, r11d
    *(bytes<0>*)<sym> = t538;

    // 0x140ed5320: adc r10d, esi
    *(bytes<0>*)<sym> = t539;

    // 0x140ed532d: and r11d, r13d
    *(bytes<0>*)<sym> = t540;

    // 0x140ed533b: cmp r11d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x140ed5345: cmp edi, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x140ed534d: test esi, 0xffffff
    *(bytes<0>*)<sym> = t543;

    // 0x140ed5357: and edi, edx
    *(bytes<0>*)<sym> = t544;

    // 0x140ed5359: or edi, r10d
    *(bytes<0>*)<sym> = t545;

    // 0x140ed535c: add edi, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x140ed5380: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140ed53ce: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140ed53ea: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xf24942;

    // 0x140ed53f7: cmp r10d, 0xa68be2
    *(bytes<0>*)<sym> = 0xfff24942;

    // 0x140ed540a: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed5451: cmp esi, 0xebc7e4
    *(bytes<0>*)<sym> = 0xff14381d;

    // 0x140ed545f: cmp edi, 0x7aeabb
    *(bytes<0>*)<sym> = 0x14381d;

    // 0x140ed5485: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed5490: cmp edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x14381c;

    // 0x140ed54c8: cmp eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x10;

    // 0x140ed54dd: cmp ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed54ec: mov qword ptr [r12 + rcx], r10
    *(uint8_t*)0x7fff001fed9f = 0x34;
    *(uint8_t*)0x7fff001fed9e = 0x52;
    *(uint8_t*)0x7fff001fed9d = 0x8f;
    *(uint8_t*)0x7fff001fed9c = 0x22;
    *(uint8_t*)0x7fff001fed9b = 0xd8;
    *(uint8_t*)0x7fff001fed9a = 0x98;
    *(uint8_t*)0x7fff001fed99 = 0xd5;
    *(uint64_t*)0x7fff001fed98 = v4628;

    // 0x140ed5516: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = v1071;
    *(uint8_t*)0x7fff001fed0e = v1069;
    *(uint8_t*)0x7fff001fed0d = v1067;
    *(uint8_t*)0x7fff001fed0c = v1065;
    *(uint8_t*)0x7fff001fed0b = v1063;
    *(uint8_t*)0x7fff001fed0a = v1061;
    *(uint8_t*)0x7fff001fed09 = v1059;
    *(uint64_t*)0x7fff001fed08 = v4761;

    // 0x140ed558c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa0da73e4ee55a99c;

    // 0x140ed55ae: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x400;

    // 0x140ed55c4: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4931;

    // 0x140ed55e5: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4891;

    // 0x140ed55fa: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5024;

    // 0x140ed562c: add edx, esi
    *(bytes<0>*)<sym> = t547;

    // 0x140ed5634: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t548;
    *(uint8_t*)0x7fff001fecee = t549;
    *(uint8_t*)0x7fff001feced = t550;
    *(uint8_t*)0x7fff001fecec = t551;
    *(uint8_t*)0x7fff001feceb = t552;
    *(uint8_t*)0x7fff001fecea = t553;
    *(uint8_t*)0x7fff001fece9 = t554;
    *(uint64_t*)0x7fff001fece8 = v5102;

    // 0x140ed563d: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed5647: cmp rcx, 0xc
    *(bytes<0>*)<sym> = t555;

    // 0x140ed564e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t556;
    *(uint8_t*)0x7fff001fecf6 = t557;
    *(uint8_t*)0x7fff001fecf5 = t558;
    *(uint8_t*)0x7fff001fecf4 = t559;
    *(uint8_t*)0x7fff001fecf3 = t560;
    *(uint8_t*)0x7fff001fecf2 = t561;
    *(uint8_t*)0x7fff001fecf1 = t562;
    *(uint64_t*)0x7fff001fecf0 = v5152;

    // 0x140ed5655: adc edx, esi
    *(bytes<0>*)<sym> = t563;

    // 0x140ed57ab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed57b8: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5560;

    // 0x140ed57e4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x46;
    *(uint8_t*)0x7fff001fed3e = 0xc0;
    *(uint8_t*)0x7fff001fed3d = 0x84;
    *(uint8_t*)0x7fff001fed3c = 0xae;
    *(uint8_t*)0x7fff001fed3b = 0x65;
    *(uint8_t*)0x7fff001fed3a = 0x50;
    *(uint8_t*)0x7fff001fed39 = 0xc2;
    *(uint64_t*)0x7fff001fed38 = v5638;

    // 0x140ed5855: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v5755;

    // 0x140ed58c1: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0xfc;
    *(uint8_t*)0x7fff001fed06 = 0x2a;
    *(uint8_t*)0x7fff001fed05 = 0xbb;
    *(uint8_t*)0x7fff001fed04 = 0x78;
    *(uint8_t*)0x7fff001fed03 = 0xed;
    *(uint8_t*)0x7fff001fed02 = 0x78;
    *(uint8_t*)0x7fff001fed01 = 0x76;
    *(uint64_t*)0x7fff001fed00 = v5889;

    // 0x140ed58ea: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5940;

    // 0x140ed5932: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6027;

    // 0x140ed5979: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5abe0176871f0efa;

    // 0x140ed597f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6129;

    // 0x140ed5993: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6146;

    // 0x140ed5a95: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6439;

    // 0x140ed5ae1: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t564;
    *(uint8_t*)0x7fff001fed16 = t565;
    *(uint8_t*)0x7fff001fed15 = t566;
    *(uint8_t*)0x7fff001fed14 = t567;
    *(uint8_t*)0x7fff001fed13 = t568;
    *(uint8_t*)0x7fff001fed12 = t569;
    *(uint8_t*)0x7fff001fed11 = t570;
    *(uint64_t*)0x7fff001fed10 = v6538;

    // 0x140ed5be8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6845;

    // 0x140ed5bfe: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6878;

    // 0x140ed5c31: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t571;
    *(uint8_t*)0x7fff001fed36 = t572;
    *(uint8_t*)0x7fff001fed35 = t573;
    *(uint8_t*)0x7fff001fed34 = t574;
    *(uint8_t*)0x7fff001fed33 = t575;
    *(uint8_t*)0x7fff001fed32 = t576;
    *(uint8_t*)0x7fff001fed31 = t577;
    *(uint64_t*)0x7fff001fed30 = v6947;

    // 0x140ed5e19: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x79;
    *(uint8_t*)0x7fff001fee26 = 0xe;
    *(uint8_t*)0x7fff001fee25 = 0x6d;
    *(uint8_t*)0x7fff001fee24 = 0xd0;
    *(uint8_t*)0x7fff001fee23 = 0x43;
    *(uint8_t*)0x7fff001fee22 = 0xf6;
    *(uint8_t*)0x7fff001fee21 = 0xbf;
    *(uint64_t*)0x7fff001fee20 = v7533;

    // 0x140ed5e71: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7473;

    // 0x140ed5e78: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7295;

    // 0x140ed5e8d: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7667;

    // 0x140ed5e97: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7656;

    // 0x140ed5ed8: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7531;

    // 0x140ed5ee3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7809;

    // 0x140ed5f10: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7868;

    // 0x140ed5f1a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7893;

    // 0x140ed5f3c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t578;
    *(uint8_t*)0x7fff001fedde = t579;
    *(uint8_t*)0x7fff001feddd = t580;
    *(uint8_t*)0x7fff001feddc = t581;
    *(uint8_t*)0x7fff001feddb = t582;
    *(uint8_t*)0x7fff001fedda = t583;
    *(uint8_t*)0x7fff001fedd9 = t584;
    *(uint64_t*)0x7fff001fedd8 = v7945;

    // 0x140ed5f5f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7966;

    // 0x140ed5f66: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t585;
    *(uint8_t*)0x7fff001fedce = t586;
    *(uint8_t*)0x7fff001fedcd = t587;
    *(uint8_t*)0x7fff001fedcc = t588;
    *(uint8_t*)0x7fff001fedcb = t589;
    *(uint8_t*)0x7fff001fedca = t590;
    *(uint8_t*)0x7fff001fedc9 = t591;
    *(uint64_t*)0x7fff001fedc8 = v7998;

    // 0x140ed5f8b: cmp rcx, rdi
    *(bytes<0>*)<sym> = t592;

    // 0x140ed5f91: add eax, edx
    *(bytes<0>*)<sym> = t593;

    // 0x140ed5f93: dec eax
    *(bytes<0>*)<sym> = t594;

    // 0x140ed5fd3: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t595;
    *(uint8_t*)0x7fff001fed56 = t596;
    *(uint8_t*)0x7fff001fed55 = t597;
    *(uint8_t*)0x7fff001fed54 = t598;
    *(uint8_t*)0x7fff001fed53 = t599;
    *(uint8_t*)0x7fff001fed52 = t600;
    *(uint8_t*)0x7fff001fed51 = t601;
    *(uint64_t*)0x7fff001fed50 = v8158;

    // 0x140ed5fe8: or eax, esi
    *(bytes<0>*)<sym> = t602;

    // 0x140ed5fea: lea edi, [r11 + rsi]
    *(bytes<0>*)<sym> = t602;

    // 0x140ed5ffc: and edx, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x140ed6014: lea ebx, [r9 + r14]
    *(bytes<0>*)<sym> = t604;

    // 0x140ed6018: or r9d, r14d
    *(bytes<0>*)<sym> = t604;

    // 0x140ed601d: cmp eax, edx
    *(bytes<0>*)<sym> = t605;

    // 0x140ed6025: cmp edi, edx
    *(bytes<0>*)<sym> = t605;

    // 0x140ed602b: add ebx, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x140ed602f: sub ebx, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x140ed6032: sub ebx, r12d
    *(bytes<0>*)<sym> = t608;

    // 0x140ed6044: and edx, eax
    *(bytes<0>*)<sym> = t609;

    // 0x140ed6046: and r8d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x140ed6054: or ebx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x140ed6058: cmp r15d, edx
    *(bytes<0>*)<sym> = t612;

    // 0x140ed6076: mov qword ptr [r15 + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8410;

    // 0x140ed607a: add r14d, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x140ed6080: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t614;

    // 0x140ed608b: and r10d, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x140ed608e: or r10d, eax
    *(bytes<0>*)<sym> = t616;

    // 0x140ed6093: cmp r8d, edx
    *(bytes<0>*)<sym> = t617;

    // 0x140ed6099: add r9d, r12d
    *(bytes<0>*)<sym> = t618;

    // 0x140ed609c: neg r9d
    *(bytes<0>*)<sym> = t619;

    // 0x140ed60a1: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t620;

    // 0x140ed60ab: and ecx, r12d
    *(bytes<0>*)<sym> = t621;

    // 0x140ed60ae: or ecx, eax
    *(bytes<0>*)<sym> = t622;

    // 0x140ed60b0: add ecx, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x140ed60b2: add r11d, esi
    *(bytes<0>*)<sym> = t611;

    // 0x140ed60b5: add r11d, r10d
    *(bytes<0>*)<sym> = t624;

    // 0x140ed60b8: sub r11d, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x140ed6108: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t626;
    *(uint8_t*)0x7fff001fedb6 = t627;
    *(uint8_t*)0x7fff001fedb5 = t628;
    *(uint8_t*)0x7fff001fedb4 = t629;
    *(uint8_t*)0x7fff001fedb3 = t630;
    *(uint8_t*)0x7fff001fedb2 = t631;
    *(uint8_t*)0x7fff001fedb1 = t632;
    *(uint64_t*)0x7fff001fedb0 = v8643;

    // 0x140ed61b6: lea eax, [rsi + rcx]
    *(bytes<0>*)<sym> = t633;

    // 0x140ed61c1: and r10d, edi
    *(bytes<0>*)<sym> = t634;

    // 0x140ed61c4: and eax, 0x6cf2d3
    *(bytes<0>*)<sym> = t635;

    // 0x140ed61c9: add eax, eax
    *(bytes<0>*)<sym> = t636;

    // 0x140ed61cb: lea edx, [rsi + 0x57e496]
    *(bytes<0>*)<sym> = t637;

    // 0x140ed61d1: and edx, edi
    *(bytes<0>*)<sym> = t638;

    // 0x140ed61d3: neg eax
    *(bytes<0>*)<sym> = t639;

    // 0x140ed61d5: add eax, esi
    *(bytes<0>*)<sym> = t640;

    // 0x140ed61d7: add eax, 0x57e496
    *(bytes<0>*)<sym> = t641;

    // 0x140ed61dc: and eax, edi
    *(bytes<0>*)<sym> = t642;

    // 0x140ed61eb: cmp edx, 0xecf2d3
    *(bytes<0>*)<sym> = t643;

    // 0x140ed61f8: cmp r10d, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x140ed61ff: lea esi, [r15 + r8]
    *(bytes<0>*)<sym> = t645;

    // 0x140ed6203: lea ecx, [rsi + r9]
    *(bytes<0>*)<sym> = t646;

    // 0x140ed6207: and ecx, edi
    *(bytes<0>*)<sym> = t647;

    // 0x140ed6209: shr r10d, 0x17
    *(bytes<0>*)<sym> = t648;

    // 0x140ed620d: lea r13d, [r15 + r8]
    *(bytes<0>*)<sym> = t645;

    // 0x140ed6211: add r13d, 0xffdc3a46
    *(bytes<0>*)<sym> = t649;

    // 0x140ed6218: and r13d, edi
    *(bytes<0>*)<sym> = t650;

    // 0x140ed621b: lea r14d, [r10 + rsi*2]
    *(bytes<0>*)<sym> = t651;

    // 0x140ed621f: add r14d, 0xffb8748c
    *(bytes<0>*)<sym> = t652;

    // 0x140ed6226: and r14d, 0x4f70d7
    *(bytes<0>*)<sym> = t653;

    // 0x140ed6230: cmp eax, edx
    *(bytes<0>*)<sym> = t654;

    // 0x140ed6236: lea edx, [r9 + rsi]
    *(bytes<0>*)<sym> = t655;

    // 0x140ed623a: add edx, 0xff83f2b1
    *(bytes<0>*)<sym> = t656;

    // 0x140ed6243: and r12d, edi
    *(bytes<0>*)<sym> = t657;

    // 0x140ed6246: sub edx, r10d
    *(bytes<0>*)<sym> = t658;

    // 0x140ed6249: sub edx, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x140ed624c: and edi, edx
    *(bytes<0>*)<sym> = t660;

    // 0x140ed625b: test esi, 0xffffff
    *(bytes<0>*)<sym> = t661;

    // 0x140ed6264: and edx, r15d
    *(bytes<0>*)<sym> = t662;

    // 0x140ed626a: cmp r13d, 0xdc3a46
    *(bytes<0>*)<sym> = t663;

    // 0x140ed6275: or r15d, edx
    *(bytes<0>*)<sym> = t664;

    // 0x140ed6278: add r15d, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x140ed627d: cmp ecx, 0x23c5ba
    *(bytes<0>*)<sym> = t666;

    // 0x140ed6286: and edx, r9d
    *(bytes<0>*)<sym> = t667;

    // 0x140ed628b: cmp r12d, 0xa7b86b
    *(bytes<0>*)<sym> = t668;

    // 0x140ed6295: or ecx, edx
    *(bytes<0>*)<sym> = t669;

    // 0x140ed6297: shr r13d, 0x17
    *(bytes<0>*)<sym> = t670;

    // 0x140ed629b: lea edx, [r13 + r15*2 + 0x7034]
    *(bytes<0>*)<sym> = t671;

    // 0x140ed62a3: and edx, 0x1251
    *(bytes<0>*)<sym> = t672;

    // 0x140ed62a9: add r14d, r10d
    *(bytes<0>*)<sym> = t673;

    // 0x140ed62ac: neg r14d
    *(bytes<0>*)<sym> = t674;

    // 0x140ed62b1: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t675;

    // 0x140ed62bc: and esi, r10d
    *(bytes<0>*)<sym> = t676;

    // 0x140ed62c1: cmp edi, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x140ed62cf: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = 0x79;
    *(uint8_t*)0x7fff001fee46 = 0xe;
    *(uint8_t*)0x7fff001fee45 = 0x6d;
    *(uint8_t*)0x7fff001fee44 = 0xd0;
    *(uint8_t*)0x7fff001fee43 = 0x43;
    *(uint8_t*)0x7fff001fee42 = 0xf6;
    *(uint8_t*)0x7fff001fee41 = 0xbf;
    *(uint64_t*)0x7fff001fee40 = v9303;

    // 0x140ed62d6: mov qword ptr [r8 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9316;

    // 0x140ed62de: mov qword ptr [r8 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t678;
    *(uint8_t*)0x7fff001fee76 = t679;
    *(uint8_t*)0x7fff001fee75 = t680;
    *(uint8_t*)0x7fff001fee74 = t681;
    *(uint8_t*)0x7fff001fee73 = t682;
    *(uint8_t*)0x7fff001fee72 = t683;
    *(uint8_t*)0x7fff001fee71 = t684;
    *(uint64_t*)0x7fff001fee70 = v9329;

    // 0x140ed62e6: mov qword ptr [r8 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t685;
    *(uint8_t*)0x7fff001fee96 = t686;
    *(uint8_t*)0x7fff001fee95 = t687;
    *(uint8_t*)0x7fff001fee94 = t688;
    *(uint8_t*)0x7fff001fee93 = t689;
    *(uint8_t*)0x7fff001fee92 = t690;
    *(uint8_t*)0x7fff001fee91 = t691;
    *(uint64_t*)0x7fff001fee90 = v9342;

    // 0x140ed62f1: mov qword ptr [r8 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t692;
    *(uint8_t*)0x7fff001feece = t693;
    *(uint8_t*)0x7fff001feecd = t694;
    *(uint8_t*)0x7fff001feecc = t695;
    *(uint8_t*)0x7fff001feecb = t696;
    *(uint8_t*)0x7fff001feeca = t697;
    *(uint8_t*)0x7fff001feec9 = t698;
    *(uint64_t*)0x7fff001feec8 = v9355;

    // 0x140ed62fc: mov qword ptr [r8 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t699;
    *(uint8_t*)0x7fff001fef2e = t700;
    *(uint8_t*)0x7fff001fef2d = t701;
    *(uint8_t*)0x7fff001fef2c = t702;
    *(uint8_t*)0x7fff001fef2b = t703;
    *(uint8_t*)0x7fff001fef2a = t704;
    *(uint8_t*)0x7fff001fef29 = t705;
    *(uint64_t*)0x7fff001fef28 = v9368;

    // 0x140ed6303: mov qword ptr [r8 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x9a;
    *(uint8_t*)0x7fff001fef36 = 0x7;
    *(uint8_t*)0x7fff001fef35 = 0x79;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0x56;
    *(uint8_t*)0x7fff001fef32 = 0x3d;
    *(uint8_t*)0x7fff001fef31 = 0x3f;
    *(uint64_t*)0x7fff001fef30 = v8834;

    // 0x140ed630d: or ebx, esi
    *(bytes<0>*)<sym> = t706;

    // 0x140ed630f: add ebx, edx
    *(bytes<0>*)<sym> = t707;

    // 0x140ed6311: add ecx, r15d
    *(bytes<0>*)<sym> = t708;

    // 0x140ed6314: sub ecx, ebx
    *(bytes<0>*)<sym> = t709;

    // 0x140ed6323: add ecx, 0x4142
    *(bytes<0>*)<sym> = t710;

    // 0x140ed63cd: cmp r8, rcx
    *(bytes<0>*)<sym> = t711;

    // 0x140ed63d0: mov esi, edi
    *(bytes<0>*)<sym> = t712;

    // 0x140ed63d2: adc esi, -1
    *(bytes<0>*)<sym> = t713;

    // 0x140ed6491: cmp r11, r10
    *(bytes<0>*)<sym> = t714;

    // 0x140ed6494: adc r9d, edi
    *(bytes<0>*)<sym> = t715;

    // 0x140ed649e: mov qword ptr [r10 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t716;
    *(uint8_t*)0x7fff001fef3e = t717;
    *(uint8_t*)0x7fff001fef3d = t718;
    *(uint8_t*)0x7fff001fef3c = t719;
    *(uint8_t*)0x7fff001fef3b = t720;
    *(uint8_t*)0x7fff001fef3a = t721;
    *(uint8_t*)0x7fff001fef39 = t722;
    *(uint64_t*)0x7fff001fef38 = v9565;

    // 0x140ed64f0: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t723;
    *(uint8_t*)0x7fff001fef46 = t724;
    *(uint8_t*)0x7fff001fef45 = t725;
    *(uint8_t*)0x7fff001fef44 = t726;
    *(uint8_t*)0x7fff001fef43 = t727;
    *(uint8_t*)0x7fff001fef42 = t728;
    *(uint8_t*)0x7fff001fef41 = t729;
    *(uint64_t*)0x7fff001fef40 = v9953;

    // 0x140ed6551: mov qword ptr [r10 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10040;

    // 0x140ed659b: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t730;
    *(uint8_t*)0x7fff001fef66 = t731;
    *(uint8_t*)0x7fff001fef65 = t732;
    *(uint8_t*)0x7fff001fef64 = t733;
    *(uint8_t*)0x7fff001fef63 = t734;
    *(uint8_t*)0x7fff001fef62 = t735;
    *(uint8_t*)0x7fff001fef61 = t736;
    *(uint64_t*)0x7fff001fef60 = v10119;

    // 0x140ed65c5: mov qword ptr [r10 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10150;

    // 0x140ed66b4: mov qword ptr [rsi + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = t737;
    *(uint8_t*)0x7fff001fef9e = t738;
    *(uint8_t*)0x7fff001fef9d = t739;
    *(uint8_t*)0x7fff001fef9c = t740;
    *(uint8_t*)0x7fff001fef9b = t741;
    *(uint8_t*)0x7fff001fef9a = t742;
    *(uint8_t*)0x7fff001fef99 = t743;
    *(uint64_t*)0x7fff001fef98 = v10365;

    // 0x140ed6718: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10475;

    // 0x140ed6757: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10556;

    // 0x140ed6773: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t744;
    *(uint8_t*)0x7fff001fefe6 = t745;
    *(uint8_t*)0x7fff001fefe5 = t746;
    *(uint8_t*)0x7fff001fefe4 = t747;
    *(uint8_t*)0x7fff001fefe3 = t748;
    *(uint8_t*)0x7fff001fefe2 = t749;
    *(uint8_t*)0x7fff001fefe1 = t750;
    *(uint64_t*)0x7fff001fefe0 = v10585;

    // 0x1403ae49e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x1403ae4a3;

    // 0x1403ae4ab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x1403ae4af;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t751;
    *(uint8_t*)0x7fff001feff6 = t752;
    *(uint8_t*)0x7fff001feff5 = t753;
    *(uint8_t*)0x7fff001feff4 = t754;
    *(uint8_t*)0x7fff001feff3 = t755;
    *(uint8_t*)0x7fff001feff2 = t756;
    *(uint8_t*)0x7fff001feff1 = t757;
    *(uint64_t*)0x7fff001feff0 = v10788;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t758;
    *(uint8_t*)0x7fff001fefee = t759;
    *(uint8_t*)0x7fff001fefed = t760;
    *(uint8_t*)0x7fff001fefec = t761;
    *(uint8_t*)0x7fff001fefeb = t762;
    *(uint8_t*)0x7fff001fefea = t763;
    *(uint8_t*)0x7fff001fefe9 = t764;
    *(uint64_t*)0x7fff001fefe8 = v10796;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t765;
    *(uint8_t*)0x7fff001fefe6 = t766;
    *(uint8_t*)0x7fff001fefe5 = t767;
    *(uint8_t*)0x7fff001fefe4 = t768;
    *(uint8_t*)0x7fff001fefe3 = t769;
    *(uint8_t*)0x7fff001fefe2 = t770;
    *(uint8_t*)0x7fff001fefe1 = t771;
    *(uint64_t*)0x7fff001fefe0 = v10828;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t772;
    *(uint8_t*)0x7fff001fefde = t773;
    *(uint8_t*)0x7fff001fefdd = t774;
    *(uint8_t*)0x7fff001fefdc = t775;
    *(uint8_t*)0x7fff001fefdb = t776;
    *(uint8_t*)0x7fff001fefda = t777;
    *(uint8_t*)0x7fff001fefd9 = t778;
    *(uint64_t*)0x7fff001fefd8 = v10826;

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
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;
```
