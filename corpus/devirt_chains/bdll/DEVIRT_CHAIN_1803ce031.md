# Devirtualized pseudocode — chain bdll_1803ce031

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ce031` |
| seed | `0x14d6d81c859995f5` |
| insns_emulated | `4000` |
| expected_insns | `2419` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbde` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2197 |
| raw mem_writes | 5371 |
| stmts after lifting | 7568 |
| constant-only writes before fold | 5671 |
| constant-only writes after fold  | 5671 |
| byte-stores coalesced | 239 |
| stmts killed by DCE | 4900 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x18031d900
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbe0
```

## CSE common sub-expressions

```
    t1 = (v6495 - v6493)
    t2 = -(v6493)
    t3 = (v6525 + v6493)
    t4 = (v6533 - v6525)
    t5 = (v6604 + v6541)
    t6 = (v6638 ^ v3456)
    t7 = (v6698 - v6691)
    t8 = (v6753 + v6691)
    t9 = (v7256 * v7258)
   t10 = (v7258 - v7249)
   t11 = (v7260 - v7249)
   t12 = (v7302 + v7284)
   t13 = -(v7325)
   t14 = (v7339 + v7325)
   t15 = -(v7343)
   t16 = (v7343 + v7361)
   t17 = (v7371 - v7361)
   t18 = (v7395 + v7379)
   t19 = concat(extract<63:8>(v7379), 0x1)
   t20 = concat(extract<63:8>(v7361), 0x0)
   t21 = zext<?>(v7434)
   t22 = concat(extract<63:8>(v7379), 0x12)
   t23 = concat(extract<63:8>(v7379), 0x0)
   t24 = (v7475 - v7477)
   t25 = (v7487 + v7477)
   t26 = (v7734 - v7732)
   t27 = (v6691 - v7732)
   t28 = (v7748 - v7744)
   t29 = (v7764 + v7744)
   t30 = (v7732 + v7768)
   t31 = -(v7768)
   t32 = (v7792 + v7776)
   t33 = (v7804 - v7806)
   t34 = (v7818 + v7806)
   t35 = (v8015 - v8017)
   t36 = (v8027 + v8017)
   t37 = (v8912 * v8910)
   t38 = (v8933 * v8931)
   t39 = (v8935 + v8939)
   t40 = (v9070 + v8935)
   t41 = (v9078 - v9011)
   t42 = (v9094 + v9086)
   t43 = (v9011 + v8918)
   t44 = (v9121 + v9104)
   t45 = (v8941 - v9011)
   t46 = (v9161 - v9104)
   t47 = zext<?>(v9796)
   t48 = zext<?>(v9799)
   t49 = zext<?>(v9808)
   t50 = zext<?>(v9813)
   t51 = zext<?>(v9824)
   t52 = zext<?>(v9832)
   t53 = (v9842 >> 0x1b)
   t54 = (v9246 >> 0x1b)
   t55 = concat(0x0, (((~(v9889) & ~(v9893)) == 1) ? 0x1 : 0x0))
   t56 = concat(0x0, ((v9909 == 0) ? 0x1 : 0x0))
   t57 = zext<?>(v9913)
   t58 = zext<?>(v9924)
   t59 = zext<?>(v9933)
   t60 = (v9934 << 0x1b)
   t61 = (v9833 | v9944)
   t62 = zext<?>(v9958)
   t63 = (v9794 >> 0x36)
   t64 = (v9973 >> 0x36)
   t65 = zext<?>(v9982)
   t66 = zext<?>(v9991)
   t67 = zext<?>(v10000)
   t68 = concat(0x0, (((~(v10017) & ~(v10021)) == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, ((v10052 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v10056)
   t71 = zext<?>(v10064)
   t72 = concat(0x0, ((v10091 == 0) ? 0x1 : 0x0))
   t73 = concat(0x0, ((v10091 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v10097)
   t75 = zext<?>(v10105)
   t76 = zext<?>(v10113)
   t77 = zext<?>(v10122)
   t78 = zext<?>(v10131)
   t79 = (v10132 << 0x36)
   t80 = (v9951 & v10147)
   t81 = (v10149 | v10140)
   t82 = (v10165 ^ v10163)
   t83 = (v10167 * v10163)
   t84 = (v10178 >> 0x3c)
   t85 = (v10187 >> 0x20)
   t86 = (v10189 >> (zext<64>(extract<7:0>(v10180)) & 0x3f))
   t87 = (v10196 ^ v10174)
   t88 = (v10218 * v10163)
   t89 = (v10231 ^ v10229)
   t90 = (v10233 * v10229)
   t91 = (v10244 >> 0x3c)
   t92 = (v10253 >> 0x20)
   t93 = (v10255 >> (zext<64>(extract<7:0>(v10246)) & 0x3f))
   t94 = (v10262 ^ v10240)
   t95 = (v10269 * v10229)
   t96 = (v10225 ^ v10276)
   t97 = concat(0x0, ((v10302 == 0) ? 0x1 : 0x0))
   t98 = concat(0x128743b47f98d0, ((v10302 == 1) ? 0x1 : 0x0))
   t99 = (v10325 ^ v10323)
  t100 = (v10338 * v10323)
  t101 = (v10349 >> 0x3c)
  t102 = (v10358 >> 0x20)
  t103 = (v10360 >> (zext<64>(extract<7:0>(v10351)) & 0x3f))
  t104 = (v10367 ^ v10345)
  t105 = (v10374 * v10323)
  t106 = (v10381 ^ v10276)
  t107 = concat(0x0, ((v10414 == 0) ? 0x1 : 0x0))
  t108 = concat(0x0, ((v10414 == 1) ? 0x1 : 0x0))
  t109 = (v10156 ^ v10444)
  t110 = (v10446 * v10444)
  t111 = (v10457 >> 0x3c)
  t112 = (v10466 >> 0x20)
  t113 = (v10468 >> (zext<64>(extract<7:0>(v10459)) & 0x3f))
  t114 = (v10475 ^ v10453)
  t115 = (v10482 * v10444)
  t116 = zext<?>(v10493)
  t117 = concat(extract<63:8>(v10494), (((v10414 == 1) ? 0x1 : 0x0) & ((v10302 == 1) ? 0x1 : 0x0)))
  t118 = (v10489 ^ v10276)
  t119 = concat(0x0, ((v10525 == 0) ? 0x1 : 0x0))
  t120 = concat(0x0, ((v10525 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v10552)
  t122 = zext<?>(v10555)
  t123 = (v10565 * v10556)
  t124 = (v10594 - v10567)
  t125 = (v9765 - v10567)
  t126 = (v10567 + v9606)
  t127 = (v10610 - v10628)
  t128 = (v10618 + v10628)
  t129 = (v10675 * v10571)
  t130 = (v10687 - v10683)
  t131 = (v10703 + v10683)
  t132 = (v10711 + v10719)
  t133 = (v11192 * v11208)
  t134 = (v11200 - v11210)
  t135 = (v11226 + v11210)
  t136 = (v11234 + v11222)
  t137 = (v11250 * v9233)
  t138 = (v11258 ^ v11256)
  t139 = (v11262 * v11256)
  t140 = (v11273 >> 0x3c)
  t141 = (v11282 >> 0x20)
  t142 = (v11284 >> (zext<64>(extract<7:0>(v11275)) & 0x3f))
  t143 = (v11300 ^ v11298)
  t144 = (v11302 * v11298)
  t145 = (v11313 >> 0x3c)
  t146 = (v11322 >> 0x20)
  t147 = (v11324 >> (zext<64>(extract<7:0>(v11315)) & 0x3f))
  t148 = (v11291 ^ v11269)
  t149 = (v11338 * v11256)
  t150 = (v11331 ^ v11309)
  t151 = (v11349 * v11298)
  t152 = (v11362 ^ v11360)
  t153 = (v11364 * v11360)
  t154 = (v11375 >> 0x3c)
  t155 = (v11384 >> 0x20)
  t156 = (v11386 >> (zext<64>(extract<7:0>(v11377)) & 0x3f))
  t157 = (v11393 ^ v11371)
  t158 = (v11400 * v11360)
  t159 = (v11407 ^ v11345)
  t160 = (v11420 ^ v11418)
  t161 = (v11433 * v11418)
  t162 = (v11444 >> 0x3c)
  t163 = (v11453 >> 0x20)
  t164 = (v11455 >> (zext<64>(extract<7:0>(v11446)) & 0x3f))
  t165 = (v11469 ^ v11411)
  t166 = (v11462 ^ v11440)
  t167 = (v11478 * v11418)
  t168 = (v11485 ^ v11345)
  t169 = (v11496 ^ v11489)
  t170 = (v11356 ^ v11345)
  t171 = (v11523 + v11505)
  t172 = (v11498 | v11471)
  t173 = concat(0x0, ((v11545 == 1) ? 0x1 : 0x0))
  t174 = (v11551 ^ v11549)
  t175 = (v11553 * v11549)
  t176 = (v11564 >> 0x3c)
  t177 = (v11573 >> 0x20)
  t178 = (v11575 >> (zext<64>(extract<7:0>(v11566)) & 0x3f))
  t179 = (v11582 ^ v11560)
  t180 = (v11589 * v11549)
  t181 = (v11596 ^ v11345)
  t182 = concat(0x0, ((v11615 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v11621)
  t184 = (v11525 * v11622)
  t185 = (v11668 - v11640)
  t186 = (v11678 + v11640)
  t187 = (v11692 ^ v11690)
  t188 = (v11694 * v11690)
  t189 = (v11705 >> 0x3c)
  t190 = (v11714 >> 0x20)
  t191 = (v11716 >> (zext<64>(extract<7:0>(v11707)) & 0x3f))
  t192 = (v11723 ^ v11701)
  t193 = (v11730 * v11690)
  t194 = (v11737 ^ v10276)
  t195 = (v11741 - v11682)
  t196 = (v11809 + v11759)
  t197 = zext<?>(v11883)
  t198 = (v11811 * v11884)
  t199 = (v11902 + v11682)
  t200 = (v11930 - v11928)
  t201 = -(v11928)
  t202 = concat(extract<63:8>(v11961), 0x0)
  t203 = zext<?>(v12179)
  t204 = concat(extract<63:8>(v12180), 0x0)
  t205 = (v12325 - v11682)
  t206 = (v12327 - v12335)
  t207 = (v12337 - v12345)
  t208 = (v12355 + v12347)
  t209 = (v11940 - v12389)
  t210 = (v12403 ^ v12399)
  t211 = (v12405 * v12399)
  t212 = (v12416 >> 0x3c)
  t213 = (v12425 >> 0x20)
  t214 = (v12427 >> (zext<64>(extract<7:0>(v12418)) & 0x3f))
  t215 = (v12441 + v12391)
  t216 = (v12434 ^ v12412)
  t217 = (v12451 * v12399)
  t218 = (v12464 ^ v12462)
  t219 = (v12466 * v12462)
  t220 = (v12477 >> 0x3c)
  t221 = (v12486 >> 0x20)
  t222 = (v12488 >> (zext<64>(extract<7:0>(v12479)) & 0x3f))
  t223 = (v12495 ^ v12473)
  t224 = (v12502 * v12462)
  t225 = (v12509 ^ v12458)
  t226 = (v12520 ^ v12513)
  t227 = (v12531 ^ v12529)
  t228 = (v12533 * v12529)
  t229 = (v12544 >> 0x3c)
  t230 = (v12553 >> 0x20)
  t231 = (v12555 >> (zext<64>(extract<7:0>(v12546)) & 0x3f))
  t232 = (v12562 ^ v12540)
  t233 = (v12569 * v12529)
  t234 = (v12576 ^ v12458)
  t235 = (v12589 ^ v12587)
  t236 = (v12591 * v12587)
  t237 = (v12602 >> 0x3c)
  t238 = (v12611 >> 0x20)
  t239 = (v12613 >> (zext<64>(extract<7:0>(v12604)) & 0x3f))
  t240 = (v12627 ^ v12580)
  t241 = (v12629 | v12522)
  t242 = (v12620 ^ v12598)
  t243 = (v12643 * v12587)
  t244 = (v12650 ^ v12458)
  t245 = (v12661 ^ v12654)
  t246 = (v12663 | v12636)
  t247 = concat(0x0, ((v12710 == 1) ? 0x1 : 0x0))
  t248 = (v12401 ^ v12714)
  t249 = (v12716 * v12714)
  t250 = (v12727 >> 0x3c)
  t251 = (v12736 >> 0x20)
  t252 = (v12738 >> (zext<64>(extract<7:0>(v12729)) & 0x3f))
  t253 = (v12745 ^ v12723)
  t254 = (v12752 * v12714)
  t255 = (v12759 ^ v12458)
  t256 = (v12763 - v11682)
  t257 = (v12781 - v12335)
  t258 = (v12791 - v11961)
  t259 = (v12823 + v12815)
  t260 = (v11682 + v9181)
  t261 = (v12833 + v12789)
  t262 = (v12841 + v12389)
  t263 = (v12857 + v12889)
  t264 = (v12928 * v12924)
  t265 = (v12930 + v8914)
  t266 = (v12942 * v12924)
  t267 = (v12948 * v12922)
  t268 = (v12956 * v12922)
  t269 = (v12950 + v12944)
  t270 = (v12963 + v12944)
  t271 = (v12967 * v12983)
  t272 = (v12934 + v12985)
  t273 = (v12975 - v12985)
  t274 = (v13038 - v13020)
  t275 = (v13048 | v11622)
  t276 = (v13050 | v12983)
  t277 = (v13064 * v13040)
  t278 = (v13030 - v13068)
  t279 = (v13082 + v13074)
  t280 = (v13072 - v13068)
  t281 = (v13180 - v13176)
  t282 = (v13263 + v12989)
  t283 = (v13295 - v13288)
  t284 = (v13305 + v13297)
  t285 = (v13068 + v13020)
  t286 = (v13337 + v13176)
  t287 = (v13421 * v13419)
  t288 = (v13755 + v13423)
  t289 = (v13767 * v13774)
  t290 = (v13780 * v13774)
  t291 = (v13792 + v13788)
  t292 = (v13776 - v13788)
  t293 = (v13782 - v13788)
  t294 = (v13818 * v13820)
  t295 = (v13810 - v13822)
  t296 = (v13851 + v13822)
  t297 = (v13802 - v13822)
  t298 = (v13853 + v13847)
  t299 = (v13861 - v13847)
  t300 = (v14026 * v9246)
  t301 = (v14060 - v14053)
  t302 = (v14070 + v14062)
  t303 = (v14124 | v10527)
  t304 = (v14142 | v10416)
  t305 = (v14144 | v14126)
  t306 = (v14165 * v14158)
  t307 = (v14171 + v14167)
  t308 = (v14173 * v9263)
  t309 = (v14225 | v13820)
  t310 = (v14239 * v14217)
  t311 = (v14252 + v14246)
  t312 = (v14283 * v14279)
  t313 = (v14291 + v14285)
  t314 = (v14303 + v14295)
  t315 = (v14313 * v14281)
  t316 = (v14319 * v14281)
  t317 = (v14315 + v14330)
  t318 = (v14326 - v14330)
  t319 = (v14350 | v13820)
  t320 = (v14342 * v14352)
  t321 = (v14370 + v14334)
  t322 = (v14396 | v11622)
  t323 = (v14403 | v13830)
  t324 = (v14410 | v13820)
  t325 = (v14424 * v14386)
  t326 = zext<?>(v14532)
  t327 = concat(extract<63:8>(v14533), (((v10525 == 1) ? 0x1 : 0x0) & ((v10302 == 1) ? 0x1 : 0x0)))
  t328 = concat(0x0, (0x1 & (((v10525 == 1) ? 0x1 : 0x0) & ((v10302 == 1) ? 0x1 : 0x0))))
  t329 = zext<?>(v14552)
  t330 = zext<?>(v14557)
  t331 = (v14621 | v14558)
  t332 = (v14642 * v14476)
  t333 = extract<127:64>((zext<?>(v14642) * 0x14990bca80a62056))
  t334 = (v14644 + v14445)
  t335 = ((v14653 + v14669) + zext<?>(v14663))
  t336 = (v14679 + v14661)
  t337 = ((v14689 + v14671) + zext<?>(v14683))
  t338 = (v14777 * v14773)
  t339 = (v14779 + v14769)
  t340 = (v14791 + v14783)
  t341 = (v14801 * v14775)
  t342 = (v14807 * v14775)
  t343 = (v14803 + v14820)
  t344 = (v14814 - v14820)
  t345 = (v14832 * v14352)
  t346 = (v14840 + v14824)
  t347 = concat(0x0, (((v10525 == 0) ? 0x1 : 0x0) | v10426))
  t348 = concat(0x0, (((v10302 == 0) ? 0x1 : 0x0) | (((v10525 == 0) ? 0x1 : 0x0) | v10426)))
  t349 = zext<?>(v14896)
  t350 = (v15029 - v15031)
  t351 = (v15041 + v15031)
  t352 = (v15055 - v15047)
  t353 = (v15065 + v15057)
  t354 = (v15067 * v15075)
  t355 = (v15081 - v15047)
  t356 = (v15083 - v15077)
  t357 = (v15101 + v15099)
  t358 = (v15113 - v15047)
  t359 = (v15126 - v15077)
  t360 = (v15144 - v15142)
  t361 = (v15160 + v15152)
  t362 = (v15047 + v15142)
  t363 = (v15170 + v15077)
  t364 = (v15194 + v15186)
  t365 = (v15229 + v12763)
  t366 = (v15282 * v15284)
  t367 = (v15290 * v15284)
  t368 = (v15296 + v15292)
  t369 = (v15298 + 0x34400)
  t370 = (v15292 - v15314)
  t371 = (v15326 + v15318)
  t372 = (v15328 * v15075)
  t373 = (v15318 - v15336)
  t374 = (v15348 + v15340)
  t375 = (v15340 - v15358)
  t376 = (v15370 + v15362)
  t377 = (v15392 + v15384)
  t378 = (v15286 + v15243)
  t379 = (v15406 + v15314)
  t380 = (v15414 + v15336)
  t381 = (v15422 + v15358)
  t382 = (v15454 + v15446)
  t383 = (v15456 + v12899)
  t384 = zext<?>(v15548)
  t385 = extract<63:56>(v2059)
  t386 = extract<55:48>(v2059)
  t387 = extract<47:40>(v2059)
  t388 = extract<39:32>(v2059)
  t389 = extract<31:24>(v2059)
  t390 = extract<23:16>(v2059)
  t391 = extract<15:8>(v2059)
  t392 = extract<63:56>(v2050)
  t393 = extract<55:48>(v2050)
  t394 = extract<47:40>(v2050)
  t395 = extract<39:32>(v2050)
  t396 = extract<31:24>(v2050)
  t397 = extract<23:16>(v2050)
  t398 = extract<15:8>(v2050)
  t399 = extract<63:56>(v2056)
  t400 = extract<55:48>(v2056)
  t401 = extract<47:40>(v2056)
  t402 = extract<39:32>(v2056)
  t403 = extract<31:24>(v2056)
  t404 = extract<23:16>(v2056)
  t405 = extract<15:8>(v2056)
  t406 = extract<63:56>(v2048)
  t407 = extract<55:48>(v2048)
  t408 = extract<47:40>(v2048)
  t409 = extract<39:32>(v2048)
  t410 = extract<31:24>(v2048)
  t411 = extract<23:16>(v2048)
  t412 = extract<15:8>(v2048)
  t413 = extract<63:56>(v2049)
  t414 = extract<55:48>(v2049)
  t415 = extract<47:40>(v2049)
  t416 = extract<39:32>(v2049)
  t417 = extract<31:24>(v2049)
  t418 = extract<23:16>(v2049)
  t419 = extract<15:8>(v2049)
  t420 = extract<63:56>(v2055)
  t421 = extract<55:48>(v2055)
  t422 = extract<47:40>(v2055)
  t423 = extract<39:32>(v2055)
  t424 = extract<31:24>(v2055)
  t425 = extract<23:16>(v2055)
  t426 = extract<15:8>(v2055)
  t427 = extract<63:56>(v2054)
  t428 = extract<55:48>(v2054)
  t429 = extract<47:40>(v2054)
  t430 = extract<39:32>(v2054)
  t431 = extract<31:24>(v2054)
  t432 = extract<23:16>(v2054)
  t433 = extract<15:8>(v2054)
  t434 = extract<63:56>(v2051)
  t435 = extract<55:48>(v2051)
  t436 = extract<47:40>(v2051)
  t437 = extract<39:32>(v2051)
  t438 = extract<31:24>(v2051)
  t439 = extract<23:16>(v2051)
  t440 = extract<15:8>(v2051)
  t441 = extract<63:56>(v2247)
  t442 = extract<55:48>(v2247)
  t443 = extract<47:40>(v2247)
  t444 = extract<39:32>(v2247)
  t445 = extract<31:24>(v2247)
  t446 = extract<23:16>(v2247)
  t447 = extract<15:8>(v2247)
  t448 = extract<63:56>(v2058)
  t449 = extract<55:48>(v2058)
  t450 = extract<47:40>(v2058)
  t451 = extract<39:32>(v2058)
  t452 = extract<31:24>(v2058)
  t453 = extract<23:16>(v2058)
  t454 = extract<15:8>(v2058)
  t455 = extract<63:56>(v2053)
  t456 = extract<55:48>(v2053)
  t457 = extract<47:40>(v2053)
  t458 = extract<39:32>(v2053)
  t459 = extract<31:24>(v2053)
  t460 = extract<23:16>(v2053)
  t461 = extract<15:8>(v2053)
  t462 = extract<63:56>(v2057)
  t463 = extract<55:48>(v2057)
  t464 = extract<47:40>(v2057)
  t465 = extract<39:32>(v2057)
  t466 = extract<31:24>(v2057)
  t467 = extract<23:16>(v2057)
  t468 = extract<15:8>(v2057)
  t469 = extract<63:56>(v3301)
  t470 = extract<55:48>(v3301)
  t471 = extract<47:40>(v3301)
  t472 = extract<39:32>(v3301)
  t473 = extract<31:24>(v3301)
  t474 = extract<23:16>(v3301)
  t475 = extract<15:8>(v3301)
  t476 = extract<63:56>(v3376)
  t477 = extract<55:48>(v3376)
  t478 = extract<47:40>(v3376)
  t479 = extract<39:32>(v3376)
  t480 = extract<31:24>(v3376)
  t481 = extract<23:16>(v3376)
  t482 = extract<15:8>(v3376)
  t483 = extract<63:56>(v3389)
  t484 = extract<55:48>(v3389)
  t485 = extract<47:40>(v3389)
  t486 = extract<39:32>(v3389)
  t487 = extract<31:24>(v3389)
  t488 = extract<23:16>(v3389)
  t489 = extract<15:8>(v3389)
  t490 = extract<63:56>(v3402)
  t491 = extract<55:48>(v3402)
  t492 = extract<47:40>(v3402)
  t493 = extract<39:32>(v3402)
  t494 = extract<31:24>(v3402)
  t495 = extract<23:16>(v3402)
  t496 = extract<15:8>(v3402)
  t497 = extract<63:56>(v3417)
  t498 = extract<55:48>(v3417)
  t499 = extract<47:40>(v3417)
  t500 = extract<39:32>(v3417)
  t501 = extract<31:24>(v3417)
  t502 = extract<23:16>(v3417)
  t503 = extract<15:8>(v3417)
  t504 = extract<63:56>(v3443)
  t505 = extract<55:48>(v3443)
  t506 = extract<47:40>(v3443)
  t507 = extract<39:32>(v3443)
  t508 = extract<31:24>(v3443)
  t509 = extract<23:16>(v3443)
  t510 = extract<15:8>(v3443)
  t511 = extract<63:56>(v3456)
  t512 = extract<55:48>(v3456)
  t513 = extract<47:40>(v3456)
  t514 = extract<39:32>(v3456)
  t515 = extract<31:24>(v3456)
  t516 = extract<23:16>(v3456)
  t517 = extract<15:8>(v3456)
  t518 = extract<63:56>(v3508)
  t519 = extract<55:48>(v3508)
  t520 = extract<47:40>(v3508)
  t521 = extract<39:32>(v3508)
  t522 = extract<31:24>(v3508)
  t523 = extract<23:16>(v3508)
  t524 = extract<15:8>(v3508)
  t525 = extract<63:56>(v6608)
  t526 = extract<55:48>(v6608)
  t527 = extract<47:40>(v6608)
  t528 = extract<39:32>(v6608)
  t529 = extract<31:24>(v6608)
  t530 = extract<23:16>(v6608)
  t531 = extract<15:8>(v6608)
  t532 = extract<63:56>(v6757)
  t533 = extract<55:48>(v6757)
  t534 = extract<47:40>(v6757)
  t535 = extract<39:32>(v6757)
  t536 = extract<31:24>(v6757)
  t537 = extract<23:16>(v6757)
  t538 = extract<15:8>(v6757)
  t539 = extract<63:56>(v7306)
  t540 = extract<55:48>(v7306)
  t541 = extract<47:40>(v7306)
  t542 = extract<39:32>(v7306)
  t543 = extract<31:24>(v7306)
  t544 = extract<23:16>(v7306)
  t545 = extract<15:8>(v7306)
  t546 = extract<31:0>(v7427)
  t547 = extract<63:56>(v7491)
  t548 = extract<55:48>(v7491)
  t549 = extract<47:40>(v7491)
  t550 = extract<39:32>(v7491)
  t551 = extract<31:24>(v7491)
  t552 = extract<23:16>(v7491)
  t553 = extract<15:8>(v7491)
  t554 = extract<63:56>(v7822)
  t555 = extract<55:48>(v7822)
  t556 = extract<47:40>(v7822)
  t557 = extract<39:32>(v7822)
  t558 = extract<31:24>(v7822)
  t559 = extract<23:16>(v7822)
  t560 = extract<15:8>(v7822)
  t561 = extract<63:56>(v8031)
  t562 = extract<55:48>(v8031)
  t563 = extract<47:40>(v8031)
  t564 = extract<39:32>(v8031)
  t565 = extract<31:24>(v8031)
  t566 = extract<23:16>(v8031)
  t567 = extract<15:8>(v8031)
  t568 = extract<63:56>(v8531)
  t569 = extract<55:48>(v8531)
  t570 = extract<47:40>(v8531)
  t571 = extract<39:32>(v8531)
  t572 = extract<31:24>(v8531)
  t573 = extract<23:16>(v8531)
  t574 = extract<15:8>(v8531)
  t575 = extract<63:56>(v8544)
  t576 = extract<55:48>(v8544)
  t577 = extract<47:40>(v8544)
  t578 = extract<39:32>(v8544)
  t579 = extract<31:24>(v8544)
  t580 = extract<23:16>(v8544)
  t581 = extract<15:8>(v8544)
  t582 = extract<63:56>(v8557)
  t583 = extract<55:48>(v8557)
  t584 = extract<47:40>(v8557)
  t585 = extract<39:32>(v8557)
  t586 = extract<31:24>(v8557)
  t587 = extract<23:16>(v8557)
  t588 = extract<15:8>(v8557)
  t589 = extract<63:56>(v7399)
  t590 = extract<55:48>(v7399)
  t591 = extract<47:40>(v7399)
  t592 = extract<39:32>(v7399)
  t593 = extract<31:24>(v7399)
  t594 = extract<23:16>(v7399)
  t595 = extract<15:8>(v7399)
  t596 = extract<63:56>(v8581)
  t597 = extract<55:48>(v8581)
  t598 = extract<47:40>(v8581)
  t599 = extract<39:32>(v8581)
  t600 = extract<31:24>(v8581)
  t601 = extract<23:16>(v8581)
  t602 = extract<15:8>(v8581)
  t603 = extract<63:56>(v7796)
  t604 = extract<55:48>(v7796)
  t605 = extract<47:40>(v7796)
  t606 = extract<39:32>(v7796)
  t607 = extract<31:24>(v7796)
  t608 = extract<23:16>(v7796)
  t609 = extract<15:8>(v7796)
  t610 = extract<63:56>(v8616)
  t611 = extract<55:48>(v8616)
  t612 = extract<47:40>(v8616)
  t613 = extract<39:32>(v8616)
  t614 = extract<31:24>(v8616)
  t615 = extract<23:16>(v8616)
  t616 = extract<15:8>(v8616)
  t617 = extract<63:56>(v8666)
  t618 = extract<55:48>(v8666)
  t619 = extract<47:40>(v8666)
  t620 = extract<39:32>(v8666)
  t621 = extract<31:24>(v8666)
  t622 = extract<23:16>(v8666)
  t623 = extract<15:8>(v8666)
  t624 = extract<63:56>(v8883)
  t625 = extract<55:48>(v8883)
  t626 = extract<47:40>(v8883)
  t627 = extract<39:32>(v8883)
  t628 = extract<31:24>(v8883)
  t629 = extract<23:16>(v8883)
  t630 = extract<15:8>(v8883)
  t631 = extract<63:56>(v8914)
  t632 = extract<55:48>(v8914)
  t633 = extract<47:40>(v8914)
  t634 = extract<39:32>(v8914)
  t635 = extract<31:24>(v8914)
  t636 = extract<23:16>(v8914)
  t637 = extract<15:8>(v8914)
  t638 = extract<63:56>(v9194)
  t639 = extract<55:48>(v9194)
  t640 = extract<47:40>(v9194)
  t641 = extract<39:32>(v9194)
  t642 = extract<31:24>(v9194)
  t643 = extract<23:16>(v9194)
  t644 = extract<15:8>(v9194)
  t645 = extract<63:56>(v9207)
  t646 = extract<55:48>(v9207)
  t647 = extract<47:40>(v9207)
  t648 = extract<39:32>(v9207)
  t649 = extract<31:24>(v9207)
  t650 = extract<23:16>(v9207)
  t651 = extract<15:8>(v9207)
  t652 = extract<63:56>(v9220)
  t653 = extract<55:48>(v9220)
  t654 = extract<47:40>(v9220)
  t655 = extract<39:32>(v9220)
  t656 = extract<31:24>(v9220)
  t657 = extract<23:16>(v9220)
  t658 = extract<15:8>(v9220)
  t659 = extract<63:56>(v9233)
  t660 = extract<55:48>(v9233)
  t661 = extract<47:40>(v9233)
  t662 = extract<39:32>(v9233)
  t663 = extract<31:24>(v9233)
  t664 = extract<23:16>(v9233)
  t665 = extract<15:8>(v9233)
  t666 = extract<63:56>(v9250)
  t667 = extract<55:48>(v9250)
  t668 = extract<47:40>(v9250)
  t669 = extract<39:32>(v9250)
  t670 = extract<31:24>(v9250)
  t671 = extract<23:16>(v9250)
  t672 = extract<15:8>(v9250)
  t673 = extract<63:56>(v9263)
  t674 = extract<55:48>(v9263)
  t675 = extract<47:40>(v9263)
  t676 = extract<39:32>(v9263)
  t677 = extract<31:24>(v9263)
  t678 = extract<23:16>(v9263)
  t679 = extract<15:8>(v9263)
  t680 = extract<63:56>(v9289)
  t681 = extract<55:48>(v9289)
  t682 = extract<47:40>(v9289)
  t683 = extract<39:32>(v9289)
  t684 = extract<31:24>(v9289)
  t685 = extract<23:16>(v9289)
  t686 = extract<15:8>(v9289)
  t687 = extract<63:56>(v9302)
  t688 = extract<55:48>(v9302)
  t689 = extract<47:40>(v9302)
  t690 = extract<39:32>(v9302)
  t691 = extract<31:24>(v9302)
  t692 = extract<23:16>(v9302)
  t693 = extract<15:8>(v9302)
  t694 = extract<63:56>(v9354)
  t695 = extract<55:48>(v9354)
  t696 = extract<47:40>(v9354)
  t697 = extract<39:32>(v9354)
  t698 = extract<31:24>(v9354)
  t699 = extract<23:16>(v9354)
  t700 = extract<15:8>(v9354)
  t701 = extract<31:0>(v9794)
  t702 = (v9796 - extract<31:0>(v9246))
  t703 = extract<31:0>(v9246)
  t704 = -(v9808)
  t705 = (v9813 & 0x7ffffff)
  t706 = (v9799 & 0x7ffffff)
  t707 = extract<63:56>(v8910)
  t708 = extract<55:48>(v8910)
  t709 = extract<47:40>(v8910)
  t710 = extract<39:32>(v8910)
  t711 = extract<31:24>(v8910)
  t712 = extract<23:16>(v8910)
  t713 = extract<15:8>(v8910)
  t714 = extract<63:56>(v9246)
  t715 = extract<55:48>(v9246)
  t716 = extract<47:40>(v9246)
  t717 = extract<39:32>(v9246)
  t718 = extract<31:24>(v9246)
  t719 = extract<23:16>(v9246)
  t720 = extract<15:8>(v9246)
  t721 = (v9824 - v9832)
  t722 = (extract<31:0>(v9855) + extract<31:0>(v9895))
  t723 = (v9913 - extract<31:0>(v9873))
  t724 = (v9924 - extract<31:0>(v9911))
  t725 = (v9933 & 0x7ffffff)
  t726 = (extract<31:0>(v9873) + extract<31:0>(v9911))
  t727 = -(v9982)
  t728 = (v9991 & 0x7ffffff)
  t729 = (v10000 - v9958)
  t730 = extract<63:56>(v10025)
  t731 = extract<55:48>(v10025)
  t732 = extract<47:40>(v10025)
  t733 = extract<39:32>(v10025)
  t734 = extract<31:24>(v10025)
  t735 = extract<23:16>(v10025)
  t736 = extract<15:8>(v10025)
  t737 = (v9913 & 0x7ffffff)
  t738 = (extract<31:0>(v10054) & extract<31:0>(v9895))
  t739 = (v10056 | extract<31:0>(v10023))
  t740 = (extract<31:0>(v10095) & extract<31:0>(v9911))
  t741 = (v10097 | extract<31:0>(v10093))
  t742 = (v10105 + extract<31:0>(v9975))
  t743 = (v10064 + extract<31:0>(v9966))
  t744 = (v10122 - v10113)
  t745 = (v10280 - v10287)
  t746 = ((v10302 == 1) ? 0x1 : 0x0)
  t747 = extract<63:56>(v10156)
  t748 = extract<55:48>(v10156)
  t749 = extract<47:40>(v10156)
  t750 = extract<39:32>(v10156)
  t751 = extract<31:24>(v10156)
  t752 = extract<23:16>(v10156)
  t753 = extract<15:8>(v10156)
  t754 = (v10385 - v10392)
  t755 = extract<31:0>(v10431)
  t756 = (v10503 - v10510)
  t757 = extract<31:0>(v10542)
  t758 = (((v10414 == 1) ? 0x1 : 0x0) & ((v10302 == 1) ? 0x1 : 0x0))
  t759 = zext<?>(v10551)
  t760 = (v10552 & extract<31:0>(v10542))
  t761 = extract<63:56>(v10556)
  t762 = extract<55:48>(v10556)
  t763 = extract<47:40>(v10556)
  t764 = extract<39:32>(v10556)
  t765 = extract<31:24>(v10555)
  t766 = extract<23:16>(v10555)
  t767 = extract<15:8>(v10555)
  t768 = extract<63:56>(v10723)
  t769 = extract<55:48>(v10723)
  t770 = extract<47:40>(v10723)
  t771 = extract<39:32>(v10723)
  t772 = extract<31:24>(v10723)
  t773 = extract<23:16>(v10723)
  t774 = extract<15:8>(v10723)
  t775 = extract<63:56>(v11260)
  t776 = extract<55:48>(v11260)
  t777 = extract<47:40>(v11260)
  t778 = extract<39:32>(v11260)
  t779 = extract<31:24>(v11260)
  t780 = extract<23:16>(v11260)
  t781 = extract<15:8>(v11260)
  t782 = extract<63:56>(v11505)
  t783 = extract<55:48>(v11505)
  t784 = extract<47:40>(v11505)
  t785 = extract<39:32>(v11505)
  t786 = extract<31:24>(v11505)
  t787 = extract<23:16>(v11505)
  t788 = extract<15:8>(v11505)
  t789 = (v11600 - v11607)
  t790 = (extract<31:0>(v11619) & extract<31:0>(v11547))
  t791 = extract<63:56>(v11622)
  t792 = extract<55:48>(v11622)
  t793 = extract<47:40>(v11622)
  t794 = extract<39:32>(v11622)
  t795 = extract<31:24>(v11621)
  t796 = extract<23:16>(v11621)
  t797 = extract<15:8>(v11621)
  t798 = extract<63:56>(v11741)
  t799 = extract<55:48>(v11741)
  t800 = extract<47:40>(v11741)
  t801 = extract<39:32>(v11741)
  t802 = extract<31:24>(v11741)
  t803 = extract<23:16>(v11741)
  t804 = extract<15:8>(v11741)
  t805 = (v10555 & 0x1)
  t806 = extract<63:56>(v11884)
  t807 = extract<55:48>(v11884)
  t808 = extract<47:40>(v11884)
  t809 = extract<39:32>(v11884)
  t810 = extract<31:24>(v11883)
  t811 = extract<23:16>(v11883)
  t812 = extract<15:8>(v11883)
  t813 = extract<63:56>(v11902)
  t814 = extract<55:48>(v11902)
  t815 = extract<47:40>(v11902)
  t816 = extract<39:32>(v11902)
  t817 = extract<31:24>(v11902)
  t818 = extract<23:16>(v11902)
  t819 = extract<15:8>(v11902)
  t820 = extract<63:56>(v11961)
  t821 = extract<55:48>(v11961)
  t822 = extract<47:40>(v11961)
  t823 = extract<39:32>(v11961)
  t824 = extract<31:24>(v11961)
  t825 = extract<23:16>(v11961)
  t826 = extract<15:8>(v11961)
  t827 = extract<31:0>(v12003)
  t828 = extract<63:56>(v12283)
  t829 = extract<55:48>(v12283)
  t830 = extract<47:40>(v12283)
  t831 = extract<39:32>(v12283)
  t832 = extract<31:24>(v12283)
  t833 = extract<23:16>(v12283)
  t834 = extract<15:8>(v12283)
  t835 = extract<63:56>(v12763)
  t836 = extract<55:48>(v12763)
  t837 = extract<47:40>(v12763)
  t838 = extract<39:32>(v12763)
  t839 = extract<31:24>(v12763)
  t840 = extract<23:16>(v12763)
  t841 = extract<15:8>(v12763)
  t842 = extract<63:56>(v12899)
  t843 = extract<55:48>(v12899)
  t844 = extract<47:40>(v12899)
  t845 = extract<39:32>(v12899)
  t846 = extract<31:24>(v12899)
  t847 = extract<23:16>(v12899)
  t848 = extract<15:8>(v12899)
  t849 = extract<63:56>(v13267)
  t850 = extract<55:48>(v13267)
  t851 = extract<47:40>(v13267)
  t852 = extract<39:32>(v13267)
  t853 = extract<31:24>(v13267)
  t854 = extract<23:16>(v13267)
  t855 = extract<15:8>(v13267)
  t856 = extract<63:56>(v13347)
  t857 = extract<55:48>(v13347)
  t858 = extract<47:40>(v13347)
  t859 = extract<39:32>(v13347)
  t860 = extract<31:24>(v13347)
  t861 = extract<23:16>(v13347)
  t862 = extract<15:8>(v13347)
  t863 = extract<63:56>(v13917)
  t864 = extract<55:48>(v13917)
  t865 = extract<47:40>(v13917)
  t866 = extract<39:32>(v13917)
  t867 = extract<31:24>(v13917)
  t868 = extract<23:16>(v13917)
  t869 = extract<15:8>(v13917)
  t870 = extract<63:56>(v13930)
  t871 = extract<55:48>(v13930)
  t872 = extract<47:40>(v13930)
  t873 = extract<39:32>(v13930)
  t874 = extract<31:24>(v13930)
  t875 = extract<23:16>(v13930)
  t876 = extract<15:8>(v13930)
  t877 = extract<63:56>(v13954)
  t878 = extract<55:48>(v13954)
  t879 = extract<47:40>(v13954)
  t880 = extract<39:32>(v13954)
  t881 = extract<31:24>(v13954)
  t882 = extract<23:16>(v13954)
  t883 = extract<15:8>(v13954)
  t884 = extract<63:56>(v13891)
  t885 = extract<55:48>(v13891)
  t886 = extract<47:40>(v13891)
  t887 = extract<39:32>(v13891)
  t888 = extract<31:24>(v13891)
  t889 = extract<23:16>(v13891)
  t890 = extract<15:8>(v13891)
  t891 = extract<63:56>(v14034)
  t892 = extract<55:48>(v14034)
  t893 = extract<47:40>(v14034)
  t894 = extract<39:32>(v14034)
  t895 = extract<31:24>(v14034)
  t896 = extract<23:16>(v14034)
  t897 = extract<15:8>(v14034)
  t898 = extract<63:56>(v14181)
  t899 = extract<55:48>(v14181)
  t900 = extract<47:40>(v14181)
  t901 = extract<39:32>(v14181)
  t902 = extract<31:24>(v14181)
  t903 = extract<23:16>(v14181)
  t904 = extract<15:8>(v14181)
  t905 = extract<63:56>(v14260)
  t906 = extract<55:48>(v14260)
  t907 = extract<47:40>(v14260)
  t908 = extract<39:32>(v14260)
  t909 = extract<31:24>(v14260)
  t910 = extract<23:16>(v14260)
  t911 = extract<15:8>(v14260)
  t912 = extract<63:56>(v14352)
  t913 = extract<55:48>(v14352)
  t914 = extract<47:40>(v14352)
  t915 = extract<39:32>(v14352)
  t916 = extract<31:24>(v14352)
  t917 = extract<23:16>(v14352)
  t918 = extract<15:8>(v14352)
  t919 = extract<63:56>(v14374)
  t920 = extract<55:48>(v14374)
  t921 = extract<47:40>(v14374)
  t922 = extract<39:32>(v14374)
  t923 = extract<31:24>(v14374)
  t924 = extract<23:16>(v14374)
  t925 = extract<15:8>(v14374)
  t926 = (0x1 & (((v10525 == 1) ? 0x1 : 0x0) & ((v10302 == 1) ? 0x1 : 0x0)))
  t927 = zext<?>(v14551)
  t928 = (extract<31:0>(v14555) & v14552)
  t929 = extract<63:56>(v14435)
  t930 = extract<55:48>(v14435)
  t931 = extract<47:40>(v14435)
  t932 = extract<39:32>(v14435)
  t933 = extract<31:24>(v14435)
  t934 = extract<23:16>(v14435)
  t935 = extract<15:8>(v14435)
  t936 = extract<63:56>(v14691)
  t937 = extract<55:48>(v14691)
  t938 = extract<47:40>(v14691)
  t939 = extract<39:32>(v14691)
  t940 = extract<31:24>(v14691)
  t941 = extract<23:16>(v14691)
  t942 = extract<15:8>(v14691)
  t943 = extract<63:56>(v14681)
  t944 = extract<55:48>(v14681)
  t945 = extract<47:40>(v14681)
  t946 = extract<39:32>(v14681)
  t947 = extract<31:24>(v14681)
  t948 = extract<23:16>(v14681)
  t949 = extract<15:8>(v14681)
  t950 = extract<63:56>(v14844)
  t951 = extract<55:48>(v14844)
  t952 = extract<47:40>(v14844)
  t953 = extract<39:32>(v14844)
  t954 = extract<31:24>(v14844)
  t955 = extract<23:16>(v14844)
  t956 = extract<15:8>(v14844)
  t957 = (((v10302 == 0) ? 0x1 : 0x0) | (((v10525 == 0) ? 0x1 : 0x0) | v10426))
  t958 = zext<?>(v14895)
  t959 = extract<63:56>(v15210)
  t960 = extract<55:48>(v15210)
  t961 = extract<47:40>(v15210)
  t962 = extract<39:32>(v15210)
  t963 = extract<31:24>(v15210)
  t964 = extract<23:16>(v15210)
  t965 = extract<15:8>(v15210)
  t966 = concat(v14711, v14712, v14713, v14714, v14715, v14716, v14717, v14718, v14722, v14723, v14724, v14725, v14726, v14727, v14728, v14729)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e25f44: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180429c45: mov rbp, rsp
    rbp = v2783;

    // 0x180429c4f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180429c5a: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x180429c6a: mov rcx, rdx
    rcx = v2818;

    // 0x180429c6d: mov r8, rdx
    r8 = v2818;

    // 0x180429c7e: mov rsi, rcx
    rsi = v2857;

    // 0x180429c88: mov rdi, r8
    rdi = v2831;

    // 0x180429cba: mov rax, r8
    rax = v2831;

    // 0x180429cc4: mov rcx, r8
    rcx = v2948;

    // 0x180429ccb: mov r9, r8
    r9 = v2948;

    // 0x180429ce9: mov rdi, rax
    rdi = v2939;

    // 0x180429cec: mov r13, rax
    r13 = v2939;

    // 0x180429cf6: mov rcx, rdi
    rcx = v3008;

    // 0x180429cfd: mov r8, rdi
    r8 = v3008;

    // 0x180429d04: shr r8, cl
    r8 = v3023;

    // 0x180429d0e: mov rax, r9
    rax = v2991;

    // 0x180429d2b: mov r8, r13
    r8 = v2999;

    // 0x180429d35: mov rcx, r8
    rcx = v3077;

    // 0x180429d3c: mov r9, r8
    r9 = v3077;

    // 0x180429d74: mov r8, r13
    r8 = v2999;

    // 0x180429d7e: mov rcx, r8
    rcx = v3171;

    // 0x180429d85: mov r9, r8
    r9 = v3171;

    // 0x180429dc5: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2744;

    // 0x180429df5: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180429e05: mov r8, r15
    r8 = v3314;

    // 0x180429e0b: add rdx, rcx
    rdx = v2977;

    // 0x180429e0e: sub r8, rcx
    r8 = v3318;

    // 0x180429e11: imul r8, rdi
    r8 = v3334;

    // 0x180429e23: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180429e2f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180429e3b: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180429e47: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180429e56: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180429e5e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180429e7c: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180429e8b: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180429eb5: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180429ec4: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180429f0c: mov rdx, r15
    rdx = v3314;

    // 0x180429f12: mov r9, rdx
    r9 = v3583;

    // 0x180429f2f: imul r10, r9
    r10 = v3603;

    // 0x180429f43: mov rbx, rax
    rbx = v3264;

    // 0x180429f71: mov r10, rdx
    r10 = v3583;

    // 0x180429f84: imul r11, r9
    r11 = v3697;

    // 0x180429fab: mov r10, rdx
    r10 = v3583;

    // 0x180429fbe: imul r11, r9
    r11 = v3750;

    // 0x180429fd2: mov rax, qword ptr [r10 + r8]
    rax = v3655;

    // 0x180429fea: mov r10, rdx
    r10 = v3583;

    // 0x180429ffd: imul r11, r9
    r11 = v3814;

    // 0x18042a011: mov rax, qword ptr [r10 + r8]
    rax = v3655;

    // 0x18042a029: mov r10, rdx
    r10 = v3583;

    // 0x18042a03c: imul r11, r9
    r11 = v3878;

    // 0x18042a050: mov rax, qword ptr [r10 + r8]
    rax = v3655;

    // 0x18042a065: mov r10, rdx
    r10 = v3583;

    // 0x18042a078: imul r11, r9
    r11 = v3942;

    // 0x18042a08c: mov rax, qword ptr [r10 + r8]
    rax = v3655;

    // 0x18042a0a4: mov r10, rdx
    r10 = v3583;

    // 0x18042a0b7: imul r11, r9
    r11 = v4006;

    // 0x18042a0de: imul r11, r9
    r11 = v4053;

    // 0x18042a10c: imul r11, rdi
    r11 = v4108;

    // 0x18042a110: mov rdx, r14
    rdx = v3363;

    // 0x18042a16a: imul rcx, rdi
    rcx = v4206;

    // 0x18042a189: mov rsi, r13
    rsi = v2999;

    // 0x18042a18c: mov r12, r13
    r12 = v2999;

    // 0x18042a196: mov rcx, r12
    rcx = v4294;

    // 0x18042a19d: mov r9, r12
    r9 = v4294;

    // 0x18042a1c5: mov r15, r13
    r15 = v2999;

    // 0x18042a1cf: mov rcx, r15
    rcx = v4355;

    // 0x18042a1d6: mov rax, r15
    rax = v4355;

    // 0x18042a1e3: mov rdx, rax
    rdx = v4384;

    // 0x18042a1f7: mov rcx, r13
    rcx = v4402;

    // 0x18042a1fe: mov r15, r13
    r15 = v4402;

    // 0x18042a220: mov r12, rsi
    r12 = v4283;

    // 0x18042a22a: mov rcx, r12
    rcx = v4464;

    // 0x18042a231: mov r13, r12
    r13 = v4464;

    // 0x18042a238: shr r13, cl
    r13 = v4479;

    // 0x18042a25f: mov rax, qword ptr [rbp - 0x20]
    rax = v3568;

    // 0x18042a263: mov r14, qword ptr [rbp - 0x10]
    r14 = v4168;

    // 0x18042a267: imul r14, rax
    r14 = v4531;

    // 0x18042a26f: imul rdi, rax
    rdi = v4325;

    // 0x18042a2a9: mov rax, rsi
    rax = v4283;

    // 0x18042a2ba: mov rcx, rax
    rcx = v4640;

    // 0x18042a2c1: mov r13, rax
    r13 = v4640;

    // 0x18042a2f4: mov rdx, rax
    rdx = v4711;

    // 0x18042a30f: mov rcx, rsi
    rcx = v4740;

    // 0x18042a316: mov r15, rsi
    r15 = v4740;

    // 0x18042a343: sub r9, r14
    r9 = v4789;

    // 0x18042a358: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3972;

    // 0x18042a35f: mov r12, rdx
    r12 = v4826;

    // 0x18042a369: mov rcx, r12
    rcx = v4837;

    // 0x18042a370: mov rax, r12
    rax = v4837;

    // 0x18042a37a: add r9, r14
    r9 = v4808;

    // 0x18042a38e: mov r12, rdx
    r12 = v4826;

    // 0x18042a391: mov r13, rdx
    r13 = v4826;

    // 0x18042a39b: mov rcx, r12
    rcx = v4898;

    // 0x18042a3a2: mov r15, r12
    r15 = v4898;

    // 0x18042a3bd: mov rsi, rbx
    rsi = v3644;

    // 0x18042a3c0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3299;

    // 0x18042a3d4: sub rdx, r9
    rdx = v4975;

    // 0x18042a3d7: imul rdx, rcx
    rdx = v4977;

    // 0x18042a3db: mov r14, rdx
    r14 = v4985;

    // 0x18042a3fc: mov rdi, r13
    rdi = v4889;

    // 0x18042a3ff: mov rax, r13
    rax = v4889;

    // 0x18042a409: mov rcx, rax
    rcx = v5024;

    // 0x18042a410: mov r13, rax
    r13 = v5024;

    // 0x18042a445: mov r12, rdi
    r12 = v5013;

    // 0x18042a44f: mov rcx, r12
    rcx = v5104;

    // 0x18042a456: mov r13, r12
    r13 = v5104;

    // 0x18042a467: mov rdx, rbx
    rdx = v4955;

    // 0x18042a488: mov rax, qword ptr [rax + r8]
    rax = v3655;

    // 0x18042a49d: mov rax, qword ptr [rax + r10]
    rax = v3655;

    // 0x18042a4a8: mov rax, qword ptr [rbp - 0x10]
    rax = v4533;

    // 0x18042a4b3: mov r8, rcx
    r8 = v5211;

    // 0x18042a4ce: mov rcx, rdi
    rcx = v5230;

    // 0x18042a4d5: mov r10, rdi
    r10 = v5230;

    // 0x18042a4e2: mov rbx, r8
    rbx = v5259;

    // 0x18042a4fa: mov rax, r10
    rax = v5290;

    // 0x18042a4fd: sub rax, r9
    rax = v5308;

    // 0x18042a50d: mov r10, r13
    r10 = v5209;

    // 0x18042a510: xor r10, rdx
    r10 = v5326;

    // 0x18042a517: mov rcx, r10
    rcx = v5337;

    // 0x18042a51e: mov r8, r10
    r8 = v5337;

    // 0x18042a546: mov rdx, r13
    rdx = v5209;

    // 0x18042a549: xor rdx, rax
    rdx = v5387;

    // 0x18042a550: mov rcx, rdx
    rcx = v5398;

    // 0x18042a557: mov r11, rdx
    r11 = v5398;

    // 0x18042a582: mov r8, r13
    r8 = v5209;

    // 0x18042a585: xor r8, rdx
    r8 = v5454;

    // 0x18042a58c: mov rcx, r8
    rcx = v5465;

    // 0x18042a593: mov r10, r8
    r10 = v5465;

    // 0x18042a5b8: mov r15, rsi
    r15 = v4953;

    // 0x18042a5c5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3568;

    // 0x18042a5cc: lea r8, [r14 + rdi]
    r8 = v4989;

    // 0x18042a5d4: mov r10, r14
    r10 = v4989;

    // 0x18042a5db: add r8, r9
    r8 = v5549;

    // 0x18042a5f6: imul r14, rdx
    r14 = v5596;

    // 0x18042a60a: mov rbx, r13
    rbx = v5209;

    // 0x18042a60d: xor rbx, rdx
    rbx = v5630;

    // 0x18042a614: mov rcx, rbx
    rcx = v5641;

    // 0x18042a61b: mov r12, rbx
    r12 = v5641;

    // 0x18042a641: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4243;

    // 0x18042a645: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4548;

    // 0x18042a650: mov r8, rdx
    r8 = v5718;

    // 0x18042a65d: mov rsi, r13
    rsi = v5209;

    // 0x18042a660: xor rsi, rdx
    rsi = v5722;

    // 0x18042a667: mov rcx, rsi
    rcx = v5733;

    // 0x18042a66e: mov rbx, rsi
    rbx = v5733;

    // 0x18042a68c: sub rbx, r9
    rbx = v5793;

    // 0x18042a692: sub rbx, rdi
    rbx = v5808;

    // 0x18042a6b9: mov r9, r13
    r9 = v5209;

    // 0x18042a6d8: mov rdi, r9
    rdi = v5865;

    // 0x18042a6ea: mov r15, r12
    r15 = v5716;

    // 0x18042a72a: or r13, rdi
    r13 = v6037;

    // 0x18042a736: mov rdi, r9
    rdi = v5865;

    // 0x18042a73d: mov r9, r15
    r9 = v5946;

    // 0x18042a78f: or r13, rax
    r13 = v6181;

    // 0x18042a79f: mov rsi, r13
    rsi = v6220;

    // 0x18042a7bd: mov rcx, r13
    rcx = v6220;

    // 0x18042a7f9: mov rax, qword ptr [rbp - 0x58]
    rax = v5575;

    // 0x18042a800: add rax, r10
    rax = v6385;

    // 0x18042a803: mov rdx, rax
    rdx = v6393;

    // 0x18042a813: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4866;

    // 0x18042a817: add rdx, qword ptr [rbp - 0xd8]
    rdx = v2805;

    // 0x18042a825: add rdx, r10
    rdx = v6431;

    // 0x18042a828: mov rsi, rdx
    rsi = v6439;

    // 0x18042a83e: imul rax, rcx
    rax = v6405;

    // 0x18042a842: mov r9, rcx
    r9 = v6461;

    // 0x18042a84c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3301;

    // 0x18042a850: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3908;

    // 0x18042a854: sub rdx, rcx
    rdx = t1;

    // 0x18042a857: mov rax, qword ptr [rbp - 0x18]
    rax = v4957;

    // 0x18042a85b: or rax, qword ptr [rbp - 0x40]
    rax = v6505;

    // 0x18042a863: imul rdx, rax
    rdx = v6497;

    // 0x18042a867: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5716;

    // 0x18042a86e: mov rsi, r8
    rsi = v6529;

    // 0x18042a871: sub rsi, rcx
    rsi = t2;

    // 0x18042a874: lea rax, [rdx + rcx]
    rax = t3;

    // 0x18042a878: sub rsi, rdx
    rsi = t4;

    // 0x18042a87b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5764;

    // 0x18042a87f: mov rdx, rdi
    rdx = v6551;

    // 0x18042a882: or rdx, qword ptr [rbp - 0x10]
    rdx = v5604;

    // 0x18042a88a: mov rcx, r9
    rcx = v6472;

    // 0x18042a898: imul rsi, rcx
    rsi = v6543;

    // 0x18042a89c: add rsi, rax
    rsi = t5;

    // 0x18042a8ce: mov rsi, rax
    rsi = v6657;

    // 0x18042a8d1: mov rdx, r13
    rdx = v6220;

    // 0x18042a8df: xor r15, qword ptr [rbp - 0x48]
    r15 = t6;

    // 0x18042a8e3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3376;

    // 0x18042a8ea: sub rcx, r15
    rcx = t7;

    // 0x18042a8fb: or r10, rdi
    r10 = v6551;

    // 0x18042a8fe: mov rdi, r9
    rdi = v6472;

    // 0x18042a901: or rdi, r10
    rdi = v6733;

    // 0x18042a908: imul rcx, rdi
    rcx = v6700;

    // 0x18042a90c: add rcx, r15
    rcx = t8;

    // 0x18042a985: mov r8, r13
    r8 = v6220;

    // 0x18042a9cb: mov rax, r8
    rax = v7091;

    // 0x18042aa43: mov rax, qword ptr [rbp - 0x80]
    rax = v3389;

    // 0x18042aa47: imul rsi, rax
    rsi = t9;

    // 0x18042aa4b: sub rax, rcx
    rax = t10;

    // 0x18042aa52: sub rsi, rcx
    rsi = t11;

    // 0x18042aa55: add rcx, rax
    rcx = v7249;

    // 0x18042aa58: sub rsi, rax
    rsi = v7276;

    // 0x18042aa5b: mov r14, qword ptr [rbp - 0x28]
    r14 = v6472;

    // 0x18042aa5f: imul rsi, r14
    rsi = v7292;

    // 0x18042aa63: add rsi, rcx
    rsi = t12;

    // 0x18042aa6a: mov rax, qword ptr [rbp - 0x140]
    rax = v3402;

    // 0x18042aa71: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5865;

    // 0x18042aa78: sub rcx, rax
    rcx = t13;

    // 0x18042aa7b: mov r10, qword ptr [rbp - 0x18]
    r10 = v6507;

    // 0x18042aa7f: imul rcx, r10
    rcx = v7329;

    // 0x18042aa83: add rcx, rax
    rcx = t14;

    // 0x18042aa86: mov rax, r13
    rax = v6220;

    // 0x18042aa89: sub rax, rcx
    rax = t15;

    // 0x18042aa8c: imul rax, qword ptr [rbp - 0x50]
    rax = v7353;

    // 0x18042aa9f: sub r12, rcx
    r12 = t15;

    // 0x18042aaa2: add rcx, rax
    rcx = t16;

    // 0x18042aaa5: sub r12, rax
    r12 = t17;

    // 0x18042aaa8: imul r12, r14
    r12 = v7387;

    // 0x18042aaac: add r12, rcx
    r12 = t18;

    // 0x18042aaaf: mov cl, byte ptr [rbp - 2]
    rcx = t19;

    // 0x18042aab2: or cl, byte ptr [rbp - 3]
    rcx = t19;

    // 0x18042aab5: mov al, byte ptr [rbp - 4]
    rax = t20;

    // 0x18042aabd: or cl, dl
    rcx = t19;

    // 0x18042aabf: mov edx, ecx
    rdx = t21;

    // 0x18042aac1: mov cl, byte ptr [rbp - 0x38]
    rcx = t22;

    // 0x18042aac4: or cl, al
    rcx = t22;

    // 0x18042aac6: and cl, dl
    rcx = t23;

    // 0x18042aacb: mov rsi, rax
    rsi = v7453;

    // 0x18042aace: or rsi, qword ptr [rbp - 0x58]
    rsi = v6586;

    // 0x18042aad6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3417;

    // 0x18042aadd: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3780;

    // 0x18042aae4: sub rcx, rdx
    rcx = t24;

    // 0x18042aae7: imul rcx, rsi
    rcx = v7479;

    // 0x18042aaeb: add rcx, rdx
    rcx = t25;

    // 0x18042aafe: mov r8, qword ptr [rbp - 0x158]
    r8 = v3430;

    // 0x18042ab05: mov r13, qword ptr [rbp - 0x100]
    r13 = v5179;

    // 0x18042ab0f: imul r13, r10
    r13 = v7518;

    // 0x18042ab25: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6268;

    // 0x18042ab37: mov rbx, rdi
    rbx = v7560;

    // 0x18042ab3a: mov rdi, rdx
    rdi = v7577;

    // 0x18042ab6c: and rsi, rdx
    rsi = v7596;

    // 0x18042ab7c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5604;

    // 0x18042ab80: imul rsi, rbx
    rsi = v7671;

    // 0x18042ab8d: mov rcx, r14
    rcx = v7300;

    // 0x18042ab90: mov r13, qword ptr [rbp - 0x30]
    r13 = v5764;

    // 0x18042ab94: or rcx, r13
    rcx = v7709;

    // 0x18042ab97: imul rsi, rcx
    rsi = v7701;

    // 0x18042ab9e: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3443;

    // 0x18042aba5: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3972;

    // 0x18042abac: sub rdi, rdx
    rdi = t26;

    // 0x18042abaf: imul rdi, r10
    rdi = v7736;

    // 0x18042abb3: sub r15, rdx
    r15 = t27;

    // 0x18042abb6: sub r15, rdi
    r15 = t28;

    // 0x18042abb9: imul r15, rbx
    r15 = v7756;

    // 0x18042abbd: add r15, rdi
    r15 = t29;

    // 0x18042abc0: add rdx, r15
    rdx = t30;

    // 0x18042abc3: neg r15
    r15 = t31;

    // 0x18042abc6: imul r15, rcx
    r15 = v7784;

    // 0x18042abca: add r15, rdx
    r15 = t32;

    // 0x18042abcd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3456;

    // 0x18042abd1: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5194;

    // 0x18042abd8: sub rcx, rdx
    rcx = t33;

    // 0x18042abdb: mov r10, qword ptr [rbp - 0x38]
    r10 = v7457;

    // 0x18042abdf: imul rcx, r10
    rcx = v7808;

    // 0x18042abe3: add rcx, rdx
    rcx = t34;

    // 0x18042abf4: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3482;

    // 0x18042ac03: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3469;

    // 0x18042ac0d: mov r8, qword ptr [rbp - 0x20]
    r8 = v3568;

    // 0x18042ac18: or rax, r8
    rax = v7869;

    // 0x18042ac1b: or rax, r13
    rax = v7876;

    // 0x18042ac1e: or rax, r14
    rax = v7883;

    // 0x18042ac21: imul rdx, rax
    rdx = v7859;

    // 0x18042ac25: mov r8, rdx
    r8 = v7897;

    // 0x18042ac28: mul rbx
    rax = v7847;

    // 0x18042ac2b: add rdx, r8
    rdx = v7901;

    // 0x18042ac3c: mov rax, qword ptr [rbp - 0x68]
    rax = v6794;

    // 0x18042ac40: or rax, r9
    rax = v7943;

    // 0x18042ac54: or rcx, r11
    rcx = v7968;

    // 0x18042ac57: mov rax, qword ptr [rbp - 0xa0]
    rax = v3495;

    // 0x18042ac5e: sub rax, rcx
    rax = v7982;

    // 0x18042ac66: add rax, rcx
    rax = v7975;

    // 0x18042ac70: mov rax, qword ptr [rbp - 0xa8]
    rax = v3508;

    // 0x18042ac77: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3844;

    // 0x18042ac7e: sub rax, rdi
    rax = t35;

    // 0x18042ac81: imul rax, r10
    rax = v8019;

    // 0x18042ac85: add rax, rdi
    rax = t36;

    // 0x18042ac99: mov r13, qword ptr [rbp - 0x118]
    r13 = v4283;

    // 0x18042aca0: mov r11, r13
    r11 = v8052;

    // 0x18042acaa: mov rcx, r11
    rcx = v8063;

    // 0x18042acb1: mov r10, r11
    r10 = v8063;

    // 0x18042acbb: mov rdi, r13
    rdi = v8052;

    // 0x18042accf: mov rcx, r13
    rcx = v8103;

    // 0x18042acd6: mov rbx, r13
    rbx = v8103;

    // 0x18042ad08: mov rax, qword ptr [rbp - 0x88]
    rax = v4953;

    // 0x18042ad22: mov r11, qword ptr [rbp - 0x120]
    r11 = v4711;

    // 0x18042ad2d: add rdi, r8
    rdi = v8174;

    // 0x18042ad40: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3232;

    // 0x18042ad4b: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5716;

    // 0x18042ad55: sub rbx, r8
    rbx = v8239;

    // 0x18042ad5b: mov r14, qword ptr [rbp - 0x18]
    r14 = v6507;

    // 0x18042ad5f: imul rbx, r14
    rbx = v8255;

    // 0x18042ad63: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2805;

    // 0x18042ad6a: mov rcx, r10
    rcx = v8269;

    // 0x18042ad70: sub rcx, r8
    rcx = v8273;

    // 0x18042ad83: add r8, rdi
    r8 = v8205;

    // 0x18042ad96: imul r9, qword ptr [rbp - 0x28]
    r9 = v8299;

    // 0x18042ad9b: add rcx, r9
    rcx = v8333;

    // 0x18042ad9e: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3363;

    // 0x18042ada5: mov r8, qword ptr [rbp - 0x138]
    r8 = v4563;

    // 0x18042adcd: mov r11, qword ptr [rbp - 0x128]
    r11 = v4789;

    // 0x18042add4: sub r11, rdi
    r11 = v8380;

    // 0x18042addf: add r10, r11
    r10 = v8269;

    // 0x18042ade5: sub r9, rdi
    r9 = v8404;

    // 0x18042adf8: add rdi, r8
    rdi = v8394;

    // 0x18042adfb: add rdi, r11
    rdi = v8438;

    // 0x18042adfe: imul r10, r14
    r10 = v8430;

    // 0x18042ae02: mov rbx, r14
    rbx = v8263;

    // 0x18042ae2b: add r8, r9
    r8 = v8484;

    // 0x18042ae31: mov r9, qword ptr [rbp - 0x148]
    r9 = v4689;

    // 0x18042ae3f: mov r9, qword ptr [rbp - 0x170]
    r9 = v2673;

    // 0x18042ae46: mov r11, qword ptr [rbp - 0x60]
    r11 = v6474;

    // 0x18042ae4d: mov r14, qword ptr [rbp - 0x70]
    r14 = v6608;

    // 0x18042ae55: mov r14, qword ptr [rbp - 0x90]
    r14 = v6757;

    // 0x18042ae60: mov r14, qword ptr [rbp - 0x80]
    r14 = v7306;

    // 0x18042ae72: mov r14, qword ptr [rbp - 0x98]
    r14 = v7491;

    // 0x18042ae8e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7822;

    // 0x18042ae99: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7916;

    // 0x18042aeab: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7996;

    // 0x18042aeb9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8031;

    // 0x18042aee4: mov r12, r9
    r12 = v8516;

    // 0x18042aeeb: or r10, r13
    r10 = v8716;

    // 0x18042aef8: imul rax, r10
    rax = v8725;

    // 0x18042af06: imul rdx, r10
    rdx = v8731;

    // 0x18042af17: imul rcx, rbx
    rcx = v8739;

    // 0x18042af2b: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8761;

    // 0x18042af45: sub rdx, rdi
    rdx = v8773;

    // 0x18042af55: imul r8, qword ptr [rbp - 0x28]
    r8 = v8805;

    // 0x18042af67: add rax, rdi
    rax = v8833;

    // 0x18042af84: pop rbp
    rbp = v2057;

    // 0x180c26fea: mov rbp, rsp
    rbp = v8888;

    // 0x180c26ff4: mov r15, qword ptr [r12 + 8]
    r15 = v8531;

    // 0x180c27003: imul rax, r15
    rax = t37;

    // 0x180c27007: mov r9, rax
    r9 = v8914;

    // 0x180c27018: mov rdx, r15
    rdx = v8910;

    // 0x180c2701b: imul rdx, rax
    rdx = t38;

    // 0x180c27026: lea rcx, [rdx + rax]
    rcx = t39;

    // 0x180c2702a: mov r10, qword ptr [r12 + 0x198]
    r10 = v8337;

    // 0x180c27045: mov r11, rsi
    r11 = v8962;

    // 0x180c27062: mov rax, rsi
    rax = v8994;

    // 0x180c27065: mov r13, rsi
    r13 = v8994;

    // 0x180c2706f: imul rax, rcx
    rax = v8941;

    // 0x180c270a5: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180c270b4: add rsi, rdx
    rsi = t40;

    // 0x180c270b7: sub rsi, rax
    rsi = t41;

    // 0x180c270c4: add rdi, rsi
    rdi = t42;

    // 0x180c270c7: imul rdi, r8
    rdi = v9096;

    // 0x180c270cb: mov rbx, r8
    rbx = v9046;

    // 0x180c270d5: lea rdx, [rax + r9]
    rdx = t43;

    // 0x180c270d9: add rdx, rdi
    rdx = t44;

    // 0x180c270f4: sub rcx, rax
    rcx = t45;

    // 0x180c270f7: sub rcx, rdi
    rcx = t46;

    // 0x180c270fe: mov rax, qword ptr [r12]
    rax = v8518;

    // 0x180c27109: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c27115: mov rax, qword ptr [r12 + 0x78]
    rax = v8544;

    // 0x180c2711e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180c2712d: mov rax, qword ptr [r12 + 0xa0]
    rax = v8557;

    // 0x180c2713c: mov r14, qword ptr [r12 + 0xb8]
    r14 = v7399;

    // 0x180c27144: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180c2714c: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180c2715b: mov rax, qword ptr [r12 + 0xf0]
    rax = v8581;

    // 0x180c2716a: mov rax, qword ptr [r12 + 0xf8]
    rax = v7724;

    // 0x180c27179: mov rax, qword ptr [r12 + 0x120]
    rax = v7796;

    // 0x180c27188: mov rax, qword ptr [r12 + 0x138]
    rax = v8616;

    // 0x180c27197: mov rax, qword ptr [r12 + 0x158]
    rax = v7935;

    // 0x180c271a6: mov rax, qword ptr [r12 + 0x150]
    rax = v8629;

    // 0x180c271b5: mov rax, qword ptr [r12 + 0x170]
    rax = v8653;

    // 0x180c271c4: mov rax, qword ptr [r12 + 0x178]
    rax = v8666;

    // 0x180c27206: mov rdx, rsi
    rdx = v9393;

    // 0x180c27209: mov r8, rsi
    r8 = v9393;

    // 0x180c27224: or rax, rdx
    rax = v9408;

    // 0x180c2722a: mov rdx, r8
    rdx = v9417;

    // 0x180c2724b: or rax, rcx
    rax = v9521;

    // 0x180c27255: mov rcx, rsi
    rcx = v9535;

    // 0x180c2725b: imul rcx, r13
    rcx = v9539;

    // 0x180c27273: mov rcx, r10
    rcx = v8943;

    // 0x180c272b1: mov rdx, rcx
    rdx = v9566;

    // 0x180c272b8: mov rax, rsi
    rax = v9625;

    // 0x180c272cf: or r11, rbx
    r11 = v9108;

    // 0x180c272d2: imul rcx, r11
    rcx = v9678;

    // 0x180c27306: mov r8, r12
    r8 = v9765;

    // 0x180c27309: imul r8, r11
    r8 = v9767;

    // 0x180c2731b: mov rdi, r15
    rdi = v8910;

    // 0x180c2731e: mov r11d, edi
    r11 = t47;

    // 0x180c27321: sub r11d, r14d
    r11 = t48;

    // 0x180c27324: mov ecx, r14d
    rcx = t49;

    // 0x180c27327: mov rax, r14
    rax = v9246;

    // 0x180c2732a: neg ecx
    rcx = t50;

    // 0x180c27331: and ecx, edx
    rcx = t51;

    // 0x180c27333: and r11d, edx
    r11 = t52;

    // 0x180c2733b: mov r13, r15
    r13 = v8910;

    // 0x180c27342: shr r13, 0x1b
    r13 = t53;

    // 0x180c2734d: shr r14, 0x1b
    r14 = t54;

    // 0x180c27356: seta sil
    rsi = t55;

    // 0x180c2735f: setne r15b
    r15 = t56;

    // 0x180c27363: add r13d, esi
    r13 = t57;

    // 0x180c27366: mov ecx, r13d
    rcx = t57;

    // 0x180c27369: sub ecx, r14d
    rcx = t58;

    // 0x180c2736c: sub ecx, r15d
    rcx = t59;

    // 0x180c2736f: mov edx, ecx
    rdx = t59;

    // 0x180c27371: shl rcx, 0x1b
    rcx = t60;

    // 0x180c27375: or r11, rcx
    r11 = t61;

    // 0x180c27378: and edx, ebx
    rdx = t62;

    // 0x180c2737a: shr rdi, 0x36
    rdi = t63;

    // 0x180c2737e: mov rcx, rax
    rcx = v9811;

    // 0x180c27381: shr rcx, 0x36
    rcx = t64;

    // 0x180c27385: add r14d, r15d
    r14 = t65;

    // 0x180c27388: neg r14d
    r14 = t66;

    // 0x180c2738b: and r14d, ebx
    r14 = t67;

    // 0x180c27393: seta al
    rax = t68;

    // 0x180c27396: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9302;

    // 0x180c2739d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9606;

    // 0x180c273af: sete r8b
    r8 = t69;

    // 0x180c273b3: and r8d, esi
    r8 = t70;

    // 0x180c273b6: or r8d, eax
    r8 = t71;

    // 0x180c273c0: setne al
    rax = t72;

    // 0x180c273c3: sete dl
    rdx = t73;

    // 0x180c273c6: and edx, r15d
    rdx = t74;

    // 0x180c273c9: or edx, eax
    rdx = t75;

    // 0x180c273cb: add edx, ecx
    rdx = t76;

    // 0x180c273cd: add r8d, edi
    r8 = t77;

    // 0x180c273d0: sub r8d, edx
    r8 = t78;

    // 0x180c273d3: shl r8, 0x36
    r8 = t79;

    // 0x180c273e1: and r11, rax
    r11 = t80;

    // 0x180c273e4: or r11, r8
    r11 = t81;

    // 0x180c273f1: mov rsi, r11
    rsi = v10156;

    // 0x180c273f4: xor rsi, rdx
    rsi = t82;

    // 0x180c273f7: imul rsi, rdx
    rsi = t83;

    // 0x180c273fb: mov rcx, rsi
    rcx = v10174;

    // 0x180c273fe: shr rcx, 0x3c
    rcx = t84;

    // 0x180c27402: mov rax, rsi
    rax = v10174;

    // 0x180c27405: shr rax, 0x20
    rax = t85;

    // 0x180c27409: shr rax, cl
    rax = t86;

    // 0x180c27416: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9746;

    // 0x180c2741e: xor rax, rsi
    rax = t87;

    // 0x180c27421: imul rax, rdx
    rax = t88;

    // 0x180c2742f: mov rsi, r11
    rsi = v10156;

    // 0x180c27432: xor rsi, rdx
    rsi = t89;

    // 0x180c27435: imul rsi, rdx
    rsi = t90;

    // 0x180c27439: mov rcx, rsi
    rcx = v10240;

    // 0x180c2743c: shr rcx, 0x3c
    rcx = t91;

    // 0x180c27440: mov r9, rsi
    r9 = v10240;

    // 0x180c27443: shr r9, 0x20
    r9 = t92;

    // 0x180c27447: shr r9, cl
    r9 = t93;

    // 0x180c2744a: xor r9, rsi
    r9 = t94;

    // 0x180c2744d: imul r9, rdx
    r9 = t95;

    // 0x180c27451: xor rax, r9
    rax = t96;

    // 0x180c27463: setne dl
    rdx = t97;

    // 0x180c2746d: sete bl
    rbx = t98;

    // 0x180c2747d: mov rdx, r11
    rdx = v10156;

    // 0x180c27484: xor rdx, rax
    rdx = t99;

    // 0x180c27487: imul rdx, rax
    rdx = t100;

    // 0x180c2748b: mov rcx, rdx
    rcx = v10345;

    // 0x180c2748e: shr rcx, 0x3c
    rcx = t101;

    // 0x180c27492: mov rsi, rdx
    rsi = v10345;

    // 0x180c27495: shr rsi, 0x20
    rsi = t102;

    // 0x180c27499: shr rsi, cl
    rsi = t103;

    // 0x180c2749c: xor rsi, rdx
    rsi = t104;

    // 0x180c2749f: imul rsi, rax
    rsi = t105;

    // 0x180c274a3: xor rsi, r9
    rsi = t106;

    // 0x180c274b7: setne cl
    rcx = t107;

    // 0x180c274c1: sete dl
    rdx = t108;

    // 0x180c274c4: mov rdi, rdx
    rdi = v10429;

    // 0x180c274d8: xor r11, rax
    r11 = t109;

    // 0x180c274db: imul r11, rax
    r11 = t110;

    // 0x180c274df: mov rcx, r11
    rcx = v10453;

    // 0x180c274e2: shr rcx, 0x3c
    rcx = t111;

    // 0x180c274e6: mov rsi, r11
    rsi = v10453;

    // 0x180c274e9: shr rsi, 0x20
    rsi = t112;

    // 0x180c274ed: shr rsi, cl
    rsi = t113;

    // 0x180c274f0: xor rsi, r11
    rsi = t114;

    // 0x180c274f3: imul rsi, rax
    rsi = t115;

    // 0x180c274f7: mov eax, edi
    rax = t116;

    // 0x180c274f9: and al, bl
    rax = t117;

    // 0x180c274fb: xor rsi, r9
    rsi = t118;

    // 0x180c2750d: setne dl
    rdx = t119;

    // 0x180c2751c: sete cl
    rcx = t120;

    // 0x180c27525: movzx edx, al
    rdx = t121;

    // 0x180c27528: and edx, ecx
    rdx = t122;

    // 0x180c2752a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9775;

    // 0x180c27532: imul rax, rdx
    rax = t123;

    // 0x180c27536: mov r11, rdx
    r11 = v10556;

    // 0x180c2753d: mov r13, qword ptr [rbp - 0x78]
    r13 = v9248;

    // 0x180c27544: add r10, qword ptr [rbp - 0x58]
    r10 = v10586;

    // 0x180c27548: sub r10, rax
    r10 = t124;

    // 0x180c2754b: sub r12, rax
    r12 = t125;

    // 0x180c2754e: add rax, qword ptr [rbp - 0x18]
    rax = t126;

    // 0x180c27552: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9686;

    // 0x180c27556: imul r10, rbx
    r10 = v10602;

    // 0x180c2755a: sub r12, r10
    r12 = t127;

    // 0x180c2755d: add rax, r10
    rax = t128;

    // 0x180c27573: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9566;

    // 0x180c2758a: imul rcx, r11
    rcx = t129;

    // 0x180c27592: sub rax, rcx
    rax = t130;

    // 0x180c27598: add r8, rcx
    r8 = t131;

    // 0x180c2759b: imul rax, rbx
    rax = v10695;

    // 0x180c2759f: add r8, rax
    r8 = t132;

    // 0x180c275ab: mov rcx, rdi
    rcx = v10652;

    // 0x180c275cd: mov rax, rcx
    rax = v10744;

    // 0x180c275d4: mov r8, rax
    r8 = v10807;

    // 0x180c275de: mov rax, rcx
    rax = v10744;

    // 0x180c275e1: mov r15, rcx
    r15 = v10744;

    // 0x180c27636: mov r10, r15
    r10 = v10829;

    // 0x180c27644: mov rbx, r15
    rbx = v10829;

    // 0x180c276ca: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9775;

    // 0x180c276d5: mov r12, qword ptr [rbp - 0x20]
    r12 = v10556;

    // 0x180c276d9: imul rcx, r12
    rcx = t133;

    // 0x180c276dd: sub rax, rcx
    rax = t134;

    // 0x180c276e0: imul rax, qword ptr [rbp - 0x30]
    rax = v11214;

    // 0x180c276e8: add r15, rcx
    r15 = t135;

    // 0x180c276eb: add r15, rax
    r15 = t136;

    // 0x180c276f8: imul rax, qword ptr [rbp - 0x90]
    rax = t137;

    // 0x180c2770a: mov r8, rax
    r8 = v11252;

    // 0x180c2770d: mov r14, rax
    r14 = v11252;

    // 0x180c27710: xor r8, rsi
    r8 = t138;

    // 0x180c27713: imul r8, rsi
    r8 = t139;

    // 0x180c27717: mov rcx, r8
    rcx = v11269;

    // 0x180c2771a: shr rcx, 0x3c
    rcx = t140;

    // 0x180c2771e: mov rax, r8
    rax = v11269;

    // 0x180c27721: shr rax, 0x20
    rax = t141;

    // 0x180c27725: shr rax, cl
    rax = t142;

    // 0x180c27732: mov rbx, r14
    rbx = v11260;

    // 0x180c27735: xor rbx, r10
    rbx = t143;

    // 0x180c27738: imul rbx, r10
    rbx = t144;

    // 0x180c2773c: mov rcx, rbx
    rcx = v11309;

    // 0x180c2773f: shr rcx, 0x3c
    rcx = t145;

    // 0x180c27743: mov r11, rbx
    r11 = v11309;

    // 0x180c27746: shr r11, 0x20
    r11 = t146;

    // 0x180c2774a: shr r11, cl
    r11 = t147;

    // 0x180c2774d: xor rax, r8
    rax = t148;

    // 0x180c27750: imul rax, rsi
    rax = t149;

    // 0x180c27754: xor r11, rbx
    r11 = t150;

    // 0x180c27757: imul r11, r10
    r11 = t151;

    // 0x180c27765: mov r10, r14
    r10 = v11260;

    // 0x180c27768: xor r10, r8
    r10 = t152;

    // 0x180c2776b: imul r10, r8
    r10 = t153;

    // 0x180c2776f: mov rcx, r10
    rcx = v11371;

    // 0x180c27772: shr rcx, 0x3c
    rcx = t154;

    // 0x180c27776: mov rsi, r10
    rsi = v11371;

    // 0x180c27779: shr rsi, 0x20
    rsi = t155;

    // 0x180c2777d: shr rsi, cl
    rsi = t156;

    // 0x180c27780: xor rsi, r10
    rsi = t157;

    // 0x180c27783: imul rsi, r8
    rsi = t158;

    // 0x180c27787: xor rsi, rax
    rsi = t159;

    // 0x180c27794: mov r10, r14
    r10 = v11260;

    // 0x180c2779e: xor r10, r8
    r10 = t160;

    // 0x180c277a1: imul r10, r8
    r10 = t161;

    // 0x180c277a5: mov rcx, r10
    rcx = v11440;

    // 0x180c277a8: shr rcx, 0x3c
    rcx = t162;

    // 0x180c277ac: mov rbx, r10
    rbx = v11440;

    // 0x180c277af: shr rbx, 0x20
    rbx = t163;

    // 0x180c277b3: shr rbx, cl
    rbx = t164;

    // 0x180c277c0: xor rcx, rsi
    rcx = t165;

    // 0x180c277c3: xor rbx, r10
    rbx = t166;

    // 0x180c277c6: imul rbx, r8
    rbx = t167;

    // 0x180c277ca: xor rbx, rax
    rbx = t168;

    // 0x180c277d7: xor r8, rbx
    r8 = t169;

    // 0x180c277da: xor r11, rax
    r11 = t170;

    // 0x180c277ee: add rsi, r11
    rsi = t171;

    // 0x180c277f3: or r8, rcx
    r8 = t172;

    // 0x180c277f6: sete bl
    rbx = t173;

    // 0x180c27803: mov r10, r14
    r10 = v11260;

    // 0x180c27806: xor r10, r8
    r10 = t174;

    // 0x180c27809: imul r10, r8
    r10 = t175;

    // 0x180c2780d: mov rcx, r10
    rcx = v11560;

    // 0x180c27810: shr rcx, 0x3c
    rcx = t176;

    // 0x180c27814: mov r14, r10
    r14 = v11560;

    // 0x180c27817: shr r14, 0x20
    r14 = t177;

    // 0x180c2781b: shr r14, cl
    r14 = t178;

    // 0x180c2781e: xor r14, r10
    r14 = t179;

    // 0x180c27821: imul r14, r8
    r14 = t180;

    // 0x180c27825: xor r14, rax
    r14 = t181;

    // 0x180c2783a: sete al
    rax = t182;

    // 0x180c2783d: and eax, ebx
    rax = t183;

    // 0x180c27843: imul rsi, rax
    rsi = t184;

    // 0x180c27847: mov r11, rdx
    r11 = v10656;

    // 0x180c2784d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v8994;

    // 0x180c27864: sub r13, rsi
    r13 = t185;

    // 0x180c27867: imul r13, rax
    r13 = v11670;

    // 0x180c2786b: add r13, rsi
    r13 = t186;

    // 0x180c27878: mov r8, qword ptr [rbp - 0x10]
    r8 = v10156;

    // 0x180c2787c: xor r8, rax
    r8 = t187;

    // 0x180c2787f: imul r8, rax
    r8 = t188;

    // 0x180c27883: mov rcx, r8
    rcx = v11701;

    // 0x180c27886: shr rcx, 0x3c
    rcx = t189;

    // 0x180c2788a: mov rsi, r8
    rsi = v11701;

    // 0x180c2788d: shr rsi, 0x20
    rsi = t190;

    // 0x180c27891: shr rsi, cl
    rsi = t191;

    // 0x180c27894: xor rsi, r8
    rsi = t192;

    // 0x180c27897: imul rsi, rax
    rsi = t193;

    // 0x180c2789b: xor rsi, r9
    rsi = t194;

    // 0x180c278a5: sub rsi, r13
    rsi = t195;

    // 0x180c278b2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10829;

    // 0x180c278b6: mov r10, rdx
    r10 = v11769;

    // 0x180c278b9: xor r10, r8
    r10 = v11767;

    // 0x180c278c0: mov rcx, r10
    rcx = v11780;

    // 0x180c278c7: mov rax, r10
    rax = v11780;

    // 0x180c278db: add r9, rsi
    r9 = t196;

    // 0x180c278ef: mov r8, rdx
    r8 = v11769;

    // 0x180c278f2: mov r14, rdx
    r14 = v11769;

    // 0x180c278f5: xor r8, rsi
    r8 = v11830;

    // 0x180c278fc: mov rcx, r8
    rcx = v11843;

    // 0x180c27903: mov r10, r8
    r10 = v11843;

    // 0x180c27914: and r12d, ebx
    r12 = t197;

    // 0x180c2791b: imul r9, r12
    r9 = t198;

    // 0x180c27926: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9046;

    // 0x180c27930: lea rbx, [r9 + r13]
    rbx = t199;

    // 0x180c2793e: sub rdx, rbx
    rdx = t200;

    // 0x180c27941: neg rbx
    rbx = t201;

    // 0x180c2794b: imul rdx, rcx
    rdx = v11932;

    // 0x180c2796a: sete dl
    rdx = t202;

    // 0x180c2797a: mov r10, r14
    r10 = v11834;

    // 0x180c2797d: mov r9, r14
    r9 = v11834;

    // 0x180c27980: xor r10, r8
    r10 = v12009;

    // 0x180c27987: mov rcx, r10
    rcx = v12022;

    // 0x180c2798e: mov r14, r10
    r14 = v12022;

    // 0x180c279bb: mov rsi, rcx
    rsi = v12096;

    // 0x180c279cf: mov r10, r9
    r10 = v12013;

    // 0x180c279d2: mov r12, r9
    r12 = v12013;

    // 0x180c279d5: xor r10, r8
    r10 = v12111;

    // 0x180c279dc: mov rcx, r10
    rcx = v12124;

    // 0x180c279e3: mov r14, r10
    r14 = v12124;

    // 0x180c279f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v10723;

    // 0x180c27a06: mov edi, edx
    rdi = t203;

    // 0x180c27a08: and dil, sil
    rdi = t204;

    // 0x180c27a0b: and dil, r11b
    rdi = t204;

    // 0x180c27a3c: mov r8, r12
    r8 = v12115;

    // 0x180c27a3f: xor r8, rdx
    r8 = v12241;

    // 0x180c27a46: mov rcx, r8
    rcx = v12252;

    // 0x180c27a4d: mov r11, r8
    r11 = v12252;

    // 0x180c27a61: mov r10, qword ptr [rbp - 0xc0]
    r10 = v9246;

    // 0x180c27a7d: mov rax, r11
    rax = v12307;

    // 0x180c27a80: sub rax, r13
    rax = t205;

    // 0x180c27a83: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11902;

    // 0x180c27a87: sub rax, rdx
    rax = t206;

    // 0x180c27a8a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11961;

    // 0x180c27a8e: sub rax, rcx
    rax = t207;

    // 0x180c27a9b: add r9, rax
    r9 = t208;

    // 0x180c27aac: lea r14, [rcx + r9]
    r14 = v12345;

    // 0x180c27ab0: sub rbx, r14
    rbx = t209;

    // 0x180c27abd: mov rax, qword ptr [rbp - 0xb0]
    rax = v9250;

    // 0x180c27ac4: mov r10, rax
    r10 = v12401;

    // 0x180c27ac7: xor r10, r8
    r10 = t210;

    // 0x180c27aca: imul r10, r8
    r10 = t211;

    // 0x180c27ace: mov rcx, r10
    rcx = v12412;

    // 0x180c27ad1: shr rcx, 0x3c
    rcx = t212;

    // 0x180c27ad5: mov rdi, r10
    rdi = v12412;

    // 0x180c27ad8: shr rdi, 0x20
    rdi = t213;

    // 0x180c27adc: shr rdi, cl
    rdi = t214;

    // 0x180c27ae9: add rsi, rbx
    rsi = t215;

    // 0x180c27aec: xor rdi, r10
    rdi = t216;

    // 0x180c27aef: imul rdi, r8
    rdi = t217;

    // 0x180c27afd: mov r10, rax
    r10 = v12401;

    // 0x180c27b00: xor r10, r8
    r10 = t218;

    // 0x180c27b03: imul r10, r8
    r10 = t219;

    // 0x180c27b07: mov rcx, r10
    rcx = v12473;

    // 0x180c27b0a: shr rcx, 0x3c
    rcx = t220;

    // 0x180c27b0e: mov rbx, r10
    rbx = v12473;

    // 0x180c27b11: shr rbx, 0x20
    rbx = t221;

    // 0x180c27b15: shr rbx, cl
    rbx = t222;

    // 0x180c27b18: xor rbx, r10
    rbx = t223;

    // 0x180c27b1b: imul rbx, r8
    rbx = t224;

    // 0x180c27b1f: xor rbx, rdi
    rbx = t225;

    // 0x180c27b2c: xor r8, rbx
    r8 = t226;

    // 0x180c27b39: mov r15, rax
    r15 = v12401;

    // 0x180c27b3c: xor r15, rbx
    r15 = t227;

    // 0x180c27b3f: imul r15, rbx
    r15 = t228;

    // 0x180c27b43: mov rcx, r15
    rcx = v12540;

    // 0x180c27b46: shr rcx, 0x3c
    rcx = t229;

    // 0x180c27b4a: mov r10, r15
    r10 = v12540;

    // 0x180c27b4d: shr r10, 0x20
    r10 = t230;

    // 0x180c27b51: shr r10, cl
    r10 = t231;

    // 0x180c27b54: xor r10, r15
    r10 = t232;

    // 0x180c27b57: imul r10, rbx
    r10 = t233;

    // 0x180c27b5b: xor r10, rdi
    r10 = t234;

    // 0x180c27b68: mov r15, rax
    r15 = v12401;

    // 0x180c27b6b: xor r15, rbx
    r15 = t235;

    // 0x180c27b6e: imul r15, rbx
    r15 = t236;

    // 0x180c27b72: mov rcx, r15
    rcx = v12598;

    // 0x180c27b75: shr rcx, 0x3c
    rcx = t237;

    // 0x180c27b79: mov r12, r15
    r12 = v12598;

    // 0x180c27b7c: shr r12, 0x20
    r12 = t238;

    // 0x180c27b80: shr r12, cl
    r12 = t239;

    // 0x180c27b8d: xor rcx, r10
    rcx = t240;

    // 0x180c27b90: or rcx, r8
    rcx = t241;

    // 0x180c27b93: xor r12, r15
    r12 = t242;

    // 0x180c27b96: imul r12, rbx
    r12 = t243;

    // 0x180c27b9a: xor r12, rdi
    r12 = t244;

    // 0x180c27ba7: xor r8, r12
    r8 = t245;

    // 0x180c27baa: mov r11, qword ptr [rbp - 0x40]
    r11 = v9566;

    // 0x180c27bb4: mov r12, qword ptr [rbp - 0x70]
    r12 = v9148;

    // 0x180c27bc9: or r8, rcx
    r8 = t246;

    // 0x180c27bcc: sete r11b
    r11 = t247;

    // 0x180c27bda: xor rax, r8
    rax = t248;

    // 0x180c27bdd: imul rax, r8
    rax = t249;

    // 0x180c27be1: mov rcx, rax
    rcx = v12723;

    // 0x180c27be4: shr rcx, 0x3c
    rcx = t250;

    // 0x180c27be8: mov r10, rax
    r10 = v12723;

    // 0x180c27beb: shr r10, 0x20
    r10 = t251;

    // 0x180c27bef: shr r10, cl
    r10 = t252;

    // 0x180c27bf2: xor r10, rax
    r10 = t253;

    // 0x180c27bf5: imul r10, r8
    r10 = t254;

    // 0x180c27bf9: xor r10, rdi
    r10 = t255;

    // 0x180c27c03: sub r10, r13
    r10 = t256;

    // 0x180c27c06: mov rax, rdx
    rax = v12335;

    // 0x180c27c09: sub r10, rdx
    r10 = t257;

    // 0x180c27c0c: sub r10, qword ptr [rbp - 0x10]
    r10 = t258;

    // 0x180c27c10: sub r10, r9
    r10 = v12799;

    // 0x180c27c13: sub r10, rsi
    r10 = v12807;

    // 0x180c27c20: add rdx, r10
    rdx = t259;

    // 0x180c27c23: add r13, qword ptr [rbp - 0xe8]
    r13 = t260;

    // 0x180c27c2a: add r13, rax
    r13 = t261;

    // 0x180c27c2d: add r13, r14
    r13 = t262;

    // 0x180c27c30: add r13, rsi
    r13 = v12849;

    // 0x180c27c3a: mov r10, r11
    r10 = v12865;

    // 0x180c27c4e: add r13, rax
    r13 = t263;

    // 0x180c27c51: add r13, rdx
    r13 = v12891;

    // 0x180c27c58: mov r8, qword ptr [rbp - 0x28]
    r8 = v11650;

    // 0x180c27c5c: mov rcx, r8
    rcx = v12918;

    // 0x180c27c5f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8910;

    // 0x180c27c63: imul rcx, rsi
    rcx = v12922;

    // 0x180c27c71: imul rax, rcx
    rax = t264;

    // 0x180c27c75: add rax, qword ptr [rbp - 0x48]
    rax = t265;

    // 0x180c27c83: imul rdx, rcx
    rdx = t266;

    // 0x180c27c91: imul rcx, rsi
    rcx = t267;

    // 0x180c27ca2: imul r11, rsi
    r11 = t268;

    // 0x180c27ca6: add rcx, rdx
    rcx = t269;

    // 0x180c27ca9: add r11, rdx
    r11 = t270;

    // 0x180c27cac: mov r9, qword ptr [rbp - 0x20]
    r9 = v11884;

    // 0x180c27cb0: imul rcx, r9
    rcx = t271;

    // 0x180c27cb4: add rax, rcx
    rax = t272;

    // 0x180c27cb7: sub r11, rcx
    r11 = t273;

    // 0x180c27cba: mov r13, r11
    r13 = v12997;

    // 0x180c27cc7: mov r11, qword ptr [rbp - 0x40]
    r11 = v9566;

    // 0x180c27cce: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v9057;

    // 0x180c27cd5: mov r12, qword ptr [rbp - 0xb8]
    r12 = v9276;

    // 0x180c27ce2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9207;

    // 0x180c27ce6: sub rdi, r12
    rdi = t274;

    // 0x180c27ce9: mov rsi, r8
    rsi = v12918;

    // 0x180c27cec: or rsi, qword ptr [rbp - 0x38]
    rsi = t275;

    // 0x180c27cf0: or rsi, r9
    rsi = t276;

    // 0x180c27cf3: mov rcx, rsi
    rcx = v13057;

    // 0x180c27cf6: mov r8, rsi
    r8 = v13057;

    // 0x180c27cf9: imul rcx, rdi
    rcx = t277;

    // 0x180c27cfd: mov rsi, rdi
    rsi = v13040;

    // 0x180c27d00: sub rdx, rcx
    rdx = t278;

    // 0x180c27d0d: add r14, rdx
    r14 = t279;

    // 0x180c27d10: mov rdx, r15
    rdx = v12692;

    // 0x180c27d13: or rdx, r10
    rdx = v12876;

    // 0x180c27d1a: or rdx, qword ptr [rbp - 0x18]
    rdx = v12367;

    // 0x180c27d23: mov r9, rdi
    r9 = v13119;

    // 0x180c27d38: or rdi, rdx
    rdi = v13112;

    // 0x180c27d3b: mov r10, rdi
    r10 = v13154;

    // 0x180c27d45: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11948;

    // 0x180c27d49: imul r14, rdi
    r14 = v13084;

    // 0x180c27d4d: sub rsi, rcx
    rsi = t280;

    // 0x180c27d50: sub rsi, r14
    rsi = t281;

    // 0x180c27d57: mov r15, rsi
    r15 = v13196;

    // 0x180c27d67: or r8, rdx
    r8 = v13112;

    // 0x180c27d6e: or rdx, rdi
    rdx = v13174;

    // 0x180c27d75: imul r13, rdx
    r13 = v13005;

    // 0x180c27d79: add r13, rax
    r13 = t282;

    // 0x180c27d90: mov rsi, qword ptr [rbp - 0x188]
    rsi = v9194;

    // 0x180c27d97: sub rsi, rax
    rsi = t283;

    // 0x180c27da4: add rdx, rsi
    rdx = t284;

    // 0x180c27db8: add r13, rdx
    r13 = v13317;

    // 0x180c27dbb: lea rax, [rcx + r12]
    rax = t285;

    // 0x180c27dbf: add rax, r14
    rax = t286;

    // 0x180c27dc2: add r15, rax
    r15 = v13339;

    // 0x180c27dc9: mov rax, qword ptr [rbp - 0x88]
    rax = v9220;

    // 0x180c27dd0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9393;

    // 0x180c27dd4: sub rax, rcx
    rax = v13366;

    // 0x180c27ddb: add rax, rcx
    rax = v13368;

    // 0x180c27df7: mov r15, qword ptr [rbp - 0x90]
    r15 = v9233;

    // 0x180c27dfe: imul r15, rdx
    r15 = t287;

    // 0x180c27e02: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10829;

    // 0x180c27e33: mov r10, qword ptr [rbp - 0x168]
    r10 = v10831;

    // 0x180c27e50: mov r11, qword ptr [rbp - 0x160]
    r11 = v10807;

    // 0x180c27e7a: mov r8, qword ptr [rbp - 0x158]
    r8 = v10981;

    // 0x180c27eea: add rax, r15
    rax = t288;

    // 0x180c27ef0: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9233;

    // 0x180c27ef7: imul rdx, rsi
    rdx = t289;

    // 0x180c27f05: imul rcx, rsi
    rcx = t290;

    // 0x180c27f09: mov r14, qword ptr [rbp - 0x28]
    r14 = v11650;

    // 0x180c27f0d: imul rax, r14
    rax = v13759;

    // 0x180c27f11: mov rdi, qword ptr [rbp - 0x138]
    rdi = v11260;

    // 0x180c27f18: add rdi, rax
    rdi = t291;

    // 0x180c27f1b: sub rdx, rax
    rdx = t292;

    // 0x180c27f1e: sub rcx, rax
    rcx = t293;

    // 0x180c27f21: mov rax, rdx
    rax = v13802;

    // 0x180c27f24: mov r11, qword ptr [rbp - 0x20]
    r11 = v11884;

    // 0x180c27f28: imul rax, r11
    rax = t294;

    // 0x180c27f2c: mov r10, qword ptr [rbp - 0x18]
    r10 = v12367;

    // 0x180c27f30: mov rsi, r10
    rsi = v13826;

    // 0x180c27f33: mov r8, qword ptr [rbp - 0x30]
    r8 = v11948;

    // 0x180c27f37: or rsi, r8
    rsi = v13830;

    // 0x180c27f3a: sub rcx, rax
    rcx = t295;

    // 0x180c27f3d: imul rcx, rsi
    rcx = v13839;

    // 0x180c27f41: mov rsi, rdi
    rsi = v13794;

    // 0x180c27f44: add rsi, rax
    rsi = t296;

    // 0x180c27f47: sub rdx, rax
    rdx = t297;

    // 0x180c27f4a: add rsi, rcx
    rsi = t298;

    // 0x180c27f4d: sub rdx, rcx
    rdx = t299;

    // 0x180c27f50: mov rcx, qword ptr [rbp - 0x48]
    rcx = v13094;

    // 0x180c27f58: add rdx, rsi
    rdx = v13869;

    // 0x180c27f5b: mov rax, qword ptr [rbp - 0x128]
    rax = v12078;

    // 0x180c27f70: mov r12, qword ptr [rbp - 0x198]
    r12 = v8714;

    // 0x180c27f77: mov rax, qword ptr [rbp - 0x50]
    rax = v12899;

    // 0x180c27f7f: mov rax, qword ptr [rbp - 0xf8]
    rax = v13267;

    // 0x180c27f90: mov rax, qword ptr [rbp - 0x80]
    rax = v13347;

    // 0x180c27f99: mov rax, qword ptr [rbp - 0x88]
    rax = v13382;

    // 0x180c27fbf: or rax, rcx
    rax = v13885;

    // 0x180c27fc2: mov rsi, rcx
    rsi = v13885;

    // 0x180c27fdd: add rax, rcx
    rax = v14024;

    // 0x180c27fe0: imul rax, qword ptr [rbp - 0xc0]
    rax = t300;

    // 0x180c27ffa: mov r9, qword ptr [rbp - 0x40]
    r9 = v9566;

    // 0x180c28001: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9250;

    // 0x180c28008: sub rdx, rax
    rdx = t301;

    // 0x180c28015: add rcx, rdx
    rcx = t302;

    // 0x180c2802d: add rdx, rcx
    rdx = v14086;

    // 0x180c28038: mov rax, r8
    rax = v13830;

    // 0x180c2803b: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v8962;

    // 0x180c28042: or rax, r13
    rax = v14113;

    // 0x180c28045: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10304;

    // 0x180c2804c: or rcx, qword ptr [rbp - 0xc8]
    rcx = t303;

    // 0x180c28053: or rax, rsi
    rax = v14117;

    // 0x180c28056: mov r15, rsi
    r15 = v14016;

    // 0x180c28059: mov rdx, rax
    rdx = v14133;

    // 0x180c2805c: or rdx, qword ptr [rbp - 0xd0]
    rdx = t304;

    // 0x180c28063: or rdx, rcx
    rdx = t305;

    // 0x180c28066: or rdx, r10
    rdx = v14151;

    // 0x180c28073: imul rcx, rdx
    rcx = t306;

    // 0x180c28081: add rdx, rcx
    rdx = t307;

    // 0x180c28084: imul rdx, qword ptr [rbp - 0x1a8]
    rdx = t308;

    // 0x180c280a1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9276;

    // 0x180c280b8: or rax, qword ptr [rbp - 0x58]
    rax = v14133;

    // 0x180c280bc: or rax, r11
    rax = t309;

    // 0x180c280bf: or rax, r10
    rax = v14232;

    // 0x180c280c2: imul rax, rdx
    rax = t310;

    // 0x180c280d3: add rdx, rax
    rdx = t311;

    // 0x180c280e8: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v9289;

    // 0x180c280ef: mov rcx, rsi
    rcx = v14281;

    // 0x180c280f2: imul rcx, rax
    rcx = t312;

    // 0x180c28105: add rdx, rcx
    rdx = t313;

    // 0x180c28112: add rcx, rdx
    rcx = t314;

    // 0x180c2811f: imul rdx, rsi
    rdx = t315;

    // 0x180c28126: imul rax, rsi
    rax = t316;

    // 0x180c2812a: imul rcx, r14
    rcx = v14305;

    // 0x180c2812e: add rdx, rcx
    rdx = t317;

    // 0x180c28131: sub rax, rcx
    rax = t318;

    // 0x180c28134: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13245;

    // 0x180c28138: or rcx, r11
    rcx = t319;

    // 0x180c2813f: imul rax, rcx
    rax = t320;

    // 0x180c28143: add rax, rdx
    rax = t321;

    // 0x180c28146: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9302;

    // 0x180c2814d: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v9551;

    // 0x180c28154: sub rcx, rdx
    rcx = v14382;

    // 0x180c28157: mov rsi, r15
    rsi = v14140;

    // 0x180c2815a: or rsi, r14
    rsi = v13786;

    // 0x180c2815d: or rsi, qword ptr [rbp - 0x38]
    rsi = t322;

    // 0x180c28161: or rsi, r8
    rsi = t323;

    // 0x180c28164: or rsi, r11
    rsi = t324;

    // 0x180c28167: or rsi, r10
    rsi = v14417;

    // 0x180c2816a: imul rsi, rcx
    rsi = t325;

    // 0x180c2816e: add rsi, rdx
    rsi = v14431;

    // 0x180c2817e: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v9328;

    // 0x180c28192: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v9315;

    // 0x180c281bd: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9046;

    // 0x180c281ca: mov r15, qword ptr [rbp - 0x140]
    r15 = v12096;

    // 0x180c281d4: mov ecx, dword ptr [rbp - 0x98]
    rcx = t326;

    // 0x180c281da: and cl, byte ptr [rbp - 3]
    rcx = t327;

    // 0x180c281dd: mov rax, qword ptr [rbp - 0xa8]
    rax = v8994;

    // 0x180c281e4: and al, cl
    rax = t328;

    // 0x180c281e6: movzx eax, al
    rax = t329;

    // 0x180c281e9: mov rdx, qword ptr [rbp - 0x190]
    rdx = v10429;

    // 0x180c281f0: and edx, eax
    rdx = t330;

    // 0x180c281f2: mov rax, r9
    rax = v14051;

    // 0x180c281f8: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9148;

    // 0x180c281fe: mov rax, qword ptr [rbp - 0x110]
    rax = v13119;

    // 0x180c28208: mov r9, r13
    r9 = v14115;

    // 0x180c28213: mov rcx, r11
    rcx = v14596;

    // 0x180c28216: or rcx, r14
    rcx = v14567;

    // 0x180c28219: or rcx, rbx
    rcx = v14605;

    // 0x180c2821c: mov r13, qword ptr [rbp - 0x118]
    r13 = v12865;

    // 0x180c28223: or rcx, r13
    rcx = v14612;

    // 0x180c28226: or rcx, rdx
    rcx = t331;

    // 0x180c28229: or rcx, r15
    rcx = v14628;

    // 0x180c2822c: mov rax, rcx
    rax = v14635;

    // 0x180c2822f: mul r10
    rax = t332;
    rdx = t333;

    // 0x180c28236: add rdx, r8
    rdx = v14645;

    // 0x180c28239: add rax, rdi
    rax = t334;

    // 0x180c28246: adc rdx, rcx
    rdx = t335;

    // 0x180c28253: add rcx, rax
    rcx = t336;

    // 0x180c28260: adc rax, rdx
    rax = t337;

    // 0x180c2827b: mov rax, qword ptr [rbp - 0x1d0]
    rax = v9341;

    // 0x180c28282: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10829;

    // 0x180c28286: sub rax, rcx
    rax = v14732;

    // 0x180c2828e: add rax, rcx
    rax = v14734;

    // 0x180c282b2: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v9354;

    // 0x180c282b9: mov rdx, rsi
    rdx = v14775;

    // 0x180c282bc: imul rdx, rcx
    rdx = t338;

    // 0x180c282c0: add rdx, rax
    rdx = t339;

    // 0x180c282cd: add rax, rdx
    rax = t340;

    // 0x180c282da: imul rdx, rsi
    rdx = t341;

    // 0x180c282e1: imul rcx, rsi
    rcx = t342;

    // 0x180c282e5: mov r8, qword ptr [rbp - 0x28]
    r8 = v11650;

    // 0x180c282e9: imul rax, r8
    rax = v14793;

    // 0x180c282ed: add rdx, rax
    rdx = t343;

    // 0x180c282f0: sub rcx, rax
    rcx = t344;

    // 0x180c282f3: imul rcx, qword ptr [rbp - 0x10]
    rcx = t345;

    // 0x180c282f8: add rcx, rdx
    rcx = t346;

    // 0x180c28303: or rbx, r14
    rbx = v14567;

    // 0x180c28306: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10527;

    // 0x180c2830d: or cl, byte ptr [rbp - 0xd0]
    rcx = t347;

    // 0x180c28313: mov rax, qword ptr [rbp - 0xd8]
    rax = v10304;

    // 0x180c2831a: or al, r9b
    rax = t97;

    // 0x180c2831d: or al, cl
    rax = t348;

    // 0x180c2831f: movzx eax, al
    rax = t349;

    // 0x180c28325: mov rax, rbx
    rax = v14863;

    // 0x180c28328: or rax, r13
    rax = v14906;

    // 0x180c2832b: or rax, r11
    rax = v14908;

    // 0x180c2832e: or rax, r15
    rax = v14915;

    // 0x180c2833b: imul rsi, rax
    rsi = v14929;

    // 0x180c28349: mul rcx
    rax = v14935;

    // 0x180c2834c: mov rcx, rax
    rcx = v14937;

    // 0x180c2834f: add rdx, rsi
    rdx = v14931;

    // 0x180c2836c: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v9380;

    // 0x180c28377: mov rax, rcx
    rax = v14954;

    // 0x180c2837d: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v9367;

    // 0x180c28388: add rdx, rdi
    rdx = v14987;

    // 0x180c2838b: add rdx, rsi
    rdx = v14974;

    // 0x180c283a8: mov rcx, qword ptr [rbp - 0x180]
    rcx = v11505;

    // 0x180c283af: sub rax, rcx
    rax = t350;

    // 0x180c283b2: imul rax, r8
    rax = v15033;

    // 0x180c283b6: mov r15, r8
    r15 = v14818;

    // 0x180c283b9: add rax, rcx
    rax = t351;

    // 0x180c283bc: mov rdx, qword ptr [rbp - 0x178]
    rdx = v11741;

    // 0x180c283c3: sub rdx, rax
    rdx = t352;

    // 0x180c283d0: add rcx, rdx
    rcx = t353;

    // 0x180c283d3: mov r14, qword ptr [rbp - 0x20]
    r14 = v11884;

    // 0x180c283d7: imul rcx, r14
    rcx = t354;

    // 0x180c283db: mov rdx, qword ptr [rbp - 0x170]
    rdx = v12307;

    // 0x180c283e2: sub rdx, rax
    rdx = t355;

    // 0x180c283e5: sub rdx, rcx
    rdx = t356;

    // 0x180c283e8: mov rsi, rdx
    rsi = v15091;

    // 0x180c283f5: add rdx, rsi
    rdx = t357;

    // 0x180c28406: mov rbx, qword ptr [rbp - 0x18]
    rbx = v12367;

    // 0x180c2840e: sub rsi, rax
    rsi = t358;

    // 0x180c28411: sub rsi, rcx
    rsi = t359;

    // 0x180c28414: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9181;

    // 0x180c2841b: sub rsi, rdx
    rsi = v15134;

    // 0x180c2841e: sub rsi, r8
    rsi = t360;

    // 0x180c2842b: add rdi, rsi
    rdi = t361;

    // 0x180c2842e: add rax, r8
    rax = t362;

    // 0x180c28431: add rax, rcx
    rax = t363;

    // 0x180c28434: add rax, rdx
    rax = v15178;

    // 0x180c28441: add rcx, rax
    rcx = t364;

    // 0x180c28444: mov r11, qword ptr [rbp - 0x48]
    r11 = v13094;

    // 0x180c2844c: add rcx, rdi
    rcx = v15196;

    // 0x180c28461: add rax, qword ptr [rbp - 0x148]
    rax = t365;

    // 0x180c2846c: mov r10, qword ptr [rbp - 0xf0]
    r10 = v9057;

    // 0x180c28483: add rcx, rax
    rcx = v15255;

    // 0x180c28498: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11622;

    // 0x180c2849c: imul rax, rcx
    rax = t366;

    // 0x180c284aa: imul rdx, rcx
    rdx = t367;

    // 0x180c284b8: add rcx, rdx
    rcx = t368;

    // 0x180c284bb: add rcx, 0x34400
    rcx = t369;

    // 0x180c284c2: imul rcx, r15
    rcx = v15306;

    // 0x180c284c6: sub rdx, rcx
    rdx = t370;

    // 0x180c284d3: add rsi, rdx
    rsi = t371;

    // 0x180c284d6: imul rsi, r14
    rsi = t372;

    // 0x180c284da: sub rdx, rsi
    rdx = t373;

    // 0x180c284e7: add rdi, rdx
    rdi = t374;

    // 0x180c284ea: imul rdi, qword ptr [rbp - 0x30]
    rdi = v15350;

    // 0x180c284ef: sub rdx, rdi
    rdx = t375;

    // 0x180c284fc: add r8, rdx
    r8 = t376;

    // 0x180c28503: sub rdx, r8
    rdx = v15362;

    // 0x180c28510: add r9, rdx
    r9 = t377;

    // 0x180c28517: add rax, r10
    rax = t378;

    // 0x180c2851a: add rax, rcx
    rax = t379;

    // 0x180c2851d: add rax, rsi
    rax = t380;

    // 0x180c28520: add rax, rdi
    rax = t381;

    // 0x180c28523: add rax, r8
    rax = v15430;

    // 0x180c28526: add rax, r9
    rax = v15438;

    // 0x180c28533: add rcx, rax
    rcx = t382;

    // 0x180c28536: add rcx, qword ptr [rbp - 0x50]
    rcx = t383;

    // 0x180c28541: pop rbp
    rbp = v8883;

    // 0x1803ea74a: mov rsp, r12
    rsp = v13915;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13930;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13329;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13954;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13967;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13891;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14034;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14094;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14181;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14260;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14374;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14435;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = t384;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14748;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14844;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803ea75a: call qword ptr [rax + 0x110]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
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
    *(uint8_t*)0x7fff001fee7f = t392;
    *(uint8_t*)0x7fff001fee7e = t393;
    *(uint8_t*)0x7fff001fee7d = t394;
    *(uint8_t*)0x7fff001fee7c = t395;
    *(uint8_t*)0x7fff001fee7b = t396;
    *(uint8_t*)0x7fff001fee7a = t397;
    *(uint8_t*)0x7fff001fee79 = t398;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t399;
    *(uint8_t*)0x7fff001fee26 = t400;
    *(uint8_t*)0x7fff001fee25 = t401;
    *(uint8_t*)0x7fff001fee24 = t402;
    *(uint8_t*)0x7fff001fee23 = t403;
    *(uint8_t*)0x7fff001fee22 = t404;
    *(uint8_t*)0x7fff001fee21 = t405;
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
    *(uint8_t*)0x7fff001feebf = t406;
    *(uint8_t*)0x7fff001feebe = t407;
    *(uint8_t*)0x7fff001feebd = t408;
    *(uint8_t*)0x7fff001feebc = t409;
    *(uint8_t*)0x7fff001feebb = t410;
    *(uint8_t*)0x7fff001feeba = t411;
    *(uint8_t*)0x7fff001feeb9 = t412;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t413;
    *(uint8_t*)0x7fff001feec6 = t414;
    *(uint8_t*)0x7fff001feec5 = t415;
    *(uint8_t*)0x7fff001feec4 = t416;
    *(uint8_t*)0x7fff001feec3 = t417;
    *(uint8_t*)0x7fff001feec2 = t418;
    *(uint8_t*)0x7fff001feec1 = t419;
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
    *(uint8_t*)0x7fff001feee7 = t420;
    *(uint8_t*)0x7fff001feee6 = t421;
    *(uint8_t*)0x7fff001feee5 = t422;
    *(uint8_t*)0x7fff001feee4 = t423;
    *(uint8_t*)0x7fff001feee3 = t424;
    *(uint8_t*)0x7fff001feee2 = t425;
    *(uint8_t*)0x7fff001feee1 = t426;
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
    *(uint8_t*)0x7fff001feeff = t427;
    *(uint8_t*)0x7fff001feefe = t428;
    *(uint8_t*)0x7fff001feefd = t429;
    *(uint8_t*)0x7fff001feefc = t430;
    *(uint8_t*)0x7fff001feefb = t431;
    *(uint8_t*)0x7fff001feefa = t432;
    *(uint8_t*)0x7fff001feef9 = t433;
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
    *(uint8_t*)0x7fff001fef0f = t434;
    *(uint8_t*)0x7fff001fef0e = t435;
    *(uint8_t*)0x7fff001fef0d = t436;
    *(uint8_t*)0x7fff001fef0c = t437;
    *(uint8_t*)0x7fff001fef0b = t438;
    *(uint8_t*)0x7fff001fef0a = t439;
    *(uint8_t*)0x7fff001fef09 = t440;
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
    *(uint8_t*)0x7fff001fef37 = t441;
    *(uint8_t*)0x7fff001fef36 = t442;
    *(uint8_t*)0x7fff001fef35 = t443;
    *(uint8_t*)0x7fff001fef34 = t444;
    *(uint8_t*)0x7fff001fef33 = t445;
    *(uint8_t*)0x7fff001fef32 = t446;
    *(uint8_t*)0x7fff001fef31 = t447;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t448;
    *(uint8_t*)0x7fff001fef66 = t449;
    *(uint8_t*)0x7fff001fef65 = t450;
    *(uint8_t*)0x7fff001fef64 = t451;
    *(uint8_t*)0x7fff001fef63 = t452;
    *(uint8_t*)0x7fff001fef62 = t453;
    *(uint8_t*)0x7fff001fef61 = t454;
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
    *(uint8_t*)0x7fff001fef7f = t455;
    *(uint8_t*)0x7fff001fef7e = t456;
    *(uint8_t*)0x7fff001fef7d = t457;
    *(uint8_t*)0x7fff001fef7c = t458;
    *(uint8_t*)0x7fff001fef7b = t459;
    *(uint8_t*)0x7fff001fef7a = t460;
    *(uint8_t*)0x7fff001fef79 = t461;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint8_t*)0x7fff001fefbf = t462;
    *(uint8_t*)0x7fff001fefbe = t463;
    *(uint8_t*)0x7fff001fefbd = t464;
    *(uint8_t*)0x7fff001fefbc = t465;
    *(uint8_t*)0x7fff001fefbb = t466;
    *(uint8_t*)0x7fff001fefba = t467;
    *(uint8_t*)0x7fff001fefb9 = t468;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ce048: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e25f55: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e25f63: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180e25f78: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180429c44: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180429c53: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x180429c76: cmp eax, 0x68
    *(bytes<0>*)<sym> = 0x1db2f87;

    // 0x180429c91: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x16ee173;

    // 0x180429d50: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3048;

    // 0x180429da3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbab152f6d4810d1d;

    // 0x180429db0: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3232;

    // 0x180429dd7: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x92865fbd28a29605;

    // 0x180429dde: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180429dee: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x92865fbd28a29606;

    // 0x180429dfa: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t469;
    *(uint8_t*)0x7fff001fedc6 = t470;
    *(uint8_t*)0x7fff001fedc5 = t471;
    *(uint8_t*)0x7fff001fedc4 = t472;
    *(uint8_t*)0x7fff001fedc3 = t473;
    *(uint8_t*)0x7fff001fedc2 = t474;
    *(uint8_t*)0x7fff001fedc1 = t475;
    *(uint64_t*)0x7fff001fedc0 = v3301;

    // 0x180429e28: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v3363;

    // 0x180429e34: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t476;
    *(uint8_t*)0x7fff001feda6 = t477;
    *(uint8_t*)0x7fff001feda5 = t478;
    *(uint8_t*)0x7fff001feda4 = t479;
    *(uint8_t*)0x7fff001feda3 = t480;
    *(uint8_t*)0x7fff001feda2 = t481;
    *(uint8_t*)0x7fff001feda1 = t482;
    *(uint64_t*)0x7fff001feda0 = v3376;

    // 0x180429e43: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t483;
    *(uint8_t*)0x7fff001fedb6 = t484;
    *(uint8_t*)0x7fff001fedb5 = t485;
    *(uint8_t*)0x7fff001fedb4 = t486;
    *(uint8_t*)0x7fff001fedb3 = t487;
    *(uint8_t*)0x7fff001fedb2 = t488;
    *(uint8_t*)0x7fff001fedb1 = t489;
    *(uint64_t*)0x7fff001fedb0 = v3389;

    // 0x180429e4f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t490;
    *(uint8_t*)0x7fff001fecf6 = t491;
    *(uint8_t*)0x7fff001fecf5 = t492;
    *(uint8_t*)0x7fff001fecf4 = t493;
    *(uint8_t*)0x7fff001fecf3 = t494;
    *(uint8_t*)0x7fff001fecf2 = t495;
    *(uint8_t*)0x7fff001fecf1 = t496;
    *(uint64_t*)0x7fff001fecf0 = v3402;

    // 0x180429e66: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t497;
    *(uint8_t*)0x7fff001fed9e = t498;
    *(uint8_t*)0x7fff001fed9d = t499;
    *(uint8_t*)0x7fff001fed9c = t500;
    *(uint8_t*)0x7fff001fed9b = t501;
    *(uint8_t*)0x7fff001fed9a = t502;
    *(uint8_t*)0x7fff001fed99 = t503;
    *(uint64_t*)0x7fff001fed98 = v3417;

    // 0x180429e75: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v3430;

    // 0x180429e84: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t504;
    *(uint8_t*)0x7fff001fecce = t505;
    *(uint8_t*)0x7fff001feccd = t506;
    *(uint8_t*)0x7fff001feccc = t507;
    *(uint8_t*)0x7fff001feccb = t508;
    *(uint8_t*)0x7fff001fecca = t509;
    *(uint8_t*)0x7fff001fecc9 = t510;
    *(uint64_t*)0x7fff001fecc8 = v3443;

    // 0x180429e93: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t511;
    *(uint8_t*)0x7fff001fedee = t512;
    *(uint8_t*)0x7fff001feded = t513;
    *(uint8_t*)0x7fff001fedec = t514;
    *(uint8_t*)0x7fff001fedeb = t515;
    *(uint8_t*)0x7fff001fedea = t516;
    *(uint8_t*)0x7fff001fede9 = t517;
    *(uint64_t*)0x7fff001fede8 = v3456;

    // 0x180429e9f: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v3469;

    // 0x180429eae: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v3482;

    // 0x180429ebd: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3495;

    // 0x180429ecc: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t518;
    *(uint8_t*)0x7fff001fed8e = t519;
    *(uint8_t*)0x7fff001fed8d = t520;
    *(uint8_t*)0x7fff001fed8c = t521;
    *(uint8_t*)0x7fff001fed8b = t522;
    *(uint8_t*)0x7fff001fed8a = t523;
    *(uint8_t*)0x7fff001fed89 = t524;
    *(uint64_t*)0x7fff001fed88 = v3508;

    // 0x180429ed3: mov dword ptr [r8 + rdx], ebx
    *(uint32_t*)0x7fff001fec90 = 0xafc79a60;

    // 0x180429eee: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x77cd9427745aca1f;

    // 0x180429f01: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x77cd9427745aca20;

    // 0x180429f08: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3568;

    // 0x180429f60: mov qword ptr [r10 + r8], r11
    *(uint64_t*)0x7fff001fec90 = v3655;

    // 0x180429fd6: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3780;

    // 0x18042a015: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3844;

    // 0x18042a054: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3908;

    // 0x18042a090: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3972;

    // 0x18042a108: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3299;

    // 0x18042a136: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4168;

    // 0x18042a171: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v4243;

    // 0x18042a182: mov qword ptr [rbp - 0x170], r12
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x18042a26b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4533;

    // 0x18042a273: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4548;

    // 0x18042a27a: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v4563;

    // 0x18042a294: mov qword ptr [rbp - 0x150], r12
    *(uint64_t*)0x7fff001fece0 = v4598;

    // 0x18042a2ac: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v4283;

    // 0x18042a2e2: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v4689;

    // 0x18042a2f7: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v4711;

    // 0x18042a338: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v4789;

    // 0x18042a3c6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4957;

    // 0x18042a47b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc55d0f0074354e24;

    // 0x18042a48c: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5179;

    // 0x18042a4a1: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v5194;

    // 0x18042a4e5: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5259;

    // 0x18042a4f3: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v5290;

    // 0x18042a5bb: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4953;

    // 0x18042a5d0: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v5549;

    // 0x18042a5d7: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4866;

    // 0x18042a5de: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5575;

    // 0x18042a5f2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5604;

    // 0x18042a63e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1a84fbc0604c0235;

    // 0x18042a67e: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5764;

    // 0x18042a6c6: mov dword ptr [rbp - 0xac], eax
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x18042a6db: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v5865;

    // 0x18042a6ed: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v5716;

    // 0x18042a6fd: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18042a705: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a712: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a744: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v6079;

    // 0x18042a74b: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a75d: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a762: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a7b8: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a7c4: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v6268;

    // 0x18042a7cd: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a7e1: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v6319;

    // 0x18042a848: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6474;

    // 0x18042a85f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6507;

    // 0x18042a886: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6555;

    // 0x18042a88d: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6472;

    // 0x18042a894: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6586;

    // 0x18042a89f: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t525;
    *(uint8_t*)0x7fff001fedc6 = t526;
    *(uint8_t*)0x7fff001fedc5 = t527;
    *(uint8_t*)0x7fff001fedc4 = t528;
    *(uint8_t*)0x7fff001fedc3 = t529;
    *(uint8_t*)0x7fff001fedc2 = t530;
    *(uint8_t*)0x7fff001fedc1 = t531;
    *(uint64_t*)0x7fff001fedc0 = v6608;

    // 0x18042a904: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v6735;

    // 0x18042a90f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t532;
    *(uint8_t*)0x7fff001feda6 = t533;
    *(uint8_t*)0x7fff001feda5 = t534;
    *(uint8_t*)0x7fff001feda4 = t535;
    *(uint8_t*)0x7fff001feda3 = t536;
    *(uint8_t*)0x7fff001feda2 = t537;
    *(uint8_t*)0x7fff001feda1 = t538;
    *(uint64_t*)0x7fff001feda0 = v6757;

    // 0x18042a925: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6794;

    // 0x18042a93e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a970: cmp dword ptr [rbp - 0xac], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a97e: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9a2: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9a8: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9dd: cmp dword ptr [rbp - 0xb0], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9e8: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9fa: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042aa04: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042aa66: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t539;
    *(uint8_t*)0x7fff001fedb6 = t540;
    *(uint8_t*)0x7fff001fedb5 = t541;
    *(uint8_t*)0x7fff001fedb4 = t542;
    *(uint8_t*)0x7fff001fedb3 = t543;
    *(uint8_t*)0x7fff001fedb2 = t544;
    *(uint8_t*)0x7fff001fedb1 = t545;
    *(uint64_t*)0x7fff001fedb0 = v7306;

    // 0x18042aabf: mov edx, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x18042aad2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7457;

    // 0x18042aaee: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t547;
    *(uint8_t*)0x7fff001fed9e = t548;
    *(uint8_t*)0x7fff001fed9d = t549;
    *(uint8_t*)0x7fff001fed9c = t550;
    *(uint8_t*)0x7fff001fed9b = t551;
    *(uint8_t*)0x7fff001fed9a = t552;
    *(uint8_t*)0x7fff001fed99 = t553;
    *(uint64_t*)0x7fff001fed98 = v7491;

    // 0x18042ab1c: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ab46: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ab4f: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042abe6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t554;
    *(uint8_t*)0x7fff001fedee = t555;
    *(uint8_t*)0x7fff001feded = t556;
    *(uint8_t*)0x7fff001fedec = t557;
    *(uint8_t*)0x7fff001fedeb = t558;
    *(uint8_t*)0x7fff001fedea = t559;
    *(uint8_t*)0x7fff001fede9 = t560;
    *(uint64_t*)0x7fff001fede8 = v7822;

    // 0x18042ac31: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7916;

    // 0x18042ac69: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7996;

    // 0x18042ac88: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t561;
    *(uint8_t*)0x7fff001fed8e = t562;
    *(uint8_t*)0x7fff001fed8d = t563;
    *(uint8_t*)0x7fff001fed8c = t564;
    *(uint8_t*)0x7fff001fed8b = t565;
    *(uint8_t*)0x7fff001fed8a = t566;
    *(uint8_t*)0x7fff001fed89 = t567;
    *(uint64_t*)0x7fff001fed88 = v8031;

    // 0x18042ae4a: mov qword ptr [r9], r11
    *(uint64_t*)0x7fff001fee40 = v8518;

    // 0x18042ae51: mov qword ptr [r9 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t568;
    *(uint8_t*)0x7fff001fee4e = t569;
    *(uint8_t*)0x7fff001fee4d = t570;
    *(uint8_t*)0x7fff001fee4c = t571;
    *(uint8_t*)0x7fff001fee4b = t572;
    *(uint8_t*)0x7fff001fee4a = t573;
    *(uint8_t*)0x7fff001fee49 = t574;
    *(uint64_t*)0x7fff001fee48 = v8531;

    // 0x18042ae5c: mov qword ptr [r9 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t575;
    *(uint8_t*)0x7fff001feebe = t576;
    *(uint8_t*)0x7fff001feebd = t577;
    *(uint8_t*)0x7fff001feebc = t578;
    *(uint8_t*)0x7fff001feebb = t579;
    *(uint8_t*)0x7fff001feeba = t580;
    *(uint8_t*)0x7fff001feeb9 = t581;
    *(uint64_t*)0x7fff001feeb8 = v8544;

    // 0x18042ae64: mov qword ptr [r9 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t582;
    *(uint8_t*)0x7fff001feee6 = t583;
    *(uint8_t*)0x7fff001feee5 = t584;
    *(uint8_t*)0x7fff001feee4 = t585;
    *(uint8_t*)0x7fff001feee3 = t586;
    *(uint8_t*)0x7fff001feee2 = t587;
    *(uint8_t*)0x7fff001feee1 = t588;
    *(uint64_t*)0x7fff001feee0 = v8557;

    // 0x18042ae6b: mov qword ptr [r9 + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t589;
    *(uint8_t*)0x7fff001feefe = t590;
    *(uint8_t*)0x7fff001feefd = t591;
    *(uint8_t*)0x7fff001feefc = t592;
    *(uint8_t*)0x7fff001feefb = t593;
    *(uint8_t*)0x7fff001feefa = t594;
    *(uint8_t*)0x7fff001feef9 = t595;
    *(uint64_t*)0x7fff001feef8 = v7399;

    // 0x18042ae79: mov qword ptr [r9 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t596;
    *(uint8_t*)0x7fff001fef36 = t597;
    *(uint8_t*)0x7fff001fef35 = t598;
    *(uint8_t*)0x7fff001fef34 = t599;
    *(uint8_t*)0x7fff001fef33 = t600;
    *(uint8_t*)0x7fff001fef32 = t601;
    *(uint8_t*)0x7fff001fef31 = t602;
    *(uint64_t*)0x7fff001fef30 = v8581;

    // 0x18042ae80: mov qword ptr [r9 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v7724;

    // 0x18042ae87: mov qword ptr [r9 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t603;
    *(uint8_t*)0x7fff001fef66 = t604;
    *(uint8_t*)0x7fff001fef65 = t605;
    *(uint8_t*)0x7fff001fef64 = t606;
    *(uint8_t*)0x7fff001fef63 = t607;
    *(uint8_t*)0x7fff001fef62 = t608;
    *(uint8_t*)0x7fff001fef61 = t609;
    *(uint64_t*)0x7fff001fef60 = v7796;

    // 0x18042ae92: mov qword ptr [r9 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t610;
    *(uint8_t*)0x7fff001fef7e = t611;
    *(uint8_t*)0x7fff001fef7d = t612;
    *(uint8_t*)0x7fff001fef7c = t613;
    *(uint8_t*)0x7fff001fef7b = t614;
    *(uint8_t*)0x7fff001fef7a = t615;
    *(uint8_t*)0x7fff001fef79 = t616;
    *(uint64_t*)0x7fff001fef78 = v8616;

    // 0x18042ae9d: mov qword ptr [r9 + 0x150], rsi
    *(uint64_t*)0x7fff001fef90 = v8629;

    // 0x18042aea4: mov qword ptr [r9 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v7935;

    // 0x18042aeb2: mov qword ptr [r9 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8653;

    // 0x18042aec0: mov qword ptr [r9 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t617;
    *(uint8_t*)0x7fff001fefbe = t618;
    *(uint8_t*)0x7fff001fefbd = t619;
    *(uint8_t*)0x7fff001fefbc = t620;
    *(uint8_t*)0x7fff001fefbb = t621;
    *(uint8_t*)0x7fff001fefba = t622;
    *(uint8_t*)0x7fff001fefb9 = t623;
    *(uint64_t*)0x7fff001fefb8 = v8666;

    // 0x18042aec7: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8337;

    // 0x18042aed6: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8690;

    // 0x18042aedd: mov qword ptr [r9 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0x8e;
    *(uint64_t*)0x7fff001fefe8 = v8492;

    // 0x180c26fe9: push rbp
    *(uint8_t*)0x7fff001fee37 = t624;
    *(uint8_t*)0x7fff001fee36 = t625;
    *(uint8_t*)0x7fff001fee35 = t626;
    *(uint8_t*)0x7fff001fee34 = t627;
    *(uint8_t*)0x7fff001fee33 = t628;
    *(uint8_t*)0x7fff001fee32 = t629;
    *(uint8_t*)0x7fff001fee31 = t630;
    *(uint64_t*)0x7fff001fee30 = v8883;

    // 0x180c2700a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t631;
    *(uint8_t*)0x7fff001fedee = t632;
    *(uint8_t*)0x7fff001feded = t633;
    *(uint8_t*)0x7fff001fedec = t634;
    *(uint8_t*)0x7fff001fedeb = t635;
    *(uint8_t*)0x7fff001fedea = t636;
    *(uint8_t*)0x7fff001fede9 = t637;
    *(uint64_t*)0x7fff001fede8 = v8914;

    // 0x180c2703e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8c774116278482b1;

    // 0x180c27048: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8962;

    // 0x180c2705b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8c774116278482b2;

    // 0x180c27068: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8994;

    // 0x180c2707d: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xb69ffa646126d69;

    // 0x180c27080: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180c27091: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xb69ffa646126d6a;

    // 0x180c270aa: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v9057;

    // 0x180c270ce: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9046;

    // 0x180c270e9: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xe6dd16e47062a746;

    // 0x180c270f0: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9148;

    // 0x180c27102: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xcb;
    *(uint8_t*)0x7fff001fed4e = 0x6e;
    *(uint8_t*)0x7fff001fed4d = 0xf8;
    *(uint8_t*)0x7fff001fed4c = 0xf6;
    *(uint8_t*)0x7fff001fed4b = 0x3b;
    *(uint8_t*)0x7fff001fed4a = 0xc;
    *(uint8_t*)0x7fff001fed49 = 0x2f;
    *(uint64_t*)0x7fff001fed48 = v9181;

    // 0x180c2710e: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t638;
    *(uint8_t*)0x7fff001fecae = t639;
    *(uint8_t*)0x7fff001fecad = t640;
    *(uint8_t*)0x7fff001fecac = t641;
    *(uint8_t*)0x7fff001fecab = t642;
    *(uint8_t*)0x7fff001fecaa = t643;
    *(uint8_t*)0x7fff001feca9 = t644;
    *(uint64_t*)0x7fff001feca8 = v9194;

    // 0x180c2711a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t645;
    *(uint8_t*)0x7fff001fedb6 = t646;
    *(uint8_t*)0x7fff001fedb5 = t647;
    *(uint8_t*)0x7fff001fedb4 = t648;
    *(uint8_t*)0x7fff001fedb3 = t649;
    *(uint8_t*)0x7fff001fedb2 = t650;
    *(uint8_t*)0x7fff001fedb1 = t651;
    *(uint64_t*)0x7fff001fedb0 = v9207;

    // 0x180c27126: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t652;
    *(uint8_t*)0x7fff001fedae = t653;
    *(uint8_t*)0x7fff001fedad = t654;
    *(uint8_t*)0x7fff001fedac = t655;
    *(uint8_t*)0x7fff001fedab = t656;
    *(uint8_t*)0x7fff001fedaa = t657;
    *(uint8_t*)0x7fff001feda9 = t658;
    *(uint64_t*)0x7fff001feda8 = v9220;

    // 0x180c27135: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t659;
    *(uint8_t*)0x7fff001feda6 = t660;
    *(uint8_t*)0x7fff001feda5 = t661;
    *(uint8_t*)0x7fff001feda4 = t662;
    *(uint8_t*)0x7fff001feda3 = t663;
    *(uint8_t*)0x7fff001feda2 = t664;
    *(uint8_t*)0x7fff001feda1 = t665;
    *(uint64_t*)0x7fff001feda0 = v9233;

    // 0x180c27154: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t666;
    *(uint8_t*)0x7fff001fed86 = t667;
    *(uint8_t*)0x7fff001fed85 = t668;
    *(uint8_t*)0x7fff001fed84 = t669;
    *(uint8_t*)0x7fff001fed83 = t670;
    *(uint8_t*)0x7fff001fed82 = t671;
    *(uint8_t*)0x7fff001fed81 = t672;
    *(uint64_t*)0x7fff001fed80 = v9250;

    // 0x180c27163: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t673;
    *(uint8_t*)0x7fff001fec8e = t674;
    *(uint8_t*)0x7fff001fec8d = t675;
    *(uint8_t*)0x7fff001fec8c = t676;
    *(uint8_t*)0x7fff001fec8b = t677;
    *(uint8_t*)0x7fff001fec8a = t678;
    *(uint8_t*)0x7fff001fec89 = t679;
    *(uint64_t*)0x7fff001fec88 = v9263;

    // 0x180c27172: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v9276;

    // 0x180c27181: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t680;
    *(uint8_t*)0x7fff001fec7e = t681;
    *(uint8_t*)0x7fff001fec7d = t682;
    *(uint8_t*)0x7fff001fec7c = t683;
    *(uint8_t*)0x7fff001fec7b = t684;
    *(uint8_t*)0x7fff001fec7a = t685;
    *(uint8_t*)0x7fff001fec79 = t686;
    *(uint64_t*)0x7fff001fec78 = v9289;

    // 0x180c27190: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t687;
    *(uint8_t*)0x7fff001fed56 = t688;
    *(uint8_t*)0x7fff001fed55 = t689;
    *(uint8_t*)0x7fff001fed54 = t690;
    *(uint8_t*)0x7fff001fed53 = t691;
    *(uint8_t*)0x7fff001fed52 = t692;
    *(uint8_t*)0x7fff001fed51 = t693;
    *(uint64_t*)0x7fff001fed50 = v9302;

    // 0x180c2719f: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v9315;

    // 0x180c271ae: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9328;

    // 0x180c271bd: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v9341;

    // 0x180c271cc: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t694;
    *(uint8_t*)0x7fff001fec5e = t695;
    *(uint8_t*)0x7fff001fec5d = t696;
    *(uint8_t*)0x7fff001fec5c = t697;
    *(uint8_t*)0x7fff001fec5b = t698;
    *(uint8_t*)0x7fff001fec5a = t699;
    *(uint8_t*)0x7fff001fec59 = t700;
    *(uint64_t*)0x7fff001fec58 = v9354;

    // 0x180c271db: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v9367;

    // 0x180c271ea: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v9380;

    // 0x180c2720c: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v9393;

    // 0x180c27219: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xc;

    // 0x180c27231: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27262: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9551;

    // 0x180c27286: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v8714;

    // 0x180c2729d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9606;

    // 0x180c272b4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xbb;
    *(uint8_t*)0x7fff001fedf6 = 0xce;
    *(uint8_t*)0x7fff001fedf5 = 0x80;
    *(uint8_t*)0x7fff001fedf4 = 0x8b;
    *(uint8_t*)0x7fff001fedf3 = 0x8;
    *(uint8_t*)0x7fff001fedf2 = 0xa8;
    *(uint8_t*)0x7fff001fedf1 = 0xc8;
    *(uint64_t*)0x7fff001fedf0 = v9566;

    // 0x180c272bb: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v9625;

    // 0x180c272d6: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v9686;

    // 0x180c272dd: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v9248;

    // 0x180c272fe: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9746;

    // 0x180c27317: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9775;

    // 0x180c2731e: mov r11d, edi
    *(bytes<0>*)<sym> = t701;

    // 0x180c27321: sub r11d, r14d
    *(bytes<0>*)<sym> = t702;

    // 0x180c27324: mov ecx, r14d
    *(bytes<0>*)<sym> = t703;

    // 0x180c2732a: neg ecx
    *(bytes<0>*)<sym> = t704;

    // 0x180c27331: and ecx, edx
    *(bytes<0>*)<sym> = t705;

    // 0x180c27333: and r11d, edx
    *(bytes<0>*)<sym> = t706;

    // 0x180c2733e: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t707;
    *(uint8_t*)0x7fff001fedd6 = t708;
    *(uint8_t*)0x7fff001fedd5 = t709;
    *(uint8_t*)0x7fff001fedd4 = t710;
    *(uint8_t*)0x7fff001fedd3 = t711;
    *(uint8_t*)0x7fff001fedd2 = t712;
    *(uint8_t*)0x7fff001fedd1 = t713;
    *(uint64_t*)0x7fff001fedd0 = v8910;

    // 0x180c27346: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t714;
    *(uint8_t*)0x7fff001fed76 = t715;
    *(uint8_t*)0x7fff001fed75 = t716;
    *(uint8_t*)0x7fff001fed74 = t717;
    *(uint8_t*)0x7fff001fed73 = t718;
    *(uint8_t*)0x7fff001fed72 = t719;
    *(uint8_t*)0x7fff001fed71 = t720;
    *(uint64_t*)0x7fff001fed70 = v9246;

    // 0x180c27353: cmp ecx, r11d
    *(bytes<0>*)<sym> = t721;

    // 0x180c2735d: test ecx, ecx
    *(bytes<0>*)<sym> = v9824;

    // 0x180c27363: add r13d, esi
    *(bytes<0>*)<sym> = t722;

    // 0x180c27369: sub ecx, r14d
    *(bytes<0>*)<sym> = t723;

    // 0x180c2736c: sub ecx, r15d
    *(bytes<0>*)<sym> = t724;

    // 0x180c27378: and edx, ebx
    *(bytes<0>*)<sym> = t725;

    // 0x180c27385: add r14d, r15d
    *(bytes<0>*)<sym> = t726;

    // 0x180c27388: neg r14d
    *(bytes<0>*)<sym> = t727;

    // 0x180c2738b: and r14d, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x180c27390: cmp r14d, edx
    *(bytes<0>*)<sym> = t729;

    // 0x180c273a1: mov qword ptr [r8 + rbx], rdx
    *(uint8_t*)0x7fff001fec47 = t730;
    *(uint8_t*)0x7fff001fec46 = t731;
    *(uint8_t*)0x7fff001fec45 = t732;
    *(uint8_t*)0x7fff001fec44 = t733;
    *(uint8_t*)0x7fff001fec43 = t734;
    *(uint8_t*)0x7fff001fec42 = t735;
    *(uint8_t*)0x7fff001fec41 = t736;
    *(uint64_t*)0x7fff001fec40 = v10025;

    // 0x180c273a8: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t737;

    // 0x180c273b3: and r8d, esi
    *(bytes<0>*)<sym> = t738;

    // 0x180c273b6: or r8d, eax
    *(bytes<0>*)<sym> = t739;

    // 0x180c273bd: test r14d, r14d
    *(bytes<0>*)<sym> = v10000;

    // 0x180c273c6: and edx, r15d
    *(bytes<0>*)<sym> = t740;

    // 0x180c273c9: or edx, eax
    *(bytes<0>*)<sym> = t741;

    // 0x180c273cb: add edx, ecx
    *(bytes<0>*)<sym> = t742;

    // 0x180c273cd: add r8d, edi
    *(bytes<0>*)<sym> = t743;

    // 0x180c273d0: sub r8d, edx
    *(bytes<0>*)<sym> = t744;

    // 0x180c2741a: mov qword ptr [rcx + r9], rdi
    *(uint64_t*)0x7fff001fec40 = v10205;

    // 0x180c27460: cmp rax, rcx
    *(bytes<0>*)<sym> = t745;

    // 0x180c27466: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10304;

    // 0x180c27470: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t746;
    *(uint8_t*)0x7fff001fee2d = t746;

    // 0x180c27480: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t747;
    *(uint8_t*)0x7fff001fee26 = t748;
    *(uint8_t*)0x7fff001fee25 = t749;
    *(uint8_t*)0x7fff001fee24 = t750;
    *(uint8_t*)0x7fff001fee23 = t751;
    *(uint8_t*)0x7fff001fee22 = t752;
    *(uint8_t*)0x7fff001fee21 = t753;
    *(uint64_t*)0x7fff001fee20 = v10156;

    // 0x180c274b4: cmp rsi, rax
    *(bytes<0>*)<sym> = t754;

    // 0x180c274ba: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10416;

    // 0x180c274c7: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10429;

    // 0x180c274f7: mov eax, edi
    *(bytes<0>*)<sym> = t755;

    // 0x180c2750a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t756;

    // 0x180c27510: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10527;

    // 0x180c2751f: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = t757;

    // 0x180c27525: movzx edx, al
    *(bytes<0>*)<sym> = t758;
    *(bytes<0>*)<sym> = t759;

    // 0x180c27528: and edx, ecx
    *(bytes<0>*)<sym> = t760;

    // 0x180c27539: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t761;
    *(uint8_t*)0x7fff001fee16 = t762;
    *(uint8_t*)0x7fff001fee15 = t763;
    *(uint8_t*)0x7fff001fee14 = t764;
    *(uint8_t*)0x7fff001fee13 = t765;
    *(uint8_t*)0x7fff001fee12 = t766;
    *(uint8_t*)0x7fff001fee11 = t767;
    *(uint64_t*)0x7fff001fee10 = v10556;

    // 0x180c275a2: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t768;
    *(uint8_t*)0x7fff001fee1e = t769;
    *(uint8_t*)0x7fff001fee1d = t770;
    *(uint8_t*)0x7fff001fee1c = t771;
    *(uint8_t*)0x7fff001fee1b = t772;
    *(uint8_t*)0x7fff001fee1a = t773;
    *(uint8_t*)0x7fff001fee19 = t774;
    *(uint64_t*)0x7fff001fee18 = v10723;

    // 0x180c275d7: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v10807;

    // 0x180c275e8: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10831;

    // 0x180c275f9: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27600: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27632: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10829;

    // 0x180c2763d: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10961;

    // 0x180c2764b: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10981;

    // 0x180c2765e: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2766c: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2767a: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27687: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27797: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t775;
    *(uint8_t*)0x7fff001fecfe = t776;
    *(uint8_t*)0x7fff001fecfd = t777;
    *(uint8_t*)0x7fff001fecfc = t778;
    *(uint8_t*)0x7fff001fecfb = t779;
    *(uint8_t*)0x7fff001fecfa = t780;
    *(uint8_t*)0x7fff001fecf9 = t781;
    *(uint64_t*)0x7fff001fecf8 = v11260;

    // 0x180c277dd: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t782;
    *(uint8_t*)0x7fff001fecb6 = t783;
    *(uint8_t*)0x7fff001fecb5 = t784;
    *(uint8_t*)0x7fff001fecb4 = t785;
    *(uint8_t*)0x7fff001fecb3 = t786;
    *(uint8_t*)0x7fff001fecb2 = t787;
    *(uint8_t*)0x7fff001fecb1 = t788;
    *(uint64_t*)0x7fff001fecb0 = v11505;

    // 0x180c27832: cmp r14, rax
    *(bytes<0>*)<sym> = t789;

    // 0x180c2783d: and eax, ebx
    *(bytes<0>*)<sym> = t790;

    // 0x180c2783f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t791;
    *(uint8_t*)0x7fff001fedfe = t792;
    *(uint8_t*)0x7fff001fedfd = t793;
    *(uint8_t*)0x7fff001fedfc = t794;
    *(uint8_t*)0x7fff001fedfb = t795;
    *(uint8_t*)0x7fff001fedfa = t796;
    *(uint8_t*)0x7fff001fedf9 = t797;
    *(uint64_t*)0x7fff001fedf8 = v11622;

    // 0x180c27856: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11650;

    // 0x180c2789e: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t798;
    *(uint8_t*)0x7fff001fecbe = t799;
    *(uint8_t*)0x7fff001fecbd = t800;
    *(uint8_t*)0x7fff001fecbc = t801;
    *(uint8_t*)0x7fff001fecbb = t802;
    *(uint8_t*)0x7fff001fecba = t803;
    *(uint8_t*)0x7fff001fecb9 = t804;
    *(uint64_t*)0x7fff001fecb8 = v11741;

    // 0x180c27914: and r12d, ebx
    *(bytes<0>*)<sym> = t805;

    // 0x180c27917: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t806;
    *(uint8_t*)0x7fff001fee16 = t807;
    *(uint8_t*)0x7fff001fee15 = t808;
    *(uint8_t*)0x7fff001fee14 = t809;
    *(uint8_t*)0x7fff001fee13 = t810;
    *(uint8_t*)0x7fff001fee12 = t811;
    *(uint8_t*)0x7fff001fee11 = t812;
    *(uint64_t*)0x7fff001fee10 = v11884;

    // 0x180c2791f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t813;
    *(uint8_t*)0x7fff001fede6 = t814;
    *(uint8_t*)0x7fff001fede5 = t815;
    *(uint8_t*)0x7fff001fede4 = t816;
    *(uint8_t*)0x7fff001fede3 = t817;
    *(uint8_t*)0x7fff001fede2 = t818;
    *(uint8_t*)0x7fff001fede1 = t819;
    *(uint64_t*)0x7fff001fede0 = v11902;

    // 0x180c27947: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11948;

    // 0x180c2794f: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t820;
    *(uint8_t*)0x7fff001fee26 = t821;
    *(uint8_t*)0x7fff001fee25 = t822;
    *(uint8_t*)0x7fff001fee24 = t823;
    *(uint8_t*)0x7fff001fee23 = t824;
    *(uint8_t*)0x7fff001fee22 = t825;
    *(uint8_t*)0x7fff001fee21 = t826;
    *(uint64_t*)0x7fff001fee20 = v11961;

    // 0x180c27963: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x3a;
    *(uint8_t*)0x7fff001fed06 = 0x1f;
    *(uint8_t*)0x7fff001fed05 = 0x46;
    *(uint8_t*)0x7fff001fed04 = 0x3;
    *(uint8_t*)0x7fff001fed03 = 0xc6;
    *(uint8_t*)0x7fff001fed02 = 0xda;
    *(uint8_t*)0x7fff001fed01 = 0x3e;
    *(uint64_t*)0x7fff001fed00 = v11985;

    // 0x180c2796d: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180c279b1: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xdd;
    *(uint8_t*)0x7fff001fed0e = 0x2e;
    *(uint8_t*)0x7fff001fed0d = 0x1e;
    *(uint8_t*)0x7fff001fed0c = 0xe6;
    *(uint8_t*)0x7fff001fed0b = 0x35;
    *(uint8_t*)0x7fff001fed0a = 0x2e;
    *(uint8_t*)0x7fff001fed09 = 0xf3;
    *(uint64_t*)0x7fff001fed08 = v12078;

    // 0x180c279be: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12096;

    // 0x180c279fb: mov qword ptr [rcx + r9], rdi
    *(uint64_t*)0x7fff001fec40 = v11164;

    // 0x180c27a06: mov edi, edx
    *(bytes<0>*)<sym> = t827;

    // 0x180c27a20: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xe3;
    *(uint8_t*)0x7fff001fed16 = 0x7f;
    *(uint8_t*)0x7fff001fed15 = 0x2;
    *(uint8_t*)0x7fff001fed14 = 0x6;
    *(uint8_t*)0x7fff001fed13 = 0xa6;
    *(uint8_t*)0x7fff001fed12 = 0x82;
    *(uint8_t*)0x7fff001fed11 = 0xc6;
    *(uint64_t*)0x7fff001fed10 = v12212;

    // 0x180c27a2c: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x180c27a68: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001fec47 = t828;
    *(uint8_t*)0x7fff001fec46 = t829;
    *(uint8_t*)0x7fff001fec45 = t830;
    *(uint8_t*)0x7fff001fec44 = t831;
    *(uint8_t*)0x7fff001fec43 = t832;
    *(uint8_t*)0x7fff001fec42 = t833;
    *(uint8_t*)0x7fff001fec41 = t834;
    *(uint64_t*)0x7fff001fec40 = v12283;

    // 0x180c27a76: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x77;
    *(uint8_t*)0x7fff001fecc6 = 0xb8;
    *(uint8_t*)0x7fff001fecc5 = 0xe6;
    *(uint8_t*)0x7fff001fecc4 = 0x81;
    *(uint8_t*)0x7fff001fecc3 = 0x9c;
    *(uint8_t*)0x7fff001fecc2 = 0x86;
    *(uint8_t*)0x7fff001fecc1 = 0x1e;
    *(uint64_t*)0x7fff001fecc0 = v12307;

    // 0x180c27aa4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12367;

    // 0x180c27bfc: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t835;
    *(uint8_t*)0x7fff001fecee = t836;
    *(uint8_t*)0x7fff001feced = t837;
    *(uint8_t*)0x7fff001fecec = t838;
    *(uint8_t*)0x7fff001feceb = t839;
    *(uint8_t*)0x7fff001fecea = t840;
    *(uint8_t*)0x7fff001fece9 = t841;
    *(uint64_t*)0x7fff001fece8 = v12763;

    // 0x180c27c3d: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12865;

    // 0x180c27c54: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t842;
    *(uint8_t*)0x7fff001fede6 = t843;
    *(uint8_t*)0x7fff001fede5 = t844;
    *(uint8_t*)0x7fff001fede4 = t845;
    *(uint8_t*)0x7fff001fede3 = t846;
    *(uint8_t*)0x7fff001fede2 = t847;
    *(uint8_t*)0x7fff001fede1 = t848;
    *(uint64_t*)0x7fff001fede0 = v12899;

    // 0x180c27d16: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13094;

    // 0x180c27d26: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13119;

    // 0x180c27d3e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13154;

    // 0x180c27d5d: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13202;

    // 0x180c27d6a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13227;

    // 0x180c27d71: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v13245;

    // 0x180c27d7c: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t849;
    *(uint8_t*)0x7fff001fed3e = t850;
    *(uint8_t*)0x7fff001fed3d = t851;
    *(uint8_t*)0x7fff001fed3c = t852;
    *(uint8_t*)0x7fff001fed3b = t853;
    *(uint8_t*)0x7fff001fed3a = t854;
    *(uint8_t*)0x7fff001fed39 = t855;
    *(uint64_t*)0x7fff001fed38 = v13267;

    // 0x180c27dc5: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t856;
    *(uint8_t*)0x7fff001fedb6 = t857;
    *(uint8_t*)0x7fff001fedb5 = t858;
    *(uint8_t*)0x7fff001fedb4 = t859;
    *(uint8_t*)0x7fff001fedb3 = t860;
    *(uint8_t*)0x7fff001fedb2 = t861;
    *(uint8_t*)0x7fff001fedb1 = t862;
    *(uint64_t*)0x7fff001fedb0 = v13347;

    // 0x180c27dde: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13382;

    // 0x180c27de9: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13401;

    // 0x180c27e43: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27e4a: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27e8b: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27e94: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27eaf: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c27f7b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t863;
    *(uint8_t*)0x7fff001fee46 = t864;
    *(uint8_t*)0x7fff001fee45 = t865;
    *(uint8_t*)0x7fff001fee44 = t866;
    *(uint8_t*)0x7fff001fee43 = t867;
    *(uint8_t*)0x7fff001fee42 = t868;
    *(uint8_t*)0x7fff001fee41 = t869;
    *(uint64_t*)0x7fff001fee40 = v13917;

    // 0x180c27f86: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t870;
    *(uint8_t*)0x7fff001fee4e = t871;
    *(uint8_t*)0x7fff001fee4d = t872;
    *(uint8_t*)0x7fff001fee4c = t873;
    *(uint8_t*)0x7fff001fee4b = t874;
    *(uint8_t*)0x7fff001fee4a = t875;
    *(uint8_t*)0x7fff001fee49 = t876;
    *(uint64_t*)0x7fff001fee48 = v13930;

    // 0x180c27f8b: mov qword ptr [r12 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x6;
    *(uint8_t*)0x7fff001fee7c = 0x8e;
    *(uint8_t*)0x7fff001fee7b = 0x88;
    *(uint8_t*)0x7fff001fee7a = 0x68;
    *(uint8_t*)0x7fff001fee79 = 0xd7;
    *(uint64_t*)0x7fff001fee78 = v13329;

    // 0x180c27f94: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t877;
    *(uint8_t*)0x7fff001feebe = t878;
    *(uint8_t*)0x7fff001feebd = t879;
    *(uint8_t*)0x7fff001feebc = t880;
    *(uint8_t*)0x7fff001feebb = t881;
    *(uint8_t*)0x7fff001feeba = t882;
    *(uint8_t*)0x7fff001feeb9 = t883;
    *(uint64_t*)0x7fff001feeb8 = v13954;

    // 0x180c27fa0: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v13967;

    // 0x180c27fa8: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t884;
    *(uint8_t*)0x7fff001feee6 = t885;
    *(uint8_t*)0x7fff001feee5 = t886;
    *(uint8_t*)0x7fff001feee4 = t887;
    *(uint8_t*)0x7fff001feee3 = t888;
    *(uint8_t*)0x7fff001feee2 = t889;
    *(uint8_t*)0x7fff001feee1 = t890;
    *(uint64_t*)0x7fff001feee0 = v13891;

    // 0x180c27fe8: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t891;
    *(uint8_t*)0x7fff001feefe = t892;
    *(uint8_t*)0x7fff001feefd = t893;
    *(uint8_t*)0x7fff001feefc = t894;
    *(uint8_t*)0x7fff001feefb = t895;
    *(uint8_t*)0x7fff001feefa = t896;
    *(uint8_t*)0x7fff001feef9 = t897;
    *(uint64_t*)0x7fff001feef8 = v14034;

    // 0x180c28030: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x19;
    *(uint8_t*)0x7fff001fef09 = 0x56;
    *(uint64_t*)0x7fff001fef08 = v14094;

    // 0x180c2808c: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t898;
    *(uint8_t*)0x7fff001fef36 = t899;
    *(uint8_t*)0x7fff001fef35 = t900;
    *(uint8_t*)0x7fff001fef34 = t901;
    *(uint8_t*)0x7fff001fef33 = t902;
    *(uint8_t*)0x7fff001fef32 = t903;
    *(uint8_t*)0x7fff001fef31 = t904;
    *(uint64_t*)0x7fff001fef30 = v14181;

    // 0x180c280d6: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t905;
    *(uint8_t*)0x7fff001fef3e = t906;
    *(uint8_t*)0x7fff001fef3d = t907;
    *(uint8_t*)0x7fff001fef3c = t908;
    *(uint8_t*)0x7fff001fef3b = t909;
    *(uint8_t*)0x7fff001fef3a = t910;
    *(uint8_t*)0x7fff001fef39 = t911;
    *(uint64_t*)0x7fff001fef38 = v14260;

    // 0x180c2813b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t912;
    *(uint8_t*)0x7fff001fee26 = t913;
    *(uint8_t*)0x7fff001fee25 = t914;
    *(uint8_t*)0x7fff001fee24 = t915;
    *(uint8_t*)0x7fff001fee23 = t916;
    *(uint8_t*)0x7fff001fee22 = t917;
    *(uint8_t*)0x7fff001fee21 = t918;
    *(uint64_t*)0x7fff001fee20 = v14352;

    // 0x180c281ac: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t919;
    *(uint8_t*)0x7fff001fef66 = t920;
    *(uint8_t*)0x7fff001fef65 = t921;
    *(uint8_t*)0x7fff001fef64 = t922;
    *(uint8_t*)0x7fff001fef63 = t923;
    *(uint8_t*)0x7fff001fef62 = t924;
    *(uint8_t*)0x7fff001fef61 = t925;
    *(uint64_t*)0x7fff001fef60 = v14374;

    // 0x180c281d4: mov ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t757;

    // 0x180c281e6: movzx eax, al
    *(bytes<0>*)<sym> = t926;
    *(bytes<0>*)<sym> = t927;

    // 0x180c281f0: and edx, eax
    *(bytes<0>*)<sym> = t928;

    // 0x180c28263: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t929;
    *(uint8_t*)0x7fff001fef7e = t930;
    *(uint8_t*)0x7fff001fef7d = t931;
    *(uint8_t*)0x7fff001fef7c = t932;
    *(uint8_t*)0x7fff001fef7b = t933;
    *(uint8_t*)0x7fff001fef7a = t934;
    *(uint8_t*)0x7fff001fef79 = t935;
    *(uint64_t*)0x7fff001fef78 = v14435;

    // 0x180c2826b: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t936;
    *(uint8_t*)0x7fff001fef9e = t937;
    *(uint8_t*)0x7fff001fef9d = t938;
    *(uint8_t*)0x7fff001fef9c = t939;
    *(uint8_t*)0x7fff001fef9b = t940;
    *(uint8_t*)0x7fff001fef9a = t941;
    *(uint8_t*)0x7fff001fef99 = t942;
    *(uint64_t*)0x7fff001fef98 = v14691;

    // 0x180c28273: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t943;
    *(uint8_t*)0x7fff001fef96 = t944;
    *(uint8_t*)0x7fff001fef95 = t945;
    *(uint8_t*)0x7fff001fef94 = t946;
    *(uint8_t*)0x7fff001fef93 = t947;
    *(uint8_t*)0x7fff001fef92 = t948;
    *(uint8_t*)0x7fff001fef91 = t949;
    *(uint64_t*)0x7fff001fef90 = v14681;

    // 0x180c28291: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14748;

    // 0x180c282fb: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t950;
    *(uint8_t*)0x7fff001fefbe = t951;
    *(uint8_t*)0x7fff001fefbd = t952;
    *(uint8_t*)0x7fff001fefbc = t953;
    *(uint8_t*)0x7fff001fefbb = t954;
    *(uint8_t*)0x7fff001fefba = t955;
    *(uint8_t*)0x7fff001fefb9 = t956;
    *(uint64_t*)0x7fff001fefb8 = v14844;

    // 0x180c2831f: movzx eax, al
    *(bytes<0>*)<sym> = t957;
    *(bytes<0>*)<sym> = t958;

    // 0x180c2838e: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v14999;

    // 0x180c28396: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v14980;

    // 0x180c2844f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t959;
    *(uint8_t*)0x7fff001fefde = t960;
    *(uint8_t*)0x7fff001fefdd = t961;
    *(uint8_t*)0x7fff001fefdc = t962;
    *(uint8_t*)0x7fff001fefdb = t963;
    *(uint8_t*)0x7fff001fefda = t964;
    *(uint8_t*)0x7fff001fefd9 = t965;
    *(uint64_t*)0x7fff001fefd8 = v15210;

    // 0x180c28486: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0x61;
    *(uint64_t*)0x7fff001fefe0 = v15263;

    // 0x1803ea74d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1803ea752;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    *(bytes<0>*)<sym> = t966;

    // 0x1803ea75a: call qword ptr [rax + 0x110]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x1803ea760;

    // 0xbde: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
