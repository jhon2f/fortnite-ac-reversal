# Devirtualized pseudocode — chain bdll_1803eb6f9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eb6f9` |
| seed | `0x2fdd5db90d092800` |
| insns_emulated | `4000` |
| expected_insns | `1481` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dca58` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2712 |
| raw mem_writes | 4512 |
| stmts after lifting | 5386 |
| constant-only writes before fold | 3172 |
| constant-only writes after fold  | 3172 |
| byte-stores coalesced | 284 |
| stmts killed by DCE | 2475 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dca5a
```

## CSE common sub-expressions

```
    t1 = (v4448 - v4681)
    t2 = (v4721 - v4717)
    t3 = (v4731 - v4729)
    t4 = (v4747 + v4739)
    t5 = (v4775 + v4785)
    t6 = (v8612 - v8614)
    t7 = (v8605 - v8657)
    t8 = (v8616 - v8687)
    t9 = (v8722 - v8657)
   t10 = (v8729 - v8683)
   t11 = (v8753 + v8745)
   t12 = (v8683 + v8657)
   t13 = (v8771 - v8789)
   t14 = (v8779 + v8789)
   t15 = (v8801 + v8838)
   t16 = (v8883 - v8876)
   t17 = (v8885 + v8893)
   t18 = (v8895 - v8948)
   t19 = (v9054 - v9072)
   t20 = (v9094 + v9102)
   t21 = -(v9131)
   t22 = (v9171 + v9131)
   t23 = (0x10 + v12858)
   t24 = (v12862 & v12860)
   t25 = (v12886 >> 0x24)
   t26 = zext<?>(v12903)
   t27 = (v12904 << 0x24)
   t28 = (v12912 | v12864)
   t29 = (v12926 - v12919)
   t30 = -((v12858 + zext<?>(v12930)))
   t31 = (v12978 + v12919)
   t32 = ((v12988 + v12858) + zext<?>(v12982))
   t33 = zext<?>(v13000)
   t34 = zext<?>(v13003)
   t35 = (v13011 >> 0x1c)
   t36 = concat(0x0, ((v13029 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v13037)
   t38 = (v13046 << 0x1c)
   t39 = (v13004 | v13048)
   t40 = (v13062 >> 0x38)
   t41 = concat(extract<63:8>(v13038), ((v13087 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, (((v13029 == 1) ? 0x1 : 0x0) & ((v13087 == 1) ? 0x1 : 0x0)))
   t43 = concat(0x0, ((((v13029 == 1) ? 0x1 : 0x0) & ((v13087 == 1) ? 0x1 : 0x0)) + extract<7:0>(v13075)))
   t44 = (v13106 & v13055)
   t45 = zext<?>(v13116)
   t46 = (v13117 << 0x38)
   t47 = (v13108 | v13119)
   t48 = (v13144 - v12919)
   t49 = (v13176 - (v12858 + zext<?>(v13159)))
   t50 = (v13157 - v12974)
   t51 = (v13178 - (v12970 + zext<?>(v13199)))
   t52 = (v12980 + v13217)
   t53 = ((v12990 + v13213) + zext<?>(v13223))
   t54 = (v13237 - v12919)
   t55 = -((v12858 + zext<?>(v13241)))
   t56 = (v13239 - v12974)
   t57 = (v13287 - (v12970 + zext<?>(v13281)))
   t58 = (v13279 - v13217)
   t59 = (v13289 - (v13213 + zext<?>(v13299)))
   t60 = (v13229 + zext<?>(v13323))
   t61 = (v13361 ^ v13359)
   t62 = (v13363 * v13359)
   t63 = (v13374 >> 0x3c)
   t64 = (v13402 >> 0xe)
   t65 = zext<?>(v13413)
   t66 = (v13406 >> (zext<64>(extract<7:0>(v13376)) & 0x3f))
   t67 = (v13425 ^ v13423)
   t68 = (v13427 * v13423)
   t69 = (v13438 >> 0x3c)
   t70 = (v13447 >> 0xe)
   t71 = zext<?>(v13458)
   t72 = (v13451 >> (zext<64>(extract<7:0>(v13440)) & 0x3f))
   t73 = (v13416 ^ v13370)
   t74 = (v13468 * v13359)
   t75 = (v13461 ^ v13434)
   t76 = (v13479 * v13423)
   t77 = (v13492 ^ v13490)
   t78 = (v13494 * v13490)
   t79 = (v13505 >> 0x3c)
   t80 = (v13514 >> 0xe)
   t81 = zext<?>(v13525)
   t82 = (v13518 >> (zext<64>(extract<7:0>(v13507)) & 0x3f))
   t83 = (v13528 ^ v13501)
   t84 = (v13535 * v13490)
   t85 = (v13475 ^ v13486)
   t86 = (v13564 + v13546)
   t87 = (v13542 ^ v13486)
   t88 = concat(0x0, ((v13596 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v13600)
   t90 = (v13612 ^ v13610)
   t91 = (v13625 * v13610)
   t92 = (v13636 >> 0x3c)
   t93 = (v13645 >> 0xe)
   t94 = zext<?>(v13656)
   t95 = (v13649 >> (zext<64>(extract<7:0>(v13638)) & 0x3f))
   t96 = (v13659 ^ v13632)
   t97 = (v13666 * v13610)
   t98 = (v13673 ^ v13486)
   t99 = concat(0x0, ((v13699 == 1) ? 0x1 : 0x0))
  t100 = (v13712 ^ v13710)
  t101 = (v13714 * v13710)
  t102 = (v13725 >> 0x3c)
  t103 = (v13734 >> 0xe)
  t104 = zext<?>(v13745)
  t105 = (v13738 >> (zext<64>(extract<7:0>(v13727)) & 0x3f))
  t106 = (v13748 ^ v13721)
  t107 = (v13755 * v13710)
  t108 = (v13762 ^ v13486)
  t109 = zext<?>(v13773)
  t110 = concat(0x0, ((v13805 == 1) ? 0x1 : 0x0))
  t111 = concat(extract<63:8>(v13601), 0x8e)
  t112 = zext<?>(v13844)
  t113 = zext<?>(v13898)
  t114 = zext<?>(v13934)
  t115 = (v13566 * v13935)
  t116 = (v13968 - v13953)
  t117 = zext<?>(v14058)
  t118 = concat(extract<63:8>(v13781), 0x0)
  t119 = zext<?>(v14148)
  t120 = zext<?>(v14255)
  t121 = (v13991 + v13953)
  t122 = (v14285 - v14292)
  t123 = (v14308 + v14300)
  t124 = (v14348 ^ v14344)
  t125 = (v14350 * v14344)
  t126 = (v14361 >> 0x3c)
  t127 = (v14389 >> 0x20)
  t128 = zext<?>(v14400)
  t129 = (v14393 >> (zext<64>(extract<7:0>(v14363)) & 0x3f))
  t130 = (v14433 ^ v14431)
  t131 = (v14437 * v14431)
  t132 = (v14448 >> 0x3c)
  t133 = (v14457 >> 0x20)
  t134 = zext<?>(v14468)
  t135 = (v14461 >> (zext<64>(extract<7:0>(v14450)) & 0x3f))
  t136 = (v14403 ^ v14357)
  t137 = (v14478 * v14344)
  t138 = (v14471 ^ v14444)
  t139 = (v14489 * v14431)
  t140 = (v14526 - v14418)
  t141 = (v14485 ^ v14496)
  t142 = (v14562 ^ v14555)
  t143 = concat(0x0, ((v14576 == 1) ? 0x1 : 0x0))
  t144 = (v14604 ^ v14602)
  t145 = (v14606 * v14602)
  t146 = (v14617 >> 0x3c)
  t147 = (v14626 >> 0x20)
  t148 = zext<?>(v14637)
  t149 = (v14630 >> (zext<64>(extract<7:0>(v14619)) & 0x3f))
  t150 = (v14640 ^ v14613)
  t151 = (v14759 * v14602)
  t152 = (v14766 ^ v14496)
  t153 = (v14777 ^ v14770)
  t154 = concat(0x7fff001fed, ((v14784 == 1) ? 0x1 : 0x0))
  t155 = (v14805 ^ v14803)
  t156 = (v14807 * v14803)
  t157 = (v14818 >> 0x3c)
  t158 = (v14827 >> 0x20)
  t159 = zext<?>(v14838)
  t160 = (v14831 >> (zext<64>(extract<7:0>(v14820)) & 0x3f))
  t161 = (v14841 ^ v14814)
  t162 = (v14848 * v14803)
  t163 = zext<?>(v14859)
  t164 = concat(extract<63:8>(v14860), (((v14576 == 1) ? 0x1 : 0x0) & ((v14784 == 1) ? 0x1 : 0x0)))
  t165 = concat(extract<63:8>(v14860), ((((v14576 == 1) ? 0x1 : 0x0) & ((v14784 == 1) ? 0x1 : 0x0)) & 0x1))
  t166 = (v14855 ^ v14496)
  t167 = (v14883 ^ v14876)
  t168 = concat(0x0, ((v14897 == 1) ? 0x1 : 0x0))
  t169 = (v14921 ^ v14919)
  t170 = (v14923 * v14919)
  t171 = (v14934 >> 0x3c)
  t172 = (v14943 >> 0x20)
  t173 = zext<?>(v14954)
  t174 = (v14947 >> (zext<64>(extract<7:0>(v14936)) & 0x3f))
  t175 = (v14957 ^ v14930)
  t176 = (v14991 * v14919)
  t177 = (v14998 ^ v14496)
  t178 = (v15002 - v15020)
  t179 = (v15022 - v14553)
  t180 = (v15099 + v15043)
  t181 = zext<?>(v15180)
  t182 = zext<?>(v15183)
  t183 = (v15101 * v15184)
  t184 = (v15030 + v15202)
  t185 = (v15217 + v15020)
  t186 = (v15227 - v15219)
  t187 = (v15560 - v14410)
  t188 = (v15562 - v14553)
  t189 = (v15570 - v15202)
  t190 = (v15594 + v15586)
  t191 = (v15219 + v14649)
  t192 = (v15620 + v15612)
  t193 = zext<?>(v15688)
  t194 = zext<?>(v15696)
  t195 = concat(extract<63:8>(v15202), 0x0)
  t196 = zext<?>(v15724)
  t197 = zext<?>(v15734)
  t198 = zext<?>(v15744)
  t199 = (v15754 - v15752)
  t200 = zext<?>(v15764)
  t201 = (v15772 * v15756)
  t202 = (v15779 + v15752)
  t203 = (v15813 * v14675)
  t204 = (v15815 - v15806)
  t205 = (v15819 + v15827)
  t206 = (v15829 * v15837)
  t207 = (v15839 + v15806)
  t208 = (v15853 - v15843)
  t209 = (v15868 + v15860)
  t210 = (v14675 - v15843)
  t211 = (v15882 - v15878)
  t212 = (v15890 + v15827)
  t213 = (v15914 - v15843)
  t214 = (v15921 - v15878)
  t215 = (v15945 + v15937)
  t216 = (v15963 - v15843)
  t217 = (v15970 - v15878)
  t218 = (v15986 - v15957)
  t219 = (v15898 - v15994)
  t220 = (v16018 * v15732)
  t221 = (v16002 - v16020)
  t222 = (v16034 + v16026)
  t223 = (v15878 + v15843)
  t224 = (v16044 + v15994)
  t225 = (v16010 - v16020)
  t226 = (v16052 + v16020)
  t227 = (v16098 + v16090)
  t228 = (v16131 | v14571)
  t229 = (v16160 - v16162)
  t230 = (v16133 | v14779)
  t231 = concat(extract<63:8>(v16205), ((v16210 == 0) ? 0x1 : 0x0))
  t232 = concat(0x0, (0x3e & ((v16210 == 0) ? 0x1 : 0x0)))
  t233 = zext<?>(v16229)
  t234 = (v16232 * v16164)
  t235 = (v16239 + v16162)
  t236 = (v16264 - v16266)
  t237 = (v16296 | v15837)
  t238 = (v16310 | v16278)
  t239 = (v16317 | v16024)
  t240 = (v16324 * v16268)
  t241 = (v16331 + v16266)
  t242 = -(v16266)
  t243 = -((v16262 + zext<?>(v16349)))
  t244 = zext<?>(v16365)
  t245 = concat(extract<63:8>(v16366), (((v13805 == 1) ? 0x1 : 0x0) & v13707))
  t246 = zext<?>(v16376)
  t247 = zext<?>(v16379)
  t248 = (v16398 * v16357)
  t249 = (v16380 * v16347)
  t250 = (v16335 + v16404)
  t251 = ((v16416 + v16262) + zext<?>(v16410))
  t252 = -(v16446)
  t253 = -((v16400 + zext<?>(v16450)))
  t254 = (v16466 - v16404)
  t255 = (v16476 - (v16400 + zext<?>(v16470)))
  t256 = (v16408 + v16490)
  t257 = ((v16418 + v16486) + zext<?>(v16496))
  t258 = (v16448 - v16490)
  t259 = (v16458 - (v16486 + zext<?>(v16539)))
  t260 = (v16347 + v16537)
  t261 = ((v16357 + v16545) + zext<?>(v16555))
  t262 = (v16502 + zext<?>(v16590))
  t263 = zext<?>(v16606)
  t264 = concat(extract<63:8>(v16607), (((v14897 == 1) ? 0x1 : 0x0) & ((v14784 == 1) ? 0x1 : 0x0)))
  t265 = concat(extract<63:8>(v16607), ((((v14897 == 1) ? 0x1 : 0x0) & ((v14784 == 1) ? 0x1 : 0x0)) & 0x1))
  t266 = zext<?>(v16633)
  t267 = zext<?>(v16638)
  t268 = zext<?>(v16646)
  t269 = (v16656 + v16537)
  t270 = ((v16666 + v16545) + zext<?>(v16660))
  t271 = (v16668 - zext<?>(v16698))
  t272 = (v16704 * v16654)
  t273 = (v16696 * v16654)
  t274 = (v16588 + v16738)
  t275 = ((v16596 + v16734) + zext<?>(v16744))
  t276 = (v16537 + v13239)
  t277 = ((v16545 + v13260) + zext<?>(v16803))
  t278 = (v16809 - zext<?>(v16836))
  t279 = zext<?>(v16850)
  t280 = (v16834 - v16738)
  t281 = (v16842 - (v16734 + zext<?>(v16855)))
  t282 = zext<?>(v16869)
  t283 = (v16750 + zext<?>(v16893))
  t284 = zext<?>(v16907)
  t285 = (v16942 | v15184)
  t286 = (v16963 * v16955)
  t287 = (v16953 + v16970)
  t288 = -(v16970)
  t289 = -(v17017)
  t290 = -(zext<?>(v17021))
  t291 = -(v17015)
  t292 = -(zext<?>(v17056))
  t293 = (v17098 * v17077)
  t294 = (v17096 * v17054)
  t295 = -(v17119)
  t296 = -((v17100 + zext<?>(v17123)))
  t297 = (v17019 - v17104)
  t298 = (v17029 - (v17100 + zext<?>(v17154)))
  t299 = (v17189 + zext<?>(v17172))
  t300 = -(v17222)
  t301 = -((v17214 + zext<?>(v17226)))
  t302 = (v17121 - v17218)
  t303 = (v17131 - (v17214 + zext<?>(v17266)))
  t304 = (v17264 + v17054)
  t305 = ((v17272 + v17077) + zext<?>(v17282))
  t306 = (v17152 + v12998)
  t307 = (v17160 + zext<?>(v17308))
  t308 = (v17306 - v17218)
  t309 = (v17314 - (v17214 + zext<?>(v17335)))
  t310 = (v17341 - zext<?>(v17351))
  t311 = (v17357 * v17365)
  t312 = (v17349 * v17365)
  t313 = (v17383 - zext<?>(v17377))
  t314 = (v17375 + v17170)
  t315 = ((v17385 + v17191) + zext<?>(v17406))
  t316 = (v17404 - v17371)
  t317 = (v17412 - (v17367 + zext<?>(v17422)))
  t318 = (v17218 + v12858)
  t319 = (v17214 + zext<?>(v17448))
  t320 = (v17446 + v17104)
  t321 = ((v17454 + v17100) + zext<?>(v17475))
  t322 = (v17481 + zext<?>(v17504))
  t323 = (v17502 + v17371)
  t324 = ((v17510 + v17367) + zext<?>(v17520))
  t325 = (v17526 + zext<?>(v17536))
  t326 = (v17574 - v17572)
  t327 = (v17584 + v17576)
  t328 = (v17586 * v17594)
  t329 = (v17600 - v17572)
  t330 = (v17602 - v17596)
  t331 = (v17620 + v17618)
  t332 = (v17572 + v14649)
  t333 = (v17630 + v17596)
  t334 = (v17646 + v17638)
  t335 = (v17681 * v17683)
  t336 = (v17689 * v17683)
  t337 = (v17695 + v17691)
  t338 = (v17691 - v17705)
  t339 = (v17717 + v17709)
  t340 = (v17709 - v17727)
  t341 = (v17739 + v17731)
  t342 = (v17741 * v17594)
  t343 = (v17731 - v17749)
  t344 = (v17761 + v17753)
  t345 = (v17783 + v17775)
  t346 = (v17685 + v11638)
  t347 = (v17797 + v17705)
  t348 = (v17805 + v17727)
  t349 = (v17813 + v17749)
  t350 = (v17845 + v17837)
  t351 = (v17847 + v15634)
  t352 = zext<?>(v17937)
  t353 = zext<?>(v17948)
  t354 = (v18055 * v18053)
  t355 = (v18061 >> 0x20)
  t356 = (v18070 >> 0x3c)
  t357 = (v18063 >> (zext<64>(extract<7:0>(v18072)) & 0x3f))
  t358 = (v18079 ^ v18057)
  t359 = (v18086 * v18053)
  t360 = (v18093 ^ v18051)
  t361 = (v18104 * v18097)
  t362 = -(v18106)
  t363 = (v18122 * v18097)
  t364 = -(v18124)
  t365 = (v18140 * v18097)
  t366 = -(v18142)
  t367 = (v18158 * v18097)
  t368 = -(v18160)
  t369 = (v18176 * v18097)
  t370 = (v18182 ^ v18051)
  t371 = (v18184 ^ v18178)
  t372 = (v18198 * v18097)
  t373 = (v18204 - v18200)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2050)
  t382 = extract<55:48>(v2050)
  t383 = extract<47:40>(v2050)
  t384 = extract<39:32>(v2050)
  t385 = extract<31:24>(v2050)
  t386 = extract<23:16>(v2050)
  t387 = extract<15:8>(v2050)
  t388 = extract<63:56>(v2056)
  t389 = extract<55:48>(v2056)
  t390 = extract<47:40>(v2056)
  t391 = extract<39:32>(v2056)
  t392 = extract<31:24>(v2056)
  t393 = extract<23:16>(v2056)
  t394 = extract<15:8>(v2056)
  t395 = extract<63:56>(v2048)
  t396 = extract<55:48>(v2048)
  t397 = extract<47:40>(v2048)
  t398 = extract<39:32>(v2048)
  t399 = extract<31:24>(v2048)
  t400 = extract<23:16>(v2048)
  t401 = extract<15:8>(v2048)
  t402 = extract<63:56>(v2049)
  t403 = extract<55:48>(v2049)
  t404 = extract<47:40>(v2049)
  t405 = extract<39:32>(v2049)
  t406 = extract<31:24>(v2049)
  t407 = extract<23:16>(v2049)
  t408 = extract<15:8>(v2049)
  t409 = extract<63:56>(v2055)
  t410 = extract<55:48>(v2055)
  t411 = extract<47:40>(v2055)
  t412 = extract<39:32>(v2055)
  t413 = extract<31:24>(v2055)
  t414 = extract<23:16>(v2055)
  t415 = extract<15:8>(v2055)
  t416 = extract<63:56>(v2054)
  t417 = extract<55:48>(v2054)
  t418 = extract<47:40>(v2054)
  t419 = extract<39:32>(v2054)
  t420 = extract<31:24>(v2054)
  t421 = extract<23:16>(v2054)
  t422 = extract<15:8>(v2054)
  t423 = extract<63:56>(v2051)
  t424 = extract<55:48>(v2051)
  t425 = extract<47:40>(v2051)
  t426 = extract<39:32>(v2051)
  t427 = extract<31:24>(v2051)
  t428 = extract<23:16>(v2051)
  t429 = extract<15:8>(v2051)
  t430 = extract<63:56>(v2247)
  t431 = extract<55:48>(v2247)
  t432 = extract<47:40>(v2247)
  t433 = extract<39:32>(v2247)
  t434 = extract<31:24>(v2247)
  t435 = extract<23:16>(v2247)
  t436 = extract<15:8>(v2247)
  t437 = extract<63:56>(v2058)
  t438 = extract<55:48>(v2058)
  t439 = extract<47:40>(v2058)
  t440 = extract<39:32>(v2058)
  t441 = extract<31:24>(v2058)
  t442 = extract<23:16>(v2058)
  t443 = extract<15:8>(v2058)
  t444 = extract<63:56>(v2053)
  t445 = extract<55:48>(v2053)
  t446 = extract<47:40>(v2053)
  t447 = extract<39:32>(v2053)
  t448 = extract<31:24>(v2053)
  t449 = extract<23:16>(v2053)
  t450 = extract<15:8>(v2053)
  t451 = extract<63:56>(v2057)
  t452 = extract<55:48>(v2057)
  t453 = extract<47:40>(v2057)
  t454 = extract<39:32>(v2057)
  t455 = extract<31:24>(v2057)
  t456 = extract<23:16>(v2057)
  t457 = extract<15:8>(v2057)
  t458 = extract<63:56>(v4370)
  t459 = extract<55:48>(v4370)
  t460 = extract<47:40>(v4370)
  t461 = extract<39:32>(v4370)
  t462 = extract<31:24>(v4370)
  t463 = extract<23:16>(v4370)
  t464 = extract<15:8>(v4370)
  t465 = extract<63:56>(v4383)
  t466 = extract<55:48>(v4383)
  t467 = extract<47:40>(v4383)
  t468 = extract<39:32>(v4383)
  t469 = extract<31:24>(v4383)
  t470 = extract<23:16>(v4383)
  t471 = extract<15:8>(v4383)
  t472 = extract<63:56>(v4396)
  t473 = extract<55:48>(v4396)
  t474 = extract<47:40>(v4396)
  t475 = extract<39:32>(v4396)
  t476 = extract<31:24>(v4396)
  t477 = extract<23:16>(v4396)
  t478 = extract<15:8>(v4396)
  t479 = extract<63:56>(v4409)
  t480 = extract<55:48>(v4409)
  t481 = extract<47:40>(v4409)
  t482 = extract<39:32>(v4409)
  t483 = extract<31:24>(v4409)
  t484 = extract<23:16>(v4409)
  t485 = extract<15:8>(v4409)
  t486 = extract<63:56>(v4448)
  t487 = extract<55:48>(v4448)
  t488 = extract<47:40>(v4448)
  t489 = extract<39:32>(v4448)
  t490 = extract<31:24>(v4448)
  t491 = extract<23:16>(v4448)
  t492 = extract<15:8>(v4448)
  t493 = extract<63:56>(v4789)
  t494 = extract<55:48>(v4789)
  t495 = extract<47:40>(v4789)
  t496 = extract<39:32>(v4789)
  t497 = extract<31:24>(v4789)
  t498 = extract<23:16>(v4789)
  t499 = extract<15:8>(v4789)
  t500 = extract<63:56>(v8842)
  t501 = extract<55:48>(v8842)
  t502 = extract<47:40>(v8842)
  t503 = extract<39:32>(v8842)
  t504 = extract<31:24>(v8842)
  t505 = extract<23:16>(v8842)
  t506 = extract<15:8>(v8842)
  t507 = extract<63:56>(v9106)
  t508 = extract<55:48>(v9106)
  t509 = extract<47:40>(v9106)
  t510 = extract<39:32>(v9106)
  t511 = extract<31:24>(v9106)
  t512 = extract<23:16>(v9106)
  t513 = extract<15:8>(v9106)
  t514 = extract<63:56>(v9175)
  t515 = extract<55:48>(v9175)
  t516 = extract<47:40>(v9175)
  t517 = extract<39:32>(v9175)
  t518 = extract<31:24>(v9175)
  t519 = extract<23:16>(v9175)
  t520 = extract<15:8>(v9175)
  t521 = extract<63:56>(v10232)
  t522 = extract<55:48>(v10232)
  t523 = extract<47:40>(v10232)
  t524 = extract<39:32>(v10232)
  t525 = extract<31:24>(v10232)
  t526 = extract<23:16>(v10232)
  t527 = extract<15:8>(v10232)
  t528 = (v12864 - 0x10)
  t529 = (extract<31:0>(v12888) + zext<?>(v12897))
  t530 = extract<63:56>(v12928)
  t531 = extract<55:48>(v12928)
  t532 = extract<47:40>(v12928)
  t533 = extract<39:32>(v12928)
  t534 = extract<31:24>(v12928)
  t535 = extract<23:16>(v12928)
  t536 = extract<15:8>(v12928)
  t537 = extract<63:56>(v12949)
  t538 = extract<55:48>(v12949)
  t539 = extract<47:40>(v12949)
  t540 = extract<39:32>(v12949)
  t541 = extract<31:24>(v12949)
  t542 = extract<23:16>(v12949)
  t543 = extract<15:8>(v12949)
  t544 = extract<31:0>((0x10 + v12998))
  t545 = (v13000 & 0xfffffff)
  t546 = (v13003 - 0x10)
  t547 = (extract<31:0>(v13013) + extract<31:0>(v13035))
  t548 = extract<63:56>(v12998)
  t549 = extract<55:48>(v12998)
  t550 = extract<47:40>(v12998)
  t551 = extract<39:32>(v12998)
  t552 = extract<31:24>(v12998)
  t553 = extract<23:16>(v12998)
  t554 = extract<15:8>(v12998)
  t555 = (v13037 & 0xfffffff)
  t556 = ((((v13029 == 1) ? 0x1 : 0x0) & ((v13087 == 1) ? 0x1 : 0x0)) + extract<7:0>(v13075))
  t557 = zext<?>(v13115)
  t558 = extract<63:56>(v13126)
  t559 = extract<55:48>(v13126)
  t560 = extract<47:40>(v13126)
  t561 = extract<39:32>(v13126)
  t562 = extract<31:24>(v13126)
  t563 = extract<23:16>(v13126)
  t564 = extract<15:8>(v13126)
  t565 = extract<63:56>(v12919)
  t566 = extract<55:48>(v12919)
  t567 = extract<47:40>(v12919)
  t568 = extract<39:32>(v12919)
  t569 = extract<31:24>(v12919)
  t570 = extract<23:16>(v12919)
  t571 = extract<15:8>(v12919)
  t572 = extract<63:56>(v13157)
  t573 = extract<55:48>(v13157)
  t574 = extract<47:40>(v13157)
  t575 = extract<39:32>(v13157)
  t576 = extract<31:24>(v13157)
  t577 = extract<23:16>(v13157)
  t578 = extract<15:8>(v13157)
  t579 = extract<63:56>(v13178)
  t580 = extract<55:48>(v13178)
  t581 = extract<47:40>(v13178)
  t582 = extract<39:32>(v13178)
  t583 = extract<31:24>(v13178)
  t584 = extract<23:16>(v13178)
  t585 = extract<15:8>(v13178)
  t586 = extract<63:56>(v13239)
  t587 = extract<55:48>(v13239)
  t588 = extract<47:40>(v13239)
  t589 = extract<39:32>(v13239)
  t590 = extract<31:24>(v13239)
  t591 = extract<23:16>(v13239)
  t592 = extract<15:8>(v13239)
  t593 = extract<63:56>(v13260)
  t594 = extract<55:48>(v13260)
  t595 = extract<47:40>(v13260)
  t596 = extract<39:32>(v13260)
  t597 = extract<31:24>(v13260)
  t598 = extract<23:16>(v13260)
  t599 = extract<15:8>(v13260)
  t600 = extract<63:56>(v13321)
  t601 = extract<55:48>(v13321)
  t602 = extract<47:40>(v13321)
  t603 = extract<39:32>(v13321)
  t604 = extract<31:24>(v13321)
  t605 = extract<23:16>(v13321)
  t606 = extract<15:8>(v13321)
  t607 = extract<63:56>(v13340)
  t608 = extract<55:48>(v13340)
  t609 = extract<47:40>(v13340)
  t610 = extract<39:32>(v13340)
  t611 = extract<31:24>(v13340)
  t612 = extract<23:16>(v13340)
  t613 = extract<15:8>(v13340)
  t614 = extract<31:0>(v13376)
  t615 = extract<31:0>(v13440)
  t616 = extract<31:0>(v13507)
  t617 = extract<63:56>(v13546)
  t618 = extract<55:48>(v13546)
  t619 = extract<47:40>(v13546)
  t620 = extract<39:32>(v13546)
  t621 = extract<31:24>(v13546)
  t622 = extract<23:16>(v13546)
  t623 = extract<15:8>(v13546)
  t624 = (v13574 - v13581)
  t625 = extract<31:0>(v13598)
  t626 = ((v13596 == 1) ? 0x1 : 0x0)
  t627 = extract<63:56>(v12858)
  t628 = extract<55:48>(v12858)
  t629 = extract<47:40>(v12858)
  t630 = extract<39:32>(v12858)
  t631 = extract<31:24>(v12858)
  t632 = extract<23:16>(v12858)
  t633 = extract<15:8>(v12858)
  t634 = extract<31:0>(v13638)
  t635 = (v13677 - v13684)
  t636 = extract<31:0>(v13701)
  t637 = extract<31:0>(v13727)
  t638 = (extract<31:0>(v13701) & v13600)
  t639 = extract<31:24>(v13773)
  t640 = extract<23:16>(v13773)
  t641 = extract<15:8>(v13773)
  t642 = (v13766 - v13790)
  t643 = extract<31:0>(v13807)
  t644 = extract<31:0>(v13842)
  t645 = (v13773 & extract<31:0>(v13807))
  t646 = extract<63:56>(v13935)
  t647 = extract<55:48>(v13935)
  t648 = extract<47:40>(v13935)
  t649 = extract<39:32>(v13935)
  t650 = extract<31:24>(v13934)
  t651 = extract<23:16>(v13934)
  t652 = extract<15:8>(v13934)
  t653 = extract<31:0>(v14363)
  t654 = extract<63:56>(v14410)
  t655 = extract<55:48>(v14410)
  t656 = extract<47:40>(v14410)
  t657 = extract<39:32>(v14410)
  t658 = extract<31:24>(v14410)
  t659 = extract<23:16>(v14410)
  t660 = extract<15:8>(v14410)
  t661 = extract<31:0>(v14450)
  t662 = extract<63:56>(v14571)
  t663 = extract<55:48>(v14571)
  t664 = extract<47:40>(v14571)
  t665 = extract<39:32>(v14571)
  t666 = extract<31:24>(v14571)
  t667 = extract<23:16>(v14571)
  t668 = extract<15:8>(v14571)
  t669 = extract<31:0>(v14619)
  t670 = extract<63:56>(v14662)
  t671 = extract<55:48>(v14662)
  t672 = extract<47:40>(v14662)
  t673 = extract<39:32>(v14662)
  t674 = extract<31:24>(v14662)
  t675 = extract<23:16>(v14662)
  t676 = extract<15:8>(v14662)
  t677 = extract<63:56>(v14677)
  t678 = extract<55:48>(v14677)
  t679 = extract<47:40>(v14677)
  t680 = extract<39:32>(v14677)
  t681 = extract<31:24>(v14677)
  t682 = extract<23:16>(v14677)
  t683 = extract<15:8>(v14677)
  t684 = extract<63:56>(v14716)
  t685 = extract<55:48>(v14716)
  t686 = extract<47:40>(v14716)
  t687 = extract<39:32>(v14716)
  t688 = extract<31:24>(v14716)
  t689 = extract<23:16>(v14716)
  t690 = extract<15:8>(v14716)
  t691 = extract<63:56>(v14779)
  t692 = extract<55:48>(v14779)
  t693 = extract<47:40>(v14779)
  t694 = extract<39:32>(v14779)
  t695 = extract<31:24>(v14779)
  t696 = extract<23:16>(v14779)
  t697 = extract<15:8>(v14779)
  t698 = ((v14784 == 1) ? 0x1 : 0x0)
  t699 = extract<31:0>(v14820)
  t700 = extract<31:0>(v14589)
  t701 = extract<63:56>(v14892)
  t702 = extract<55:48>(v14892)
  t703 = extract<47:40>(v14892)
  t704 = extract<39:32>(v14892)
  t705 = extract<31:24>(v14892)
  t706 = extract<23:16>(v14892)
  t707 = extract<15:8>(v14892)
  t708 = extract<31:0>(v14910)
  t709 = extract<31:0>(v14936)
  t710 = extract<63:56>(v15002)
  t711 = extract<55:48>(v15002)
  t712 = extract<47:40>(v15002)
  t713 = extract<39:32>(v15002)
  t714 = extract<31:24>(v15002)
  t715 = extract<23:16>(v15002)
  t716 = extract<15:8>(v15002)
  t717 = extract<63:56>(v14553)
  t718 = extract<55:48>(v14553)
  t719 = extract<47:40>(v14553)
  t720 = extract<39:32>(v14553)
  t721 = extract<31:24>(v14553)
  t722 = extract<23:16>(v14553)
  t723 = extract<15:8>(v14553)
  t724 = ((((v14576 == 1) ? 0x1 : 0x0) & ((v14784 == 1) ? 0x1 : 0x0)) & 0x1)
  t725 = zext<?>(v15179)
  t726 = (v15180 & extract<31:0>(v14910))
  t727 = extract<63:56>(v15184)
  t728 = extract<55:48>(v15184)
  t729 = extract<47:40>(v15184)
  t730 = extract<39:32>(v15184)
  t731 = extract<31:24>(v15183)
  t732 = extract<23:16>(v15183)
  t733 = extract<15:8>(v15183)
  t734 = extract<63:56>(v15634)
  t735 = extract<55:48>(v15634)
  t736 = extract<47:40>(v15634)
  t737 = extract<39:32>(v15634)
  t738 = extract<31:24>(v15634)
  t739 = extract<23:16>(v15634)
  t740 = extract<15:8>(v15634)
  t741 = (0x3e & extract<31:0>(v13807))
  t742 = (v15688 & v13773)
  t743 = (v15696 & 0x3e)
  t744 = (v15724 | v15183)
  t745 = (0x3f & v15734)
  t746 = (v15744 & 0x1)
  t747 = extract<63:56>(v15783)
  t748 = extract<55:48>(v15783)
  t749 = extract<47:40>(v15783)
  t750 = extract<39:32>(v15783)
  t751 = extract<31:24>(v15783)
  t752 = extract<23:16>(v15783)
  t753 = extract<15:8>(v15783)
  t754 = extract<63:56>(v16112)
  t755 = extract<55:48>(v16112)
  t756 = extract<47:40>(v16112)
  t757 = extract<39:32>(v16112)
  t758 = extract<31:24>(v16112)
  t759 = extract<23:16>(v16112)
  t760 = extract<15:8>(v16112)
  t761 = (0x3e & ((v16210 == 0) ? 0x1 : 0x0))
  t762 = zext<?>(v16228)
  t763 = extract<63:56>(v16243)
  t764 = extract<55:48>(v16243)
  t765 = extract<47:40>(v16243)
  t766 = extract<39:32>(v16243)
  t767 = extract<31:24>(v16243)
  t768 = extract<23:16>(v16243)
  t769 = extract<15:8>(v16243)
  t770 = (((v13805 == 1) ? 0x1 : 0x0) & v13707)
  t771 = zext<?>(v16375)
  t772 = (v16376 & extract<31:0>(v13598))
  t773 = extract<63:56>(v16380)
  t774 = extract<55:48>(v16380)
  t775 = extract<47:40>(v16380)
  t776 = extract<39:32>(v16380)
  t777 = extract<31:24>(v16379)
  t778 = extract<23:16>(v16379)
  t779 = extract<15:8>(v16379)
  t780 = ((((v14897 == 1) ? 0x1 : 0x0) & ((v14784 == 1) ? 0x1 : 0x0)) & 0x1)
  t781 = zext<?>(v16632)
  t782 = (extract<31:0>(v16636) & v16633)
  t783 = (v16638 | 0x1)
  t784 = extract<63:56>(v16654)
  t785 = extract<55:48>(v16654)
  t786 = extract<47:40>(v16654)
  t787 = extract<39:32>(v16654)
  t788 = extract<31:24>(v16646)
  t789 = extract<23:16>(v16646)
  t790 = extract<15:8>(v16646)
  t791 = concat(0xffffffffffffffff, v13340)
  t792 = concat(0x0, v13321)
  t793 = concat(v13340, v13321)
  t794 = extract<7:0>(v13340)
  t795 = extract<63:56>(v16996)
  t796 = extract<55:48>(v16996)
  t797 = extract<47:40>(v16996)
  t798 = extract<39:32>(v16996)
  t799 = extract<31:24>(v16996)
  t800 = extract<23:16>(v16996)
  t801 = extract<15:8>(v16996)
  t802 = extract<63:56>(v17039)
  t803 = extract<55:48>(v17039)
  t804 = extract<47:40>(v17039)
  t805 = extract<39:32>(v17039)
  t806 = extract<31:24>(v17039)
  t807 = extract<23:16>(v17039)
  t808 = extract<15:8>(v17039)
  t809 = extract<63:56>(v17054)
  t810 = extract<55:48>(v17054)
  t811 = extract<47:40>(v17054)
  t812 = extract<39:32>(v17054)
  t813 = extract<31:24>(v17054)
  t814 = extract<23:16>(v17054)
  t815 = extract<15:8>(v17054)
  t816 = extract<63:56>(v17077)
  t817 = extract<55:48>(v17077)
  t818 = extract<47:40>(v17077)
  t819 = extract<39:32>(v17077)
  t820 = extract<31:24>(v17077)
  t821 = extract<23:16>(v17077)
  t822 = extract<15:8>(v17077)
  t823 = extract<63:56>(v17104)
  t824 = extract<55:48>(v17104)
  t825 = extract<47:40>(v17104)
  t826 = extract<39:32>(v17104)
  t827 = extract<31:24>(v17104)
  t828 = extract<23:16>(v17104)
  t829 = extract<15:8>(v17104)
  t830 = extract<63:56>(v17139)
  t831 = extract<55:48>(v17139)
  t832 = extract<47:40>(v17139)
  t833 = extract<39:32>(v17139)
  t834 = extract<31:24>(v17139)
  t835 = extract<23:16>(v17139)
  t836 = extract<15:8>(v17139)
  t837 = extract<63:56>(v17170)
  t838 = extract<55:48>(v17170)
  t839 = extract<47:40>(v17170)
  t840 = extract<39:32>(v17170)
  t841 = extract<31:24>(v17170)
  t842 = extract<23:16>(v17170)
  t843 = extract<15:8>(v17170)
  t844 = extract<63:56>(v17199)
  t845 = extract<55:48>(v17199)
  t846 = extract<47:40>(v17199)
  t847 = extract<39:32>(v17199)
  t848 = extract<31:24>(v17199)
  t849 = extract<23:16>(v17199)
  t850 = extract<15:8>(v17199)
  t851 = extract<63:56>(v17232)
  t852 = extract<55:48>(v17232)
  t853 = extract<47:40>(v17232)
  t854 = extract<39:32>(v17232)
  t855 = extract<31:24>(v17232)
  t856 = extract<23:16>(v17232)
  t857 = extract<15:8>(v17232)
  t858 = extract<63:56>(v17251)
  t859 = extract<55:48>(v17251)
  t860 = extract<47:40>(v17251)
  t861 = extract<39:32>(v17251)
  t862 = extract<31:24>(v17251)
  t863 = extract<23:16>(v17251)
  t864 = extract<15:8>(v17251)
  t865 = extract<63:56>(v16337)
  t866 = extract<55:48>(v16337)
  t867 = extract<47:40>(v16337)
  t868 = extract<39:32>(v16337)
  t869 = extract<31:24>(v16337)
  t870 = extract<23:16>(v16337)
  t871 = extract<15:8>(v16337)
  t872 = extract<63:56>(v16899)
  t873 = extract<55:48>(v16899)
  t874 = extract<47:40>(v16899)
  t875 = extract<39:32>(v16899)
  t876 = extract<31:24>(v16899)
  t877 = extract<23:16>(v16899)
  t878 = extract<15:8>(v16899)
  t879 = extract<63:56>(v16891)
  t880 = extract<55:48>(v16891)
  t881 = extract<47:40>(v16891)
  t882 = extract<39:32>(v16891)
  t883 = extract<31:24>(v16891)
  t884 = extract<23:16>(v16891)
  t885 = extract<15:8>(v16891)
  t886 = extract<63:56>(v17489)
  t887 = extract<55:48>(v17489)
  t888 = extract<47:40>(v17489)
  t889 = extract<39:32>(v17489)
  t890 = extract<31:24>(v17489)
  t891 = extract<23:16>(v17489)
  t892 = extract<15:8>(v17489)
  t893 = extract<63:56>(v17542)
  t894 = extract<55:48>(v17542)
  t895 = extract<47:40>(v17542)
  t896 = extract<39:32>(v17542)
  t897 = extract<31:24>(v17542)
  t898 = extract<23:16>(v17542)
  t899 = extract<15:8>(v17542)
  t900 = extract<63:56>(v17534)
  t901 = extract<55:48>(v17534)
  t902 = extract<47:40>(v17534)
  t903 = extract<39:32>(v17534)
  t904 = extract<31:24>(v17534)
  t905 = extract<23:16>(v17534)
  t906 = extract<15:8>(v17534)
  t907 = extract<63:56>(v17662)
  t908 = extract<55:48>(v17662)
  t909 = extract<47:40>(v17662)
  t910 = extract<39:32>(v17662)
  t911 = extract<31:24>(v17662)
  t912 = extract<23:16>(v17662)
  t913 = extract<15:8>(v17662)
  t914 = concat(v17394, v17395, v17396, v17397, v17398, v17399, v17400, v17401, v17463, v17464, v17465, v17466, v17467, v17468, v17469, v17470)
  t915 = concat(v17551, v17552, v17553, v17554, v17555, v17556, v17557, v17558, v17562, v17563, v17564, v17565, v17566, v17567, v17568, v17569)
  t916 = extract<63:56>(v17911)
  t917 = extract<55:48>(v17911)
  t918 = extract<47:40>(v17911)
  t919 = extract<39:32>(v17911)
  t920 = extract<31:24>(v17911)
  t921 = extract<23:16>(v17911)
  t922 = extract<15:8>(v17911)
  t923 = extract<63:56>(v17915)
  t924 = extract<55:48>(v17915)
  t925 = extract<47:40>(v17915)
  t926 = extract<39:32>(v17915)
  t927 = extract<31:24>(v17915)
  t928 = extract<23:16>(v17915)
  t929 = extract<15:8>(v17915)
  t930 = extract<63:56>(v17931)
  t931 = extract<55:48>(v17931)
  t932 = extract<47:40>(v17931)
  t933 = extract<39:32>(v17931)
  t934 = extract<31:24>(v17931)
  t935 = extract<23:16>(v17931)
  t936 = extract<15:8>(v17931)
  t937 = extract<63:56>(v17889)
  t938 = extract<55:48>(v17889)
  t939 = extract<47:40>(v17889)
  t940 = extract<39:32>(v17889)
  t941 = extract<31:24>(v17889)
  t942 = extract<23:16>(v17889)
  t943 = extract<15:8>(v17889)
  t944 = extract<63:56>(v17923)
  t945 = extract<55:48>(v17923)
  t946 = extract<47:40>(v17923)
  t947 = extract<39:32>(v17923)
  t948 = extract<31:24>(v17923)
  t949 = extract<23:16>(v17923)
  t950 = extract<15:8>(v17923)
  t951 = extract<7:0>(v18200)
  t952 = (0x2 * extract<7:0>(v18200))
  t953 = (0x3 * extract<7:0>(v18200))
  t954 = (0x4 * extract<7:0>(v18200))
  t955 = (0x5 * extract<7:0>(v18200))
  t956 = (0x6 * extract<7:0>(v18200))
  t957 = (0x7 * extract<7:0>(v18200))
  t958 = (0x8 * extract<7:0>(v18200))
  t959 = (0x9 * extract<7:0>(v18200))
  t960 = (0xa * extract<7:0>(v18200))
  t961 = (0xb * extract<7:0>(v18200))
  t962 = (0xc * extract<7:0>(v18200))
  t963 = (0xd * extract<7:0>(v18200))
  t964 = (0xe * extract<7:0>(v18200))
  t965 = (0xf * extract<7:0>(v18200))
  t966 = (0x10 * extract<7:0>(v18200))
  t967 = (0x11 * extract<7:0>(v18200))
  t968 = (0x12 * extract<7:0>(v18200))
  t969 = (0x13 * extract<7:0>(v18200))
  t970 = (0x14 * extract<7:0>(v18200))
  t971 = (0x15 * extract<7:0>(v18200))
  t972 = (0x16 * extract<7:0>(v18200))
  t973 = (0x17 * extract<7:0>(v18200))
  t974 = (0x18 * extract<7:0>(v18200))
  t975 = (0x19 * extract<7:0>(v18200))
  t976 = (0x1a * extract<7:0>(v18200))
  t977 = (0x1b * extract<7:0>(v18200))
  t978 = (0x1c * extract<7:0>(v18200))
  t979 = (0x1d * extract<7:0>(v18200))
  t980 = (0x1e * extract<7:0>(v18200))
  t981 = (0x1f * extract<7:0>(v18200))
  t982 = (0x20 * extract<7:0>(v18200))
  t983 = (0x21 * extract<7:0>(v18200))
  t984 = (0x22 * extract<7:0>(v18200))
  t985 = (0x23 * extract<7:0>(v18200))
  t986 = (0x24 * extract<7:0>(v18200))
  t987 = (0x25 * extract<7:0>(v18200))
  t988 = (0x26 * extract<7:0>(v18200))
  t989 = (0x27 * extract<7:0>(v18200))
  t990 = (0x28 * extract<7:0>(v18200))
  t991 = (0x29 * extract<7:0>(v18200))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180171c11: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c667ba: mov rbp, rsp
    rbp = v2770;

    // 0x180c667c4: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180c667e8: mov rcx, r8
    rcx = v2792;

    // 0x180c6680e: or rdi, rax
    rdi = v2827;

    // 0x180c66811: mov rax, r8
    rax = v2792;

    // 0x180c6683e: mov r10, r8
    r10 = v2792;

    // 0x180c66841: xor r10, r9
    r10 = v2967;

    // 0x180c66848: mov rax, r10
    rax = v2978;

    // 0x180c6684f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180c66862: mov rsi, r10
    rsi = v2978;

    // 0x180c66870: or rdi, rdx
    rdi = v2960;

    // 0x180c6687d: mov rbx, r8
    rbx = v2792;

    // 0x180c66880: xor rbx, r11
    rbx = v3037;

    // 0x180c66887: mov rax, rbx
    rax = v3048;

    // 0x180c6688e: mov rdx, rbx
    rdx = v3048;

    // 0x180c668b7: mov r10, r8
    r10 = v2792;

    // 0x180c668ba: xor r10, r9
    r10 = v3110;

    // 0x180c668c1: mov rax, r10
    rax = v3121;

    // 0x180c668c8: mov r11, r10
    r11 = v3121;

    // 0x180c66917: mov r10, r8
    r10 = v2792;

    // 0x180c6691a: xor r10, r9
    r10 = v3220;

    // 0x180c66921: mov rax, r10
    rax = v3231;

    // 0x180c66928: mov r11, r10
    r11 = v3231;

    // 0x180c6695f: add r12, rdi
    r12 = v3030;

    // 0x180c66998: mov rcx, r8
    rcx = v2792;

    // 0x180c669a6: mov rdx, r14
    rdx = v3392;

    // 0x180c669ac: mov r11, r8
    r11 = v2792;

    // 0x180c669c8: mov r9, r8
    r9 = v2792;

    // 0x180c669cb: xor r9, rdi
    r9 = v3439;

    // 0x180c669d2: mov rax, r9
    rax = v3450;

    // 0x180c669e3: mov rsi, r9
    rsi = v3450;

    // 0x180c669f5: or r11, rdx
    r11 = v3396;

    // 0x180c66a09: mov rdi, r8
    rdi = v2792;

    // 0x180c66a0c: xor rdi, rdx
    rdi = v3524;

    // 0x180c66a13: mov rax, rdi
    rax = v3535;

    // 0x180c66a1a: mov r9, rdi
    r9 = v3535;

    // 0x180c66a49: mov r9, r8
    r9 = v2792;

    // 0x180c66a4c: xor r9, rdi
    r9 = v3595;

    // 0x180c66a53: mov rax, r9
    rax = v3606;

    // 0x180c66a5a: mov r10, r9
    r10 = v3606;

    // 0x180c66a79: mov rbx, rsi
    rbx = v3520;

    // 0x180c66ab1: mov r9, r8
    r9 = v2792;

    // 0x180c66ab4: xor r9, rdx
    r9 = v3718;

    // 0x180c66abb: mov rax, r9
    rax = v3729;

    // 0x180c66ac2: mov r10, r9
    r10 = v3729;

    // 0x180c66b03: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3318;

    // 0x180c66b0a: add r11, rdi
    r11 = v3810;

    // 0x180c66b35: sub r15, r11
    r15 = v3890;

    // 0x180c66b38: imul r15, rcx
    r15 = v3898;

    // 0x180c66b4d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x180c66b66: sub rax, r8
    rax = v3951;

    // 0x180c66b70: mov rcx, qword ptr [rbp - 8]
    rcx = v3296;

    // 0x180c66b83: sub r10, rcx
    r10 = v3989;

    // 0x180c66b8e: add rax, r10
    rax = v4001;

    // 0x180c66b98: mov rbx, r8
    rbx = v2792;

    // 0x180c66b9b: mov rsi, r8
    rsi = v2792;

    // 0x180c66bc7: mov rax, r8
    rax = v2792;

    // 0x180c66bca: xor rax, r9
    rax = v4073;

    // 0x180c66bd1: mov rdx, rax
    rdx = v4084;

    // 0x180c66be1: mov r8, rdi
    r8 = v3930;

    // 0x180c66be4: mov r12, rax
    r12 = v4084;

    // 0x180c66bf5: or rbx, r14
    rbx = v4050;

    // 0x180c66c09: mov r9, rsi
    r9 = v4028;

    // 0x180c66c0c: xor r9, rdx
    r9 = v4161;

    // 0x180c66c13: mov rax, r9
    rax = v4172;

    // 0x180c66c1a: mov r14, r9
    r14 = v4172;

    // 0x180c66c39: mov r13, rsi
    r13 = v4028;

    // 0x180c66c3c: sub rbx, rsi
    rbx = v4143;

    // 0x180c66c60: mov rax, rsi
    rax = v4028;

    // 0x180c66c6a: xor rax, rcx
    rax = v4273;

    // 0x180c66c71: mov rsi, rax
    rsi = v4295;

    // 0x180c66c78: mov rdx, rax
    rdx = v4295;

    // 0x180c66c8f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3318;

    // 0x180c66c93: add rcx, r11
    rcx = v4334;

    // 0x180c66c96: mov rsi, qword ptr [r8]
    rsi = v2710;

    // 0x180c66ca0: mov rsi, qword ptr [r8 + 0x50]
    rsi = v2234;

    // 0x180c66ca8: mov rsi, qword ptr [r8 + 0x78]
    rsi = v2048;

    // 0x180c66cb3: mov rsi, qword ptr [r8 + 0x80]
    rsi = v2049;

    // 0x180c66cc1: mov rsi, qword ptr [r8 + 0xb8]
    rsi = v2054;

    // 0x180c66ccf: mov rsi, qword ptr [r8 + 0x120]
    rsi = v2058;

    // 0x180c66cf9: mov rsi, qword ptr [r8 + 0x178]
    rsi = v2057;

    // 0x180c66d31: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4212;

    // 0x180c66d57: xor r13, rdx
    r13 = v4530;

    // 0x180c66d5e: mov rax, r13
    rax = v4539;

    // 0x180c66d65: mov r15, r13
    r15 = v4539;

    // 0x180c66daf: imul r9, rcx
    r9 = v4229;

    // 0x180c66db6: sub r9, qword ptr [rbp - 0xe8]
    r9 = v4653;

    // 0x180c66dbd: sub r9, r10
    r9 = v4661;

    // 0x180c66dca: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2991;

    // 0x180c66dee: mov r13, qword ptr [rbp - 0x50]
    r13 = v3368;

    // 0x180c66df2: imul rdx, r13
    rdx = v4707;

    // 0x180c66df6: sub rsi, rax
    rsi = t1;

    // 0x180c66df9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4357;

    // 0x180c66dfd: sub rsi, rdx
    rsi = t2;

    // 0x180c66e00: sub rsi, rdi
    rsi = t3;

    // 0x180c66e0d: add rcx, rsi
    rcx = t4;

    // 0x180c66e23: mov rax, qword ptr [rbp - 0x48]
    rax = v3875;

    // 0x180c66e27: imul rcx, rax
    rcx = v4749;

    // 0x180c66e2b: add rdx, rcx
    rdx = t5;

    // 0x180c66e2e: imul r9, rax
    r9 = v4669;

    // 0x180c66e32: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4028;

    // 0x180c66e47: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2836;

    // 0x180c66e59: or rax, rcx
    rax = v4807;

    // 0x180c66e61: mov r14, qword ptr [rbp - 0x28]
    r14 = v2915;

    // 0x180c66e6b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4007;

    // 0x180c66e8a: or rax, rcx
    rax = v4901;

    // 0x180c66e91: mov rcx, rdx
    rcx = v4915;

    // 0x180c66e97: mov r11, qword ptr [rbp - 8]
    r11 = v3296;

    // 0x180c66e9f: add rcx, rax
    rcx = v4908;

    // 0x180c66eb7: mov r9, qword ptr [rbp - 0x40]
    r9 = v3405;

    // 0x180c66ec5: or rsi, rax
    rsi = v4945;

    // 0x180c66ec8: mov rax, rdx
    rax = v4915;

    // 0x180c66ece: mov r15, qword ptr [rbp - 0x58]
    r15 = v3803;

    // 0x180c66ed9: add rsi, rax
    rsi = v4998;

    // 0x180c66eea: add rcx, rsi
    rcx = v4933;

    // 0x180c66eed: sub rdx, rsi
    rdx = v5024;

    // 0x180c66ef0: mov r10, qword ptr [rbp - 0x20]
    r10 = v2991;

    // 0x180c66f05: mov rdi, r13
    rdi = v4715;

    // 0x180c66f0b: mov r12, qword ptr [rbp - 0x48]
    r12 = v3875;

    // 0x180c66f0f: imul rdx, r12
    rdx = v5040;

    // 0x180c66f18: mov r13, r8
    r13 = v4801;

    // 0x180c66f31: mov rsi, rdx
    rsi = v5139;

    // 0x180c66f38: or rcx, rsi
    rcx = v5115;

    // 0x180c66f5d: or rcx, rax
    rcx = v5192;

    // 0x180c66f64: mov rax, rsi
    rax = v5206;

    // 0x180c66f6e: mov r8, r11
    r8 = v4927;

    // 0x180c66f71: add rax, rcx
    rax = v5199;

    // 0x180c66f89: mov r11, r9
    r11 = v4960;

    // 0x180c66f96: or rdx, rcx
    rdx = v5236;

    // 0x180c66f99: mov rcx, rsi
    rcx = v5206;

    // 0x180c66fa3: mov r9, r15
    r9 = v4996;

    // 0x180c66fa9: add rdx, rcx
    rdx = v5287;

    // 0x180c66fba: add rax, rdx
    rax = v5224;

    // 0x180c66fbd: sub rcx, rdx
    rcx = v5315;

    // 0x180c66fcc: mov r15, r10
    r15 = v5048;

    // 0x180c66fe8: imul rcx, r12
    rcx = v5331;

    // 0x180c67008: or rdx, rax
    rdx = v5410;

    // 0x180c67029: or rdx, rax
    rdx = v5487;

    // 0x180c67030: mov rax, r10
    rax = v5501;

    // 0x180c67036: mov rsi, rdx
    rsi = v5494;

    // 0x180c67063: or rdx, rcx
    rdx = v5534;

    // 0x180c67066: mov rcx, r10
    rcx = v5501;

    // 0x180c67073: mov r11, r9
    r11 = v5291;

    // 0x180c67076: add rcx, rdx
    rcx = v5583;

    // 0x180c67079: sub rcx, rax
    rcx = v5597;

    // 0x180c6707c: mov rdx, r13
    rdx = v5109;

    // 0x180c67090: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3953;

    // 0x180c67097: imul r8, qword ptr [rbp - 0x98]
    r8 = v5645;

    // 0x180c670a2: sub r8, rax
    r8 = v5651;

    // 0x180c670a5: add rax, rsi
    rax = v5513;

    // 0x180c670a8: mov rbx, rdi
    rbx = v5081;

    // 0x180c670af: add rax, rcx
    rax = v5667;

    // 0x180c670b2: sub r8, rcx
    r8 = v5659;

    // 0x180c670e6: imul rsi, rdi
    rsi = v5736;

    // 0x180c67125: imul rdi, r12
    rdi = v5786;

    // 0x180c6712c: imul r8, r12
    r8 = v5689;

    // 0x180c67130: mov r10, r12
    r10 = v5091;

    // 0x180c6714a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2836;

    // 0x180c67153: mov rdx, rsi
    rdx = v5879;

    // 0x180c6715a: or rcx, rdx
    rcx = v5853;

    // 0x180c6717f: or rcx, rax
    rcx = v5929;

    // 0x180c67186: mov rax, rsi
    rax = v5952;

    // 0x180c67191: add rax, rcx
    rax = v5945;

    // 0x180c671a9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3405;

    // 0x180c671b6: or rdx, rcx
    rdx = v5980;

    // 0x180c671b9: mov rcx, rsi
    rcx = v5952;

    // 0x180c671bc: mov r12, rsi
    r12 = v5952;

    // 0x180c671c9: add rdx, rcx
    rdx = v6033;

    // 0x180c671cc: mov r14, rbx
    r14 = v5675;

    // 0x180c671da: mov rcx, rbx
    rcx = v6059;

    // 0x180c671e0: add rax, rdx
    rax = v5968;

    // 0x180c671e3: sub rcx, rdx
    rcx = v6063;

    // 0x180c671f2: mov r9, r15
    r9 = v5350;

    // 0x180c6720f: imul rcx, r10
    rcx = v6079;

    // 0x180c6721e: mov r15, qword ptr [rbp - 0x60]
    r15 = v3374;

    // 0x180c67227: mov r14, rdi
    r14 = v5995;

    // 0x180c67231: or rcx, rax
    rcx = v6154;

    // 0x180c67234: mov rdi, r12
    rdi = v6023;

    // 0x180c67247: mov rax, rbx
    rax = v6059;

    // 0x180c6724d: sub rax, rdi
    rax = v6222;

    // 0x180c67253: imul rax, rsi
    rax = v6230;

    // 0x180c67293: mov r11, r14
    r11 = v6173;

    // 0x180c67299: add rcx, rdi
    rcx = v6190;

    // 0x180c672a4: or rdx, r9
    rdx = v6293;

    // 0x180c672ab: mov rdi, rcx
    rdi = v6353;

    // 0x180c672b1: mov r10, qword ptr [rbp - 0x58]
    r10 = v3803;

    // 0x180c672c4: mov r9, r14
    r9 = v6382;

    // 0x180c672ca: sub r9, rdi
    r9 = v6386;

    // 0x180c672cd: imul r9, rsi
    r9 = v6394;

    // 0x180c672e2: mov r15, r11
    r15 = v6310;

    // 0x180c672ec: or rdi, r9
    rdi = v6419;

    // 0x180c672f6: mov r12, r10
    r12 = v6365;

    // 0x180c67303: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3932;

    // 0x180c67310: add rdi, rcx
    rdi = v6486;

    // 0x180c67313: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3368;

    // 0x180c67317: imul rdi, rcx
    rdi = v6494;

    // 0x180c67324: imul r10, qword ptr [rbp - 0x48]
    r10 = v6516;

    // 0x180c67348: mov rsi, r8
    rsi = v6273;

    // 0x180c6734b: mov r11, qword ptr [rbp - 0x90]
    r11 = v5513;

    // 0x180c67355: sbb rbx, r13
    rbx = v6281;

    // 0x180c67358: imul rbx, rcx
    rbx = v6584;

    // 0x180c6735c: imul rsi, rcx
    rsi = v6576;

    // 0x180c6736a: adc rbx, r13
    rbx = v6592;

    // 0x180c67374: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6320;

    // 0x180c6739a: or r15, rax
    r15 = v6663;

    // 0x180c673b6: sub r14, rax
    r14 = v6736;

    // 0x180c673c3: mov r11, r13
    r11 = v5109;

    // 0x180c673c6: xor r11, r9
    r11 = v6752;

    // 0x180c673cd: mov rax, r11
    rax = v6763;

    // 0x180c673d4: mov r10, r11
    r10 = v6763;

    // 0x180c673e6: imul r14, qword ptr [rbp - 0x10]
    r14 = v6744;

    // 0x180c673fc: mov r12, r13
    r12 = v5109;

    // 0x180c673ff: mov r15, r13
    r15 = v5109;

    // 0x180c67402: xor r12, rbx
    r12 = v6813;

    // 0x180c67409: mov rax, r12
    rax = v6826;

    // 0x180c67410: mov rsi, r12
    rsi = v6826;

    // 0x180c67436: mov r11, r13
    r11 = v5109;

    // 0x180c67439: xor r11, r9
    r11 = v6881;

    // 0x180c67440: mov rax, r11
    rax = v6892;

    // 0x180c67447: mov r12, r11
    r12 = v6892;

    // 0x180c67476: mov r11, r13
    r11 = v5109;

    // 0x180c67479: xor r11, r9
    r11 = v6952;

    // 0x180c67480: mov rax, r11
    rax = v6963;

    // 0x180c67487: mov r12, r11
    r12 = v6963;

    // 0x180c674ac: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2991;

    // 0x180c674ed: mov r12, r13
    r12 = v5109;

    // 0x180c674f0: xor r12, rbx
    r12 = v7091;

    // 0x180c674f7: mov rax, r12
    rax = v7102;

    // 0x180c674fe: mov r13, r12
    r13 = v7102;

    // 0x180c6750c: mov rax, qword ptr [rbp - 8]
    rax = v6367;

    // 0x180c67510: add rax, rdx
    rax = v6346;

    // 0x180c67513: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6402;

    // 0x180c67544: mov rsi, r15
    rsi = v6817;

    // 0x180c67547: xor rsi, rdx
    rsi = v7203;

    // 0x180c6754e: mov rax, rsi
    rax = v7214;

    // 0x180c67555: mov r8, rsi
    r8 = v7214;

    // 0x180c6757d: mov rsi, r8
    rsi = v7278;

    // 0x180c6758b: mov rax, qword ptr [rbp - 0x20]
    rax = v2991;

    // 0x180c6758f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3368;

    // 0x180c675a4: sub rdx, r9
    rdx = v7324;

    // 0x180c675a7: imul rdx, rax
    rdx = v7326;

    // 0x180c675ab: add rdx, r9
    rdx = v7334;

    // 0x180c675bb: mov r10, r15
    r10 = v6817;

    // 0x180c675be: xor r15, r11
    r15 = v7354;

    // 0x180c675c5: mov rax, r15
    rax = v7365;

    // 0x180c675cc: mov r9, r15
    r9 = v7365;

    // 0x180c675f7: mov r15, r10
    r15 = v7356;

    // 0x180c675fa: xor r15, r11
    r15 = v7419;

    // 0x180c67601: mov rax, r15
    rax = v7430;

    // 0x180c67608: mov rsi, r15
    rsi = v7430;

    // 0x180c6761c: mov rax, qword ptr [rbp - 0x58]
    rax = v3803;

    // 0x180c67650: mov r11, r10
    r11 = v7356;

    // 0x180c67653: xor r11, r9
    r11 = v7533;

    // 0x180c6765a: mov rax, r11
    rax = v7544;

    // 0x180c67661: mov r15, r11
    r15 = v7544;

    // 0x180c67690: mov r8, rcx
    r8 = v7621;

    // 0x180c676a4: mov r15, r10
    r15 = v7356;

    // 0x180c676a7: xor r15, r11
    r15 = v7636;

    // 0x180c676ae: mov rax, r15
    rax = v7647;

    // 0x180c676b5: mov r12, r15
    r12 = v7647;

    // 0x180c676ef: mov r8, rax
    r8 = v7728;

    // 0x180c67700: mov r15, r10
    r15 = v7356;

    // 0x180c67703: xor r15, r11
    r15 = v7748;

    // 0x180c6770a: mov rax, r15
    rax = v7759;

    // 0x180c67711: mov r9, r15
    r9 = v7759;

    // 0x180c67728: add r14, rdx
    r14 = v7338;

    // 0x180c6773f: mov rsi, r10
    rsi = v7356;

    // 0x180c67742: xor rsi, rdx
    rsi = v7837;

    // 0x180c67749: mov rax, rsi
    rax = v7848;

    // 0x180c67750: mov r12, rsi
    r12 = v7848;

    // 0x180c67783: mov rsi, r10
    rsi = v7356;

    // 0x180c67786: xor rsi, rdx
    rsi = v7904;

    // 0x180c6778d: mov rax, rsi
    rax = v7915;

    // 0x180c67794: mov r9, rsi
    r9 = v7915;

    // 0x180c6779f: shr r9, cl
    r9 = v7932;

    // 0x180c677ad: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3875;

    // 0x180c677b6: lea r8, [r14 + r13]
    r8 = v7810;

    // 0x180c677ce: imul rbx, rax
    rbx = v7978;

    // 0x180c6780d: mov rsi, r10
    rsi = v7356;

    // 0x180c67810: mov rax, r10
    rax = v7356;

    // 0x180c67813: xor rax, r9
    rax = v8042;

    // 0x180c6781a: mov r10, rax
    r10 = v8055;

    // 0x180c67821: mov r11, rax
    r11 = v8055;

    // 0x180c6782d: shr r11, cl
    r11 = v8072;

    // 0x180c6785a: mov rdi, rcx
    rdi = v8144;

    // 0x180c6786e: mov r10, rsi
    r10 = v8044;

    // 0x180c67871: xor r10, r9
    r10 = v8159;

    // 0x180c67878: mov rax, r10
    rax = v8170;

    // 0x180c6787f: mov r11, r10
    r11 = v8170;

    // 0x180c6788d: mov rax, qword ptr [rbp - 0x28]
    rax = v6693;

    // 0x180c67891: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6721;

    // 0x180c67898: add rax, rcx
    rax = v8203;

    // 0x180c6789b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6798;

    // 0x180c678e0: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4028;

    // 0x180c678e7: mov rax, r14
    rax = v8288;

    // 0x180c678ea: xor rax, rsi
    rax = v8286;

    // 0x180c678f1: mov r11, rax
    r11 = v8299;

    // 0x180c678f8: mov rdi, rax
    rdi = v8299;

    // 0x180c6791b: mov rax, rdi
    rax = v8345;

    // 0x180c6791e: mov r15, qword ptr [rbp - 0x138]
    r15 = v7810;

    // 0x180c67928: sub rax, r13
    rax = v8367;

    // 0x180c67945: mov rax, r14
    rax = v8288;

    // 0x180c67948: xor rax, rdi
    rax = v8401;

    // 0x180c6794f: mov rsi, rax
    rsi = v8412;

    // 0x180c67956: mov r12, rax
    r12 = v8412;

    // 0x180c6796e: mov rax, r12
    rax = v8456;

    // 0x180c67974: sub rax, r13
    rax = v8465;

    // 0x180c67982: mov r15, rcx
    r15 = v8483;

    // 0x180c6798c: sub rax, r11
    rax = v8507;

    // 0x180c679a6: add r8, r11
    r8 = v8541;

    // 0x180c679b6: mov r13, qword ptr [rbp - 0x98]
    r13 = v4631;

    // 0x180c679c1: imul rcx, r13
    rcx = v8525;

    // 0x180c679c8: mov r11, rsi
    r11 = v8580;

    // 0x180c679e3: mov r8, qword ptr [rbp - 0x170]
    r8 = v4370;

    // 0x180c679ea: mov r9, qword ptr [rbp - 0x168]
    r9 = v4409;

    // 0x180c679f1: sub r8, r9
    r8 = t6;

    // 0x180c679f4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7249;

    // 0x180c679f8: mov rcx, rbx
    rcx = v8624;

    // 0x180c67a03: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3405;

    // 0x180c67a0e: add r9, rcx
    r9 = v8614;

    // 0x180c67a11: sub rax, r9
    rax = t7;

    // 0x180c67a14: add rax, rdx
    rax = v8665;

    // 0x180c67a17: mov r14, qword ptr [rbp - 8]
    r14 = v7306;

    // 0x180c67a1b: imul rax, r14
    rax = v8673;

    // 0x180c67a1f: add rcx, rax
    rcx = v8683;

    // 0x180c67a22: sub r8, rcx
    r8 = t8;

    // 0x180c67a25: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7476;

    // 0x180c67a29: or rcx, qword ptr [rbp - 0x60]
    rcx = v7728;

    // 0x180c67a2d: mov rdx, r8
    rdx = v8695;

    // 0x180c67a3e: mov r10, qword ptr [rbp - 0x20]
    r10 = v2991;

    // 0x180c67a45: sub rsi, r9
    rsi = t9;

    // 0x180c67a48: sub rsi, rax
    rsi = t10;

    // 0x180c67a4b: sub rsi, rdx
    rsi = v8737;

    // 0x180c67a58: add rdi, rsi
    rdi = t11;

    // 0x180c67a5b: add rax, r9
    rax = t12;

    // 0x180c67a5e: sub r8, rdx
    r8 = v8695;

    // 0x180c67a61: add rax, rdx
    rax = v8763;

    // 0x180c67a64: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7986;

    // 0x180c67a68: imul rdi, rsi
    rdi = v8755;

    // 0x180c67a6c: sub r8, rdi
    r8 = t13;

    // 0x180c67a6f: add rax, rdi
    rax = t14;

    // 0x180c67a79: or r15, r13
    r15 = v8569;

    // 0x180c67a80: imul r8, r15
    r8 = v8793;

    // 0x180c67a84: add rax, r8
    rax = t15;

    // 0x180c67a87: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x180c67aa2: mov r11, qword ptr [rbp - 0x178]
    r11 = v4383;

    // 0x180c67aa9: sub r11, rax
    r11 = t16;

    // 0x180c67ab6: add r11, r15
    r11 = t17;

    // 0x180c67ab9: mov rdi, rbx
    rdi = v8624;

    // 0x180c67acd: add rax, rdi
    rax = v8876;

    // 0x180c67ae0: imul rdx, r14
    rdx = v8936;

    // 0x180c67ae4: add rdi, rdx
    rdi = v8944;

    // 0x180c67ae7: sub r11, rdi
    r11 = t18;

    // 0x180c67af4: mov r8, qword ptr [rbp - 0x158]
    r8 = v5519;

    // 0x180c67afe: mov r9, r11
    r9 = v8956;

    // 0x180c67b09: mov rdi, qword ptr [rbp - 0x198]
    rdi = v4030;

    // 0x180c67b1a: add r8, rdi
    r8 = v9006;

    // 0x180c67b20: sub r8, r9
    r8 = v9022;

    // 0x180c67b29: sub r11, r9
    r11 = v8956;

    // 0x180c67b2c: add rdx, r9
    rdx = v9046;

    // 0x180c67b2f: mov rdi, rsi
    rdi = v8787;

    // 0x180c67b32: imul r8, rsi
    r8 = v9038;

    // 0x180c67b36: sub r11, r8
    r11 = t19;

    // 0x180c67b49: imul r11, qword ptr [rbp - 0x40]
    r11 = v9076;

    // 0x180c67b4e: add rax, r11
    rax = t20;

    // 0x180c67b51: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2673;

    // 0x180c67b5f: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4028;

    // 0x180c67b66: mov rax, r11
    rax = v9127;

    // 0x180c67b69: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4396;

    // 0x180c67b70: sub rax, rsi
    rax = t21;

    // 0x180c67b73: mov rdx, rdi
    rdx = v9070;

    // 0x180c67b79: or rdx, r13
    rdx = v9143;

    // 0x180c67b7c: or rdx, rcx
    rdx = v9150;

    // 0x180c67b7f: or rdx, qword ptr [rbp - 0x68]
    rdx = v9157;

    // 0x180c67b83: imul rdx, rax
    rdx = v9133;

    // 0x180c67b87: add rdx, rsi
    rdx = t22;

    // 0x180c67b91: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4435;

    // 0x180c67b98: mov r8, qword ptr [rbp - 0x90]
    r8 = v5513;

    // 0x180c67ba2: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4422;

    // 0x180c67bac: mov r13, r11
    r13 = v9127;

    // 0x180c67baf: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4616;

    // 0x180c67bb6: mov rax, qword ptr [rbp - 0x48]
    rax = v3875;

    // 0x180c67bdf: mov rax, qword ptr [rbp - 0x148]
    rax = v7621;

    // 0x180c67be9: mov r11, qword ptr [rbp - 0x50]
    r11 = v3368;

    // 0x180c67bf8: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v8144;

    // 0x180c67c05: or rbx, rax
    rbx = v9297;

    // 0x180c67c08: mov rdx, r10
    rdx = v9236;

    // 0x180c67c24: mov r9, qword ptr [rbp - 0x18]
    r9 = v7249;

    // 0x180c67c28: or rdx, r9
    rdx = v9329;

    // 0x180c67c2e: mov rax, rbx
    rax = v9320;

    // 0x180c67c31: or rax, r11
    rax = v9354;

    // 0x180c67c34: or rax, rdx
    rax = v9381;

    // 0x180c67c37: imul rsi, rax
    rsi = v9208;

    // 0x180c67c3b: mul rdi
    rax = v9198;

    // 0x180c67c3e: mov r15, rax
    r15 = v9408;

    // 0x180c67c41: add rdx, rsi
    rdx = v9404;

    // 0x180c67c44: mov r10, r8
    r10 = v9196;

    // 0x180c67c4d: mov rdi, r9
    rdi = v9372;

    // 0x180c67c50: mov r11, r9
    r11 = v9372;

    // 0x180c67c53: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5626;

    // 0x180c67c5e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4357;

    // 0x180c67c65: mov r8, qword ptr [rbp - 0x160]
    r8 = v5708;

    // 0x180c67c6f: sub r8, rdi
    r8 = v9463;

    // 0x180c67c72: mov r9, r8
    r9 = v9471;

    // 0x180c67c82: imul r8, qword ptr [rbp - 8]
    r8 = v9483;

    // 0x180c67c87: lea r9, [rdi + r8]
    r9 = v9491;

    // 0x180c67c98: sub rsi, rdi
    rsi = v9513;

    // 0x180c67ca2: sub rsi, rcx
    rsi = v9529;

    // 0x180c67cb2: mov r8, r10
    r8 = v9497;

    // 0x180c67cb5: add r8, rcx
    r8 = v9559;

    // 0x180c67cb8: sub r14, rcx
    r14 = v9505;

    // 0x180c67cbb: imul rdi, qword ptr [rbp - 0x10]
    rdi = v9551;

    // 0x180c67cc6: imul r14, qword ptr [rbp - 0x40]
    r14 = v9589;

    // 0x180c67cce: mov rsi, r13
    rsi = v9216;

    // 0x180c67cd1: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v4463;

    // 0x180c67cd8: sub r8, r13
    r8 = v9611;

    // 0x180c67cdb: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v4450;

    // 0x180c67ce2: sbb r13, 0
    r13 = v9621;

    // 0x180c67ce6: mov r9, r11
    r9 = v9443;

    // 0x180c67cf1: mov rcx, r11
    rcx = v9637;

    // 0x180c67cf4: add rcx, rsi
    rcx = v9609;

    // 0x180c67cf7: mov rdi, rsi
    rdi = v9609;

    // 0x180c67cfa: mov rsi, r9
    rsi = v9633;

    // 0x180c67d01: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x180c67d0f: mov rax, qword ptr [rbp - 0xc0]
    rax = v6273;

    // 0x180c67d16: sub rax, rdi
    rax = v9676;

    // 0x180c67d19: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6281;

    // 0x180c67d20: sbb rdx, 0
    rdx = v9686;

    // 0x180c67d2b: sub rax, r11
    rax = v9678;

    // 0x180c67d2e: sbb rdx, r9
    rdx = v9688;

    // 0x180c67d38: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9329;

    // 0x180c67d3c: imul rdx, rdi
    rdx = v9715;

    // 0x180c67d40: imul rax, rdi
    rax = v9707;

    // 0x180c67d44: add rcx, rax
    rcx = v9740;

    // 0x180c67d47: mov rdi, rax
    rdi = v9740;

    // 0x180c67d4a: adc rsi, rdx
    rsi = v9736;

    // 0x180c67d4d: or rbx, qword ptr [rbp - 0xf8]
    rbx = v9259;

    // 0x180c67d54: or rbx, qword ptr [rbp - 0x50]
    rbx = v9762;

    // 0x180c67d58: sub r8, r11
    r8 = v9613;

    // 0x180c67d5b: mov rax, r13
    rax = v9623;

    // 0x180c67d5e: sbb rax, r9
    rax = v9784;

    // 0x180c67d64: sbb rax, rdx
    rax = v9786;

    // 0x180c67d6b: mov rdi, rax
    rdi = v9810;

    // 0x180c67d6e: mov rax, r8
    rax = v9794;

    // 0x180c67d71: mul rbx
    rax = v9816;

    // 0x180c67d74: add rdx, rdi
    rdx = v9814;

    // 0x180c67d8b: mov rbx, r10
    rbx = v9663;

    // 0x180c67d8e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7047;

    // 0x180c67d95: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7278;

    // 0x180c67dac: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7476;

    // 0x180c67db4: add rax, rcx
    rax = v9871;

    // 0x180c67db7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8345;

    // 0x180c67dce: mov r10, qword ptr [rbp - 0x68]
    r10 = v8483;

    // 0x180c67dd9: sub r12, rcx
    r12 = v9933;

    // 0x180c67df0: add rax, rcx
    rax = v9959;

    // 0x180c67e00: mov r11, qword ptr [rbp - 0x98]
    r11 = v8569;

    // 0x180c67e07: imul rdx, r11
    rdx = v9951;

    // 0x180c67e1f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7249;

    // 0x180c67e3f: add rcx, rdx
    rcx = v10024;

    // 0x180c67e42: imul rcx, qword ptr [rbp - 8]
    rcx = v10026;

    // 0x180c67e5b: sub rdx, rsi
    rdx = v10038;

    // 0x180c67e70: sub rdx, rdi
    rdx = v10060;

    // 0x180c67e80: imul r8, qword ptr [rbp - 0x10]
    r8 = v10092;

    // 0x180c67e99: sub rdx, r9
    rdx = v10104;

    // 0x180c67ea9: imul r10, r11
    r10 = v10136;

    // 0x180c67ead: add rax, qword ptr [rbp - 0x30]
    rax = v4357;

    // 0x180c67eb4: add rax, rsi
    rax = v10156;

    // 0x180c67eb7: add rax, rdi
    rax = v10164;

    // 0x180c67ebd: add rax, r9
    rax = v10180;

    // 0x180c67ed7: mov r12, rbx
    r12 = v9869;

    // 0x180c67ee1: pop rbp
    rbp = v2057;

    // 0x18103cf74: mov rbp, rsp
    rbp = v10237;

    // 0x18103cf7e: mov rdi, qword ptr [r12 + 0x170]
    rdi = v9601;

    // 0x18103cf99: mov rdx, rdi
    rdx = v10259;

    // 0x18103cfb7: mov rdx, rcx
    rdx = v10341;

    // 0x18103cfbe: or r9, rdx
    r9 = v10281;

    // 0x18103cfc1: mov rdx, rdi
    rdx = v10259;

    // 0x18103cfed: or r9, rax
    r9 = v10414;

    // 0x18103cffa: mov rsi, rdi
    rsi = v10259;

    // 0x18103cffd: xor rsi, rdx
    rsi = v10428;

    // 0x18103d004: mov rax, rsi
    rax = v10439;

    // 0x18103d00b: mov r15, qword ptr [r12 + 0x198]
    r15 = v9991;

    // 0x18103d01c: mov r10, rsi
    r10 = v10439;

    // 0x18103d03a: mov r11, rdi
    r11 = v10259;

    // 0x18103d03d: xor r11, rsi
    r11 = v10502;

    // 0x18103d044: mov rax, r11
    rax = v10513;

    // 0x18103d04b: mov rdx, r11
    rdx = v10513;

    // 0x18103d079: mov r11, rdi
    r11 = v10259;

    // 0x18103d07c: xor r11, r10
    r11 = v10573;

    // 0x18103d083: mov rax, r11
    rax = v10584;

    // 0x18103d08a: mov r14, r11
    r14 = v10584;

    // 0x18103d0c8: mov r11, rdi
    r11 = v10259;

    // 0x18103d0cb: xor r11, rsi
    r11 = v10664;

    // 0x18103d0d2: mov rax, r11
    rax = v10675;

    // 0x18103d0d9: mov r14, r11
    r14 = v10675;

    // 0x18103d116: mov rbx, rax
    rbx = v10758;

    // 0x18103d119: mov r14, rax
    r14 = v10758;

    // 0x18103d17f: add rbx, r9
    rbx = v10421;

    // 0x18103d195: imul rcx, rax
    rcx = v10883;

    // 0x18103d1d1: mov r9, rdi
    r9 = v10259;

    // 0x18103d1d4: mov rcx, rdi
    rcx = v10259;

    // 0x18103d1de: mov rsi, rdi
    rsi = v10259;

    // 0x18103d201: mov r13, rdi
    r13 = v10259;

    // 0x18103d204: xor r13, rdx
    r13 = v11032;

    // 0x18103d20b: mov rax, r13
    rax = v11043;

    // 0x18103d224: mov r12, r13
    r12 = v11043;

    // 0x18103d236: or rsi, r11
    rsi = v11009;

    // 0x18103d24a: mov r13, rdi
    r13 = v10259;

    // 0x18103d24d: xor r13, rdx
    r13 = v11129;

    // 0x18103d254: mov rax, r13
    rax = v11140;

    // 0x18103d25b: mov r11, r13
    r11 = v11140;

    // 0x18103d28a: mov rax, r9
    rax = v10965;

    // 0x18103d28d: xor rax, rdi
    rax = v11200;

    // 0x18103d294: mov r12, rax
    r12 = v11211;

    // 0x18103d29b: mov r13, rax
    r13 = v11211;

    // 0x18103d2c8: mov r12, r14
    r12 = v10762;

    // 0x18103d2e2: mov rax, r9
    rax = v10965;

    // 0x18103d2e5: xor rax, r8
    rax = v11301;

    // 0x18103d2ec: mov rdx, rax
    rdx = v11312;

    // 0x18103d2f3: mov rdi, rax
    rdi = v11312;

    // 0x18103d327: mov rdx, rax
    rdx = v11377;

    // 0x18103d331: add rsi, r12
    rsi = v11384;

    // 0x18103d334: mov rax, qword ptr [rbp - 0x20]
    rax = v10904;

    // 0x18103d33b: mov r11, rsi
    r11 = v11419;

    // 0x18103d36f: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v11476;

    // 0x18103d37a: mov r8, rcx
    r8 = v11488;

    // 0x18103d388: sub rdi, r9
    rdi = v11509;

    // 0x18103d38b: mov r14, qword ptr [rbp - 0xa8]
    r14 = v10740;

    // 0x18103d392: mov rax, r14
    rax = v11519;

    // 0x18103d3a0: sub rsi, r9
    rsi = v11527;

    // 0x18103d3a3: sub rsi, rax
    rsi = v11529;

    // 0x18103d3aa: sub rdi, rax
    rdi = v11545;

    // 0x18103d3ad: add rax, r9
    rax = v10965;

    // 0x18103d3b0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10891;

    // 0x18103d3b4: imul rsi, rdx
    rsi = v11537;

    // 0x18103d3b8: add rax, rsi
    rax = v11567;

    // 0x18103d3c2: mov r10, rdi
    r10 = v11590;

    // 0x18103d3ef: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10222;

    // 0x18103d3f6: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2234;

    // 0x18103d411: mov rax, qword ptr [rbp - 0x30]
    rax = v10950;

    // 0x18103d419: add rsi, rdi
    rsi = v11661;

    // 0x18103d42e: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2398;

    // 0x18103d45b: mov r10, qword ptr [rbp - 0x28]
    r10 = v10290;

    // 0x18103d463: mov r8, rdi
    r8 = v11775;

    // 0x18103d46a: or rax, r8
    rax = v11749;

    // 0x18103d47a: mov r11, qword ptr [rbp - 0x70]
    r11 = v10361;

    // 0x18103d496: or rax, rsi
    rax = v11830;

    // 0x18103d4a0: mov r12, r8
    r12 = v11844;

    // 0x18103d4aa: add r12, rax
    r12 = v11837;

    // 0x18103d4b7: imul rax, rdx
    rax = v11870;

    // 0x18103d4bb: mov rsi, rax
    rsi = v11878;

    // 0x18103d4d3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10989;

    // 0x18103d4de: or rdi, rax
    rdi = v11888;

    // 0x18103d4e1: mov rax, r8
    rax = v11844;

    // 0x18103d4e4: mov rbx, r8
    rbx = v11844;

    // 0x18103d4f2: add rdi, rax
    rdi = v11939;

    // 0x18103d513: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10950;

    // 0x18103d530: mov rdx, r9
    rdx = v10965;

    // 0x18103d549: mov r8, rdi
    r8 = v12091;

    // 0x18103d550: or r12, r8
    r12 = v12067;

    // 0x18103d56e: or r12, rsi
    r12 = v12142;

    // 0x18103d571: mov r13, rbx
    r13 = v11929;

    // 0x18103d57b: mov rcx, r14
    rcx = v11519;

    // 0x18103d57e: add r13, r12
    r13 = v12149;

    // 0x18103d58b: mov r9, qword ptr [rbp - 0x48]
    r9 = v10891;

    // 0x18103d58f: imul rsi, r9
    rsi = v12182;

    // 0x18103d593: mov rdi, rsi
    rdi = v12192;

    // 0x18103d596: mov r12, rdx
    r12 = v12063;

    // 0x18103d5aa: mov rax, qword ptr [rbp - 0x50]
    rax = v10969;

    // 0x18103d5b1: mov r10, qword ptr [rbp - 0x18]
    r10 = v10989;

    // 0x18103d5c0: or r8, rsi
    r8 = v12204;

    // 0x18103d5c3: mov rsi, rbx
    rsi = v11929;

    // 0x18103d5c9: mov r14, qword ptr [rbp - 0x40]
    r14 = v11377;

    // 0x18103d5d4: add r8, rsi
    r8 = v12259;

    // 0x18103d5e4: mov r13, qword ptr [rbp - 0x30]
    r13 = v10950;

    // 0x18103d606: mov rdx, r15
    rdx = v10452;

    // 0x18103d633: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10290;

    // 0x18103d641: or rdi, rsi
    rdi = v12389;

    // 0x18103d648: mov rsi, r11
    rsi = v11809;

    // 0x18103d664: or rdi, rsi
    rdi = v12455;

    // 0x18103d66e: mov rsi, r11
    rsi = v12478;

    // 0x18103d682: mov r8, rdi
    r8 = v12471;

    // 0x18103d685: sub rcx, rsi
    rcx = v12496;

    // 0x18103d688: imul rcx, r9
    rcx = v12506;

    // 0x18103d68c: mov r9, rcx
    r9 = v12514;

    // 0x18103d6a1: lea r15, [rsi + r8]
    r15 = v12504;

    // 0x18103d6a5: mov rbx, r8
    rbx = v12504;

    // 0x18103d6bd: or r10, rdi
    r10 = v12524;

    // 0x18103d6c4: mov rdi, r11
    rdi = v12478;

    // 0x18103d6dc: add rdi, r10
    rdi = v12609;

    // 0x18103d6df: sub rdi, rsi
    rdi = v12639;

    // 0x18103d6e5: mov r8, rdi
    r8 = v12655;

    // 0x18103d72a: add rsi, rdi
    rsi = v12711;

    // 0x18103d73e: mov rax, rdx
    rax = v12345;

    // 0x18103d74b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11488;

    // 0x18103d76f: mov r15, qword ptr [rbp - 0x110]
    r15 = v10807;

    // 0x18103d776: imul rsi, r15
    rsi = v12776;

    // 0x18103d792: add rsi, rdx
    rsi = v12825;

    // 0x18103d79c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v10222;

    // 0x18103d7a3: mov r11, qword ptr [r9 + 0xf0]
    r11 = v2247;

    // 0x18103d7aa: lea rcx, [r11 + 0x10]
    rcx = t23;

    // 0x18103d7b8: and rdx, rcx
    rdx = t24;

    // 0x18103d7c6: mov r10, r11
    r10 = v12858;

    // 0x18103d7c9: shr r10, 0x24
    r10 = t25;

    // 0x18103d7d1: adc r10d, 0
    r10 = t26;

    // 0x18103d7d5: shl r10, 0x24
    r10 = t27;

    // 0x18103d7d9: or r10, rdx
    r10 = t28;

    // 0x18103d7dc: mov rdi, rbx
    rdi = v12533;

    // 0x18103d7df: sub rdi, r10
    rdi = t29;

    // 0x18103d7e9: mov rsi, r12
    rsi = v12198;

    // 0x18103d7ec: sbb rsi, r11
    rsi = t30;

    // 0x18103d7f6: mov rax, qword ptr [rbp - 0xb8]
    rax = v10837;

    // 0x18103d7fd: imul rsi, rax
    rsi = v12949;

    // 0x18103d801: imul rdi, rax
    rdi = v12928;

    // 0x18103d805: mov rcx, rdi
    rcx = v12974;

    // 0x18103d808: add rcx, r10
    rcx = t31;

    // 0x18103d80b: mov rdx, rsi
    rdx = v12970;

    // 0x18103d80e: adc rdx, r11
    rdx = t32;

    // 0x18103d811: mov rax, qword ptr [r9 + 0xb8]
    rax = v9175;

    // 0x18103d818: lea r8d, [rax + 0x10]
    r8 = t33;

    // 0x18103d81c: and r8d, 0xfffffff
    r8 = t34;

    // 0x18103d823: mov r9, rax
    r9 = v12998;

    // 0x18103d826: shr r9, 0x1c
    r9 = t35;

    // 0x18103d830: setb bl
    rbx = t36;

    // 0x18103d833: add r9d, ebx
    r9 = t37;

    // 0x18103d836: mov r14, r9
    r14 = v13038;

    // 0x18103d839: shl r14, 0x1c
    r14 = t38;

    // 0x18103d83d: or r8, r14
    r8 = t39;

    // 0x18103d840: mov r14, rax
    r14 = v12998;

    // 0x18103d847: shr r14, 0x38
    r14 = t40;

    // 0x18103d852: sete r9b
    r9 = t41;

    // 0x18103d856: and bl, r9b
    rbx = t42;

    // 0x18103d859: add bl, r14b
    rbx = t43;

    // 0x18103d866: and r9, r8
    r9 = t44;

    // 0x18103d869: movzx r8d, bl
    r8 = t45;

    // 0x18103d86d: shl r8, 0x38
    r8 = t46;

    // 0x18103d871: or r9, r8
    r9 = t47;

    // 0x18103d87b: mov r8, r9
    r8 = v13126;

    // 0x18103d885: sub r8, r10
    r8 = t48;

    // 0x18103d88f: mov r9, rax
    r9 = v12998;

    // 0x18103d892: sbb r9, r11
    r9 = t49;

    // 0x18103d89c: sub r8, rdi
    r8 = t50;

    // 0x18103d89f: sbb r9, rsi
    r9 = t51;

    // 0x18103d8a2: imul r9, r15
    r9 = v13205;

    // 0x18103d8a6: imul r8, r15
    r8 = v13197;

    // 0x18103d8aa: add rcx, r8
    rcx = t52;

    // 0x18103d8ad: adc rdx, r9
    rdx = t53;

    // 0x18103d8b0: mov r15, qword ptr [rbp - 0x18]
    r15 = v12577;

    // 0x18103d8b4: sub r15, r10
    r15 = t54;

    // 0x18103d8bb: mov rbx, r12
    rbx = v12198;

    // 0x18103d8be: sbb rbx, r11
    rbx = t55;

    // 0x18103d8c8: sub r15, rdi
    r15 = t56;

    // 0x18103d8cb: mov rdi, rbx
    rdi = v13260;

    // 0x18103d8ce: sbb rdi, rsi
    rdi = t57;

    // 0x18103d8d1: sub r15, r8
    r15 = t58;

    // 0x18103d8d4: sbb rdi, r9
    rdi = t59;

    // 0x18103d8df: add r15, rcx
    r15 = v13221;

    // 0x18103d8e9: adc rdi, rdx
    rdi = t60;

    // 0x18103d8fd: mov r9, r11
    r9 = v12858;

    // 0x18103d900: xor r9, rdx
    r9 = t61;

    // 0x18103d903: imul r9, rdx
    r9 = t62;

    // 0x18103d907: mov rdi, r9
    rdi = v13370;

    // 0x18103d90a: shr rdi, 0x3c
    rdi = t63;

    // 0x18103d90e: mov r13, qword ptr [rbp - 0x90]
    r13 = v12345;

    // 0x18103d920: mov r10, r9
    r10 = v13370;

    // 0x18103d925: shr r10, cl
    r10 = t64;

    // 0x18103d928: mov ecx, edi
    rcx = t65;

    // 0x18103d92a: shr r10, cl
    r10 = t66;

    // 0x18103d937: mov r14, r11
    r14 = v12858;

    // 0x18103d93a: xor r14, rbx
    r14 = t67;

    // 0x18103d93d: imul r14, rbx
    r14 = t68;

    // 0x18103d941: mov rdi, r14
    rdi = v13434;

    // 0x18103d944: shr rdi, 0x3c
    rdi = t69;

    // 0x18103d948: mov r8, r14
    r8 = v13434;

    // 0x18103d94d: shr r8, cl
    r8 = t70;

    // 0x18103d950: mov ecx, edi
    rcx = t71;

    // 0x18103d952: shr r8, cl
    r8 = t72;

    // 0x18103d955: xor r10, r9
    r10 = t73;

    // 0x18103d958: imul r10, rdx
    r10 = t74;

    // 0x18103d95c: xor r8, r14
    r8 = t75;

    // 0x18103d95f: imul r8, rbx
    r8 = t76;

    // 0x18103d96d: mov r9, r11
    r9 = v12858;

    // 0x18103d970: xor r9, rdx
    r9 = t77;

    // 0x18103d973: imul r9, rdx
    r9 = t78;

    // 0x18103d977: mov rdi, r9
    rdi = v13501;

    // 0x18103d97a: shr rdi, 0x3c
    rdi = t79;

    // 0x18103d97e: mov rbx, r9
    rbx = v13501;

    // 0x18103d983: shr rbx, cl
    rbx = t80;

    // 0x18103d986: mov ecx, edi
    rcx = t81;

    // 0x18103d988: shr rbx, cl
    rbx = t82;

    // 0x18103d98b: xor rbx, r9
    rbx = t83;

    // 0x18103d98e: imul rbx, rdx
    rbx = t84;

    // 0x18103d992: xor r10, r8
    r10 = t85;

    // 0x18103d9a6: add rdx, r10
    rdx = t86;

    // 0x18103d9a9: xor rbx, r8
    rbx = t87;

    // 0x18103d9bb: sete dil
    rdi = t88;

    // 0x18103d9bf: mov r10d, edi
    r10 = t89;

    // 0x18103d9d2: mov rbx, r11
    rbx = v12858;

    // 0x18103d9d9: xor rbx, r9
    rbx = t90;

    // 0x18103d9dc: imul rbx, r9
    rbx = t91;

    // 0x18103d9e0: mov rdi, rbx
    rdi = v13632;

    // 0x18103d9e3: shr rdi, 0x3c
    rdi = t92;

    // 0x18103d9e7: mov r14, rbx
    r14 = v13632;

    // 0x18103d9ec: shr r14, cl
    r14 = t93;

    // 0x18103d9ef: mov ecx, edi
    rcx = t94;

    // 0x18103d9f1: shr r14, cl
    r14 = t95;

    // 0x18103d9f4: xor r14, rbx
    r14 = t96;

    // 0x18103d9f7: imul r14, r9
    r14 = t97;

    // 0x18103d9fb: xor r14, r8
    r14 = t98;

    // 0x18103da0d: sete al
    rax = t99;

    // 0x18103da20: mov rbx, r11
    rbx = v12858;

    // 0x18103da23: xor rbx, r9
    rbx = t100;

    // 0x18103da26: imul rbx, r9
    rbx = t101;

    // 0x18103da2a: mov rdi, rbx
    rdi = v13721;

    // 0x18103da2d: shr rdi, 0x3c
    rdi = t102;

    // 0x18103da31: mov r14, rbx
    r14 = v13721;

    // 0x18103da36: shr r14, cl
    r14 = t103;

    // 0x18103da39: mov ecx, edi
    rcx = t104;

    // 0x18103da3b: shr r14, cl
    r14 = t105;

    // 0x18103da3e: xor r14, rbx
    r14 = t106;

    // 0x18103da41: imul r14, r9
    r14 = t107;

    // 0x18103da45: xor r14, r8
    r14 = t108;

    // 0x18103da48: and eax, r10d
    rax = t109;

    // 0x18103da4b: mov r11d, eax
    r11 = t109;

    // 0x18103da63: sete al
    rax = t110;

    // 0x18103da73: mov r9, r12
    r9 = v12198;

    // 0x18103da76: xor r9, rdi
    r9 = v13816;

    // 0x18103da7d: mov rsi, r9
    rsi = v13827;

    // 0x18103da84: mov r8, r9
    r8 = v13827;

    // 0x18103da87: mov r10b, byte ptr [rbp - 0x88]
    r10 = t111;

    // 0x18103da8e: mov ecx, r10d
    rcx = t112;

    // 0x18103daa6: mov rbx, r12
    rbx = v12198;

    // 0x18103daa9: mov r15, r12
    r15 = v12198;

    // 0x18103daac: xor rbx, r9
    rbx = v13870;

    // 0x18103dab3: mov rsi, rbx
    rsi = v13883;

    // 0x18103daba: mov r14, rbx
    r14 = v13883;

    // 0x18103dabd: mov ecx, r10d
    rcx = t113;

    // 0x18103dad3: mov ecx, r11d
    rcx = t109;

    // 0x18103dad6: and ecx, eax
    rcx = t114;

    // 0x18103dadf: imul rdx, rcx
    rdx = t115;

    // 0x18103dae3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v10837;

    // 0x18103dafa: sub rdi, rdx
    rdi = t116;

    // 0x18103db04: imul rdi, rax
    rdi = v13970;

    // 0x18103db2b: mov rbx, r15
    rbx = v13874;

    // 0x18103db2e: xor rbx, r9
    rbx = v14032;

    // 0x18103db35: mov rsi, rbx
    rsi = v14043;

    // 0x18103db3c: mov r14, rbx
    r14 = v14043;

    // 0x18103db3f: mov ecx, r10d
    rcx = t117;

    // 0x18103db61: sete r11b
    r11 = t118;

    // 0x18103db73: mov rbx, r15
    rbx = v13874;

    // 0x18103db7d: xor rbx, r9
    rbx = v14111;

    // 0x18103db84: mov rsi, rbx
    rsi = v14133;

    // 0x18103db8b: mov r14, rbx
    r14 = v14133;

    // 0x18103db8e: mov ecx, r10d
    rcx = t119;

    // 0x18103dbd1: mov r14, r15
    r14 = v13874;

    // 0x18103dbd4: xor r14, rbx
    r14 = v14229;

    // 0x18103dbdb: mov rsi, r14
    rsi = v14240;

    // 0x18103dbe2: mov r15, r14
    r15 = v14240;

    // 0x18103dbe5: mov ecx, r10d
    rcx = t120;

    // 0x18103dbfa: add rdi, rdx
    rdi = t121;

    // 0x18103dbfd: sub r15, rdi
    r15 = t122;

    // 0x18103dc0a: add rcx, r15
    rcx = t123;

    // 0x18103dc1f: mov rax, rcx
    rax = v14338;

    // 0x18103dc2c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12998;

    // 0x18103dc30: mov r9, rdx
    r9 = v14346;

    // 0x18103dc33: xor r9, r8
    r9 = t124;

    // 0x18103dc36: imul r9, r8
    r9 = t125;

    // 0x18103dc3a: mov rsi, r9
    rsi = v14357;

    // 0x18103dc3d: shr rsi, 0x3c
    rsi = t126;

    // 0x18103dc41: mov r10, r13
    r10 = v13383;

    // 0x18103dc4d: mov r15, r9
    r15 = v14357;

    // 0x18103dc52: shr r15, cl
    r15 = t127;

    // 0x18103dc55: mov ecx, esi
    rcx = t128;

    // 0x18103dc57: shr r15, cl
    r15 = t129;

    // 0x18103dc5a: add rax, rdi
    rax = v14292;

    // 0x18103dc5d: mov r12, rax
    r12 = v14410;

    // 0x18103dc6e: mov r13, rdx
    r13 = v14346;

    // 0x18103dc71: mov r11, rdx
    r11 = v14346;

    // 0x18103dc74: xor r13, rdi
    r13 = t130;

    // 0x18103dc77: imul r13, rdi
    r13 = t131;

    // 0x18103dc7b: mov rsi, r13
    rsi = v14444;

    // 0x18103dc7e: shr rsi, 0x3c
    rsi = t132;

    // 0x18103dc82: mov r14, r13
    r14 = v14444;

    // 0x18103dc87: shr r14, cl
    r14 = t133;

    // 0x18103dc8a: mov ecx, esi
    rcx = t134;

    // 0x18103dc8c: shr r14, cl
    r14 = t135;

    // 0x18103dc8f: xor r15, r9
    r15 = t136;

    // 0x18103dc92: imul r15, r8
    r15 = t137;

    // 0x18103dc96: xor r14, r13
    r14 = t138;

    // 0x18103dc99: imul r14, rdi
    r14 = t139;

    // 0x18103dc9d: mov rax, r10
    rax = v14370;

    // 0x18103dcaa: mov rax, qword ptr [rbp - 0x110]
    rax = v10807;

    // 0x18103dcbd: sub rdx, r12
    rdx = t140;

    // 0x18103dcc7: imul rdx, rcx
    rdx = v14528;

    // 0x18103dccb: mov r12, rdx
    r12 = v14549;

    // 0x18103dcce: xor r15, r14
    r15 = t141;

    // 0x18103dcde: xor rdx, r15
    rdx = t142;

    // 0x18103dce8: sete r9b
    r9 = t143;

    // 0x18103dcfa: mov rsi, r11
    rsi = v14435;

    // 0x18103dcfd: xor rsi, r15
    rsi = t144;

    // 0x18103dd00: imul rsi, r15
    rsi = t145;

    // 0x18103dd04: mov rdi, rsi
    rdi = v14613;

    // 0x18103dd07: shr rdi, 0x3c
    rdi = t146;

    // 0x18103dd0b: mov r13, rsi
    r13 = v14613;

    // 0x18103dd10: shr r13, cl
    r13 = t147;

    // 0x18103dd13: mov ecx, edi
    rcx = t148;

    // 0x18103dd15: shr r13, cl
    r13 = t149;

    // 0x18103dd18: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v10222;

    // 0x18103dd1f: mov rcx, qword ptr [rdx]
    rcx = v8588;

    // 0x18103dd29: mov rcx, qword ptr [rdx + 0x78]
    rcx = v8842;

    // 0x18103dd34: mov rdi, qword ptr [rdx + 0x80]
    rdi = v9106;

    // 0x18103dd3b: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2058;

    // 0x18103dd49: mov rcx, qword ptr [rdx + 0x148]
    rcx = v9433;

    // 0x18103dd57: mov rcx, qword ptr [rdx + 0x140]
    rcx = v9425;

    // 0x18103dd65: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x18103dd6c: mov r8, qword ptr [rdx + 0x188]
    r8 = v9839;

    // 0x18103dd7a: mov r8, qword ptr [rdx + 0x180]
    r8 = v9831;

    // 0x18103dd85: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11429;

    // 0x18103dd89: mov r8, qword ptr [rbp - 0xa0]
    r8 = v11694;

    // 0x18103dd94: xor r13, rsi
    r13 = t150;

    // 0x18103dd97: imul r13, r15
    r13 = t151;

    // 0x18103dd9b: xor r13, r14
    r13 = t152;

    // 0x18103dda8: xor rcx, r13
    rcx = t153;

    // 0x18103ddb2: sete dl
    rdx = t154;

    // 0x18103ddc2: mov r15, r11
    r15 = v14435;

    // 0x18103ddc5: xor r15, r10
    r15 = t155;

    // 0x18103ddc8: imul r15, r10
    r15 = t156;

    // 0x18103ddcc: mov rsi, r15
    rsi = v14814;

    // 0x18103ddcf: shr rsi, 0x3c
    rsi = t157;

    // 0x18103ddd3: mov r13, r15
    r13 = v14814;

    // 0x18103ddd8: shr r13, cl
    r13 = t158;

    // 0x18103dddb: mov ecx, esi
    rcx = t159;

    // 0x18103dddd: shr r13, cl
    r13 = t160;

    // 0x18103dde0: xor r13, r15
    r13 = t161;

    // 0x18103dde3: imul r13, r10
    r13 = t162;

    // 0x18103dde7: mov r10d, r9d
    r10 = t163;

    // 0x18103ddea: and r10b, dl
    r10 = t164;

    // 0x18103dded: and r10b, al
    r10 = t165;

    // 0x18103ddf0: xor r13, r14
    r13 = t166;

    // 0x18103ddff: xor rcx, r13
    rcx = t167;

    // 0x18103de09: sete al
    rax = t168;

    // 0x18103de1c: mov r13, r11
    r13 = v14435;

    // 0x18103de1f: xor r13, r15
    r13 = t169;

    // 0x18103de22: imul r13, r15
    r13 = t170;

    // 0x18103de26: mov rsi, r13
    rsi = v14930;

    // 0x18103de29: shr rsi, 0x3c
    rsi = t171;

    // 0x18103de2d: mov r11, r13
    r11 = v14930;

    // 0x18103de32: shr r11, cl
    r11 = t172;

    // 0x18103de35: mov ecx, esi
    rcx = t173;

    // 0x18103de37: shr r11, cl
    r11 = t174;

    // 0x18103de3a: mov rax, qword ptr [rbp - 0x60]
    rax = v11571;

    // 0x18103de3e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11675;

    // 0x18103de45: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v11730;

    // 0x18103de50: mov rax, qword ptr [rbp - 0xe0]
    rax = v11967;

    // 0x18103de57: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12034;

    // 0x18103de64: xor r11, r13
    r11 = t175;

    // 0x18103de67: imul r11, r15
    r11 = t176;

    // 0x18103de6b: xor r11, r14
    r11 = t177;

    // 0x18103de75: mov rbx, qword ptr [rbp - 0x58]
    rbx = v14410;

    // 0x18103de79: sub r11, rbx
    r11 = t178;

    // 0x18103de7c: mov rsi, r12
    rsi = v14553;

    // 0x18103de86: sub r11, r12
    r11 = t179;

    // 0x18103de93: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13874;

    // 0x18103de9a: mov r15, rdx
    r15 = v15053;

    // 0x18103de9d: xor r15, rax
    r15 = v15051;

    // 0x18103dea4: mov rax, r15
    rax = v15064;

    // 0x18103deab: mov r14, r15
    r14 = v15064;

    // 0x18103deca: add r12, r11
    r12 = t180;

    // 0x18103ded7: mov rax, rdx
    rax = v15053;

    // 0x18103deda: mov r9, rdx
    r9 = v15053;

    // 0x18103dedd: xor rax, r13
    rax = v15109;

    // 0x18103dee4: mov rdx, rax
    rdx = v15122;

    // 0x18103deeb: mov r11, rax
    r11 = v15122;

    // 0x18103df11: movzx eax, r10b
    rax = t181;

    // 0x18103df15: and eax, dword ptr [rbp - 0xa0]
    rax = t182;

    // 0x18103df1f: imul r12, rax
    r12 = t183;

    // 0x18103df23: mov rax, qword ptr [rbp - 0x90]
    rax = v12345;

    // 0x18103df2a: mov r13, qword ptr [rbp - 0x30]
    r13 = v10950;

    // 0x18103df31: lea r10, [rsi + r12]
    r10 = t184;

    // 0x18103df35: add r10, rbx
    r10 = t185;

    // 0x18103df42: sub rbx, r10
    rbx = t186;

    // 0x18103df78: mov r14, r9
    r14 = v15113;

    // 0x18103df7b: xor r14, rsi
    r14 = v15287;

    // 0x18103df82: mov rax, r14
    rax = v15298;

    // 0x18103df89: mov r15, r14
    r15 = v15298;

    // 0x18103dfc8: mov r15, r9
    r15 = v15113;

    // 0x18103dfcb: xor r15, rdx
    r15 = v15386;

    // 0x18103dfd2: mov rax, r15
    rax = v15397;

    // 0x18103dfd9: mov r13, r15
    r13 = v15397;

    // 0x18103e013: mov r13, rax
    r13 = v15478;

    // 0x18103e020: mov r14, r9
    r14 = v15113;

    // 0x18103e023: xor r14, rdx
    r14 = v15487;

    // 0x18103e02a: mov rax, r14
    rax = v15498;

    // 0x18103e031: mov r9, r14
    r9 = v15498;

    // 0x18103e050: mov rax, r9
    rax = v15542;

    // 0x18103e053: sub rax, qword ptr [rbp - 0x58]
    rax = t187;

    // 0x18103e057: sub rax, qword ptr [rbp - 0x158]
    rax = t188;

    // 0x18103e05e: sub rax, r12
    rax = t189;

    // 0x18103e061: sub rax, rbx
    rax = v15578;

    // 0x18103e06e: add rcx, rax
    rcx = t190;

    // 0x18103e071: add r10, qword ptr [rbp - 0xa8]
    r10 = t191;

    // 0x18103e078: add r10, rbx
    r10 = v15604;

    // 0x18103e085: add rax, r10
    rax = t192;

    // 0x18103e08c: add rax, rcx
    rax = v15622;

    // 0x18103e0af: and ecx, dword ptr [rbp - 0x10]
    rcx = t193;

    // 0x18103e0b2: and ecx, dword ptr [rbp - 0xd0]
    rcx = t194;

    // 0x18103e0b8: mov r12b, byte ptr [rbp - 0x108]
    r12 = t195;

    // 0x18103e0c2: mov rbx, qword ptr [rbp - 0x128]
    rbx = v14320;

    // 0x18103e0c9: or ecx, ebx
    rcx = t194;

    // 0x18103e0ce: and ecx, eax
    rcx = t196;

    // 0x18103e0d0: mov r10, qword ptr [rbp - 0x60]
    r10 = v15184;

    // 0x18103e0d4: or ecx, r10d
    rcx = t197;

    // 0x18103e0da: and edx, ecx
    rdx = t198;

    // 0x18103e0dc: mov rcx, qword ptr [rbp - 0x160]
    rcx = v14677;

    // 0x18103e0e3: mov rsi, qword ptr [rbp - 0x168]
    rsi = v14662;

    // 0x18103e0ea: sub rsi, rcx
    rsi = t199;

    // 0x18103e0ed: and edx, 1
    rdx = t200;

    // 0x18103e0f0: or edx, r13d
    rdx = t200;

    // 0x18103e0f3: imul rdx, rsi
    rdx = t201;

    // 0x18103e0f7: add rdx, rcx
    rdx = t202;

    // 0x18103e10b: mov r15, qword ptr [rbp - 0x90]
    r15 = v12345;

    // 0x18103e11f: imul rcx, rdi
    rcx = t203;

    // 0x18103e123: sub rcx, rdx
    rcx = t204;

    // 0x18103e130: add rcx, rsi
    rcx = t205;

    // 0x18103e133: mov r11, qword ptr [rbp - 0x130]
    r11 = v13935;

    // 0x18103e13a: imul rcx, r11
    rcx = t206;

    // 0x18103e13e: add rcx, rdx
    rcx = t207;

    // 0x18103e14e: sub r8, rcx
    r8 = t208;

    // 0x18103e15b: add rdx, r8
    rdx = t209;

    // 0x18103e15e: imul rdx, qword ptr [rbp - 0x28]
    rdx = v15870;

    // 0x18103e163: sub rdi, rcx
    rdi = t210;

    // 0x18103e166: sub rdi, rdx
    rdi = t211;

    // 0x18103e169: add rdi, rsi
    rdi = t212;

    // 0x18103e16c: mov rsi, rdi
    rsi = v15898;

    // 0x18103e180: sub r8, rcx
    r8 = t213;

    // 0x18103e183: sub r8, rdx
    r8 = t214;

    // 0x18103e186: sub r8, rsi
    r8 = v15929;

    // 0x18103e193: add r9, r8
    r9 = t215;

    // 0x18103e196: mov r14, qword ptr [rbp - 0x68]
    r14 = v14536;

    // 0x18103e19a: imul r9, r14
    r9 = v15947;

    // 0x18103e1ab: sub r8, rcx
    r8 = t216;

    // 0x18103e1ae: sub r8, rdx
    r8 = t217;

    // 0x18103e1b1: sub r8, rsi
    r8 = v15978;

    // 0x18103e1b4: add rsi, r9
    rsi = v15957;

    // 0x18103e1b7: sub r8, r9
    r8 = t218;

    // 0x18103e1ba: sub rdi, rsi
    rdi = t219;

    // 0x18103e1bd: mov r9, rdi
    r9 = v16010;

    // 0x18103e1c0: imul r9, r10
    r9 = t220;

    // 0x18103e1c4: mov r15, r10
    r15 = v15732;

    // 0x18103e1c7: sub r8, r9
    r8 = t221;

    // 0x18103e1d4: add r10, r8
    r10 = t222;

    // 0x18103e1d7: add rdx, rcx
    rdx = t223;

    // 0x18103e1da: add rdx, rsi
    rdx = t224;

    // 0x18103e1dd: sub rdi, r9
    rdi = t225;

    // 0x18103e1e0: add rdx, r9
    rdx = t226;

    // 0x18103e1e3: mov r8, qword ptr [rbp - 0x98]
    r8 = v15237;

    // 0x18103e1ee: sub rdi, r10
    rdi = v16060;

    // 0x18103e1f1: add rdx, r10
    rdx = v16068;

    // 0x18103e1fe: add rcx, rdx
    rcx = t227;

    // 0x18103e205: add rcx, rdi
    rcx = v16100;

    // 0x18103e20f: mov rdx, qword ptr [rbp - 0x178]
    rdx = v14892;

    // 0x18103e216: or rdx, qword ptr [rbp - 0x188]
    rdx = t228;

    // 0x18103e21d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15675;

    // 0x18103e228: mov rcx, qword ptr [rbp - 0x78]
    rcx = v12998;

    // 0x18103e22c: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v13126;

    // 0x18103e233: sub rcx, rsi
    rcx = t229;

    // 0x18103e236: mov rdi, r13
    rdi = v15485;

    // 0x18103e240: or rdi, r8
    rdi = v16076;

    // 0x18103e24a: mov r10, r8
    r10 = v16076;

    // 0x18103e24d: or rdx, qword ptr [rbp - 0x180]
    rdx = t230;

    // 0x18103e254: setne dl
    rdx = t231;

    // 0x18103e257: or dl, r12b
    rdx = t231;

    // 0x18103e25a: and al, dl
    rax = t232;

    // 0x18103e25c: movzx eax, al
    rax = t233;

    // 0x18103e25f: or rax, rdi
    rax = v16230;

    // 0x18103e262: imul rax, rcx
    rax = t234;

    // 0x18103e266: add rax, rsi
    rax = t235;

    // 0x18103e270: mov r12, qword ptr [rbp - 0x48]
    r12 = v12858;

    // 0x18103e274: mov rax, r12
    rax = v16262;

    // 0x18103e277: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v12919;

    // 0x18103e27e: sub rax, rdx
    rax = t236;

    // 0x18103e281: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13978;

    // 0x18103e285: or rcx, rbx
    rcx = v16276;

    // 0x18103e28c: or r10, r14
    r10 = v15955;

    // 0x18103e28f: or r10, r11
    r10 = t237;

    // 0x18103e292: or r10, r13
    r10 = v16303;

    // 0x18103e295: or r10, rcx
    r10 = t238;

    // 0x18103e298: or r10, r15
    r10 = t239;

    // 0x18103e29b: imul r10, rax
    r10 = t240;

    // 0x18103e29f: mov r11, rdx
    r11 = v16266;

    // 0x18103e2a2: add r10, rdx
    r10 = t241;

    // 0x18103e2a5: mov r13, qword ptr [rbp - 0x190]
    r13 = v14703;

    // 0x18103e2ac: sub r13, rdx
    r13 = t242;

    // 0x18103e2af: mov r15, qword ptr [rbp - 0x198]
    r15 = v14690;

    // 0x18103e2b6: sbb r15, r12
    r15 = t243;

    // 0x18103e2b9: mov eax, dword ptr [rbp - 0x10]
    rax = t244;

    // 0x18103e2bc: and al, byte ptr [rbp - 0x118]
    rax = t245;

    // 0x18103e2c2: movzx r9d, al
    r9 = t246;

    // 0x18103e2c6: and r9d, dword ptr [rbp - 0x11c]
    r9 = t247;

    // 0x18103e2d1: mov rdi, r9
    rdi = v16380;

    // 0x18103e2d4: imul rdi, r15
    rdi = t248;

    // 0x18103e2d8: imul r9, r13
    r9 = t249;

    // 0x18103e2dc: add r11, r9
    r11 = t250;

    // 0x18103e2df: mov rdx, rdi
    rdx = v16400;

    // 0x18103e2e2: adc rdx, r12
    rdx = t251;

    // 0x18103e2e5: mov rax, qword ptr [rbp - 0x90]
    rax = v12345;

    // 0x18103e2ef: mov r14, qword ptr [rbp - 0xb8]
    r14 = v10837;

    // 0x18103e2fb: mov r8, r9
    r8 = v16404;

    // 0x18103e2fe: neg r8
    r8 = t252;

    // 0x18103e306: sbb rsi, rdi
    rsi = t253;

    // 0x18103e309: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v12928;

    // 0x18103e310: sub rbx, r9
    rbx = t254;

    // 0x18103e313: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v12949;

    // 0x18103e31a: sbb r9, rdi
    r9 = t255;

    // 0x18103e31d: imul r9, rcx
    r9 = v16478;

    // 0x18103e321: imul rbx, rcx
    rbx = v16468;

    // 0x18103e325: add r11, rbx
    r11 = t256;

    // 0x18103e328: adc rdx, r9
    rdx = t257;

    // 0x18103e33c: mov r14, qword ptr [rbp - 0x40]
    r14 = v14019;

    // 0x18103e343: sub r8, rbx
    r8 = t258;

    // 0x18103e346: sbb rsi, r9
    rsi = t259;

    // 0x18103e349: add r13, r8
    r13 = t260;

    // 0x18103e34c: adc r15, rsi
    r15 = t261;

    // 0x18103e35b: add r11, r13
    r11 = v16494;

    // 0x18103e35e: adc rdx, r15
    rdx = t262;

    // 0x18103e361: mov rbx, r15
    rbx = v16580;

    // 0x18103e364: mov r9d, dword ptr [rbp - 0xa0]
    r9 = t263;

    // 0x18103e36b: and r9b, byte ptr [rbp - 2]
    r9 = t264;

    // 0x18103e36f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10807;

    // 0x18103e378: and r9b, dil
    r9 = t265;

    // 0x18103e37b: movzx edi, r9b
    rdi = t266;

    // 0x18103e37f: mov r9, qword ptr [rbp - 0x70]
    r9 = v14589;

    // 0x18103e383: and r9d, edi
    r9 = t267;

    // 0x18103e386: or r9d, eax
    r9 = t268;

    // 0x18103e389: mov r15, r9
    r15 = v16647;

    // 0x18103e38c: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v13157;

    // 0x18103e393: add r14, r8
    r14 = t269;

    // 0x18103e396: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v13178;

    // 0x18103e39d: adc r12, rsi
    r12 = t270;

    // 0x18103e3a0: mov rax, qword ptr [rbp - 0x220]
    rax = v12325;

    // 0x18103e3a7: mov rdi, qword ptr [rbp - 0x218]
    rdi = v12370;

    // 0x18103e3b5: sub r14, r13
    r14 = v16658;

    // 0x18103e3b8: sbb r12, rbx
    r12 = t271;

    // 0x18103e3bb: mov rdi, qword ptr [rbp - 0x230]
    rdi = v12287;

    // 0x18103e3c2: mov r9, qword ptr [rbp - 0x228]
    r9 = v12308;

    // 0x18103e3d1: imul r12, r15
    r12 = t272;

    // 0x18103e3d5: imul r14, r15
    r14 = t273;

    // 0x18103e3d9: add r11, r14
    r11 = t274;

    // 0x18103e3dc: adc rdx, r12
    rdx = t275;

    // 0x18103e3df: mov rax, qword ptr [rbp - 0x30]
    rax = v10950;

    // 0x18103e407: add r8, qword ptr [rbp - 0x18]
    r8 = t276;

    // 0x18103e40b: adc rsi, qword ptr [rbp - 0x1d8]
    rsi = t277;

    // 0x18103e412: mov rax, qword ptr [rbp - 0x210]
    rax = v12535;

    // 0x18103e419: mov rdi, qword ptr [rbp - 0x208]
    rdi = v12723;

    // 0x18103e420: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v12871;

    // 0x18103e42b: sub r8, r13
    r8 = v16801;

    // 0x18103e42e: sbb rsi, rbx
    rsi = t278;

    // 0x18103e431: movsd xmm0, qword ptr [rbp - 0x1d0]
    zmm0 = t279;

    // 0x18103e439: sub r8, r14
    r8 = t280;

    // 0x18103e43c: sbb rsi, r12
    rsi = t281;

    // 0x18103e43f: movsd xmm1, qword ptr [rbp - 0x1e0]
    zmm1 = t282;

    // 0x18103e453: add r8, r11
    r8 = v16742;

    // 0x18103e456: adc rsi, rdx
    rsi = t283;

    // 0x18103e459: movlhps xmm1, xmm0
    zmm1 = t284;

    // 0x18103e466: mov rdx, qword ptr [rbp - 0x200]
    rdx = v12837;

    // 0x18103e471: mov rdi, qword ptr [rbp - 0x20]
    rdi = v16142;

    // 0x18103e475: or rdi, qword ptr [rbp - 0x68]
    rdi = v14536;

    // 0x18103e479: or rdi, qword ptr [rbp - 0x128]
    rdi = v16935;

    // 0x18103e480: mov r9, qword ptr [rbp - 0xb0]
    r9 = v13874;

    // 0x18103e487: mov rax, r9
    rax = v16949;

    // 0x18103e48a: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v12504;

    // 0x18103e494: or rdi, qword ptr [rbp - 0x60]
    rdi = t285;

    // 0x18103e498: imul rdi, rax
    rdi = t286;

    // 0x18103e49c: add rdx, rdi
    rdx = t287;

    // 0x18103e49f: mov rax, qword ptr [rbp - 0x50]
    rax = v12609;

    // 0x18103e4a3: sub rax, rdi
    rax = t288;

    // 0x18103e4ae: add rax, rdx
    rax = v16974;

    // 0x18103e4b5: mov rax, qword ptr [rbp - 0x48]
    rax = v12858;

    // 0x18103e4b9: mov rdx, rax
    rdx = v17015;

    // 0x18103e4bc: neg rdx
    rdx = t289;

    // 0x18103e4c5: sbb r11, r11
    r11 = t290;

    // 0x18103e4c8: mov r12, qword ptr [rbp - 0xc0]
    r12 = v10222;

    // 0x18103e4cf: mov rdi, qword ptr [rbp - 0x58]
    rdi = v15634;

    // 0x18103e4d7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v14731;

    // 0x18103e4db: sub rdi, rax
    rdi = t291;

    // 0x18103e4e2: mov rax, qword ptr [rbp - 0x88]
    rax = v14718;

    // 0x18103e4ef: sbb rax, r15
    rax = t292;

    // 0x18103e4f9: mov r14, qword ptr [rbp - 0x10]
    r14 = v16380;

    // 0x18103e4fd: mov rbx, r14
    rbx = v17096;

    // 0x18103e500: imul rbx, rax
    rbx = t293;

    // 0x18103e504: imul r14, rdi
    r14 = t294;

    // 0x18103e50c: mov r13, r14
    r13 = v17104;

    // 0x18103e50f: neg r13
    r13 = t295;

    // 0x18103e517: sbb rax, rbx
    rax = t296;

    // 0x18103e51a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v15783;

    // 0x18103e526: sub rdx, r14
    rdx = t297;

    // 0x18103e529: sbb r11, rbx
    r11 = t298;

    // 0x18103e52c: mov rdi, r9
    rdi = v16949;

    // 0x18103e52f: add rdi, rdx
    rdi = v17152;

    // 0x18103e539: mov r9, r11
    r9 = v17160;

    // 0x18103e53c: adc r9, 0
    r9 = t299;

    // 0x18103e540: mov r14, qword ptr [rbp - 0xf8]
    r14 = v16112;

    // 0x18103e54f: mov r14, rcx
    r14 = v16439;

    // 0x18103e552: imul r14, r9
    r14 = v17191;

    // 0x18103e556: imul rcx, rdi
    rcx = v17170;

    // 0x18103e55a: mov rdi, rcx
    rdi = v17218;

    // 0x18103e55d: neg rdi
    rdi = t300;

    // 0x18103e560: sbb r15, r14
    r15 = t301;

    // 0x18103e567: mov r15, qword ptr [rbp - 0x108]
    r15 = v16243;

    // 0x18103e576: sub r13, rcx
    r13 = t302;

    // 0x18103e579: sbb rax, r14
    rax = t303;

    // 0x18103e57c: add r13, qword ptr [rbp - 0x80]
    r13 = t304;

    // 0x18103e580: adc rax, qword ptr [rbp - 0x88]
    rax = t305;

    // 0x18103e587: mov r15, qword ptr [rbp - 0x40]
    r15 = v16530;

    // 0x18103e593: add rdx, qword ptr [rbp - 0x78]
    rdx = t306;

    // 0x18103e597: adc r11, 0
    r11 = t307;

    // 0x18103e5a3: sub rdx, rcx
    rdx = t308;

    // 0x18103e5a6: sbb r11, r14
    r11 = t309;

    // 0x18103e5a9: sub rdx, r13
    rdx = v17333;

    // 0x18103e5ac: sbb r11, rax
    r11 = t310;

    // 0x18103e5af: mov r10, qword ptr [rbp - 0x70]
    r10 = v16654;

    // 0x18103e5b3: imul r11, r10
    r11 = t311;

    // 0x18103e5b7: imul rdx, r10
    rdx = t312;

    // 0x18103e5bb: sub rdi, r13
    rdi = v17224;

    // 0x18103e5be: mov r10, qword ptr [rbp - 0x18]
    r10 = v17232;

    // 0x18103e5c2: sbb r10, rax
    r10 = t313;

    // 0x18103e5cd: add rdi, qword ptr [rbp - 0xb0]
    rdi = t314;

    // 0x18103e5d4: adc r10, r9
    r10 = t315;

    // 0x18103e5d7: sub rdi, rdx
    rdi = t316;

    // 0x18103e5da: sbb r10, r11
    r10 = t317;

    // 0x18103e5dd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v16794;

    // 0x18103e5e9: add rcx, qword ptr [rbp - 0x48]
    rcx = t318;

    // 0x18103e5ed: adc r14, 0
    r14 = t319;

    // 0x18103e5f9: add rcx, qword ptr [rbp - 0x10]
    rcx = t320;

    // 0x18103e5fd: adc r14, rbx
    r14 = t321;

    // 0x18103e600: mov rsi, qword ptr [rbp - 0x50]
    rsi = v16996;

    // 0x18103e60c: add rcx, r13
    rcx = v17473;

    // 0x18103e60f: adc r14, rax
    r14 = t322;

    // 0x18103e612: add rcx, rdx
    rcx = t323;

    // 0x18103e615: adc r14, r11
    r14 = t324;

    // 0x18103e618: add rcx, rdi
    rcx = v17518;

    // 0x18103e61b: adc r14, r10
    r14 = t325;

    // 0x18103e62e: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v13546;

    // 0x18103e635: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v15002;

    // 0x18103e63c: sub rcx, rdx
    rcx = t326;

    // 0x18103e649: add rax, rcx
    rax = t327;

    // 0x18103e64c: mov r8, qword ptr [rbp - 0x60]
    r8 = v15184;

    // 0x18103e650: imul rax, r8
    rax = t328;

    // 0x18103e654: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v15542;

    // 0x18103e65b: sub rcx, rdx
    rcx = t329;

    // 0x18103e65e: sub rcx, rax
    rcx = t330;

    // 0x18103e661: mov rsi, rcx
    rsi = v17610;

    // 0x18103e66e: add rcx, rsi
    rcx = t331;

    // 0x18103e671: add rdx, qword ptr [rbp - 0xa8]
    rdx = t332;

    // 0x18103e678: add rdx, rax
    rdx = t333;

    // 0x18103e685: add rax, rdx
    rax = t334;

    // 0x18103e688: mov r10, qword ptr [rbp - 0x170]
    r10 = v15485;

    // 0x18103e693: add rax, rcx
    rax = v17648;

    // 0x18103e6a8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v13935;

    // 0x18103e6af: imul rax, rcx
    rax = t335;

    // 0x18103e6bd: imul rdx, rcx
    rdx = t336;

    // 0x18103e6cb: add rcx, rdx
    rcx = t337;

    // 0x18103e6ce: imul rcx, qword ptr [rbp - 0x28]
    rcx = v17697;

    // 0x18103e6d3: sub rdx, rcx
    rdx = t338;

    // 0x18103e6e0: add rsi, rdx
    rsi = t339;

    // 0x18103e6e3: imul rsi, qword ptr [rbp - 0x68]
    rsi = v17719;

    // 0x18103e6e8: sub rdx, rsi
    rdx = t340;

    // 0x18103e6f5: add rdi, rdx
    rdi = t341;

    // 0x18103e6f8: imul rdi, r8
    rdi = t342;

    // 0x18103e6fc: sub rdx, rdi
    rdx = t343;

    // 0x18103e709: add r8, rdx
    r8 = t344;

    // 0x18103e714: sub rdx, r8
    rdx = v17753;

    // 0x18103e721: add r9, rdx
    r9 = t345;

    // 0x18103e728: add rax, qword ptr [rbp - 0x138]
    rax = t346;

    // 0x18103e72f: add rax, rcx
    rax = t347;

    // 0x18103e732: add rax, rsi
    rax = t348;

    // 0x18103e735: add rax, rdi
    rax = t349;

    // 0x18103e738: add rax, r8
    rax = v17821;

    // 0x18103e73b: add rax, r9
    rax = v17829;

    // 0x18103e748: add rcx, rax
    rcx = t350;

    // 0x18103e74b: add rcx, qword ptr [rbp - 0x58]
    rcx = t351;

    // 0x18103e756: pop rbp
    rbp = v10232;

    // 0x1803c421e: mov rsp, r12
    rsp = v17037;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v17139;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v17199;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v17251;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v16337;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t352;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v17489;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t353;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v17905;

    // 0x180185aa0: mov rbx, rcx
    rbx = v17903;

    // 0x180185aad: mov rdx, rcx
    rdx = v17903;

    // 0x180185ab0: imul rdx, rax
    rdx = t354;

    // 0x180185ab4: mov r15, rdx
    r15 = v18057;

    // 0x180185ab7: shr r15, 0x20
    r15 = t355;

    // 0x180185abb: mov rcx, rdx
    rcx = v18057;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t356;

    // 0x180185ac2: shr r15, cl
    r15 = t357;

    // 0x180185ac5: xor r15, rdx
    r15 = t358;

    // 0x180185ac8: imul r15, rax
    r15 = t359;

    // 0x180185acc: xor r15, rbx
    r15 = t360;

    // 0x180185ad9: imul rax, r15
    rax = t361;

    // 0x180185ae4: neg rax
    rax = t362;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t363;

    // 0x180185b00: neg rax
    rax = t364;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t365;

    // 0x180185b1c: neg rax
    rax = t366;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t367;

    // 0x180185b38: neg rax
    rax = t368;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t369;

    // 0x180185b57: xor r8, rbx
    r8 = t370;

    // 0x180185b5a: xor r8, rax
    r8 = t371;

    // 0x180185b67: imul rax, r15
    rax = t372;

    // 0x180185b72: sub r9, rax
    r9 = t373;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t374;
    *(uint8_t*)0x7fff001fee4e = t375;
    *(uint8_t*)0x7fff001fee4d = t376;
    *(uint8_t*)0x7fff001fee4c = t377;
    *(uint8_t*)0x7fff001fee4b = t378;
    *(uint8_t*)0x7fff001fee4a = t379;
    *(uint8_t*)0x7fff001fee49 = t380;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t381;
    *(uint8_t*)0x7fff001fee7e = t382;
    *(uint8_t*)0x7fff001fee7d = t383;
    *(uint8_t*)0x7fff001fee7c = t384;
    *(uint8_t*)0x7fff001fee7b = t385;
    *(uint8_t*)0x7fff001fee7a = t386;
    *(uint8_t*)0x7fff001fee79 = t387;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t388;
    *(uint8_t*)0x7fff001fee26 = t389;
    *(uint8_t*)0x7fff001fee25 = t390;
    *(uint8_t*)0x7fff001fee24 = t391;
    *(uint8_t*)0x7fff001fee23 = t392;
    *(uint8_t*)0x7fff001fee22 = t393;
    *(uint8_t*)0x7fff001fee21 = t394;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t395;
    *(uint8_t*)0x7fff001feebe = t396;
    *(uint8_t*)0x7fff001feebd = t397;
    *(uint8_t*)0x7fff001feebc = t398;
    *(uint8_t*)0x7fff001feebb = t399;
    *(uint8_t*)0x7fff001feeba = t400;
    *(uint8_t*)0x7fff001feeb9 = t401;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t402;
    *(uint8_t*)0x7fff001feec6 = t403;
    *(uint8_t*)0x7fff001feec5 = t404;
    *(uint8_t*)0x7fff001feec4 = t405;
    *(uint8_t*)0x7fff001feec3 = t406;
    *(uint8_t*)0x7fff001feec2 = t407;
    *(uint8_t*)0x7fff001feec1 = t408;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t409;
    *(uint8_t*)0x7fff001feee6 = t410;
    *(uint8_t*)0x7fff001feee5 = t411;
    *(uint8_t*)0x7fff001feee4 = t412;
    *(uint8_t*)0x7fff001feee3 = t413;
    *(uint8_t*)0x7fff001feee2 = t414;
    *(uint8_t*)0x7fff001feee1 = t415;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t416;
    *(uint8_t*)0x7fff001feefe = t417;
    *(uint8_t*)0x7fff001feefd = t418;
    *(uint8_t*)0x7fff001feefc = t419;
    *(uint8_t*)0x7fff001feefb = t420;
    *(uint8_t*)0x7fff001feefa = t421;
    *(uint8_t*)0x7fff001feef9 = t422;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t423;
    *(uint8_t*)0x7fff001fef0e = t424;
    *(uint8_t*)0x7fff001fef0d = t425;
    *(uint8_t*)0x7fff001fef0c = t426;
    *(uint8_t*)0x7fff001fef0b = t427;
    *(uint8_t*)0x7fff001fef0a = t428;
    *(uint8_t*)0x7fff001fef09 = t429;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t430;
    *(uint8_t*)0x7fff001fef36 = t431;
    *(uint8_t*)0x7fff001fef35 = t432;
    *(uint8_t*)0x7fff001fef34 = t433;
    *(uint8_t*)0x7fff001fef33 = t434;
    *(uint8_t*)0x7fff001fef32 = t435;
    *(uint8_t*)0x7fff001fef31 = t436;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t437;
    *(uint8_t*)0x7fff001fef66 = t438;
    *(uint8_t*)0x7fff001fef65 = t439;
    *(uint8_t*)0x7fff001fef64 = t440;
    *(uint8_t*)0x7fff001fef63 = t441;
    *(uint8_t*)0x7fff001fef62 = t442;
    *(uint8_t*)0x7fff001fef61 = t443;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t444;
    *(uint8_t*)0x7fff001fef7e = t445;
    *(uint8_t*)0x7fff001fef7d = t446;
    *(uint8_t*)0x7fff001fef7c = t447;
    *(uint8_t*)0x7fff001fef7b = t448;
    *(uint8_t*)0x7fff001fef7a = t449;
    *(uint8_t*)0x7fff001fef79 = t450;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t451;
    *(uint8_t*)0x7fff001fefbe = t452;
    *(uint8_t*)0x7fff001fefbd = t453;
    *(uint8_t*)0x7fff001fefbc = t454;
    *(uint8_t*)0x7fff001fefbb = t455;
    *(uint8_t*)0x7fff001fefba = t456;
    *(uint8_t*)0x7fff001fefb9 = t457;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803eb710: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180171c22: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180171c33: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c667b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t451;
    *(uint8_t*)0x7fff001fee36 = t452;
    *(uint8_t*)0x7fff001fee35 = t453;
    *(uint8_t*)0x7fff001fee34 = t454;
    *(uint8_t*)0x7fff001fee33 = t455;
    *(uint8_t*)0x7fff001fee32 = t456;
    *(uint8_t*)0x7fff001fee31 = t457;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c667cc: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180c667df: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180c667ef: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2836;

    // 0x180c667ff: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180c66818: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2915;

    // 0x180c6681c: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6694a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x20018f87decfbf35;

    // 0x180c66957: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3296;

    // 0x180c66962: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3318;

    // 0x180c66970: cmp r13, rax
    *(bytes<0>*)<sym> = 0x67cd687390f7be37;

    // 0x180c66987: cmp r13, rax
    *(bytes<0>*)<sym> = 0x67cd687390f7be38;

    // 0x180c6699e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3374;

    // 0x180c669b3: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3405;

    // 0x180c669b7: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3396;

    // 0x180c66a7c: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3520;

    // 0x180c66aa1: mov dword ptr [rbp - 0x10c], ecx
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180c66ae4: cmp r10, rax
    *(bytes<0>*)<sym> = 0x358b436113120c73;

    // 0x180c66aef: mov dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180c66aff: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3803;

    // 0x180c66b0d: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3368;

    // 0x180c66b21: cmp r13, rax
    *(bytes<0>*)<sym> = 0x643d937eabc2c3a;

    // 0x180c66b27: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3875;

    // 0x180c66b49: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2991;

    // 0x180c66b5b: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3932;

    // 0x180c66b69: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3953;

    // 0x180c66b78: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3974;

    // 0x180c66b91: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4007;

    // 0x180c66ba2: mov qword ptr [rbp - 0x198], rbx
    *(uint64_t*)0x7fff001fec98 = v4030;

    // 0x180c66bb6: cmp r14, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66c2e: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4212;

    // 0x180c66c4f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66c63: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4028;

    // 0x180c66c99: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v4344;

    // 0x180c66ca4: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4357;

    // 0x180c66cac: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t458;
    *(uint8_t*)0x7fff001fecc6 = t459;
    *(uint8_t*)0x7fff001fecc5 = t460;
    *(uint8_t*)0x7fff001fecc4 = t461;
    *(uint8_t*)0x7fff001fecc3 = t462;
    *(uint8_t*)0x7fff001fecc2 = t463;
    *(uint8_t*)0x7fff001fecc1 = t464;
    *(uint64_t*)0x7fff001fecc0 = v4370;

    // 0x180c66cba: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t465;
    *(uint8_t*)0x7fff001fecbe = t466;
    *(uint8_t*)0x7fff001fecbd = t467;
    *(uint8_t*)0x7fff001fecbc = t468;
    *(uint8_t*)0x7fff001fecbb = t469;
    *(uint8_t*)0x7fff001fecba = t470;
    *(uint8_t*)0x7fff001fecb9 = t471;
    *(uint64_t*)0x7fff001fecb8 = v4383;

    // 0x180c66cc8: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t472;
    *(uint8_t*)0x7fff001fecb6 = t473;
    *(uint8_t*)0x7fff001fecb5 = t474;
    *(uint8_t*)0x7fff001fecb4 = t475;
    *(uint8_t*)0x7fff001fecb3 = t476;
    *(uint8_t*)0x7fff001fecb2 = t477;
    *(uint8_t*)0x7fff001fecb1 = t478;
    *(uint64_t*)0x7fff001fecb0 = v4396;

    // 0x180c66cd6: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t479;
    *(uint8_t*)0x7fff001fecce = t480;
    *(uint8_t*)0x7fff001feccd = t481;
    *(uint8_t*)0x7fff001feccc = t482;
    *(uint8_t*)0x7fff001feccb = t483;
    *(uint8_t*)0x7fff001fecca = t484;
    *(uint8_t*)0x7fff001fecc9 = t485;
    *(uint64_t*)0x7fff001fecc8 = v4409;

    // 0x180c66ce4: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v4422;

    // 0x180c66cf2: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v4435;

    // 0x180c66d07: mov qword ptr [rbp - 0x1a8], r11
    *(uint64_t*)0x7fff001fec88 = v4450;

    // 0x180c66d15: mov qword ptr [rbp - 0x1a0], r11
    *(uint64_t*)0x7fff001fec90 = v4463;

    // 0x180c66d1c: mov qword ptr [r15 + rcx], rsi
    *(uint8_t*)0x7fff001fed07 = t486;
    *(uint8_t*)0x7fff001fed06 = t487;
    *(uint8_t*)0x7fff001fed05 = t488;
    *(uint8_t*)0x7fff001fed04 = t489;
    *(uint8_t*)0x7fff001fed03 = t490;
    *(uint8_t*)0x7fff001fed02 = t491;
    *(uint8_t*)0x7fff001fed01 = t492;
    *(uint64_t*)0x7fff001fed00 = v4448;

    // 0x180c66d44: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66d76: mov dword ptr [rbp - 0x104], r8d
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x180c66d91: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66d9c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4616;

    // 0x180c66da8: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4631;

    // 0x180c66e44: cmp eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x18;

    // 0x180c66e5e: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66e72: mov qword ptr [r9 + rsi], rdx
    *(uint8_t*)0x7fff001fedb7 = t493;
    *(uint8_t*)0x7fff001fedb6 = t494;
    *(uint8_t*)0x7fff001fedb5 = t495;
    *(uint8_t*)0x7fff001fedb4 = t496;
    *(uint8_t*)0x7fff001fedb3 = t497;
    *(uint8_t*)0x7fff001fedb2 = t498;
    *(uint8_t*)0x7fff001fedb1 = t499;
    *(uint64_t*)0x7fff001fedb0 = v4789;

    // 0x180c66eb3: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66f28: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66f3b: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c66f85: cmp rcx, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = v5236;

    // 0x180c66ffa: cmp edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180c6700d: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67041: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v5519;

    // 0x180c67055: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6707f: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5513;

    // 0x180c67089: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5626;

    // 0x180c670cf: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v5708;

    // 0x180c670f7: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v5750;

    // 0x180c67133: mov qword ptr [r8 + rax], rdx
    *(uint64_t*)0x7fff001fedb0 = v5824;

    // 0x180c67144: cmp ecx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6715d: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c671a5: cmp rcx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67213: mov word ptr [rcx + rax], dx
    *(uint16_t*)0x7fff001fed00 = 0x9331;

    // 0x180c67222: cmp rax, r15
    *(bytes<0>*)<sym> = v6154;

    // 0x180c67257: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6238;

    // 0x180c6728c: cmp r9, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6729c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6320;

    // 0x180c672b9: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6367;

    // 0x180c672d1: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6402;

    // 0x180c672dc: cmp r9, r15
    *(bytes<0>*)<sym> = v6419;

    // 0x180c6732c: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v6273;

    // 0x180c67338: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v6281;

    // 0x180c67363: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v6600;

    // 0x180c6736d: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v6619;

    // 0x180c6738e: cmp rax, 0x58
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6739d: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6693;

    // 0x180c673ac: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6721;

    // 0x180c673eb: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xec;
    *(uint64_t*)0x7fff001fecf0 = v6798;

    // 0x180c674bc: mov dword ptr [rbp - 0xfc], ecx
    *(uint32_t*)0x7fff001fed34 = 0x333794d0;

    // 0x180c674c5: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v7047;

    // 0x180c67533: cmp r13, rax
    *(bytes<0>*)<sym> = 0x527453e531f6fbfb;

    // 0x180c6756b: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7249;

    // 0x180c67580: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v7278;

    // 0x180c67596: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7306;

    // 0x180c67623: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7476;

    // 0x180c6763a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3130850ec221bd22;

    // 0x180c6768a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa2977cd3c3d874d;

    // 0x180c67693: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7621;

    // 0x180c676d6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2b72374e3ab70af;

    // 0x180c676e1: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180c676f2: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7728;

    // 0x180c6772e: mov qword ptr [rbp - 0x138], r14
    *(uint64_t*)0x7fff001fecf8 = v7810;

    // 0x180c677ca: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7986;

    // 0x180c677e2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x60bf899025edc0b5;

    // 0x180c677fc: mov dword ptr [rbp - 0xa8], r14d
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180c6783a: movups xmmword ptr [rcx + rdi], xmm0
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffffeb4793372ac894b0;

    // 0x180c67854: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8e68b8604e5cabc4;

    // 0x180c6785d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8144;

    // 0x180c678a8: mov dword ptr [rcx + rax], esi
    *(uint32_t*)0x7fff001fed00 = 0x333794d0;

    // 0x180c678cb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4c4af33668be5c08;

    // 0x180c678d2: mov dword ptr [rbp - 0x28], r10d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180c67914: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v8345;

    // 0x180c67985: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8483;

    // 0x180c679cb: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v8580;

    // 0x180c679ff: cmp rax, 0x60
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67a72: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v8569;

    // 0x180c67a7c: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v8820;

    // 0x180c67a8e: mov qword ptr [rdx], r11
    *(uint64_t*)0x7fff001fee40 = v8588;

    // 0x180c67a91: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t500;
    *(uint8_t*)0x7fff001feebe = t501;
    *(uint8_t*)0x7fff001feebd = t502;
    *(uint8_t*)0x7fff001feebc = t503;
    *(uint8_t*)0x7fff001feebb = t504;
    *(uint8_t*)0x7fff001feeba = t505;
    *(uint8_t*)0x7fff001feeb9 = t506;
    *(uint64_t*)0x7fff001feeb8 = v8842;

    // 0x180c67b05: cmp r8, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c67b58: mov qword ptr [r8 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t507;
    *(uint8_t*)0x7fff001feec6 = t508;
    *(uint8_t*)0x7fff001feec5 = t509;
    *(uint8_t*)0x7fff001feec4 = t510;
    *(uint8_t*)0x7fff001feec3 = t511;
    *(uint8_t*)0x7fff001feec2 = t512;
    *(uint8_t*)0x7fff001feec1 = t513;
    *(uint64_t*)0x7fff001feec0 = v9106;

    // 0x180c67b8a: mov qword ptr [r8 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t514;
    *(uint8_t*)0x7fff001feefe = t515;
    *(uint8_t*)0x7fff001feefd = t516;
    *(uint8_t*)0x7fff001feefc = t517;
    *(uint8_t*)0x7fff001feefb = t518;
    *(uint8_t*)0x7fff001feefa = t519;
    *(uint8_t*)0x7fff001feef9 = t520;
    *(uint64_t*)0x7fff001feef8 = v9175;

    // 0x180c67bd8: mov qword ptr [rbp - 0xf8], r15
    *(uint64_t*)0x7fff001fed38 = v9259;

    // 0x180c67c0e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9329;

    // 0x180c67c20: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v9354;

    // 0x180c67d08: mov qword ptr [r10 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v9433;

    // 0x180c67d24: mov qword ptr [r10 + 0x140], r15
    *(uint64_t*)0x7fff001fef80 = v9425;

    // 0x180c67d31: mov qword ptr [r10 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v9601;

    // 0x180c67d7d: mov qword ptr [r10 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9839;

    // 0x180c67d84: mov qword ptr [r10 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9831;

    // 0x180c67e0e: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9991;

    // 0x18103cf73: push rbp
    *(uint8_t*)0x7fff001fee37 = t521;
    *(uint8_t*)0x7fff001fee36 = t522;
    *(uint8_t*)0x7fff001fee35 = t523;
    *(uint8_t*)0x7fff001fee34 = t524;
    *(uint8_t*)0x7fff001fee33 = t525;
    *(uint8_t*)0x7fff001fee32 = t526;
    *(uint8_t*)0x7fff001fee31 = t527;
    *(uint64_t*)0x7fff001fee30 = v10232;

    // 0x18103cf8f: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18103cfa2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10290;

    // 0x18103cfa8: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18103cfad: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103cfc8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v10361;

    // 0x18103cfcc: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d0fa: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3fb9b9a8d1d760eb;

    // 0x18103d108: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10740;

    // 0x18103d12d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x515be9e068bd35e7;

    // 0x18103d143: cmp r15, rax
    *(bytes<0>*)<sym> = 0x515be9e068bd35e8;

    // 0x18103d149: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10807;

    // 0x18103d15c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5ea11a405ebc9d48;

    // 0x18103d162: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10837;

    // 0x18103d173: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5ea11a405ebc9d47;

    // 0x18103d191: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10891;

    // 0x18103d199: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10904;

    // 0x18103d1a7: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf2107fb1baa9d7cf;

    // 0x18103d1bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf2107fb1baa9d7d0;

    // 0x18103d1c3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10950;

    // 0x18103d1da: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10969;

    // 0x18103d1e5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10989;

    // 0x18103d1f0: cmp r11, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d21d: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v10222;

    // 0x18103d315: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe7ec3827104ea12a;

    // 0x18103d32a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11377;

    // 0x18103d341: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11429;

    // 0x18103d37d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11488;

    // 0x18103d3bb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v11571;

    // 0x18103d3fa: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v11638;

    // 0x18103d41c: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v11675;

    // 0x18103d427: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11694;

    // 0x18103d438: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v11711;

    // 0x18103d440: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v11730;

    // 0x18103d454: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d46d: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d4cf: cmp rax, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v11888;

    // 0x18103d4fb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v11967;

    // 0x18103d520: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12034;

    // 0x18103d53d: cmp r12d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d553: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d5ae: cmp rsi, rax
    *(bytes<0>*)<sym> = v12204;

    // 0x18103d5dd: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x7f;
    *(uint8_t*)0x7fff001fec04 = 0xff;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x1f;
    *(uint8_t*)0x7fff001fec01 = 0xed;
    *(uint64_t*)0x7fff001fec00 = v12287;

    // 0x18103d5ec: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v12308;

    // 0x18103d5fc: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0xa8;
    *(uint8_t*)0x7fff001fec12 = 0x2f;
    *(uint8_t*)0x7fff001fec11 = 0x41;
    *(uint64_t*)0x7fff001fec10 = v12325;

    // 0x18103d61b: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v12370;

    // 0x18103d630: cmp edi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x10;

    // 0x18103d644: cmp r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d6ab: mov qword ptr [rbp - 0x210], r15
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xed;
    *(uint64_t*)0x7fff001fec20 = v12535;

    // 0x18103d6b2: cmp rdi, rax
    *(bytes<0>*)<sym> = v12524;

    // 0x18103d6c0: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v12577;

    // 0x18103d6d1: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v12609;

    // 0x18103d6d5: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v12504;

    // 0x18103d72d: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x54;
    *(uint8_t*)0x7fff001fec2e = 0x1;
    *(uint8_t*)0x7fff001fec2d = 0xf;
    *(uint8_t*)0x7fff001fec2c = 0x19;
    *(uint8_t*)0x7fff001fec2b = 0x17;
    *(uint8_t*)0x7fff001fec2a = 0x64;
    *(uint8_t*)0x7fff001fec29 = 0x9c;
    *(uint64_t*)0x7fff001fec28 = v12723;

    // 0x18103d741: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0x9d;
    *(uint8_t*)0x7fff001feda5 = 0x4b;
    *(uint8_t*)0x7fff001feda4 = 0xcf;
    *(uint8_t*)0x7fff001feda3 = 0x68;
    *(uint8_t*)0x7fff001feda2 = 0x5;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v12345;

    // 0x18103d795: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0xa3;
    *(uint8_t*)0x7fff001fec36 = 0x32;
    *(uint8_t*)0x7fff001fec35 = 0xbf;
    *(uint8_t*)0x7fff001fec34 = 0x29;
    *(uint8_t*)0x7fff001fec33 = 0xa7;
    *(uint8_t*)0x7fff001fec32 = 0xeb;
    *(uint8_t*)0x7fff001fec31 = 0x6b;
    *(uint64_t*)0x7fff001fec30 = v12837;

    // 0x18103d7bf: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v12871;

    // 0x18103d7cd: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t528;

    // 0x18103d7d1: adc r10d, 0
    *(bytes<0>*)<sym> = t529;

    // 0x18103d7e2: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t530;
    *(uint8_t*)0x7fff001fec86 = t531;
    *(uint8_t*)0x7fff001fec85 = t532;
    *(uint8_t*)0x7fff001fec84 = t533;
    *(uint8_t*)0x7fff001fec83 = t534;
    *(uint8_t*)0x7fff001fec82 = t535;
    *(uint8_t*)0x7fff001fec81 = t536;
    *(uint64_t*)0x7fff001fec80 = v12928;

    // 0x18103d7ef: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t537;
    *(uint8_t*)0x7fff001fec6e = t538;
    *(uint8_t*)0x7fff001fec6d = t539;
    *(uint8_t*)0x7fff001fec6c = t540;
    *(uint8_t*)0x7fff001fec6b = t541;
    *(uint8_t*)0x7fff001fec6a = t542;
    *(uint8_t*)0x7fff001fec69 = t543;
    *(uint64_t*)0x7fff001fec68 = v12949;

    // 0x18103d818: lea r8d, [rax + 0x10]
    *(bytes<0>*)<sym> = t544;

    // 0x18103d81c: and r8d, 0xfffffff
    *(bytes<0>*)<sym> = t545;

    // 0x18103d82c: cmp r8d, 0x10
    *(bytes<0>*)<sym> = t546;

    // 0x18103d833: add r9d, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x18103d843: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t548;
    *(uint8_t*)0x7fff001fedbe = t549;
    *(uint8_t*)0x7fff001fedbd = t550;
    *(uint8_t*)0x7fff001fedbc = t551;
    *(uint8_t*)0x7fff001fedbb = t552;
    *(uint8_t*)0x7fff001fedba = t553;
    *(uint8_t*)0x7fff001fedb9 = t554;
    *(uint64_t*)0x7fff001fedb8 = v12998;

    // 0x18103d84b: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t555;

    // 0x18103d869: movzx r8d, bl
    *(bytes<0>*)<sym> = t556;
    *(bytes<0>*)<sym> = t557;

    // 0x18103d874: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t558;
    *(uint8_t*)0x7fff001fec96 = t559;
    *(uint8_t*)0x7fff001fec95 = t560;
    *(uint8_t*)0x7fff001fec94 = t561;
    *(uint8_t*)0x7fff001fec93 = t562;
    *(uint8_t*)0x7fff001fec92 = t563;
    *(uint8_t*)0x7fff001fec91 = t564;
    *(uint64_t*)0x7fff001fec90 = v13126;

    // 0x18103d87e: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t565;
    *(uint8_t*)0x7fff001fec8e = t566;
    *(uint8_t*)0x7fff001fec8d = t567;
    *(uint8_t*)0x7fff001fec8c = t568;
    *(uint8_t*)0x7fff001fec8b = t569;
    *(uint8_t*)0x7fff001fec8a = t570;
    *(uint8_t*)0x7fff001fec89 = t571;
    *(uint64_t*)0x7fff001fec88 = v12919;

    // 0x18103d888: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t572;
    *(uint8_t*)0x7fff001fec76 = t573;
    *(uint8_t*)0x7fff001fec75 = t574;
    *(uint8_t*)0x7fff001fec74 = t575;
    *(uint8_t*)0x7fff001fec73 = t576;
    *(uint8_t*)0x7fff001fec72 = t577;
    *(uint8_t*)0x7fff001fec71 = t578;
    *(uint64_t*)0x7fff001fec70 = v13157;

    // 0x18103d895: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t579;
    *(uint8_t*)0x7fff001fec7e = t580;
    *(uint8_t*)0x7fff001fec7d = t581;
    *(uint8_t*)0x7fff001fec7c = t582;
    *(uint8_t*)0x7fff001fec7b = t583;
    *(uint8_t*)0x7fff001fec7a = t584;
    *(uint8_t*)0x7fff001fec79 = t585;
    *(uint64_t*)0x7fff001fec78 = v13178;

    // 0x18103d8b7: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t586;
    *(uint8_t*)0x7fff001fee1e = t587;
    *(uint8_t*)0x7fff001fee1d = t588;
    *(uint8_t*)0x7fff001fee1c = t589;
    *(uint8_t*)0x7fff001fee1b = t590;
    *(uint8_t*)0x7fff001fee1a = t591;
    *(uint8_t*)0x7fff001fee19 = t592;
    *(uint64_t*)0x7fff001fee18 = v13239;

    // 0x18103d8c1: mov qword ptr [rbp - 0x1d8], rbx
    *(uint8_t*)0x7fff001fec5f = t593;
    *(uint8_t*)0x7fff001fec5e = t594;
    *(uint8_t*)0x7fff001fec5d = t595;
    *(uint8_t*)0x7fff001fec5c = t596;
    *(uint8_t*)0x7fff001fec5b = t597;
    *(uint8_t*)0x7fff001fec5a = t598;
    *(uint8_t*)0x7fff001fec59 = t599;
    *(uint64_t*)0x7fff001fec58 = v13260;

    // 0x18103d8e2: mov qword ptr [rbp - 0x1e0], r15
    *(uint8_t*)0x7fff001fec57 = t600;
    *(uint8_t*)0x7fff001fec56 = t601;
    *(uint8_t*)0x7fff001fec55 = t602;
    *(uint8_t*)0x7fff001fec54 = t603;
    *(uint8_t*)0x7fff001fec53 = t604;
    *(uint8_t*)0x7fff001fec52 = t605;
    *(uint8_t*)0x7fff001fec51 = t606;
    *(uint64_t*)0x7fff001fec50 = v13321;

    // 0x18103d8ec: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = t607;
    *(uint8_t*)0x7fff001fec66 = t608;
    *(uint8_t*)0x7fff001fec65 = t609;
    *(uint8_t*)0x7fff001fec64 = t610;
    *(uint8_t*)0x7fff001fec63 = t611;
    *(uint8_t*)0x7fff001fec62 = t612;
    *(uint8_t*)0x7fff001fec61 = t613;
    *(uint64_t*)0x7fff001fec60 = v13340;

    // 0x18103d928: mov ecx, edi
    *(bytes<0>*)<sym> = t614;

    // 0x18103d950: mov ecx, edi
    *(bytes<0>*)<sym> = t615;

    // 0x18103d986: mov ecx, edi
    *(bytes<0>*)<sym> = t616;

    // 0x18103d995: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = t617;
    *(uint8_t*)0x7fff001fec4e = t618;
    *(uint8_t*)0x7fff001fec4d = t619;
    *(uint8_t*)0x7fff001fec4c = t620;
    *(uint8_t*)0x7fff001fec4b = t621;
    *(uint8_t*)0x7fff001fec4a = t622;
    *(uint8_t*)0x7fff001fec49 = t623;
    *(uint64_t*)0x7fff001fec48 = v13546;

    // 0x18103d9b8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t624;

    // 0x18103d9bf: mov r10d, edi
    *(bytes<0>*)<sym> = t625;

    // 0x18103d9c2: mov dword ptr [rbp - 0x11c], edi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = t626;
    *(uint32_t*)0x7fff001fed14 = t625;

    // 0x18103d9d5: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t627;
    *(uint8_t*)0x7fff001fedee = t628;
    *(uint8_t*)0x7fff001feded = t629;
    *(uint8_t*)0x7fff001fedec = t630;
    *(uint8_t*)0x7fff001fedeb = t631;
    *(uint8_t*)0x7fff001fedea = t632;
    *(uint8_t*)0x7fff001fede9 = t633;
    *(uint64_t*)0x7fff001fede8 = v12858;

    // 0x18103d9ef: mov ecx, edi
    *(bytes<0>*)<sym> = t634;

    // 0x18103da0a: cmp r14, rcx
    *(bytes<0>*)<sym> = t635;

    // 0x18103da10: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = t636;

    // 0x18103da39: mov ecx, edi
    *(bytes<0>*)<sym> = t637;

    // 0x18103da48: and eax, r10d
    *(bytes<0>*)<sym> = t638;

    // 0x18103da4e: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = t639;
    *(uint8_t*)0x7fff001fed62 = t640;
    *(uint8_t*)0x7fff001fed61 = t641;
    *(uint32_t*)0x7fff001fed60 = v13773;

    // 0x18103da60: cmp r14, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x18103da66: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = t643;

    // 0x18103da8e: mov ecx, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x18103dabd: mov ecx, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x18103dad6: and ecx, eax
    *(bytes<0>*)<sym> = t645;

    // 0x18103dad8: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t646;
    *(uint8_t*)0x7fff001fed06 = t647;
    *(uint8_t*)0x7fff001fed05 = t648;
    *(uint8_t*)0x7fff001fed04 = t649;
    *(uint8_t*)0x7fff001fed03 = t650;
    *(uint8_t*)0x7fff001fed02 = t651;
    *(uint8_t*)0x7fff001fed01 = t652;
    *(uint64_t*)0x7fff001fed00 = v13935;

    // 0x18103db00: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v13978;

    // 0x18103db17: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x240d39d279ef9e1f;

    // 0x18103db1d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14019;

    // 0x18103db3f: mov ecx, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x18103db5e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2d45e8f85e48922a;

    // 0x18103db65: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18103db76: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v13874;

    // 0x18103db8e: mov ecx, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x18103dbb8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe41d9c6411697ccb;

    // 0x18103dbc1: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x18103dbe5: mov ecx, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x18103dc14: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v14320;

    // 0x18103dc55: mov ecx, esi
    *(bytes<0>*)<sym> = t653;

    // 0x18103dc60: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t654;
    *(uint8_t*)0x7fff001fedde = t655;
    *(uint8_t*)0x7fff001feddd = t656;
    *(uint8_t*)0x7fff001feddc = t657;
    *(uint8_t*)0x7fff001feddb = t658;
    *(uint8_t*)0x7fff001fedda = t659;
    *(uint8_t*)0x7fff001fedd9 = t660;
    *(uint64_t*)0x7fff001fedd8 = v14410;

    // 0x18103dc8a: mov ecx, esi
    *(bytes<0>*)<sym> = t661;

    // 0x18103dca5: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x3e;

    // 0x18103dcc3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14536;

    // 0x18103dce1: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t662;
    *(uint8_t*)0x7fff001fecae = t663;
    *(uint8_t*)0x7fff001fecad = t664;
    *(uint8_t*)0x7fff001fecac = t665;
    *(uint8_t*)0x7fff001fecab = t666;
    *(uint8_t*)0x7fff001fecaa = t667;
    *(uint8_t*)0x7fff001feca9 = t668;
    *(uint64_t*)0x7fff001feca8 = v14571;

    // 0x18103dcec: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v14589;

    // 0x18103dd13: mov ecx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x18103dd22: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1c;
    *(uint8_t*)0x7fff001fed8e = 0xee;
    *(uint8_t*)0x7fff001fed8d = 0x80;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0x43;
    *(uint8_t*)0x7fff001fed8a = 0x12;
    *(uint8_t*)0x7fff001fed89 = 0x21;
    *(uint64_t*)0x7fff001fed88 = v14649;

    // 0x18103dd2d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t670;
    *(uint8_t*)0x7fff001fecce = t671;
    *(uint8_t*)0x7fff001feccd = t672;
    *(uint8_t*)0x7fff001feccc = t673;
    *(uint8_t*)0x7fff001feccb = t674;
    *(uint8_t*)0x7fff001fecca = t675;
    *(uint8_t*)0x7fff001fecc9 = t676;
    *(uint64_t*)0x7fff001fecc8 = v14662;

    // 0x18103dd42: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t677;
    *(uint8_t*)0x7fff001fecd6 = t678;
    *(uint8_t*)0x7fff001fecd5 = t679;
    *(uint8_t*)0x7fff001fecd4 = t680;
    *(uint8_t*)0x7fff001fecd3 = t681;
    *(uint8_t*)0x7fff001fecd2 = t682;
    *(uint8_t*)0x7fff001fecd1 = t683;
    *(uint64_t*)0x7fff001fecd0 = v14677;

    // 0x18103dd50: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14690;

    // 0x18103dd5e: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v14703;

    // 0x18103dd73: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v14718;

    // 0x18103dd81: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v14731;

    // 0x18103dd90: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fed6f = t684;
    *(uint8_t*)0x7fff001fed6e = t685;
    *(uint8_t*)0x7fff001fed6d = t686;
    *(uint8_t*)0x7fff001fed6c = t687;
    *(uint8_t*)0x7fff001fed6b = t688;
    *(uint8_t*)0x7fff001fed6a = t689;
    *(uint8_t*)0x7fff001fed69 = t690;
    *(uint64_t*)0x7fff001fed68 = v14716;

    // 0x18103ddab: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t691;
    *(uint8_t*)0x7fff001fecb6 = t692;
    *(uint8_t*)0x7fff001fecb5 = t693;
    *(uint8_t*)0x7fff001fecb4 = t694;
    *(uint8_t*)0x7fff001fecb3 = t695;
    *(uint8_t*)0x7fff001fecb2 = t696;
    *(uint8_t*)0x7fff001fecb1 = t697;
    *(uint64_t*)0x7fff001fecb0 = v14779;

    // 0x18103ddb5: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t698;
    *(uint8_t*)0x7fff001fee2e = t698;

    // 0x18103dddb: mov ecx, esi
    *(bytes<0>*)<sym> = t699;

    // 0x18103dde7: mov r10d, r9d
    *(bytes<0>*)<sym> = t700;

    // 0x18103de02: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t701;
    *(uint8_t*)0x7fff001fecbe = t702;
    *(uint8_t*)0x7fff001fecbd = t703;
    *(uint8_t*)0x7fff001fecbc = t704;
    *(uint8_t*)0x7fff001fecbb = t705;
    *(uint8_t*)0x7fff001fecba = t706;
    *(uint8_t*)0x7fff001fecb9 = t707;
    *(uint64_t*)0x7fff001fecb8 = v14892;

    // 0x18103de0c: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = t708;

    // 0x18103de35: mov ecx, esi
    *(bytes<0>*)<sym> = t709;

    // 0x18103de4c: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed68 = v14966;

    // 0x18103de6e: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t710;
    *(uint8_t*)0x7fff001fed4e = t711;
    *(uint8_t*)0x7fff001fed4d = t712;
    *(uint8_t*)0x7fff001fed4c = t713;
    *(uint8_t*)0x7fff001fed4b = t714;
    *(uint8_t*)0x7fff001fed4a = t715;
    *(uint8_t*)0x7fff001fed49 = t716;
    *(uint64_t*)0x7fff001fed48 = v15002;

    // 0x18103de7f: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = t717;
    *(uint8_t*)0x7fff001fecde = t718;
    *(uint8_t*)0x7fff001fecdd = t719;
    *(uint8_t*)0x7fff001fecdc = t720;
    *(uint8_t*)0x7fff001fecdb = t721;
    *(uint8_t*)0x7fff001fecda = t722;
    *(uint8_t*)0x7fff001fecd9 = t723;
    *(uint64_t*)0x7fff001fecd8 = v14553;

    // 0x18103df11: movzx eax, r10b
    *(bytes<0>*)<sym> = t724;
    *(bytes<0>*)<sym> = t725;

    // 0x18103df15: and eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t726;

    // 0x18103df1b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t727;
    *(uint8_t*)0x7fff001fedd6 = t728;
    *(uint8_t*)0x7fff001fedd5 = t729;
    *(uint8_t*)0x7fff001fedd4 = t730;
    *(uint8_t*)0x7fff001fedd3 = t731;
    *(uint8_t*)0x7fff001fedd2 = t732;
    *(uint8_t*)0x7fff001fedd1 = t733;
    *(uint64_t*)0x7fff001fedd0 = v15184;

    // 0x18103df48: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15237;

    // 0x18103df62: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1e0cee5f0ab3e8a5;

    // 0x18103df68: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18103dfb3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3031be4e35e8e8aa;

    // 0x18103dfbb: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18103dffb: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc12c012327c44e5;

    // 0x18103e006: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18103e049: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xb3;
    *(uint8_t*)0x7fff001fed46 = 0x61;
    *(uint8_t*)0x7fff001fed45 = 0xc5;
    *(uint8_t*)0x7fff001fed44 = 0xc9;
    *(uint8_t*)0x7fff001fed43 = 0x20;
    *(uint8_t*)0x7fff001fed42 = 0xf8;
    *(uint8_t*)0x7fff001fed41 = 0xba;
    *(uint64_t*)0x7fff001fed40 = v15542;

    // 0x18103e08f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t734;
    *(uint8_t*)0x7fff001fedde = t735;
    *(uint8_t*)0x7fff001feddd = t736;
    *(uint8_t*)0x7fff001feddc = t737;
    *(uint8_t*)0x7fff001feddb = t738;
    *(uint8_t*)0x7fff001fedda = t739;
    *(uint8_t*)0x7fff001fedd9 = t740;
    *(uint64_t*)0x7fff001fedd8 = v15634;

    // 0x18103e0ab: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v15675;

    // 0x18103e0af: and ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t741;

    // 0x18103e0b2: and ecx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t742;

    // 0x18103e0ce: and ecx, eax
    *(bytes<0>*)<sym> = t743;

    // 0x18103e0d4: or ecx, r10d
    *(bytes<0>*)<sym> = t744;

    // 0x18103e0da: and edx, ecx
    *(bytes<0>*)<sym> = t745;

    // 0x18103e0ed: and edx, 1
    *(bytes<0>*)<sym> = t746;

    // 0x18103e0fa: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t747;
    *(uint8_t*)0x7fff001fed36 = t748;
    *(uint8_t*)0x7fff001fed35 = t749;
    *(uint8_t*)0x7fff001fed34 = t750;
    *(uint8_t*)0x7fff001fed33 = t751;
    *(uint8_t*)0x7fff001fed32 = t752;
    *(uint8_t*)0x7fff001fed31 = t753;
    *(uint64_t*)0x7fff001fed30 = v15783;

    // 0x18103e208: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t754;
    *(uint8_t*)0x7fff001fed3e = t755;
    *(uint8_t*)0x7fff001fed3d = t756;
    *(uint8_t*)0x7fff001fed3c = t757;
    *(uint8_t*)0x7fff001fed3b = t758;
    *(uint8_t*)0x7fff001fed3a = t759;
    *(uint8_t*)0x7fff001fed39 = t760;
    *(uint64_t*)0x7fff001fed38 = v16112;

    // 0x18103e224: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16142;

    // 0x18103e239: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v15485;

    // 0x18103e243: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v16185;

    // 0x18103e25c: movzx eax, al
    *(bytes<0>*)<sym> = t761;
    *(bytes<0>*)<sym> = t762;

    // 0x18103e269: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t763;
    *(uint8_t*)0x7fff001fed2e = t764;
    *(uint8_t*)0x7fff001fed2d = t765;
    *(uint8_t*)0x7fff001fed2c = t766;
    *(uint8_t*)0x7fff001fed2b = t767;
    *(uint8_t*)0x7fff001fed2a = t768;
    *(uint8_t*)0x7fff001fed29 = t769;
    *(uint64_t*)0x7fff001fed28 = v16243;

    // 0x18103e288: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16278;

    // 0x18103e2b9: mov eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t643;

    // 0x18103e2c2: movzx r9d, al
    *(bytes<0>*)<sym> = t770;
    *(bytes<0>*)<sym> = t771;

    // 0x18103e2c6: and r9d, dword ptr [rbp - 0x11c]
    *(bytes<0>*)<sym> = t772;

    // 0x18103e2cd: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t773;
    *(uint8_t*)0x7fff001fee26 = t774;
    *(uint8_t*)0x7fff001fee25 = t775;
    *(uint8_t*)0x7fff001fee24 = t776;
    *(uint8_t*)0x7fff001fee23 = t777;
    *(uint8_t*)0x7fff001fee22 = t778;
    *(uint8_t*)0x7fff001fee21 = t779;
    *(uint64_t*)0x7fff001fee20 = v16380;

    // 0x18103e34f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16530;

    // 0x18103e364: mov r9d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t708;

    // 0x18103e37b: movzx edi, r9b
    *(bytes<0>*)<sym> = t780;
    *(bytes<0>*)<sym> = t781;

    // 0x18103e383: and r9d, edi
    *(bytes<0>*)<sym> = t782;

    // 0x18103e386: or r9d, eax
    *(bytes<0>*)<sym> = t783;

    // 0x18103e3c9: mov dword ptr [r9 + rdi], eax
    *(uint32_t*)0x7fff001fed68 = 0xe4b59a88;

    // 0x18103e3cd: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t784;
    *(uint8_t*)0x7fff001fedc6 = t785;
    *(uint8_t*)0x7fff001fedc5 = t786;
    *(uint8_t*)0x7fff001fedc4 = t787;
    *(uint8_t*)0x7fff001fedc3 = t788;
    *(uint8_t*)0x7fff001fedc2 = t789;
    *(uint8_t*)0x7fff001fedc1 = t790;
    *(uint64_t*)0x7fff001fedc0 = v16654;

    // 0x18103e427: mov qword ptr [r9 + rax], rdi
    *(uint8_t*)0x7fff001fed6f = 0x54;
    *(uint8_t*)0x7fff001fed6e = 0x1;
    *(uint8_t*)0x7fff001fed6d = 0xf;
    *(uint8_t*)0x7fff001fed6c = 0x19;
    *(uint8_t*)0x7fff001fed6b = 0x17;
    *(uint8_t*)0x7fff001fed6a = 0x64;
    *(uint8_t*)0x7fff001fed69 = 0x9c;
    *(uint64_t*)0x7fff001fed68 = v16819;

    // 0x18103e431: movsd xmm0, qword ptr [rbp - 0x1d0]
    *(bytes<0>*)<sym> = t791;

    // 0x18103e43f: movsd xmm1, qword ptr [rbp - 0x1e0]
    *(bytes<0>*)<sym> = t792;

    // 0x18103e447: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16794;

    // 0x18103e459: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t793;

    // 0x18103e46d: movups xmmword ptr [rax + rdx], xmm1
    *(uint8_t*)0x7fff001ff0cf = t607;
    *(uint8_t*)0x7fff001ff0ce = t608;
    *(uint8_t*)0x7fff001ff0cd = t609;
    *(uint8_t*)0x7fff001ff0cc = t610;
    *(uint8_t*)0x7fff001ff0cb = t611;
    *(uint8_t*)0x7fff001ff0ca = t612;
    *(uint8_t*)0x7fff001ff0c9 = t613;
    *(uint8_t*)0x7fff001ff0c8 = t794;
    *(uint8_t*)0x7fff001ff0c7 = t600;
    *(uint8_t*)0x7fff001ff0c6 = t601;
    *(uint8_t*)0x7fff001ff0c5 = t602;
    *(uint8_t*)0x7fff001ff0c4 = t603;
    *(uint8_t*)0x7fff001ff0c3 = t604;
    *(uint8_t*)0x7fff001ff0c2 = t605;
    *(uint8_t*)0x7fff001ff0c1 = t606;
    *(uint128_t*)0x7fff001ff0c0 = v16907;

    // 0x18103e4b1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t795;
    *(uint8_t*)0x7fff001fede6 = t796;
    *(uint8_t*)0x7fff001fede5 = t797;
    *(uint8_t*)0x7fff001fede4 = t798;
    *(uint8_t*)0x7fff001fede3 = t799;
    *(uint8_t*)0x7fff001fede2 = t800;
    *(uint8_t*)0x7fff001fede1 = t801;
    *(uint64_t*)0x7fff001fede0 = v16996;

    // 0x18103e4d3: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t802;
    *(uint8_t*)0x7fff001fee46 = t803;
    *(uint8_t*)0x7fff001fee45 = t804;
    *(uint8_t*)0x7fff001fee44 = t805;
    *(uint8_t*)0x7fff001fee43 = t806;
    *(uint8_t*)0x7fff001fee42 = t807;
    *(uint8_t*)0x7fff001fee41 = t808;
    *(uint64_t*)0x7fff001fee40 = v17039;

    // 0x18103e4de: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t809;
    *(uint8_t*)0x7fff001fedb6 = t810;
    *(uint8_t*)0x7fff001fedb5 = t811;
    *(uint8_t*)0x7fff001fedb4 = t812;
    *(uint8_t*)0x7fff001fedb3 = t813;
    *(uint8_t*)0x7fff001fedb2 = t814;
    *(uint8_t*)0x7fff001fedb1 = t815;
    *(uint64_t*)0x7fff001fedb0 = v17054;

    // 0x18103e4f2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t816;
    *(uint8_t*)0x7fff001fedae = t817;
    *(uint8_t*)0x7fff001fedad = t818;
    *(uint8_t*)0x7fff001fedac = t819;
    *(uint8_t*)0x7fff001fedab = t820;
    *(uint8_t*)0x7fff001fedaa = t821;
    *(uint8_t*)0x7fff001feda9 = t822;
    *(uint64_t*)0x7fff001feda8 = v17077;

    // 0x18103e508: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t823;
    *(uint8_t*)0x7fff001fee26 = t824;
    *(uint8_t*)0x7fff001fee25 = t825;
    *(uint8_t*)0x7fff001fee24 = t826;
    *(uint8_t*)0x7fff001fee23 = t827;
    *(uint8_t*)0x7fff001fee22 = t828;
    *(uint8_t*)0x7fff001fee21 = t829;
    *(uint64_t*)0x7fff001fee20 = v17104;

    // 0x18103e521: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t830;
    *(uint8_t*)0x7fff001feebe = t831;
    *(uint8_t*)0x7fff001feebd = t832;
    *(uint8_t*)0x7fff001feebc = t833;
    *(uint8_t*)0x7fff001feebb = t834;
    *(uint8_t*)0x7fff001feeba = t835;
    *(uint8_t*)0x7fff001feeb9 = t836;
    *(uint64_t*)0x7fff001feeb8 = v17139;

    // 0x18103e532: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t837;
    *(uint8_t*)0x7fff001fed86 = t838;
    *(uint8_t*)0x7fff001fed85 = t839;
    *(uint8_t*)0x7fff001fed84 = t840;
    *(uint8_t*)0x7fff001fed83 = t841;
    *(uint8_t*)0x7fff001fed82 = t842;
    *(uint8_t*)0x7fff001fed81 = t843;
    *(uint64_t*)0x7fff001fed80 = v17170;

    // 0x18103e547: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t844;
    *(uint8_t*)0x7fff001feec6 = t845;
    *(uint8_t*)0x7fff001feec5 = t846;
    *(uint8_t*)0x7fff001feec4 = t847;
    *(uint8_t*)0x7fff001feec3 = t848;
    *(uint8_t*)0x7fff001feec2 = t849;
    *(uint8_t*)0x7fff001feec1 = t850;
    *(uint64_t*)0x7fff001feec0 = v17199;

    // 0x18103e563: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t851;
    *(uint8_t*)0x7fff001fee1e = t852;
    *(uint8_t*)0x7fff001fee1d = t853;
    *(uint8_t*)0x7fff001fee1c = t854;
    *(uint8_t*)0x7fff001fee1b = t855;
    *(uint8_t*)0x7fff001fee1a = t856;
    *(uint8_t*)0x7fff001fee19 = t857;
    *(uint64_t*)0x7fff001fee18 = v17232;

    // 0x18103e56e: mov qword ptr [r12 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t858;
    *(uint8_t*)0x7fff001feefe = t859;
    *(uint8_t*)0x7fff001feefd = t860;
    *(uint8_t*)0x7fff001feefc = t861;
    *(uint8_t*)0x7fff001feefb = t862;
    *(uint8_t*)0x7fff001feefa = t863;
    *(uint8_t*)0x7fff001feef9 = t864;
    *(uint64_t*)0x7fff001feef8 = v17251;

    // 0x18103e59b: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t865;
    *(uint8_t*)0x7fff001fef36 = t866;
    *(uint8_t*)0x7fff001fef35 = t867;
    *(uint8_t*)0x7fff001fef34 = t868;
    *(uint8_t*)0x7fff001fef33 = t869;
    *(uint8_t*)0x7fff001fef32 = t870;
    *(uint8_t*)0x7fff001fef31 = t871;
    *(uint64_t*)0x7fff001fef30 = v16337;

    // 0x18103e5c5: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = t872;
    *(uint8_t*)0x7fff001fef8e = t873;
    *(uint8_t*)0x7fff001fef8d = t874;
    *(uint8_t*)0x7fff001fef8c = t875;
    *(uint8_t*)0x7fff001fef8b = t876;
    *(uint8_t*)0x7fff001fef8a = t877;
    *(uint8_t*)0x7fff001fef89 = t878;
    *(uint64_t*)0x7fff001fef88 = v16899;

    // 0x18103e5f1: mov qword ptr [r12 + 0x140], r8
    *(uint8_t*)0x7fff001fef87 = t879;
    *(uint8_t*)0x7fff001fef86 = t880;
    *(uint8_t*)0x7fff001fef85 = t881;
    *(uint8_t*)0x7fff001fef84 = t882;
    *(uint8_t*)0x7fff001fef83 = t883;
    *(uint8_t*)0x7fff001fef82 = t884;
    *(uint8_t*)0x7fff001fef81 = t885;
    *(uint64_t*)0x7fff001fef80 = v16891;

    // 0x18103e604: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t886;
    *(uint8_t*)0x7fff001fefb6 = t887;
    *(uint8_t*)0x7fff001fefb5 = t888;
    *(uint8_t*)0x7fff001fefb4 = t889;
    *(uint8_t*)0x7fff001fefb3 = t890;
    *(uint8_t*)0x7fff001fefb2 = t891;
    *(uint8_t*)0x7fff001fefb1 = t892;
    *(uint64_t*)0x7fff001fefb0 = v17489;

    // 0x18103e61e: mov qword ptr [r12 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t893;
    *(uint8_t*)0x7fff001fefce = t894;
    *(uint8_t*)0x7fff001fefcd = t895;
    *(uint8_t*)0x7fff001fefcc = t896;
    *(uint8_t*)0x7fff001fefcb = t897;
    *(uint8_t*)0x7fff001fefca = t898;
    *(uint8_t*)0x7fff001fefc9 = t899;
    *(uint64_t*)0x7fff001fefc8 = v17542;

    // 0x18103e626: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = t900;
    *(uint8_t*)0x7fff001fefc6 = t901;
    *(uint8_t*)0x7fff001fefc5 = t902;
    *(uint8_t*)0x7fff001fefc4 = t903;
    *(uint8_t*)0x7fff001fefc3 = t904;
    *(uint8_t*)0x7fff001fefc2 = t905;
    *(uint8_t*)0x7fff001fefc1 = t906;
    *(uint64_t*)0x7fff001fefc0 = v17534;

    // 0x18103e696: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t907;
    *(uint8_t*)0x7fff001fefde = t908;
    *(uint8_t*)0x7fff001fefdd = t909;
    *(uint8_t*)0x7fff001fefdc = t910;
    *(uint8_t*)0x7fff001fefdb = t911;
    *(uint8_t*)0x7fff001fefda = t912;
    *(uint8_t*)0x7fff001fefd9 = t913;
    *(uint64_t*)0x7fff001fefd8 = v17662;

    // 0x1803c4221: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1803c4226;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t914;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t915;

    // 0x1803c422e: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1803c4233;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t916;
    *(uint8_t*)0x7fff001feff6 = t917;
    *(uint8_t*)0x7fff001feff5 = t918;
    *(uint8_t*)0x7fff001feff4 = t919;
    *(uint8_t*)0x7fff001feff3 = t920;
    *(uint8_t*)0x7fff001feff2 = t921;
    *(uint8_t*)0x7fff001feff1 = t922;
    *(uint64_t*)0x7fff001feff0 = v17911;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t923;
    *(uint8_t*)0x7fff001fefee = t924;
    *(uint8_t*)0x7fff001fefed = t925;
    *(uint8_t*)0x7fff001fefec = t926;
    *(uint8_t*)0x7fff001fefeb = t927;
    *(uint8_t*)0x7fff001fefea = t928;
    *(uint8_t*)0x7fff001fefe9 = t929;
    *(uint64_t*)0x7fff001fefe8 = v17915;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v17925;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t930;
    *(uint8_t*)0x7fff001fefde = t931;
    *(uint8_t*)0x7fff001fefdd = t932;
    *(uint8_t*)0x7fff001fefdc = t933;
    *(uint8_t*)0x7fff001fefdb = t934;
    *(uint8_t*)0x7fff001fefda = t935;
    *(uint8_t*)0x7fff001fefd9 = t936;
    *(uint64_t*)0x7fff001fefd8 = v17931;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t937;
    *(uint8_t*)0x7fff001fefd6 = t938;
    *(uint8_t*)0x7fff001fefd5 = t939;
    *(uint8_t*)0x7fff001fefd4 = t940;
    *(uint8_t*)0x7fff001fefd3 = t941;
    *(uint8_t*)0x7fff001fefd2 = t942;
    *(uint8_t*)0x7fff001fefd1 = t943;
    *(uint64_t*)0x7fff001fefd0 = v17889;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t944;
    *(uint8_t*)0x7fff001fefce = t945;
    *(uint8_t*)0x7fff001fefcd = t946;
    *(uint8_t*)0x7fff001fefcc = t947;
    *(uint8_t*)0x7fff001fefcb = t948;
    *(uint8_t*)0x7fff001fefca = t949;
    *(uint8_t*)0x7fff001fefc9 = t950;
    *(uint64_t*)0x7fff001fefc8 = v17923;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;
```
