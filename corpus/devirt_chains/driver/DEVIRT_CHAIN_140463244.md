# Devirtualized pseudocode — chain driver_140463244

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140463244` |
| seed | `0x1a4129489140458b` |
| insns_emulated | `4000` |
| expected_insns | `2248` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd252fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2082 |
| raw mem_writes | 5631 |
| stmts after lifting | 4487 |
| constant-only writes before fold | 2654 |
| constant-only writes after fold  | 2654 |
| byte-stores coalesced | 240 |
| stmts killed by DCE | 1945 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd252fe
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = zext<?>(v3119)
    t3 = concat(extract<63:8>(v3120), 0x1)
    t4 = (v3655 + v3647)
    t5 = (v3647 + v2059)
    t6 = (v6428 * v6430)
    t7 = (v6430 - v6421)
    t8 = (v6436 + v6444)
    t9 = (v6432 + v6472)
   t10 = (v6537 - v6421)
   t11 = (v6472 + v6436)
   t12 = (v6545 - v6490)
   t13 = (v6553 - v6490)
   t14 = (v6561 - v6585)
   t15 = (v6569 - v6585)
   t16 = (v6637 + v6656)
   t17 = (v6727 - v6718)
   t18 = (v6782 + v6798)
   t19 = (v6978 - v6970)
   t20 = (v6988 + v6980)
   t21 = (v7051 - v7047)
   t22 = (v7280 - v7287)
   t23 = (v7297 + v7289)
   t24 = (v7313 * v7287)
   t25 = (v7315 - v7309)
   t26 = (v7287 + v7331)
   t27 = -(v7331)
   t28 = (v7355 + v7339)
   t29 = (v7429 * v7431)
   t30 = (v7410 + v7431)
   t31 = (v7431 - v4512)
   t32 = (v7772 - v7765)
   t33 = (v7782 + v7774)
   t34 = (v7794 + v7804)
   t35 = (v7433 + v7410)
   t36 = (v7865 - v7861)
   t37 = (v7861 + v7390)
   t38 = (v7889 + v7881)
   t39 = (v7891 + v7899)
   t40 = (v7957 - v6718)
   t41 = (v7967 + v6798)
   t42 = (v7039 - v7990)
   t43 = (v7992 - v8000)
   t44 = (v8010 + v8000)
   t45 = (v7990 + v8014)
   t46 = -(v8014)
   t47 = (v8047 + v8022)
   t48 = (v8635 - v8582)
   t49 = (v8726 * v8724)
   t50 = (v8743 + v8728)
   t51 = (v8728 + v7938)
   t52 = (v8947 + v8637)
   t53 = (v8957 + v8582)
   t54 = (v9003 + v8637)
   t55 = (v9013 + v8582)
   t56 = (v8637 + v9072)
   t57 = (v9082 + v9029)
   t58 = (v9130 - v8835)
   t59 = (v8947 + v9132)
   t60 = (v8957 + v8835)
   t61 = (v9003 + v9132)
   t62 = (v9013 + v8835)
   t63 = (v9072 + v9132)
   t64 = (v9082 + v8835)
   t65 = (v9291 - v9284)
   t66 = (v9301 + v9293)
   t67 = (v9284 + v8835)
   t68 = (v9315 + v9311)
   t69 = (v9361 - v9354)
   t70 = (v9371 + v9363)
   t71 = (v9354 + v8835)
   t72 = (v9385 + v9381)
   t73 = (v9410 - v9403)
   t74 = (v9420 + v9412)
   t75 = (v9403 + v8835)
   t76 = (v9434 + v9430)
   t77 = (v9132 - v9452)
   t78 = (v9467 + v9459)
   t79 = (v9452 + v8835)
   t80 = (v9481 + v9477)
   t81 = (v9709 & v9696)
   t82 = (v9720 & v9696)
   t83 = (v8835 >> 0x25)
   t84 = zext<?>(v9770)
   t85 = (v9771 << 0x25)
   t86 = (v9722 - v9668)
   t87 = (v9807 + v9800)
   t88 = (v9817 - v9740)
   t89 = (v11269 ^ v11265)
   t90 = (v11271 * v11265)
   t91 = (v11282 >> 0x3c)
   t92 = (v11291 >> 0x20)
   t93 = (v11293 >> (zext<64>(extract<7:0>(v11284)) & 0x3f))
   t94 = (v11300 ^ v11278)
   t95 = (v11316 ^ v11314)
   t96 = (v11318 * v11314)
   t97 = (v11329 >> 0x3c)
   t98 = (v11338 >> 0x20)
   t99 = (v11340 >> (zext<64>(extract<7:0>(v11331)) & 0x3f))
  t100 = (v11307 * v11265)
  t101 = (v11347 ^ v11325)
  t102 = (v11358 * v11314)
  t103 = (v11365 ^ v11354)
  t104 = concat(0x0, ((v11465 == 0) ? 0x1 : 0x0))
  t105 = concat(0x0, ((v11465 == 1) ? 0x1 : 0x0))
  t106 = (v11497 ^ v11495)
  t107 = (v11499 * v11495)
  t108 = (v11510 >> 0x3c)
  t109 = (v11519 >> 0x20)
  t110 = (v11521 >> (zext<64>(extract<7:0>(v11512)) & 0x3f))
  t111 = (v11528 ^ v11506)
  t112 = (v11535 * v11495)
  t113 = (v11542 ^ v11354)
  t114 = concat(0x0, ((v11568 == 0) ? 0x1 : 0x0))
  t115 = concat(0x0, ((v11568 == 1) ? 0x1 : 0x0))
  t116 = (v11591 ^ v11589)
  t117 = (v11595 * v11589)
  t118 = (v11606 >> 0x3c)
  t119 = (v11615 >> 0x20)
  t120 = (v11617 >> (zext<64>(extract<7:0>(v11608)) & 0x3f))
  t121 = (v11624 ^ v11602)
  t122 = (v11631 * v11589)
  t123 = zext<?>(v11642)
  t124 = concat(extract<63:8>(v11643), (((v11465 == 1) ? 0x1 : 0x0) & ((v11568 == 1) ? 0x1 : 0x0)))
  t125 = concat(extract<63:8>(v11643), ((((v11465 == 1) ? 0x1 : 0x0) & ((v11568 == 1) ? 0x1 : 0x0)) & 0x1))
  t126 = (v11638 ^ v11354)
  t127 = concat(0x0, ((v11688 == 0) ? 0x1 : 0x0))
  t128 = concat(0x0, ((v11688 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v11705)
  t130 = (v11717 ^ v11715)
  t131 = (v11719 * v11715)
  t132 = (v11730 >> 0x3c)
  t133 = (v11739 >> 0x20)
  t134 = (v11741 >> (zext<64>(extract<7:0>(v11732)) & 0x3f))
  t135 = (v11748 ^ v11726)
  t136 = (v11755 * v11715)
  t137 = (v11762 ^ v11354)
  t138 = (v11794 + v11766)
  t139 = (v11796 + v11786)
  t140 = (v11818 ^ v11814)
  t141 = (v11820 * v11814)
  t142 = (v11831 >> 0x3c)
  t143 = (v11840 >> 0x20)
  t144 = (v11842 >> (zext<64>(extract<7:0>(v11833)) & 0x3f))
  t145 = (v11849 ^ v11827)
  t146 = (v11865 ^ v11863)
  t147 = (v11867 * v11863)
  t148 = (v11878 >> 0x3c)
  t149 = (v11887 >> 0x20)
  t150 = (v11889 >> (zext<64>(extract<7:0>(v11880)) & 0x3f))
  t151 = (v11856 * v11814)
  t152 = (v11896 ^ v11874)
  t153 = (v11907 * v11863)
  t154 = (v11914 ^ v11903)
  t155 = (v11927 ^ v11925)
  t156 = (v11929 * v11925)
  t157 = (v11940 >> 0x3c)
  t158 = (v11949 >> 0x20)
  t159 = (v11951 >> (zext<64>(extract<7:0>(v11942)) & 0x3f))
  t160 = (v11965 ^ v11918)
  t161 = (v11958 ^ v11936)
  t162 = (v11974 * v11925)
  t163 = (v11981 ^ v11903)
  t164 = (v11992 ^ v11985)
  t165 = zext<?>(v12004)
  t166 = zext<?>(v12007)
  t167 = (v12026 * v12008)
  t168 = (v11432 + v12028)
  t169 = (v12082 - v12069)
  t170 = (v12001 | v11967)
  t171 = concat(0x0, ((v12114 == 1) ? 0x1 : 0x0))
  t172 = (v12131 ^ v12129)
  t173 = (v12135 * v12129)
  t174 = (v12146 >> 0x3c)
  t175 = (v12155 >> 0x20)
  t176 = (v12157 >> (zext<64>(extract<7:0>(v12148)) & 0x3f))
  t177 = (v12164 ^ v12142)
  t178 = (v12171 * v12129)
  t179 = (v12178 ^ v11903)
  t180 = (v12196 ^ v12189)
  t181 = concat(0x0, ((v12210 == 1) ? 0x1 : 0x0))
  t182 = (v12229 ^ v12227)
  t183 = (v12231 * v12227)
  t184 = (v12242 >> 0x3c)
  t185 = (v12251 >> 0x20)
  t186 = (v12253 >> (zext<64>(extract<7:0>(v12244)) & 0x3f))
  t187 = (v12260 ^ v12238)
  t188 = (v12287 * v12227)
  t189 = (v12294 ^ v11903)
  t190 = (v12324 - v12054)
  t191 = (v12342 + v12334)
  t192 = (v12372 - v12364)
  t193 = (v12386 ^ v12382)
  t194 = (v12388 * v12382)
  t195 = (v12399 >> 0x3c)
  t196 = (v12408 >> 0x20)
  t197 = (v12410 >> (zext<64>(extract<7:0>(v12401)) & 0x3f))
  t198 = (v12426 ^ v12424)
  t199 = (v12430 * v12424)
  t200 = (v12441 >> 0x3c)
  t201 = (v12450 >> 0x20)
  t202 = (v12452 >> (zext<64>(extract<7:0>(v12443)) & 0x3f))
  t203 = (v12417 ^ v12395)
  t204 = (v12466 * v12382)
  t205 = (v12459 ^ v12437)
  t206 = (v12477 * v12424)
  t207 = (v12473 ^ v12484)
  t208 = (v12495 ^ v12488)
  t209 = (v12506 ^ v12504)
  t210 = (v12508 * v12504)
  t211 = (v12519 >> 0x3c)
  t212 = (v12528 >> 0x20)
  t213 = (v12530 >> (zext<64>(extract<7:0>(v12521)) & 0x3f))
  t214 = (v12537 ^ v12515)
  t215 = (v12544 * v12504)
  t216 = (v12551 ^ v12484)
  t217 = (v12562 ^ v12555)
  t218 = (v12564 | v12497)
  t219 = concat(extract<63:8>(v12614), ((v12619 == 1) ? 0x1 : 0x0))
  t220 = (v12625 ^ v12623)
  t221 = (v12627 * v12623)
  t222 = (v12638 >> 0x3c)
  t223 = (v12647 >> 0x20)
  t224 = (v12649 >> (zext<64>(extract<7:0>(v12640)) & 0x3f))
  t225 = (v12656 ^ v12634)
  t226 = (v12663 * v12623)
  t227 = concat(extract<63:8>(v12614), 0x0)
  t228 = (v12670 ^ v12484)
  t229 = concat(0x0, ((v12696 == 1) ? 0x1 : 0x0))
  t230 = (v12721 ^ v12719)
  t231 = (v12723 * v12719)
  t232 = (v12734 >> 0x3c)
  t233 = (v12743 >> 0x20)
  t234 = (v12745 >> (zext<64>(extract<7:0>(v12736)) & 0x3f))
  t235 = (v12752 ^ v12730)
  t236 = (v12759 * v12719)
  t237 = (v12766 ^ v12484)
  t238 = (v12787 - v12054)
  t239 = (v12821 + v12813)
  t240 = (v12852 + v12028)
  t241 = (v12892 + v12884)
  t242 = (v12938 * v12940)
  t243 = (v12948 * v12946)
  t244 = (v12954 * v12940)
  t245 = (v12942 + v12999)
  t246 = (v12961 - v12999)
  t247 = (v12950 - v12999)
  t248 = (v13027 + v13019)
  t249 = (v13011 * v12008)
  t250 = (v13003 + v13047)
  t251 = (v13059 - v13047)
  t252 = (v13069 - v13047)
  t253 = zext<?>(v13159)
  t254 = concat(extract<63:8>(v13160), (((v11688 == 0) ? 0x1 : 0x0) | ((v11568 == 0) ? 0x1 : 0x0)))
  t255 = (v13173 | v13162)
  t256 = (v13180 | v13194)
  t257 = (v13219 * v13212)
  t258 = (v13225 + v13221)
  t259 = (v13227 * v8835)
  t260 = zext<?>(v13273)
  t261 = concat(extract<63:8>(v13274), ((v11465 == 0) ? 0x1 : 0x0))
  t262 = concat(extract<63:8>(v13274), (((v11465 == 0) ? 0x1 : 0x0) | (((v11688 == 0) ? 0x1 : 0x0) | ((v11568 == 0) ? 0x1 : 0x0))))
  t263 = concat(extract<63:8>(v13274), ((((v11465 == 0) ? 0x1 : 0x0) | (((v11688 == 0) ? 0x1 : 0x0) | ((v11568 == 0) ? 0x1 : 0x0))) & 0x3e))
  t264 = (v13310 * v8569)
  t265 = zext<?>(v13348)
  t266 = (v13369 * v13362)
  t267 = (v13371 + v13312)
  t268 = (v13394 * v13396)
  t269 = (v13396 * v13402)
  t270 = (v13410 & v13408)
  t271 = (v13263 & v13408)
  t272 = (v13252 >> 0x26)
  t273 = zext<?>(v13442)
  t274 = zext<?>(v13458)
  t275 = zext<?>(v13482)
  t276 = (v13483 << 0x26)
  t277 = (v13505 * v13498)
  t278 = (v13498 + v13404)
  t279 = (v13507 + v13404)
  t280 = (v13521 * v8852)
  t281 = (v13398 + v13534)
  t282 = (v13513 - v13534)
  t283 = (v13528 - v13534)
  t284 = (v13546 * v13562)
  t285 = (v13538 + v13564)
  t286 = (v13554 - v13564)
  t287 = (v13308 * v13714)
  t288 = (v13718 + v13712)
  t289 = (v13730 * v13712)
  t290 = (v13738 * v13714)
  t291 = (v13732 + v13745)
  t292 = (v13749 * v13562)
  t293 = (v13722 + v13757)
  t294 = (v13745 - v13757)
  t295 = (v13362 * v8764)
  t296 = (v13800 + v13312)
  t297 = zext<?>(v13907)
  t298 = concat(extract<63:8>(v13908), (((v11688 == 1) ? 0x1 : 0x0) & ((v11568 == 1) ? 0x1 : 0x0)))
  t299 = concat(extract<63:8>(v13908), ((((v11688 == 1) ? 0x1 : 0x0) & ((v11568 == 1) ? 0x1 : 0x0)) & 0x1))
  t300 = zext<?>(v13925)
  t301 = zext<?>(v13930)
  t302 = zext<?>(v13938)
  t303 = (v13844 * v13957)
  t304 = (v13957 * v13836)
  t305 = extract<127:64>((zext<?>(v13957) * 0xe03ede9cea47439e))
  t306 = (v13969 + v13964)
  t307 = (v13968 + v8680)
  t308 = (v13973 + zext<?>(v13983))
  t309 = concat(extract<63:8>(v13926), 0x1)
  t310 = (v14035 | v12109)
  t311 = concat(extract<63:8>(v13981), ((v14042 == 0) ? 0x1 : 0x0))
  t312 = concat(extract<63:8>(v13981), (((v14042 == 0) ? 0x1 : 0x0) | 0x1))
  t313 = concat(extract<63:8>(v14175), (v13347 & 0x3f))
  t314 = zext<?>(v14185)
  t315 = zext<?>(v14189)
  t316 = zext<?>(v14192)
  t317 = (v14200 * v14016)
  t318 = (v14244 * v14252)
  t319 = (v14258 - v14254)
  t320 = (v14268 + v14260)
  t321 = (v12779 - v14254)
  t322 = (v14298 + v14290)
  t323 = (v14254 + v12833)
  t324 = (v14324 + v14316)
  t325 = (v14359 + v11766)
  t326 = (v14410 * v14252)
  t327 = (v14404 - v14418)
  t328 = (v14430 + v14422)
  t329 = (v14452 + v14444)
  t330 = (v14474 + v14466)
  t331 = (v14498 + v14496)
  t332 = (v14512 + v14418)
  t333 = (v14560 + v14552)
  t334 = (v14562 + v12919)
  t335 = zext<?>(v14660)
  t336 = (v14747 * v14745)
  t337 = (v14753 >> 0x20)
  t338 = (v14762 >> 0x3c)
  t339 = (v14755 >> (zext<64>(extract<7:0>(v14764)) & 0x3f))
  t340 = (v14771 ^ v14749)
  t341 = (v14780 * v14745)
  t342 = (v14787 ^ v14741)
  t343 = (v14743 << 0x30)
  t344 = (v14798 | v14636)
  t345 = (v14812 * v14791)
  t346 = -(v14814)
  t347 = (v14830 * v14791)
  t348 = (v14836 ^ v14741)
  t349 = (v14838 ^ v14832)
  t350 = (v14852 * v14791)
  t351 = (v14858 - v14854)
  t352 = extract<63:56>(v2048)
  t353 = extract<55:48>(v2048)
  t354 = extract<47:40>(v2048)
  t355 = extract<39:32>(v2048)
  t356 = extract<31:24>(v2048)
  t357 = extract<23:16>(v2048)
  t358 = extract<15:8>(v2048)
  t359 = extract<63:56>(v2050)
  t360 = extract<55:48>(v2050)
  t361 = extract<47:40>(v2050)
  t362 = extract<39:32>(v2050)
  t363 = extract<31:24>(v2050)
  t364 = extract<23:16>(v2050)
  t365 = extract<15:8>(v2050)
  t366 = extract<63:56>(v2054)
  t367 = extract<55:48>(v2054)
  t368 = extract<47:40>(v2054)
  t369 = extract<39:32>(v2054)
  t370 = extract<31:24>(v2054)
  t371 = extract<23:16>(v2054)
  t372 = extract<15:8>(v2054)
  t373 = extract<63:56>(v2058)
  t374 = extract<55:48>(v2058)
  t375 = extract<47:40>(v2058)
  t376 = extract<39:32>(v2058)
  t377 = extract<31:24>(v2058)
  t378 = extract<23:16>(v2058)
  t379 = extract<15:8>(v2058)
  t380 = extract<63:56>(v2056)
  t381 = extract<55:48>(v2056)
  t382 = extract<47:40>(v2056)
  t383 = extract<39:32>(v2056)
  t384 = extract<31:24>(v2056)
  t385 = extract<23:16>(v2056)
  t386 = extract<15:8>(v2056)
  t387 = extract<63:56>(v2051)
  t388 = extract<55:48>(v2051)
  t389 = extract<47:40>(v2051)
  t390 = extract<39:32>(v2051)
  t391 = extract<31:24>(v2051)
  t392 = extract<23:16>(v2051)
  t393 = extract<15:8>(v2051)
  t394 = extract<63:56>(v2053)
  t395 = extract<55:48>(v2053)
  t396 = extract<47:40>(v2053)
  t397 = extract<39:32>(v2053)
  t398 = extract<31:24>(v2053)
  t399 = extract<23:16>(v2053)
  t400 = extract<15:8>(v2053)
  t401 = extract<63:56>(v2055)
  t402 = extract<55:48>(v2055)
  t403 = extract<47:40>(v2055)
  t404 = extract<39:32>(v2055)
  t405 = extract<31:24>(v2055)
  t406 = extract<23:16>(v2055)
  t407 = extract<15:8>(v2055)
  t408 = extract<63:56>(v2057)
  t409 = extract<55:48>(v2057)
  t410 = extract<47:40>(v2057)
  t411 = extract<39:32>(v2057)
  t412 = extract<31:24>(v2057)
  t413 = extract<23:16>(v2057)
  t414 = extract<15:8>(v2057)
  t415 = extract<63:56>(v2403)
  t416 = extract<55:48>(v2403)
  t417 = extract<47:40>(v2403)
  t418 = extract<39:32>(v2403)
  t419 = extract<31:24>(v2403)
  t420 = extract<23:16>(v2403)
  t421 = extract<15:8>(v2403)
  t422 = extract<63:56>(v2059)
  t423 = extract<55:48>(v2059)
  t424 = extract<47:40>(v2059)
  t425 = extract<39:32>(v2059)
  t426 = extract<31:24>(v2059)
  t427 = extract<23:16>(v2059)
  t428 = extract<15:8>(v2059)
  t429 = extract<63:56>(v2049)
  t430 = extract<55:48>(v2049)
  t431 = extract<47:40>(v2049)
  t432 = extract<39:32>(v2049)
  t433 = extract<31:24>(v2049)
  t434 = extract<23:16>(v2049)
  t435 = extract<15:8>(v2049)
  t436 = extract<31:0>(v2881)
  t437 = extract<63:56>(v3657)
  t438 = extract<55:48>(v3657)
  t439 = extract<47:40>(v3657)
  t440 = extract<39:32>(v3657)
  t441 = extract<31:24>(v3657)
  t442 = extract<23:16>(v3657)
  t443 = extract<15:8>(v3657)
  t444 = extract<63:56>(v3676)
  t445 = extract<55:48>(v3676)
  t446 = extract<47:40>(v3676)
  t447 = extract<39:32>(v3676)
  t448 = extract<31:24>(v3676)
  t449 = extract<23:16>(v3676)
  t450 = extract<15:8>(v3676)
  t451 = extract<63:56>(v4408)
  t452 = extract<55:48>(v4408)
  t453 = extract<47:40>(v4408)
  t454 = extract<39:32>(v4408)
  t455 = extract<31:24>(v4408)
  t456 = extract<23:16>(v4408)
  t457 = extract<15:8>(v4408)
  t458 = extract<63:56>(v4421)
  t459 = extract<55:48>(v4421)
  t460 = extract<47:40>(v4421)
  t461 = extract<39:32>(v4421)
  t462 = extract<31:24>(v4421)
  t463 = extract<23:16>(v4421)
  t464 = extract<15:8>(v4421)
  t465 = extract<63:56>(v4460)
  t466 = extract<55:48>(v4460)
  t467 = extract<47:40>(v4460)
  t468 = extract<39:32>(v4460)
  t469 = extract<31:24>(v4460)
  t470 = extract<23:16>(v4460)
  t471 = extract<15:8>(v4460)
  t472 = extract<63:56>(v4473)
  t473 = extract<55:48>(v4473)
  t474 = extract<47:40>(v4473)
  t475 = extract<39:32>(v4473)
  t476 = extract<31:24>(v4473)
  t477 = extract<23:16>(v4473)
  t478 = extract<15:8>(v4473)
  t479 = extract<63:56>(v4486)
  t480 = extract<55:48>(v4486)
  t481 = extract<47:40>(v4486)
  t482 = extract<39:32>(v4486)
  t483 = extract<31:24>(v4486)
  t484 = extract<23:16>(v4486)
  t485 = extract<15:8>(v4486)
  t486 = extract<63:56>(v4499)
  t487 = extract<55:48>(v4499)
  t488 = extract<47:40>(v4499)
  t489 = extract<39:32>(v4499)
  t490 = extract<31:24>(v4499)
  t491 = extract<23:16>(v4499)
  t492 = extract<15:8>(v4499)
  t493 = extract<63:56>(v4512)
  t494 = extract<55:48>(v4512)
  t495 = extract<47:40>(v4512)
  t496 = extract<39:32>(v4512)
  t497 = extract<31:24>(v4512)
  t498 = extract<23:16>(v4512)
  t499 = extract<15:8>(v4512)
  t500 = extract<63:56>(v6671)
  t501 = extract<55:48>(v6671)
  t502 = extract<47:40>(v6671)
  t503 = extract<39:32>(v6671)
  t504 = extract<31:24>(v6671)
  t505 = extract<23:16>(v6671)
  t506 = extract<15:8>(v6671)
  t507 = extract<63:56>(v6817)
  t508 = extract<55:48>(v6817)
  t509 = extract<47:40>(v6817)
  t510 = extract<39:32>(v6817)
  t511 = extract<31:24>(v6817)
  t512 = extract<23:16>(v6817)
  t513 = extract<15:8>(v6817)
  t514 = extract<63:56>(v7087)
  t515 = extract<55:48>(v7087)
  t516 = extract<47:40>(v7087)
  t517 = extract<39:32>(v7087)
  t518 = extract<31:24>(v7087)
  t519 = extract<23:16>(v7087)
  t520 = extract<15:8>(v7087)
  t521 = extract<63:56>(v7359)
  t522 = extract<55:48>(v7359)
  t523 = extract<47:40>(v7359)
  t524 = extract<39:32>(v7359)
  t525 = extract<31:24>(v7359)
  t526 = extract<23:16>(v7359)
  t527 = extract<15:8>(v7359)
  t528 = extract<63:56>(v7437)
  t529 = extract<55:48>(v7437)
  t530 = extract<47:40>(v7437)
  t531 = extract<39:32>(v7437)
  t532 = extract<31:24>(v7437)
  t533 = extract<23:16>(v7437)
  t534 = extract<15:8>(v7437)
  t535 = extract<63:56>(v7460)
  t536 = extract<55:48>(v7460)
  t537 = extract<47:40>(v7460)
  t538 = extract<39:32>(v7460)
  t539 = extract<31:24>(v7460)
  t540 = extract<23:16>(v7460)
  t541 = extract<15:8>(v7460)
  t542 = extract<63:56>(v7808)
  t543 = extract<55:48>(v7808)
  t544 = extract<47:40>(v7808)
  t545 = extract<39:32>(v7808)
  t546 = extract<31:24>(v7808)
  t547 = extract<23:16>(v7808)
  t548 = extract<15:8>(v7808)
  t549 = extract<63:56>(v7903)
  t550 = extract<55:48>(v7903)
  t551 = extract<47:40>(v7903)
  t552 = extract<39:32>(v7903)
  t553 = extract<31:24>(v7903)
  t554 = extract<23:16>(v7903)
  t555 = extract<15:8>(v7903)
  t556 = extract<63:56>(v7938)
  t557 = extract<55:48>(v7938)
  t558 = extract<47:40>(v7938)
  t559 = extract<39:32>(v7938)
  t560 = extract<31:24>(v7938)
  t561 = extract<23:16>(v7938)
  t562 = extract<15:8>(v7938)
  t563 = extract<63:56>(v7971)
  t564 = extract<55:48>(v7971)
  t565 = extract<47:40>(v7971)
  t566 = extract<39:32>(v7971)
  t567 = extract<31:24>(v7971)
  t568 = extract<23:16>(v7971)
  t569 = extract<15:8>(v7971)
  t570 = extract<63:56>(v8051)
  t571 = extract<55:48>(v8051)
  t572 = extract<47:40>(v8051)
  t573 = extract<39:32>(v8051)
  t574 = extract<31:24>(v8051)
  t575 = extract<23:16>(v8051)
  t576 = extract<15:8>(v8051)
  t577 = extract<63:56>(v8540)
  t578 = extract<55:48>(v8540)
  t579 = extract<47:40>(v8540)
  t580 = extract<39:32>(v8540)
  t581 = extract<31:24>(v8540)
  t582 = extract<23:16>(v8540)
  t583 = extract<15:8>(v8540)
  t584 = extract<63:56>(v8569)
  t585 = extract<55:48>(v8569)
  t586 = extract<47:40>(v8569)
  t587 = extract<39:32>(v8569)
  t588 = extract<31:24>(v8569)
  t589 = extract<23:16>(v8569)
  t590 = extract<15:8>(v8569)
  t591 = extract<63:56>(v8745)
  t592 = extract<55:48>(v8745)
  t593 = extract<47:40>(v8745)
  t594 = extract<39:32>(v8745)
  t595 = extract<31:24>(v8745)
  t596 = extract<23:16>(v8745)
  t597 = extract<15:8>(v8745)
  t598 = extract<63:56>(v8764)
  t599 = extract<55:48>(v8764)
  t600 = extract<47:40>(v8764)
  t601 = extract<39:32>(v8764)
  t602 = extract<31:24>(v8764)
  t603 = extract<23:16>(v8764)
  t604 = extract<15:8>(v8764)
  t605 = extract<63:56>(v8796)
  t606 = extract<55:48>(v8796)
  t607 = extract<47:40>(v8796)
  t608 = extract<39:32>(v8796)
  t609 = extract<31:24>(v8796)
  t610 = extract<23:16>(v8796)
  t611 = extract<15:8>(v8796)
  t612 = extract<63:56>(v8822)
  t613 = extract<55:48>(v8822)
  t614 = extract<47:40>(v8822)
  t615 = extract<39:32>(v8822)
  t616 = extract<31:24>(v8822)
  t617 = extract<23:16>(v8822)
  t618 = extract<15:8>(v8822)
  t619 = extract<63:56>(v8852)
  t620 = extract<55:48>(v8852)
  t621 = extract<47:40>(v8852)
  t622 = extract<39:32>(v8852)
  t623 = extract<31:24>(v8852)
  t624 = extract<23:16>(v8852)
  t625 = extract<15:8>(v8852)
  t626 = extract<63:56>(v8904)
  t627 = extract<55:48>(v8904)
  t628 = extract<47:40>(v8904)
  t629 = extract<39:32>(v8904)
  t630 = extract<31:24>(v8904)
  t631 = extract<23:16>(v8904)
  t632 = extract<15:8>(v8904)
  t633 = extract<63:56>(v8582)
  t634 = extract<55:48>(v8582)
  t635 = extract<47:40>(v8582)
  t636 = extract<39:32>(v8582)
  t637 = extract<31:24>(v8582)
  t638 = extract<23:16>(v8582)
  t639 = extract<15:8>(v8582)
  t640 = extract<63:56>(v9489)
  t641 = extract<55:48>(v9489)
  t642 = extract<47:40>(v9489)
  t643 = extract<39:32>(v9489)
  t644 = extract<31:24>(v9489)
  t645 = extract<23:16>(v9489)
  t646 = extract<15:8>(v9489)
  t647 = extract<63:56>(v8835)
  t648 = extract<55:48>(v8835)
  t649 = extract<47:40>(v8835)
  t650 = extract<39:32>(v8835)
  t651 = extract<31:24>(v8835)
  t652 = extract<23:16>(v8835)
  t653 = extract<15:8>(v8835)
  t654 = extract<31:0>(v9744)
  t655 = (v11436 - v11443)
  t656 = (v11546 - v11553)
  t657 = ((v11568 == 1) ? 0x1 : 0x0)
  t658 = extract<31:0>(v11482)
  t659 = (v11659 - v11666)
  t660 = extract<31:0>(v11703)
  t661 = ((v11688 == 1) ? 0x1 : 0x0)
  t662 = extract<63:56>(v11766)
  t663 = extract<55:48>(v11766)
  t664 = extract<47:40>(v11766)
  t665 = extract<39:32>(v11766)
  t666 = extract<31:24>(v11766)
  t667 = extract<23:16>(v11766)
  t668 = extract<15:8>(v11766)
  t669 = ((((v11465 == 1) ? 0x1 : 0x0) & ((v11568 == 1) ? 0x1 : 0x0)) & 0x1)
  t670 = zext<?>(v12003)
  t671 = (v12004 & v11705)
  t672 = extract<63:56>(v12008)
  t673 = extract<55:48>(v12008)
  t674 = extract<47:40>(v12008)
  t675 = extract<39:32>(v12008)
  t676 = extract<31:24>(v12007)
  t677 = extract<23:16>(v12007)
  t678 = extract<15:8>(v12007)
  t679 = extract<63:56>(v12028)
  t680 = extract<55:48>(v12028)
  t681 = extract<47:40>(v12028)
  t682 = extract<39:32>(v12028)
  t683 = extract<31:24>(v12028)
  t684 = extract<23:16>(v12028)
  t685 = extract<15:8>(v12028)
  t686 = extract<63:56>(v12054)
  t687 = extract<55:48>(v12054)
  t688 = extract<47:40>(v12054)
  t689 = extract<39:32>(v12054)
  t690 = extract<31:24>(v12054)
  t691 = extract<23:16>(v12054)
  t692 = extract<15:8>(v12054)
  t693 = extract<63:56>(v12109)
  t694 = extract<55:48>(v12109)
  t695 = extract<47:40>(v12109)
  t696 = extract<39:32>(v12109)
  t697 = extract<31:24>(v12109)
  t698 = extract<23:16>(v12109)
  t699 = extract<15:8>(v12109)
  t700 = extract<63:56>(v12205)
  t701 = extract<55:48>(v12205)
  t702 = extract<47:40>(v12205)
  t703 = extract<39:32>(v12205)
  t704 = extract<31:24>(v12205)
  t705 = extract<23:16>(v12205)
  t706 = extract<15:8>(v12205)
  t707 = extract<63:56>(v12305)
  t708 = extract<55:48>(v12305)
  t709 = extract<47:40>(v12305)
  t710 = extract<39:32>(v12305)
  t711 = extract<31:24>(v12305)
  t712 = extract<23:16>(v12305)
  t713 = extract<15:8>(v12305)
  t714 = (v12681 - v12688)
  t715 = extract<63:56>(v12919)
  t716 = extract<55:48>(v12919)
  t717 = extract<47:40>(v12919)
  t718 = extract<39:32>(v12919)
  t719 = extract<31:24>(v12919)
  t720 = extract<23:16>(v12919)
  t721 = extract<15:8>(v12919)
  t722 = extract<63:56>(v13138)
  t723 = extract<55:48>(v13138)
  t724 = extract<47:40>(v13138)
  t725 = extract<39:32>(v13138)
  t726 = extract<31:24>(v13138)
  t727 = extract<23:16>(v13138)
  t728 = extract<15:8>(v13138)
  t729 = extract<31:0>(v13157)
  t730 = extract<63:56>(v13235)
  t731 = extract<55:48>(v13235)
  t732 = extract<47:40>(v13235)
  t733 = extract<39:32>(v13235)
  t734 = extract<31:24>(v13235)
  t735 = extract<23:16>(v13235)
  t736 = extract<15:8>(v13235)
  t737 = extract<31:0>(v13194)
  t738 = extract<63:56>(v13312)
  t739 = extract<55:48>(v13312)
  t740 = extract<47:40>(v13312)
  t741 = extract<39:32>(v13312)
  t742 = extract<31:24>(v13312)
  t743 = extract<23:16>(v13312)
  t744 = extract<15:8>(v13312)
  t745 = ((((v11465 == 0) ? 0x1 : 0x0) | (((v11688 == 0) ? 0x1 : 0x0) | ((v11568 == 0) ? 0x1 : 0x0))) & 0x3e)
  t746 = zext<?>(v13347)
  t747 = extract<63:56>(v13349)
  t748 = extract<55:48>(v13349)
  t749 = extract<47:40>(v13349)
  t750 = extract<39:32>(v13349)
  t751 = extract<31:24>(v13348)
  t752 = extract<23:16>(v13348)
  t753 = extract<15:8>(v13348)
  t754 = extract<63:56>(v13375)
  t755 = extract<55:48>(v13375)
  t756 = extract<47:40>(v13375)
  t757 = extract<39:32>(v13375)
  t758 = extract<31:24>(v13375)
  t759 = extract<23:16>(v13375)
  t760 = extract<15:8>(v13375)
  t761 = extract<31:0>(v13433)
  t762 = (v13419 - v13412)
  t763 = (extract<31:0>(v13433) + zext<?>(v13452))
  t764 = (v13458 - (v13442 + zext<?>(v13476)))
  t765 = extract<63:56>(v13781)
  t766 = extract<55:48>(v13781)
  t767 = extract<47:40>(v13781)
  t768 = extract<39:32>(v13781)
  t769 = extract<31:24>(v13781)
  t770 = extract<23:16>(v13781)
  t771 = extract<15:8>(v13781)
  t772 = ((((v11688 == 1) ? 0x1 : 0x0) & ((v11568 == 1) ? 0x1 : 0x0)) & 0x1)
  t773 = zext<?>(v13924)
  t774 = (extract<31:0>(v13928) & v13925)
  t775 = (v13930 | 0x1)
  t776 = extract<63:56>(v14046)
  t777 = extract<55:48>(v14046)
  t778 = extract<47:40>(v14046)
  t779 = extract<39:32>(v14046)
  t780 = extract<31:24>(v14046)
  t781 = extract<23:16>(v14046)
  t782 = extract<15:8>(v14046)
  t783 = extract<63:56>(v14059)
  t784 = extract<55:48>(v14059)
  t785 = extract<47:40>(v14059)
  t786 = extract<39:32>(v14059)
  t787 = extract<31:24>(v14059)
  t788 = extract<23:16>(v14059)
  t789 = extract<15:8>(v14059)
  t790 = extract<63:56>(v14072)
  t791 = extract<55:48>(v14072)
  t792 = extract<47:40>(v14072)
  t793 = extract<39:32>(v14072)
  t794 = extract<31:24>(v14072)
  t795 = extract<23:16>(v14072)
  t796 = extract<15:8>(v14072)
  t797 = extract<63:56>(v14085)
  t798 = extract<55:48>(v14085)
  t799 = extract<47:40>(v14085)
  t800 = extract<39:32>(v14085)
  t801 = extract<31:24>(v14085)
  t802 = extract<23:16>(v14085)
  t803 = extract<15:8>(v14085)
  t804 = extract<63:56>(v13590)
  t805 = extract<55:48>(v13590)
  t806 = extract<47:40>(v13590)
  t807 = extract<39:32>(v13590)
  t808 = extract<31:24>(v13590)
  t809 = extract<23:16>(v13590)
  t810 = extract<15:8>(v13590)
  t811 = extract<63:56>(v14120)
  t812 = extract<55:48>(v14120)
  t813 = extract<47:40>(v14120)
  t814 = extract<39:32>(v14120)
  t815 = extract<31:24>(v14120)
  t816 = extract<23:16>(v14120)
  t817 = extract<15:8>(v14120)
  t818 = extract<63:56>(v13804)
  t819 = extract<55:48>(v13804)
  t820 = extract<47:40>(v13804)
  t821 = extract<39:32>(v13804)
  t822 = extract<31:24>(v13804)
  t823 = extract<23:16>(v13804)
  t824 = extract<15:8>(v13804)
  t825 = extract<63:56>(v13989)
  t826 = extract<55:48>(v13989)
  t827 = extract<47:40>(v13989)
  t828 = extract<39:32>(v13989)
  t829 = extract<31:24>(v13989)
  t830 = extract<23:16>(v13989)
  t831 = extract<15:8>(v13989)
  t832 = extract<63:56>(v13981)
  t833 = extract<55:48>(v13981)
  t834 = extract<47:40>(v13981)
  t835 = extract<39:32>(v13981)
  t836 = extract<31:24>(v13981)
  t837 = extract<23:16>(v13981)
  t838 = extract<15:8>(v13981)
  t839 = (v13347 & 0x3f)
  t840 = zext<?>(v14184)
  t841 = (((v14042 == 0) ? 0x1 : 0x0) | 0x1)
  t842 = zext<?>(v14188)
  t843 = (v14189 & v14185)
  t844 = extract<63:56>(v14211)
  t845 = extract<55:48>(v14211)
  t846 = extract<47:40>(v14211)
  t847 = extract<39:32>(v14211)
  t848 = extract<31:24>(v14211)
  t849 = extract<23:16>(v14211)
  t850 = extract<15:8>(v14211)
  t851 = extract<63:56>(v14338)
  t852 = extract<55:48>(v14338)
  t853 = extract<47:40>(v14338)
  t854 = extract<39:32>(v14338)
  t855 = extract<31:24>(v14338)
  t856 = extract<23:16>(v14338)
  t857 = extract<15:8>(v14338)
  t858 = extract<63:56>(v14367)
  t859 = extract<55:48>(v14367)
  t860 = extract<47:40>(v14367)
  t861 = extract<31:24>(v14367)
  t862 = extract<23:16>(v14367)
  t863 = extract<15:8>(v14367)
  t864 = concat(v14145, v14146, v14147, v14148, v14149, v14150, v14151, v14152, v14156, v14157, v14158, v14159, v14160, v14161, v14162, v14163)
  t865 = extract<63:56>(v14618)
  t866 = extract<55:48>(v14618)
  t867 = extract<47:40>(v14618)
  t868 = extract<39:32>(v14618)
  t869 = extract<31:24>(v14618)
  t870 = extract<23:16>(v14618)
  t871 = extract<15:8>(v14618)
  t872 = extract<63:56>(v14626)
  t873 = extract<55:48>(v14626)
  t874 = extract<47:40>(v14626)
  t875 = extract<39:32>(v14626)
  t876 = extract<31:24>(v14626)
  t877 = extract<23:16>(v14626)
  t878 = extract<15:8>(v14626)
  t879 = extract<63:56>(v14658)
  t880 = extract<55:48>(v14658)
  t881 = extract<47:40>(v14658)
  t882 = extract<31:24>(v14658)
  t883 = extract<23:16>(v14658)
  t884 = extract<15:8>(v14658)
  t885 = extract<63:56>(v14656)
  t886 = extract<55:48>(v14656)
  t887 = extract<47:40>(v14656)
  t888 = extract<39:32>(v14656)
  t889 = extract<31:24>(v14656)
  t890 = extract<23:16>(v14656)
  t891 = extract<15:8>(v14656)
  t892 = extract<7:0>(v14805)
  t893 = (0x2 * extract<7:0>(v14805))
  t894 = (0x3 * extract<7:0>(v14805))
  t895 = (0x4 * extract<7:0>(v14805))
  t896 = (0x5 * extract<7:0>(v14805))
  t897 = (0x6 * extract<7:0>(v14805))
  t898 = (0x7 * extract<7:0>(v14805))
  t899 = (0x8 * extract<7:0>(v14805))
  t900 = (0x9 * extract<7:0>(v14805))
  t901 = (0xa * extract<7:0>(v14805))
  t902 = (0xb * extract<7:0>(v14805))
  t903 = (0xc * extract<7:0>(v14805))
  t904 = (0xd * extract<7:0>(v14805))
  t905 = (0xe * extract<7:0>(v14805))
  t906 = (0xf * extract<7:0>(v14805))
  t907 = (0x10 * extract<7:0>(v14805))
  t908 = (0x11 * extract<7:0>(v14805))
  t909 = (0x12 * extract<7:0>(v14805))
  t910 = (0x13 * extract<7:0>(v14805))
  t911 = (0x14 * extract<7:0>(v14805))
  t912 = (0x15 * extract<7:0>(v14805))
  t913 = (0x16 * extract<7:0>(v14805))
  t914 = (0x17 * extract<7:0>(v14805))
  t915 = (0x18 * extract<7:0>(v14805))
  t916 = (0x19 * extract<7:0>(v14805))
  t917 = (0x1a * extract<7:0>(v14805))
  t918 = (0x1b * extract<7:0>(v14805))
  t919 = (0x1c * extract<7:0>(v14805))
  t920 = (0x1d * extract<7:0>(v14805))
  t921 = (0x1e * extract<7:0>(v14805))
  t922 = (0x1f * extract<7:0>(v14805))
  t923 = (0x20 * extract<7:0>(v14805))
  t924 = (0x21 * extract<7:0>(v14805))
  t925 = (0x22 * extract<7:0>(v14805))
  t926 = (0x23 * extract<7:0>(v14805))
  t927 = (0x24 * extract<7:0>(v14805))
  t928 = (0x25 * extract<7:0>(v14805))
  t929 = (0x26 * extract<7:0>(v14805))
  t930 = (0x27 * extract<7:0>(v14805))
  t931 = (0x28 * extract<7:0>(v14805))
  t932 = (0x29 * extract<7:0>(v14805))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d04366: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ee3da5: mov rbp, rsp
    rbp = v2770;

    // 0x141ee3daf: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141ee3dbe: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141ee3dc6: mov r15, r12
    r15 = v2673;

    // 0x141ee3df4: mov r14, rcx
    r14 = v2856;

    // 0x141ee3e08: setb bl
    rbx = t1;

    // 0x141ee3e23: mov r9, rcx
    r9 = v2904;

    // 0x141ee3e57: mov r11, rdx
    r11 = v2937;

    // 0x141ee3e6b: mov rdx, rax
    rdx = v2970;

    // 0x141ee3e81: imul rsi, rcx
    rsi = v2992;

    // 0x141ee3ea5: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141ee3ead: imul rdx, r9
    rdx = v3031;

    // 0x141ee3ecb: mov rsi, rcx
    rsi = v3039;

    // 0x141ee3ed1: mov rcx, rax
    rcx = v3091;

    // 0x141ee3ee4: mov ecx, ebx
    rcx = t2;

    // 0x141ee3ee6: or cl, r9b
    rcx = t3;

    // 0x141ee3ef3: imul rdx, rcx
    rdx = v3111;

    // 0x141ee3f1b: mov rdi, rsi
    rdi = v3089;

    // 0x141ee3f32: mov rdx, rax
    rdx = v3091;

    // 0x141ee3f45: imul rsi, rcx
    rsi = v3234;

    // 0x141ee3f7d: imul rsi, r14
    rsi = v3301;

    // 0x141ee3fa1: imul rdx, r11
    rdx = v3340;

    // 0x141ee3fbb: mov r14, rdi
    r14 = v3192;

    // 0x141ee3fc8: imul rcx, r9
    rcx = v3370;

    // 0x141ee4004: mov rax, r15
    rax = v2807;

    // 0x141ee4007: mov rcx, qword ptr [r15 + 0xf0]
    rcx = v2406;

    // 0x141ee4017: mov rdx, rcx
    rdx = v3479;

    // 0x141ee402b: mov r8, r15
    r8 = v3517;

    // 0x141ee4039: mov rsi, rbx
    rsi = v3530;

    // 0x141ee404b: add rsi, rdi
    rsi = v3543;

    // 0x141ee404e: mov rdi, rsi
    rdi = v3558;

    // 0x141ee4051: add rsi, r8
    rsi = v3523;

    // 0x141ee406e: add r9, r9
    r9 = v3594;

    // 0x141ee4077: add rsi, r8
    rsi = v3609;

    // 0x141ee407a: mov r8, rsi
    r8 = v3611;

    // 0x141ee407d: sub rsi, r9
    rsi = v3611;

    // 0x141ee409d: mov r14, qword ptr [rax + 0x30]
    r14 = v2050;

    // 0x141ee40a1: add r14, r9
    r14 = t4;

    // 0x141ee40ab: add r9, qword ptr [rax + 0x158]
    r9 = t5;

    // 0x141ee40b2: mov r14, rax
    r14 = v3477;

    // 0x141ee40d1: imul r12, qword ptr [rbp - 0x10]
    r12 = v3469;

    // 0x141ee40f5: mov rax, qword ptr [rbp - 0x40]
    rax = v3479;

    // 0x141ee410c: mov r15, r11
    r15 = v3585;

    // 0x141ee4142: mov rax, r15
    rax = v3811;

    // 0x141ee4184: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2937;

    // 0x141ee418b: imul rcx, r13
    rcx = v3982;

    // 0x141ee41a4: mov rdx, rcx
    rdx = v4025;

    // 0x141ee41a7: mov r12, rcx
    r12 = v4025;

    // 0x141ee41b1: mov rcx, rdx
    rcx = v4040;

    // 0x141ee41b8: mov rsi, rdx
    rsi = v4040;

    // 0x141ee41cc: mov r8, r12
    r8 = v4031;

    // 0x141ee41d6: mov rcx, r8
    rcx = v4080;

    // 0x141ee41dd: mov r11, r8
    r11 = v4080;

    // 0x141ee41ff: mov rdi, r12
    rdi = v4031;

    // 0x141ee4209: mov rcx, rdi
    rcx = v4142;

    // 0x141ee4210: mov rax, rdi
    rax = v4142;

    // 0x141ee422e: mov rdi, r12
    rdi = v4031;

    // 0x141ee4238: mov rcx, rdi
    rcx = v4200;

    // 0x141ee423f: mov r8, rdi
    r8 = v4200;

    // 0x141ee4296: mov rdi, r12
    rdi = v4031;

    // 0x141ee42a0: mov rcx, rdi
    rcx = v4320;

    // 0x141ee42a7: mov r8, rdi
    r8 = v4320;

    // 0x141ee42d1: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x141ee42db: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x141ee42e3: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x141ee4307: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v2051;

    // 0x141ee4315: mov rcx, qword ptr [r14 + 0xf8]
    rcx = v2053;

    // 0x141ee4323: mov rcx, qword ptr [r14 + 0x100]
    rcx = v2055;

    // 0x141ee432e: mov rcx, qword ptr [r14 + 0x120]
    rcx = v2057;

    // 0x141ee433c: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x141ee4354: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3061;

    // 0x141ee435f: mov rsi, rdx
    rsi = v4531;

    // 0x141ee436c: mov r8, r14
    r8 = v4529;

    // 0x141ee436f: xor r8, rdx
    r8 = v4535;

    // 0x141ee4376: mov rcx, r8
    rcx = v4546;

    // 0x141ee437d: mov rdi, r8
    rdi = v4546;

    // 0x141ee43a1: mov r8, r14
    r8 = v4529;

    // 0x141ee43a4: xor r8, rdx
    r8 = v4604;

    // 0x141ee43ab: mov rcx, r8
    rcx = v4615;

    // 0x141ee43b2: mov r10, r8
    r10 = v4615;

    // 0x141ee43dd: mov r8, r14
    r8 = v4529;

    // 0x141ee43e0: xor r8, rdi
    r8 = v4671;

    // 0x141ee43e7: mov rcx, r8
    rcx = v4682;

    // 0x141ee43ee: mov r9, r8
    r9 = v4682;

    // 0x141ee4413: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2856;

    // 0x141ee4419: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x141ee442d: sub r11, rax
    r11 = v4755;

    // 0x141ee443a: imul r11, rsi
    r11 = v4757;

    // 0x141ee4451: mov r8, r14
    r8 = v4529;

    // 0x141ee4454: xor r8, rdi
    r8 = v4798;

    // 0x141ee445b: mov rcx, r8
    rcx = v4809;

    // 0x141ee4462: mov r9, r8
    r9 = v4809;

    // 0x141ee44a2: mov rdi, r14
    rdi = v4529;

    // 0x141ee44a5: xor rdi, rdx
    rdi = v4890;

    // 0x141ee44ac: mov rcx, rdi
    rcx = v4901;

    // 0x141ee44b3: mov r8, rdi
    r8 = v4901;

    // 0x141ee44c7: add r11, rax
    r11 = v4778;

    // 0x141ee44e8: mov r8, r12
    r8 = v4031;

    // 0x141ee44f2: mov rcx, r8
    rcx = v4989;

    // 0x141ee44f9: mov rdx, r8
    rdx = v4989;

    // 0x141ee4503: add rax, r11
    rax = v4948;

    // 0x141ee4506: mov rsi, rax
    rsi = v5018;

    // 0x141ee451a: mov r9, r12
    r9 = v4031;

    // 0x141ee4524: mov rcx, r9
    rcx = v5050;

    // 0x141ee452b: mov rdi, r9
    rdi = v5050;

    // 0x141ee453f: mov rax, r13
    rax = v4000;

    // 0x141ee4551: mov r15, rsi
    r15 = v5026;

    // 0x141ee455e: imul r11, rcx
    r11 = v5103;

    // 0x141ee4587: mov r8, r12
    r8 = v4031;

    // 0x141ee4591: mov rcx, r8
    rcx = v5174;

    // 0x141ee4598: mov r9, r8
    r9 = v5174;

    // 0x141ee45d1: mov r8, r12
    r8 = v4031;

    // 0x141ee45db: mov rcx, r8
    rcx = v5260;

    // 0x141ee45e2: mov r9, r8
    r9 = v5260;

    // 0x141ee4618: mov r10, rcx
    r10 = v5337;

    // 0x141ee4625: mov r9, r12
    r9 = v4031;

    // 0x141ee462f: mov rcx, r9
    rcx = v5357;

    // 0x141ee4636: mov rax, r9
    rax = v5357;

    // 0x141ee4646: mov rsi, r10
    rsi = v5388;

    // 0x141ee465e: mov rdx, rax
    rdx = v5419;

    // 0x141ee4664: mov rbx, r15
    rbx = v5111;

    // 0x141ee4678: mov r9, r12
    r9 = v4031;

    // 0x141ee4682: mov rcx, r9
    rcx = v5479;

    // 0x141ee4689: mov rdi, r9
    rdi = v5479;

    // 0x141ee46b1: mov r8, r12
    r8 = v4031;

    // 0x141ee46bb: mov rcx, r8
    rcx = v5540;

    // 0x141ee46c2: mov r9, r8
    r9 = v5540;

    // 0x141ee4702: mov r8, r12
    r8 = v4031;

    // 0x141ee4710: mov rcx, r8
    rcx = v5645;

    // 0x141ee4717: mov r9, r8
    r9 = v5645;

    // 0x141ee474e: mov r8, r12
    r8 = v4031;

    // 0x141ee4758: mov rcx, r8
    rcx = v5723;

    // 0x141ee475f: mov r9, r8
    r9 = v5723;

    // 0x141ee4773: mov r12, qword ptr [rbp - 0x28]
    r12 = v3154;

    // 0x141ee4777: mov r13, qword ptr [rbp - 0x70]
    r13 = v3194;

    // 0x141ee47b5: mov rsi, r14
    rsi = v4529;

    // 0x141ee47b8: mov r9, r14
    r9 = v4529;

    // 0x141ee47bb: xor r9, r8
    r9 = v5830;

    // 0x141ee47c2: mov rcx, r9
    rcx = v5843;

    // 0x141ee47c9: mov rdi, r9
    rdi = v5843;

    // 0x141ee47dd: mov r12, qword ptr [rbp - 0x38]
    r12 = v3254;

    // 0x141ee47f9: mov r9, r14
    r9 = v4529;

    // 0x141ee47fc: xor r9, r8
    r9 = v5896;

    // 0x141ee4803: mov rcx, r9
    rcx = v5907;

    // 0x141ee480a: mov r13, r9
    r13 = v5907;

    // 0x141ee481e: mov rax, qword ptr [rbp - 0xc0]
    rax = v2906;

    // 0x141ee4828: lea r8, [r11 + r10]
    r8 = v5126;

    // 0x141ee4844: imul r14, rcx
    r14 = v5975;

    // 0x141ee4870: mov r15, rsi
    r15 = v5832;

    // 0x141ee4873: xor r15, r9
    r15 = v6035;

    // 0x141ee487a: mov rcx, r15
    rcx = v6046;

    // 0x141ee4881: mov r13, r15
    r13 = v6046;

    // 0x141ee48ba: mov rax, rsi
    rax = v5832;

    // 0x141ee48bd: xor rax, r15
    rax = v6128;

    // 0x141ee48c4: mov rcx, rax
    rcx = v6139;

    // 0x141ee48cb: mov r13, rax
    r13 = v6139;

    // 0x141ee48df: mov r12, qword ptr [rbp - 0x30]
    r12 = v3411;

    // 0x141ee48e3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4006;

    // 0x141ee4914: mov rbx, rax
    rbx = v6233;

    // 0x141ee4921: mov rdx, rsi
    rdx = v5832;

    // 0x141ee492b: mov r9, rsi
    r9 = v5832;

    // 0x141ee492e: xor r9, rax
    r9 = v6242;

    // 0x141ee4935: mov rcx, r9
    rcx = v6266;

    // 0x141ee493c: mov rsi, r9
    rsi = v6266;

    // 0x141ee4954: mov rax, rsi
    rax = v6306;

    // 0x141ee495e: sub rax, r10
    rax = v6334;

    // 0x141ee4988: imul rcx, rbx
    rcx = v6360;

    // 0x141ee499d: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x141ee49b1: mov r11, qword ptr [rbp - 0x58]
    r11 = v4408;

    // 0x141ee49b5: imul rdi, r11
    rdi = t6;

    // 0x141ee49b9: sub r11, rax
    r11 = t7;

    // 0x141ee49c6: lea r8, [r11 + rcx]
    r8 = t8;

    // 0x141ee49d2: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4872;

    // 0x141ee49d9: or rsi, qword ptr [rbp - 0xf8]
    rsi = v4765;

    // 0x141ee49e4: sub rcx, r8
    rcx = v6444;

    // 0x141ee49e7: lea r9, [rcx + rdx]
    r9 = v6472;

    // 0x141ee49ee: imul r9, rsi
    r9 = v6482;

    // 0x141ee49ff: add r8, rax
    r8 = v6421;

    // 0x141ee4a15: add rdi, rcx
    rdi = t9;

    // 0x141ee4a18: sub rdi, rax
    rdi = t10;

    // 0x141ee4a1b: add rcx, r11
    rcx = t11;

    // 0x141ee4a1e: sub rdi, r9
    rdi = t12;

    // 0x141ee4a21: sub rcx, r9
    rcx = t13;

    // 0x141ee4a27: imul r14, qword ptr [rbp - 0xd8]
    r14 = v6529;

    // 0x141ee4a2f: sub rdi, r14
    rdi = t14;

    // 0x141ee4a32: sub rcx, r14
    rcx = t15;

    // 0x141ee4a38: mov rax, qword ptr [rbp - 0x18]
    rax = v5388;

    // 0x141ee4a40: sub rcx, rdi
    rcx = v6597;

    // 0x141ee4a43: add r8, rdi
    r8 = v6605;

    // 0x141ee4a53: mov rdi, rbx
    rdi = v6240;

    // 0x141ee4a56: mov r13, qword ptr [rbp - 0x10]
    r13 = v5983;

    // 0x141ee4a5d: imul rcx, rdi
    rcx = v6619;

    // 0x141ee4a68: add rsi, rcx
    rsi = t16;

    // 0x141ee4a6b: mov r12, qword ptr [rbp - 0x138]
    r12 = v3684;

    // 0x141ee4a7b: mov rsi, r15
    rsi = v6419;

    // 0x141ee4a95: mov r10, r15
    r10 = v6419;

    // 0x141ee4a98: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3657;

    // 0x141ee4a9f: sub rsi, rdx
    rsi = t17;

    // 0x141ee4aac: or rcx, rax
    rcx = v6613;

    // 0x141ee4aaf: or rdi, rcx
    rdi = v6649;

    // 0x141ee4ab9: imul rsi, rdi
    rsi = v6729;

    // 0x141ee4ac7: mov r9, qword ptr [rbp - 0x98]
    r9 = v3192;

    // 0x141ee4adb: add rsi, rdi
    rsi = t18;

    // 0x141ee4b22: mov r11, qword ptr [rbp - 0x120]
    r11 = v5811;

    // 0x141ee4b38: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2826;

    // 0x141ee4b3f: or rsi, r15
    rsi = v6900;

    // 0x141ee4b49: or rsi, rbx
    rsi = v6240;

    // 0x141ee4b50: imul rdi, rsi
    rdi = v6852;

    // 0x141ee4b6c: mov r8, qword ptr [rbp - 0x140]
    r8 = v4421;

    // 0x141ee4b73: sub r8, rdi
    r8 = t19;

    // 0x141ee4b80: add rsi, r8
    rsi = t20;

    // 0x141ee4b97: sub r8, rcx
    r8 = v7011;

    // 0x141ee4bb4: imul r9, r13
    r9 = v7029;

    // 0x141ee4bb8: sub rsi, rcx
    rsi = v6990;

    // 0x141ee4bbb: sub rsi, r9
    rsi = t21;

    // 0x141ee4bbe: add rcx, r14
    rcx = v7039;

    // 0x141ee4bc4: imul rsi, rbx
    rsi = v7059;

    // 0x141ee4bc8: add rcx, rsi
    rcx = v7083;

    // 0x141ee4be0: mov r9, qword ptr [rbp - 0x78]
    r9 = v4447;

    // 0x141ee4bf1: mov r8, qword ptr [rbp - 0x80]
    r8 = v4434;

    // 0x141ee4c10: or r11, r15
    r11 = v6900;

    // 0x141ee4c29: or r9, r11
    r9 = v7198;

    // 0x141ee4c34: add r9, rcx
    r9 = v7108;

    // 0x141ee4c37: adc r8, rsi
    r8 = v7125;

    // 0x141ee4c71: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4460;

    // 0x141ee4c78: sub rcx, rsi
    rcx = t22;

    // 0x141ee4c85: add rdx, rcx
    rdx = t23;

    // 0x141ee4c88: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5113;

    // 0x141ee4c8f: imul rdx, r8
    rdx = v7299;

    // 0x141ee4c9d: imul rcx, rsi
    rcx = t24;

    // 0x141ee4ca1: sub rcx, rdx
    rcx = t25;

    // 0x141ee4ca9: add rcx, rdx
    rcx = v7309;

    // 0x141ee4cac: add rsi, rcx
    rsi = t26;

    // 0x141ee4caf: neg rcx
    rcx = t27;

    // 0x141ee4cb2: imul rcx, qword ptr [rbp - 0x118]
    rcx = v7347;

    // 0x141ee4cba: add rcx, rsi
    rcx = t28;

    // 0x141ee4cd3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3479;

    // 0x141ee4d0d: mov r9, qword ptr [rbp - 0x20]
    r9 = v4486;

    // 0x141ee4d11: imul r13, r9
    r13 = t29;

    // 0x141ee4d15: lea rdx, [rsi + r9]
    rdx = t30;

    // 0x141ee4d20: sub r9, qword ptr [rbp - 0x100]
    r9 = t31;

    // 0x141ee4d27: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6454;

    // 0x141ee4d2b: imul r9, rdx
    r9 = v7450;

    // 0x141ee4d41: mov r10, rdx
    r10 = v7475;

    // 0x141ee4d48: add r10, rcx
    r10 = v7384;

    // 0x141ee4d57: mov rcx, rdi
    rcx = v7382;

    // 0x141ee4d5a: add rax, qword ptr [rbp - 0xa8]
    rax = v3938;

    // 0x141ee4d61: add rax, rdx
    rax = v7507;

    // 0x141ee4d64: imul rax, r8
    rax = v7515;

    // 0x141ee4d68: mov rdi, r8
    rdi = v7307;

    // 0x141ee4d6b: add r10, rax
    r10 = v7523;

    // 0x141ee4d71: mov rax, rcx
    rax = v7505;

    // 0x141ee4d86: add rsi, rdx
    rsi = v7537;

    // 0x141ee4d89: add rcx, rdx
    rcx = v7537;

    // 0x141ee4d96: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4575;

    // 0x141ee4dab: add rdx, rax
    rdx = v7581;

    // 0x141ee4dae: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4765;

    // 0x141ee4db5: imul rdx, rbx
    rdx = v7583;

    // 0x141ee4dcd: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4872;

    // 0x141ee4ddf: sub rax, rdx
    rax = v7608;

    // 0x141ee4def: imul rdx, r8
    rdx = v7653;

    // 0x141ee4e07: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5388;

    // 0x141ee4e13: or rdx, qword ptr [rbp - 0x10]
    rdx = v5983;

    // 0x141ee4e17: imul rsi, rdx
    rsi = v7557;

    // 0x141ee4e21: mov r8, qword ptr [rbp - 0x128]
    r8 = v6240;

    // 0x141ee4e2c: add rcx, r10
    rcx = v7722;

    // 0x141ee4e48: mov r10, qword ptr [rbp - 0x150]
    r10 = v4473;

    // 0x141ee4e4f: sub r10, rcx
    r10 = t32;

    // 0x141ee4e5c: add rsi, r10
    rsi = t33;

    // 0x141ee4e6c: mov r9, qword ptr [rbp - 0x50]
    r9 = v6920;

    // 0x141ee4e70: imul rsi, r9
    rsi = v7784;

    // 0x141ee4e74: add r10, rsi
    r10 = t34;

    // 0x141ee4e8d: or r15, rdi
    r15 = v7527;

    // 0x141ee4e96: or r15, r11
    r15 = v7847;

    // 0x141ee4e99: imul r15, qword ptr [rbp - 0x88]
    r15 = v7437;

    // 0x141ee4ea1: add r13, qword ptr [rbp - 0x98]
    r13 = t35;

    // 0x141ee4ea8: sub r13, r15
    r13 = t36;

    // 0x141ee4eab: add r15, qword ptr [rbp - 0xb0]
    r15 = t37;

    // 0x141ee4ebc: add r10, r15
    r10 = t38;

    // 0x141ee4ebf: imul r13, r8
    r13 = v7873;

    // 0x141ee4ec3: add r10, r13
    r10 = t39;

    // 0x141ee4ece: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4499;

    // 0x141ee4ed5: mov r10, qword ptr [rbp - 0x130]
    r10 = v5832;

    // 0x141ee4edc: sub rsi, r10
    rsi = v7922;

    // 0x141ee4edf: imul rsi, r9
    rsi = v7926;

    // 0x141ee4ee3: add rsi, r10
    rsi = v7934;

    // 0x141ee4eee: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3676;

    // 0x141ee4ef5: sub rsi, qword ptr [rbp - 0x58]
    rsi = t40;

    // 0x141ee4ef9: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v7959;

    // 0x141ee4f01: add rsi, qword ptr [rbp - 0x90]
    rsi = t41;

    // 0x141ee4f10: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4512;

    // 0x141ee4f17: sub r14, rsi
    r14 = t42;

    // 0x141ee4f1a: mov r9, qword ptr [rbp - 0x20]
    r9 = v7460;

    // 0x141ee4f1e: sub r14, r9
    r14 = t43;

    // 0x141ee4f21: imul r14, rdi
    r14 = v8002;

    // 0x141ee4f25: add r14, r9
    r14 = t44;

    // 0x141ee4f28: add rsi, r14
    rsi = t45;

    // 0x141ee4f2e: mov r11, r8
    r11 = v7738;

    // 0x141ee4f31: neg r14
    r14 = t46;

    // 0x141ee4f34: imul r14, rdx
    r14 = v8039;

    // 0x141ee4f38: add r14, rsi
    r14 = t47;

    // 0x141ee4f4d: mov r9, qword ptr [rbp - 0x108]
    r9 = v4395;

    // 0x141ee4f9b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2906;

    // 0x141ee5058: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7696;

    // 0x141ee505c: sub rax, rdi
    rax = v7676;

    // 0x141ee506c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8424;

    // 0x141ee5081: imul rsi, r11
    rsi = v8446;

    // 0x141ee5085: add rcx, qword ptr [rbp - 0x110]
    rcx = v2792;

    // 0x141ee5090: add rcx, qword ptr [rbp - 0xa8]
    rcx = v8466;

    // 0x141ee509b: add rcx, rdi
    rcx = v8482;

    // 0x141ee50bc: pop rbp
    rbp = v2057;

    // 0x14198dcc9: mov rbp, rsp
    rbp = v8545;

    // 0x14198dcd3: mov r9, r12
    r9 = v6679;

    // 0x14198dcd6: mov r8, qword ptr [r12 + 0x100]
    r8 = v7903;

    // 0x14198dce5: mov r11, qword ptr [r12 + 0x158]
    r11 = v7971;

    // 0x14198dd26: sub rcx, r11
    rcx = t48;

    // 0x14198dd29: mov rdx, r13
    rdx = v8633;

    // 0x14198dd2c: imul rdx, rcx
    rdx = v8637;

    // 0x14198dd7d: mov rax, r8
    rax = v8569;

    // 0x14198dd80: imul rax, rsi
    rax = t49;

    // 0x14198dd8b: mov rsi, qword ptr [r9 + 0x30]
    rsi = v6817;

    // 0x14198dd8f: add rsi, rax
    rsi = t50;

    // 0x14198dd99: add rax, qword ptr [r9 + 0x120]
    rax = t51;

    // 0x14198dda7: mov rax, qword ptr [r9]
    rax = v6398;

    // 0x14198ddb1: mov rax, qword ptr [r9 + 8]
    rax = v6671;

    // 0x14198ddb9: mov rax, qword ptr [r9 + 0x48]
    rax = v6942;

    // 0x14198ddc1: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x14198ddc9: mov r15, qword ptr [r9 + 0x88]
    r15 = v7087;

    // 0x14198ddd0: mov rax, qword ptr [r9 + 0xa8]
    rax = v2315;

    // 0x14198dddb: mov r14, qword ptr [r9 + 0xc0]
    r14 = v2390;

    // 0x14198dde2: mov rsi, qword ptr [r9 + 0xe8]
    rsi = v7359;

    // 0x14198ddf0: mov rax, qword ptr [r9 + 0xf0]
    rax = v7744;

    // 0x14198de1a: mov rsi, qword ptr [r9 + 0x170]
    rsi = v8051;

    // 0x14198de55: lea rdx, [rsi + rcx]
    rdx = t52;

    // 0x14198de59: imul rdx, r13
    rdx = v8965;

    // 0x14198de5d: lea r8, [rdi + r11]
    r8 = t53;

    // 0x14198de8e: lea rdx, [r8 + rcx]
    rdx = t54;

    // 0x14198de92: imul rdx, r13
    rdx = v9021;

    // 0x14198de96: lea r10, [r9 + r11]
    r10 = t55;

    // 0x14198de9a: mov rax, r11
    rax = v8582;

    // 0x14198dece: add rcx, r10
    rcx = t56;

    // 0x14198ded1: imul rcx, r13
    rcx = v9090;

    // 0x14198dee4: lea rbx, [r11 + rax]
    rbx = t57;

    // 0x14198def2: mov rdx, rbx
    rdx = v9128;

    // 0x14198def5: sub rdx, r15
    rdx = t58;

    // 0x14198def8: mov rcx, r13
    rcx = v8633;

    // 0x14198defb: imul rcx, rdx
    rcx = v9132;

    // 0x14198df05: add rsi, rdx
    rsi = t59;

    // 0x14198df08: imul rsi, r13
    rsi = v9165;

    // 0x14198df0c: add rdi, r15
    rdi = t60;

    // 0x14198df14: add r8, rdx
    r8 = t61;

    // 0x14198df17: imul r8, r13
    r8 = v9204;

    // 0x14198df1b: add r9, r15
    r9 = t62;

    // 0x14198df24: add r10, rdx
    r10 = t63;

    // 0x14198df27: imul r10, r13
    r10 = v9243;

    // 0x14198df2b: add r11, r15
    r11 = t64;

    // 0x14198df41: mov rsi, rdx
    rsi = v9132;

    // 0x14198df44: sub rsi, rcx
    rsi = t65;

    // 0x14198df51: add rdi, rsi
    rdi = t66;

    // 0x14198df54: imul rdi, r13
    rdi = v9303;

    // 0x14198df58: add rcx, r15
    rcx = t67;

    // 0x14198df5b: add rcx, rdi
    rcx = t68;

    // 0x14198df7a: mov rsi, rdx
    rsi = v9132;

    // 0x14198df7d: sub rsi, rcx
    rsi = t69;

    // 0x14198df8a: add rdi, rsi
    rdi = t70;

    // 0x14198df8d: imul rdi, r13
    rdi = v9373;

    // 0x14198df91: add rcx, r15
    rcx = t71;

    // 0x14198df94: add rcx, rdi
    rcx = t72;

    // 0x14198dfa4: mov rsi, rdx
    rsi = v9132;

    // 0x14198dfa7: sub rsi, r10
    rsi = t73;

    // 0x14198dfb4: add rdi, rsi
    rdi = t74;

    // 0x14198dfb7: imul rdi, r13
    rdi = v9422;

    // 0x14198dfbb: add r10, r15
    r10 = t75;

    // 0x14198dfbe: add r10, rdi
    r10 = t76;

    // 0x14198dfce: sub rdx, rax
    rdx = t77;

    // 0x14198dfdb: add rsi, rdx
    rsi = t78;

    // 0x14198dfde: imul rsi, r13
    rsi = v9469;

    // 0x14198dfe2: add rax, r15
    rax = t79;

    // 0x14198dfe5: add rax, rsi
    rax = t80;

    // 0x14198dff9: mov r9, rbx
    r9 = v9128;

    // 0x14198dffc: mov rdx, rbx
    rdx = v9128;

    // 0x14198e04d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8603;

    // 0x14198e051: or rdx, rdi
    rdx = v9613;

    // 0x14198e054: mov rbx, rdi
    rbx = v9613;

    // 0x14198e05e: add r8, rdx
    r8 = v9630;

    // 0x14198e072: mov rsi, r14
    rsi = v8850;

    // 0x14198e075: mov r14, r9
    r14 = v9517;

    // 0x14198e099: mov rdi, r15
    rdi = v8835;

    // 0x14198e09c: and rdi, rsi
    rdi = t81;

    // 0x14198e09f: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8865;

    // 0x14198e0a6: lea rax, [r9 + r15]
    rax = v8835;

    // 0x14198e0aa: and rax, rsi
    rax = t82;

    // 0x14198e0b4: imul rdx, r13
    rdx = v9688;

    // 0x14198e0b8: shr r15, 0x25
    r15 = t83;

    // 0x14198e0bc: mov r8, r9
    r8 = v9718;

    // 0x14198e0bf: mov r11, r9
    r11 = v9718;

    // 0x14198e0c9: adc r8d, r15d
    r8 = t84;

    // 0x14198e0db: shl r8, 0x25
    r8 = t85;

    // 0x14198e0df: sub rax, r14
    rax = t86;

    // 0x14198e0e2: mov r15, r14
    r15 = v9668;

    // 0x14198e0e5: add rax, r8
    rax = t87;

    // 0x14198e0e8: sub rax, rdx
    rax = t88;

    // 0x14198e0ef: add rax, rdx
    rax = v9740;

    // 0x14198e0f2: mov r8, rax
    r8 = v9837;

    // 0x14198e108: mov rax, qword ptr [rbp - 0x10]
    rax = v8837;

    // 0x14198e12c: imul rdx, r13
    rdx = v9895;

    // 0x14198e16e: add r15, rdx
    r15 = v9907;

    // 0x14198e178: sub rcx, rdx
    rcx = v9959;

    // 0x14198e188: mov r9, rax
    r9 = v10011;

    // 0x14198e1c0: mov r14, rcx
    r14 = v10071;

    // 0x14198e1c3: mov rcx, r11
    rcx = v9753;

    // 0x14198e1d4: mov rax, rcx
    rax = v10083;

    // 0x14198e1da: mov rsi, rax
    rsi = v10094;

    // 0x14198e238: mov rdi, rax
    rdi = v10201;

    // 0x14198e23b: add rdi, rsi
    rdi = v10099;

    // 0x14198e27a: mov rcx, rdi
    rcx = v10208;

    // 0x14198e281: mov rax, rdi
    rax = v10208;

    // 0x14198e284: mov r12, rdi
    r12 = v10208;

    // 0x14198e2c2: mov rbx, r12
    rbx = v10312;

    // 0x14198e35d: mov r8, qword ptr [rbp - 0x10]
    r8 = v10312;

    // 0x14198e365: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10216;

    // 0x14198e3ad: btr r15, 0x3f
    r15 = v10665;

    // 0x14198e3b2: or r15, rax
    r15 = v10805;

    // 0x14198e3bc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10034;

    // 0x14198e3c7: add rcx, qword ptr [rbp - 0x38]
    rcx = v10827;

    // 0x14198e3cb: mov rax, r15
    rax = v10807;

    // 0x14198e3eb: mov r8, rax
    r8 = v10865;

    // 0x14198e400: mov r10, qword ptr [rbp - 0x28]
    r10 = v8809;

    // 0x14198e404: mov rdi, r10
    rdi = v10881;

    // 0x14198e40e: mov rcx, rdi
    rcx = v10892;

    // 0x14198e415: mov rsi, rdi
    rsi = v10892;

    // 0x14198e41f: add r8, rdx
    r8 = v10873;

    // 0x14198e43a: mov rdi, r10
    rdi = v10881;

    // 0x14198e444: mov rcx, rdi
    rcx = v10962;

    // 0x14198e44b: mov rdx, rdi
    rdx = v10962;

    // 0x14198e476: mov r8, r10
    r8 = v10881;

    // 0x14198e480: mov rcx, r8
    rcx = v11030;

    // 0x14198e487: mov rsi, r8
    rsi = v11030;

    // 0x14198e4a5: mov r8, r10
    r8 = v10881;

    // 0x14198e4af: mov rcx, r8
    rcx = v11088;

    // 0x14198e4b6: mov r9, r8
    r9 = v11088;

    // 0x14198e4f7: mov r9, r10
    r9 = v10881;

    // 0x14198e501: mov rcx, r9
    rcx = v11180;

    // 0x14198e508: mov r8, r9
    r8 = v11180;

    // 0x14198e51c: mov r10, qword ptr [rbp - 0x18]
    r10 = v9489;

    // 0x14198e54d: mov r11, rcx
    r11 = v11259;

    // 0x14198e55a: mov r8, qword ptr [rbp - 0x20]
    r8 = v8582;

    // 0x14198e55e: mov rsi, r8
    rsi = v11267;

    // 0x14198e561: xor rsi, rdx
    rsi = t89;

    // 0x14198e564: imul rsi, rdx
    rsi = t90;

    // 0x14198e568: mov rcx, rsi
    rcx = v11278;

    // 0x14198e56b: shr rcx, 0x3c
    rcx = t91;

    // 0x14198e56f: mov rax, rsi
    rax = v11278;

    // 0x14198e572: shr rax, 0x20
    rax = t92;

    // 0x14198e576: shr rax, cl
    rax = t93;

    // 0x14198e579: xor rax, rsi
    rax = t94;

    // 0x14198e586: mov rdi, r8
    rdi = v11267;

    // 0x14198e589: xor rdi, rsi
    rdi = t95;

    // 0x14198e58c: imul rdi, rsi
    rdi = t96;

    // 0x14198e590: mov rcx, rdi
    rcx = v11325;

    // 0x14198e593: shr rcx, 0x3c
    rcx = t97;

    // 0x14198e597: mov r9, rdi
    r9 = v11325;

    // 0x14198e59a: shr r9, 0x20
    r9 = t98;

    // 0x14198e59e: shr r9, cl
    r9 = t99;

    // 0x14198e5a1: imul rax, rdx
    rax = t100;

    // 0x14198e5a5: xor r9, rdi
    r9 = t101;

    // 0x14198e5a8: imul r9, rsi
    r9 = t102;

    // 0x14198e5ac: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8633;

    // 0x14198e5b6: mov r12, qword ptr [rbp - 0x88]
    r12 = v8584;

    // 0x14198e5c0: mov rsi, r11
    rsi = v11263;

    // 0x14198e5c3: mov rdx, r11
    rdx = v11263;

    // 0x14198e5c9: mov r11, rdx
    r11 = v11386;

    // 0x14198e5dd: sub rbx, rsi
    rbx = v11407;

    // 0x14198e5e0: mov r13, rsi
    r13 = v11382;

    // 0x14198e5ea: imul rbx, rcx
    rbx = v11409;

    // 0x14198e5ee: xor r9, rax
    r9 = t103;

    // 0x14198e602: setne sil
    rsi = t104;

    // 0x14198e60a: sete dl
    rdx = t105;

    // 0x14198e60d: mov r9, rdx
    r9 = v11480;

    // 0x14198e621: mov rsi, r8
    rsi = v11267;

    // 0x14198e624: xor rsi, rdx
    rsi = t106;

    // 0x14198e627: imul rsi, rdx
    rsi = t107;

    // 0x14198e62b: mov rcx, rsi
    rcx = v11506;

    // 0x14198e62e: shr rcx, 0x3c
    rcx = t108;

    // 0x14198e632: mov rdi, rsi
    rdi = v11506;

    // 0x14198e635: shr rdi, 0x20
    rdi = t109;

    // 0x14198e639: shr rdi, cl
    rdi = t110;

    // 0x14198e63c: xor rdi, rsi
    rdi = t111;

    // 0x14198e63f: imul rdi, rdx
    rdi = t112;

    // 0x14198e643: xor rdi, rax
    rdi = t113;

    // 0x14198e655: setne dl
    rdx = t114;

    // 0x14198e65f: sete r14b
    r14 = t115;

    // 0x14198e671: mov rsi, r8
    rsi = v11267;

    // 0x14198e674: mov r15, r8
    r15 = v11267;

    // 0x14198e677: xor rsi, rdx
    rsi = t116;

    // 0x14198e67a: imul rsi, rdx
    rsi = t117;

    // 0x14198e67e: mov rcx, rsi
    rcx = v11602;

    // 0x14198e681: shr rcx, 0x3c
    rcx = t118;

    // 0x14198e685: mov rdi, rsi
    rdi = v11602;

    // 0x14198e688: shr rdi, 0x20
    rdi = t119;

    // 0x14198e68c: shr rdi, cl
    rdi = t120;

    // 0x14198e68f: xor rdi, rsi
    rdi = t121;

    // 0x14198e692: imul rdi, rdx
    rdi = t122;

    // 0x14198e696: mov edx, r9d
    rdx = t123;

    // 0x14198e699: and dl, r14b
    rdx = t124;

    // 0x14198e69c: and dl, r10b
    rdx = t125;

    // 0x14198e69f: xor rdi, rax
    rdi = t126;

    // 0x14198e6b4: setne r8b
    r8 = t127;

    // 0x14198e6bf: sete sil
    rsi = t128;

    // 0x14198e6c3: mov r8d, esi
    r8 = t129;

    // 0x14198e6d6: mov rdi, r15
    rdi = v11593;

    // 0x14198e6d9: xor rdi, rsi
    rdi = t130;

    // 0x14198e6dc: imul rdi, rsi
    rdi = t131;

    // 0x14198e6e0: mov rcx, rdi
    rcx = v11726;

    // 0x14198e6e3: shr rcx, 0x3c
    rcx = t132;

    // 0x14198e6e7: mov r9, rdi
    r9 = v11726;

    // 0x14198e6ea: shr r9, 0x20
    r9 = t133;

    // 0x14198e6ee: shr r9, cl
    r9 = t134;

    // 0x14198e6f1: xor r9, rdi
    r9 = t135;

    // 0x14198e6f4: imul r9, rsi
    r9 = t136;

    // 0x14198e6f8: xor r9, rax
    r9 = t137;

    // 0x14198e702: mov rax, r11
    rax = v11394;

    // 0x14198e712: add rcx, r9
    rcx = t138;

    // 0x14198e715: add rcx, rax
    rcx = t139;

    // 0x14198e718: mov r14, rcx
    r14 = v11804;

    // 0x14198e725: mov r11, qword ptr [rbp - 0xb8]
    r11 = v8904;

    // 0x14198e72c: mov rdi, r11
    rdi = v11816;

    // 0x14198e72f: xor rdi, rsi
    rdi = t140;

    // 0x14198e732: imul rdi, rsi
    rdi = t141;

    // 0x14198e736: mov rcx, rdi
    rcx = v11827;

    // 0x14198e739: shr rcx, 0x3c
    rcx = t142;

    // 0x14198e73d: mov rax, rdi
    rax = v11827;

    // 0x14198e740: shr rax, 0x20
    rax = t143;

    // 0x14198e744: shr rax, cl
    rax = t144;

    // 0x14198e747: xor rax, rdi
    rax = t145;

    // 0x14198e754: mov r10, r11
    r10 = v11816;

    // 0x14198e757: xor r10, r9
    r10 = t146;

    // 0x14198e75a: imul r10, r9
    r10 = t147;

    // 0x14198e75e: mov rcx, r10
    rcx = v11874;

    // 0x14198e761: shr rcx, 0x3c
    rcx = t148;

    // 0x14198e765: mov rdi, r10
    rdi = v11874;

    // 0x14198e768: shr rdi, 0x20
    rdi = t149;

    // 0x14198e76c: shr rdi, cl
    rdi = t150;

    // 0x14198e76f: imul rax, rsi
    rax = t151;

    // 0x14198e773: xor rdi, r10
    rdi = t152;

    // 0x14198e776: imul rdi, r9
    rdi = t153;

    // 0x14198e77a: xor rdi, rax
    rdi = t154;

    // 0x14198e787: mov r9, r11
    r9 = v11816;

    // 0x14198e78a: xor r9, rsi
    r9 = t155;

    // 0x14198e78d: imul r9, rsi
    r9 = t156;

    // 0x14198e791: mov rcx, r9
    rcx = v11936;

    // 0x14198e794: shr rcx, 0x3c
    rcx = t157;

    // 0x14198e798: mov r10, r9
    r10 = v11936;

    // 0x14198e79b: shr r10, 0x20
    r10 = t158;

    // 0x14198e79f: shr r10, cl
    r10 = t159;

    // 0x14198e7ac: xor rcx, rdi
    rcx = t160;

    // 0x14198e7af: xor r10, r9
    r10 = t161;

    // 0x14198e7b2: imul r10, rsi
    r10 = t162;

    // 0x14198e7b6: xor r10, rax
    r10 = t163;

    // 0x14198e7c3: xor rsi, r10
    rsi = t164;

    // 0x14198e7c6: mov r9, rsi
    r9 = v11994;

    // 0x14198e7c9: movzx edx, dl
    rdx = t165;

    // 0x14198e7cc: and edx, r8d
    rdx = t166;

    // 0x14198e7d3: mov rsi, r14
    rsi = v11812;

    // 0x14198e7d6: imul rsi, rdx
    rsi = t167;

    // 0x14198e7e4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v9624;

    // 0x14198e7ee: lea r15, [rbx + rsi]
    r15 = t168;

    // 0x14198e7f2: mov r8, r13
    r8 = v11417;

    // 0x14198e7fc: lea rdi, [r15 + r13]
    rdi = v12054;

    // 0x14198e80e: sub r13, rdi
    r13 = t169;

    // 0x14198e81c: or r9, rcx
    r9 = t170;

    // 0x14198e826: sete dl
    rdx = t171;

    // 0x14198e833: mov r10, r11
    r10 = v11816;

    // 0x14198e836: mov rsi, r11
    rsi = v11816;

    // 0x14198e839: xor r10, r9
    r10 = t172;

    // 0x14198e83c: imul r10, r9
    r10 = t173;

    // 0x14198e840: mov rcx, r10
    rcx = v12142;

    // 0x14198e843: shr rcx, 0x3c
    rcx = t174;

    // 0x14198e847: mov r11, r10
    r11 = v12142;

    // 0x14198e84a: shr r11, 0x20
    r11 = t175;

    // 0x14198e84e: shr r11, cl
    r11 = t176;

    // 0x14198e851: xor r11, r10
    r11 = t177;

    // 0x14198e854: imul r11, r9
    r11 = t178;

    // 0x14198e85b: xor r11, rax
    r11 = t179;

    // 0x14198e86a: xor r9, r11
    r9 = t180;

    // 0x14198e874: sete cl
    rcx = t181;

    // 0x14198e877: mov r11, rcx
    r11 = v12223;

    // 0x14198e884: mov r10, rsi
    r10 = v12133;

    // 0x14198e887: xor r10, r9
    r10 = t182;

    // 0x14198e88a: imul r10, r9
    r10 = t183;

    // 0x14198e88e: mov rcx, r10
    rcx = v12238;

    // 0x14198e891: shr rcx, 0x3c
    rcx = t184;

    // 0x14198e895: mov rsi, r10
    rsi = v12238;

    // 0x14198e898: shr rsi, 0x20
    rsi = t185;

    // 0x14198e89c: shr rsi, cl
    rsi = t186;

    // 0x14198e8a9: xor rsi, r10
    rsi = t187;

    // 0x14198e8ac: imul rsi, r9
    rsi = t188;

    // 0x14198e8b0: xor rsi, rax
    rsi = t189;

    // 0x14198e8b3: sub rsi, r8
    rsi = v12298;

    // 0x14198e8bd: mov rax, rsi
    rax = v12305;

    // 0x14198e8c0: sub rax, r15
    rax = t190;

    // 0x14198e8c3: sub rax, r13
    rax = v12326;

    // 0x14198e8d0: add r14, rax
    r14 = t191;

    // 0x14198e8d7: add rdi, r13
    rdi = v12069;

    // 0x14198e8da: add rdi, r14
    rdi = v12356;

    // 0x14198e8e7: sub rdx, rdi
    rdx = t192;

    // 0x14198e8f4: mov r9, qword ptr [rbp - 0x20]
    r9 = v8582;

    // 0x14198e8f8: mov r10, r9
    r10 = v12384;

    // 0x14198e8fb: xor r10, rdi
    r10 = t193;

    // 0x14198e8fe: imul r10, rdi
    r10 = t194;

    // 0x14198e902: mov rcx, r10
    rcx = v12395;

    // 0x14198e905: shr rcx, 0x3c
    rcx = t195;

    // 0x14198e909: mov rax, r10
    rax = v12395;

    // 0x14198e90c: shr rax, 0x20
    rax = t196;

    // 0x14198e910: shr rax, cl
    rax = t197;

    // 0x14198e91d: mov r15, r9
    r15 = v12384;

    // 0x14198e920: mov r8, r9
    r8 = v12384;

    // 0x14198e923: xor r15, r11
    r15 = t198;

    // 0x14198e926: imul r15, r11
    r15 = t199;

    // 0x14198e92a: mov rcx, r15
    rcx = v12437;

    // 0x14198e92d: shr rcx, 0x3c
    rcx = t200;

    // 0x14198e931: mov r9, r15
    r9 = v12437;

    // 0x14198e934: shr r9, 0x20
    r9 = t201;

    // 0x14198e938: shr r9, cl
    r9 = t202;

    // 0x14198e93b: xor rax, r10
    rax = t203;

    // 0x14198e93e: imul rax, rdi
    rax = t204;

    // 0x14198e942: xor r9, r15
    r9 = t205;

    // 0x14198e945: imul r9, r11
    r9 = t206;

    // 0x14198e949: xor rax, r9
    rax = t207;

    // 0x14198e956: xor rdi, rax
    rdi = t208;

    // 0x14198e963: mov r10, r8
    r10 = v12428;

    // 0x14198e966: xor r10, rax
    r10 = t209;

    // 0x14198e969: imul r10, rax
    r10 = t210;

    // 0x14198e96d: mov rcx, r10
    rcx = v12515;

    // 0x14198e970: shr rcx, 0x3c
    rcx = t211;

    // 0x14198e974: mov r11, r10
    r11 = v12515;

    // 0x14198e977: shr r11, 0x20
    r11 = t212;

    // 0x14198e97b: shr r11, cl
    r11 = t213;

    // 0x14198e97e: xor r11, r10
    r11 = t214;

    // 0x14198e981: imul r11, rax
    r11 = t215;

    // 0x14198e985: xor r11, r9
    r11 = t216;

    // 0x14198e992: xor rax, r11
    rax = t217;

    // 0x14198e995: mov rsi, r12
    rsi = v11373;

    // 0x14198e9a2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9864;

    // 0x14198e9b7: or rax, rdi
    rax = t218;

    // 0x14198e9ba: sete al
    rax = t219;

    // 0x14198e9c7: mov r10, r8
    r10 = v12428;

    // 0x14198e9ca: xor r10, rdi
    r10 = t220;

    // 0x14198e9cd: imul r10, rdi
    r10 = t221;

    // 0x14198e9d1: mov rcx, r10
    rcx = v12634;

    // 0x14198e9d4: shr rcx, 0x3c
    rcx = t222;

    // 0x14198e9d8: mov r11, r10
    r11 = v12634;

    // 0x14198e9db: shr r11, 0x20
    r11 = t223;

    // 0x14198e9df: shr r11, cl
    r11 = t224;

    // 0x14198e9e2: xor r11, r10
    r11 = t225;

    // 0x14198e9e5: imul r11, rdi
    r11 = t226;

    // 0x14198e9e9: and al, sil
    rax = t227;

    // 0x14198e9ec: xor r11, r9
    r11 = t228;

    // 0x14198ea06: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9638;

    // 0x14198ea13: sete cl
    rcx = t229;

    // 0x14198ea1b: mov rsi, rcx
    rsi = v12710;

    // 0x14198ea28: mov rdi, r8
    rdi = v12428;

    // 0x14198ea2b: xor rdi, rax
    rdi = t230;

    // 0x14198ea2e: imul rdi, rax
    rdi = t231;

    // 0x14198ea32: mov rcx, rdi
    rcx = v12730;

    // 0x14198ea35: shr rcx, 0x3c
    rcx = t232;

    // 0x14198ea39: mov r12, rdi
    r12 = v12730;

    // 0x14198ea3c: shr r12, 0x20
    r12 = t233;

    // 0x14198ea40: shr r12, cl
    r12 = t234;

    // 0x14198ea43: xor r12, rdi
    r12 = t235;

    // 0x14198ea46: imul r12, rax
    r12 = t236;

    // 0x14198ea4a: xor r12, r9
    r12 = t237;

    // 0x14198ea4d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v11417;

    // 0x14198ea54: sub r12, rdi
    r12 = v12770;

    // 0x14198ea57: mov rax, r12
    rax = v12779;

    // 0x14198ea5a: sub rax, qword ptr [rbp - 0x60]
    rax = t238;

    // 0x14198ea5e: sub rax, r13
    rax = v12789;

    // 0x14198ea61: sub rax, rdx
    rax = v12797;

    // 0x14198ea64: sub rax, r14
    rax = v12805;

    // 0x14198ea71: add rcx, rax
    rcx = t239;

    // 0x14198ea74: mov rax, qword ptr [rbp - 0xe0]
    rax = v8783;

    // 0x14198ea7b: add rax, rdi
    rax = v12831;

    // 0x14198ea85: add rbx, qword ptr [rbp - 0xf0]
    rbx = t240;

    // 0x14198ea8c: add rbx, r13
    rbx = v12860;

    // 0x14198ea8f: add rbx, r14
    rbx = v12868;

    // 0x14198ea92: add rbx, rdx
    rbx = v12876;

    // 0x14198ea9f: add rax, rbx
    rax = t241;

    // 0x14198eaa2: mov r8, rsi
    r8 = v12717;

    // 0x14198eab0: add rax, rcx
    rax = v12894;

    // 0x14198eac1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8796;

    // 0x14198eac5: imul rsi, rcx
    rsi = t242;

    // 0x14198ead3: mov rax, rcx
    rax = v12940;

    // 0x14198ead6: imul rax, rdx
    rax = t243;

    // 0x14198eadd: imul rdx, rcx
    rdx = t244;

    // 0x14198eae1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8584;

    // 0x14198eaee: mov rdi, r11
    rdi = v12702;

    // 0x14198eaf4: add rdi, rax
    rdi = v12950;

    // 0x14198eaf7: imul rdi, qword ptr [rbp - 0x28]
    rdi = v12991;

    // 0x14198eafc: add rsi, rdi
    rsi = t245;

    // 0x14198eaff: sub rdx, rdi
    rdx = t246;

    // 0x14198eb02: sub rax, rdi
    rax = t247;

    // 0x14198eb05: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8822;

    // 0x14198eb09: add rcx, rax
    rcx = t248;

    // 0x14198eb0c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10312;

    // 0x14198eb10: add rdi, rax
    rdi = v13019;

    // 0x14198eb13: imul rdx, qword ptr [rbp - 0x18]
    rdx = t249;

    // 0x14198eb18: add rsi, rdx
    rsi = t250;

    // 0x14198eb1b: mov rax, rcx
    rax = v13029;

    // 0x14198eb1e: sub rax, rdx
    rax = t251;

    // 0x14198eb21: mov rcx, rdi
    rcx = v13039;

    // 0x14198eb24: sub rcx, rdx
    rcx = t252;

    // 0x14198eb27: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12269;

    // 0x14198eb2b: mov r15, rdi
    r15 = v13079;

    // 0x14198eb2e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12092;

    // 0x14198eb32: or r15, rdx
    r15 = v13083;

    // 0x14198eb39: add rsi, rax
    rsi = v13051;

    // 0x14198eb3c: sub rcx, rax
    rcx = v13071;

    // 0x14198eb3f: mov rax, r8
    rax = v12902;

    // 0x14198eb42: or rax, qword ptr [rbp - 0x50]
    rax = v12597;

    // 0x14198eb4a: mov r14, rax
    r14 = v13114;

    // 0x14198eb51: add rcx, rsi
    rcx = v13096;

    // 0x14198eb58: mov rsi, qword ptr [rbp - 0x100]
    rsi = v11690;

    // 0x14198eb5f: mov r13d, esi
    r13 = t253;

    // 0x14198eb62: mov rax, qword ptr [rbp - 0x108]
    rax = v11570;

    // 0x14198eb69: or r13b, al
    r13 = t254;

    // 0x14198eb6c: mov r8, qword ptr [rbp - 0x58]
    r8 = v8603;

    // 0x14198eb70: or rsi, r8
    rsi = v13157;

    // 0x14198eb73: or rsi, rax
    rsi = t255;

    // 0x14198eb76: or r14, rdx
    r14 = v13083;

    // 0x14198eb79: mov r10, qword ptr [rbp - 0x68]
    r10 = v11467;

    // 0x14198eb7d: or rsi, r10
    rsi = t256;

    // 0x14198eb80: or rsi, rdi
    rsi = v13196;

    // 0x14198eb83: mov rcx, rdi
    rcx = v13079;

    // 0x14198eb86: or rsi, r14
    rsi = v13203;

    // 0x14198eb93: imul rax, rsi
    rax = t257;

    // 0x14198eba1: add rdx, rax
    rdx = t258;

    // 0x14198eba4: imul rdx, qword ptr [rbp - 0x70]
    rdx = t259;

    // 0x14198ebad: mov rdx, r11
    rdx = v12702;

    // 0x14198ebb0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8582;

    // 0x14198ebb4: or rdx, rdi
    rdx = v13252;

    // 0x14198ebb7: lea rsi, [r11 + rdi]
    rsi = v13252;

    // 0x14198ebbb: mov r9, rsi
    r9 = v13261;

    // 0x14198ebc1: mov edx, r10d
    rdx = t260;

    // 0x14198ebc4: mov rax, r8
    rax = v13171;

    // 0x14198ebc7: or dl, al
    rdx = t261;

    // 0x14198ebcb: or dl, r13b
    rdx = t262;

    // 0x14198ebd1: and dl, bl
    rdx = t263;

    // 0x14198ebe1: imul r8, qword ptr [rbp - 0xd8]
    r8 = t264;

    // 0x14198ebed: mov rax, r14
    rax = v13187;

    // 0x14198ebf0: or rax, rcx
    rax = v13210;

    // 0x14198ebf7: movzx r14d, dl
    r14 = t265;

    // 0x14198ebff: or r14, rax
    r14 = v13349;

    // 0x14198ec02: mov rax, qword ptr [rbp - 0x98]
    rax = v8745;

    // 0x14198ec09: imul rax, r14
    rax = t266;

    // 0x14198ec0d: add rax, r8
    rax = t267;

    // 0x14198ec21: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8852;

    // 0x14198ec28: imul rdx, r8
    rdx = t268;

    // 0x14198ec36: imul r8, r10
    r8 = t269;

    // 0x14198ec44: mov rcx, rdi
    rcx = v13252;

    // 0x14198ec47: and rcx, rbx
    rcx = t270;

    // 0x14198ec4a: and r9, rbx
    r9 = t271;

    // 0x14198ec51: shr rdi, 0x26
    rdi = t272;

    // 0x14198ec58: or eax, edi
    rax = t273;

    // 0x14198ec5d: adc r11d, edi
    r11 = t274;

    // 0x14198ec66: sbb r11d, eax
    r11 = t275;

    // 0x14198ec69: shl r11, 0x26
    r11 = t276;

    // 0x14198ec6d: or r11, rsi
    r11 = v13491;

    // 0x14198ec7a: imul rax, r11
    rax = t277;

    // 0x14198ec7e: lea rcx, [r11 + r8]
    rcx = t278;

    // 0x14198ec82: add rax, r8
    rax = t279;

    // 0x14198ec88: imul r10, qword ptr [rbp - 0xc8]
    r10 = t280;

    // 0x14198ec90: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11419;

    // 0x14198ec94: imul rcx, rsi
    rcx = v13511;

    // 0x14198ec98: add rdx, rcx
    rdx = t281;

    // 0x14198ec9b: sub rax, rcx
    rax = t282;

    // 0x14198ec9e: sub r10, rcx
    r10 = t283;

    // 0x14198eca1: mov r9, qword ptr [rbp - 0x18]
    r9 = v12008;

    // 0x14198eca5: imul rax, r9
    rax = t284;

    // 0x14198eca9: add rdx, rax
    rdx = t285;

    // 0x14198ecac: sub r10, rax
    r10 = t286;

    // 0x14198ecaf: mov r11, qword ptr [rbp - 0x68]
    r11 = v13329;

    // 0x14198ecb7: add r10, rdx
    r10 = v13568;

    // 0x14198ecba: mov rdx, rsi
    rdx = v13532;

    // 0x14198ecbd: mov r8, rsi
    r8 = v13532;

    // 0x14198ecc0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8865;

    // 0x14198ece7: add rax, rsi
    rax = v13602;

    // 0x14198ecf8: add rdx, rcx
    rdx = v13616;

    // 0x14198ecff: add rax, rdx
    rax = v13642;

    // 0x14198ed02: sub rcx, rdx
    rcx = v13616;

    // 0x14198ed09: add rax, r15
    rax = v13662;

    // 0x14198ed0c: add r15, rsi
    r15 = v13602;

    // 0x14198ed0f: sub rcx, r15
    rcx = v13654;

    // 0x14198ed12: add rcx, qword ptr [rbp - 0x140]
    rcx = v10807;

    // 0x14198ed1e: add rcx, rax
    rcx = v13666;

    // 0x14198ed21: mov rax, r8
    rax = v13600;

    // 0x14198ed24: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8569;

    // 0x14198ed2b: imul rax, rsi
    rax = v13712;

    // 0x14198ed2f: imul r13, rax
    r13 = t287;

    // 0x14198ed33: add r13, rsi
    r13 = t288;

    // 0x14198ed40: imul rdx, rsi
    rdx = t289;

    // 0x14198ed51: imul rsi, rax
    rsi = t290;

    // 0x14198ed55: add rdx, rsi
    rdx = t291;

    // 0x14198ed58: imul rdx, r9
    rdx = t292;

    // 0x14198ed5c: add r13, rdx
    r13 = t293;

    // 0x14198ed5f: sub rsi, rdx
    rsi = t294;

    // 0x14198ed66: add rsi, r13
    rsi = v13761;

    // 0x14198ed6d: imul r14, qword ptr [rbp - 0x188]
    r14 = t295;

    // 0x14198ed75: add r14, qword ptr [rbp - 0x70]
    r14 = t296;

    // 0x14198ed79: mov rsi, qword ptr [rbp - 0x178]
    rsi = v8891;

    // 0x14198ed91: mov r8, qword ptr [rbp - 0x180]
    r8 = v8878;

    // 0x14198edab: mov rax, qword ptr [rbp - 0x160]
    rax = v10107;

    // 0x14198edb2: mov rsi, qword ptr [rbp - 0x158]
    rsi = v10145;

    // 0x14198edbd: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8633;

    // 0x14198edc4: mov rax, qword ptr [rbp - 0xa8]
    rax = v9624;

    // 0x14198edd6: mov r11, qword ptr [rbp - 0x88]
    r11 = v8584;

    // 0x14198ede2: mov rax, qword ptr [rbp - 0x90]
    rax = v9864;

    // 0x14198edee: mov r11, rax
    r11 = v13898;

    // 0x14198edf1: mov eax, dword ptr [rbp - 0x9c]
    rax = t297;

    // 0x14198edf7: and al, byte ptr [rbp - 1]
    rax = t298;

    // 0x14198edfa: and al, r9b
    rax = t299;

    // 0x14198edfd: movzx ebx, al
    rbx = t300;

    // 0x14198ee00: mov rax, qword ptr [rbp - 0x128]
    rax = v11480;

    // 0x14198ee07: and eax, ebx
    rax = t301;

    // 0x14198ee09: or eax, r11d
    rax = t302;

    // 0x14198ee0c: mov r13, qword ptr [rbp - 0xf8]
    r13 = v12717;

    // 0x14198ee13: or eax, r13d
    rax = t302;

    // 0x14198ee16: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12269;

    // 0x14198ee1a: or eax, edi
    rax = t302;

    // 0x14198ee1c: imul r8, rax
    r8 = t303;

    // 0x14198ee20: mul rdx
    rax = t304;
    rdx = t305;

    // 0x14198ee23: add rdx, r8
    rdx = t306;

    // 0x14198ee26: add rax, qword ptr [rbp - 0x198]
    rax = t307;

    // 0x14198ee2d: adc rdx, qword ptr [rbp - 0x1a0]
    rdx = t308;

    // 0x14198ee34: mov r8, qword ptr [rbp - 0x170]
    r8 = v9982;

    // 0x14198ee3b: mov r9, qword ptr [rbp - 0x168]
    r9 = v10160;

    // 0x14198ee42: mov r11, qword ptr [rbp - 0x148]
    r11 = v10921;

    // 0x14198ee4d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8904;

    // 0x14198ee54: sub r8, rsi
    r8 = v14014;

    // 0x14198ee57: mov bl, byte ptr [rbp - 2]
    rbx = t309;

    // 0x14198ee61: mov r9, qword ptr [rbp - 0x110]
    r9 = v12205;

    // 0x14198ee68: or r9, qword ptr [rbp - 0x120]
    r9 = t310;

    // 0x14198ee6f: mov r9, qword ptr [rbp - 0x150]
    r9 = v8567;

    // 0x14198ee76: mov r11, qword ptr [rbp - 0x40]
    r11 = v12919;

    // 0x14198ee7d: mov r11, qword ptr [rbp - 0x80]
    r11 = v13138;

    // 0x14198ee85: mov r11, qword ptr [rbp - 0x98]
    r11 = v13375;

    // 0x14198ee90: mov r11, qword ptr [rbp - 0x78]
    r11 = v13235;

    // 0x14198eea9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13781;

    // 0x14198eec9: setne al
    rax = t311;

    // 0x14198eecc: or al, bl
    rax = t312;

    // 0x14198eece: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13349;

    // 0x14198eed2: and cl, r15b
    rcx = t313;

    // 0x14198eed5: movzx ecx, cl
    rcx = t314;

    // 0x14198eed8: movzx eax, al
    rax = t315;

    // 0x14198eedb: and eax, ecx
    rax = t316;

    // 0x14198eedd: or rax, qword ptr [rbp - 0x10]
    rax = v14193;

    // 0x14198eee1: imul rax, r8
    rax = t317;

    // 0x14198eee5: add rax, rsi
    rax = v14207;

    // 0x14198eeef: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8783;

    // 0x14198eef6: mov rcx, qword ptr [rbp - 0x130]
    rcx = v11386;

    // 0x14198ef0d: mov r10, qword ptr [rbp - 0x18]
    r10 = v12008;

    // 0x14198ef11: imul rax, r10
    rax = t318;

    // 0x14198ef15: mov rdx, qword ptr [rbp - 0x118]
    rdx = v12305;

    // 0x14198ef1c: sub rdx, rax
    rdx = t319;

    // 0x14198ef29: add rcx, rdx
    rcx = t320;

    // 0x14198ef30: sub r12, rax
    r12 = t321;

    // 0x14198ef33: sub r12, rcx
    r12 = v14282;

    // 0x14198ef40: add rdx, r12
    rdx = t322;

    // 0x14198ef43: add rax, qword ptr [rbp - 0x60]
    rax = t323;

    // 0x14198ef47: add rax, rcx
    rax = v14308;

    // 0x14198ef54: add rcx, rax
    rcx = t324;

    // 0x14198ef5b: add rcx, rdx
    rcx = v14326;

    // 0x14198ef72: add rax, qword ptr [rbp - 0x138]
    rax = t325;

    // 0x14198ef8a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11419;

    // 0x14198ef8e: imul rax, rcx
    rax = v14386;

    // 0x14198efa3: imul r8, rcx
    r8 = v14396;

    // 0x14198efb4: imul rcx, r10
    rcx = t326;

    // 0x14198efb8: sub r8, rcx
    r8 = t327;

    // 0x14198efc5: add rdx, r8
    rdx = t328;

    // 0x14198efcd: sub r8, rdx
    r8 = v14422;

    // 0x14198efda: add rsi, r8
    rsi = t329;

    // 0x14198efe1: sub r8, rsi
    r8 = v14444;

    // 0x14198efee: add rdi, r8
    rdi = t330;

    // 0x14198eff6: sub r8, rdi
    r8 = v14466;

    // 0x14198eff9: mov r10, r8
    r10 = v14488;

    // 0x14198f006: add r8, r10
    r8 = t331;

    // 0x14198f014: add rax, rcx
    rax = t332;

    // 0x14198f017: add rax, rdx
    rax = v14520;

    // 0x14198f01a: add rax, rsi
    rax = v14528;

    // 0x14198f01d: add rax, rdi
    rax = v14536;

    // 0x14198f020: add rax, r8
    rax = v14544;

    // 0x14198f02d: add rcx, rax
    rcx = t333;

    // 0x14198f030: add rcx, qword ptr [rbp - 0x40]
    rcx = t334;

    // 0x14198f034: mov r12, r9
    r12 = v14044;

    // 0x14198f03e: pop rbp
    rbp = v8540;

    // 0x14045de8c: mov rsp, r12
    rsp = v14578;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14059;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14072;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6942;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14085;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13590;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13702;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7808;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14120;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13804;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7971;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t335;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14211;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14612;

    // 0x14014ff7b: mov rax, rcx
    rax = v14606;

    // 0x14014ff88: mov r10, rsi
    r10 = v14741;

    // 0x14014ff8b: imul r10, r8
    r10 = t336;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14749;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t337;

    // 0x14014ff96: mov rcx, r10
    rcx = v14749;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t338;

    // 0x14014ff9d: shr rbx, cl
    rbx = t339;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14663;

    // 0x14014ffa3: xor rbx, r10
    rbx = t340;

    // 0x14014ffa6: imul rbx, r8
    rbx = t341;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t342;

    // 0x14014ffad: shl rax, 0x30
    rax = t343;

    // 0x14014ffb1: or rax, r9
    rax = t344;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t345;

    // 0x14014ffc9: neg rcx
    rcx = t346;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t347;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t348;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t349;

    // 0x14014fff8: imul rdx, rbx
    rdx = t350;

    // 0x140150003: sub r9, rdx
    r9 = t351;

    // 0x140150006: mov rdx, rax
    rdx = v14805;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t352;
    *(uint8_t*)0x7fff001fee4e = t353;
    *(uint8_t*)0x7fff001fee4d = t354;
    *(uint8_t*)0x7fff001fee4c = t355;
    *(uint8_t*)0x7fff001fee4b = t356;
    *(uint8_t*)0x7fff001fee4a = t357;
    *(uint8_t*)0x7fff001fee49 = t358;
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
    *(uint8_t*)0x7fff001fee77 = t359;
    *(uint8_t*)0x7fff001fee76 = t360;
    *(uint8_t*)0x7fff001fee75 = t361;
    *(uint8_t*)0x7fff001fee74 = t362;
    *(uint8_t*)0x7fff001fee73 = t363;
    *(uint8_t*)0x7fff001fee72 = t364;
    *(uint8_t*)0x7fff001fee71 = t365;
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
    *(uint8_t*)0x7fff001fee97 = t366;
    *(uint8_t*)0x7fff001fee96 = t367;
    *(uint8_t*)0x7fff001fee95 = t368;
    *(uint8_t*)0x7fff001fee94 = t369;
    *(uint8_t*)0x7fff001fee93 = t370;
    *(uint8_t*)0x7fff001fee92 = t371;
    *(uint8_t*)0x7fff001fee91 = t372;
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
    *(uint8_t*)0x7fff001feecf = t373;
    *(uint8_t*)0x7fff001feece = t374;
    *(uint8_t*)0x7fff001feecd = t375;
    *(uint8_t*)0x7fff001feecc = t376;
    *(uint8_t*)0x7fff001feecb = t377;
    *(uint8_t*)0x7fff001feeca = t378;
    *(uint8_t*)0x7fff001feec9 = t379;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t387;
    *(uint8_t*)0x7fff001fef2e = t388;
    *(uint8_t*)0x7fff001fef2d = t389;
    *(uint8_t*)0x7fff001fef2c = t390;
    *(uint8_t*)0x7fff001fef2b = t391;
    *(uint8_t*)0x7fff001fef2a = t392;
    *(uint8_t*)0x7fff001fef29 = t393;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t394;
    *(uint8_t*)0x7fff001fef3e = t395;
    *(uint8_t*)0x7fff001fef3d = t396;
    *(uint8_t*)0x7fff001fef3c = t397;
    *(uint8_t*)0x7fff001fef3b = t398;
    *(uint8_t*)0x7fff001fef3a = t399;
    *(uint8_t*)0x7fff001fef39 = t400;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t401;
    *(uint8_t*)0x7fff001fef46 = t402;
    *(uint8_t*)0x7fff001fef45 = t403;
    *(uint8_t*)0x7fff001fef44 = t404;
    *(uint8_t*)0x7fff001fef43 = t405;
    *(uint8_t*)0x7fff001fef42 = t406;
    *(uint8_t*)0x7fff001fef41 = t407;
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
    *(uint8_t*)0x7fff001fef67 = t408;
    *(uint8_t*)0x7fff001fef66 = t409;
    *(uint8_t*)0x7fff001fef65 = t410;
    *(uint8_t*)0x7fff001fef64 = t411;
    *(uint8_t*)0x7fff001fef63 = t412;
    *(uint8_t*)0x7fff001fef62 = t413;
    *(uint8_t*)0x7fff001fef61 = t414;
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
    *(uint8_t*)0x7fff001fef97 = t415;
    *(uint8_t*)0x7fff001fef96 = t416;
    *(uint8_t*)0x7fff001fef95 = t417;
    *(uint8_t*)0x7fff001fef94 = t418;
    *(uint8_t*)0x7fff001fef93 = t419;
    *(uint8_t*)0x7fff001fef92 = t420;
    *(uint8_t*)0x7fff001fef91 = t421;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t422;
    *(uint8_t*)0x7fff001fef9e = t423;
    *(uint8_t*)0x7fff001fef9d = t424;
    *(uint8_t*)0x7fff001fef9c = t425;
    *(uint8_t*)0x7fff001fef9b = t426;
    *(uint8_t*)0x7fff001fef9a = t427;
    *(uint8_t*)0x7fff001fef99 = t428;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t429;
    *(uint8_t*)0x7fff001fefb6 = t430;
    *(uint8_t*)0x7fff001fefb5 = t431;
    *(uint8_t*)0x7fff001fefb4 = t432;
    *(uint8_t*)0x7fff001fefb3 = t433;
    *(uint8_t*)0x7fff001fefb2 = t434;
    *(uint8_t*)0x7fff001fefb1 = t435;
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

    // 0x14046325b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d04377: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d04388: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ee3da4: push rbp
    *(uint8_t*)0x7fff001fee37 = t408;
    *(uint8_t*)0x7fff001fee36 = t409;
    *(uint8_t*)0x7fff001fee35 = t410;
    *(uint8_t*)0x7fff001fee34 = t411;
    *(uint8_t*)0x7fff001fee33 = t412;
    *(uint8_t*)0x7fff001fee32 = t413;
    *(uint8_t*)0x7fff001fee31 = t414;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ee3db7: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x141ee3dd5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7509cb85303733b;

    // 0x141ee3ddb: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2826;

    // 0x141ee3dee: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb8d58fe04b878982;

    // 0x141ee3df7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x141ee3e05: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5b6d234f7cafadbd;

    // 0x141ee3e1d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7509cb85303733c;

    // 0x141ee3e30: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb8d58fe04b878981;

    // 0x141ee3e42: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5b6d234f7cafadbe;

    // 0x141ee3e5a: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v2937;

    // 0x141ee3eba: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3061;

    // 0x141ee3ee4: mov ecx, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x141ee3ee9: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v2906;

    // 0x141ee3efd: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3154;

    // 0x141ee3f21: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3194;

    // 0x141ee3f4f: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3254;

    // 0x141ee3fbe: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3192;

    // 0x141ee3fcf: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3411;

    // 0x141ee3fed: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x141ee400e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3479;

    // 0x141ee4047: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3543;

    // 0x141ee40a4: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t437;
    *(uint8_t*)0x7fff001feda6 = t438;
    *(uint8_t*)0x7fff001feda5 = t439;
    *(uint8_t*)0x7fff001feda4 = t440;
    *(uint8_t*)0x7fff001feda3 = t441;
    *(uint8_t*)0x7fff001feda2 = t442;
    *(uint8_t*)0x7fff001feda1 = t443;
    *(uint64_t*)0x7fff001feda0 = v3657;

    // 0x141ee40b5: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t444;
    *(uint8_t*)0x7fff001fecce = t445;
    *(uint8_t*)0x7fff001feccd = t446;
    *(uint8_t*)0x7fff001feccc = t447;
    *(uint8_t*)0x7fff001feccb = t448;
    *(uint8_t*)0x7fff001fecca = t449;
    *(uint8_t*)0x7fff001fecc9 = t450;
    *(uint64_t*)0x7fff001fecc8 = v3676;

    // 0x141ee40cd: mov dword ptr [rbp - 0x68], r9d
    *(uint32_t*)0x7fff001fedc8 = 0x2ca77cfe;

    // 0x141ee40d9: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee4115: cmp qword ptr [rbp - 0x20], rdi
    *(bytes<0>*)<sym> = v3543;

    // 0x141ee411c: cmp r11, rdi
    *(bytes<0>*)<sym> = v3585;

    // 0x141ee413f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee4156: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3938;

    // 0x141ee4192: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4006;

    // 0x141ee4270: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v4265;

    // 0x141ee42c7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2a0ec0f8cb0ed8;

    // 0x141ee42ca: mov qword ptr [rbp - 0x138], r14
    *(uint64_t*)0x7fff001fecf8 = v3684;

    // 0x141ee42d4: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4395;

    // 0x141ee42df: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t451;
    *(uint8_t*)0x7fff001fedde = t452;
    *(uint8_t*)0x7fff001feddd = t453;
    *(uint8_t*)0x7fff001feddc = t454;
    *(uint8_t*)0x7fff001feddb = t455;
    *(uint8_t*)0x7fff001fedda = t456;
    *(uint8_t*)0x7fff001fedd9 = t457;
    *(uint64_t*)0x7fff001fedd8 = v4408;

    // 0x141ee42ea: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t458;
    *(uint8_t*)0x7fff001fecf6 = t459;
    *(uint8_t*)0x7fff001fecf5 = t460;
    *(uint8_t*)0x7fff001fecf4 = t461;
    *(uint8_t*)0x7fff001fecf3 = t462;
    *(uint8_t*)0x7fff001fecf2 = t463;
    *(uint8_t*)0x7fff001fecf1 = t464;
    *(uint64_t*)0x7fff001fecf0 = v4421;

    // 0x141ee42f8: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4434;

    // 0x141ee4303: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4447;

    // 0x141ee430e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t465;
    *(uint8_t*)0x7fff001fedae = t466;
    *(uint8_t*)0x7fff001fedad = t467;
    *(uint8_t*)0x7fff001fedac = t468;
    *(uint8_t*)0x7fff001fedab = t469;
    *(uint8_t*)0x7fff001fedaa = t470;
    *(uint8_t*)0x7fff001feda9 = t471;
    *(uint64_t*)0x7fff001feda8 = v4460;

    // 0x141ee431c: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t472;
    *(uint8_t*)0x7fff001fece6 = t473;
    *(uint8_t*)0x7fff001fece5 = t474;
    *(uint8_t*)0x7fff001fece4 = t475;
    *(uint8_t*)0x7fff001fece3 = t476;
    *(uint8_t*)0x7fff001fece2 = t477;
    *(uint8_t*)0x7fff001fece1 = t478;
    *(uint64_t*)0x7fff001fece0 = v4473;

    // 0x141ee432a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t479;
    *(uint8_t*)0x7fff001fee16 = t480;
    *(uint8_t*)0x7fff001fee15 = t481;
    *(uint8_t*)0x7fff001fee14 = t482;
    *(uint8_t*)0x7fff001fee13 = t483;
    *(uint8_t*)0x7fff001fee12 = t484;
    *(uint8_t*)0x7fff001fee11 = t485;
    *(uint64_t*)0x7fff001fee10 = v4486;

    // 0x141ee4335: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t486;
    *(uint8_t*)0x7fff001fecde = t487;
    *(uint8_t*)0x7fff001fecdd = t488;
    *(uint8_t*)0x7fff001fecdc = t489;
    *(uint8_t*)0x7fff001fecdb = t490;
    *(uint8_t*)0x7fff001fecda = t491;
    *(uint8_t*)0x7fff001fecd9 = t492;
    *(uint64_t*)0x7fff001fecd8 = v4499;

    // 0x141ee4343: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t493;
    *(uint8_t*)0x7fff001fed36 = t494;
    *(uint8_t*)0x7fff001fed35 = t495;
    *(uint8_t*)0x7fff001fed34 = t496;
    *(uint8_t*)0x7fff001fed33 = t497;
    *(uint8_t*)0x7fff001fed32 = t498;
    *(uint8_t*)0x7fff001fed31 = t499;
    *(uint64_t*)0x7fff001fed30 = v4512;

    // 0x141ee4389: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4575;

    // 0x141ee4433: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v4765;

    // 0x141ee4480: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x56c2b1806617f861;

    // 0x141ee4491: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4872;

    // 0x141ee4557: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5113;

    // 0x141ee4571: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2d9bc2775a1c56a5;

    // 0x141ee4577: mov dword ptr [rbp - 0xcc], ebx
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141ee45b8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xef250e795f854827;

    // 0x141ee45c1: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141ee4600: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc32efa47be27ccf2;

    // 0x141ee460b: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141ee4649: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5388;

    // 0x141ee4657: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v5419;

    // 0x141ee4667: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v5111;

    // 0x141ee46e6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6d643e7278e83dde;

    // 0x141ee46ec: mov dword ptr [rbp - 0xc4], eax
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x141ee4705: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4031;

    // 0x141ee4735: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x65f28542770ed411;

    // 0x141ee4740: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141ee477b: mov qword ptr [rcx + r12], r13
    *(uint64_t*)0x7fff001fecc0 = v5756;

    // 0x141ee4798: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc3e171173a8f0e89;

    // 0x141ee479e: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v5811;

    // 0x141ee47e4: mov dword ptr [rcx + r12], edx
    *(uint32_t*)0x7fff001fecc0 = 0x2ca77cfe;

    // 0x141ee4840: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5983;

    // 0x141ee4858: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee4862: mov dword ptr [rbp - 0x38], r9d
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x141ee48a7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee48ad: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x141ee48e7: mov qword ptr [rcx + r12], rbx
    *(uint64_t*)0x7fff001fecc0 = v6172;

    // 0x141ee48ff: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee490a: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x141ee4924: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v5832;

    // 0x141ee4950: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6306;

    // 0x141ee498f: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v6398;

    // 0x141ee49e0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6454;

    // 0x141ee4a61: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v6649;

    // 0x141ee4a72: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v6398;

    // 0x141ee4a76: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v6671;

    // 0x141ee4aa2: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6718;

    // 0x141ee4ab2: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6764;

    // 0x141ee4ad4: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v6798;

    // 0x141ee4ade: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t507;
    *(uint8_t*)0x7fff001fee76 = t508;
    *(uint8_t*)0x7fff001fee75 = t509;
    *(uint8_t*)0x7fff001fee74 = t510;
    *(uint8_t*)0x7fff001fee73 = t511;
    *(uint8_t*)0x7fff001fee72 = t512;
    *(uint8_t*)0x7fff001fee71 = t513;
    *(uint64_t*)0x7fff001fee70 = v6817;

    // 0x141ee4b42: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v6240;

    // 0x141ee4b4c: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6920;

    // 0x141ee4b57: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6942;

    // 0x141ee4bcb: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t514;
    *(uint8_t*)0x7fff001feece = t515;
    *(uint8_t*)0x7fff001feecd = t516;
    *(uint8_t*)0x7fff001feecc = t517;
    *(uint8_t*)0x7fff001feecb = t518;
    *(uint8_t*)0x7fff001feeca = t519;
    *(uint8_t*)0x7fff001feec9 = t520;
    *(uint64_t*)0x7fff001feec8 = v7087;

    // 0x141ee4c54: mov qword ptr [r12 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7238;

    // 0x141ee4c5c: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7248;

    // 0x141ee4cbd: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t521;
    *(uint8_t*)0x7fff001fef2e = t522;
    *(uint8_t*)0x7fff001fef2d = t523;
    *(uint8_t*)0x7fff001fef2c = t524;
    *(uint8_t*)0x7fff001fef2b = t525;
    *(uint8_t*)0x7fff001fef2a = t526;
    *(uint8_t*)0x7fff001fef29 = t527;
    *(uint64_t*)0x7fff001fef28 = v7359;

    // 0x141ee4ce8: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v7390;

    // 0x141ee4cfc: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v7410;

    // 0x141ee4d19: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t528;
    *(uint8_t*)0x7fff001fedae = t529;
    *(uint8_t*)0x7fff001fedad = t530;
    *(uint8_t*)0x7fff001fedac = t531;
    *(uint8_t*)0x7fff001fedab = t532;
    *(uint8_t*)0x7fff001fedaa = t533;
    *(uint8_t*)0x7fff001feda9 = t534;
    *(uint64_t*)0x7fff001feda8 = v7437;

    // 0x141ee4d2f: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t535;
    *(uint8_t*)0x7fff001fee16 = t536;
    *(uint8_t*)0x7fff001fee15 = t537;
    *(uint8_t*)0x7fff001fee14 = t538;
    *(uint8_t*)0x7fff001fee13 = t539;
    *(uint8_t*)0x7fff001fee12 = t540;
    *(uint8_t*)0x7fff001fee11 = t541;
    *(uint64_t*)0x7fff001fee10 = v7460;

    // 0x141ee4db9: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7593;

    // 0x141ee4dd8: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v7628;

    // 0x141ee4df3: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v7661;

    // 0x141ee4e0f: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v7696;

    // 0x141ee4e2f: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7744;

    // 0x141ee4e77: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t542;
    *(uint8_t*)0x7fff001fef3e = t543;
    *(uint8_t*)0x7fff001fef3d = t544;
    *(uint8_t*)0x7fff001fef3c = t545;
    *(uint8_t*)0x7fff001fef3b = t546;
    *(uint8_t*)0x7fff001fef3a = t547;
    *(uint8_t*)0x7fff001fef39 = t548;
    *(uint64_t*)0x7fff001fef38 = v7808;

    // 0x141ee4ec6: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t549;
    *(uint8_t*)0x7fff001fef46 = t550;
    *(uint8_t*)0x7fff001fef45 = t551;
    *(uint8_t*)0x7fff001fef44 = t552;
    *(uint8_t*)0x7fff001fef43 = t553;
    *(uint8_t*)0x7fff001fef42 = t554;
    *(uint8_t*)0x7fff001fef41 = t555;
    *(uint64_t*)0x7fff001fef40 = v7903;

    // 0x141ee4ee6: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t556;
    *(uint8_t*)0x7fff001fef66 = t557;
    *(uint8_t*)0x7fff001fef65 = t558;
    *(uint8_t*)0x7fff001fef64 = t559;
    *(uint8_t*)0x7fff001fef63 = t560;
    *(uint8_t*)0x7fff001fef62 = t561;
    *(uint8_t*)0x7fff001fef61 = t562;
    *(uint64_t*)0x7fff001fef60 = v7938;

    // 0x141ee4f08: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t563;
    *(uint8_t*)0x7fff001fef9e = t564;
    *(uint8_t*)0x7fff001fef9d = t565;
    *(uint8_t*)0x7fff001fef9c = t566;
    *(uint8_t*)0x7fff001fef9b = t567;
    *(uint8_t*)0x7fff001fef9a = t568;
    *(uint8_t*)0x7fff001fef99 = t569;
    *(uint64_t*)0x7fff001fef98 = v7971;

    // 0x141ee4f3b: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t570;
    *(uint8_t*)0x7fff001fefb6 = t571;
    *(uint8_t*)0x7fff001fefb5 = t572;
    *(uint8_t*)0x7fff001fefb4 = t573;
    *(uint8_t*)0x7fff001fefb3 = t574;
    *(uint8_t*)0x7fff001fefb2 = t575;
    *(uint8_t*)0x7fff001fefb1 = t576;
    *(uint64_t*)0x7fff001fefb0 = v8051;

    // 0x141ee4ffa: mov dword ptr [r12 + 0x198], r13d
    *(uint32_t*)0x7fff001fefd8 = 0xc6bdfb3f;

    // 0x141ee502f: mov dword ptr [r12 + 0x19c], r8d
    *(uint32_t*)0x7fff001fefdc = 0x6a746716;

    // 0x141ee5044: mov dword ptr [r12 + 0x1a0], 0x98335a5c
    *(uint32_t*)0x7fff001fefe0 = 0x98335a5c;

    // 0x141ee5050: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v8386;

    // 0x14198dcc8: push rbp
    *(uint8_t*)0x7fff001fee37 = t577;
    *(uint8_t*)0x7fff001fee36 = t578;
    *(uint8_t*)0x7fff001fee35 = t579;
    *(uint8_t*)0x7fff001fee34 = t580;
    *(uint8_t*)0x7fff001fee33 = t581;
    *(uint8_t*)0x7fff001fee32 = t582;
    *(uint8_t*)0x7fff001fee31 = t583;
    *(uint64_t*)0x7fff001fee30 = v8540;

    // 0x14198dcde: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t584;
    *(uint8_t*)0x7fff001fed5e = t585;
    *(uint8_t*)0x7fff001fed5d = t586;
    *(uint8_t*)0x7fff001fed5c = t587;
    *(uint8_t*)0x7fff001fed5b = t588;
    *(uint8_t*)0x7fff001fed5a = t589;
    *(uint8_t*)0x7fff001fed59 = t590;
    *(uint64_t*)0x7fff001fed58 = v8569;

    // 0x14198dd01: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7c3dedcef89c307;

    // 0x14198dd07: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8603;

    // 0x14198dd18: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7c3dedcef89c308;

    // 0x14198dd3d: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0xf5;
    *(uint8_t*)0x7fff001feca6 = 0xbe;
    *(uint8_t*)0x7fff001feca5 = 0x28;
    *(uint8_t*)0x7fff001feca4 = 0x3e;
    *(uint8_t*)0x7fff001feca3 = 0xd5;
    *(uint8_t*)0x7fff001feca2 = 0x88;
    *(uint8_t*)0x7fff001feca1 = 0xe;
    *(uint64_t*)0x7fff001feca0 = v8653;

    // 0x14198dd53: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x1f;
    *(uint8_t*)0x7fff001fec9e = 0xc1;
    *(uint8_t*)0x7fff001fec9d = 0x21;
    *(uint8_t*)0x7fff001fec9c = 0x63;
    *(uint8_t*)0x7fff001fec9b = 0x15;
    *(uint8_t*)0x7fff001fec9a = 0xb8;
    *(uint8_t*)0x7fff001fec99 = 0xbc;
    *(uint64_t*)0x7fff001fec98 = v8680;

    // 0x14198dd5e: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8699;

    // 0x14198dd84: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v8567;

    // 0x14198dd92: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t591;
    *(uint8_t*)0x7fff001fed9e = t592;
    *(uint8_t*)0x7fff001fed9d = t593;
    *(uint8_t*)0x7fff001fed9c = t594;
    *(uint8_t*)0x7fff001fed9b = t595;
    *(uint8_t*)0x7fff001fed9a = t596;
    *(uint8_t*)0x7fff001fed99 = t597;
    *(uint64_t*)0x7fff001fed98 = v8745;

    // 0x14198dda0: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t598;
    *(uint8_t*)0x7fff001fecae = t599;
    *(uint8_t*)0x7fff001fecad = t600;
    *(uint8_t*)0x7fff001fecac = t601;
    *(uint8_t*)0x7fff001fecab = t602;
    *(uint8_t*)0x7fff001fecaa = t603;
    *(uint8_t*)0x7fff001feca9 = t604;
    *(uint64_t*)0x7fff001feca8 = v8764;

    // 0x14198ddaa: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xcf;
    *(uint8_t*)0x7fff001fed56 = 0xfb;
    *(uint8_t*)0x7fff001fed55 = 0xf7;
    *(uint8_t*)0x7fff001fed54 = 0xa2;
    *(uint8_t*)0x7fff001fed53 = 0x48;
    *(uint8_t*)0x7fff001fed52 = 0xc3;
    *(uint8_t*)0x7fff001fed51 = 0x69;
    *(uint64_t*)0x7fff001fed50 = v8783;

    // 0x14198ddb5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t605;
    *(uint8_t*)0x7fff001fedbe = t606;
    *(uint8_t*)0x7fff001fedbd = t607;
    *(uint8_t*)0x7fff001fedbc = t608;
    *(uint8_t*)0x7fff001fedbb = t609;
    *(uint8_t*)0x7fff001fedba = t610;
    *(uint8_t*)0x7fff001fedb9 = t611;
    *(uint64_t*)0x7fff001fedb8 = v8796;

    // 0x14198ddbd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8809;

    // 0x14198ddc5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t612;
    *(uint8_t*)0x7fff001fedb6 = t613;
    *(uint8_t*)0x7fff001fedb5 = t614;
    *(uint8_t*)0x7fff001fedb4 = t615;
    *(uint8_t*)0x7fff001fedb3 = t616;
    *(uint8_t*)0x7fff001fedb2 = t617;
    *(uint8_t*)0x7fff001fedb1 = t618;
    *(uint64_t*)0x7fff001fedb0 = v8822;

    // 0x14198ddd7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8837;

    // 0x14198dde9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t619;
    *(uint8_t*)0x7fff001fed6e = t620;
    *(uint8_t*)0x7fff001fed6d = t621;
    *(uint8_t*)0x7fff001fed6c = t622;
    *(uint8_t*)0x7fff001fed6b = t623;
    *(uint8_t*)0x7fff001fed6a = t624;
    *(uint8_t*)0x7fff001fed69 = t625;
    *(uint64_t*)0x7fff001fed68 = v8852;

    // 0x14198ddf7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8865;

    // 0x14198de05: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8878;

    // 0x14198de13: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8891;

    // 0x14198de21: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t626;
    *(uint8_t*)0x7fff001fed7e = t627;
    *(uint8_t*)0x7fff001fed7d = t628;
    *(uint8_t*)0x7fff001fed7c = t629;
    *(uint8_t*)0x7fff001fed7b = t630;
    *(uint8_t*)0x7fff001fed7a = t631;
    *(uint8_t*)0x7fff001fed79 = t632;
    *(uint64_t*)0x7fff001fed78 = v8904;

    // 0x14198de9d: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t633;
    *(uint8_t*)0x7fff001fee16 = t634;
    *(uint8_t*)0x7fff001fee15 = t635;
    *(uint8_t*)0x7fff001fee14 = t636;
    *(uint8_t*)0x7fff001fee13 = t637;
    *(uint8_t*)0x7fff001fee12 = t638;
    *(uint8_t*)0x7fff001fee11 = t639;
    *(uint64_t*)0x7fff001fee10 = v8582;

    // 0x14198dee8: mov dword ptr [rcx + rbx], edx
    *(uint32_t*)0x7fff001fec80 = 0xd6474426;

    // 0x14198dfe8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t640;
    *(uint8_t*)0x7fff001fee1e = t641;
    *(uint8_t*)0x7fff001fee1d = t642;
    *(uint8_t*)0x7fff001fee1c = t643;
    *(uint8_t*)0x7fff001fee1b = t644;
    *(uint8_t*)0x7fff001fee1a = t645;
    *(uint8_t*)0x7fff001fee19 = t646;
    *(uint64_t*)0x7fff001fee18 = v9489;

    // 0x14198dfff: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v8850;

    // 0x14198e026: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x39425c26;

    // 0x14198e033: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xf0b8805d9b6b4b17;

    // 0x14198e036: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14198e046: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xf0b8805d9b6b4b18;

    // 0x14198e061: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v9638;

    // 0x14198e095: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t647;
    *(uint8_t*)0x7fff001fedc6 = t648;
    *(uint8_t*)0x7fff001fedc5 = t649;
    *(uint8_t*)0x7fff001fedc4 = t650;
    *(uint8_t*)0x7fff001fedc3 = t651;
    *(uint8_t*)0x7fff001fedc2 = t652;
    *(uint8_t*)0x7fff001fedc1 = t653;
    *(uint64_t*)0x7fff001fedc0 = v8835;

    // 0x14198e0ad: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8633;

    // 0x14198e0c6: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e0c9: adc r8d, r15d
    *(bytes<0>*)<sym> = t654;

    // 0x14198e101: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xaaeea669eca7137c;

    // 0x14198e163: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9624;

    // 0x14198e171: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v9982;

    // 0x14198e195: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x6a;
    *(uint8_t*)0x7fff001fedae = 0x74;
    *(uint8_t*)0x7fff001fedad = 0x67;
    *(uint8_t*)0x7fff001fedac = 0x16;
    *(uint8_t*)0x7fff001fedab = 0xc6;
    *(uint8_t*)0x7fff001fedaa = 0xbd;
    *(uint8_t*)0x7fff001feda9 = 0xfb;
    *(uint64_t*)0x7fff001feda8 = v8584;

    // 0x14198e19f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x1e;
    *(uint8_t*)0x7fff001fedee = 0x4b;
    *(uint8_t*)0x7fff001feded = 0x6a;
    *(uint8_t*)0x7fff001fedec = 0x98;
    *(uint8_t*)0x7fff001fedeb = 0xef;
    *(uint8_t*)0x7fff001fedea = 0xeb;
    *(uint8_t*)0x7fff001fede9 = 0xf5;
    *(uint64_t*)0x7fff001fede8 = v10034;

    // 0x14198e1ef: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x33;
    *(uint8_t*)0x7fff001fecd1 = 0x56;
    *(uint64_t*)0x7fff001fecd0 = v10107;

    // 0x14198e1f9: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9864;

    // 0x14198e204: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10145;

    // 0x14198e20f: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10160;

    // 0x14198e21a: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v10175;

    // 0x14198e241: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10216;

    // 0x14198e293: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e29c: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e2be: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v10312;

    // 0x14198e2e3: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e2ea: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e2fe: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e30e: movdqu xmmword ptr [rdx + r10], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x1f;
    *(uint8_t*)0x7fff001fec86 = 0xc1;
    *(uint8_t*)0x7fff001fec85 = 0x21;
    *(uint8_t*)0x7fff001fec84 = 0x63;
    *(uint8_t*)0x7fff001fec83 = 0x15;
    *(uint8_t*)0x7fff001fec82 = 0xb8;
    *(uint128_t*)0x7fff001fec80 = 0x1fc1216315b8bc62;

    // 0x14198e31c: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e373: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e383: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e38d: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e3b5: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0xc;
    *(uint8_t*)0x7fff001fecf6 = 0x63;
    *(uint8_t*)0x7fff001fecf5 = 0x99;
    *(uint8_t*)0x7fff001fecf4 = 0x94;
    *(uint8_t*)0x7fff001fecf3 = 0xab;
    *(uint8_t*)0x7fff001fecf2 = 0xd0;
    *(uint8_t*)0x7fff001fecf1 = 0x59;
    *(uint64_t*)0x7fff001fecf0 = v10807;

    // 0x14198e422: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x14;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v10921;

    // 0x14198e523: mov word ptr [rcx + r10], bx
    *(uint8_t*)0x7fff001fec81 = 0x5c;
    *(uint16_t*)0x7fff001fec80 = 0x5c26;

    // 0x14198e53c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x466fe3d2918124d4;

    // 0x14198e5cc: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11386;

    // 0x14198e5e6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11419;

    // 0x14198e5ff: cmp r9, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x14198e606: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v11467;

    // 0x14198e610: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11480;

    // 0x14198e652: cmp rdi, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x14198e658: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11570;

    // 0x14198e663: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t657;
    *(uint8_t*)0x7fff001fee2f = t657;

    // 0x14198e696: mov edx, r9d
    *(bytes<0>*)<sym> = t658;

    // 0x14198e6b1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t659;

    // 0x14198e6b8: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11690;

    // 0x14198e6c3: mov r8d, esi
    *(bytes<0>*)<sym> = t660;

    // 0x14198e6c6: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t661;
    *(uint32_t*)0x7fff001fed94 = t660;

    // 0x14198e6fb: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t662;
    *(uint8_t*)0x7fff001fecfe = t663;
    *(uint8_t*)0x7fff001fecfd = t664;
    *(uint8_t*)0x7fff001fecfc = t665;
    *(uint8_t*)0x7fff001fecfb = t666;
    *(uint8_t*)0x7fff001fecfa = t667;
    *(uint8_t*)0x7fff001fecf9 = t668;
    *(uint64_t*)0x7fff001fecf8 = v11766;

    // 0x14198e7c9: movzx edx, dl
    *(bytes<0>*)<sym> = t669;
    *(bytes<0>*)<sym> = t670;

    // 0x14198e7cc: and edx, r8d
    *(bytes<0>*)<sym> = t671;

    // 0x14198e7cf: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t672;
    *(uint8_t*)0x7fff001fee1e = t673;
    *(uint8_t*)0x7fff001fee1d = t674;
    *(uint8_t*)0x7fff001fee1c = t675;
    *(uint8_t*)0x7fff001fee1b = t676;
    *(uint8_t*)0x7fff001fee1a = t677;
    *(uint8_t*)0x7fff001fee19 = t678;
    *(uint64_t*)0x7fff001fee18 = v12008;

    // 0x14198e7da: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t679;
    *(uint8_t*)0x7fff001fed46 = t680;
    *(uint8_t*)0x7fff001fed45 = t681;
    *(uint8_t*)0x7fff001fed44 = t682;
    *(uint8_t*)0x7fff001fed43 = t683;
    *(uint8_t*)0x7fff001fed42 = t684;
    *(uint8_t*)0x7fff001fed41 = t685;
    *(uint64_t*)0x7fff001fed40 = v12028;

    // 0x14198e7f5: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11417;

    // 0x14198e800: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t686;
    *(uint8_t*)0x7fff001fedd6 = t687;
    *(uint8_t*)0x7fff001fedd5 = t688;
    *(uint8_t*)0x7fff001fedd4 = t689;
    *(uint8_t*)0x7fff001fedd3 = t690;
    *(uint8_t*)0x7fff001fedd2 = t691;
    *(uint8_t*)0x7fff001fedd1 = t692;
    *(uint64_t*)0x7fff001fedd0 = v12054;

    // 0x14198e814: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12092;

    // 0x14198e81f: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t693;
    *(uint8_t*)0x7fff001fed16 = t694;
    *(uint8_t*)0x7fff001fed15 = t695;
    *(uint8_t*)0x7fff001fed14 = t696;
    *(uint8_t*)0x7fff001fed13 = t697;
    *(uint8_t*)0x7fff001fed12 = t698;
    *(uint8_t*)0x7fff001fed11 = t699;
    *(uint64_t*)0x7fff001fed10 = v12109;

    // 0x14198e86d: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t700;
    *(uint8_t*)0x7fff001fed26 = t701;
    *(uint8_t*)0x7fff001fed25 = t702;
    *(uint8_t*)0x7fff001fed24 = t703;
    *(uint8_t*)0x7fff001fed23 = t704;
    *(uint8_t*)0x7fff001fed22 = t705;
    *(uint8_t*)0x7fff001fed21 = t706;
    *(uint64_t*)0x7fff001fed20 = v12205;

    // 0x14198e8a5: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12269;

    // 0x14198e8b6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t707;
    *(uint8_t*)0x7fff001fed1e = t708;
    *(uint8_t*)0x7fff001fed1d = t709;
    *(uint8_t*)0x7fff001fed1c = t710;
    *(uint8_t*)0x7fff001fed1b = t711;
    *(uint8_t*)0x7fff001fed1a = t712;
    *(uint8_t*)0x7fff001fed19 = t713;
    *(uint64_t*)0x7fff001fed18 = v12305;

    // 0x14198e9af: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12597;

    // 0x14198e9f9: cmp r11, rcx
    *(bytes<0>*)<sym> = t714;

    // 0x14198ea7e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xcf;
    *(uint8_t*)0x7fff001fedd6 = 0xfb;
    *(uint8_t*)0x7fff001fedd5 = 0xf7;
    *(uint8_t*)0x7fff001fedd4 = 0xa2;
    *(uint8_t*)0x7fff001fedd3 = 0x48;
    *(uint8_t*)0x7fff001fedd2 = 0xc3;
    *(uint8_t*)0x7fff001fedd1 = 0x69;
    *(uint64_t*)0x7fff001fedd0 = v12833;

    // 0x14198eaa5: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12717;

    // 0x14198eab3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t715;
    *(uint8_t*)0x7fff001fedf6 = t716;
    *(uint8_t*)0x7fff001fedf5 = t717;
    *(uint8_t*)0x7fff001fedf4 = t718;
    *(uint8_t*)0x7fff001fedf3 = t719;
    *(uint8_t*)0x7fff001fedf2 = t720;
    *(uint8_t*)0x7fff001fedf1 = t721;
    *(uint64_t*)0x7fff001fedf0 = v12919;

    // 0x14198eb4d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13114;

    // 0x14198eb54: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t722;
    *(uint8_t*)0x7fff001fedb6 = t723;
    *(uint8_t*)0x7fff001fedb5 = t724;
    *(uint8_t*)0x7fff001fedb4 = t725;
    *(uint8_t*)0x7fff001fedb3 = t726;
    *(uint8_t*)0x7fff001fedb2 = t727;
    *(uint8_t*)0x7fff001fedb1 = t728;
    *(uint64_t*)0x7fff001fedb0 = v13138;

    // 0x14198eb5f: mov r13d, esi
    *(bytes<0>*)<sym> = t729;

    // 0x14198eba9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t730;
    *(uint8_t*)0x7fff001fedbe = t731;
    *(uint8_t*)0x7fff001fedbd = t732;
    *(uint8_t*)0x7fff001fedbc = t733;
    *(uint8_t*)0x7fff001fedbb = t734;
    *(uint8_t*)0x7fff001fedba = t735;
    *(uint8_t*)0x7fff001fedb9 = t736;
    *(uint64_t*)0x7fff001fedb8 = v13235;

    // 0x14198ebc1: mov edx, r10d
    *(bytes<0>*)<sym> = t737;

    // 0x14198ebe9: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t738;
    *(uint8_t*)0x7fff001fedc6 = t739;
    *(uint8_t*)0x7fff001fedc5 = t740;
    *(uint8_t*)0x7fff001fedc4 = t741;
    *(uint8_t*)0x7fff001fedc3 = t742;
    *(uint8_t*)0x7fff001fedc2 = t743;
    *(uint8_t*)0x7fff001fedc1 = t744;
    *(uint64_t*)0x7fff001fedc0 = v13312;

    // 0x14198ebf3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13329;

    // 0x14198ebf7: movzx r14d, dl
    *(bytes<0>*)<sym> = t745;
    *(bytes<0>*)<sym> = t746;

    // 0x14198ebfb: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t747;
    *(uint8_t*)0x7fff001fedde = t748;
    *(uint8_t*)0x7fff001feddd = t749;
    *(uint8_t*)0x7fff001feddc = t750;
    *(uint8_t*)0x7fff001feddb = t751;
    *(uint8_t*)0x7fff001fedda = t752;
    *(uint8_t*)0x7fff001fedd9 = t753;
    *(uint64_t*)0x7fff001fedd8 = v13349;

    // 0x14198ec10: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t754;
    *(uint8_t*)0x7fff001fed9e = t755;
    *(uint8_t*)0x7fff001fed9d = t756;
    *(uint8_t*)0x7fff001fed9c = t757;
    *(uint8_t*)0x7fff001fed9b = t758;
    *(uint8_t*)0x7fff001fed9a = t759;
    *(uint8_t*)0x7fff001fed99 = t760;
    *(uint64_t*)0x7fff001fed98 = v13375;

    // 0x14198ec58: or eax, edi
    *(bytes<0>*)<sym> = t761;

    // 0x14198ec5a: cmp r9, rcx
    *(bytes<0>*)<sym> = t762;

    // 0x14198ec5d: adc r11d, edi
    *(bytes<0>*)<sym> = t763;

    // 0x14198ec63: cmp r9, rsi
    *(bytes<0>*)<sym> = v13419;

    // 0x14198ec66: sbb r11d, eax
    *(bytes<0>*)<sym> = t764;

    // 0x14198ed69: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t765;
    *(uint8_t*)0x7fff001fee16 = t766;
    *(uint8_t*)0x7fff001fee15 = t767;
    *(uint8_t*)0x7fff001fee14 = t768;
    *(uint8_t*)0x7fff001fee13 = t769;
    *(uint8_t*)0x7fff001fee12 = t770;
    *(uint8_t*)0x7fff001fee11 = t771;
    *(uint64_t*)0x7fff001fee10 = v13781;

    // 0x14198edf1: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t660;

    // 0x14198edfd: movzx ebx, al
    *(bytes<0>*)<sym> = t772;
    *(bytes<0>*)<sym> = t773;

    // 0x14198ee07: and eax, ebx
    *(bytes<0>*)<sym> = t774;

    // 0x14198ee09: or eax, r11d
    *(bytes<0>*)<sym> = t775;

    // 0x14198ee49: mov qword ptr [r9 + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v14001;

    // 0x14198ee7a: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = t776;
    *(uint8_t*)0x7fff001fee46 = t777;
    *(uint8_t*)0x7fff001fee45 = t778;
    *(uint8_t*)0x7fff001fee44 = t779;
    *(uint8_t*)0x7fff001fee43 = t780;
    *(uint8_t*)0x7fff001fee42 = t781;
    *(uint8_t*)0x7fff001fee41 = t782;
    *(uint64_t*)0x7fff001fee40 = v14046;

    // 0x14198ee81: mov qword ptr [r9 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t783;
    *(uint8_t*)0x7fff001fee4e = t784;
    *(uint8_t*)0x7fff001fee4d = t785;
    *(uint8_t*)0x7fff001fee4c = t786;
    *(uint8_t*)0x7fff001fee4b = t787;
    *(uint8_t*)0x7fff001fee4a = t788;
    *(uint8_t*)0x7fff001fee49 = t789;
    *(uint64_t*)0x7fff001fee48 = v14059;

    // 0x14198ee8c: mov qword ptr [r9 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t790;
    *(uint8_t*)0x7fff001fee76 = t791;
    *(uint8_t*)0x7fff001fee75 = t792;
    *(uint8_t*)0x7fff001fee74 = t793;
    *(uint8_t*)0x7fff001fee73 = t794;
    *(uint8_t*)0x7fff001fee72 = t795;
    *(uint8_t*)0x7fff001fee71 = t796;
    *(uint64_t*)0x7fff001fee70 = v14072;

    // 0x14198ee94: mov qword ptr [r9 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t797;
    *(uint8_t*)0x7fff001feece = t798;
    *(uint8_t*)0x7fff001feecd = t799;
    *(uint8_t*)0x7fff001feecc = t800;
    *(uint8_t*)0x7fff001feecb = t801;
    *(uint8_t*)0x7fff001feeca = t802;
    *(uint8_t*)0x7fff001feec9 = t803;
    *(uint64_t*)0x7fff001feec8 = v14085;

    // 0x14198ee9b: mov qword ptr [r9 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t804;
    *(uint8_t*)0x7fff001fef2e = t805;
    *(uint8_t*)0x7fff001fef2d = t806;
    *(uint8_t*)0x7fff001fef2c = t807;
    *(uint8_t*)0x7fff001fef2b = t808;
    *(uint8_t*)0x7fff001fef2a = t809;
    *(uint8_t*)0x7fff001fef29 = t810;
    *(uint64_t*)0x7fff001fef28 = v13590;

    // 0x14198eea2: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13702;

    // 0x14198eead: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t811;
    *(uint8_t*)0x7fff001fef46 = t812;
    *(uint8_t*)0x7fff001fef45 = t813;
    *(uint8_t*)0x7fff001fef44 = t814;
    *(uint8_t*)0x7fff001fef43 = t815;
    *(uint8_t*)0x7fff001fef42 = t816;
    *(uint8_t*)0x7fff001fef41 = t817;
    *(uint64_t*)0x7fff001fef40 = v14120;

    // 0x14198eeb4: mov qword ptr [r9 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t818;
    *(uint8_t*)0x7fff001fef66 = t819;
    *(uint8_t*)0x7fff001fef65 = t820;
    *(uint8_t*)0x7fff001fef64 = t821;
    *(uint8_t*)0x7fff001fef63 = t822;
    *(uint8_t*)0x7fff001fef62 = t823;
    *(uint8_t*)0x7fff001fef61 = t824;
    *(uint64_t*)0x7fff001fef60 = v13804;

    // 0x14198eebb: mov qword ptr [r9 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t825;
    *(uint8_t*)0x7fff001fefae = t826;
    *(uint8_t*)0x7fff001fefad = t827;
    *(uint8_t*)0x7fff001fefac = t828;
    *(uint8_t*)0x7fff001fefab = t829;
    *(uint8_t*)0x7fff001fefaa = t830;
    *(uint8_t*)0x7fff001fefa9 = t831;
    *(uint64_t*)0x7fff001fefa8 = v13989;

    // 0x14198eec2: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t832;
    *(uint8_t*)0x7fff001fefa6 = t833;
    *(uint8_t*)0x7fff001fefa5 = t834;
    *(uint8_t*)0x7fff001fefa4 = t835;
    *(uint8_t*)0x7fff001fefa3 = t836;
    *(uint8_t*)0x7fff001fefa2 = t837;
    *(uint8_t*)0x7fff001fefa1 = t838;
    *(uint64_t*)0x7fff001fefa0 = v13981;

    // 0x14198eed5: movzx ecx, cl
    *(bytes<0>*)<sym> = t839;
    *(bytes<0>*)<sym> = t840;

    // 0x14198eed8: movzx eax, al
    *(bytes<0>*)<sym> = t841;
    *(bytes<0>*)<sym> = t842;

    // 0x14198eedb: and eax, ecx
    *(bytes<0>*)<sym> = t843;

    // 0x14198eee8: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t844;
    *(uint8_t*)0x7fff001fefb6 = t845;
    *(uint8_t*)0x7fff001fefb5 = t846;
    *(uint8_t*)0x7fff001fefb4 = t847;
    *(uint8_t*)0x7fff001fefb3 = t848;
    *(uint8_t*)0x7fff001fefb2 = t849;
    *(uint8_t*)0x7fff001fefb1 = t850;
    *(uint64_t*)0x7fff001fefb0 = v14211;

    // 0x14198ef5e: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t851;
    *(uint8_t*)0x7fff001fefde = t852;
    *(uint8_t*)0x7fff001fefdd = t853;
    *(uint8_t*)0x7fff001fefdc = t854;
    *(uint8_t*)0x7fff001fefdb = t855;
    *(uint8_t*)0x7fff001fefda = t856;
    *(uint8_t*)0x7fff001fefd9 = t857;
    *(uint64_t*)0x7fff001fefd8 = v14338;

    // 0x14198ef79: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t858;
    *(uint8_t*)0x7fff001fefe6 = t859;
    *(uint8_t*)0x7fff001fefe5 = t860;
    *(uint8_t*)0x7fff001fefe3 = t861;
    *(uint8_t*)0x7fff001fefe2 = t862;
    *(uint8_t*)0x7fff001fefe1 = t863;
    *(uint64_t*)0x7fff001fefe0 = v14367;

    // 0x14045de8f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x14045de94;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t864;

    // 0x14045de9c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x14045dea0;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t865;
    *(uint8_t*)0x7fff001feff6 = t866;
    *(uint8_t*)0x7fff001feff5 = t867;
    *(uint8_t*)0x7fff001feff4 = t868;
    *(uint8_t*)0x7fff001feff3 = t869;
    *(uint8_t*)0x7fff001feff2 = t870;
    *(uint8_t*)0x7fff001feff1 = t871;
    *(uint64_t*)0x7fff001feff0 = v14618;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t872;
    *(uint8_t*)0x7fff001fefee = t873;
    *(uint8_t*)0x7fff001fefed = t874;
    *(uint8_t*)0x7fff001fefec = t875;
    *(uint8_t*)0x7fff001fefeb = t876;
    *(uint8_t*)0x7fff001fefea = t877;
    *(uint8_t*)0x7fff001fefe9 = t878;
    *(uint64_t*)0x7fff001fefe8 = v14626;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t879;
    *(uint8_t*)0x7fff001fefe6 = t880;
    *(uint8_t*)0x7fff001fefe5 = t881;
    *(uint8_t*)0x7fff001fefe3 = t882;
    *(uint8_t*)0x7fff001fefe2 = t883;
    *(uint8_t*)0x7fff001fefe1 = t884;
    *(uint64_t*)0x7fff001fefe0 = v14658;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t885;
    *(uint8_t*)0x7fff001fefde = t886;
    *(uint8_t*)0x7fff001fefdd = t887;
    *(uint8_t*)0x7fff001fefdc = t888;
    *(uint8_t*)0x7fff001fefdb = t889;
    *(uint8_t*)0x7fff001fefda = t890;
    *(uint8_t*)0x7fff001fefd9 = t891;
    *(uint64_t*)0x7fff001fefd8 = v14656;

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
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;
```
