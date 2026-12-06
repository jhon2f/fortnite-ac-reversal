# Devirtualized pseudocode — chain driver_1403eb41f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eb41f` |
| seed | `0x4871d694c7448695` |
| insns_emulated | `2338` |
| expected_insns | `3654` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403ef83e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2050 |
| raw mem_writes | 2320 |
| stmts after lifting | 4370 |
| constant-only writes before fold | 2401 |
| constant-only writes after fold  | 2401 |
| byte-stores coalesced | 238 |
| stmts killed by DCE | 1883 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (0x10 + v3246)
    t2 = (v3246 >> 0x24)
    t3 = (v4077 & v4086)
    t4 = zext<?>(v4103)
    t5 = (v4104 << 0x24)
    t6 = (v4112 | v4088)
    t7 = (v4126 - v4119)
    t8 = (v3201 - v4119)
    t9 = (v4136 + v4119)
   t10 = (v4140 - v4136)
   t11 = (v4641 ^ v4637)
   t12 = (v4643 * v4637)
   t13 = (v4654 >> 0x3c)
   t14 = (v4663 >> 0x20)
   t15 = (v4665 >> (zext<64>(extract<7:0>(v4656)) & 0x3f))
   t16 = (v4672 ^ v4650)
   t17 = (v4691 * v4637)
   t18 = (v4704 ^ v4702)
   t19 = (v4708 * v4702)
   t20 = (v4719 >> 0x3c)
   t21 = (v4728 >> 0x20)
   t22 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
   t23 = (v4737 ^ v4715)
   t24 = (v4744 * v4702)
   t25 = (v4751 ^ v4698)
   t26 = concat(0x0, ((v4815 == 1) ? 0x1 : 0x0))
   t27 = (v4639 ^ v4819)
   t28 = (v4821 * v4819)
   t29 = (v4832 >> 0x3c)
   t30 = (v4841 >> 0x20)
   t31 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
   t32 = (v4850 ^ v4828)
   t33 = (v4857 * v4819)
   t34 = (v4864 ^ v4698)
   t35 = concat(0x0, ((v4897 == 1) ? 0x1 : 0x0))
   t36 = (v4905 ^ v4901)
   t37 = (v4907 * v4901)
   t38 = (v4918 >> 0x3c)
   t39 = (v4927 >> 0x20)
   t40 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
   t41 = (v4936 ^ v4914)
   t42 = (v4943 * v4901)
   t43 = (v4950 ^ v4698)
   t44 = concat(0x0, ((v4969 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4975)
   t46 = (v4987 ^ v4985)
   t47 = (v4989 * v4985)
   t48 = (v5000 >> 0x3c)
   t49 = (v5009 >> 0x20)
   t50 = (v5011 >> (zext<64>(extract<7:0>(v5002)) & 0x3f))
   t51 = (v5018 ^ v4996)
   t52 = (v5045 * v4985)
   t53 = (v5052 ^ v4698)
   t54 = (v5074 - v4683)
   t55 = (v5134 + v5084)
   t56 = (v5736 * v5738)
   t57 = (v5738 * v5717)
   t58 = (v5762 - v5794)
   t59 = (v5754 - v5794)
   t60 = (v6781 + v6793)
   t61 = (v6793 * v6787)
   t62 = (v6797 + v6781)
   t63 = (v6801 - v6813)
   t64 = (v6825 + v6817)
   t65 = (v6789 + v6813)
   t66 = (v6795 - v6813)
   t67 = (v6918 & v6689)
   t68 = (v6974 >> 0x24)
   t69 = zext<?>(v7000)
   t70 = (v6920 & v6965)
   t71 = (v7024 << 0x24)
   t72 = (v7043 | v7009)
   t73 = (v7057 * v7050)
   t74 = (v7063 * v7065)
   t75 = (v7059 + v6907)
   t76 = (v6907 * v7065)
   t77 = (v7073 + v7059)
   t78 = (v7077 - v7087)
   t79 = (v7067 + v7087)
   t80 = (v7071 - v7087)
   t81 = (v7158 * v7160)
   t82 = (v7166 + v7160)
   t83 = (v7262 - v7260)
   t84 = (v7272 + v7264)
   t85 = (v8398 ^ v8396)
   t86 = (v8400 * v8396)
   t87 = (v8411 >> 0x3c)
   t88 = (v8420 >> 0x20)
   t89 = (v8422 >> (zext<64>(extract<7:0>(v8413)) & 0x3f))
   t90 = (v8429 ^ v8407)
   t91 = (v8451 * v8396)
   t92 = (v8464 ^ v8462)
   t93 = (v8466 * v8462)
   t94 = (v8477 >> 0x3c)
   t95 = (v8486 >> 0x20)
   t96 = (v8488 >> (zext<64>(extract<7:0>(v8479)) & 0x3f))
   t97 = (v8495 ^ v8473)
   t98 = (v8502 * v8462)
   t99 = (v8509 ^ v8458)
  t100 = (v8520 + v8513)
  t101 = (v8532 ^ v8530)
  t102 = (v8534 * v8530)
  t103 = (v8545 >> 0x3c)
  t104 = (v8554 >> 0x20)
  t105 = (v8556 >> (zext<64>(extract<7:0>(v8547)) & 0x3f))
  t106 = (v8563 ^ v8541)
  t107 = (v8570 * v8530)
  t108 = (v8577 ^ v8458)
  t109 = (v8590 ^ v8588)
  t110 = (v8592 * v8588)
  t111 = (v8603 >> 0x3c)
  t112 = (v8612 >> 0x20)
  t113 = (v8614 >> (zext<64>(extract<7:0>(v8605)) & 0x3f))
  t114 = (v8628 ^ v8581)
  t115 = (v8621 ^ v8599)
  t116 = (v8637 * v8588)
  t117 = (v8644 ^ v8458)
  t118 = (v8655 ^ v8648)
  t119 = (v8657 | v8630)
  t120 = concat(0x0, ((v8676 == 1) ? 0x1 : 0x0))
  t121 = (v8394 ^ v8680)
  t122 = (v8682 * v8680)
  t123 = (v8693 >> 0x3c)
  t124 = (v8702 >> 0x20)
  t125 = (v8704 >> (zext<64>(extract<7:0>(v8695)) & 0x3f))
  t126 = (v8711 ^ v8689)
  t127 = (v8880 * v8680)
  t128 = (v8887 ^ v8458)
  t129 = concat(0x0, ((v8906 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v8976)
  t131 = (v8977 * v8522)
  t132 = (v9190 - v8988)
  t133 = (v9192 + 0x126)
  t134 = (v9221 + v9200)
  t135 = (v9438 - v9430)
  t136 = (v9448 + v9440)
  t137 = (v9466 ^ v9462)
  t138 = (v9468 * v9462)
  t139 = (v9479 >> 0x3c)
  t140 = (v9488 >> 0x20)
  t141 = (v9490 >> (zext<64>(extract<7:0>(v9481)) & 0x3f))
  t142 = (v9504 - v9430)
  t143 = (v9497 ^ v9475)
  t144 = (v9522 * v9462)
  t145 = (v9535 ^ v9533)
  t146 = (v9537 * v9533)
  t147 = (v9548 >> 0x3c)
  t148 = (v9557 >> 0x20)
  t149 = (v9559 >> (zext<64>(extract<7:0>(v9550)) & 0x3f))
  t150 = (v9566 ^ v9544)
  t151 = (v9573 * v9533)
  t152 = (v9580 ^ v9529)
  t153 = (v9593 ^ v9591)
  t154 = (v9595 * v9591)
  t155 = (v9606 >> 0x3c)
  t156 = (v9615 >> 0x20)
  t157 = (v9617 >> (zext<64>(extract<7:0>(v9608)) & 0x3f))
  t158 = (v9631 ^ v9584)
  t159 = (v9624 ^ v9602)
  t160 = (v9640 * v9591)
  t161 = (v9647 ^ v9529)
  t162 = (v9658 ^ v9651)
  t163 = (v9660 | v9633)
  t164 = concat(0xb986674cf600b5, ((v9689 == 1) ? 0x1 : 0x0))
  t165 = (v9464 ^ v9693)
  t166 = (v9697 * v9693)
  t167 = (v9708 >> 0x3c)
  t168 = (v9717 >> 0x20)
  t169 = (v9719 >> (zext<64>(extract<7:0>(v9710)) & 0x3f))
  t170 = (v9726 ^ v9704)
  t171 = (v9733 * v9693)
  t172 = (v9740 ^ v9529)
  t173 = concat(0x0, ((v9773 == 1) ? 0x1 : 0x0))
  t174 = (v9695 ^ v9777)
  t175 = (v9779 * v9777)
  t176 = (v9790 >> 0x3c)
  t177 = (v9799 >> 0x20)
  t178 = (v9801 >> (zext<64>(extract<7:0>(v9792)) & 0x3f))
  t179 = (v9808 ^ v9786)
  t180 = (v9824 * v9777)
  t181 = (v9831 ^ v9529)
  t182 = (v9835 - v9430)
  t183 = (v9866 + v9858)
  t184 = (v9430 + v8720)
  t185 = (v9900 + v9892)
  t186 = concat(extract<63:8>(v9529), 0x0)
  t187 = (v9986 * v8733)
  t188 = (v10154 - v10152)
  t189 = (v10265 * v8837)
  t190 = (v10380 - v10390)
  t191 = (v10400 + v10392)
  t192 = (v10390 + v10412)
  t193 = (v10424 + v10420)
  t194 = (v10536 + v9914)
  t195 = (v9998 + v10564)
  t196 = zext<?>(v10650)
  t197 = zext<?>(v10801)
  t198 = zext<?>(v10862)
  t199 = zext<?>(v10893)
  t200 = zext<?>(v10924)
  t201 = zext<?>(v11255)
  t202 = zext<?>(v11346)
  t203 = (v10570 + v10564)
  t204 = (v11369 & 0xfffffffffffffff0)
  t205 = (v11380 - 0x8)
  t206 = (v11399 + v11397)
  t207 = (v11420 + v11397)
  t208 = (v11401 + 0x140003dc3)
  t209 = (v11449 + v11441)
  t210 = (v11387 - 0x8)
  t211 = (v11461 - 0xd0)
  t212 = concat(0x79680000000000, (((~(v11657) & ~(v11661)) == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, (((~(v11680) & ~(v11684)) == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, ((v11699 == 1) ? 0x1 : 0x0))
  t215 = (v11722 ^ v11496)
  t216 = (v11731 + v11724)
  t217 = zext<?>(v11752)
  t218 = concat(extract<63:8>(v11753), (((v11699 == 1) ? 0x1 : 0x0) | (((~(v11657) & ~(v11661)) == 1) ? 0x1 : 0x0)))
  t219 = (0xffffffffffffff88 + v11473)
  t220 = (v11764 - v11635)
  t221 = zext<?>(v11775)
  t222 = (v11766 * v11776)
  t223 = (v11884 - v11877)
  t224 = (v11888 * v11776)
  t225 = (v12015 - v12008)
  t226 = (v12017 * v11776)
  t227 = (v12133 - v12126)
  t228 = (v12135 * v11776)
  t229 = (v12270 - v12261)
  t230 = (v12272 * v11776)
  t231 = (v12268 - v12375)
  t232 = (v12398 ^ v12396)
  t233 = (v12400 * v12396)
  t234 = (v12411 >> 0x3c)
  t235 = (v12420 >> 0x20)
  t236 = (v12422 >> (zext<64>(extract<7:0>(v12413)) & 0x3f))
  t237 = (v12390 * v11776)
  t238 = (v12429 ^ v12407)
  t239 = (v12451 * v12396)
  t240 = (v12464 ^ v12462)
  t241 = (v12466 * v12462)
  t242 = (v12477 >> 0x3c)
  t243 = (v12486 >> 0x20)
  t244 = (v12488 >> (zext<64>(extract<7:0>(v12479)) & 0x3f))
  t245 = (v12495 ^ v12473)
  t246 = (v12502 * v12462)
  t247 = (v12509 ^ v12458)
  t248 = (v12520 + v12513)
  t249 = (v12532 ^ v12530)
  t250 = (v12534 * v12530)
  t251 = (v12545 >> 0x3c)
  t252 = (v12554 >> 0x20)
  t253 = (v12556 >> (zext<64>(extract<7:0>(v12547)) & 0x3f))
  t254 = (v12563 ^ v12541)
  t255 = (v12570 * v12530)
  t256 = (v12577 ^ v12458)
  t257 = (v12590 ^ v12588)
  t258 = (v12592 * v12588)
  t259 = (v12603 >> 0x3c)
  t260 = (v12612 >> 0x20)
  t261 = (v12614 >> (zext<64>(extract<7:0>(v12605)) & 0x3f))
  t262 = (v12628 ^ v12581)
  t263 = (v12621 ^ v12599)
  t264 = (v12637 * v12588)
  t265 = (v12644 ^ v12458)
  t266 = (v12655 ^ v12648)
  t267 = (v12657 | v12630)
  t268 = concat(0x0, ((v12676 == 1) ? 0x1 : 0x0))
  t269 = (v12394 ^ v12680)
  t270 = (v12682 * v12680)
  t271 = (v12693 >> 0x3c)
  t272 = (v12702 >> 0x20)
  t273 = (v12704 >> (zext<64>(extract<7:0>(v12695)) & 0x3f))
  t274 = (v12711 ^ v12689)
  t275 = (v12880 * v12680)
  t276 = (v12887 ^ v12458)
  t277 = concat(0x0, ((v12906 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v12976)
  t279 = (v12977 * v12522)
  t280 = (v12992 ^ v12990)
  t281 = (v12994 * v12990)
  t282 = (v13005 >> 0x3c)
  t283 = (v13014 >> 0x20)
  t284 = (v13016 >> (zext<64>(extract<7:0>(v13007)) & 0x3f))
  t285 = (v13023 ^ v13001)
  t286 = (v13037 ^ v13039)
  t287 = (v13041 * v13039)
  t288 = (v13052 >> 0x3c)
  t289 = (v13061 >> 0x20)
  t290 = (v13063 >> (zext<64>(extract<7:0>(v13054)) & 0x3f))
  t291 = (v13030 * v12990)
  t292 = (v13070 ^ v13048)
  t293 = (v13081 * v13039)
  t294 = (v13077 ^ v13088)
  t295 = (v13101 ^ v13099)
  t296 = (v13105 * v13099)
  t297 = (v13116 >> 0x3c)
  t298 = (v13125 >> 0x20)
  t299 = (v13127 >> (zext<64>(extract<7:0>(v13118)) & 0x3f))
  t300 = (v13141 ^ v13092)
  t301 = (v13134 ^ v13112)
  t302 = (v13150 * v13099)
  t303 = (v13157 ^ v13088)
  t304 = (v13168 ^ v13161)
  t305 = zext<?>(v13179)
  t306 = zext<?>(v13182)
  t307 = zext<?>(v13185)
  t308 = (v13193 - v12988)
  t309 = (v13195 + 0x126)
  t310 = (v13216 * v13186)
  t311 = (v13170 | v13143)
  t312 = concat(extract<63:8>(v13228), ((v13233 == 1) ? 0x1 : 0x0))
  t313 = (v13250 ^ v13248)
  t314 = (v13263 * v13248)
  t315 = (v13274 >> 0x3c)
  t316 = (v13283 >> 0x20)
  t317 = (v13285 >> (zext<64>(extract<7:0>(v13276)) & 0x3f))
  t318 = (v13292 ^ v13270)
  t319 = (v13299 * v13248)
  t320 = concat(extract<63:8>(v13183), ((((~(v11680) & ~(v11684)) == 1) ? 0x1 : 0x0) & ((v13233 == 1) ? 0x1 : 0x0)))
  t321 = (v13306 ^ v13088)
  t322 = (v13324 ^ v13317)
  t323 = concat(0x0, ((v13338 == 1) ? 0x1 : 0x0))
  t324 = (v13357 ^ v13355)
  t325 = (v13359 * v13355)
  t326 = (v13370 >> 0x3c)
  t327 = (v13379 >> 0x20)
  t328 = (v13381 >> (zext<64>(extract<7:0>(v13372)) & 0x3f))
  t329 = zext<?>(v13396)
  t330 = zext<?>(v13399)
  t331 = (v13388 ^ v13366)
  t332 = (v13418 * v13355)
  t333 = (v13425 ^ v13088)
  t334 = (v13224 + v13203)
  t335 = (v13444 - v13436)
  t336 = (v13454 + v13446)
  t337 = (v13456 * v13400)
  t338 = (v13472 ^ v13468)
  t339 = (v13474 * v13468)
  t340 = (v13485 >> 0x3c)
  t341 = (v13494 >> 0x20)
  t342 = (v13496 >> (zext<64>(extract<7:0>(v13487)) & 0x3f))
  t343 = (v13510 - v13436)
  t344 = (v13512 - v13464)
  t345 = (v13503 ^ v13481)
  t346 = (v13528 * v13468)
  t347 = (v13541 ^ v13539)
  t348 = (v13543 * v13539)
  t349 = (v13554 >> 0x3c)
  t350 = (v13563 >> 0x20)
  t351 = (v13565 >> (zext<64>(extract<7:0>(v13556)) & 0x3f))
  t352 = (v13572 ^ v13550)
  t353 = (v13579 * v13539)
  t354 = (v13586 ^ v13535)
  t355 = (v13599 ^ v13597)
  t356 = (v13601 * v13597)
  t357 = (v13612 >> 0x3c)
  t358 = (v13621 >> 0x20)
  t359 = (v13623 >> (zext<64>(extract<7:0>(v13614)) & 0x3f))
  t360 = (v13637 ^ v13590)
  t361 = (v13630 ^ v13608)
  t362 = (v13646 * v13597)
  t363 = (v13653 ^ v13535)
  t364 = (v13664 ^ v13657)
  t365 = concat(extract<63:8>(v13400), (((~(v11657) & ~(v11661)) == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v13675)
  t367 = concat(extract<63:8>(v13676), ((((~(v11657) & ~(v11661)) == 1) ? 0x1 : 0x0) & extract<7:0>(v13177)))
  t368 = zext<?>(v13686)
  t369 = (v13520 * v13687)
  t370 = (v13666 | v13639)
  t371 = concat(extract<63:8>(v13177), ((v13698 == 1) ? 0x1 : 0x0))
  t372 = (v13470 ^ v13702)
  t373 = (v13706 * v13702)
  t374 = (v13717 >> 0x3c)
  t375 = (v13726 >> 0x20)
  t376 = (v13728 >> (zext<64>(extract<7:0>(v13719)) & 0x3f))
  t377 = (v13735 ^ v13713)
  t378 = (v13742 * v13702)
  t379 = concat(extract<63:8>(v13177), (((v13698 == 1) ? 0x1 : 0x0) & (((~(v11657) & ~(v11661)) == 1) ? 0x1 : 0x0)))
  t380 = (v13749 ^ v13535)
  t381 = concat(0x0, ((v13782 == 1) ? 0x1 : 0x0))
  t382 = (v13704 ^ v13786)
  t383 = (v13788 * v13786)
  t384 = (v13799 >> 0x3c)
  t385 = (v13808 >> 0x20)
  t386 = (v13810 >> (zext<64>(extract<7:0>(v13801)) & 0x3f))
  t387 = zext<?>(v13825)
  t388 = zext<?>(v13828)
  t389 = (v13817 ^ v13795)
  t390 = (v13836 * v13786)
  t391 = (v13843 ^ v13535)
  t392 = (v13847 - v13436)
  t393 = (v13854 - v13464)
  t394 = (v13862 - v13689)
  t395 = (v13878 + v13870)
  t396 = (v13436 + v12720)
  t397 = (v13888 + v13464)
  t398 = (v13896 + v13689)
  t399 = (v13912 + v13904)
  t400 = (v13880 * v13829)
  t401 = (v13914 + v13922)
  t402 = (v13829 | v13687)
  t403 = zext<?>(v13943)
  t404 = concat(extract<63:8>(v13944), ~(extract<7:0>(v13941)))
  t405 = concat(extract<63:8>(v13535), ((v11699 == 1) ? 0x1 : 0x0))
  t406 = concat(extract<63:8>(v13944), (~(extract<7:0>(v13941)) | ((v11699 == 1) ? 0x1 : 0x0)))
  t407 = (v13957 | v13228)
  t408 = concat(extract<63:8>(v13959), ((v13964 == 0) ? 0x1 : 0x0))
  t409 = concat(extract<63:8>(v13959), (((v13964 == 0) ? 0x1 : 0x0) | ((v11699 == 1) ? 0x1 : 0x0)))
  t410 = concat(extract<63:8>(v13959), ((((v13964 == 0) ? 0x1 : 0x0) | ((v11699 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v13941)) | ((v11699 == 1) ? 0x1 : 0x0))))
  t411 = zext<?>(v13983)
  t412 = (v13984 | v13934)
  t413 = (v13993 * v13986)
  t414 = (v13999 + v13995)
  t415 = (v14001 * v12733)
  t416 = -(v14039)
  t417 = (v14041 * v13986)
  t418 = (v14049 + v14039)
  t419 = -(v14074)
  t420 = (v14076 * v13986)
  t421 = (v14084 + v14074)
  t422 = (v14109 * v13986)
  t423 = (v14113 + v11526)
  t424 = (v14136 * v13986)
  t425 = (v14142 + v14138)
  t426 = -(v14167)
  t427 = (v14171 * v13934)
  t428 = (v14179 + v14167)
  t429 = -(v14204)
  t430 = (v14206 * v13986)
  t431 = (v14214 + v14204)
  t432 = -(v14239)
  t433 = (v14241 * v13986)
  t434 = (v14249 + v14239)
  t435 = (v14272 * v13986)
  t436 = (v14278 + v14274)
  t437 = (v14280 * v12837)
  t438 = (v14303 ^ v13941)
  t439 = (v14312 - v14305)
  t440 = (v14322 + v14314)
  t441 = (v14332 + v14305)
  t442 = (v13186 | v14342)
  t443 = (v14324 * v14344)
  t444 = (v14334 + v14351)
  t445 = (v14376 + v14374)
  t446 = (v14386 ^ v13941)
  t447 = (v14388 - v14378)
  t448 = (v14395 - v14405)
  t449 = (v14415 + v14407)
  t450 = (v14425 + v14403)
  t451 = (v14417 * v14344)
  t452 = (v14405 + v14427)
  t453 = (v14439 + v14435)
  t454 = (v14466 + v13429)
  t455 = (v14468 * v14342)
  t456 = (v14427 + v14476)
  t457 = (v14480 + 0x9d346)
  t458 = (v14507 * v14344)
  t459 = (v14344 * v14513)
  t460 = (v14519 + v14515)
  t461 = (v14521 * v13934)
  t462 = (v14509 + v14374)
  t463 = (v14533 + v14529)
  t464 = (v14549 + v14541)
  t465 = (v14551 + v13926)
  t466 = (v11475 + 0xd0)
  t467 = (v14567 + 0x8)
  t468 = (v14579 - 0x8)
  t469 = (v14581 + 0x8)
  t470 = (0x1c0 + v14656)
  t471 = (v14657 + 0x8)
  t472 = extract<63:56>(v2048)
  t473 = extract<55:48>(v2048)
  t474 = extract<47:40>(v2048)
  t475 = extract<39:32>(v2048)
  t476 = extract<31:24>(v2048)
  t477 = extract<23:16>(v2048)
  t478 = extract<15:8>(v2048)
  t479 = extract<63:56>(v2050)
  t480 = extract<55:48>(v2050)
  t481 = extract<47:40>(v2050)
  t482 = extract<39:32>(v2050)
  t483 = extract<31:24>(v2050)
  t484 = extract<23:16>(v2050)
  t485 = extract<15:8>(v2050)
  t486 = extract<63:56>(v2054)
  t487 = extract<55:48>(v2054)
  t488 = extract<47:40>(v2054)
  t489 = extract<39:32>(v2054)
  t490 = extract<31:24>(v2054)
  t491 = extract<23:16>(v2054)
  t492 = extract<15:8>(v2054)
  t493 = extract<63:56>(v2058)
  t494 = extract<55:48>(v2058)
  t495 = extract<47:40>(v2058)
  t496 = extract<39:32>(v2058)
  t497 = extract<31:24>(v2058)
  t498 = extract<23:16>(v2058)
  t499 = extract<15:8>(v2058)
  t500 = extract<63:56>(v2056)
  t501 = extract<55:48>(v2056)
  t502 = extract<47:40>(v2056)
  t503 = extract<39:32>(v2056)
  t504 = extract<31:24>(v2056)
  t505 = extract<23:16>(v2056)
  t506 = extract<15:8>(v2056)
  t507 = extract<63:56>(v2051)
  t508 = extract<55:48>(v2051)
  t509 = extract<47:40>(v2051)
  t510 = extract<39:32>(v2051)
  t511 = extract<31:24>(v2051)
  t512 = extract<23:16>(v2051)
  t513 = extract<15:8>(v2051)
  t514 = extract<63:56>(v2053)
  t515 = extract<55:48>(v2053)
  t516 = extract<47:40>(v2053)
  t517 = extract<39:32>(v2053)
  t518 = extract<31:24>(v2053)
  t519 = extract<23:16>(v2053)
  t520 = extract<15:8>(v2053)
  t521 = extract<63:56>(v2055)
  t522 = extract<55:48>(v2055)
  t523 = extract<47:40>(v2055)
  t524 = extract<39:32>(v2055)
  t525 = extract<31:24>(v2055)
  t526 = extract<23:16>(v2055)
  t527 = extract<15:8>(v2055)
  t528 = extract<63:56>(v2057)
  t529 = extract<55:48>(v2057)
  t530 = extract<47:40>(v2057)
  t531 = extract<39:32>(v2057)
  t532 = extract<31:24>(v2057)
  t533 = extract<23:16>(v2057)
  t534 = extract<15:8>(v2057)
  t535 = extract<63:56>(v2403)
  t536 = extract<55:48>(v2403)
  t537 = extract<47:40>(v2403)
  t538 = extract<39:32>(v2403)
  t539 = extract<31:24>(v2403)
  t540 = extract<23:16>(v2403)
  t541 = extract<15:8>(v2403)
  t542 = extract<63:56>(v2059)
  t543 = extract<55:48>(v2059)
  t544 = extract<47:40>(v2059)
  t545 = extract<39:32>(v2059)
  t546 = extract<31:24>(v2059)
  t547 = extract<23:16>(v2059)
  t548 = extract<15:8>(v2059)
  t549 = extract<63:56>(v2049)
  t550 = extract<55:48>(v2049)
  t551 = extract<47:40>(v2049)
  t552 = extract<39:32>(v2049)
  t553 = extract<31:24>(v2049)
  t554 = extract<23:16>(v2049)
  t555 = extract<15:8>(v2049)
  t556 = extract<63:56>(v3233)
  t557 = extract<55:48>(v3233)
  t558 = extract<47:40>(v3233)
  t559 = extract<39:32>(v3233)
  t560 = extract<31:24>(v3233)
  t561 = extract<23:16>(v3233)
  t562 = extract<15:8>(v3233)
  t563 = extract<63:56>(v3274)
  t564 = extract<55:48>(v3274)
  t565 = extract<47:40>(v3274)
  t566 = extract<39:32>(v3274)
  t567 = extract<31:24>(v3274)
  t568 = extract<23:16>(v3274)
  t569 = extract<15:8>(v3274)
  t570 = extract<63:56>(v3287)
  t571 = extract<55:48>(v3287)
  t572 = extract<47:40>(v3287)
  t573 = extract<39:32>(v3287)
  t574 = extract<31:24>(v3287)
  t575 = extract<23:16>(v3287)
  t576 = extract<15:8>(v3287)
  t577 = extract<63:56>(v3300)
  t578 = extract<55:48>(v3300)
  t579 = extract<47:40>(v3300)
  t580 = extract<39:32>(v3300)
  t581 = extract<31:24>(v3300)
  t582 = extract<23:16>(v3300)
  t583 = extract<15:8>(v3300)
  t584 = (v4088 - 0x10)
  t585 = (extract<31:0>(v4079) + zext<?>(v4097))
  t586 = (v4793 - v4800)
  t587 = (v4875 - v4882)
  t588 = (v4954 - v4961)
  t589 = (extract<31:0>(v4973) & extract<31:0>(v4899))
  t590 = extract<63:56>(v5056)
  t591 = extract<55:48>(v5056)
  t592 = extract<47:40>(v5056)
  t593 = extract<39:32>(v5056)
  t594 = extract<31:24>(v5056)
  t595 = extract<23:16>(v5056)
  t596 = extract<15:8>(v5056)
  t597 = extract<63:56>(v6361)
  t598 = extract<55:48>(v6361)
  t599 = extract<47:40>(v6361)
  t600 = extract<39:32>(v6361)
  t601 = extract<31:24>(v6361)
  t602 = extract<23:16>(v6361)
  t603 = extract<15:8>(v6361)
  t604 = (extract<31:0>(v6976) + zext<?>(v6994))
  t605 = extract<63:56>(v6879)
  t606 = extract<55:48>(v6879)
  t607 = extract<47:40>(v6879)
  t608 = extract<39:32>(v6879)
  t609 = extract<31:24>(v6879)
  t610 = extract<23:16>(v6879)
  t611 = extract<15:8>(v6879)
  t612 = extract<63:56>(v7139)
  t613 = extract<55:48>(v7139)
  t614 = extract<47:40>(v7139)
  t615 = extract<39:32>(v7139)
  t616 = extract<31:24>(v7139)
  t617 = extract<23:16>(v7139)
  t618 = extract<15:8>(v7139)
  t619 = extract<63:56>(v7170)
  t620 = extract<55:48>(v7170)
  t621 = extract<47:40>(v7170)
  t622 = extract<39:32>(v7170)
  t623 = extract<31:24>(v7170)
  t624 = extract<23:16>(v7170)
  t625 = extract<15:8>(v7170)
  t626 = extract<63:56>(v7459)
  t627 = extract<55:48>(v7459)
  t628 = extract<47:40>(v7459)
  t629 = extract<39:32>(v7459)
  t630 = extract<31:24>(v7459)
  t631 = extract<23:16>(v7459)
  t632 = extract<15:8>(v7459)
  t633 = extract<63:56>(v8733)
  t634 = extract<55:48>(v8733)
  t635 = extract<47:40>(v8733)
  t636 = extract<39:32>(v8733)
  t637 = extract<31:24>(v8733)
  t638 = extract<23:16>(v8733)
  t639 = extract<15:8>(v8733)
  t640 = extract<63:56>(v8746)
  t641 = extract<55:48>(v8746)
  t642 = extract<47:40>(v8746)
  t643 = extract<39:32>(v8746)
  t644 = extract<31:24>(v8746)
  t645 = extract<23:16>(v8746)
  t646 = extract<15:8>(v8746)
  t647 = extract<63:56>(v8759)
  t648 = extract<55:48>(v8759)
  t649 = extract<47:40>(v8759)
  t650 = extract<39:32>(v8759)
  t651 = extract<31:24>(v8759)
  t652 = extract<23:16>(v8759)
  t653 = extract<15:8>(v8759)
  t654 = extract<63:56>(v8798)
  t655 = extract<55:48>(v8798)
  t656 = extract<47:40>(v8798)
  t657 = extract<39:32>(v8798)
  t658 = extract<31:24>(v8798)
  t659 = extract<23:16>(v8798)
  t660 = extract<15:8>(v8798)
  t661 = extract<63:56>(v8811)
  t662 = extract<55:48>(v8811)
  t663 = extract<47:40>(v8811)
  t664 = extract<39:32>(v8811)
  t665 = extract<31:24>(v8811)
  t666 = extract<23:16>(v8811)
  t667 = extract<15:8>(v8811)
  t668 = extract<63:56>(v8824)
  t669 = extract<55:48>(v8824)
  t670 = extract<47:40>(v8824)
  t671 = extract<39:32>(v8824)
  t672 = extract<31:24>(v8824)
  t673 = extract<23:16>(v8824)
  t674 = extract<15:8>(v8824)
  t675 = extract<63:56>(v8837)
  t676 = extract<55:48>(v8837)
  t677 = extract<47:40>(v8837)
  t678 = extract<39:32>(v8837)
  t679 = extract<31:24>(v8837)
  t680 = extract<23:16>(v8837)
  t681 = extract<15:8>(v8837)
  t682 = (v8891 - v8898)
  t683 = (extract<31:0>(v8974) & extract<31:0>(v8678))
  t684 = extract<63:56>(v8988)
  t685 = extract<55:48>(v8988)
  t686 = extract<47:40>(v8988)
  t687 = extract<39:32>(v8988)
  t688 = extract<31:24>(v8988)
  t689 = extract<23:16>(v8988)
  t690 = extract<15:8>(v8988)
  t691 = (v9751 - v9758)
  t692 = extract<63:56>(v9914)
  t693 = extract<55:48>(v9914)
  t694 = extract<47:40>(v9914)
  t695 = extract<39:32>(v9914)
  t696 = extract<31:24>(v9914)
  t697 = extract<23:16>(v9914)
  t698 = extract<15:8>(v9914)
  t699 = extract<63:56>(v9994)
  t700 = extract<55:48>(v9994)
  t701 = extract<47:40>(v9994)
  t702 = extract<39:32>(v9994)
  t703 = extract<31:24>(v9994)
  t704 = extract<23:16>(v9994)
  t705 = extract<15:8>(v9994)
  t706 = extract<63:56>(v10168)
  t707 = extract<55:48>(v10168)
  t708 = extract<47:40>(v10168)
  t709 = extract<39:32>(v10168)
  t710 = extract<31:24>(v10168)
  t711 = extract<23:16>(v10168)
  t712 = extract<15:8>(v10168)
  t713 = extract<63:56>(v10273)
  t714 = extract<55:48>(v10273)
  t715 = extract<47:40>(v10273)
  t716 = extract<39:32>(v10273)
  t717 = extract<31:24>(v10273)
  t718 = extract<23:16>(v10273)
  t719 = extract<15:8>(v10273)
  t720 = extract<63:56>(v10432)
  t721 = extract<55:48>(v10432)
  t722 = extract<47:40>(v10432)
  t723 = extract<39:32>(v10432)
  t724 = extract<31:24>(v10432)
  t725 = extract<23:16>(v10432)
  t726 = extract<15:8>(v10432)
  t727 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v10278, v10279, v10280, v10281, v10282, v10283, v10284, v10285)
  t728 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t729 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v10177, v10178, v10179, v10180, v10181, v10182, v10183, v10184)
  t730 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v10142, v10143, v10144, v10145, v10146, v10147, v10148, v10149)
  t731 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t732 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t733 = concat(v10012, v10013, v10014, v10015, v10016, v10017, v10018, v10019, v10001, v10002, v10003, v10004, v10005, v10006, v10007, v10008)
  t734 = extract<63:56>(v11401)
  t735 = extract<55:48>(v11401)
  t736 = extract<47:40>(v11401)
  t737 = extract<39:32>(v11401)
  t738 = extract<31:24>(v11401)
  t739 = extract<23:16>(v11401)
  t740 = extract<15:8>(v11401)
  t741 = extract<63:56>(v11422)
  t742 = extract<55:48>(v11422)
  t743 = extract<47:40>(v11422)
  t744 = extract<39:32>(v11422)
  t745 = extract<31:24>(v11422)
  t746 = extract<23:16>(v11422)
  t747 = extract<15:8>(v11422)
  t748 = extract<63:56>(v10560)
  t749 = extract<55:48>(v10560)
  t750 = extract<47:40>(v10560)
  t751 = extract<39:32>(v10560)
  t752 = extract<31:24>(v10560)
  t753 = extract<23:16>(v10560)
  t754 = extract<15:8>(v10560)
  t755 = (v11496 - v11653)
  t756 = (((~(v11657) & ~(v11661)) == 1) ? 0x1 : 0x0)
  t757 = (v11496 - v11669)
  t758 = extract<31:0>(v11686)
  t759 = (v11496 - v11695)
  t760 = extract<63:56>(v11496)
  t761 = extract<55:48>(v11496)
  t762 = extract<47:40>(v11496)
  t763 = extract<39:32>(v11496)
  t764 = extract<31:24>(v11496)
  t765 = extract<23:16>(v11496)
  t766 = extract<15:8>(v11496)
  t767 = ((v11699 == 1) ? 0x1 : 0x0)
  t768 = extract<63:56>(v11733)
  t769 = extract<55:48>(v11733)
  t770 = extract<47:40>(v11733)
  t771 = extract<39:32>(v11733)
  t772 = extract<31:24>(v11733)
  t773 = extract<23:16>(v11733)
  t774 = extract<15:8>(v11733)
  t775 = extract<31:0>(v11716)
  t776 = (((v11699 == 1) ? 0x1 : 0x0) | (((~(v11657) & ~(v11661)) == 1) ? 0x1 : 0x0))
  t777 = zext<?>(v11774)
  t778 = extract<63:56>(v11778)
  t779 = extract<55:48>(v11778)
  t780 = extract<47:40>(v11778)
  t781 = extract<39:32>(v11778)
  t782 = extract<31:24>(v11778)
  t783 = extract<23:16>(v11778)
  t784 = extract<15:8>(v11778)
  t785 = extract<63:56>(v11896)
  t786 = extract<55:48>(v11896)
  t787 = extract<47:40>(v11896)
  t788 = extract<39:32>(v11896)
  t789 = extract<31:24>(v11896)
  t790 = extract<23:16>(v11896)
  t791 = extract<15:8>(v11896)
  t792 = extract<63:56>(v11378)
  t793 = extract<55:48>(v11378)
  t794 = extract<47:40>(v11378)
  t795 = extract<39:32>(v11378)
  t796 = extract<31:24>(v11378)
  t797 = extract<23:16>(v11378)
  t798 = extract<15:8>(v11378)
  t799 = extract<63:56>(v12025)
  t800 = extract<55:48>(v12025)
  t801 = extract<47:40>(v12025)
  t802 = extract<39:32>(v12025)
  t803 = extract<31:24>(v12025)
  t804 = extract<23:16>(v12025)
  t805 = extract<15:8>(v12025)
  t806 = extract<63:56>(v12143)
  t807 = extract<55:48>(v12143)
  t808 = extract<47:40>(v12143)
  t809 = extract<39:32>(v12143)
  t810 = extract<31:24>(v12143)
  t811 = extract<23:16>(v12143)
  t812 = extract<15:8>(v12143)
  t813 = extract<63:56>(v12280)
  t814 = extract<55:48>(v12280)
  t815 = extract<47:40>(v12280)
  t816 = extract<39:32>(v12280)
  t817 = extract<31:24>(v12280)
  t818 = extract<23:16>(v12280)
  t819 = extract<15:8>(v12280)
  t820 = extract<63:56>(v12436)
  t821 = extract<55:48>(v12436)
  t822 = extract<47:40>(v12436)
  t823 = extract<39:32>(v12436)
  t824 = extract<31:24>(v12436)
  t825 = extract<23:16>(v12436)
  t826 = extract<15:8>(v12436)
  t827 = extract<63:56>(v12720)
  t828 = extract<55:48>(v12720)
  t829 = extract<47:40>(v12720)
  t830 = extract<39:32>(v12720)
  t831 = extract<31:24>(v12720)
  t832 = extract<23:16>(v12720)
  t833 = extract<15:8>(v12720)
  t834 = extract<63:56>(v12733)
  t835 = extract<55:48>(v12733)
  t836 = extract<47:40>(v12733)
  t837 = extract<39:32>(v12733)
  t838 = extract<31:24>(v12733)
  t839 = extract<23:16>(v12733)
  t840 = extract<15:8>(v12733)
  t841 = extract<63:56>(v12798)
  t842 = extract<55:48>(v12798)
  t843 = extract<47:40>(v12798)
  t844 = extract<39:32>(v12798)
  t845 = extract<31:24>(v12798)
  t846 = extract<23:16>(v12798)
  t847 = extract<15:8>(v12798)
  t848 = extract<63:56>(v12837)
  t849 = extract<55:48>(v12837)
  t850 = extract<47:40>(v12837)
  t851 = extract<39:32>(v12837)
  t852 = extract<31:24>(v12837)
  t853 = extract<23:16>(v12837)
  t854 = extract<15:8>(v12837)
  t855 = extract<63:56>(v12863)
  t856 = extract<55:48>(v12863)
  t857 = extract<47:40>(v12863)
  t858 = extract<39:32>(v12863)
  t859 = extract<31:24>(v12863)
  t860 = extract<23:16>(v12863)
  t861 = extract<15:8>(v12863)
  t862 = (v12891 - v12898)
  t863 = extract<63:56>(v12910)
  t864 = extract<55:48>(v12910)
  t865 = extract<47:40>(v12910)
  t866 = extract<39:32>(v12910)
  t867 = extract<31:24>(v12910)
  t868 = extract<23:16>(v12910)
  t869 = extract<15:8>(v12910)
  t870 = extract<63:56>(v12925)
  t871 = extract<55:48>(v12925)
  t872 = extract<47:40>(v12925)
  t873 = extract<39:32>(v12925)
  t874 = extract<31:24>(v12925)
  t875 = extract<23:16>(v12925)
  t876 = extract<15:8>(v12925)
  t877 = extract<63:56>(v12940)
  t878 = extract<55:48>(v12940)
  t879 = extract<47:40>(v12940)
  t880 = extract<39:32>(v12940)
  t881 = extract<31:24>(v12940)
  t882 = extract<23:16>(v12940)
  t883 = extract<15:8>(v12940)
  t884 = extract<63:56>(v12955)
  t885 = extract<55:48>(v12955)
  t886 = extract<47:40>(v12955)
  t887 = extract<39:32>(v12955)
  t888 = extract<31:24>(v12955)
  t889 = extract<23:16>(v12955)
  t890 = extract<15:8>(v12955)
  t891 = (extract<31:0>(v12974) & extract<31:0>(v12678))
  t892 = extract<31:0>(v13177)
  t893 = (v13179 & v13182)
  t894 = extract<63:56>(v12988)
  t895 = extract<55:48>(v12988)
  t896 = extract<47:40>(v12988)
  t897 = extract<39:32>(v12988)
  t898 = extract<31:24>(v12988)
  t899 = extract<23:16>(v12988)
  t900 = extract<15:8>(v12988)
  t901 = extract<63:56>(v13228)
  t902 = extract<55:48>(v13228)
  t903 = extract<47:40>(v13228)
  t904 = extract<39:32>(v13228)
  t905 = extract<31:24>(v13228)
  t906 = extract<23:16>(v13228)
  t907 = extract<15:8>(v13228)
  t908 = extract<63:56>(v13103)
  t909 = extract<55:48>(v13103)
  t910 = extract<47:40>(v13103)
  t911 = extract<39:32>(v13103)
  t912 = extract<31:24>(v13103)
  t913 = extract<23:16>(v13103)
  t914 = extract<15:8>(v13103)
  t915 = extract<63:56>(v13333)
  t916 = extract<55:48>(v13333)
  t917 = extract<47:40>(v13333)
  t918 = extract<39:32>(v13333)
  t919 = extract<31:24>(v13333)
  t920 = extract<23:16>(v13333)
  t921 = extract<15:8>(v13333)
  t922 = ((((~(v11680) & ~(v11684)) == 1) ? 0x1 : 0x0) & ((v13233 == 1) ? 0x1 : 0x0))
  t923 = zext<?>(v13395)
  t924 = (extract<31:0>(v13353) & v13396)
  t925 = extract<63:56>(v13400)
  t926 = extract<55:48>(v13400)
  t927 = extract<47:40>(v13400)
  t928 = extract<39:32>(v13400)
  t929 = extract<31:24>(v13399)
  t930 = extract<23:16>(v13399)
  t931 = extract<15:8>(v13399)
  t932 = extract<31:0>(v13673)
  t933 = ((((~(v11657) & ~(v11661)) == 1) ? 0x1 : 0x0) & extract<7:0>(v13177))
  t934 = zext<?>(v13685)
  t935 = (v13760 - v13767)
  t936 = (((v13698 == 1) ? 0x1 : 0x0) & (((~(v11657) & ~(v11661)) == 1) ? 0x1 : 0x0))
  t937 = zext<?>(v13824)
  t938 = (extract<31:0>(v13784) & v13825)
  t939 = extract<31:0>(v13941)
  t940 = ((((v13964 == 0) ? 0x1 : 0x0) | ((v11699 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v13941)) | ((v11699 == 1) ? 0x1 : 0x0)))
  t941 = zext<?>(v13982)
  t942 = extract<63:56>(v13926)
  t943 = extract<55:48>(v13926)
  t944 = extract<47:40>(v13926)
  t945 = extract<39:32>(v13926)
  t946 = extract<31:24>(v13926)
  t947 = extract<23:16>(v13926)
  t948 = extract<15:8>(v13926)
  t949 = extract<63:56>(v14009)
  t950 = extract<55:48>(v14009)
  t951 = extract<47:40>(v14009)
  t952 = extract<39:32>(v14009)
  t953 = extract<31:24>(v14009)
  t954 = extract<23:16>(v14009)
  t955 = extract<15:8>(v14009)
  t956 = extract<63:56>(v14053)
  t957 = extract<55:48>(v14053)
  t958 = extract<47:40>(v14053)
  t959 = extract<39:32>(v14053)
  t960 = extract<31:24>(v14053)
  t961 = extract<23:16>(v14053)
  t962 = extract<15:8>(v14053)
  t963 = extract<63:56>(v14088)
  t964 = extract<55:48>(v14088)
  t965 = extract<47:40>(v14088)
  t966 = extract<39:32>(v14088)
  t967 = extract<31:24>(v14088)
  t968 = extract<23:16>(v14088)
  t969 = extract<15:8>(v14088)
  t970 = extract<63:56>(v14117)
  t971 = extract<55:48>(v14117)
  t972 = extract<47:40>(v14117)
  t973 = extract<39:32>(v14117)
  t974 = extract<31:24>(v14117)
  t975 = extract<23:16>(v14117)
  t976 = extract<15:8>(v14117)
  t977 = extract<63:56>(v14183)
  t978 = extract<55:48>(v14183)
  t979 = extract<47:40>(v14183)
  t980 = extract<39:32>(v14183)
  t981 = extract<31:24>(v14183)
  t982 = extract<23:16>(v14183)
  t983 = extract<15:8>(v14183)
  t984 = extract<63:56>(v14218)
  t985 = extract<55:48>(v14218)
  t986 = extract<47:40>(v14218)
  t987 = extract<39:32>(v14218)
  t988 = extract<31:24>(v14218)
  t989 = extract<23:16>(v14218)
  t990 = extract<15:8>(v14218)
  t991 = extract<63:56>(v14253)
  t992 = extract<55:48>(v14253)
  t993 = extract<47:40>(v14253)
  t994 = extract<39:32>(v14253)
  t995 = extract<31:24>(v14253)
  t996 = extract<23:16>(v14253)
  t997 = extract<15:8>(v14253)
  t998 = extract<63:56>(v14288)
  t999 = extract<55:48>(v14288)
  t1000 = extract<47:40>(v14288)
  t1001 = extract<39:32>(v14288)
  t1002 = extract<31:24>(v14288)
  t1003 = extract<23:16>(v14288)
  t1004 = extract<15:8>(v14288)
  t1005 = extract<63:56>(v14355)
  t1006 = extract<55:48>(v14355)
  t1007 = extract<47:40>(v14355)
  t1008 = extract<39:32>(v14355)
  t1009 = extract<31:24>(v14355)
  t1010 = extract<23:16>(v14355)
  t1011 = extract<15:8>(v14355)
  t1012 = extract<63:56>(v14447)
  t1013 = extract<55:48>(v14447)
  t1014 = extract<47:40>(v14447)
  t1015 = extract<39:32>(v14447)
  t1016 = extract<31:24>(v14447)
  t1017 = extract<23:16>(v14447)
  t1018 = extract<15:8>(v14447)
  t1019 = extract<63:56>(v14488)
  t1020 = extract<55:48>(v14488)
  t1021 = extract<47:40>(v14488)
  t1022 = extract<39:32>(v14488)
  t1023 = extract<31:24>(v14488)
  t1024 = extract<23:16>(v14488)
  t1025 = extract<15:8>(v14488)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f2967d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140735457: mov rbp, rsp
    rbp = v2770;

    // 0x140735461: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140735477: mov r8, rsi
    r8 = v2792;

    // 0x14073547a: xor r8, rax
    r8 = v2796;

    // 0x140735481: mov rcx, r8
    rcx = v2807;

    // 0x140735488: mov rdx, r8
    rdx = v2807;

    // 0x140735492: sub rdi, rsi
    rdi = v2794;

    // 0x140735495: mov r11, rdi
    r11 = v2836;

    // 0x1407354ad: mov r9, rsi
    r9 = v2792;

    // 0x1407354b0: xor r9, r8
    r9 = v2868;

    // 0x1407354b7: mov rcx, r9
    rcx = v2879;

    // 0x1407354be: mov rax, r9
    rax = v2879;

    // 0x1407354e9: mov r9, rsi
    r9 = v2792;

    // 0x1407354ec: xor r9, rdx
    r9 = v2935;

    // 0x1407354f3: mov rcx, r9
    rcx = v2946;

    // 0x1407354fa: mov r10, r9
    r10 = v2946;

    // 0x140735501: shr r10, cl
    r10 = v2961;

    // 0x14073550e: mov rdi, rax
    rdi = v2915;

    // 0x140735524: or rcx, r8
    rcx = v2928;

    // 0x140735534: mov r8, rsi
    r8 = v2792;

    // 0x140735537: xor r8, rdx
    r8 = v3031;

    // 0x14073553e: mov rcx, r8
    rcx = v3042;

    // 0x140735545: mov r9, r8
    r9 = v3042;

    // 0x14073554f: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x14073557c: imul rcx, r11
    rcx = v2844;

    // 0x14073558a: mov rdx, rax
    rdx = v3071;

    // 0x1407355a3: mov rdi, rdx
    rdi = v3129;

    // 0x1407355ad: mov rdx, rax
    rdx = v3173;

    // 0x1407355b7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1407355c6: mov r8, r10
    r8 = v3201;

    // 0x1407355c9: sub r8, rsi
    r8 = v3203;

    // 0x1407355cf: add rcx, rsi
    rcx = v3123;

    // 0x1407355d6: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1407355e2: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1407355ea: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1407355f6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140735605: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140735614: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140735620: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14073563d: mov rbx, rax
    rbx = v3313;

    // 0x140735640: xor rbx, r9
    rbx = v3315;

    // 0x140735647: mov rcx, rbx
    rcx = v3326;

    // 0x14073564e: mov r8, rbx
    r8 = v3326;

    // 0x140735665: mov r14, rax
    r14 = v3313;

    // 0x140735668: xor r14, rbx
    r14 = v3362;

    // 0x14073566f: mov rcx, r14
    rcx = v3373;

    // 0x140735676: mov r15, r14
    r15 = v3373;

    // 0x140735698: mov rbx, rax
    rbx = v3313;

    // 0x14073569f: xor rbx, r9
    rbx = v3424;

    // 0x1407356a6: mov rcx, rbx
    rcx = v3446;

    // 0x1407356ad: mov r14, rbx
    r14 = v3446;

    // 0x140735702: or r8, rcx
    r8 = v3477;

    // 0x140735712: xor rax, r8
    rax = v3558;

    // 0x140735719: mov rcx, rax
    rcx = v3567;

    // 0x140735727: mov r12, rax
    r12 = v3567;

    // 0x14073574d: mov rdx, rcx
    rdx = v3642;

    // 0x14073575a: mov r8, rsi
    r8 = v2792;

    // 0x14073575d: xor r8, rax
    r8 = v3646;

    // 0x140735764: mov rcx, r8
    rcx = v3657;

    // 0x14073576b: mov r12, r8
    r12 = v3657;

    // 0x140735777: mov rdi, rdx
    rdi = v3686;

    // 0x14073578f: mov rbx, rsi
    rbx = v2792;

    // 0x140735792: xor rbx, rax
    rbx = v3717;

    // 0x140735799: mov rcx, rbx
    rcx = v3728;

    // 0x1407357a0: mov r8, rbx
    r8 = v3728;

    // 0x1407357be: mov rax, rsi
    rax = v2792;

    // 0x1407357c1: xor rax, rdx
    rax = v3775;

    // 0x1407357c8: mov rcx, rax
    rcx = v3786;

    // 0x1407357cf: mov rbx, rax
    rbx = v3786;

    // 0x140735801: mov r12, rdi
    r12 = v3693;

    // 0x140735808: imul r13, r12
    r13 = v3534;

    // 0x14073580e: or rax, rcx
    rax = v3817;

    // 0x14073581e: mov rax, rsi
    rax = v2792;

    // 0x140735821: xor rax, rdi
    rax = v3891;

    // 0x140735828: mov rcx, rax
    rcx = v3902;

    // 0x14073582f: mov rdx, rax
    rdx = v3902;

    // 0x14073585e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2836;

    // 0x140735862: imul rcx, rax
    rcx = v3981;

    // 0x140735866: add r14, rsi
    r14 = v3522;

    // 0x140735869: mov r8, rsi
    r8 = v2792;

    // 0x140735880: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3173;

    // 0x14073588b: add r9, r14
    r9 = v4040;

    // 0x1407358a0: lea rax, [r11 + 0x10]
    rax = t1;

    // 0x1407358a4: shr r11, 0x24
    r11 = t2;

    // 0x1407358b2: and rax, rcx
    rax = t3;

    // 0x1407358b9: adc r11d, 0
    r11 = t4;

    // 0x1407358bd: shl r11, 0x24
    r11 = t5;

    // 0x1407358c1: or r11, rax
    r11 = t6;

    // 0x1407358c8: sub rcx, r11
    rcx = t7;

    // 0x1407358cb: imul rcx, r12
    rcx = v4128;

    // 0x1407358cf: sub r10, r11
    r10 = t8;

    // 0x1407358d2: lea rax, [rcx + r11]
    rax = t9;

    // 0x1407358d6: sub r10, rcx
    r10 = t10;

    // 0x1407358dd: mov r12, rdx
    r12 = v4048;

    // 0x1407358ea: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3313;

    // 0x1407358ee: xor rsi, rdx
    rsi = v4164;

    // 0x1407358f5: mov rcx, rsi
    rcx = v4175;

    // 0x1407358fc: mov rdi, rsi
    rdi = v4175;

    // 0x140735903: shr rdi, cl
    rdi = v4190;

    // 0x140735914: mov r11, rdi
    r11 = v4217;

    // 0x140735928: mov r10, r13
    r10 = v4204;

    // 0x14073592b: xor r10, rdi
    r10 = v4237;

    // 0x140735932: mov rcx, r10
    rcx = v4248;

    // 0x140735939: mov r9, r10
    r9 = v4248;

    // 0x14073594d: mov rdx, r13
    rdx = v4204;

    // 0x140735950: xor rdx, rax
    rdx = v4277;

    // 0x140735957: mov rcx, rdx
    rcx = v4288;

    // 0x14073595e: mov rsi, rdx
    rsi = v4288;

    // 0x140735990: mov rdx, r13
    rdx = v4204;

    // 0x140735993: xor rdx, rax
    rdx = v4355;

    // 0x14073599a: mov rcx, rdx
    rcx = v4366;

    // 0x1407359a1: mov r10, rdx
    r10 = v4366;

    // 0x1407359a8: shr r10, cl
    r10 = v4381;

    // 0x1407359cc: mov rdx, r13
    rdx = v4204;

    // 0x1407359cf: xor rdx, rax
    rdx = v4422;

    // 0x1407359d6: mov rcx, rdx
    rcx = v4433;

    // 0x1407359dd: mov r10, rdx
    r10 = v4433;

    // 0x140735a0e: imul rsi, qword ptr [rbp - 0x60]
    rsi = v4498;

    // 0x140735a1b: mov rdi, rcx
    rdi = v4524;

    // 0x140735a28: mov rdx, r8
    rdx = v3995;

    // 0x140735a2b: xor rdx, rax
    rdx = v4528;

    // 0x140735a32: mov rcx, rdx
    rcx = v4539;

    // 0x140735a39: mov r9, rdx
    r9 = v4539;

    // 0x140735a46: mov r8, rdi
    r8 = v4568;

    // 0x140735a5f: mov rcx, r9
    rcx = v4599;

    // 0x140735a7c: mov r10, qword ptr [rbp - 0x68]
    r10 = v3287;

    // 0x140735a80: mov r9, r10
    r9 = v4639;

    // 0x140735a83: xor r9, rdi
    r9 = t11;

    // 0x140735a86: imul r9, rdi
    r9 = t12;

    // 0x140735a8a: mov rcx, r9
    rcx = v4650;

    // 0x140735a8d: shr rcx, 0x3c
    rcx = t13;

    // 0x140735a91: mov rdx, r9
    rdx = v4650;

    // 0x140735a94: shr rdx, 0x20
    rdx = t14;

    // 0x140735a98: shr rdx, cl
    rdx = t15;

    // 0x140735a9f: add rax, rsi
    rax = v4506;

    // 0x140735aa2: xor rdx, r9
    rdx = t16;

    // 0x140735aa5: imul rdx, rdi
    rdx = t17;

    // 0x140735ab3: mov rdi, r10
    rdi = v4639;

    // 0x140735ab6: mov r14, r10
    r14 = v4639;

    // 0x140735ab9: xor rdi, rsi
    rdi = t18;

    // 0x140735abc: imul rdi, rsi
    rdi = t19;

    // 0x140735ac0: mov rcx, rdi
    rcx = v4715;

    // 0x140735ac3: shr rcx, 0x3c
    rcx = t20;

    // 0x140735ac7: mov r9, rdi
    r9 = v4715;

    // 0x140735aca: shr r9, 0x20
    r9 = t21;

    // 0x140735ace: shr r9, cl
    r9 = t22;

    // 0x140735ad1: xor r9, rdi
    r9 = t23;

    // 0x140735ad4: imul r9, rsi
    r9 = t24;

    // 0x140735ad8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3129;

    // 0x140735ae6: mov r8, rax
    r8 = v4683;

    // 0x140735af0: xor r9, rdx
    r9 = t25;

    // 0x140735b02: sete dil
    rdi = t26;

    // 0x140735b10: xor r10, r9
    r10 = t27;

    // 0x140735b13: imul r10, r9
    r10 = t28;

    // 0x140735b17: mov rcx, r10
    rcx = v4828;

    // 0x140735b1a: shr rcx, 0x3c
    rcx = t29;

    // 0x140735b1e: mov r11, r10
    r11 = v4828;

    // 0x140735b21: shr r11, 0x20
    r11 = t30;

    // 0x140735b25: shr r11, cl
    r11 = t31;

    // 0x140735b28: xor r11, r10
    r11 = t32;

    // 0x140735b2b: imul r11, r9
    r11 = t33;

    // 0x140735b32: xor r11, rdx
    r11 = t34;

    // 0x140735b45: sete r9b
    r9 = t35;

    // 0x140735b53: mov rbx, r14
    rbx = v4706;

    // 0x140735b56: mov r11, r14
    r11 = v4706;

    // 0x140735b59: xor r11, r10
    r11 = t36;

    // 0x140735b5c: imul r11, r10
    r11 = t37;

    // 0x140735b60: mov rcx, r11
    rcx = v4914;

    // 0x140735b63: shr rcx, 0x3c
    rcx = t38;

    // 0x140735b67: mov r14, r11
    r14 = v4914;

    // 0x140735b6a: shr r14, 0x20
    r14 = t39;

    // 0x140735b6e: shr r14, cl
    r14 = t40;

    // 0x140735b71: xor r14, r11
    r14 = t41;

    // 0x140735b74: imul r14, r10
    r14 = t42;

    // 0x140735b78: xor r14, rdx
    r14 = t43;

    // 0x140735b8d: sete cl
    rcx = t44;

    // 0x140735b90: and ecx, r9d
    rcx = t45;

    // 0x140735b93: mov r11, rcx
    r11 = v4976;

    // 0x140735ba0: mov r10, rbx
    r10 = v4903;

    // 0x140735ba3: xor r10, r9
    r10 = t46;

    // 0x140735ba6: imul r10, r9
    r10 = t47;

    // 0x140735baa: mov rcx, r10
    rcx = v4996;

    // 0x140735bad: shr rcx, 0x3c
    rcx = t48;

    // 0x140735bb1: mov r14, r10
    r14 = v4996;

    // 0x140735bb4: shr r14, 0x20
    r14 = t49;

    // 0x140735bb8: shr r14, cl
    r14 = t50;

    // 0x140735bbe: mov r15, r11
    r15 = v5025;

    // 0x140735bc5: xor r14, r10
    r14 = t51;

    // 0x140735bc8: imul r14, r9
    r14 = t52;

    // 0x140735bcc: xor r14, rdx
    r14 = t53;

    // 0x140735bd6: mov rdx, r14
    rdx = v5056;

    // 0x140735bd9: sub rdx, rax
    rdx = t54;

    // 0x140735bdc: sub rdx, r8
    rdx = v5076;

    // 0x140735be9: mov r14, qword ptr [rbp - 0x18]
    r14 = v4064;

    // 0x140735bed: mov r11, r14
    r11 = v5094;

    // 0x140735bf0: xor r11, rdi
    r11 = v5092;

    // 0x140735bf7: mov rcx, r11
    rcx = v5105;

    // 0x140735bfe: mov r10, r11
    r10 = v5105;

    // 0x140735c12: add r9, rdx
    r9 = t55;

    // 0x140735c26: mov r11, r14
    r11 = v5094;

    // 0x140735c29: xor r11, rdi
    r11 = v5155;

    // 0x140735c30: mov rcx, r11
    rcx = v5166;

    // 0x140735c37: mov rdx, r11
    rdx = v5166;

    // 0x140735c6c: mov r11, r14
    r11 = v5094;

    // 0x140735c6f: mov rsi, r14
    rsi = v5094;

    // 0x140735c72: xor r11, r10
    r11 = v5236;

    // 0x140735c79: mov rcx, r11
    rcx = v5249;

    // 0x140735c80: mov r14, r11
    r14 = v5249;

    // 0x140735cb5: mov r14, rsi
    r14 = v5240;

    // 0x140735cb8: mov rbx, rsi
    rbx = v5240;

    // 0x140735cbb: xor r14, r11
    r14 = v5322;

    // 0x140735cc2: mov rcx, r14
    rcx = v5335;

    // 0x140735cc9: mov r15, r14
    r15 = v5335;

    // 0x140735d06: mov r10, rbx
    r10 = v5326;

    // 0x140735d09: xor r10, rdi
    r10 = v5421;

    // 0x140735d10: mov rcx, r10
    rcx = v5432;

    // 0x140735d17: mov r11, r10
    r11 = v5432;

    // 0x140735d32: mov rdx, r11
    rdx = v5472;

    // 0x140735d38: sub rdx, r8
    rdx = v5492;

    // 0x140735d3b: sub rdx, r9
    rdx = v5500;

    // 0x140735d48: mov r11, qword ptr [rbp - 0x48]
    r11 = v2792;

    // 0x140735d4c: xor r11, rdi
    r11 = v5516;

    // 0x140735d53: mov rcx, r11
    rcx = v5527;

    // 0x140735d5a: mov r15, r11
    r15 = v5527;

    // 0x140735d71: mov r10, qword ptr [rbp - 0x40]
    r10 = v3963;

    // 0x140735d8b: mov rdx, r15
    rdx = v5597;

    // 0x140735d91: sub rdx, r8
    rdx = v5610;

    // 0x140735d94: sub rdx, r9
    rdx = v5618;

    // 0x140735d97: sub rdx, rcx
    rdx = v5626;

    // 0x140735dab: add rax, r8
    rax = v5652;

    // 0x140735dae: add rax, r9
    rax = v5660;

    // 0x140735db1: add rax, rcx
    rax = v5668;

    // 0x140735dc5: add rcx, rdi
    rcx = v5686;

    // 0x140735ddd: mov rbx, r13
    rbx = v4204;

    // 0x140735dee: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3233;

    // 0x140735df5: imul r10, r8
    r10 = t56;

    // 0x140735df9: imul r8, rax
    r8 = t57;

    // 0x140735e0b: add r10, rax
    r10 = v5740;

    // 0x140735e0e: add r8, rax
    r8 = v5744;

    // 0x140735e11: mov r12, qword ptr [rbp - 0x50]
    r12 = v4568;

    // 0x140735e15: mov rax, r12
    rax = v5770;

    // 0x140735e18: mov r9, qword ptr [rbp - 0x60]
    r9 = v3686;

    // 0x140735e23: imul rax, r10
    rax = v5754;

    // 0x140735e27: add rbx, rax
    rbx = v5794;

    // 0x140735e2a: sub r8, rax
    r8 = t58;

    // 0x140735e2d: sub r10, rax
    r10 = t59;

    // 0x140735e30: mov r14, qword ptr [rbp - 0x38]
    r14 = v4761;

    // 0x140735e38: add rbx, r8
    rbx = v5798;

    // 0x140735e45: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3313;

    // 0x140735e49: mov rsi, rdi
    rsi = v5838;

    // 0x140735e4c: xor rsi, rdx
    rsi = v5836;

    // 0x140735e53: mov rcx, rsi
    rcx = v5849;

    // 0x140735e5a: mov rax, rsi
    rax = v5849;

    // 0x140735e64: sub r10, r8
    r10 = v5814;

    // 0x140735e78: mov rsi, rdi
    rsi = v5838;

    // 0x140735e7b: xor rsi, rdx
    rsi = v5897;

    // 0x140735e82: mov rcx, rsi
    rcx = v5908;

    // 0x140735e89: mov r8, rsi
    r8 = v5908;

    // 0x140735e90: shr r8, cl
    r8 = v5923;

    // 0x140735eb8: sub rax, rdi
    rax = v5966;

    // 0x140735ecc: add r8, rdi
    r8 = v5838;

    // 0x140735ed9: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x140735edd: mov rsi, r9
    rsi = v6002;

    // 0x140735ee0: xor rsi, rax
    rsi = v6000;

    // 0x140735ee7: mov rcx, rsi
    rcx = v6013;

    // 0x140735eee: mov rdx, rsi
    rdx = v6013;

    // 0x140735f05: xor r9, rsi
    r9 = v6049;

    // 0x140735f0c: mov rcx, r9
    rcx = v6058;

    // 0x140735f13: mov r13, r9
    r13 = v6058;

    // 0x140735f3c: sub rax, r8
    rax = v6118;

    // 0x140735f49: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4064;

    // 0x140735f4d: mov r13, rsi
    r13 = v6132;

    // 0x140735f50: xor r13, rdx
    r13 = v6130;

    // 0x140735f57: mov rcx, r13
    rcx = v6143;

    // 0x140735f5e: mov r9, r13
    r9 = v6143;

    // 0x140735f86: mov rdx, rsi
    rdx = v6132;

    // 0x140735f89: xor rdx, rax
    rdx = v6193;

    // 0x140735f90: mov rcx, rdx
    rcx = v6204;

    // 0x140735f97: mov r13, rdx
    r13 = v6204;

    // 0x140735fbc: mov r13, rsi
    r13 = v6132;

    // 0x140735fbf: sub r13, r8
    r13 = v6264;

    // 0x140735fc2: sub r13, rdi
    r13 = v6266;

    // 0x140735fcd: sub rax, r8
    rax = v6286;

    // 0x140735fd0: sub rax, rdi
    rax = v6290;

    // 0x140735fd3: sub rax, r13
    rax = v6298;

    // 0x140735fe3: mov r9, qword ptr [rbp - 0x58]
    r9 = v5403;

    // 0x140735fe7: or r9, qword ptr [rbp - 0x28]
    r9 = v5025;

    // 0x140735fef: mov r11, qword ptr [rbp - 0x40]
    r11 = v5568;

    // 0x140735ff3: or r9, r11
    r9 = v6337;

    // 0x140735ffe: add r10, rbx
    r10 = v5828;

    // 0x140736001: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x140736008: mov rax, qword ptr [rbp - 0x20]
    rax = v5698;

    // 0x140736029: or r14, r9
    r14 = v6415;

    // 0x140736036: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3248;

    // 0x14073603e: imul rax, r14
    rax = v6433;

    // 0x140736057: mov r10, qword ptr [rbp - 0x48]
    r10 = v2792;

    // 0x14073605b: mov rax, r10
    rax = v6462;

    // 0x14073605e: xor rax, rbx
    rax = v6460;

    // 0x140736065: mov rcx, rax
    rcx = v6473;

    // 0x14073606c: mov rdx, rax
    rdx = v6473;

    // 0x140736083: mov rax, r10
    rax = v6462;

    // 0x140736086: xor rax, r9
    rax = v6509;

    // 0x14073608d: mov rcx, rax
    rcx = v6520;

    // 0x140736094: mov r10, rax
    r10 = v6520;

    // 0x1407360c7: sub rax, r8
    rax = v6582;

    // 0x1407360ce: sub rax, rdi
    rax = v6586;

    // 0x1407360d1: add rcx, r13
    rcx = v6282;

    // 0x1407360d4: sub rax, r13
    rax = v6596;

    // 0x1407360d7: add rcx, rsi
    rcx = v6333;

    // 0x1407360da: sub rax, rsi
    rax = v6612;

    // 0x1407360ee: add rdx, rcx
    rdx = v6620;

    // 0x1407360f1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4204;

    // 0x14073611f: add rcx, rax
    rcx = v6669;

    // 0x140736144: or rdi, rcx
    rdi = v6714;

    // 0x140736155: mov rcx, rdi
    rcx = v6772;

    // 0x140736166: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3274;

    // 0x14073616d: lea rax, [rdx + rdi]
    rax = t60;

    // 0x140736171: imul rdi, rsi
    rdi = t61;

    // 0x140736175: add rdi, rdx
    rdi = t62;

    // 0x140736178: mov rdx, rax
    rdx = v6795;

    // 0x14073617b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5776;

    // 0x14073617f: imul rdx, rbx
    rdx = v6809;

    // 0x140736183: sub rdi, rdx
    rdi = t63;

    // 0x140736190: add rsi, rdi
    rsi = t64;

    // 0x140736193: add rcx, rdx
    rcx = t65;

    // 0x140736196: sub rax, rdx
    rax = t66;

    // 0x140736199: mov r13, qword ptr [rbp - 0x38]
    r13 = v4761;

    // 0x1407361a1: add rcx, rsi
    rcx = v6835;

    // 0x1407361a4: sub rax, rsi
    rax = v6843;

    // 0x1407361a7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6339;

    // 0x1407361af: add rax, rcx
    rax = v6857;

    // 0x1407361b2: mov r9, qword ptr [rbp - 0x18]
    r9 = v4064;

    // 0x1407361b6: mov rsi, r9
    rsi = v6887;

    // 0x1407361ca: mov r11, qword ptr [rbp - 0x68]
    r11 = v3287;

    // 0x1407361ce: lea rcx, [rsi + r11]
    rcx = v6907;

    // 0x1407361d5: mov rdi, rcx
    rdi = v6909;

    // 0x1407361d8: sub rcx, rsi
    rcx = v6909;

    // 0x1407361db: mov rsi, r9
    rsi = v6887;

    // 0x1407361f6: mov r10, r8
    r10 = v6689;

    // 0x1407361f9: and rdi, r8
    rdi = t67;

    // 0x1407361fc: mov rsi, r11
    rsi = v6907;

    // 0x1407361ff: shr rsi, 0x24
    rsi = t68;

    // 0x14073620c: adc r9d, esi
    r9 = t69;

    // 0x14073620f: and rcx, r10
    rcx = t70;

    // 0x140736215: sbb r9d, r8d
    r9 = t69;

    // 0x140736220: shl r9, 0x24
    r9 = t71;

    // 0x140736224: or r9, rcx
    r9 = t72;

    // 0x140736231: imul rax, r9
    rax = t73;

    // 0x140736235: mov rcx, r9
    rcx = v7050;

    // 0x140736242: imul rcx, rdx
    rcx = t74;

    // 0x140736246: lea rsi, [rax + r11]
    rsi = t75;

    // 0x14073624a: imul r11, rdx
    r11 = t76;

    // 0x14073624e: add r11, rax
    r11 = t77;

    // 0x140736251: mov rax, qword ptr [rbp - 0x10]
    rax = v5776;

    // 0x140736255: imul rax, rsi
    rax = v7071;

    // 0x140736259: sub r11, rax
    r11 = t78;

    // 0x140736260: add rcx, rax
    rcx = t79;

    // 0x140736263: sub rsi, rax
    rsi = t80;

    // 0x140736266: add rcx, r11
    rcx = v7103;

    // 0x140736269: sub rsi, r11
    rsi = v7111;

    // 0x140736270: add rsi, rcx
    rsi = v7119;

    // 0x140736285: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3300;

    // 0x14073628c: imul rax, rcx
    rax = t81;

    // 0x140736290: imul rax, r14
    rax = v7162;

    // 0x140736294: add rax, rcx
    rax = t82;

    // 0x1407362a9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3188;

    // 0x1407362b0: imul rax, r14
    rax = v7193;

    // 0x1407362cc: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4217;

    // 0x1407362d3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4599;

    // 0x1407362ef: lea rdx, [r8 + rax]
    rdx = v7234;

    // 0x1407362f3: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5056;

    // 0x1407362fa: sub rsi, rdx
    rsi = t83;

    // 0x140736307: add rcx, rsi
    rcx = t84;

    // 0x14073630f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5472;

    // 0x140736319: sub rsi, rcx
    rsi = v7288;

    // 0x14073631c: mov r9, rsi
    r9 = v7296;

    // 0x140736334: sub r15, rcx
    r15 = v7320;

    // 0x140736337: sub r15, rsi
    r15 = v7328;

    // 0x14073634f: add r8, rax
    r8 = v7358;

    // 0x140736352: add r8, rcx
    r8 = v7366;

    // 0x140736355: add r8, rsi
    r8 = v7374;

    // 0x140736365: add rax, rdx
    rax = v7392;

    // 0x14073637a: imul rax, r14
    rax = v7419;

    // 0x14073639d: pop rbp
    rbp = v2057;

    // 0x1429e57b9: mov rbp, rsp
    rbp = v7464;

    // 0x1429e57c3: mov rax, qword ptr [r12 + 0xa8]
    rax = v6441;

    // 0x1429e57d2: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v7400;

    // 0x1429e57fa: mov r10, rdx
    r10 = v7503;

    // 0x1429e57fd: mov r8, rdx
    r8 = v7503;

    // 0x1429e5816: mov rsi, rdx
    rsi = v7564;

    // 0x1429e5820: mov r15, r8
    r15 = v7529;

    // 0x1429e5849: or r9, rsi
    r9 = v7631;

    // 0x1429e58b8: mov rdx, rcx
    rdx = v7764;

    // 0x1429e58f8: or r13, rax
    r13 = v7870;

    // 0x1429e58fb: mov rax, rcx
    rax = v7764;

    // 0x1429e58fe: mov rsi, rcx
    rsi = v7764;

    // 0x1429e593e: mov rcx, r11
    rcx = v7629;

    // 0x1429e5941: or r12, rax
    r12 = v7999;

    // 0x1429e5944: mov rax, rsi
    rax = v7886;

    // 0x1429e5980: mov rsi, rcx
    rsi = v8006;

    // 0x1429e5983: or r11, rax
    r11 = v8117;

    // 0x1429e5995: mov rdx, r8
    rdx = v7529;

    // 0x1429e59cd: or r8, rax
    r8 = v8254;

    // 0x1429e59d4: mov rcx, rax
    rcx = v8268;

    // 0x1429e5a14: or rsi, rcx
    rsi = v8359;

    // 0x1429e5a1a: mov rbx, rax
    rbx = v8382;

    // 0x1429e5a1d: mov rax, qword ptr [rbp - 0x58]
    rax = v6369;

    // 0x1429e5a21: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x1429e5a32: mov r14, rdx
    r14 = v8394;

    // 0x1429e5a35: xor r14, rdi
    r14 = t85;

    // 0x1429e5a38: imul r14, rdi
    r14 = t86;

    // 0x1429e5a3c: mov rcx, r14
    rcx = v8407;

    // 0x1429e5a3f: shr rcx, 0x3c
    rcx = t87;

    // 0x1429e5a43: mov r10, r14
    r10 = v8407;

    // 0x1429e5a46: shr r10, 0x20
    r10 = t88;

    // 0x1429e5a4a: shr r10, cl
    r10 = t89;

    // 0x1429e5a55: xor r10, r14
    r10 = t90;

    // 0x1429e5a58: imul r10, rdi
    r10 = t91;

    // 0x1429e5a66: mov r9, rdx
    r9 = v8394;

    // 0x1429e5a69: xor r9, rax
    r9 = t92;

    // 0x1429e5a6c: imul r9, rax
    r9 = t93;

    // 0x1429e5a70: mov rcx, r9
    rcx = v8473;

    // 0x1429e5a73: shr rcx, 0x3c
    rcx = t94;

    // 0x1429e5a77: mov r15, r9
    r15 = v8473;

    // 0x1429e5a7a: shr r15, 0x20
    r15 = t95;

    // 0x1429e5a7e: shr r15, cl
    r15 = t96;

    // 0x1429e5a81: xor r15, r9
    r15 = t97;

    // 0x1429e5a84: imul r15, rax
    r15 = t98;

    // 0x1429e5a88: xor r15, r10
    r15 = t99;

    // 0x1429e5a95: add r14, r15
    r14 = t100;

    // 0x1429e5aa2: mov rbx, rdx
    rbx = v8394;

    // 0x1429e5aa5: xor rbx, r9
    rbx = t101;

    // 0x1429e5aa8: imul rbx, r9
    rbx = t102;

    // 0x1429e5aac: mov rcx, rbx
    rcx = v8541;

    // 0x1429e5aaf: shr rcx, 0x3c
    rcx = t103;

    // 0x1429e5ab3: mov r15, rbx
    r15 = v8541;

    // 0x1429e5ab6: shr r15, 0x20
    r15 = t104;

    // 0x1429e5aba: shr r15, cl
    r15 = t105;

    // 0x1429e5abd: xor r15, rbx
    r15 = t106;

    // 0x1429e5ac0: imul r15, r9
    r15 = t107;

    // 0x1429e5ac4: xor r15, r10
    r15 = t108;

    // 0x1429e5ad1: mov rax, rdx
    rax = v8394;

    // 0x1429e5ad4: xor rax, r9
    rax = t109;

    // 0x1429e5ad7: imul rax, r9
    rax = t110;

    // 0x1429e5adb: mov rcx, rax
    rcx = v8599;

    // 0x1429e5ade: shr rcx, 0x3c
    rcx = t111;

    // 0x1429e5ae2: mov rbx, rax
    rbx = v8599;

    // 0x1429e5ae5: shr rbx, 0x20
    rbx = t112;

    // 0x1429e5ae9: shr rbx, cl
    rbx = t113;

    // 0x1429e5af6: xor rcx, r15
    rcx = t114;

    // 0x1429e5af9: xor rbx, rax
    rbx = t115;

    // 0x1429e5afc: imul rbx, r9
    rbx = t116;

    // 0x1429e5b00: xor rbx, r10
    rbx = t117;

    // 0x1429e5b0d: xor rax, rbx
    rax = t118;

    // 0x1429e5b13: or rax, rcx
    rax = t119;

    // 0x1429e5b16: sete r15b
    r15 = t120;

    // 0x1429e5b24: xor rdx, rax
    rdx = t121;

    // 0x1429e5b27: imul rdx, rax
    rdx = t122;

    // 0x1429e5b2b: mov rcx, rdx
    rcx = v8689;

    // 0x1429e5b2e: shr rcx, 0x3c
    rcx = t123;

    // 0x1429e5b32: mov r9, rdx
    r9 = v8689;

    // 0x1429e5b35: shr r9, 0x20
    r9 = t124;

    // 0x1429e5b39: shr r9, cl
    r9 = t125;

    // 0x1429e5b3c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6369;

    // 0x1429e5b40: mov rbx, qword ptr [rcx]
    rbx = v6371;

    // 0x1429e5b47: mov rbx, qword ptr [rcx + 8]
    rbx = v6361;

    // 0x1429e5b4f: mov rbx, qword ptr [rcx + 0x50]
    rbx = v2054;

    // 0x1429e5b5a: mov rbx, qword ptr [rcx + 0x88]
    rbx = v2058;

    // 0x1429e5b68: mov rbx, qword ptr [rcx + 0xc0]
    rbx = v2390;

    // 0x1429e5b76: mov rbx, qword ptr [rcx + 0xf0]
    rbx = v6650;

    // 0x1429e5b84: mov rdi, qword ptr [rcx + 0x100]
    rdi = v6879;

    // 0x1429e5b8f: mov rbx, qword ptr [rcx + 0x150]
    rbx = v2403;

    // 0x1429e5b9d: mov rbx, qword ptr [rcx + 0x158]
    rbx = v7139;

    // 0x1429e5bab: mov rbx, qword ptr [rcx + 0x170]
    rbx = v7170;

    // 0x1429e5bb9: mov rbx, qword ptr [rcx + 0x198]
    rbx = v7215;

    // 0x1429e5bc7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7736;

    // 0x1429e5bcb: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7638;

    // 0x1429e5bcf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7778;

    // 0x1429e5bd7: xor r9, rdx
    r9 = t126;

    // 0x1429e5bda: imul r9, rax
    r9 = t127;

    // 0x1429e5bde: xor r9, r10
    r9 = t128;

    // 0x1429e5bee: mov rax, qword ptr [rbp - 0x30]
    rax = v7896;

    // 0x1429e5bfa: mov rax, qword ptr [rbp - 0x28]
    rax = v8025;

    // 0x1429e5c06: mov rax, qword ptr [rbp - 0x20]
    rax = v8143;

    // 0x1429e5c12: mov rax, qword ptr [rbp - 0x18]
    rax = v8280;

    // 0x1429e5c1e: mov rax, qword ptr [rbp - 0x10]
    rax = v8436;

    // 0x1429e5c2b: sete al
    rax = t129;

    // 0x1429e5c2e: and eax, r15d
    rax = t130;

    // 0x1429e5c31: imul rax, r14
    rax = t131;

    // 0x1429e5c35: mov r9, rax
    r9 = v8984;

    // 0x1429e5c42: mov rax, r10
    rax = v8970;

    // 0x1429e5c45: xor rax, rsi
    rax = v8990;

    // 0x1429e5c4c: mov rcx, rax
    rcx = v9001;

    // 0x1429e5c53: mov rdx, rax
    rdx = v9001;

    // 0x1429e5c60: mov r8, r10
    r8 = v8970;

    // 0x1429e5c6d: xor r8, rdi
    r8 = v9039;

    // 0x1429e5c74: mov rcx, r8
    rcx = v9048;

    // 0x1429e5c7b: mov rax, r8
    rax = v9048;

    // 0x1429e5c9d: mov rdi, r10
    rdi = v8970;

    // 0x1429e5ca0: mov r11, r10
    r11 = v8970;

    // 0x1429e5ca3: xor rdi, rsi
    rdi = v9099;

    // 0x1429e5caa: mov rcx, rdi
    rcx = v9112;

    // 0x1429e5cb1: mov r8, rdi
    r8 = v9112;

    // 0x1429e5cdf: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7499;

    // 0x1429e5cf6: sub r10, r9
    r10 = t132;

    // 0x1429e5cf9: mov r14, r9
    r14 = v8988;

    // 0x1429e5d00: add r10, 0x126
    r10 = t133;

    // 0x1429e5d07: imul r10, r13
    r10 = v9213;

    // 0x1429e5d1f: mov r8, r11
    r8 = v9103;

    // 0x1429e5d26: xor r8, rdi
    r8 = v9245;

    // 0x1429e5d2d: mov rcx, r8
    rcx = v9267;

    // 0x1429e5d34: mov r9, r8
    r9 = v9267;

    // 0x1429e5d61: mov r8, rcx
    r8 = v9348;

    // 0x1429e5d6e: mov rdi, r11
    rdi = v9103;

    // 0x1429e5d71: xor rdi, rdx
    rdi = v9352;

    // 0x1429e5d78: mov rcx, rdi
    rcx = v9363;

    // 0x1429e5d7f: mov r15, rdi
    r15 = v9363;

    // 0x1429e5d9e: add r10, r14
    r10 = t134;

    // 0x1429e5da1: mov rax, r15
    rax = v9423;

    // 0x1429e5da4: sub rax, r10
    rax = t135;

    // 0x1429e5db1: add r11, rax
    r11 = t136;

    // 0x1429e5dc2: mov rax, qword ptr [rbp - 0x60]
    rax = v8798;

    // 0x1429e5dc6: mov rdi, rax
    rdi = v9464;

    // 0x1429e5dc9: xor rdi, rdx
    rdi = t137;

    // 0x1429e5dcc: imul rdi, rdx
    rdi = t138;

    // 0x1429e5dd0: mov rcx, rdi
    rcx = v9475;

    // 0x1429e5dd3: shr rcx, 0x3c
    rcx = t139;

    // 0x1429e5dd7: mov rsi, rdi
    rsi = v9475;

    // 0x1429e5dda: shr rsi, 0x20
    rsi = t140;

    // 0x1429e5dde: shr rsi, cl
    rsi = t141;

    // 0x1429e5deb: sub r9, r10
    r9 = t142;

    // 0x1429e5dee: sub r9, r11
    r9 = v9506;

    // 0x1429e5df1: xor rsi, rdi
    rsi = t143;

    // 0x1429e5df4: imul rsi, rdx
    rsi = t144;

    // 0x1429e5e02: mov r14, rax
    r14 = v9464;

    // 0x1429e5e05: xor r14, rdi
    r14 = t145;

    // 0x1429e5e08: imul r14, rdi
    r14 = t146;

    // 0x1429e5e0c: mov rcx, r14
    rcx = v9544;

    // 0x1429e5e0f: shr rcx, 0x3c
    rcx = t147;

    // 0x1429e5e13: mov rdx, r14
    rdx = v9544;

    // 0x1429e5e16: shr rdx, 0x20
    rdx = t148;

    // 0x1429e5e1a: shr rdx, cl
    rdx = t149;

    // 0x1429e5e1d: xor rdx, r14
    rdx = t150;

    // 0x1429e5e20: imul rdx, rdi
    rdx = t151;

    // 0x1429e5e24: xor rdx, rsi
    rdx = t152;

    // 0x1429e5e31: mov r14, rax
    r14 = v9464;

    // 0x1429e5e34: xor r14, rdi
    r14 = t153;

    // 0x1429e5e37: imul r14, rdi
    r14 = t154;

    // 0x1429e5e3b: mov rcx, r14
    rcx = v9602;

    // 0x1429e5e3e: shr rcx, 0x3c
    rcx = t155;

    // 0x1429e5e42: mov r12, r14
    r12 = v9602;

    // 0x1429e5e45: shr r12, 0x20
    r12 = t156;

    // 0x1429e5e49: shr r12, cl
    r12 = t157;

    // 0x1429e5e56: xor rcx, rdx
    rcx = t158;

    // 0x1429e5e59: xor r12, r14
    r12 = t159;

    // 0x1429e5e5c: imul r12, rdi
    r12 = t160;

    // 0x1429e5e60: xor r12, rsi
    r12 = t161;

    // 0x1429e5e6d: xor rdx, r12
    rdx = t162;

    // 0x1429e5e82: or rdx, rcx
    rdx = t163;

    // 0x1429e5e85: sete bl
    rbx = t164;

    // 0x1429e5e92: mov rdx, rax
    rdx = v9464;

    // 0x1429e5e95: xor rax, rdi
    rax = t165;

    // 0x1429e5e98: imul rax, rdi
    rax = t166;

    // 0x1429e5e9c: mov rcx, rax
    rcx = v9704;

    // 0x1429e5e9f: shr rcx, 0x3c
    rcx = t167;

    // 0x1429e5ea3: mov r12, rax
    r12 = v9704;

    // 0x1429e5ea6: shr r12, 0x20
    r12 = t168;

    // 0x1429e5eaa: shr r12, cl
    r12 = t169;

    // 0x1429e5ead: xor r12, rax
    r12 = t170;

    // 0x1429e5eb0: imul r12, rdi
    r12 = t171;

    // 0x1429e5eb7: xor r12, rsi
    r12 = t172;

    // 0x1429e5ec9: sete dil
    rdi = t173;

    // 0x1429e5ed7: xor rdx, r8
    rdx = t174;

    // 0x1429e5eda: imul rdx, r8
    rdx = t175;

    // 0x1429e5ede: mov rcx, rdx
    rcx = v9786;

    // 0x1429e5ee1: shr rcx, 0x3c
    rcx = t176;

    // 0x1429e5ee5: mov r12, rdx
    r12 = v9786;

    // 0x1429e5ee8: shr r12, 0x20
    r12 = t177;

    // 0x1429e5eec: shr r12, cl
    r12 = t178;

    // 0x1429e5ef4: xor r12, rdx
    r12 = t179;

    // 0x1429e5ef7: imul r12, r8
    r12 = t180;

    // 0x1429e5efb: xor r12, rsi
    r12 = t181;

    // 0x1429e5efe: sub r12, r10
    r12 = t182;

    // 0x1429e5f01: sub r12, r11
    r12 = v9842;

    // 0x1429e5f04: sub r12, r9
    r12 = v9850;

    // 0x1429e5f11: add rax, r12
    rax = t183;

    // 0x1429e5f14: add r10, qword ptr [rbp - 0x70]
    r10 = t184;

    // 0x1429e5f18: add r10, r11
    r10 = v9876;

    // 0x1429e5f1b: add r10, r9
    r10 = v9884;

    // 0x1429e5f28: add rcx, r10
    rcx = t185;

    // 0x1429e5f2f: add rcx, rax
    rcx = v9902;

    // 0x1429e5f32: or rdi, r14
    rdi = v9678;

    // 0x1429e5f35: mov r8, qword ptr [rbp - 0x68]
    r8 = v7499;

    // 0x1429e5f3e: mov sil, byte ptr [rbp - 2]
    rsi = t186;

    // 0x1429e5f45: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9330;

    // 0x1429e5f58: or rax, rdi
    rax = v9922;

    // 0x1429e5f73: add rsi, rdx
    rsi = v9984;

    // 0x1429e5f76: imul rsi, qword ptr [rbp - 0x80]
    rsi = t187;

    // 0x1429e5f7b: mov r12, qword ptr [rbp - 0x58]
    r12 = v6369;

    // 0x1429e5f88: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8746;

    // 0x1429e5f8f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8955;

    // 0x1429e5f93: sub rdx, rsi
    rdx = v10022;

    // 0x1429e5f9a: add rdx, rsi
    rdx = v10024;

    // 0x1429e5fa2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8759;

    // 0x1429e5fa9: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8940;

    // 0x1429e5fad: sub rdx, rsi
    rdx = v10057;

    // 0x1429e5fb4: add rdx, rsi
    rdx = v10059;

    // 0x1429e5fd5: add rdx, qword ptr [rbp - 0xc8]
    rdx = v7529;

    // 0x1429e5ffc: add rsi, rdx
    rsi = v10127;

    // 0x1429e600f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8798;

    // 0x1429e6013: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8850;

    // 0x1429e601a: sub rsi, rdx
    rsi = t188;

    // 0x1429e6021: add rsi, rdx
    rsi = v10152;

    // 0x1429e602c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8811;

    // 0x1429e6033: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8910;

    // 0x1429e6037: sub rdx, rsi
    rdx = v10187;

    // 0x1429e603e: add rdx, rsi
    rdx = v10189;

    // 0x1429e6049: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8824;

    // 0x1429e6050: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8925;

    // 0x1429e6054: sub rdx, rsi
    rdx = v10222;

    // 0x1429e605b: add rdx, rsi
    rdx = v10224;

    // 0x1429e607e: add rax, rdx
    rax = v10263;

    // 0x1429e6081: imul rax, qword ptr [rbp - 0xb8]
    rax = t189;

    // 0x1429e609e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9103;

    // 0x1429e60bf: mov r10, qword ptr [rbp - 0x50]
    r10 = v9394;

    // 0x1429e60c3: or r13, r10
    r13 = v9183;

    // 0x1429e60c6: imul rdx, r13
    rdx = v10309;

    // 0x1429e60d5: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8772;

    // 0x1429e60dc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8720;

    // 0x1429e60f3: mov r8, rdx
    r8 = v10363;

    // 0x1429e60f6: mov r9, qword ptr [rbp - 0x28]
    r9 = v8988;

    // 0x1429e60fa: sub rax, r9
    rax = t190;

    // 0x1429e6107: add rdx, rax
    rdx = t191;

    // 0x1429e6117: imul rdx, r13
    rdx = v10402;

    // 0x1429e611b: add r9, rax
    r9 = t192;

    // 0x1429e611e: add r9, rdx
    r9 = t193;

    // 0x1429e613a: add rax, rdx
    rax = v10412;

    // 0x1429e6155: imul rax, r13
    rax = v10492;

    // 0x1429e6163: imul r13, rdx
    r13 = v10498;

    // 0x1429e617b: add rax, rdx
    rax = v10518;

    // 0x1429e618b: add rdx, rcx
    rdx = t194;

    // 0x1429e6195: pop rbp
    rbp = v7459;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10432;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10473;

    // 0x14038d65a: mov rsp, r12
    rsp = v9998;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t195;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t196;
    zmm0 = t197;
    zmm0 = t198;
    zmm0 = t199;
    zmm0 = t200;
    zmm0 = t201;
    zmm0 = t202;

    // 0x14038d675: add rsp, rax
    rsp = t203;

    // 0x14038d691: mov r12, rsp
    r12 = v11369;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t204;

    // 0x14038d698: sub rsp, 8
    rsp = t205;

    // 0x141feb03a: mov rax, qword ptr [r12]
    rax = v9914;

    // 0x141feb048: add rcx, rax
    rcx = t206;

    // 0x141feb059: add rdx, rax
    rdx = t207;

    // 0x141feb064: add rcx, qword ptr [r12 + 0xc0]
    rcx = t208;

    // 0x141feb076: add rax, rcx
    rax = t209;

    // 0x1429e57b8: push rbp
    rsp = t210;

    // 0x1429e57b9: mov rbp, rsp
    rbp = v11461;

    // 0x1429e57bc: sub rsp, 0xd0
    rsp = t211;

    // 0x1429e57d2: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v11422;

    // 0x1429e57fa: mov r10, rdx
    r10 = v11500;

    // 0x1429e57fd: mov r8, rdx
    r8 = v11500;

    // 0x1429e5816: mov rsi, rdx
    rsi = v11561;

    // 0x1429e5820: mov r15, r8
    r15 = v11526;

    // 0x1429e585d: seta sil
    rsi = t212;

    // 0x1429e5874: seta dl
    rdx = t213;

    // 0x1429e588b: setb dl
    rdx = t214;

    // 0x1429e589b: xor rax, rcx
    rax = t215;

    // 0x1429e58a8: add rcx, rax
    rcx = t216;

    // 0x1429e58af: mov eax, edx
    rax = t217;

    // 0x1429e58b1: or al, sil
    rax = t218;

    // 0x1429e58b4: lea rcx, [rbp - 0x78]
    rcx = t219;

    // 0x1429e58b8: mov rdx, rcx
    rdx = v11762;

    // 0x1429e58bb: sub rdx, r9
    rdx = t220;

    // 0x1429e58be: movzx r9d, al
    r9 = t221;

    // 0x1429e58c2: imul rdx, r9
    rdx = t222;

    // 0x1429e58fb: mov rax, rcx
    rax = v11762;

    // 0x1429e58fe: mov rsi, rcx
    rsi = v11762;

    // 0x1429e5901: sub rax, r13
    rax = t223;

    // 0x1429e5904: imul rax, r9
    rax = t224;

    // 0x1429e593e: mov rcx, r11
    rcx = v11626;

    // 0x1429e5944: mov rax, rsi
    rax = v11886;

    // 0x1429e5947: sub rax, r12
    rax = t225;

    // 0x1429e594a: imul rax, r9
    rax = t226;

    // 0x1429e5980: mov rsi, rcx
    rsi = v12006;

    // 0x1429e5986: lea rax, [rbp - 0x78]
    rax = t219;

    // 0x1429e598a: sub rax, r11
    rax = t227;

    // 0x1429e598d: imul rax, r9
    rax = t228;

    // 0x1429e5995: mov rdx, r8
    rdx = v11526;

    // 0x1429e59d0: lea rax, [rbp - 0x78]
    rax = t219;

    // 0x1429e59d4: mov rcx, rax
    rcx = v12268;

    // 0x1429e59d7: sub rcx, r8
    rcx = t229;

    // 0x1429e59da: imul rcx, r9
    rcx = t230;

    // 0x1429e5a17: sub rax, rsi
    rax = t231;

    // 0x1429e5a1a: mov rbx, rax
    rbx = v12382;

    // 0x1429e5a1d: mov rax, qword ptr [rbp - 0x58]
    rax = v11378;

    // 0x1429e5a21: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x1429e5a32: mov r14, rdx
    r14 = v12394;

    // 0x1429e5a35: xor r14, rdi
    r14 = t232;

    // 0x1429e5a38: imul r14, rdi
    r14 = t233;

    // 0x1429e5a3c: mov rcx, r14
    rcx = v12407;

    // 0x1429e5a3f: shr rcx, 0x3c
    rcx = t234;

    // 0x1429e5a43: mov r10, r14
    r10 = v12407;

    // 0x1429e5a46: shr r10, 0x20
    r10 = t235;

    // 0x1429e5a4a: shr r10, cl
    r10 = t236;

    // 0x1429e5a4d: imul rbx, r9
    rbx = t237;

    // 0x1429e5a55: xor r10, r14
    r10 = t238;

    // 0x1429e5a58: imul r10, rdi
    r10 = t239;

    // 0x1429e5a66: mov r9, rdx
    r9 = v12394;

    // 0x1429e5a69: xor r9, rax
    r9 = t240;

    // 0x1429e5a6c: imul r9, rax
    r9 = t241;

    // 0x1429e5a70: mov rcx, r9
    rcx = v12473;

    // 0x1429e5a73: shr rcx, 0x3c
    rcx = t242;

    // 0x1429e5a77: mov r15, r9
    r15 = v12473;

    // 0x1429e5a7a: shr r15, 0x20
    r15 = t243;

    // 0x1429e5a7e: shr r15, cl
    r15 = t244;

    // 0x1429e5a81: xor r15, r9
    r15 = t245;

    // 0x1429e5a84: imul r15, rax
    r15 = t246;

    // 0x1429e5a88: xor r15, r10
    r15 = t247;

    // 0x1429e5a95: add r14, r15
    r14 = t248;

    // 0x1429e5aa2: mov rbx, rdx
    rbx = v12394;

    // 0x1429e5aa5: xor rbx, r9
    rbx = t249;

    // 0x1429e5aa8: imul rbx, r9
    rbx = t250;

    // 0x1429e5aac: mov rcx, rbx
    rcx = v12541;

    // 0x1429e5aaf: shr rcx, 0x3c
    rcx = t251;

    // 0x1429e5ab3: mov r15, rbx
    r15 = v12541;

    // 0x1429e5ab6: shr r15, 0x20
    r15 = t252;

    // 0x1429e5aba: shr r15, cl
    r15 = t253;

    // 0x1429e5abd: xor r15, rbx
    r15 = t254;

    // 0x1429e5ac0: imul r15, r9
    r15 = t255;

    // 0x1429e5ac4: xor r15, r10
    r15 = t256;

    // 0x1429e5ad1: mov rax, rdx
    rax = v12394;

    // 0x1429e5ad4: xor rax, r9
    rax = t257;

    // 0x1429e5ad7: imul rax, r9
    rax = t258;

    // 0x1429e5adb: mov rcx, rax
    rcx = v12599;

    // 0x1429e5ade: shr rcx, 0x3c
    rcx = t259;

    // 0x1429e5ae2: mov rbx, rax
    rbx = v12599;

    // 0x1429e5ae5: shr rbx, 0x20
    rbx = t260;

    // 0x1429e5ae9: shr rbx, cl
    rbx = t261;

    // 0x1429e5af6: xor rcx, r15
    rcx = t262;

    // 0x1429e5af9: xor rbx, rax
    rbx = t263;

    // 0x1429e5afc: imul rbx, r9
    rbx = t264;

    // 0x1429e5b00: xor rbx, r10
    rbx = t265;

    // 0x1429e5b0d: xor rax, rbx
    rax = t266;

    // 0x1429e5b13: or rax, rcx
    rax = t267;

    // 0x1429e5b16: sete r15b
    r15 = t268;

    // 0x1429e5b24: xor rdx, rax
    rdx = t269;

    // 0x1429e5b27: imul rdx, rax
    rdx = t270;

    // 0x1429e5b2b: mov rcx, rdx
    rcx = v12689;

    // 0x1429e5b2e: shr rcx, 0x3c
    rcx = t271;

    // 0x1429e5b32: mov r9, rdx
    r9 = v12689;

    // 0x1429e5b35: shr r9, 0x20
    r9 = t272;

    // 0x1429e5b39: shr r9, cl
    r9 = t273;

    // 0x1429e5b3c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11378;

    // 0x1429e5b40: mov rbx, qword ptr [rcx]
    rbx = v11401;

    // 0x1429e5b47: mov rbx, qword ptr [rcx + 8]
    rbx = v9994;

    // 0x1429e5b84: mov rdi, qword ptr [rcx + 0x100]
    rdi = v10168;

    // 0x1429e5bab: mov rbx, qword ptr [rcx + 0x170]
    rbx = v10273;

    // 0x1429e5bc7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11733;

    // 0x1429e5bcb: mov rbx, qword ptr [rbp - 0x40]
    rbx = v11635;

    // 0x1429e5bcf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11778;

    // 0x1429e5bd7: xor r9, rdx
    r9 = t274;

    // 0x1429e5bda: imul r9, rax
    r9 = t275;

    // 0x1429e5bde: xor r9, r10
    r9 = t276;

    // 0x1429e5bee: mov rax, qword ptr [rbp - 0x30]
    rax = v11896;

    // 0x1429e5bf2: mov rax, qword ptr [rax + r13]
    rax = v12863;

    // 0x1429e5bfa: mov rax, qword ptr [rbp - 0x28]
    rax = v12025;

    // 0x1429e5bfe: mov rax, qword ptr [rax + r12]
    rax = v12863;

    // 0x1429e5c06: mov rax, qword ptr [rbp - 0x20]
    rax = v12143;

    // 0x1429e5c0a: mov rax, qword ptr [rax + r11]
    rax = v12863;

    // 0x1429e5c12: mov rax, qword ptr [rbp - 0x18]
    rax = v12280;

    // 0x1429e5c16: mov rax, qword ptr [rax + r8]
    rax = v12863;

    // 0x1429e5c1e: mov rax, qword ptr [rbp - 0x10]
    rax = v12436;

    // 0x1429e5c22: mov r10, qword ptr [rax + rsi]
    r10 = v12863;

    // 0x1429e5c2b: sete al
    rax = t277;

    // 0x1429e5c2e: and eax, r15d
    rax = t278;

    // 0x1429e5c31: imul rax, r14
    rax = t279;

    // 0x1429e5c35: mov r9, rax
    r9 = v12984;

    // 0x1429e5c42: mov rax, r10
    rax = v12970;

    // 0x1429e5c45: xor rax, rsi
    rax = t280;

    // 0x1429e5c48: imul rax, rsi
    rax = t281;

    // 0x1429e5c4c: mov rcx, rax
    rcx = v13001;

    // 0x1429e5c4f: shr rcx, 0x3c
    rcx = t282;

    // 0x1429e5c53: mov rdx, rax
    rdx = v13001;

    // 0x1429e5c56: shr rdx, 0x20
    rdx = t283;

    // 0x1429e5c5a: shr rdx, cl
    rdx = t284;

    // 0x1429e5c5d: xor rdx, rax
    rdx = t285;

    // 0x1429e5c60: mov r8, r10
    r8 = v12970;

    // 0x1429e5c6d: xor r8, rdi
    r8 = t286;

    // 0x1429e5c70: imul r8, rdi
    r8 = t287;

    // 0x1429e5c74: mov rcx, r8
    rcx = v13048;

    // 0x1429e5c77: shr rcx, 0x3c
    rcx = t288;

    // 0x1429e5c7b: mov rax, r8
    rax = v13048;

    // 0x1429e5c7e: shr rax, 0x20
    rax = t289;

    // 0x1429e5c82: shr rax, cl
    rax = t290;

    // 0x1429e5c85: imul rdx, rsi
    rdx = t291;

    // 0x1429e5c89: xor rax, r8
    rax = t292;

    // 0x1429e5c8c: imul rax, rdi
    rax = t293;

    // 0x1429e5c90: xor rdx, rax
    rdx = t294;

    // 0x1429e5c9d: mov rdi, r10
    rdi = v12970;

    // 0x1429e5ca0: mov r11, r10
    r11 = v12970;

    // 0x1429e5ca3: xor rdi, rsi
    rdi = t295;

    // 0x1429e5ca6: imul rdi, rsi
    rdi = t296;

    // 0x1429e5caa: mov rcx, rdi
    rcx = v13112;

    // 0x1429e5cad: shr rcx, 0x3c
    rcx = t297;

    // 0x1429e5cb1: mov r8, rdi
    r8 = v13112;

    // 0x1429e5cb4: shr r8, 0x20
    r8 = t298;

    // 0x1429e5cb8: shr r8, cl
    r8 = t299;

    // 0x1429e5cc5: xor rcx, rdx
    rcx = t300;

    // 0x1429e5cc8: xor r8, rdi
    r8 = t301;

    // 0x1429e5ccb: imul r8, rsi
    r8 = t302;

    // 0x1429e5ccf: xor r8, rax
    r8 = t303;

    // 0x1429e5cdc: xor rdx, r8
    rdx = t304;

    // 0x1429e5cdf: mov rbx, qword ptr [rbp - 0x68]
    rbx = v11496;

    // 0x1429e5ce3: mov r13d, ebx
    r13 = t305;

    // 0x1429e5ce6: mov esi, dword ptr [rbp - 0x50]
    rsi = t306;

    // 0x1429e5ce9: and r13d, esi
    r13 = t307;

    // 0x1429e5cf6: sub r10, r9
    r10 = t308;

    // 0x1429e5cf9: mov r14, r9
    r14 = v12988;

    // 0x1429e5d00: add r10, 0x126
    r10 = t309;

    // 0x1429e5d07: imul r10, r13
    r10 = t310;

    // 0x1429e5d0b: or rdx, rcx
    rdx = t311;

    // 0x1429e5d12: sete dl
    rdx = t312;

    // 0x1429e5d1f: mov r8, r11
    r8 = v13103;

    // 0x1429e5d26: xor r8, rdi
    r8 = t313;

    // 0x1429e5d29: imul r8, rdi
    r8 = t314;

    // 0x1429e5d2d: mov rcx, r8
    rcx = v13270;

    // 0x1429e5d30: shr rcx, 0x3c
    rcx = t315;

    // 0x1429e5d34: mov r9, r8
    r9 = v13270;

    // 0x1429e5d37: shr r9, 0x20
    r9 = t316;

    // 0x1429e5d3b: shr r9, cl
    r9 = t317;

    // 0x1429e5d3e: xor r9, r8
    r9 = t318;

    // 0x1429e5d41: imul r9, rdi
    r9 = t319;

    // 0x1429e5d45: and sil, dl
    rsi = t320;

    // 0x1429e5d48: xor r9, rax
    r9 = t321;

    // 0x1429e5d57: xor rdx, r9
    rdx = t322;

    // 0x1429e5d5e: sete cl
    rcx = t323;

    // 0x1429e5d61: mov r8, rcx
    r8 = v13351;

    // 0x1429e5d6e: mov rdi, r11
    rdi = v13103;

    // 0x1429e5d71: xor rdi, rdx
    rdi = t324;

    // 0x1429e5d74: imul rdi, rdx
    rdi = t325;

    // 0x1429e5d78: mov rcx, rdi
    rcx = v13366;

    // 0x1429e5d7b: shr rcx, 0x3c
    rcx = t326;

    // 0x1429e5d7f: mov r15, rdi
    r15 = v13366;

    // 0x1429e5d82: shr r15, 0x20
    r15 = t327;

    // 0x1429e5d86: shr r15, cl
    r15 = t328;

    // 0x1429e5d89: movzx ecx, sil
    rcx = t329;

    // 0x1429e5d8d: and r8d, ecx
    r8 = t330;

    // 0x1429e5d94: xor r15, rdi
    r15 = t331;

    // 0x1429e5d97: imul r15, rdx
    r15 = t332;

    // 0x1429e5d9b: xor r15, rax
    r15 = t333;

    // 0x1429e5d9e: add r10, r14
    r10 = t334;

    // 0x1429e5da1: mov rax, r15
    rax = v13429;

    // 0x1429e5da4: sub rax, r10
    rax = t335;

    // 0x1429e5db1: add r11, rax
    r11 = t336;

    // 0x1429e5db4: imul r11, r8
    r11 = t337;

    // 0x1429e5dc2: mov rax, qword ptr [rbp - 0x60]
    rax = v12798;

    // 0x1429e5dc6: mov rdi, rax
    rdi = v13470;

    // 0x1429e5dc9: xor rdi, rdx
    rdi = t338;

    // 0x1429e5dcc: imul rdi, rdx
    rdi = t339;

    // 0x1429e5dd0: mov rcx, rdi
    rcx = v13481;

    // 0x1429e5dd3: shr rcx, 0x3c
    rcx = t340;

    // 0x1429e5dd7: mov rsi, rdi
    rsi = v13481;

    // 0x1429e5dda: shr rsi, 0x20
    rsi = t341;

    // 0x1429e5dde: shr rsi, cl
    rsi = t342;

    // 0x1429e5deb: sub r9, r10
    r9 = t343;

    // 0x1429e5dee: sub r9, r11
    r9 = t344;

    // 0x1429e5df1: xor rsi, rdi
    rsi = t345;

    // 0x1429e5df4: imul rsi, rdx
    rsi = t346;

    // 0x1429e5e02: mov r14, rax
    r14 = v13470;

    // 0x1429e5e05: xor r14, rdi
    r14 = t347;

    // 0x1429e5e08: imul r14, rdi
    r14 = t348;

    // 0x1429e5e0c: mov rcx, r14
    rcx = v13550;

    // 0x1429e5e0f: shr rcx, 0x3c
    rcx = t349;

    // 0x1429e5e13: mov rdx, r14
    rdx = v13550;

    // 0x1429e5e16: shr rdx, 0x20
    rdx = t350;

    // 0x1429e5e1a: shr rdx, cl
    rdx = t351;

    // 0x1429e5e1d: xor rdx, r14
    rdx = t352;

    // 0x1429e5e20: imul rdx, rdi
    rdx = t353;

    // 0x1429e5e24: xor rdx, rsi
    rdx = t354;

    // 0x1429e5e31: mov r14, rax
    r14 = v13470;

    // 0x1429e5e34: xor r14, rdi
    r14 = t355;

    // 0x1429e5e37: imul r14, rdi
    r14 = t356;

    // 0x1429e5e3b: mov rcx, r14
    rcx = v13608;

    // 0x1429e5e3e: shr rcx, 0x3c
    rcx = t357;

    // 0x1429e5e42: mov r12, r14
    r12 = v13608;

    // 0x1429e5e45: shr r12, 0x20
    r12 = t358;

    // 0x1429e5e49: shr r12, cl
    r12 = t359;

    // 0x1429e5e56: xor rcx, rdx
    rcx = t360;

    // 0x1429e5e59: xor r12, r14
    r12 = t361;

    // 0x1429e5e5c: imul r12, rdi
    r12 = t362;

    // 0x1429e5e60: xor r12, rsi
    r12 = t363;

    // 0x1429e5e6d: xor rdx, r12
    rdx = t364;

    // 0x1429e5e70: mov r8b, byte ptr [rbp - 1]
    r8 = t365;

    // 0x1429e5e74: mov edi, r8d
    rdi = t366;

    // 0x1429e5e77: and dil, bl
    rdi = t367;

    // 0x1429e5e7a: movzx r14d, dil
    r14 = t368;

    // 0x1429e5e7e: imul r9, r14
    r9 = t369;

    // 0x1429e5e82: or rdx, rcx
    rdx = t370;

    // 0x1429e5e85: sete bl
    rbx = t371;

    // 0x1429e5e92: mov rdx, rax
    rdx = v13470;

    // 0x1429e5e95: xor rax, rdi
    rax = t372;

    // 0x1429e5e98: imul rax, rdi
    rax = t373;

    // 0x1429e5e9c: mov rcx, rax
    rcx = v13713;

    // 0x1429e5e9f: shr rcx, 0x3c
    rcx = t374;

    // 0x1429e5ea3: mov r12, rax
    r12 = v13713;

    // 0x1429e5ea6: shr r12, 0x20
    r12 = t375;

    // 0x1429e5eaa: shr r12, cl
    r12 = t376;

    // 0x1429e5ead: xor r12, rax
    r12 = t377;

    // 0x1429e5eb0: imul r12, rdi
    r12 = t378;

    // 0x1429e5eb4: and bl, r8b
    rbx = t379;

    // 0x1429e5eb7: xor r12, rsi
    r12 = t380;

    // 0x1429e5ec9: sete dil
    rdi = t381;

    // 0x1429e5ed7: xor rdx, r8
    rdx = t382;

    // 0x1429e5eda: imul rdx, r8
    rdx = t383;

    // 0x1429e5ede: mov rcx, rdx
    rcx = v13795;

    // 0x1429e5ee1: shr rcx, 0x3c
    rcx = t384;

    // 0x1429e5ee5: mov r12, rdx
    r12 = v13795;

    // 0x1429e5ee8: shr r12, 0x20
    r12 = t385;

    // 0x1429e5eec: shr r12, cl
    r12 = t386;

    // 0x1429e5eef: movzx ecx, bl
    rcx = t387;

    // 0x1429e5ef2: and edi, ecx
    rdi = t388;

    // 0x1429e5ef4: xor r12, rdx
    r12 = t389;

    // 0x1429e5ef7: imul r12, r8
    r12 = t390;

    // 0x1429e5efb: xor r12, rsi
    r12 = t391;

    // 0x1429e5efe: sub r12, r10
    r12 = t392;

    // 0x1429e5f01: sub r12, r11
    r12 = t393;

    // 0x1429e5f04: sub r12, r9
    r12 = t394;

    // 0x1429e5f11: add rax, r12
    rax = t395;

    // 0x1429e5f14: add r10, qword ptr [rbp - 0x70]
    r10 = t396;

    // 0x1429e5f18: add r10, r11
    r10 = t397;

    // 0x1429e5f1b: add r10, r9
    r10 = t398;

    // 0x1429e5f28: add rcx, r10
    rcx = t399;

    // 0x1429e5f2b: imul rax, rdi
    rax = t400;

    // 0x1429e5f2f: add rcx, rax
    rcx = t401;

    // 0x1429e5f32: or rdi, r14
    rdi = t402;

    // 0x1429e5f35: mov r8, qword ptr [rbp - 0x68]
    r8 = v11496;

    // 0x1429e5f39: mov eax, r8d
    rax = t403;

    // 0x1429e5f3c: not al
    rax = t404;

    // 0x1429e5f3e: mov sil, byte ptr [rbp - 2]
    rsi = t405;

    // 0x1429e5f42: or al, sil
    rax = t406;

    // 0x1429e5f45: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13333;

    // 0x1429e5f49: or rdx, qword ptr [rbp - 0x18]
    rdx = t407;

    // 0x1429e5f4d: setne dl
    rdx = t408;

    // 0x1429e5f50: or dl, sil
    rdx = t409;

    // 0x1429e5f53: and dl, al
    rdx = t410;

    // 0x1429e5f55: movzx eax, dl
    rax = t411;

    // 0x1429e5f58: or rax, rdi
    rax = t412;

    // 0x1429e5f65: imul rdx, rax
    rdx = t413;

    // 0x1429e5f73: add rsi, rdx
    rsi = t414;

    // 0x1429e5f76: imul rsi, qword ptr [rbp - 0x80]
    rsi = t415;

    // 0x1429e5f7b: mov r12, qword ptr [rbp - 0x58]
    r12 = v11378;

    // 0x1429e5f88: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12746;

    // 0x1429e5f8f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12955;

    // 0x1429e5f93: sub rdx, rsi
    rdx = t416;

    // 0x1429e5f96: imul rdx, rax
    rdx = t417;

    // 0x1429e5f9a: add rdx, rsi
    rdx = t418;

    // 0x1429e5fa2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12759;

    // 0x1429e5fa9: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12940;

    // 0x1429e5fad: sub rdx, rsi
    rdx = t419;

    // 0x1429e5fb0: imul rdx, rax
    rdx = t420;

    // 0x1429e5fb4: add rdx, rsi
    rdx = t421;

    // 0x1429e5fd1: imul rdx, rax
    rdx = t422;

    // 0x1429e5fd5: add rdx, qword ptr [rbp - 0xc8]
    rdx = t423;

    // 0x1429e5fee: imul rdx, rax
    rdx = t424;

    // 0x1429e5ffc: add rsi, rdx
    rsi = t425;

    // 0x1429e600f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v12798;

    // 0x1429e6013: mov rsi, qword ptr [rbp - 0x98]
    rsi = v12850;

    // 0x1429e601a: sub rsi, rdx
    rsi = t426;

    // 0x1429e601d: imul rsi, rdi
    rsi = t427;

    // 0x1429e6021: add rsi, rdx
    rsi = t428;

    // 0x1429e602c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12811;

    // 0x1429e6033: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12910;

    // 0x1429e6037: sub rdx, rsi
    rdx = t429;

    // 0x1429e603a: imul rdx, rax
    rdx = t430;

    // 0x1429e603e: add rdx, rsi
    rdx = t431;

    // 0x1429e6049: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v12824;

    // 0x1429e6050: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12925;

    // 0x1429e6054: sub rdx, rsi
    rdx = t432;

    // 0x1429e6057: imul rdx, rax
    rdx = t433;

    // 0x1429e605b: add rdx, rsi
    rdx = t434;

    // 0x1429e6070: imul rdx, rax
    rdx = t435;

    // 0x1429e607e: add rax, rdx
    rax = t436;

    // 0x1429e6081: imul rax, qword ptr [rbp - 0xb8]
    rax = t437;

    // 0x1429e609b: xor rax, r8
    rax = t438;

    // 0x1429e609e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v13103;

    // 0x1429e60a2: sub rsi, rax
    rsi = t439;

    // 0x1429e60af: add rdx, rsi
    rdx = t440;

    // 0x1429e60bc: add rsi, rax
    rsi = t441;

    // 0x1429e60bf: mov r10, qword ptr [rbp - 0x50]
    r10 = v13400;

    // 0x1429e60c3: or r13, r10
    r13 = t442;

    // 0x1429e60c6: imul rdx, r13
    rdx = t443;

    // 0x1429e60ca: add rsi, rdx
    rsi = t444;

    // 0x1429e60d5: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v12772;

    // 0x1429e60dc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12720;

    // 0x1429e60e0: add rdx, rsi
    rdx = t445;

    // 0x1429e60ed: xor rax, r8
    rax = t446;

    // 0x1429e60f0: sub rax, rdx
    rax = t447;

    // 0x1429e60f3: mov r8, rdx
    r8 = v14378;

    // 0x1429e60f6: mov r9, qword ptr [rbp - 0x28]
    r9 = v12988;

    // 0x1429e60fa: sub rax, r9
    rax = t448;

    // 0x1429e6107: add rdx, rax
    rdx = t449;

    // 0x1429e6114: add rax, r8
    rax = t450;

    // 0x1429e6117: imul rdx, r13
    rdx = t451;

    // 0x1429e611b: add r9, rax
    r9 = t452;

    // 0x1429e611e: add r9, rdx
    r9 = t453;

    // 0x1429e6133: add rdx, r15
    rdx = t454;

    // 0x1429e6136: imul rdx, r10
    rdx = t455;

    // 0x1429e613a: add rax, rdx
    rax = t456;

    // 0x1429e613d: add rax, 0x9d346
    rax = t457;

    // 0x1429e6155: imul rax, r13
    rax = t458;

    // 0x1429e6163: imul r13, rdx
    r13 = t459;

    // 0x1429e6171: add rdx, r13
    rdx = t460;

    // 0x1429e6174: imul rdx, rdi
    rdx = t461;

    // 0x1429e6178: add rax, rsi
    rax = t462;

    // 0x1429e617b: add rax, rdx
    rax = t463;

    // 0x1429e6188: add rdx, rax
    rdx = t464;

    // 0x1429e618b: add rdx, rcx
    rdx = t465;

    // 0x1429e618e: add rsp, 0xd0
    rsp = t466;

    // 0x1429e6195: pop rbp
    rbp = v10560;
    rsp = t467;

    // 0x1403ef82e: mov rsp, r12
    rsp = v14013;

    // 0x1403ef831: call 0x14038d18e
    rsp = t468;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14009;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14053;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14088;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14152;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14183;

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
    rbx = v14218;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14253;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14288;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t469;

    // 0x1403ef836: lea rsp, [rsp + 0x1c0]
    rsp = t470;

    // 0x1403ef83e: ret
    rsp = t471;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t479;
    *(uint8_t*)0x7fff001fee76 = t480;
    *(uint8_t*)0x7fff001fee75 = t481;
    *(uint8_t*)0x7fff001fee74 = t482;
    *(uint8_t*)0x7fff001fee73 = t483;
    *(uint8_t*)0x7fff001fee72 = t484;
    *(uint8_t*)0x7fff001fee71 = t485;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t486;
    *(uint8_t*)0x7fff001fee96 = t487;
    *(uint8_t*)0x7fff001fee95 = t488;
    *(uint8_t*)0x7fff001fee94 = t489;
    *(uint8_t*)0x7fff001fee93 = t490;
    *(uint8_t*)0x7fff001fee92 = t491;
    *(uint8_t*)0x7fff001fee91 = t492;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t493;
    *(uint8_t*)0x7fff001feece = t494;
    *(uint8_t*)0x7fff001feecd = t495;
    *(uint8_t*)0x7fff001feecc = t496;
    *(uint8_t*)0x7fff001feecb = t497;
    *(uint8_t*)0x7fff001feeca = t498;
    *(uint8_t*)0x7fff001feec9 = t499;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t507;
    *(uint8_t*)0x7fff001fef2e = t508;
    *(uint8_t*)0x7fff001fef2d = t509;
    *(uint8_t*)0x7fff001fef2c = t510;
    *(uint8_t*)0x7fff001fef2b = t511;
    *(uint8_t*)0x7fff001fef2a = t512;
    *(uint8_t*)0x7fff001fef29 = t513;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t514;
    *(uint8_t*)0x7fff001fef3e = t515;
    *(uint8_t*)0x7fff001fef3d = t516;
    *(uint8_t*)0x7fff001fef3c = t517;
    *(uint8_t*)0x7fff001fef3b = t518;
    *(uint8_t*)0x7fff001fef3a = t519;
    *(uint8_t*)0x7fff001fef39 = t520;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t521;
    *(uint8_t*)0x7fff001fef46 = t522;
    *(uint8_t*)0x7fff001fef45 = t523;
    *(uint8_t*)0x7fff001fef44 = t524;
    *(uint8_t*)0x7fff001fef43 = t525;
    *(uint8_t*)0x7fff001fef42 = t526;
    *(uint8_t*)0x7fff001fef41 = t527;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t528;
    *(uint8_t*)0x7fff001fef66 = t529;
    *(uint8_t*)0x7fff001fef65 = t530;
    *(uint8_t*)0x7fff001fef64 = t531;
    *(uint8_t*)0x7fff001fef63 = t532;
    *(uint8_t*)0x7fff001fef62 = t533;
    *(uint8_t*)0x7fff001fef61 = t534;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t535;
    *(uint8_t*)0x7fff001fef96 = t536;
    *(uint8_t*)0x7fff001fef95 = t537;
    *(uint8_t*)0x7fff001fef94 = t538;
    *(uint8_t*)0x7fff001fef93 = t539;
    *(uint8_t*)0x7fff001fef92 = t540;
    *(uint8_t*)0x7fff001fef91 = t541;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t542;
    *(uint8_t*)0x7fff001fef9e = t543;
    *(uint8_t*)0x7fff001fef9d = t544;
    *(uint8_t*)0x7fff001fef9c = t545;
    *(uint8_t*)0x7fff001fef9b = t546;
    *(uint8_t*)0x7fff001fef9a = t547;
    *(uint8_t*)0x7fff001fef99 = t548;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403eb436: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f2968e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f2969f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140735456: push rbp
    *(uint8_t*)0x7fff001fee37 = t528;
    *(uint8_t*)0x7fff001fee36 = t529;
    *(uint8_t*)0x7fff001fee35 = t530;
    *(uint8_t*)0x7fff001fee34 = t531;
    *(uint8_t*)0x7fff001fee33 = t532;
    *(uint8_t*)0x7fff001fee32 = t533;
    *(uint8_t*)0x7fff001fee31 = t534;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140735498: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2836;

    // 0x140735511: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2915;

    // 0x14073556b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140735578: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3105;

    // 0x14073558d: cmp rax, r8
    *(bytes<0>*)<sym> = 0xe732ae7bd76ed72b;

    // 0x1407355a0: cmp rdx, r8
    *(bytes<0>*)<sym> = 0xe732ae7bd76ed72c;

    // 0x1407355a6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3129;

    // 0x1407355b0: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3173;

    // 0x1407355bb: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xe4;
    *(uint8_t*)0x7fff001fedbe = 0x12;
    *(uint8_t*)0x7fff001fedbd = 0x6a;
    *(uint8_t*)0x7fff001fedbc = 0x40;
    *(uint8_t*)0x7fff001fedbb = 0x81;
    *(uint8_t*)0x7fff001fedba = 0xc8;
    *(uint8_t*)0x7fff001fedb9 = 0x2b;
    *(uint64_t*)0x7fff001fedb8 = v3188;

    // 0x1407355db: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t556;
    *(uint8_t*)0x7fff001fed8e = t557;
    *(uint8_t*)0x7fff001fed8d = t558;
    *(uint8_t*)0x7fff001fed8c = t559;
    *(uint8_t*)0x7fff001fed8b = t560;
    *(uint8_t*)0x7fff001fed8a = t561;
    *(uint8_t*)0x7fff001fed89 = t562;
    *(uint64_t*)0x7fff001fed88 = v3233;

    // 0x1407355f2: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3248;

    // 0x1407355fe: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3261;

    // 0x14073560d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t563;
    *(uint8_t*)0x7fff001fed6e = t564;
    *(uint8_t*)0x7fff001fed6d = t565;
    *(uint8_t*)0x7fff001fed6c = t566;
    *(uint8_t*)0x7fff001fed6b = t567;
    *(uint8_t*)0x7fff001fed6a = t568;
    *(uint8_t*)0x7fff001fed69 = t569;
    *(uint64_t*)0x7fff001fed68 = v3274;

    // 0x14073561c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t570;
    *(uint8_t*)0x7fff001fedce = t571;
    *(uint8_t*)0x7fff001fedcd = t572;
    *(uint8_t*)0x7fff001fedcc = t573;
    *(uint8_t*)0x7fff001fedcb = t574;
    *(uint8_t*)0x7fff001fedca = t575;
    *(uint8_t*)0x7fff001fedc9 = t576;
    *(uint64_t*)0x7fff001fedc8 = v3287;

    // 0x140735628: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t577;
    *(uint8_t*)0x7fff001fed66 = t578;
    *(uint8_t*)0x7fff001fed65 = t579;
    *(uint8_t*)0x7fff001fed64 = t580;
    *(uint8_t*)0x7fff001fed63 = t581;
    *(uint8_t*)0x7fff001fed62 = t582;
    *(uint8_t*)0x7fff001fed61 = t583;
    *(uint64_t*)0x7fff001fed60 = v3300;

    // 0x14073569b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3313;

    // 0x140735720: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x140735747: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073577a: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3686;

    // 0x1407357f0: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3764;

    // 0x14073584d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073585a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3963;

    // 0x14073586c: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x14073589c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4064;

    // 0x1407358b5: cmp rax, 0x10
    *(bytes<0>*)<sym> = t584;

    // 0x1407358b9: adc r11d, 0
    *(bytes<0>*)<sym> = t585;

    // 0x140735917: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v4217;

    // 0x140735a49: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4568;

    // 0x140735a58: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v4599;

    // 0x140735ae2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4761;

    // 0x140735aff: cmp r9, rcx
    *(bytes<0>*)<sym> = t586;

    // 0x140735b42: cmp r11, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x140735b85: cmp r14, rcx
    *(bytes<0>*)<sym> = t588;

    // 0x140735b90: and ecx, r9d
    *(bytes<0>*)<sym> = t589;

    // 0x140735bc1: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5025;

    // 0x140735bcf: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t590;
    *(uint8_t*)0x7fff001fed96 = t591;
    *(uint8_t*)0x7fff001fed95 = t592;
    *(uint8_t*)0x7fff001fed94 = t593;
    *(uint8_t*)0x7fff001fed93 = t594;
    *(uint8_t*)0x7fff001fed92 = t595;
    *(uint8_t*)0x7fff001fed91 = t596;
    *(uint64_t*)0x7fff001fed90 = v5056;

    // 0x140735c5b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140735ca4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140735ce7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140735cf8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5403;

    // 0x140735d2b: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5472;

    // 0x140735d78: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v5568;

    // 0x140735dc8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5698;

    // 0x140735dd6: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v4204;

    // 0x140735e1f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5776;

    // 0x140735ffa: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6339;

    // 0x14073600c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6371;

    // 0x140736010: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t597;
    *(uint8_t*)0x7fff001fee4e = t598;
    *(uint8_t*)0x7fff001fee4d = t599;
    *(uint8_t*)0x7fff001fee4c = t600;
    *(uint8_t*)0x7fff001fee4b = t601;
    *(uint8_t*)0x7fff001fee4a = t602;
    *(uint8_t*)0x7fff001fee49 = t603;
    *(uint64_t*)0x7fff001fee48 = v6361;

    // 0x140736045: mov qword ptr [r12 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v6441;

    // 0x14073612b: cmp rax, rsi
    *(bytes<0>*)<sym> = v6669;

    // 0x140736132: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v6650;

    // 0x14073613a: cmp rcx, rsi
    *(bytes<0>*)<sym> = v6714;

    // 0x140736209: cmp rdi, rdx
    *(bytes<0>*)<sym> = v6967;

    // 0x14073620c: adc r9d, esi
    *(bytes<0>*)<sym> = t604;

    // 0x140736212: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140736218: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t605;
    *(uint8_t*)0x7fff001fef46 = t606;
    *(uint8_t*)0x7fff001fef45 = t607;
    *(uint8_t*)0x7fff001fef44 = t608;
    *(uint8_t*)0x7fff001fef43 = t609;
    *(uint8_t*)0x7fff001fef42 = t610;
    *(uint8_t*)0x7fff001fef41 = t611;
    *(uint64_t*)0x7fff001fef40 = v6879;

    // 0x140736273: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t612;
    *(uint8_t*)0x7fff001fef9e = t613;
    *(uint8_t*)0x7fff001fef9d = t614;
    *(uint8_t*)0x7fff001fef9c = t615;
    *(uint8_t*)0x7fff001fef9b = t616;
    *(uint8_t*)0x7fff001fef9a = t617;
    *(uint8_t*)0x7fff001fef99 = t618;
    *(uint64_t*)0x7fff001fef98 = v7139;

    // 0x140736297: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t619;
    *(uint8_t*)0x7fff001fefb6 = t620;
    *(uint8_t*)0x7fff001fefb5 = t621;
    *(uint8_t*)0x7fff001fefb4 = t622;
    *(uint8_t*)0x7fff001fefb3 = t623;
    *(uint8_t*)0x7fff001fefb2 = t624;
    *(uint8_t*)0x7fff001fefb1 = t625;
    *(uint64_t*)0x7fff001fefb0 = v7170;

    // 0x1407362c4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7215;

    // 0x140736368: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7400;

    // 0x1429e57b8: push rbp
    *(uint8_t*)0x7fff001fee37 = t626;
    *(uint8_t*)0x7fff001fee36 = t627;
    *(uint8_t*)0x7fff001fee35 = t628;
    *(uint8_t*)0x7fff001fee34 = t629;
    *(uint8_t*)0x7fff001fee33 = t630;
    *(uint8_t*)0x7fff001fee32 = t631;
    *(uint8_t*)0x7fff001fee31 = t632;
    *(uint64_t*)0x7fff001fee30 = v7459;

    // 0x1429e57cb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x4a;
    *(uint8_t*)0x7fff001fed66 = 0x6d;
    *(uint8_t*)0x7fff001fed65 = 0xc6;
    *(uint8_t*)0x7fff001fed64 = 0x5e;
    *(uint8_t*)0x7fff001fed63 = 0xbf;
    *(uint8_t*)0x7fff001fed62 = 0x39;
    *(uint8_t*)0x7fff001fed61 = 0xd0;
    *(uint64_t*)0x7fff001fed60 = v7486;

    // 0x1429e580b: cmp r9d, 0x48
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1429e5829: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x1429e584c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v7638;

    // 0x1429e585a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe8fc27ab34a78f70;

    // 0x1429e5871: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x2c5f642e97778e24;

    // 0x1429e5877: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x1429e5884: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x2c5f642e97778e23;

    // 0x1429e5887: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xb9;
    *(uint8_t*)0x7fff001fedce = 0x86;
    *(uint8_t*)0x7fff001fedcd = 0x67;
    *(uint8_t*)0x7fff001fedcc = 0x4c;
    *(uint8_t*)0x7fff001fedcb = 0xf6;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0xb5;
    *(uint64_t*)0x7fff001fedc8 = v7499;

    // 0x1429e58ab: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7736;

    // 0x1429e58c6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7778;

    // 0x1429e58d1: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x50;

    // 0x1429e58e5: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e5908: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7896;

    // 0x1429e590c: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v6369;

    // 0x1429e5917: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x58;

    // 0x1429e592b: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e594e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8025;

    // 0x1429e5959: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x60;

    // 0x1429e596d: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e5991: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8143;

    // 0x1429e5998: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v7529;

    // 0x1429e59a6: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x68;

    // 0x1429e59ba: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e59de: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8280;

    // 0x1429e59e7: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x70;

    // 0x1429e59f8: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e5a51: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8436;

    // 0x1429e5b43: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x23;
    *(uint8_t*)0x7fff001fedc6 = 0xaa;
    *(uint8_t*)0x7fff001fedc5 = 0x25;
    *(uint8_t*)0x7fff001fedc4 = 0x8a;
    *(uint8_t*)0x7fff001fedc3 = 0xd4;
    *(uint8_t*)0x7fff001fedc2 = 0x5a;
    *(uint8_t*)0x7fff001fedc1 = 0xf9;
    *(uint64_t*)0x7fff001fedc0 = v8720;

    // 0x1429e5b4b: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t633;
    *(uint8_t*)0x7fff001fedb6 = t634;
    *(uint8_t*)0x7fff001fedb5 = t635;
    *(uint8_t*)0x7fff001fedb4 = t636;
    *(uint8_t*)0x7fff001fedb3 = t637;
    *(uint8_t*)0x7fff001fedb2 = t638;
    *(uint8_t*)0x7fff001fedb1 = t639;
    *(uint64_t*)0x7fff001fedb0 = v8733;

    // 0x1429e5b53: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t640;
    *(uint8_t*)0x7fff001fedae = t641;
    *(uint8_t*)0x7fff001fedad = t642;
    *(uint8_t*)0x7fff001fedac = t643;
    *(uint8_t*)0x7fff001fedab = t644;
    *(uint8_t*)0x7fff001fedaa = t645;
    *(uint8_t*)0x7fff001feda9 = t646;
    *(uint64_t*)0x7fff001feda8 = v8746;

    // 0x1429e5b61: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t647;
    *(uint8_t*)0x7fff001feda6 = t648;
    *(uint8_t*)0x7fff001feda5 = t649;
    *(uint8_t*)0x7fff001feda4 = t650;
    *(uint8_t*)0x7fff001feda3 = t651;
    *(uint8_t*)0x7fff001feda2 = t652;
    *(uint8_t*)0x7fff001feda1 = t653;
    *(uint64_t*)0x7fff001feda0 = v8759;

    // 0x1429e5b6f: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v8772;

    // 0x1429e5b7d: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8785;

    // 0x1429e5b8b: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t654;
    *(uint8_t*)0x7fff001fedd6 = t655;
    *(uint8_t*)0x7fff001fedd5 = t656;
    *(uint8_t*)0x7fff001fedd4 = t657;
    *(uint8_t*)0x7fff001fedd3 = t658;
    *(uint8_t*)0x7fff001fedd2 = t659;
    *(uint8_t*)0x7fff001fedd1 = t660;
    *(uint64_t*)0x7fff001fedd0 = v8798;

    // 0x1429e5b96: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t661;
    *(uint8_t*)0x7fff001fed8e = t662;
    *(uint8_t*)0x7fff001fed8d = t663;
    *(uint8_t*)0x7fff001fed8c = t664;
    *(uint8_t*)0x7fff001fed8b = t665;
    *(uint8_t*)0x7fff001fed8a = t666;
    *(uint8_t*)0x7fff001fed89 = t667;
    *(uint64_t*)0x7fff001fed88 = v8811;

    // 0x1429e5ba4: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t668;
    *(uint8_t*)0x7fff001fed86 = t669;
    *(uint8_t*)0x7fff001fed85 = t670;
    *(uint8_t*)0x7fff001fed84 = t671;
    *(uint8_t*)0x7fff001fed83 = t672;
    *(uint8_t*)0x7fff001fed82 = t673;
    *(uint8_t*)0x7fff001fed81 = t674;
    *(uint64_t*)0x7fff001fed80 = v8824;

    // 0x1429e5bb2: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t675;
    *(uint8_t*)0x7fff001fed7e = t676;
    *(uint8_t*)0x7fff001fed7d = t677;
    *(uint8_t*)0x7fff001fed7c = t678;
    *(uint8_t*)0x7fff001fed7b = t679;
    *(uint8_t*)0x7fff001fed7a = t680;
    *(uint8_t*)0x7fff001fed79 = t681;
    *(uint64_t*)0x7fff001fed78 = v8837;

    // 0x1429e5bc0: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x2b;
    *(uint8_t*)0x7fff001fed9e = 0x6f;
    *(uint8_t*)0x7fff001fed9d = 0x27;
    *(uint8_t*)0x7fff001fed9c = 0xf2;
    *(uint8_t*)0x7fff001fed9b = 0xed;
    *(uint8_t*)0x7fff001fed9a = 0x58;
    *(uint8_t*)0x7fff001fed99 = 0xe9;
    *(uint64_t*)0x7fff001fed98 = v8850;

    // 0x1429e5bd3: mov qword ptr [rdi + rbx], rcx
    *(uint64_t*)0x7fff001ff048 = v8863;

    // 0x1429e5beb: cmp r9, rax
    *(bytes<0>*)<sym> = t682;

    // 0x1429e5bf6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8910;

    // 0x1429e5c02: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8925;

    // 0x1429e5c0e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8940;

    // 0x1429e5c1a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8955;

    // 0x1429e5c2e: and eax, r15d
    *(bytes<0>*)<sym> = t683;

    // 0x1429e5cfc: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t684;
    *(uint8_t*)0x7fff001fee0e = t685;
    *(uint8_t*)0x7fff001fee0d = t686;
    *(uint8_t*)0x7fff001fee0c = t687;
    *(uint8_t*)0x7fff001fee0b = t688;
    *(uint8_t*)0x7fff001fee0a = t689;
    *(uint8_t*)0x7fff001fee09 = t690;
    *(uint64_t*)0x7fff001fee08 = v8988;

    // 0x1429e5d0e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9225;

    // 0x1429e5d22: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v9103;

    // 0x1429e5d5a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9330;

    // 0x1429e5d90: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v9394;

    // 0x1429e5ec6: cmp r12, rax
    *(bytes<0>*)<sym> = t691;

    // 0x1429e5f7f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t692;
    *(uint8_t*)0x7fff001fee46 = t693;
    *(uint8_t*)0x7fff001fee45 = t694;
    *(uint8_t*)0x7fff001fee44 = t695;
    *(uint8_t*)0x7fff001fee43 = t696;
    *(uint8_t*)0x7fff001fee42 = t697;
    *(uint8_t*)0x7fff001fee41 = t698;
    *(uint64_t*)0x7fff001fee40 = v9914;

    // 0x1429e5f83: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t699;
    *(uint8_t*)0x7fff001fee4e = t700;
    *(uint8_t*)0x7fff001fee4d = t701;
    *(uint8_t*)0x7fff001fee4c = t702;
    *(uint8_t*)0x7fff001fee4b = t703;
    *(uint8_t*)0x7fff001fee4a = t704;
    *(uint8_t*)0x7fff001fee49 = t705;
    *(uint64_t*)0x7fff001fee48 = v9994;

    // 0x1429e5f9d: mov qword ptr [r12 + 0x50], rdx
    *(uint64_t*)0x7fff001fee90 = v10038;

    // 0x1429e5fb7: mov qword ptr [r12 + 0x88], rdx
    *(uint64_t*)0x7fff001feec8 = v10073;

    // 0x1429e5fdc: mov qword ptr [r12 + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v10102;

    // 0x1429e6007: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v10137;

    // 0x1429e6024: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t706;
    *(uint8_t*)0x7fff001fef46 = t707;
    *(uint8_t*)0x7fff001fef45 = t708;
    *(uint8_t*)0x7fff001fef44 = t709;
    *(uint8_t*)0x7fff001fef43 = t710;
    *(uint8_t*)0x7fff001fef42 = t711;
    *(uint8_t*)0x7fff001fef41 = t712;
    *(uint64_t*)0x7fff001fef40 = v10168;

    // 0x1429e6041: mov qword ptr [r12 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v10203;

    // 0x1429e605e: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v10238;

    // 0x1429e6089: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t713;
    *(uint8_t*)0x7fff001fefb6 = t714;
    *(uint8_t*)0x7fff001fefb5 = t715;
    *(uint8_t*)0x7fff001fefb4 = t716;
    *(uint8_t*)0x7fff001fefb3 = t717;
    *(uint8_t*)0x7fff001fefb2 = t718;
    *(uint8_t*)0x7fff001fefb1 = t719;
    *(uint64_t*)0x7fff001fefb0 = v10273;

    // 0x1429e60cd: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v10340;

    // 0x1429e6121: mov qword ptr [r12 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = t720;
    *(uint8_t*)0x7fff001fefe6 = t721;
    *(uint8_t*)0x7fff001fefe5 = t722;
    *(uint8_t*)0x7fff001fefe4 = t723;
    *(uint8_t*)0x7fff001fefe3 = t724;
    *(uint8_t*)0x7fff001fefe2 = t725;
    *(uint8_t*)0x7fff001fefe1 = t726;
    *(uint64_t*)0x7fff001fefe0 = v10432;

    // 0x1429e6143: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10473;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v10564;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t727;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v10278;
    *(uint8_t*)0x7fff001ff02e = v10279;
    *(uint8_t*)0x7fff001ff02d = v10280;
    *(uint8_t*)0x7fff001ff02c = v10281;
    *(uint8_t*)0x7fff001ff02b = v10282;
    *(uint8_t*)0x7fff001ff02a = v10283;
    *(uint8_t*)0x7fff001ff029 = v10284;
    *(uint128_t*)0x7fff001ff028 = v10650;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t728;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v10801;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t729;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v10177;
    *(uint8_t*)0x7fff001fefbe = v10178;
    *(uint8_t*)0x7fff001fefbd = v10179;
    *(uint8_t*)0x7fff001fefbc = v10180;
    *(uint8_t*)0x7fff001fefbb = v10181;
    *(uint8_t*)0x7fff001fefba = v10182;
    *(uint8_t*)0x7fff001fefb9 = v10183;
    *(uint128_t*)0x7fff001fefb8 = v10862;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t730;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v10142;
    *(uint8_t*)0x7fff001fefae = v10143;
    *(uint8_t*)0x7fff001fefad = v10144;
    *(uint8_t*)0x7fff001fefac = v10145;
    *(uint8_t*)0x7fff001fefab = v10146;
    *(uint8_t*)0x7fff001fefaa = v10147;
    *(uint8_t*)0x7fff001fefa9 = v10148;
    *(uint128_t*)0x7fff001fefa8 = v10893;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t731;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2450;
    *(uint8_t*)0x7fff001fefa6 = v2451;
    *(uint8_t*)0x7fff001fefa5 = v2452;
    *(uint8_t*)0x7fff001fefa4 = v2453;
    *(uint8_t*)0x7fff001fefa3 = v2454;
    *(uint8_t*)0x7fff001fefa2 = v2455;
    *(uint8_t*)0x7fff001fefa1 = v2456;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v10924;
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
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;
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
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t732;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v2124;
    *(uint8_t*)0x7fff001feeee = v2125;
    *(uint8_t*)0x7fff001feeed = v2126;
    *(uint8_t*)0x7fff001feeec = v2127;
    *(uint8_t*)0x7fff001feeeb = v2128;
    *(uint8_t*)0x7fff001feeea = v2129;
    *(uint8_t*)0x7fff001feee9 = v2130;
    *(uint128_t*)0x7fff001feee8 = v11255;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t733;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v10012;
    *(uint8_t*)0x7fff001feec6 = v10013;
    *(uint8_t*)0x7fff001feec5 = v10014;
    *(uint8_t*)0x7fff001feec4 = v10015;
    *(uint8_t*)0x7fff001feec3 = v10016;
    *(uint8_t*)0x7fff001feec2 = v10017;
    *(uint8_t*)0x7fff001feec1 = v10018;
    *(uint8_t*)0x7fff001feebf = v10001;
    *(uint8_t*)0x7fff001feebe = v10002;
    *(uint8_t*)0x7fff001feebd = v10003;
    *(uint8_t*)0x7fff001feebc = v10004;
    *(uint8_t*)0x7fff001feebb = v10005;
    *(uint8_t*)0x7fff001feeba = v10006;
    *(uint8_t*)0x7fff001feeb9 = v10007;
    *(uint128_t*)0x7fff001feeb8 = v11346;

    // 0x141feb04b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t734;
    *(uint8_t*)0x7fff001feebe = t735;
    *(uint8_t*)0x7fff001feebd = t736;
    *(uint8_t*)0x7fff001feebc = t737;
    *(uint8_t*)0x7fff001feebb = t738;
    *(uint8_t*)0x7fff001feeba = t739;
    *(uint8_t*)0x7fff001feeb9 = t740;
    *(uint64_t*)0x7fff001feeb8 = v11401;

    // 0x141feb05c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = t741;
    *(uint8_t*)0x7fff001ff05e = t742;
    *(uint8_t*)0x7fff001ff05d = t743;
    *(uint8_t*)0x7fff001ff05c = t744;
    *(uint8_t*)0x7fff001ff05b = t745;
    *(uint8_t*)0x7fff001ff05a = t746;
    *(uint8_t*)0x7fff001ff059 = t747;
    *(uint64_t*)0x7fff001ff058 = v11422;

    // 0x1429e57b8: push rbp
    *(uint8_t*)0x7fff001feea7 = t748;
    *(uint8_t*)0x7fff001feea6 = t749;
    *(uint8_t*)0x7fff001feea5 = t750;
    *(uint8_t*)0x7fff001feea4 = t751;
    *(uint8_t*)0x7fff001feea3 = t752;
    *(uint8_t*)0x7fff001feea2 = t753;
    *(uint8_t*)0x7fff001feea1 = t754;
    *(uint64_t*)0x7fff001feea0 = v10560;

    // 0x1429e57cb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v11483;

    // 0x1429e580b: cmp r9d, 0x48
    *(bytes<0>*)<sym> = 0x16b5000;

    // 0x1429e5829: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1c5b212;

    // 0x1429e584c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fee60 = v11635;

    // 0x1429e585a: cmp rcx, rax
    *(bytes<0>*)<sym> = t755;

    // 0x1429e5861: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee9f = t756;
    *(uint8_t*)0x7fff001fee9f = t756;

    // 0x1429e5871: cmp rcx, rax
    *(bytes<0>*)<sym> = t757;

    // 0x1429e5877: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fee50 = t758;

    // 0x1429e5884: cmp rcx, rax
    *(bytes<0>*)<sym> = t759;

    // 0x1429e5887: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee3f = t760;
    *(uint8_t*)0x7fff001fee3e = t761;
    *(uint8_t*)0x7fff001fee3d = t762;
    *(uint8_t*)0x7fff001fee3c = t763;
    *(uint8_t*)0x7fff001fee3b = t764;
    *(uint8_t*)0x7fff001fee3a = t765;
    *(uint8_t*)0x7fff001fee39 = t766;
    *(uint64_t*)0x7fff001fee38 = v11496;

    // 0x1429e588e: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee9e = t767;
    *(uint8_t*)0x7fff001fee9e = t767;

    // 0x1429e58ab: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee5f = t768;
    *(uint8_t*)0x7fff001fee5e = t769;
    *(uint8_t*)0x7fff001fee5d = t770;
    *(uint8_t*)0x7fff001fee5c = t771;
    *(uint8_t*)0x7fff001fee5b = t772;
    *(uint8_t*)0x7fff001fee5a = t773;
    *(uint8_t*)0x7fff001fee59 = t774;
    *(uint64_t*)0x7fff001fee58 = v11733;

    // 0x1429e58af: mov eax, edx
    *(bytes<0>*)<sym> = t775;

    // 0x1429e58be: movzx r9d, al
    *(bytes<0>*)<sym> = t776;
    *(bytes<0>*)<sym> = t777;

    // 0x1429e58c6: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fee6f = t778;
    *(uint8_t*)0x7fff001fee6e = t779;
    *(uint8_t*)0x7fff001fee6d = t780;
    *(uint8_t*)0x7fff001fee6c = t781;
    *(uint8_t*)0x7fff001fee6b = t782;
    *(uint8_t*)0x7fff001fee6a = t783;
    *(uint8_t*)0x7fff001fee69 = t784;
    *(uint64_t*)0x7fff001fee68 = v11778;

    // 0x1429e58d1: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x50;

    // 0x1429e58e5: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e5908: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t785;
    *(uint8_t*)0x7fff001fee76 = t786;
    *(uint8_t*)0x7fff001fee75 = t787;
    *(uint8_t*)0x7fff001fee74 = t788;
    *(uint8_t*)0x7fff001fee73 = t789;
    *(uint8_t*)0x7fff001fee72 = t790;
    *(uint8_t*)0x7fff001fee71 = t791;
    *(uint64_t*)0x7fff001fee70 = v11896;

    // 0x1429e590c: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001fee4f = t792;
    *(uint8_t*)0x7fff001fee4e = t793;
    *(uint8_t*)0x7fff001fee4d = t794;
    *(uint8_t*)0x7fff001fee4c = t795;
    *(uint8_t*)0x7fff001fee4b = t796;
    *(uint8_t*)0x7fff001fee4a = t797;
    *(uint8_t*)0x7fff001fee49 = t798;
    *(uint64_t*)0x7fff001fee48 = v11378;

    // 0x1429e5917: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x58;

    // 0x1429e592b: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e594e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee7f = t799;
    *(uint8_t*)0x7fff001fee7e = t800;
    *(uint8_t*)0x7fff001fee7d = t801;
    *(uint8_t*)0x7fff001fee7c = t802;
    *(uint8_t*)0x7fff001fee7b = t803;
    *(uint8_t*)0x7fff001fee7a = t804;
    *(uint8_t*)0x7fff001fee79 = t805;
    *(uint64_t*)0x7fff001fee78 = v12025;

    // 0x1429e5959: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x60;

    // 0x1429e596d: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e5991: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee87 = t806;
    *(uint8_t*)0x7fff001fee86 = t807;
    *(uint8_t*)0x7fff001fee85 = t808;
    *(uint8_t*)0x7fff001fee84 = t809;
    *(uint8_t*)0x7fff001fee83 = t810;
    *(uint8_t*)0x7fff001fee82 = t811;
    *(uint8_t*)0x7fff001fee81 = t812;
    *(uint64_t*)0x7fff001fee80 = v12143;

    // 0x1429e5998: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001feddf = 0x79;
    *(uint8_t*)0x7fff001fedde = 0x6b;
    *(uint8_t*)0x7fff001feddd = 0x8b;
    *(uint8_t*)0x7fff001feddc = 0x64;
    *(uint8_t*)0x7fff001feddb = 0x25;
    *(uint8_t*)0x7fff001fedda = 0x6b;
    *(uint8_t*)0x7fff001fedd9 = 0x50;
    *(uint64_t*)0x7fff001fedd8 = v11526;

    // 0x1429e59a6: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x68;

    // 0x1429e59ba: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e59de: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee8f = t813;
    *(uint8_t*)0x7fff001fee8e = t814;
    *(uint8_t*)0x7fff001fee8d = t815;
    *(uint8_t*)0x7fff001fee8c = t816;
    *(uint8_t*)0x7fff001fee8b = t817;
    *(uint8_t*)0x7fff001fee8a = t818;
    *(uint8_t*)0x7fff001fee89 = t819;
    *(uint64_t*)0x7fff001fee88 = v12280;

    // 0x1429e59e7: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x70;

    // 0x1429e59f8: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e5a51: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee97 = t820;
    *(uint8_t*)0x7fff001fee96 = t821;
    *(uint8_t*)0x7fff001fee95 = t822;
    *(uint8_t*)0x7fff001fee94 = t823;
    *(uint8_t*)0x7fff001fee93 = t824;
    *(uint8_t*)0x7fff001fee92 = t825;
    *(uint8_t*)0x7fff001fee91 = t826;
    *(uint64_t*)0x7fff001fee90 = v12436;

    // 0x1429e5b43: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fee37 = t827;
    *(uint8_t*)0x7fff001fee36 = t828;
    *(uint8_t*)0x7fff001fee35 = t829;
    *(uint8_t*)0x7fff001fee34 = t830;
    *(uint8_t*)0x7fff001fee33 = t831;
    *(uint8_t*)0x7fff001fee32 = t832;
    *(uint8_t*)0x7fff001fee31 = t833;
    *(uint64_t*)0x7fff001fee30 = v12720;

    // 0x1429e5b4b: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fee27 = t834;
    *(uint8_t*)0x7fff001fee26 = t835;
    *(uint8_t*)0x7fff001fee25 = t836;
    *(uint8_t*)0x7fff001fee24 = t837;
    *(uint8_t*)0x7fff001fee23 = t838;
    *(uint8_t*)0x7fff001fee22 = t839;
    *(uint8_t*)0x7fff001fee21 = t840;
    *(uint64_t*)0x7fff001fee20 = v12733;

    // 0x1429e5b53: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12746;

    // 0x1429e5b61: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12759;

    // 0x1429e5b6f: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v12772;

    // 0x1429e5b7d: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12785;

    // 0x1429e5b8b: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fee47 = t841;
    *(uint8_t*)0x7fff001fee46 = t842;
    *(uint8_t*)0x7fff001fee45 = t843;
    *(uint8_t*)0x7fff001fee44 = t844;
    *(uint8_t*)0x7fff001fee43 = t845;
    *(uint8_t*)0x7fff001fee42 = t846;
    *(uint8_t*)0x7fff001fee41 = t847;
    *(uint64_t*)0x7fff001fee40 = v12798;

    // 0x1429e5b96: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12811;

    // 0x1429e5ba4: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12824;

    // 0x1429e5bb2: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fedef = t848;
    *(uint8_t*)0x7fff001fedee = t849;
    *(uint8_t*)0x7fff001feded = t850;
    *(uint8_t*)0x7fff001fedec = t851;
    *(uint8_t*)0x7fff001fedeb = t852;
    *(uint8_t*)0x7fff001fedea = t853;
    *(uint8_t*)0x7fff001fede9 = t854;
    *(uint64_t*)0x7fff001fede8 = v12837;

    // 0x1429e5bc0: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12850;

    // 0x1429e5bd3: mov qword ptr [rdi + rbx], rcx
    *(uint8_t*)0x7fff001fee2f = t855;
    *(uint8_t*)0x7fff001fee2e = t856;
    *(uint8_t*)0x7fff001fee2d = t857;
    *(uint8_t*)0x7fff001fee2c = t858;
    *(uint8_t*)0x7fff001fee2b = t859;
    *(uint8_t*)0x7fff001fee2a = t860;
    *(uint8_t*)0x7fff001fee29 = t861;
    *(uint64_t*)0x7fff001fee28 = v12863;

    // 0x1429e5beb: cmp r9, rax
    *(bytes<0>*)<sym> = t862;

    // 0x1429e5bf6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee67 = t863;
    *(uint8_t*)0x7fff001fee66 = t864;
    *(uint8_t*)0x7fff001fee65 = t865;
    *(uint8_t*)0x7fff001fee64 = t866;
    *(uint8_t*)0x7fff001fee63 = t867;
    *(uint8_t*)0x7fff001fee62 = t868;
    *(uint8_t*)0x7fff001fee61 = t869;
    *(uint64_t*)0x7fff001fee60 = v12910;

    // 0x1429e5c02: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee5f = t870;
    *(uint8_t*)0x7fff001fee5e = t871;
    *(uint8_t*)0x7fff001fee5d = t872;
    *(uint8_t*)0x7fff001fee5c = t873;
    *(uint8_t*)0x7fff001fee5b = t874;
    *(uint8_t*)0x7fff001fee5a = t875;
    *(uint8_t*)0x7fff001fee59 = t876;
    *(uint64_t*)0x7fff001fee58 = v12925;

    // 0x1429e5c0e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee6f = t877;
    *(uint8_t*)0x7fff001fee6e = t878;
    *(uint8_t*)0x7fff001fee6d = t879;
    *(uint8_t*)0x7fff001fee6c = t880;
    *(uint8_t*)0x7fff001fee6b = t881;
    *(uint8_t*)0x7fff001fee6a = t882;
    *(uint8_t*)0x7fff001fee69 = t883;
    *(uint64_t*)0x7fff001fee68 = v12940;

    // 0x1429e5c1a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t884;
    *(uint8_t*)0x7fff001fee76 = t885;
    *(uint8_t*)0x7fff001fee75 = t886;
    *(uint8_t*)0x7fff001fee74 = t887;
    *(uint8_t*)0x7fff001fee73 = t888;
    *(uint8_t*)0x7fff001fee72 = t889;
    *(uint8_t*)0x7fff001fee71 = t890;
    *(uint64_t*)0x7fff001fee70 = v12955;

    // 0x1429e5c2e: and eax, r15d
    *(bytes<0>*)<sym> = t891;

    // 0x1429e5ce3: mov r13d, ebx
    *(bytes<0>*)<sym> = t892;

    // 0x1429e5ce6: mov esi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t758;

    // 0x1429e5ce9: and r13d, esi
    *(bytes<0>*)<sym> = t893;

    // 0x1429e5cfc: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee7f = t894;
    *(uint8_t*)0x7fff001fee7e = t895;
    *(uint8_t*)0x7fff001fee7d = t896;
    *(uint8_t*)0x7fff001fee7c = t897;
    *(uint8_t*)0x7fff001fee7b = t898;
    *(uint8_t*)0x7fff001fee7a = t899;
    *(uint8_t*)0x7fff001fee79 = t900;
    *(uint64_t*)0x7fff001fee78 = v12988;

    // 0x1429e5d0e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee8f = t901;
    *(uint8_t*)0x7fff001fee8e = t902;
    *(uint8_t*)0x7fff001fee8d = t903;
    *(uint8_t*)0x7fff001fee8c = t904;
    *(uint8_t*)0x7fff001fee8b = t905;
    *(uint8_t*)0x7fff001fee8a = t906;
    *(uint8_t*)0x7fff001fee89 = t907;
    *(uint64_t*)0x7fff001fee88 = v13228;

    // 0x1429e5d22: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee87 = t908;
    *(uint8_t*)0x7fff001fee86 = t909;
    *(uint8_t*)0x7fff001fee85 = t910;
    *(uint8_t*)0x7fff001fee84 = t911;
    *(uint8_t*)0x7fff001fee83 = t912;
    *(uint8_t*)0x7fff001fee82 = t913;
    *(uint8_t*)0x7fff001fee81 = t914;
    *(uint64_t*)0x7fff001fee80 = v13103;

    // 0x1429e5d5a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee97 = t915;
    *(uint8_t*)0x7fff001fee96 = t916;
    *(uint8_t*)0x7fff001fee95 = t917;
    *(uint8_t*)0x7fff001fee94 = t918;
    *(uint8_t*)0x7fff001fee93 = t919;
    *(uint8_t*)0x7fff001fee92 = t920;
    *(uint8_t*)0x7fff001fee91 = t921;
    *(uint64_t*)0x7fff001fee90 = v13333;

    // 0x1429e5d89: movzx ecx, sil
    *(bytes<0>*)<sym> = t922;
    *(bytes<0>*)<sym> = t923;

    // 0x1429e5d8d: and r8d, ecx
    *(bytes<0>*)<sym> = t924;

    // 0x1429e5d90: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fee57 = t925;
    *(uint8_t*)0x7fff001fee56 = t926;
    *(uint8_t*)0x7fff001fee55 = t927;
    *(uint8_t*)0x7fff001fee54 = t928;
    *(uint8_t*)0x7fff001fee53 = t929;
    *(uint8_t*)0x7fff001fee52 = t930;
    *(uint8_t*)0x7fff001fee51 = t931;
    *(uint64_t*)0x7fff001fee50 = v13400;

    // 0x1429e5e74: mov edi, r8d
    *(bytes<0>*)<sym> = t932;

    // 0x1429e5e7a: movzx r14d, dil
    *(bytes<0>*)<sym> = t933;
    *(bytes<0>*)<sym> = t934;

    // 0x1429e5ec6: cmp r12, rax
    *(bytes<0>*)<sym> = t935;

    // 0x1429e5eef: movzx ecx, bl
    *(bytes<0>*)<sym> = t936;
    *(bytes<0>*)<sym> = t937;

    // 0x1429e5ef2: and edi, ecx
    *(bytes<0>*)<sym> = t938;

    // 0x1429e5f39: mov eax, r8d
    *(bytes<0>*)<sym> = t939;

    // 0x1429e5f55: movzx eax, dl
    *(bytes<0>*)<sym> = t940;
    *(bytes<0>*)<sym> = t941;

    // 0x1429e5f7f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t942;
    *(uint8_t*)0x7fff001feebe = t943;
    *(uint8_t*)0x7fff001feebd = t944;
    *(uint8_t*)0x7fff001feebc = t945;
    *(uint8_t*)0x7fff001feebb = t946;
    *(uint8_t*)0x7fff001feeba = t947;
    *(uint8_t*)0x7fff001feeb9 = t948;
    *(uint64_t*)0x7fff001feeb8 = v13926;

    // 0x1429e5f83: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001feec7 = t949;
    *(uint8_t*)0x7fff001feec6 = t950;
    *(uint8_t*)0x7fff001feec5 = t951;
    *(uint8_t*)0x7fff001feec4 = t952;
    *(uint8_t*)0x7fff001feec3 = t953;
    *(uint8_t*)0x7fff001feec2 = t954;
    *(uint8_t*)0x7fff001feec1 = t955;
    *(uint64_t*)0x7fff001feec0 = v14009;

    // 0x1429e5f9d: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fef0f = t956;
    *(uint8_t*)0x7fff001fef0e = t957;
    *(uint8_t*)0x7fff001fef0d = t958;
    *(uint8_t*)0x7fff001fef0c = t959;
    *(uint8_t*)0x7fff001fef0b = t960;
    *(uint8_t*)0x7fff001fef0a = t961;
    *(uint8_t*)0x7fff001fef09 = t962;
    *(uint64_t*)0x7fff001fef08 = v14053;

    // 0x1429e5fb7: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001fef47 = t963;
    *(uint8_t*)0x7fff001fef46 = t964;
    *(uint8_t*)0x7fff001fef45 = t965;
    *(uint8_t*)0x7fff001fef44 = t966;
    *(uint8_t*)0x7fff001fef43 = t967;
    *(uint8_t*)0x7fff001fef42 = t968;
    *(uint8_t*)0x7fff001fef41 = t969;
    *(uint64_t*)0x7fff001fef40 = v14088;

    // 0x1429e5fdc: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001fef67 = t970;
    *(uint8_t*)0x7fff001fef66 = t971;
    *(uint8_t*)0x7fff001fef65 = t972;
    *(uint8_t*)0x7fff001fef64 = t973;
    *(uint8_t*)0x7fff001fef63 = t974;
    *(uint8_t*)0x7fff001fef62 = t975;
    *(uint8_t*)0x7fff001fef61 = t976;
    *(uint64_t*)0x7fff001fef60 = v14117;

    // 0x1429e6007: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v14152;

    // 0x1429e6024: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fefbf = t977;
    *(uint8_t*)0x7fff001fefbe = t978;
    *(uint8_t*)0x7fff001fefbd = t979;
    *(uint8_t*)0x7fff001fefbc = t980;
    *(uint8_t*)0x7fff001fefbb = t981;
    *(uint8_t*)0x7fff001fefba = t982;
    *(uint8_t*)0x7fff001fefb9 = t983;
    *(uint64_t*)0x7fff001fefb8 = v14183;

    // 0x1429e6041: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001ff00f = t984;
    *(uint8_t*)0x7fff001ff00e = t985;
    *(uint8_t*)0x7fff001ff00d = t986;
    *(uint8_t*)0x7fff001ff00c = t987;
    *(uint8_t*)0x7fff001ff00b = t988;
    *(uint8_t*)0x7fff001ff00a = t989;
    *(uint8_t*)0x7fff001ff009 = t990;
    *(uint64_t*)0x7fff001ff008 = v14218;

    // 0x1429e605e: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001ff017 = t991;
    *(uint8_t*)0x7fff001ff016 = t992;
    *(uint8_t*)0x7fff001ff015 = t993;
    *(uint8_t*)0x7fff001ff014 = t994;
    *(uint8_t*)0x7fff001ff013 = t995;
    *(uint8_t*)0x7fff001ff012 = t996;
    *(uint8_t*)0x7fff001ff011 = t997;
    *(uint64_t*)0x7fff001ff010 = v14253;

    // 0x1429e6089: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001ff02f = t998;
    *(uint8_t*)0x7fff001ff02e = t999;
    *(uint8_t*)0x7fff001ff02d = t1000;
    *(uint8_t*)0x7fff001ff02c = t1001;
    *(uint8_t*)0x7fff001ff02b = t1002;
    *(uint8_t*)0x7fff001ff02a = t1003;
    *(uint8_t*)0x7fff001ff029 = t1004;
    *(uint64_t*)0x7fff001ff028 = v14288;

    // 0x1429e60cd: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff057 = t1005;
    *(uint8_t*)0x7fff001ff056 = t1006;
    *(uint8_t*)0x7fff001ff055 = t1007;
    *(uint8_t*)0x7fff001ff054 = t1008;
    *(uint8_t*)0x7fff001ff053 = t1009;
    *(uint8_t*)0x7fff001ff052 = t1010;
    *(uint8_t*)0x7fff001ff051 = t1011;
    *(uint64_t*)0x7fff001ff050 = v14355;

    // 0x1429e6121: mov qword ptr [r12 + 0x1a0], r9
    *(uint8_t*)0x7fff001ff05f = t1012;
    *(uint8_t*)0x7fff001ff05e = t1013;
    *(uint8_t*)0x7fff001ff05d = t1014;
    *(uint8_t*)0x7fff001ff05c = t1015;
    *(uint8_t*)0x7fff001ff05b = t1016;
    *(uint8_t*)0x7fff001ff05a = t1017;
    *(uint8_t*)0x7fff001ff059 = t1018;
    *(uint64_t*)0x7fff001ff058 = v14447;

    // 0x1429e6143: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff067 = t1019;
    *(uint8_t*)0x7fff001ff066 = t1020;
    *(uint8_t*)0x7fff001ff065 = t1021;
    *(uint8_t*)0x7fff001ff064 = t1022;
    *(uint8_t*)0x7fff001ff063 = t1023;
    *(uint8_t*)0x7fff001ff062 = t1024;
    *(uint8_t*)0x7fff001ff061 = t1025;
    *(uint64_t*)0x7fff001ff060 = v14488;

    // 0x1403ef831: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x3e;
    *(uint8_t*)0x7fff001feeb1 = 0xf8;
    *(uint64_t*)0x7fff001feeb0 = 0x1403ef836;
```
