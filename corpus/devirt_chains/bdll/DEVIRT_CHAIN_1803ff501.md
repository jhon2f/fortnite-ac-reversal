# Devirtualized pseudocode — chain bdll_1803ff501

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ff501` |
| seed | `0xe1519f8d0fe1650a` |
| insns_emulated | `4000` |
| expected_insns | `2379` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db68127b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2286 |
| raw mem_writes | 5079 |
| stmts after lifting | 4469 |
| constant-only writes before fold | 2407 |
| constant-only writes after fold  | 2407 |
| byte-stores coalesced | 218 |
| stmts killed by DCE | 1799 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db68127d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3492)
    t2 = concat(extract<63:8>(v3493), extract<7:0>(v3249))
    t3 = (v3786 * v3091)
    t4 = (v5215 ^ v5211)
    t5 = (v5217 * v5211)
    t6 = (v5228 >> 0x3c)
    t7 = (v5237 >> 0x20)
    t8 = (v5239 >> (zext<64>(extract<7:0>(v5230)) & 0x3f))
    t9 = (v5246 ^ v5224)
   t10 = (v5263 * v5211)
   t11 = (v5276 ^ v5274)
   t12 = (v5280 * v5274)
   t13 = (v5291 >> 0x3c)
   t14 = (v5300 >> 0x20)
   t15 = (v5302 >> (zext<64>(extract<7:0>(v5293)) & 0x3f))
   t16 = (v5309 ^ v5287)
   t17 = (v5316 * v5274)
   t18 = (v5270 ^ v5323)
   t19 = (v5422 ^ v5420)
   t20 = (v5424 * v5420)
   t21 = (v5435 >> 0x3c)
   t22 = (v5444 >> 0x20)
   t23 = (v5446 >> (zext<64>(extract<7:0>(v5437)) & 0x3f))
   t24 = (v5453 ^ v5431)
   t25 = (v5460 * v5420)
   t26 = (v5467 ^ v5323)
   t27 = concat(0x0, ((v5486 == 1) ? 0x1 : 0x0))
   t28 = (v5492 ^ v5490)
   t29 = (v5496 * v5490)
   t30 = (v5507 >> 0x3c)
   t31 = (v5516 >> 0x20)
   t32 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
   t33 = (v5525 ^ v5503)
   t34 = (v5532 * v5490)
   t35 = (v5539 ^ v5323)
   t36 = concat(extract<63:8>(v5278), ((v5558 == 1) ? 0x1 : 0x0))
   t37 = (v5581 ^ v5579)
   t38 = (v5583 * v5579)
   t39 = (v5594 >> 0x3c)
   t40 = (v5603 >> 0x20)
   t41 = (v5605 >> (zext<64>(extract<7:0>(v5596)) & 0x3f))
   t42 = (v5612 ^ v5590)
   t43 = (v5634 * v5579)
   t44 = (v5641 ^ v5323)
   t45 = (v5645 - v4793)
   t46 = (v5695 + v5687)
   t47 = zext<?>(v5721)
   t48 = concat(0x0, ((v5414 == 1) ? 0x1 : 0x0))
   t49 = concat(extract<63:8>(v5722), (((v5486 == 1) ? 0x1 : 0x0) & ((v5414 == 1) ? 0x1 : 0x0)))
   t50 = concat(extract<63:8>(v5722), ((((v5486 == 1) ? 0x1 : 0x0) & ((v5414 == 1) ? 0x1 : 0x0)) & ((v5558 == 1) ? 0x1 : 0x0)))
   t51 = zext<?>(v5741)
   t52 = concat(extract<63:8>(v5278), (((v5558 == 1) ? 0x1 : 0x0) & ((v5486 == 1) ? 0x1 : 0x0)))
   t53 = concat(extract<63:8>(v5278), ((((v5558 == 1) ? 0x1 : 0x0) & ((v5486 == 1) ? 0x1 : 0x0)) & ((v5414 == 1) ? 0x1 : 0x0)))
   t54 = zext<?>(v5791)
   t55 = (v6023 * v6025)
   t56 = (v6052 * v6050)
   t57 = (v6054 + v6027)
   t58 = (v6046 * v6021)
   t59 = (v6070 * v6025)
   t60 = (v6072 + v6066)
   t61 = (v6106 * v6050)
   t62 = (v6112 * v6025)
   t63 = (v6123 * v6025)
   t64 = (v6108 + v6098)
   t65 = (v6137 + v6098)
   t66 = (v6125 + v6098)
   t67 = (v6258 * v6260)
   t68 = (v6317 * v6319)
   t69 = (v6321 + v6262)
   t70 = (v6313 * v6256)
   t71 = (v6260 * v6319)
   t72 = (v6341 + v6333)
   t73 = (v6337 + v6333)
   t74 = (v6406 * v6408)
   t75 = (v6422 * v6416)
   t76 = (v6424 + v6410)
   t77 = (v6416 * v6404)
   t78 = (v6420 * v6408)
   t79 = (v6448 + v6440)
   t80 = (v6466 + v6464)
   t81 = (v6476 * v6408)
   t82 = (v6468 + v6436)
   t83 = (v6478 + v6436)
   t84 = (v6607 & 0xffffffffffffff00)
   t85 = (v6624 * v6616)
   t86 = (v6626 + v6605)
   t87 = (v6638 * v6616)
   t88 = (v6644 * v6616)
   t89 = (v6640 + v6661)
   t90 = (v6646 - v6661)
   t91 = (v6630 - v6661)
   t92 = (v6771 * v6773)
   t93 = (v6775 + v6767)
   t94 = (v6767 + v6773)
   t95 = (v6779 + v6795)
   t96 = (v6809 + v6795)
   t97 = (v6837 - v6827)
   t98 = (v6853 + v6845)
   t99 = (v6817 - v6827)
  t100 = (v6893 + v6827)
  t101 = (v6917 + v6909)
  t102 = (v6948 * v6950)
  t103 = (v6964 * v6958)
  t104 = (v6966 + v6952)
  t105 = (v6958 * v6946)
  t106 = (v6962 * v6950)
  t107 = (v6986 * v6950)
  t108 = (v6982 + v5621)
  t109 = (v6992 + v6978)
  t110 = (v6988 + v6978)
  t111 = (v7061 * v7063)
  t112 = (v7090 - v7086)
  t113 = (v7408 * v7410)
  t114 = (v7444 * v7442)
  t115 = -(v7486)
  t116 = (v7468 + v7490)
  t117 = (v7519 * v7410)
  t118 = (v7526 + v7490)
  t119 = (v7550 * v7410)
  t120 = (v7552 + v7490)
  t121 = (v7486 + v7428)
  t122 = (v7627 * v7629)
  t123 = (v7643 * v7639)
  t124 = (v7645 + v7631)
  t125 = (v7657 * v7639)
  t126 = (v7665 * v7629)
  t127 = (v7667 + v7659)
  t128 = (v7663 * v7629)
  t129 = (v7692 + v5621)
  t130 = (v7704 * v7629)
  t131 = (v7696 + v7710)
  t132 = (v7706 + v7710)
  t133 = (v8151 * v8153)
  t134 = (v8187 * v8153)
  t135 = (v8153 * v8185)
  t136 = (v8193 + v3761)
  t137 = (v8171 + v8223)
  t138 = (v8213 - v8223)
  t139 = (v8205 - v8223)
  t140 = (v8479 - v8419)
  t141 = (v8507 + v8505)
  t142 = zext<?>(v9523)
  t143 = concat(extract<63:8>(v9524), extract<7:0>(v9280))
  t144 = concat(0x0, zext<16>(extract<7:0>(v9280)))
  t145 = concat(extract<63:8>(v9547), extract<7:0>(v9280))
  t146 = (v9817 * v9122)
  t147 = (v11246 ^ v11242)
  t148 = (v11248 * v11242)
  t149 = (v11259 >> 0x3c)
  t150 = (v11268 >> 0x20)
  t151 = (v11270 >> (zext<64>(extract<7:0>(v11261)) & 0x3f))
  t152 = (v11277 ^ v11255)
  t153 = (v11294 * v11242)
  t154 = (v11307 ^ v11305)
  t155 = (v11311 * v11305)
  t156 = (v11322 >> 0x3c)
  t157 = (v11331 >> 0x20)
  t158 = (v11333 >> (zext<64>(extract<7:0>(v11324)) & 0x3f))
  t159 = (v11340 ^ v11318)
  t160 = (v11347 * v11305)
  t161 = (v11301 ^ v11354)
  t162 = (v11453 ^ v11451)
  t163 = (v11455 * v11451)
  t164 = (v11466 >> 0x3c)
  t165 = (v11475 >> 0x20)
  t166 = (v11477 >> (zext<64>(extract<7:0>(v11468)) & 0x3f))
  t167 = (v11484 ^ v11462)
  t168 = (v11491 * v11451)
  t169 = (v11498 ^ v11354)
  t170 = concat(0x0, ((v11517 == 1) ? 0x1 : 0x0))
  t171 = (v11523 ^ v11521)
  t172 = (v11527 * v11521)
  t173 = (v11538 >> 0x3c)
  t174 = (v11547 >> 0x20)
  t175 = (v11549 >> (zext<64>(extract<7:0>(v11540)) & 0x3f))
  t176 = (v11556 ^ v11534)
  t177 = (v11563 * v11521)
  t178 = (v11570 ^ v11354)
  t179 = concat(extract<63:8>(v11309), ((v11589 == 1) ? 0x1 : 0x0))
  t180 = (v11612 ^ v11610)
  t181 = (v11614 * v11610)
  t182 = (v11625 >> 0x3c)
  t183 = (v11634 >> 0x20)
  t184 = (v11636 >> (zext<64>(extract<7:0>(v11627)) & 0x3f))
  t185 = (v11643 ^ v11621)
  t186 = (v11665 * v11610)
  t187 = (v11672 ^ v11354)
  t188 = (v11676 - v10824)
  t189 = (v11694 - v10943)
  t190 = (v11710 - v11426)
  t191 = (v11726 + v11718)
  t192 = zext<?>(v11752)
  t193 = concat(0x33e3df6077c234, ((v11445 == 1) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v11753), (((v11517 == 1) ? 0x1 : 0x0) & ((v11445 == 1) ? 0x1 : 0x0)))
  t195 = concat(extract<63:8>(v11753), ((((v11517 == 1) ? 0x1 : 0x0) & ((v11445 == 1) ? 0x1 : 0x0)) & ((v11589 == 1) ? 0x1 : 0x0)))
  t196 = zext<?>(v11772)
  t197 = zext<?>(v11777)
  t198 = (v11728 * v11778)
  t199 = (v11744 + v11796)
  t200 = concat(extract<63:8>(v11309), (((v11589 == 1) ? 0x1 : 0x0) & ((v11517 == 1) ? 0x1 : 0x0)))
  t201 = concat(extract<63:8>(v11309), ((((v11589 == 1) ? 0x1 : 0x0) & ((v11517 == 1) ? 0x1 : 0x0)) & ((v11445 == 1) ? 0x1 : 0x0)))
  t202 = zext<?>(v11823)
  t203 = zext<?>(v11826)
  t204 = (v11885 | v11827)
  t205 = (v11917 * v11899)
  t206 = (v11899 * v11923)
  t207 = extract<127:64>((zext<?>(v11899) * 0x952b54ac97c28f32))
  t208 = (v11926 | v11919)
  t209 = (v11925 + v11937)
  t210 = ((v11947 + v11930) + zext<?>(v11941))
  t211 = (v11990 + v11800)
  t212 = (v11992 + 0x425ff)
  t213 = (v12056 * v12058)
  t214 = (v12085 * v12083)
  t215 = (v12087 + v12060)
  t216 = (v12079 * v12054)
  t217 = (v12103 * v12058)
  t218 = (v12105 + v12099)
  t219 = (v12091 + v12119)
  t220 = (v12099 - v12119)
  t221 = (v12139 * v12083)
  t222 = (v12145 * v12058)
  t223 = (v12156 * v12058)
  t224 = (v12141 + v12131)
  t225 = (v12170 + v12131)
  t226 = (v12158 + v12131)
  t227 = (v12200 + v12226)
  t228 = (v12216 - v12226)
  t229 = (v12238 * v12246)
  t230 = (v12248 + v12230)
  t231 = (v12291 * v12293)
  t232 = (v12350 * v12352)
  t233 = (v12354 + v12295)
  t234 = (v12346 * v12289)
  t235 = (v12293 * v12352)
  t236 = (v12374 + v12366)
  t237 = (v12370 + v12366)
  t238 = (v12358 + v12392)
  t239 = (v12384 - v12392)
  t240 = (v12404 * v12246)
  t241 = (v12412 + v12396)
  t242 = (v12439 * v12441)
  t243 = (v12455 * v12449)
  t244 = (v12457 + v12443)
  t245 = (v12449 * v12437)
  t246 = (v12453 * v12441)
  t247 = (v12481 + v12473)
  t248 = (v12499 + v12497)
  t249 = (v12509 * v12441)
  t250 = (v12501 + v12469)
  t251 = (v12511 + v12469)
  t252 = (v12461 + v12533)
  t253 = (v12523 - v12533)
  t254 = (v12545 * v12416)
  t255 = (v12555 + v12537)
  t256 = (v12596 | v12553)
  t257 = (v12607 * v12598)
  t258 = (v12613 + v12609)
  t259 = (v12640 & 0xffffffffffffff00)
  t260 = (v12642 + v9321)
  t261 = (v12657 * v12649)
  t262 = (v12659 + v12638)
  t263 = (v12671 * v12649)
  t264 = (v12677 * v12649)
  t265 = (v12673 + v12694)
  t266 = (v12679 - v12694)
  t267 = (v12663 - v12694)
  t268 = (v12698 + v12724)
  t269 = (v12714 - v12724)
  t270 = (v12744 | v12587)
  t271 = (v12736 * v12766)
  t272 = (v12773 + v12728)
  t273 = (v12804 * v12806)
  t274 = (v12808 + v12800)
  t275 = (v12800 + v12806)
  t276 = (v12812 + v12828)
  t277 = (v12842 + v12828)
  t278 = (v12870 - v12860)
  t279 = (v12886 + v12878)
  t280 = (v12850 - v12860)
  t281 = (v12900 - v12896)
  t282 = (v12908 * v12766)
  t283 = (v12926 + v12860)
  t284 = (v12934 + v12896)
  t285 = (v12950 + v12942)
  t286 = (v12952 + v12916)
  t287 = (v12981 * v12983)
  t288 = (v12997 * v12991)
  t289 = (v12999 + v12985)
  t290 = (v12991 * v12979)
  t291 = (v12995 * v12983)
  t292 = (v13019 * v12983)
  t293 = (v13025 + v13011)
  t294 = (v13021 + v13011)
  t295 = (v13003 + v13051)
  t296 = (v13041 - v13051)
  t297 = (v13063 * v12605)
  t298 = (v13071 + v13055)
  t299 = (v13094 * v13096)
  t300 = (v13096 - v13102)
  t301 = (v13098 - v13102)
  t302 = (v13123 - v13119)
  t303 = (v13131 * v12605)
  t304 = (v13139 + v13119)
  t305 = (v13143 + v13102)
  t306 = (v13390 * v12605)
  t307 = (v13441 * v13443)
  t308 = (v13477 * v13475)
  t309 = -(v13519)
  t310 = (v13501 + v13523)
  t311 = (v13552 * v13443)
  t312 = (v13559 + v13523)
  t313 = (v13583 * v13443)
  t314 = (v13585 + v13523)
  t315 = (v13597 - v13579)
  t316 = (v13605 * v12746)
  t317 = (v13519 + v13461)
  t318 = (v13625 + v13579)
  t319 = (v13633 + v13613)
  t320 = (v13660 * v13662)
  t321 = (v13676 * v13672)
  t322 = (v13678 + v13664)
  t323 = (v13690 * v13672)
  t324 = (v13698 * v13662)
  t325 = (v13700 + v13692)
  t326 = (v13696 * v13662)
  t327 = (v13737 * v13662)
  t328 = (v13692 - v13721)
  t329 = (v13729 + v13743)
  t330 = (v13739 + v13743)
  t331 = (v13721 + v13682)
  t332 = (v13759 - v13777)
  t333 = (v13767 + v13777)
  t334 = (v13781 * v13797)
  t335 = (v13789 + v13799)
  t336 = (v13822 * v13824)
  t337 = (v13824 * v13830)
  t338 = extract<127:64>((zext<?>(v13824) * 0x20a298d89614505c))
  t339 = (v13833 | v13826)
  t340 = (v13832 + v13844)
  t341 = ((v13854 + v13837) + zext<?>(v13848))
  t342 = (v14184 * v14186)
  t343 = (v14220 * v14186)
  t344 = (v14186 * v14218)
  t345 = (v14226 + v9792)
  t346 = (v14204 + v14256)
  t347 = (v14246 - v14256)
  t348 = (v14238 - v14256)
  t349 = (v14260 + v14284)
  t350 = (v14276 - v14284)
  t351 = (v14296 * v13797)
  t352 = (v14306 + v14288)
  t353 = (v14329 * v14331)
  t354 = (v14337 * v14331)
  t355 = (v14343 + v14339)
  t356 = ((v14353 + v14333) + zext<?>(v14347))
  t357 = (v14512 - v14452)
  t358 = (v14514 - v14472)
  t359 = (v14540 + v14538)
  t360 = (v14542 * v14304)
  t361 = (v14576 + v14584)
  t362 = (v14741 * v14588)
  t363 = (v14787 + v14749)
  t364 = (v14803 + v14795)
  t365 = (v14805 + v12000)
  t366 = (v15039 * v15037)
  t367 = (v15045 >> 0x20)
  t368 = (v15054 >> 0x3c)
  t369 = (v15047 >> (zext<64>(extract<7:0>(v15056)) & 0x3f))
  t370 = (v15041 ^ v15063)
  t371 = (v15101 * v15037)
  t372 = (v15108 ^ v14875)
  t373 = (v15163 * v15112)
  t374 = (v15169 ^ v15165)
  t375 = zext<?>(v15191)
  t376 = (v15201 * v15112)
  t377 = (v15207 ^ v15203)
  t378 = (((~(v15256) & ~(v15260)) == 1) ? v15209 : v15252)
  t379 = (v15264 * v15112)
  t380 = (v15270 ^ v14875)
  t381 = (v15283 ^ v15266)
  t382 = (v15297 * v15112)
  t383 = (v15303 - v15299)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2050)
  t392 = extract<55:48>(v2050)
  t393 = extract<47:40>(v2050)
  t394 = extract<39:32>(v2050)
  t395 = extract<31:24>(v2050)
  t396 = extract<23:16>(v2050)
  t397 = extract<15:8>(v2050)
  t398 = extract<63:56>(v2056)
  t399 = extract<55:48>(v2056)
  t400 = extract<47:40>(v2056)
  t401 = extract<39:32>(v2056)
  t402 = extract<31:24>(v2056)
  t403 = extract<23:16>(v2056)
  t404 = extract<15:8>(v2056)
  t405 = extract<63:56>(v2048)
  t406 = extract<55:48>(v2048)
  t407 = extract<47:40>(v2048)
  t408 = extract<39:32>(v2048)
  t409 = extract<31:24>(v2048)
  t410 = extract<23:16>(v2048)
  t411 = extract<15:8>(v2048)
  t412 = extract<63:56>(v2049)
  t413 = extract<55:48>(v2049)
  t414 = extract<47:40>(v2049)
  t415 = extract<39:32>(v2049)
  t416 = extract<31:24>(v2049)
  t417 = extract<23:16>(v2049)
  t418 = extract<15:8>(v2049)
  t419 = extract<63:56>(v2055)
  t420 = extract<55:48>(v2055)
  t421 = extract<47:40>(v2055)
  t422 = extract<39:32>(v2055)
  t423 = extract<31:24>(v2055)
  t424 = extract<23:16>(v2055)
  t425 = extract<15:8>(v2055)
  t426 = extract<63:56>(v2054)
  t427 = extract<55:48>(v2054)
  t428 = extract<47:40>(v2054)
  t429 = extract<39:32>(v2054)
  t430 = extract<31:24>(v2054)
  t431 = extract<23:16>(v2054)
  t432 = extract<15:8>(v2054)
  t433 = extract<63:56>(v2051)
  t434 = extract<55:48>(v2051)
  t435 = extract<47:40>(v2051)
  t436 = extract<39:32>(v2051)
  t437 = extract<31:24>(v2051)
  t438 = extract<23:16>(v2051)
  t439 = extract<15:8>(v2051)
  t440 = extract<63:56>(v2247)
  t441 = extract<55:48>(v2247)
  t442 = extract<47:40>(v2247)
  t443 = extract<39:32>(v2247)
  t444 = extract<31:24>(v2247)
  t445 = extract<23:16>(v2247)
  t446 = extract<15:8>(v2247)
  t447 = extract<63:56>(v2058)
  t448 = extract<55:48>(v2058)
  t449 = extract<47:40>(v2058)
  t450 = extract<39:32>(v2058)
  t451 = extract<31:24>(v2058)
  t452 = extract<23:16>(v2058)
  t453 = extract<15:8>(v2058)
  t454 = extract<63:56>(v2053)
  t455 = extract<55:48>(v2053)
  t456 = extract<47:40>(v2053)
  t457 = extract<39:32>(v2053)
  t458 = extract<31:24>(v2053)
  t459 = extract<23:16>(v2053)
  t460 = extract<15:8>(v2053)
  t461 = extract<63:56>(v2057)
  t462 = extract<55:48>(v2057)
  t463 = extract<47:40>(v2057)
  t464 = extract<39:32>(v2057)
  t465 = extract<31:24>(v2057)
  t466 = extract<23:16>(v2057)
  t467 = extract<15:8>(v2057)
  t468 = extract<63:56>(v3065)
  t469 = extract<55:48>(v3065)
  t470 = extract<47:40>(v3065)
  t471 = extract<39:32>(v3065)
  t472 = extract<31:24>(v3065)
  t473 = extract<23:16>(v3065)
  t474 = extract<15:8>(v3065)
  t475 = extract<63:56>(v3091)
  t476 = extract<55:48>(v3091)
  t477 = extract<47:40>(v3091)
  t478 = extract<39:32>(v3091)
  t479 = extract<31:24>(v3091)
  t480 = extract<23:16>(v3091)
  t481 = extract<15:8>(v3091)
  t482 = extract<63:56>(v3104)
  t483 = extract<55:48>(v3104)
  t484 = extract<47:40>(v3104)
  t485 = extract<39:32>(v3104)
  t486 = extract<31:24>(v3104)
  t487 = extract<23:16>(v3104)
  t488 = extract<15:8>(v3104)
  t489 = extract<63:56>(v3130)
  t490 = extract<55:48>(v3130)
  t491 = extract<47:40>(v3130)
  t492 = extract<39:32>(v3130)
  t493 = extract<31:24>(v3130)
  t494 = extract<23:16>(v3130)
  t495 = extract<15:8>(v3130)
  t496 = extract<63:56>(v3143)
  t497 = extract<55:48>(v3143)
  t498 = extract<47:40>(v3143)
  t499 = extract<39:32>(v3143)
  t500 = extract<31:24>(v3143)
  t501 = extract<23:16>(v3143)
  t502 = extract<15:8>(v3143)
  t503 = extract<63:56>(v3156)
  t504 = extract<55:48>(v3156)
  t505 = extract<47:40>(v3156)
  t506 = extract<39:32>(v3156)
  t507 = extract<31:24>(v3156)
  t508 = extract<23:16>(v3156)
  t509 = extract<15:8>(v3156)
  t510 = extract<63:56>(v3169)
  t511 = extract<55:48>(v3169)
  t512 = extract<47:40>(v3169)
  t513 = extract<39:32>(v3169)
  t514 = extract<31:24>(v3169)
  t515 = extract<23:16>(v3169)
  t516 = extract<15:8>(v3169)
  t517 = extract<63:56>(v3195)
  t518 = extract<55:48>(v3195)
  t519 = extract<47:40>(v3195)
  t520 = extract<39:32>(v3195)
  t521 = extract<31:24>(v3195)
  t522 = extract<23:16>(v3195)
  t523 = extract<15:8>(v3195)
  t524 = extract<63:56>(v3208)
  t525 = extract<55:48>(v3208)
  t526 = extract<47:40>(v3208)
  t527 = extract<39:32>(v3208)
  t528 = extract<31:24>(v3208)
  t529 = extract<23:16>(v3208)
  t530 = extract<15:8>(v3208)
  t531 = extract<63:56>(v3249)
  t532 = extract<55:48>(v3249)
  t533 = extract<47:40>(v3249)
  t534 = extract<39:32>(v3249)
  t535 = extract<31:24>(v3249)
  t536 = extract<23:16>(v3249)
  t537 = extract<15:8>(v3249)
  t538 = extract<31:0>(v3249)
  t539 = extract<63:56>(v3792)
  t540 = extract<55:48>(v3792)
  t541 = extract<47:40>(v3792)
  t542 = extract<39:32>(v3792)
  t543 = extract<31:24>(v3792)
  t544 = extract<23:16>(v3792)
  t545 = extract<15:8>(v3792)
  t546 = (v5399 - v5406)
  t547 = ((v5414 == 1) ? 0x1 : 0x0)
  t548 = (v5471 - v5478)
  t549 = (v5543 - v5550)
  t550 = extract<63:56>(v5645)
  t551 = extract<55:48>(v5645)
  t552 = extract<47:40>(v5645)
  t553 = extract<39:32>(v5645)
  t554 = extract<31:24>(v5645)
  t555 = extract<23:16>(v5645)
  t556 = extract<15:8>(v5645)
  t557 = extract<31:0>(v5488)
  t558 = ((((v5486 == 1) ? 0x1 : 0x0) & ((v5414 == 1) ? 0x1 : 0x0)) & ((v5558 == 1) ? 0x1 : 0x0))
  t559 = zext<?>(v5740)
  t560 = ((((v5558 == 1) ? 0x1 : 0x0) & ((v5486 == 1) ? 0x1 : 0x0)) & ((v5414 == 1) ? 0x1 : 0x0))
  t561 = zext<?>(v5790)
  t562 = extract<63:56>(v6219)
  t563 = extract<55:48>(v6219)
  t564 = extract<47:40>(v6219)
  t565 = extract<39:32>(v6219)
  t566 = extract<31:24>(v6219)
  t567 = extract<23:16>(v6219)
  t568 = extract<15:8>(v6219)
  t569 = extract<63:56>(v6385)
  t570 = extract<55:48>(v6385)
  t571 = extract<47:40>(v6385)
  t572 = extract<39:32>(v6385)
  t573 = extract<31:24>(v6385)
  t574 = extract<23:16>(v6385)
  t575 = extract<15:8>(v6385)
  t576 = extract<63:56>(v6526)
  t577 = extract<55:48>(v6526)
  t578 = extract<47:40>(v6526)
  t579 = extract<39:32>(v6526)
  t580 = extract<31:24>(v6526)
  t581 = extract<23:16>(v6526)
  t582 = extract<15:8>(v6526)
  t583 = extract<63:56>(v6744)
  t584 = extract<55:48>(v6744)
  t585 = extract<47:40>(v6744)
  t586 = extract<39:32>(v6744)
  t587 = extract<31:24>(v6744)
  t588 = extract<23:16>(v6744)
  t589 = extract<15:8>(v6744)
  t590 = extract<63:56>(v6927)
  t591 = extract<55:48>(v6927)
  t592 = extract<47:40>(v6927)
  t593 = extract<39:32>(v6927)
  t594 = extract<31:24>(v6927)
  t595 = extract<23:16>(v6927)
  t596 = extract<15:8>(v6927)
  t597 = extract<63:56>(v7042)
  t598 = extract<55:48>(v7042)
  t599 = extract<47:40>(v7042)
  t600 = extract<39:32>(v7042)
  t601 = extract<31:24>(v7042)
  t602 = extract<23:16>(v7042)
  t603 = extract<15:8>(v7042)
  t604 = extract<63:56>(v7118)
  t605 = extract<55:48>(v7118)
  t606 = extract<47:40>(v7118)
  t607 = extract<39:32>(v7118)
  t608 = extract<31:24>(v7118)
  t609 = extract<23:16>(v7118)
  t610 = extract<15:8>(v7118)
  t611 = extract<63:56>(v7608)
  t612 = extract<55:48>(v7608)
  t613 = extract<47:40>(v7608)
  t614 = extract<39:32>(v7608)
  t615 = extract<31:24>(v7608)
  t616 = extract<23:16>(v7608)
  t617 = extract<15:8>(v7608)
  t618 = extract<63:56>(v7770)
  t619 = extract<55:48>(v7770)
  t620 = extract<47:40>(v7770)
  t621 = extract<39:32>(v7770)
  t622 = extract<31:24>(v7770)
  t623 = extract<23:16>(v7770)
  t624 = extract<15:8>(v7770)
  t625 = extract<63:56>(v8277)
  t626 = extract<55:48>(v8277)
  t627 = extract<47:40>(v8277)
  t628 = extract<39:32>(v8277)
  t629 = extract<31:24>(v8277)
  t630 = extract<23:16>(v8277)
  t631 = extract<15:8>(v8277)
  t632 = extract<63:56>(v8796)
  t633 = extract<55:48>(v8796)
  t634 = extract<47:40>(v8796)
  t635 = extract<39:32>(v8796)
  t636 = extract<31:24>(v8796)
  t637 = extract<23:16>(v8796)
  t638 = extract<15:8>(v8796)
  t639 = extract<63:56>(v9096)
  t640 = extract<55:48>(v9096)
  t641 = extract<47:40>(v9096)
  t642 = extract<39:32>(v9096)
  t643 = extract<31:24>(v9096)
  t644 = extract<23:16>(v9096)
  t645 = extract<15:8>(v9096)
  t646 = extract<63:56>(v9122)
  t647 = extract<55:48>(v9122)
  t648 = extract<47:40>(v9122)
  t649 = extract<39:32>(v9122)
  t650 = extract<31:24>(v9122)
  t651 = extract<23:16>(v9122)
  t652 = extract<15:8>(v9122)
  t653 = extract<63:56>(v9135)
  t654 = extract<55:48>(v9135)
  t655 = extract<47:40>(v9135)
  t656 = extract<39:32>(v9135)
  t657 = extract<31:24>(v9135)
  t658 = extract<23:16>(v9135)
  t659 = extract<15:8>(v9135)
  t660 = extract<63:56>(v9161)
  t661 = extract<55:48>(v9161)
  t662 = extract<47:40>(v9161)
  t663 = extract<39:32>(v9161)
  t664 = extract<31:24>(v9161)
  t665 = extract<23:16>(v9161)
  t666 = extract<15:8>(v9161)
  t667 = extract<63:56>(v9174)
  t668 = extract<55:48>(v9174)
  t669 = extract<47:40>(v9174)
  t670 = extract<39:32>(v9174)
  t671 = extract<31:24>(v9174)
  t672 = extract<23:16>(v9174)
  t673 = extract<15:8>(v9174)
  t674 = extract<63:56>(v9187)
  t675 = extract<55:48>(v9187)
  t676 = extract<47:40>(v9187)
  t677 = extract<39:32>(v9187)
  t678 = extract<31:24>(v9187)
  t679 = extract<23:16>(v9187)
  t680 = extract<15:8>(v9187)
  t681 = extract<63:56>(v9200)
  t682 = extract<55:48>(v9200)
  t683 = extract<47:40>(v9200)
  t684 = extract<39:32>(v9200)
  t685 = extract<31:24>(v9200)
  t686 = extract<23:16>(v9200)
  t687 = extract<15:8>(v9200)
  t688 = extract<63:56>(v9226)
  t689 = extract<55:48>(v9226)
  t690 = extract<47:40>(v9226)
  t691 = extract<39:32>(v9226)
  t692 = extract<31:24>(v9226)
  t693 = extract<23:16>(v9226)
  t694 = extract<15:8>(v9226)
  t695 = extract<63:56>(v9239)
  t696 = extract<55:48>(v9239)
  t697 = extract<47:40>(v9239)
  t698 = extract<39:32>(v9239)
  t699 = extract<31:24>(v9239)
  t700 = extract<23:16>(v9239)
  t701 = extract<15:8>(v9239)
  t702 = extract<63:56>(v9280)
  t703 = extract<55:48>(v9280)
  t704 = extract<47:40>(v9280)
  t705 = extract<39:32>(v9280)
  t706 = extract<31:24>(v9280)
  t707 = extract<23:16>(v9280)
  t708 = extract<15:8>(v9280)
  t709 = extract<31:0>(v9280)
  t710 = extract<7:0>(v9280)
  t711 = extract<63:56>(v9823)
  t712 = extract<55:48>(v9823)
  t713 = extract<47:40>(v9823)
  t714 = extract<39:32>(v9823)
  t715 = extract<31:24>(v9823)
  t716 = extract<23:16>(v9823)
  t717 = extract<15:8>(v9823)
  t718 = (v11430 - v11437)
  t719 = ((v11445 == 1) ? 0x1 : 0x0)
  t720 = (v11502 - v11509)
  t721 = (v11574 - v11581)
  t722 = extract<63:56>(v11676)
  t723 = extract<55:48>(v11676)
  t724 = extract<47:40>(v11676)
  t725 = extract<39:32>(v11676)
  t726 = extract<31:24>(v11676)
  t727 = extract<23:16>(v11676)
  t728 = extract<15:8>(v11676)
  t729 = extract<31:0>(v11519)
  t730 = ((((v11517 == 1) ? 0x1 : 0x0) & ((v11445 == 1) ? 0x1 : 0x0)) & ((v11589 == 1) ? 0x1 : 0x0))
  t731 = zext<?>(v11771)
  t732 = (v11772 & 0x1)
  t733 = extract<63:56>(v11778)
  t734 = extract<55:48>(v11778)
  t735 = extract<47:40>(v11778)
  t736 = extract<39:32>(v11778)
  t737 = extract<31:24>(v11777)
  t738 = extract<23:16>(v11777)
  t739 = extract<15:8>(v11777)
  t740 = ((((v11589 == 1) ? 0x1 : 0x0) & ((v11517 == 1) ? 0x1 : 0x0)) & ((v11445 == 1) ? 0x1 : 0x0))
  t741 = zext<?>(v11822)
  t742 = (v11823 & 0x1)
  t743 = extract<63:56>(v11899)
  t744 = extract<55:48>(v11899)
  t745 = extract<47:40>(v11899)
  t746 = extract<39:32>(v11899)
  t747 = extract<31:24>(v11899)
  t748 = extract<23:16>(v11899)
  t749 = extract<15:8>(v11899)
  t750 = extract<63:56>(v12000)
  t751 = extract<55:48>(v12000)
  t752 = extract<47:40>(v12000)
  t753 = extract<39:32>(v12000)
  t754 = extract<31:24>(v12000)
  t755 = extract<23:16>(v12000)
  t756 = extract<15:8>(v12000)
  t757 = extract<63:56>(v12252)
  t758 = extract<55:48>(v12252)
  t759 = extract<47:40>(v12252)
  t760 = extract<39:32>(v12252)
  t761 = extract<31:24>(v12252)
  t762 = extract<23:16>(v12252)
  t763 = extract<15:8>(v12252)
  t764 = extract<63:56>(v12418)
  t765 = extract<55:48>(v12418)
  t766 = extract<47:40>(v12418)
  t767 = extract<39:32>(v12418)
  t768 = extract<31:24>(v12418)
  t769 = extract<23:16>(v12418)
  t770 = extract<15:8>(v12418)
  t771 = extract<63:56>(v12559)
  t772 = extract<55:48>(v12559)
  t773 = extract<47:40>(v12559)
  t774 = extract<39:32>(v12559)
  t775 = extract<31:24>(v12559)
  t776 = extract<23:16>(v12559)
  t777 = extract<15:8>(v12559)
  t778 = extract<63:56>(v12746)
  t779 = extract<55:48>(v12746)
  t780 = extract<47:40>(v12746)
  t781 = extract<39:32>(v12746)
  t782 = extract<31:24>(v12746)
  t783 = extract<23:16>(v12746)
  t784 = extract<15:8>(v12746)
  t785 = extract<63:56>(v12777)
  t786 = extract<55:48>(v12777)
  t787 = extract<47:40>(v12777)
  t788 = extract<39:32>(v12777)
  t789 = extract<31:24>(v12777)
  t790 = extract<23:16>(v12777)
  t791 = extract<15:8>(v12777)
  t792 = extract<63:56>(v12960)
  t793 = extract<55:48>(v12960)
  t794 = extract<47:40>(v12960)
  t795 = extract<39:32>(v12960)
  t796 = extract<31:24>(v12960)
  t797 = extract<23:16>(v12960)
  t798 = extract<15:8>(v12960)
  t799 = extract<63:56>(v13075)
  t800 = extract<55:48>(v13075)
  t801 = extract<47:40>(v13075)
  t802 = extract<39:32>(v13075)
  t803 = extract<31:24>(v13075)
  t804 = extract<23:16>(v13075)
  t805 = extract<15:8>(v13075)
  t806 = extract<63:56>(v13151)
  t807 = extract<55:48>(v13151)
  t808 = extract<47:40>(v13151)
  t809 = extract<39:32>(v13151)
  t810 = extract<31:24>(v13151)
  t811 = extract<23:16>(v13151)
  t812 = extract<15:8>(v13151)
  t813 = extract<63:56>(v13420)
  t814 = extract<55:48>(v13420)
  t815 = extract<47:40>(v13420)
  t816 = extract<39:32>(v13420)
  t817 = extract<31:24>(v13420)
  t818 = extract<23:16>(v13420)
  t819 = extract<15:8>(v13420)
  t820 = extract<63:56>(v13641)
  t821 = extract<55:48>(v13641)
  t822 = extract<47:40>(v13641)
  t823 = extract<39:32>(v13641)
  t824 = extract<31:24>(v13641)
  t825 = extract<23:16>(v13641)
  t826 = extract<15:8>(v13641)
  t827 = extract<63:56>(v13803)
  t828 = extract<55:48>(v13803)
  t829 = extract<47:40>(v13803)
  t830 = extract<39:32>(v13803)
  t831 = extract<31:24>(v13803)
  t832 = extract<23:16>(v13803)
  t833 = extract<15:8>(v13803)
  t834 = extract<63:56>(v14310)
  t835 = extract<55:48>(v14310)
  t836 = extract<47:40>(v14310)
  t837 = extract<39:32>(v14310)
  t838 = extract<31:24>(v14310)
  t839 = extract<23:16>(v14310)
  t840 = extract<15:8>(v14310)
  t841 = extract<63:56>(v14590)
  t842 = extract<55:48>(v14590)
  t843 = extract<47:40>(v14590)
  t844 = extract<39:32>(v14590)
  t845 = extract<31:24>(v14590)
  t846 = extract<23:16>(v14590)
  t847 = extract<15:8>(v14590)
  t848 = extract<63:56>(v14869)
  t849 = extract<55:48>(v14869)
  t850 = extract<47:40>(v14869)
  t851 = extract<39:32>(v14869)
  t852 = extract<31:24>(v14869)
  t853 = extract<23:16>(v14869)
  t854 = extract<15:8>(v14869)
  t855 = extract<63:56>(v14873)
  t856 = extract<55:48>(v14873)
  t857 = extract<47:40>(v14873)
  t858 = extract<39:32>(v14873)
  t859 = extract<31:24>(v14873)
  t860 = extract<23:16>(v14873)
  t861 = extract<15:8>(v14873)
  t862 = extract<63:56>(v14893)
  t863 = extract<55:48>(v14893)
  t864 = extract<47:40>(v14893)
  t865 = extract<39:32>(v14893)
  t866 = extract<31:24>(v14893)
  t867 = extract<23:16>(v14893)
  t868 = extract<15:8>(v14893)
  t869 = extract<63:56>(v14883)
  t870 = extract<55:48>(v14883)
  t871 = extract<47:40>(v14883)
  t872 = extract<39:32>(v14883)
  t873 = extract<31:24>(v14883)
  t874 = extract<23:16>(v14883)
  t875 = extract<15:8>(v14883)
  t876 = extract<63:56>(v14889)
  t877 = extract<55:48>(v14889)
  t878 = extract<47:40>(v14889)
  t879 = extract<39:32>(v14889)
  t880 = extract<31:24>(v14889)
  t881 = extract<23:16>(v14889)
  t882 = extract<15:8>(v14889)
  t883 = extract<63:56>(v14847)
  t884 = extract<55:48>(v14847)
  t885 = extract<47:40>(v14847)
  t886 = extract<39:32>(v14847)
  t887 = extract<31:24>(v14847)
  t888 = extract<23:16>(v14847)
  t889 = extract<15:8>(v14847)
  t890 = extract<63:56>(v14903)
  t891 = extract<55:48>(v14903)
  t892 = extract<47:40>(v14903)
  t893 = extract<39:32>(v14903)
  t894 = extract<31:24>(v14903)
  t895 = extract<23:16>(v14903)
  t896 = extract<15:8>(v14903)
  t897 = extract<63:56>(v14881)
  t898 = extract<55:48>(v14881)
  t899 = extract<47:40>(v14881)
  t900 = extract<39:32>(v14881)
  t901 = extract<31:24>(v14881)
  t902 = extract<23:16>(v14881)
  t903 = extract<15:8>(v14881)
  t904 = extract<63:56>(v15029)
  t905 = extract<55:48>(v15029)
  t906 = extract<47:40>(v15029)
  t907 = extract<39:32>(v15029)
  t908 = extract<31:24>(v15029)
  t909 = extract<23:16>(v15029)
  t910 = extract<15:8>(v15029)
  t911 = extract<63:56>(v15031)
  t912 = extract<55:48>(v15031)
  t913 = extract<47:40>(v15031)
  t914 = extract<39:32>(v15031)
  t915 = extract<31:24>(v15031)
  t916 = extract<23:16>(v15031)
  t917 = extract<15:8>(v15031)
  t918 = extract<31:0>(v15171)
  t919 = -(v15218)
  t920 = extract<63:56>(v14875)
  t921 = extract<55:48>(v14875)
  t922 = extract<47:40>(v14875)
  t923 = extract<39:32>(v14875)
  t924 = extract<31:24>(v14875)
  t925 = extract<23:16>(v14875)
  t926 = extract<15:8>(v14875)
  t927 = extract<7:0>(v15299)
  t928 = (0x2 * extract<7:0>(v15299))
  t929 = (0x3 * extract<7:0>(v15299))
  t930 = (0x4 * extract<7:0>(v15299))
  t931 = (0x5 * extract<7:0>(v15299))
  t932 = (0x6 * extract<7:0>(v15299))
  t933 = (0x7 * extract<7:0>(v15299))
  t934 = (0x8 * extract<7:0>(v15299))
  t935 = (0x9 * extract<7:0>(v15299))
  t936 = (0xa * extract<7:0>(v15299))
  t937 = (0xb * extract<7:0>(v15299))
  t938 = (0xc * extract<7:0>(v15299))
  t939 = (0xd * extract<7:0>(v15299))
  t940 = (0xe * extract<7:0>(v15299))
  t941 = (0xf * extract<7:0>(v15299))
  t942 = (0x10 * extract<7:0>(v15299))
  t943 = (0x11 * extract<7:0>(v15299))
  t944 = (0x12 * extract<7:0>(v15299))
  t945 = (0x13 * extract<7:0>(v15299))
  t946 = (0x14 * extract<7:0>(v15299))
  t947 = (0x15 * extract<7:0>(v15299))
  t948 = (0x16 * extract<7:0>(v15299))
  t949 = (0x17 * extract<7:0>(v15299))
  t950 = (0x18 * extract<7:0>(v15299))
  t951 = (0x19 * extract<7:0>(v15299))
  t952 = (0x1a * extract<7:0>(v15299))
  t953 = (0x1b * extract<7:0>(v15299))
  t954 = (0x1c * extract<7:0>(v15299))
  t955 = (0x1d * extract<7:0>(v15299))
  t956 = (0x1e * extract<7:0>(v15299))
  t957 = (0x1f * extract<7:0>(v15299))
  t958 = (0x20 * extract<7:0>(v15299))
  t959 = (0x21 * extract<7:0>(v15299))
  t960 = (0x22 * extract<7:0>(v15299))
  t961 = (0x23 * extract<7:0>(v15299))
  t962 = (0x24 * extract<7:0>(v15299))
  t963 = (0x25 * extract<7:0>(v15299))
  t964 = (0x26 * extract<7:0>(v15299))
  t965 = (0x27 * extract<7:0>(v15299))
  t966 = (0x28 * extract<7:0>(v15299))
  t967 = (0x29 * extract<7:0>(v15299))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808ddd5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18081aa91: mov rbp, rsp
    rbp = v2770;

    // 0x18081aa9b: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18081aaa3: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18081aae6: mov r8, rcx
    r8 = v2838;

    // 0x18081aaf9: mov r8, rdi
    r8 = v2858;

    // 0x18081aafc: imul r8, r14
    r8 = v2866;

    // 0x18081ab72: sub rdi, r10
    rdi = v2974;

    // 0x18081ab75: add rsi, r10
    rsi = v2990;

    // 0x18081ab78: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x18081ab87: add rsi, rdi
    rsi = v3019;

    // 0x18081ab96: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x18081aba2: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18081abae: mov r13, qword ptr [r12 + 0x78]
    r13 = v2048;

    // 0x18081abba: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x18081abd8: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x18081abe7: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x18081abf6: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x18081ac05: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x18081ac20: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18081ac2f: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x18081ac5c: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x18081ac64: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x18081acb0: mov rdi, rcx
    rdi = v2838;

    // 0x18081acc3: imul r8, r14
    r8 = v3324;

    // 0x18081ad1f: sub rax, rdi
    rax = v3427;

    // 0x18081ad39: add rsi, rdi
    rsi = v3464;

    // 0x18081ad40: add rsi, rcx
    rsi = v3472;

    // 0x18081ad43: mov ecx, r9d
    rcx = t1;

    // 0x18081ad4a: sub cl, r10b
    rcx = t2;

    // 0x18081ad61: mov rax, r11
    rax = v2792;

    // 0x18081ad9c: mov rsi, rdi
    rsi = v3577;

    // 0x18081ad9f: mov r9, rdi
    r9 = v3577;

    // 0x18081adb8: mov r8, rsi
    r8 = v3627;

    // 0x18081adbf: or rcx, r8
    rcx = v3581;

    // 0x18081adc2: mov r8, r9
    r8 = v3590;

    // 0x18081adf0: add rsi, r9
    rsi = v3707;

    // 0x18081ae43: imul rdi, r13
    rdi = t3;

    // 0x18081ae47: add rdi, qword ptr [rsi + r10]
    rdi = v3788;

    // 0x18081ae73: mov rbx, rax
    rbx = v3841;

    // 0x18081ae80: mov r13, qword ptr [rbp - 0x30]
    r13 = v3290;

    // 0x18081ae84: mov rdi, r13
    rdi = v3853;

    // 0x18081ae87: xor rdi, rax
    rdi = v3851;

    // 0x18081ae8e: mov rcx, rdi
    rcx = v3864;

    // 0x18081ae95: mov rsi, rdi
    rsi = v3864;

    // 0x18081aea9: mov r9, r13
    r9 = v3853;

    // 0x18081aeac: xor r9, r8
    r9 = v3893;

    // 0x18081aeb3: mov rcx, r9
    rcx = v3904;

    // 0x18081aeba: mov r10, r9
    r10 = v3904;

    // 0x18081aedc: mov rdi, r13
    rdi = v3853;

    // 0x18081aedf: xor rdi, rax
    rdi = v3955;

    // 0x18081aee6: mov rcx, rdi
    rcx = v3966;

    // 0x18081aeed: mov r9, rdi
    r9 = v3966;

    // 0x18081af4f: mov r9, r13
    r9 = v3853;

    // 0x18081af52: xor r9, rdi
    r9 = v4111;

    // 0x18081af59: mov rcx, r9
    rcx = v4122;

    // 0x18081af60: mov r10, r9
    r10 = v4122;

    // 0x18081afa0: mov r9, r13
    r9 = v3853;

    // 0x18081afa3: xor r9, r8
    r9 = v4214;

    // 0x18081afaa: mov rcx, r9
    rcx = v4225;

    // 0x18081afb1: mov r10, r9
    r10 = v4225;

    // 0x18081afe8: mov rdx, rcx
    rdx = v4306;

    // 0x18081aff9: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3247;

    // 0x18081affd: mov r9, rsi
    r9 = v4328;

    // 0x18081b000: xor r9, r8
    r9 = v4326;

    // 0x18081b007: mov rcx, r9
    rcx = v4339;

    // 0x18081b00e: mov rdi, r9
    rdi = v4339;

    // 0x18081b022: mov r11, rsi
    r11 = v4328;

    // 0x18081b025: mov rbx, rsi
    rbx = v4328;

    // 0x18081b028: xor r11, r10
    r11 = v4368;

    // 0x18081b02f: mov rcx, r11
    rcx = v4381;

    // 0x18081b036: mov rsi, r11
    rsi = v4381;

    // 0x18081b068: mov r11, rbx
    r11 = v4372;

    // 0x18081b06b: mov r9, rbx
    r9 = v4372;

    // 0x18081b06e: xor r9, rdi
    r9 = v4448;

    // 0x18081b075: mov rcx, r9
    rcx = v4461;

    // 0x18081b07c: mov r10, r9
    r10 = v4461;

    // 0x18081b0b5: sub rdi, rax
    rdi = v4541;

    // 0x18081b0b8: imul rdi, rdx
    rdi = v4543;

    // 0x18081b0cc: mov r9, r11
    r9 = v4450;

    // 0x18081b0cf: xor r9, r8
    r9 = v4564;

    // 0x18081b0d6: mov rcx, r9
    rcx = v4575;

    // 0x18081b0dd: mov r10, r9
    r10 = v4575;

    // 0x18081b112: mov r10, r8
    r10 = v4645;

    // 0x18081b123: mov r8, r11
    r8 = v4450;

    // 0x18081b126: xor r8, rdx
    r8 = v4665;

    // 0x18081b12d: mov rcx, r8
    rcx = v4676;

    // 0x18081b134: mov r9, r8
    r9 = v4676;

    // 0x18081b13b: shr r9, cl
    r9 = v4691;

    // 0x18081b148: add rdi, rax
    rdi = v4551;

    // 0x18081b169: mov rsi, r13
    rsi = v3853;

    // 0x18081b16c: xor rsi, rdx
    rsi = v4753;

    // 0x18081b173: mov rcx, rsi
    rcx = v4764;

    // 0x18081b17a: mov rax, rsi
    rax = v4764;

    // 0x18081b184: add r15, rdi
    r15 = v4723;

    // 0x18081b198: mov rsi, r13
    rsi = v3853;

    // 0x18081b19b: mov r14, r13
    r14 = v3853;

    // 0x18081b19e: xor rsi, rdx
    rsi = v4812;

    // 0x18081b1a5: mov rcx, rsi
    rcx = v4825;

    // 0x18081b1ac: mov rdi, rsi
    rdi = v4825;

    // 0x18081b1bd: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x18081b1c4: mov r13, qword ptr [rbp - 0x10]
    r13 = v2903;

    // 0x18081b1fc: mov r10, rdx
    r10 = v4940;

    // 0x18081b210: mov rsi, r14
    rsi = v4816;

    // 0x18081b213: xor rsi, rdx
    rsi = v4955;

    // 0x18081b21a: mov rcx, rsi
    rcx = v4966;

    // 0x18081b221: mov rdi, rsi
    rdi = v4966;

    // 0x18081b252: mov rsi, r14
    rsi = v4816;

    // 0x18081b255: mov r8, r14
    r8 = v4816;

    // 0x18081b258: xor rsi, rdx
    rsi = v5029;

    // 0x18081b25f: mov rcx, rsi
    rcx = v5042;

    // 0x18081b266: mov rdi, rsi
    rdi = v5042;

    // 0x18081b2a1: mov rdi, r8
    rdi = v5033;

    // 0x18081b2a4: xor rdi, rsi
    rdi = v5124;

    // 0x18081b2ab: mov rcx, rdi
    rcx = v5135;

    // 0x18081b2b2: mov rdx, rdi
    rdx = v5135;

    // 0x18081b2cd: mov rax, rdx
    rax = v5175;

    // 0x18081b2d3: sub rax, r12
    rax = v5195;

    // 0x18081b2e0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3169;

    // 0x18081b2e4: mov rdi, rdx
    rdi = v5213;

    // 0x18081b2e7: xor rdi, rsi
    rdi = t4;

    // 0x18081b2ea: imul rdi, rsi
    rdi = t5;

    // 0x18081b2ee: mov rcx, rdi
    rcx = v5224;

    // 0x18081b2f1: shr rcx, 0x3c
    rcx = t6;

    // 0x18081b2f5: mov r10, rdi
    r10 = v5224;

    // 0x18081b2f8: shr r10, 0x20
    r10 = t7;

    // 0x18081b2fc: shr r10, cl
    r10 = t8;

    // 0x18081b30c: xor r10, rdi
    r10 = t9;

    // 0x18081b30f: imul r10, rsi
    r10 = t10;

    // 0x18081b31d: mov rdi, rdx
    rdi = v5213;

    // 0x18081b320: mov rbx, rdx
    rbx = v5213;

    // 0x18081b323: xor rdi, rsi
    rdi = t11;

    // 0x18081b326: imul rdi, rsi
    rdi = t12;

    // 0x18081b32a: mov rcx, rdi
    rcx = v5287;

    // 0x18081b32d: shr rcx, 0x3c
    rcx = t13;

    // 0x18081b331: mov rdx, rdi
    rdx = v5287;

    // 0x18081b334: shr rdx, 0x20
    rdx = t14;

    // 0x18081b338: shr rdx, cl
    rdx = t15;

    // 0x18081b33b: xor rdx, rdi
    rdx = t16;

    // 0x18081b33e: imul rdx, rsi
    rdx = t17;

    // 0x18081b351: mov rax, qword ptr [rbp - 0x18]
    rax = v2972;

    // 0x18081b35e: add rdi, r15
    rdi = v4793;

    // 0x18081b379: xor r10, rdx
    r10 = t18;

    // 0x18081b397: mov rax, rbx
    rax = v5278;

    // 0x18081b39a: xor rax, r9
    rax = t19;

    // 0x18081b39d: imul rax, r9
    rax = t20;

    // 0x18081b3a1: mov rcx, rax
    rcx = v5431;

    // 0x18081b3a4: shr rcx, 0x3c
    rcx = t21;

    // 0x18081b3a8: mov r10, rax
    r10 = v5431;

    // 0x18081b3ab: shr r10, 0x20
    r10 = t22;

    // 0x18081b3af: shr r10, cl
    r10 = t23;

    // 0x18081b3b2: xor r10, rax
    r10 = t24;

    // 0x18081b3b5: imul r10, r9
    r10 = t25;

    // 0x18081b3b9: xor r10, rdx
    r10 = t26;

    // 0x18081b3c9: sete r13b
    r13 = t27;

    // 0x18081b3d7: mov rax, rbx
    rax = v5278;

    // 0x18081b3da: mov r10, rbx
    r10 = v5278;

    // 0x18081b3dd: xor rax, r11
    rax = t28;

    // 0x18081b3e0: imul rax, r11
    rax = t29;

    // 0x18081b3e4: mov rcx, rax
    rcx = v5503;

    // 0x18081b3e7: shr rcx, 0x3c
    rcx = t30;

    // 0x18081b3eb: mov r9, rax
    r9 = v5503;

    // 0x18081b3ee: shr r9, 0x20
    r9 = t31;

    // 0x18081b3f2: shr r9, cl
    r9 = t32;

    // 0x18081b3f5: xor r9, rax
    r9 = t33;

    // 0x18081b3f8: imul r9, r11
    r9 = t34;

    // 0x18081b3fc: xor r9, rdx
    r9 = t35;

    // 0x18081b40c: mov rax, qword ptr [rbp - 0x90]
    rax = v3761;

    // 0x18081b41a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4017;

    // 0x18081b422: sete bl
    rbx = t36;

    // 0x18081b42f: mov rax, r10
    rax = v5494;

    // 0x18081b432: xor rax, r9
    rax = t37;

    // 0x18081b435: imul rax, r9
    rax = t38;

    // 0x18081b439: mov rcx, rax
    rcx = v5590;

    // 0x18081b43c: shr rcx, 0x3c
    rcx = t39;

    // 0x18081b440: mov r10, rax
    r10 = v5590;

    // 0x18081b443: shr r10, 0x20
    r10 = t40;

    // 0x18081b447: shr r10, cl
    r10 = t41;

    // 0x18081b44a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4032;

    // 0x18081b44e: mov rcx, qword ptr [rcx + r11]
    rcx = v5560;

    // 0x18081b456: xor r10, rax
    r10 = t42;

    // 0x18081b459: imul r10, r9
    r10 = t43;

    // 0x18081b45d: xor r10, rdx
    r10 = t44;

    // 0x18081b467: sub r10, r15
    r10 = t45;

    // 0x18081b46a: sub r10, r12
    r10 = v5663;

    // 0x18081b46d: sub r10, r8
    r10 = v5671;

    // 0x18081b470: sub r10, rsi
    r10 = v5679;

    // 0x18081b47d: add rdx, r10
    rdx = t46;

    // 0x18081b487: add rdi, rsi
    rdi = v5705;

    // 0x18081b48a: mov ecx, r13d
    rcx = t47;

    // 0x18081b48d: mov sil, byte ptr [rbp - 1]
    rsi = t48;

    // 0x18081b491: and cl, sil
    rcx = t49;

    // 0x18081b494: and cl, bl
    rcx = t50;

    // 0x18081b496: movzx ecx, cl
    rcx = t51;

    // 0x18081b499: mov rax, qword ptr [rbp - 0x18]
    rax = v2972;

    // 0x18081b4a7: add rdi, rdx
    rdi = v5713;

    // 0x18081b4aa: and bl, r13b
    rbx = t52;

    // 0x18081b4ad: and bl, sil
    rbx = t53;

    // 0x18081b4b0: movzx esi, bl
    rsi = t54;

    // 0x18081b4c1: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4940;

    // 0x18081b4cb: mov rax, qword ptr [rbp - 0x20]
    rax = v2794;

    // 0x18081b4d6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5382;

    // 0x18081b4e4: or rax, rsi
    rax = v5852;

    // 0x18081b4e7: or rax, r8
    rax = v5859;

    // 0x18081b4f8: imul rcx, rax
    rcx = v5884;

    // 0x18081b506: mul rdx
    rax = v5890;

    // 0x18081b509: or rdx, rcx
    rdx = v5886;

    // 0x18081b526: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3052;

    // 0x18081b531: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2998;

    // 0x18081b53f: add rdx, rsi
    rdx = v5932;

    // 0x18081b542: add rdx, rcx
    rdx = v5926;

    // 0x18081b55d: mov r15, qword ptr [rbp - 0x68]
    r15 = v2673;

    // 0x18081b57a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3065;

    // 0x18081b581: imul r9, r8
    r9 = t55;

    // 0x18081b585: mov r10, qword ptr [rbp - 0x50]
    r10 = v4645;

    // 0x18081b589: mov r12, r10
    r12 = v6031;

    // 0x18081b58c: mov r11, qword ptr [rbp - 0x60]
    r11 = v4523;

    // 0x18081b590: or r12, r11
    r12 = v6035;

    // 0x18081b593: mov rsi, r12
    rsi = v6037;

    // 0x18081b596: imul rsi, r8
    rsi = v6025;

    // 0x18081b5a4: mov rax, rsi
    rax = v6046;

    // 0x18081b5a7: imul rax, rcx
    rax = t56;

    // 0x18081b5ab: add rax, r9
    rax = t57;

    // 0x18081b5ae: imul rsi, rdi
    rsi = t58;

    // 0x18081b5bc: imul rdi, r8
    rdi = t59;

    // 0x18081b5c0: add rdi, rsi
    rdi = t60;

    // 0x18081b5c3: mov r13, qword ptr [rbp - 0x48]
    r13 = v4899;

    // 0x18081b5cb: add rax, rdi
    rax = v6058;

    // 0x18081b5ce: sub rsi, rdi
    rsi = v6066;

    // 0x18081b5d1: mov rdi, r8
    rdi = v6025;

    // 0x18081b5d4: imul rdi, rcx
    rdi = t61;

    // 0x18081b5db: imul rcx, r8
    rcx = t62;

    // 0x18081b5e9: imul r9, r8
    r9 = t63;

    // 0x18081b5ed: add rdi, rsi
    rdi = t64;

    // 0x18081b5f0: add rcx, qword ptr [rbp - 0x88]
    rcx = v6119;

    // 0x18081b5f7: add rcx, rsi
    rcx = t65;

    // 0x18081b5fa: add r9, rsi
    r9 = t66;

    // 0x18081b5fd: mov r8, qword ptr [rbp - 0x40]
    r8 = v5329;

    // 0x18081b605: add rax, rdi
    rax = v6090;

    // 0x18081b608: sub rcx, rdi
    rcx = v6145;

    // 0x18081b60b: sub r9, rdi
    r9 = v6153;

    // 0x18081b60e: mov rdx, rbx
    rdx = v5839;

    // 0x18081b615: add rax, rcx
    rax = v6167;

    // 0x18081b618: sub r9, rcx
    r9 = v6183;

    // 0x18081b61b: mov r14, qword ptr [rbp - 0x28]
    r14 = v5746;

    // 0x18081b623: add r9, rax
    r9 = v6197;

    // 0x18081b62a: mov rax, qword ptr [rbp - 0xc0]
    rax = v4098;

    // 0x18081b638: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4289;

    // 0x18081b650: mov rax, qword ptr [rbp - 0xc8]
    rax = v3091;

    // 0x18081b657: imul rdi, rax
    rdi = t67;

    // 0x18081b65b: mov rcx, r13
    rcx = v6084;

    // 0x18081b65e: or rcx, r11
    rcx = v6035;

    // 0x18081b661: mov r9, r8
    r9 = v6161;

    // 0x18081b664: or r9, r10
    r9 = v6031;

    // 0x18081b667: mov r8, r9
    r8 = v6277;

    // 0x18081b66a: or r8, rcx
    r8 = v6268;

    // 0x18081b670: mov r10, r8
    r10 = v6286;

    // 0x18081b677: imul rbx, rax
    rbx = v6260;

    // 0x18081b67b: mov r11, rbx
    r11 = v6313;

    // 0x18081b688: imul r11, r8
    r11 = t68;

    // 0x18081b68c: add r11, rdi
    r11 = t69;

    // 0x18081b68f: imul rbx, rsi
    rbx = t70;

    // 0x18081b693: imul rax, r8
    rax = t71;

    // 0x18081b697: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3792;

    // 0x18081b69e: add rsi, rbx
    rsi = t72;

    // 0x18081b6a1: add rax, rbx
    rax = t73;

    // 0x18081b6a8: add r11, rsi
    r11 = v6325;

    // 0x18081b6ab: sub rax, rsi
    rax = v6351;

    // 0x18081b6b2: mov r8, r14
    r8 = v6213;

    // 0x18081b6b5: add rax, r11
    rax = v6363;

    // 0x18081b6ca: mov rax, qword ptr [rbp - 0x108]
    rax = v3104;

    // 0x18081b6d1: imul rbx, rax
    rbx = t74;

    // 0x18081b6d5: mov rdi, r10
    rdi = v6300;

    // 0x18081b6d8: imul rdi, rax
    rdi = v6408;

    // 0x18081b6ea: imul rsi, rdi
    rsi = t75;

    // 0x18081b6ee: add rsi, rbx
    rsi = t76;

    // 0x18081b6f1: imul rdi, r11
    rdi = t77;

    // 0x18081b6f5: imul r14, rax
    r14 = t78;

    // 0x18081b6f9: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2792;

    // 0x18081b700: mov r11, qword ptr [rbp - 0x100]
    r11 = v3409;

    // 0x18081b70a: add r11, r14
    r11 = t79;

    // 0x18081b70d: mov rbx, r11
    rbx = v6456;

    // 0x18081b71a: add r11, rbx
    r11 = t80;

    // 0x18081b727: imul rbx, rax
    rbx = t81;

    // 0x18081b72b: add r11, rdi
    r11 = t82;

    // 0x18081b72e: add rbx, rdi
    rbx = t83;

    // 0x18081b731: mov rax, rdx
    rax = v6191;

    // 0x18081b738: add rsi, r11
    rsi = v6428;

    // 0x18081b73b: sub rbx, r11
    rbx = v6490;

    // 0x18081b73e: mov rdi, r8
    rdi = v6383;

    // 0x18081b745: add rbx, rsi
    rbx = v6504;

    // 0x18081b748: mov rdx, r15
    rdx = v5986;

    // 0x18081b752: or rcx, rax
    rcx = v6268;

    // 0x18081b755: mov r8, rax
    r8 = v6498;

    // 0x18081b758: or rcx, r9
    rcx = v6547;

    // 0x18081b75b: mov rsi, rcx
    rsi = v6556;

    // 0x18081b75e: or rsi, rdi
    rsi = v6563;

    // 0x18081b761: mov r15, rdi
    r15 = v6520;

    // 0x18081b76e: imul rdi, rsi
    rdi = v6574;

    // 0x18081b78e: mov rax, qword ptr [rbp - 0x118]
    rax = v3130;

    // 0x18081b795: mov rsi, rax
    rsi = v6605;

    // 0x18081b798: and rsi, 0xffffffffffffff00
    rsi = t84;

    // 0x18081b79f: add rsi, qword ptr [rbp - 0x30]
    rsi = v6609;

    // 0x18081b7ad: imul rdi, rsi
    rdi = t85;

    // 0x18081b7b1: add rdi, rax
    rdi = t86;

    // 0x18081b7be: imul rbx, rsi
    rbx = t87;

    // 0x18081b7cc: imul r11, rsi
    r11 = t88;

    // 0x18081b7d0: mov r10, qword ptr [rbp - 0x78]
    r10 = v4306;

    // 0x18081b7d4: mov rsi, r10
    rsi = v6650;

    // 0x18081b7d7: or rsi, r12
    rsi = v6037;

    // 0x18081b7da: imul rsi, rdi
    rsi = v6630;

    // 0x18081b7de: add rbx, rsi
    rbx = t89;

    // 0x18081b7e1: sub r11, rsi
    r11 = t90;

    // 0x18081b7e4: sub rdi, rsi
    rdi = t91;

    // 0x18081b7e7: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4899;

    // 0x18081b7ef: add rbx, r11
    rbx = v6665;

    // 0x18081b7f2: sub rdi, r11
    rdi = v6681;

    // 0x18081b7f5: mov rax, r15
    rax = v6572;

    // 0x18081b7f8: or rax, r8
    rax = v6554;

    // 0x18081b7ff: mov r11, qword ptr [rbp - 0x40]
    r11 = v5329;

    // 0x18081b803: or r11, rax
    r11 = v6713;

    // 0x18081b80a: add rdi, rbx
    rdi = v6695;

    // 0x18081b81e: mov r8, r13
    r8 = v6444;

    // 0x18081b82f: mov rax, qword ptr [rbp - 0x128]
    rax = v3143;

    // 0x18081b836: imul rbx, rax
    rbx = t92;

    // 0x18081b83a: add rbx, rdi
    rbx = t93;

    // 0x18081b83d: add rdi, rax
    rdi = t94;

    // 0x18081b84a: add rbx, r14
    rbx = t95;

    // 0x18081b851: sub rdi, rbx
    rdi = v6787;

    // 0x18081b854: add rdi, r14
    rdi = t96;

    // 0x18081b857: mov r14, rdi
    r14 = v6817;

    // 0x18081b85a: imul r14, r12
    r14 = v6825;

    // 0x18081b86c: sub r13, rbx
    r13 = v6833;

    // 0x18081b86f: sub r13, r14
    r13 = t97;

    // 0x18081b87c: add rax, r13
    rax = t98;

    // 0x18081b883: sub rdi, r14
    rdi = t99;

    // 0x18081b886: sub rdi, rax
    rdi = v6867;

    // 0x18081b89b: add rbx, r11
    rbx = v6889;

    // 0x18081b89e: add rbx, r14
    rbx = t100;

    // 0x18081b8a1: add rbx, rax
    rbx = v6901;

    // 0x18081b8ae: add rax, rbx
    rax = t101;

    // 0x18081b8b1: add rax, rdi
    rax = v6919;

    // 0x18081b8c9: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3156;

    // 0x18081b8d0: imul rbx, rsi
    rbx = t102;

    // 0x18081b8d4: mov r14, qword ptr [rbp - 0x10]
    r14 = v6286;

    // 0x18081b8d8: imul r14, rsi
    r14 = v6950;

    // 0x18081b8ea: imul rdi, r14
    rdi = t103;

    // 0x18081b8ee: add rdi, rbx
    rdi = t104;

    // 0x18081b8f1: imul r14, rax
    r14 = t105;

    // 0x18081b8f5: imul r11, rsi
    r11 = t106;

    // 0x18081b903: imul rax, rsi
    rax = t107;

    // 0x18081b907: add r11, qword ptr [rbp - 0x38]
    r11 = t108;

    // 0x18081b90b: add r11, r14
    r11 = t109;

    // 0x18081b90e: add rax, r14
    rax = t110;

    // 0x18081b911: mov r13, qword ptr [rbp - 0x58]
    r13 = v5382;

    // 0x18081b919: add rdi, r11
    rdi = v6970;

    // 0x18081b91c: sub rax, r11
    rax = v7008;

    // 0x18081b923: add rax, rdi
    rax = v7022;

    // 0x18081b937: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3169;

    // 0x18081b93b: imul rax, rdi
    rax = t111;

    // 0x18081b93f: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3354;

    // 0x18081b946: sub rdi, rsi
    rdi = v7063;

    // 0x18081b949: or rcx, r10
    rcx = v6556;

    // 0x18081b94c: imul rcx, rdi
    rcx = v7071;

    // 0x18081b950: sub rax, rsi
    rax = v7065;

    // 0x18081b953: sub rax, rcx
    rax = t112;

    // 0x18081b95a: add rax, rcx
    rax = v7086;

    // 0x18081b95d: add rax, rsi
    rax = v7110;

    // 0x18081b97f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3182;

    // 0x18081b9a1: mov r14, r10
    r14 = v6650;

    // 0x18081b9a4: sub rcx, rax
    rcx = v7139;

    // 0x18081b9c6: imul r12, rsi
    r12 = v7191;

    // 0x18081b9ca: sub rcx, rax
    rcx = v7207;

    // 0x18081b9dd: mov r8, qword ptr [rbp - 0x48]
    r8 = v4899;

    // 0x18081b9e8: sub rsi, rbx
    rsi = v7247;

    // 0x18081b9eb: add rdi, qword ptr [rbp - 0x88]
    rdi = v7161;

    // 0x18081b9f5: sub rdi, rax
    rdi = v7271;

    // 0x18081b9f8: add rax, r11
    rax = v7201;

    // 0x18081b9fe: mov rcx, rsi
    rcx = v7255;

    // 0x18081ba01: mov r10, qword ptr [rbp - 0x40]
    r10 = v5329;

    // 0x18081ba09: sub rdi, rcx
    rdi = v7279;

    // 0x18081ba0c: sub rdi, rbx
    rdi = v7311;

    // 0x18081ba0f: add rax, rbx
    rax = v7295;

    // 0x18081ba12: mov rdx, rsi
    rdx = v7255;

    // 0x18081ba15: sub rdx, rcx
    rdx = v7335;

    // 0x18081ba18: add rax, rcx
    rax = v7327;

    // 0x18081ba1f: sub rdx, rdi
    rdx = v7337;

    // 0x18081ba22: add rax, rdi
    rax = v7345;

    // 0x18081ba36: add rcx, rdx
    rcx = v7375;

    // 0x18081ba39: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x18081ba4f: mov r13, qword ptr [rbp - 0x148]
    r13 = v3195;

    // 0x18081ba56: imul rcx, r13
    rcx = t113;

    // 0x18081ba5a: mov rdx, r14
    rdx = v7181;

    // 0x18081ba6f: add rax, rcx
    rax = v7412;

    // 0x18081ba8a: mov r11, r13
    r11 = v7410;

    // 0x18081ba8d: imul r11, rdx
    r11 = t114;

    // 0x18081ba91: mov r15, qword ptr [rbp - 0x80]
    r15 = v3247;

    // 0x18081baa6: add rdi, r11
    rdi = v7446;

    // 0x18081baa9: add r11, rcx
    r11 = v7446;

    // 0x18081baac: add rdi, rbx
    rdi = v7460;

    // 0x18081baaf: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4523;

    // 0x18081bab3: imul rdi, rsi
    rdi = v7476;

    // 0x18081bab7: sub rbx, rdi
    rbx = t115;

    // 0x18081baba: add r11, rbx
    r11 = t116;

    // 0x18081bac2: mov rcx, r10
    rcx = v7305;

    // 0x18081bac5: or rcx, r8
    rcx = v7241;

    // 0x18081bacb: imul rdx, r13
    rdx = t117;

    // 0x18081bacf: add rdx, rbx
    rdx = t118;

    // 0x18081bad2: sub rdx, r11
    rdx = v7530;

    // 0x18081bae3: imul rcx, r13
    rcx = t119;

    // 0x18081bae7: add rcx, rbx
    rcx = t120;

    // 0x18081baea: sub rcx, r11
    rcx = v7556;

    // 0x18081baed: sub rcx, rdx
    rcx = v7564;

    // 0x18081baf5: add rdi, rax
    rdi = t121;

    // 0x18081baf8: add rdi, r11
    rdi = v7584;

    // 0x18081bafb: add rdi, rdx
    rdi = v7592;

    // 0x18081bafe: add rdi, rcx
    rdi = v7600;

    // 0x18081bb13: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3208;

    // 0x18081bb1a: imul rcx, rdi
    rcx = t122;

    // 0x18081bb1e: mov rdx, rsi
    rdx = v7484;

    // 0x18081bb21: mov r11, rsi
    r11 = v7484;

    // 0x18081bb24: imul rdx, rdi
    rdx = v7629;

    // 0x18081bb32: imul rax, rdx
    rax = t123;

    // 0x18081bb36: add rax, rcx
    rax = t124;

    // 0x18081bb43: imul rcx, rdx
    rcx = t125;

    // 0x18081bb55: imul rsi, rdi
    rsi = t126;

    // 0x18081bb59: add rsi, rcx
    rsi = t127;

    // 0x18081bb5c: or r9, r8
    r9 = v7241;

    // 0x18081bb5f: mov r10, r8
    r10 = v7241;

    // 0x18081bb66: imul rdx, rdi
    rdx = t128;

    // 0x18081bb6a: add rdx, qword ptr [rbp - 0x38]
    rdx = t129;

    // 0x18081bb78: imul rsi, rdi
    rsi = t130;

    // 0x18081bb7c: sub rcx, r9
    rcx = v7659;

    // 0x18081bb7f: add rdx, rcx
    rdx = t131;

    // 0x18081bb82: add rsi, rcx
    rsi = t132;

    // 0x18081bb85: add r9, rax
    r9 = v7649;

    // 0x18081bb88: mov r13, qword ptr [rbp - 0x58]
    r13 = v5382;

    // 0x18081bb90: sub rsi, rdx
    rsi = v7726;

    // 0x18081bb93: add r9, rdx
    r9 = v7734;

    // 0x18081bb96: mov r14, qword ptr [rbp - 0x28]
    r14 = v5746;

    // 0x18081bb9e: add r9, rsi
    r9 = v7756;

    // 0x18081bbb3: mov rax, qword ptr [rbp - 0x18]
    rax = v5866;

    // 0x18081bbb7: imul rcx, rax
    rcx = v7789;

    // 0x18081bbc5: mul rdx
    rax = v7797;

    // 0x18081bbc8: or rdx, rcx
    rdx = v7793;

    // 0x18081bbe5: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3234;

    // 0x18081bbf0: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3221;

    // 0x18081bbfe: add rdx, rsi
    rdx = v7839;

    // 0x18081bc01: add rdx, rcx
    rdx = v7833;

    // 0x18081bc22: mov r8, qword ptr [rbp - 0x78]
    r8 = v4306;

    // 0x18081bc26: mov rdx, r8
    rdx = v7892;

    // 0x18081bc3b: add rax, rcx
    rax = v7888;

    // 0x18081bc5a: add rdx, rcx
    rdx = v7916;

    // 0x18081bc61: add rax, rdx
    rax = v7934;

    // 0x18081bc64: sub rcx, rdx
    rcx = v7916;

    // 0x18081bc75: add rdx, rcx
    rdx = v7946;

    // 0x18081bc78: mov rdi, rdx
    rdi = v7960;

    // 0x18081bc8e: add rsi, rcx
    rsi = v7946;

    // 0x18081bc91: sub rsi, rdi
    rsi = v7980;

    // 0x18081bc9c: add rax, r9
    rax = v8000;

    // 0x18081bc9f: sub rdx, r9
    rdx = v7960;

    // 0x18081bcbe: add r11, rcx
    r11 = v7946;

    // 0x18081bcc1: add r9, rcx
    r9 = v7946;

    // 0x18081bcc4: sub r11, rdi
    r11 = v8030;

    // 0x18081bcc7: sub r9, rdi
    r9 = v8038;

    // 0x18081bcca: sub r11, rsi
    r11 = v8046;

    // 0x18081bccd: sub r9, rsi
    r9 = v8054;

    // 0x18081bcd0: mov r15, qword ptr [rbp - 0x40]
    r15 = v5329;

    // 0x18081bcd8: add rax, rdx
    rax = v8080;

    // 0x18081bcdb: sub r11, rdx
    r11 = v8062;

    // 0x18081bcde: sub r9, rdx
    r9 = v8070;

    // 0x18081bce5: add rax, r11
    rax = v8108;

    // 0x18081bce8: sub r9, r11
    r9 = v8100;

    // 0x18081bcef: add r9, rax
    r9 = v8112;

    // 0x18081bd04: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3249;

    // 0x18081bd0b: imul rcx, rdi
    rcx = t133;

    // 0x18081bd0f: mov rdx, r8
    rdx = v7892;

    // 0x18081bd24: add rax, rcx
    rax = v8155;

    // 0x18081bd43: imul rcx, rdi
    rcx = t134;

    // 0x18081bd47: imul rdi, rdx
    rdi = t135;

    // 0x18081bd4b: add rdi, qword ptr [rbp - 0x90]
    rdi = t136;

    // 0x18081bd52: add rcx, rsi
    rcx = v8189;

    // 0x18081bd55: add rdi, rsi
    rdi = v8197;

    // 0x18081bd58: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6286;

    // 0x18081bd5c: imul rdx, rcx
    rdx = v8205;

    // 0x18081bd60: add rax, rdx
    rax = t137;

    // 0x18081bd63: sub rdi, rdx
    rdi = t138;

    // 0x18081bd66: sub rcx, rdx
    rcx = t139;

    // 0x18081bd6d: add rax, rdi
    rax = v8227;

    // 0x18081bd70: sub rcx, rdi
    rcx = v8243;

    // 0x18081bd73: mov r9, r14
    r9 = v7764;

    // 0x18081bd7a: add rcx, rax
    rcx = v8255;

    // 0x18081bd8f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5866;

    // 0x18081bd93: imul rax, rcx
    rax = v8296;

    // 0x18081bda1: imul rdx, rcx
    rdx = v8304;

    // 0x18081bdbf: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3275;

    // 0x18081bdca: mov rax, rcx
    rax = v8312;

    // 0x18081bdd0: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3262;

    // 0x18081bddb: add rdx, rdi
    rdx = v8345;

    // 0x18081bdde: add rdx, rsi
    rdx = v8332;

    // 0x18081be02: mov r10, r8
    r10 = v7892;

    // 0x18081be13: sub rax, rcx
    rax = v8403;

    // 0x18081be16: mov r8, qword ptr [rbp - 0x60]
    r8 = v4523;

    // 0x18081be1a: imul rax, r8
    rax = v8405;

    // 0x18081be1e: add rax, rcx
    rax = v8415;

    // 0x18081be2e: mov r11, qword ptr [rbp - 0x48]
    r11 = v4899;

    // 0x18081be36: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5175;

    // 0x18081be40: sub rdx, rcx
    rdx = v8445;

    // 0x18081be43: mov rsi, rdx
    rsi = v8453;

    // 0x18081be53: mov r14, r15
    r14 = v8078;

    // 0x18081be5a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5645;

    // 0x18081be61: sub rsi, rax
    rsi = t140;

    // 0x18081be64: sub rsi, rcx
    rsi = v8481;

    // 0x18081be67: sub rsi, rdx
    rsi = v8489;

    // 0x18081be6a: mov rdi, rsi
    rdi = v8497;

    // 0x18081be77: add rsi, rdi
    rsi = t141;

    // 0x18081be81: add rax, rcx
    rax = v8517;

    // 0x18081be84: add rax, rdx
    rax = v8525;

    // 0x18081be98: mov rbx, r9
    rbx = v8271;

    // 0x18081be9b: add rcx, rsi
    rcx = v8543;

    // 0x18081beb4: add rax, qword ptr [rbp - 0x188]
    rax = v3078;

    // 0x18081bed3: add r15, rcx
    r15 = v8596;

    // 0x18081bed6: imul r15, r8
    r15 = v8598;

    // 0x18081beef: sub rcx, rdx
    rcx = v8610;

    // 0x18081bf03: sub rcx, rsi
    rcx = v8632;

    // 0x18081bf17: sub rcx, rdi
    rcx = v8654;

    // 0x18081bf2b: sub rcx, r9
    rcx = v8676;

    // 0x18081bf3f: mov rcx, r15
    rcx = v8606;

    // 0x18081bf45: add rcx, rdx
    rcx = v8722;

    // 0x18081bf48: add rcx, rsi
    rcx = v8730;

    // 0x18081bf4b: add rcx, rdi
    rcx = v8738;

    // 0x18081bf4e: add rcx, r9
    rcx = v8746;

    // 0x18081bf51: add rcx, r10
    rcx = v8754;

    // 0x18081bf6c: pop rbp
    rbp = v2057;

    // 0x18081aa91: mov rbp, rsp
    rbp = v8801;

    // 0x18081aa9b: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18081aaa3: mov r15, qword ptr [r12 + 0x198]
    r15 = v8557;

    // 0x18081aae6: mov r8, rcx
    r8 = v8869;

    // 0x18081aaf9: mov r8, rdi
    r8 = v8889;

    // 0x18081aafc: imul r8, r14
    r8 = v8897;

    // 0x18081ab43: imul r10, rbx
    r10 = v8963;

    // 0x18081ab66: mov r8, qword ptr [r12 + 0x20]
    r8 = v5949;

    // 0x18081ab78: mov r8, qword ptr [r12]
    r8 = v5967;

    // 0x18081ab83: imul rdi, rdx
    rdi = v9042;

    // 0x18081ab8a: mov rdi, qword ptr [r12 + 0x18]
    rdi = v5936;

    // 0x18081ab96: mov rdi, qword ptr [r12 + 0x38]
    rdi = v6219;

    // 0x18081aba2: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18081abae: mov r13, qword ptr [r12 + 0x78]
    r13 = v6385;

    // 0x18081abba: mov rdi, qword ptr [r12 + 0x80]
    rdi = v6526;

    // 0x18081abc9: mov rdi, qword ptr [r12 + 0x88]
    rdi = v6590;

    // 0x18081abd8: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v6744;

    // 0x18081abe7: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v6927;

    // 0x18081abf6: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v7042;

    // 0x18081ac05: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v7118;

    // 0x18081ac11: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v7387;

    // 0x18081ac20: mov rdi, qword ptr [r12 + 0x120]
    rdi = v7608;

    // 0x18081ac2f: mov rdi, qword ptr [r12 + 0x138]
    rdi = v7770;

    // 0x18081ac3e: mov rdi, qword ptr [r12 + 0x148]
    rdi = v7856;

    // 0x18081ac4d: mov rdi, qword ptr [r12 + 0x140]
    rdi = v7843;

    // 0x18081ac5c: mov r10, qword ptr [r12 + 0x170]
    r10 = v8132;

    // 0x18081ac64: mov r9, qword ptr [r12 + 0x178]
    r9 = v8277;

    // 0x18081ac73: mov rdi, qword ptr [r12 + 0x188]
    rdi = v8357;

    // 0x18081ac82: mov rdi, qword ptr [r12 + 0x180]
    rdi = v8338;

    // 0x18081acb0: mov rdi, rcx
    rdi = v8869;

    // 0x18081acc3: imul r8, r14
    r8 = v9355;

    // 0x18081acd7: mov rsi, qword ptr [rdi + rsi]
    rsi = v5560;

    // 0x18081ad04: imul rdi, rax
    rdi = v9417;

    // 0x18081ad3c: imul rcx, rdx
    rcx = v9476;

    // 0x18081ad43: mov ecx, r9d
    rcx = t142;

    // 0x18081ad4a: sub cl, r10b
    rcx = t143;

    // 0x18081ad4f: mul cl
    rax = t144;

    // 0x18081ad51: add al, r10b
    rax = t145;

    // 0x18081ad61: mov rax, r11
    rax = v8823;

    // 0x18081ad8b: imul rsi, rdx
    rsi = v9596;

    // 0x18081ad9c: mov rsi, rdi
    rsi = v9608;

    // 0x18081ad9f: mov r9, rdi
    r9 = v9608;

    // 0x18081adb8: mov r8, rsi
    r8 = v9658;

    // 0x18081adbf: or rcx, r8
    rcx = v9612;

    // 0x18081adc2: mov r8, r9
    r8 = v9621;

    // 0x18081adf0: add rsi, r9
    rsi = v9738;

    // 0x18081ae31: imul rsi, rdx
    rsi = v9746;

    // 0x18081ae43: imul rdi, r13
    rdi = t146;

    // 0x18081ae47: add rdi, qword ptr [rsi + r10]
    rdi = v9819;

    // 0x18081ae73: mov rbx, rax
    rbx = v9872;

    // 0x18081ae80: mov r13, qword ptr [rbp - 0x30]
    r13 = v9321;

    // 0x18081ae84: mov rdi, r13
    rdi = v9884;

    // 0x18081ae8e: mov rcx, rdi
    rcx = v9895;

    // 0x18081ae95: mov rsi, rdi
    rsi = v9895;

    // 0x18081aea9: mov r9, r13
    r9 = v9884;

    // 0x18081aeb3: mov rcx, r9
    rcx = v9935;

    // 0x18081aeba: mov r10, r9
    r10 = v9935;

    // 0x18081aec1: shr r10, cl
    r10 = v9950;

    // 0x18081aedc: mov rdi, r13
    rdi = v9884;

    // 0x18081aee6: mov rcx, rdi
    rcx = v9997;

    // 0x18081aeed: mov r9, rdi
    r9 = v9997;

    // 0x18081af02: imul r11, rdx
    r11 = v9773;

    // 0x18081af0a: imul rbx, rdx
    rbx = v9880;

    // 0x18081af4f: mov r9, r13
    r9 = v9884;

    // 0x18081af59: mov rcx, r9
    rcx = v10153;

    // 0x18081af60: mov r10, r9
    r10 = v10153;

    // 0x18081afa0: mov r9, r13
    r9 = v9884;

    // 0x18081afaa: mov rcx, r9
    rcx = v10256;

    // 0x18081afb1: mov r10, r9
    r10 = v10256;

    // 0x18081afe8: mov rdx, rcx
    rdx = v10337;

    // 0x18081aff9: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9278;

    // 0x18081affd: mov r9, rsi
    r9 = v10359;

    // 0x18081b000: xor r9, r8
    r9 = v10357;

    // 0x18081b007: mov rcx, r9
    rcx = v10370;

    // 0x18081b00e: mov rdi, r9
    rdi = v10370;

    // 0x18081b022: mov r11, rsi
    r11 = v10359;

    // 0x18081b025: mov rbx, rsi
    rbx = v10359;

    // 0x18081b028: xor r11, r10
    r11 = v10399;

    // 0x18081b02f: mov rcx, r11
    rcx = v10412;

    // 0x18081b036: mov rsi, r11
    rsi = v10412;

    // 0x18081b068: mov r11, rbx
    r11 = v10403;

    // 0x18081b06b: mov r9, rbx
    r9 = v10403;

    // 0x18081b06e: xor r9, rdi
    r9 = v10479;

    // 0x18081b075: mov rcx, r9
    rcx = v10492;

    // 0x18081b07c: mov r10, r9
    r10 = v10492;

    // 0x18081b0b5: sub rdi, rax
    rdi = v10572;

    // 0x18081b0b8: imul rdi, rdx
    rdi = v10574;

    // 0x18081b0cc: mov r9, r11
    r9 = v10481;

    // 0x18081b0cf: xor r9, r8
    r9 = v10595;

    // 0x18081b0d6: mov rcx, r9
    rcx = v10606;

    // 0x18081b0dd: mov r10, r9
    r10 = v10606;

    // 0x18081b112: mov r10, r8
    r10 = v10676;

    // 0x18081b123: mov r8, r11
    r8 = v10481;

    // 0x18081b126: xor r8, rdx
    r8 = v10696;

    // 0x18081b12d: mov rcx, r8
    rcx = v10707;

    // 0x18081b134: mov r9, r8
    r9 = v10707;

    // 0x18081b13b: shr r9, cl
    r9 = v10722;

    // 0x18081b148: add rdi, rax
    rdi = v10582;

    // 0x18081b169: mov rsi, r13
    rsi = v9884;

    // 0x18081b173: mov rcx, rsi
    rcx = v10795;

    // 0x18081b17a: mov rax, rsi
    rax = v10795;

    // 0x18081b184: add r15, rdi
    r15 = v10754;

    // 0x18081b198: mov rsi, r13
    rsi = v9884;

    // 0x18081b19b: mov r14, r13
    r14 = v9884;

    // 0x18081b1a5: mov rcx, rsi
    rcx = v10856;

    // 0x18081b1ac: mov rdi, rsi
    rdi = v10856;

    // 0x18081b1bd: mov r9, qword ptr [rbp - 0x20]
    r9 = v8825;

    // 0x18081b1c4: mov r13, qword ptr [rbp - 0x10]
    r13 = v8934;

    // 0x18081b1e3: imul r12, rcx
    r12 = v10922;

    // 0x18081b1fc: mov r10, rdx
    r10 = v10971;

    // 0x18081b210: mov rsi, r14
    rsi = v10847;

    // 0x18081b21a: mov rcx, rsi
    rcx = v10997;

    // 0x18081b221: mov rdi, rsi
    rdi = v10997;

    // 0x18081b252: mov rsi, r14
    rsi = v10847;

    // 0x18081b255: mov r8, r14
    r8 = v10847;

    // 0x18081b25f: mov rcx, rsi
    rcx = v11073;

    // 0x18081b266: mov rdi, rsi
    rdi = v11073;

    // 0x18081b2a1: mov rdi, r8
    rdi = v11064;

    // 0x18081b2ab: mov rcx, rdi
    rcx = v11166;

    // 0x18081b2b2: mov rdx, rdi
    rdx = v11166;

    // 0x18081b2cd: mov rax, rdx
    rax = v11206;

    // 0x18081b2e0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9200;

    // 0x18081b2e4: mov rdi, rdx
    rdi = v11244;

    // 0x18081b2e7: xor rdi, rsi
    rdi = t147;

    // 0x18081b2ea: imul rdi, rsi
    rdi = t148;

    // 0x18081b2ee: mov rcx, rdi
    rcx = v11255;

    // 0x18081b2f1: shr rcx, 0x3c
    rcx = t149;

    // 0x18081b2f5: mov r10, rdi
    r10 = v11255;

    // 0x18081b2f8: shr r10, 0x20
    r10 = t150;

    // 0x18081b2fc: shr r10, cl
    r10 = t151;

    // 0x18081b30c: xor r10, rdi
    r10 = t152;

    // 0x18081b30f: imul r10, rsi
    r10 = t153;

    // 0x18081b31d: mov rdi, rdx
    rdi = v11244;

    // 0x18081b320: mov rbx, rdx
    rbx = v11244;

    // 0x18081b323: xor rdi, rsi
    rdi = t154;

    // 0x18081b326: imul rdi, rsi
    rdi = t155;

    // 0x18081b32a: mov rcx, rdi
    rcx = v11318;

    // 0x18081b32d: shr rcx, 0x3c
    rcx = t156;

    // 0x18081b331: mov rdx, rdi
    rdx = v11318;

    // 0x18081b334: shr rdx, 0x20
    rdx = t157;

    // 0x18081b338: shr rdx, cl
    rdx = t158;

    // 0x18081b33b: xor rdx, rdi
    rdx = t159;

    // 0x18081b33e: imul rdx, rsi
    rdx = t160;

    // 0x18081b351: mov rax, qword ptr [rbp - 0x18]
    rax = v9003;

    // 0x18081b35a: lea rdi, [r12 + r8]
    rdi = v10943;

    // 0x18081b375: imul rsi, rax
    rsi = v11405;

    // 0x18081b379: xor r10, rdx
    r10 = t161;

    // 0x18081b397: mov rax, rbx
    rax = v11309;

    // 0x18081b39a: xor rax, r9
    rax = t162;

    // 0x18081b39d: imul rax, r9
    rax = t163;

    // 0x18081b3a1: mov rcx, rax
    rcx = v11462;

    // 0x18081b3a4: shr rcx, 0x3c
    rcx = t164;

    // 0x18081b3a8: mov r10, rax
    r10 = v11462;

    // 0x18081b3ab: shr r10, 0x20
    r10 = t165;

    // 0x18081b3af: shr r10, cl
    r10 = t166;

    // 0x18081b3b2: xor r10, rax
    r10 = t167;

    // 0x18081b3b5: imul r10, r9
    r10 = t168;

    // 0x18081b3b9: xor r10, rdx
    r10 = t169;

    // 0x18081b3c9: sete r13b
    r13 = t170;

    // 0x18081b3d7: mov rax, rbx
    rax = v11309;

    // 0x18081b3da: mov r10, rbx
    r10 = v11309;

    // 0x18081b3dd: xor rax, r11
    rax = t171;

    // 0x18081b3e0: imul rax, r11
    rax = t172;

    // 0x18081b3e4: mov rcx, rax
    rcx = v11534;

    // 0x18081b3e7: shr rcx, 0x3c
    rcx = t173;

    // 0x18081b3eb: mov r9, rax
    r9 = v11534;

    // 0x18081b3ee: shr r9, 0x20
    r9 = t174;

    // 0x18081b3f2: shr r9, cl
    r9 = t175;

    // 0x18081b3f5: xor r9, rax
    r9 = t176;

    // 0x18081b3f8: imul r9, r11
    r9 = t177;

    // 0x18081b3fc: xor r9, rdx
    r9 = t178;

    // 0x18081b40c: mov rax, qword ptr [rbp - 0x90]
    rax = v9792;

    // 0x18081b41a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10048;

    // 0x18081b422: sete bl
    rbx = t179;

    // 0x18081b42f: mov rax, r10
    rax = v11525;

    // 0x18081b432: xor rax, r9
    rax = t180;

    // 0x18081b435: imul rax, r9
    rax = t181;

    // 0x18081b439: mov rcx, rax
    rcx = v11621;

    // 0x18081b43c: shr rcx, 0x3c
    rcx = t182;

    // 0x18081b440: mov r10, rax
    r10 = v11621;

    // 0x18081b443: shr r10, 0x20
    r10 = t183;

    // 0x18081b447: shr r10, cl
    r10 = t184;

    // 0x18081b44a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10063;

    // 0x18081b456: xor r10, rax
    r10 = t185;

    // 0x18081b459: imul r10, r9
    r10 = t186;

    // 0x18081b45d: xor r10, rdx
    r10 = t187;

    // 0x18081b467: sub r10, r15
    r10 = t188;

    // 0x18081b46a: sub r10, r12
    r10 = t189;

    // 0x18081b46d: sub r10, r8
    r10 = v11702;

    // 0x18081b470: sub r10, rsi
    r10 = t190;

    // 0x18081b47d: add rdx, r10
    rdx = t191;

    // 0x18081b48a: mov ecx, r13d
    rcx = t192;

    // 0x18081b48d: mov sil, byte ptr [rbp - 1]
    rsi = t193;

    // 0x18081b491: and cl, sil
    rcx = t194;

    // 0x18081b494: and cl, bl
    rcx = t195;

    // 0x18081b496: movzx ecx, cl
    rcx = t196;

    // 0x18081b499: mov rax, qword ptr [rbp - 0x18]
    rax = v9003;

    // 0x18081b49d: and ecx, eax
    rcx = t197;

    // 0x18081b4a3: imul rdx, rcx
    rdx = t198;

    // 0x18081b4a7: add rdi, rdx
    rdi = t199;

    // 0x18081b4aa: and bl, r13b
    rbx = t200;

    // 0x18081b4ad: and bl, sil
    rbx = t201;

    // 0x18081b4b0: movzx esi, bl
    rsi = t202;

    // 0x18081b4b3: and esi, eax
    rsi = t203;

    // 0x18081b4c1: mov r8, qword ptr [rbp - 0xa8]
    r8 = v10971;

    // 0x18081b4cb: mov rax, qword ptr [rbp - 0x20]
    rax = v8825;

    // 0x18081b4d6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v11413;

    // 0x18081b4e4: or rax, rsi
    rax = t204;

    // 0x18081b4e7: or rax, r8
    rax = v11892;

    // 0x18081b4f8: imul rcx, rax
    rcx = t205;

    // 0x18081b506: mul rdx
    rax = t206;
    rdx = t207;

    // 0x18081b509: or rdx, rcx
    rdx = t208;

    // 0x18081b516: add rax, rcx
    rax = t209;

    // 0x18081b523: adc rcx, rdx
    rcx = t210;

    // 0x18081b526: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9083;

    // 0x18081b531: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9029;

    // 0x18081b53f: add rdx, rsi
    rdx = v11965;

    // 0x18081b542: add rdx, rcx
    rdx = v11959;

    // 0x18081b54f: add rcx, rdi
    rcx = t211;

    // 0x18081b552: add rcx, 0x425ff
    rcx = t212;

    // 0x18081b55d: mov r15, qword ptr [rbp - 0x68]
    r15 = v7395;

    // 0x18081b57a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9096;

    // 0x18081b581: imul r9, r8
    r9 = t213;

    // 0x18081b585: mov r10, qword ptr [rbp - 0x50]
    r10 = v10676;

    // 0x18081b589: mov r12, r10
    r12 = v12064;

    // 0x18081b58c: mov r11, qword ptr [rbp - 0x60]
    r11 = v10554;

    // 0x18081b590: or r12, r11
    r12 = v12068;

    // 0x18081b593: mov rsi, r12
    rsi = v12070;

    // 0x18081b596: imul rsi, r8
    rsi = v12058;

    // 0x18081b5a4: mov rax, rsi
    rax = v12079;

    // 0x18081b5a7: imul rax, rcx
    rax = t214;

    // 0x18081b5ab: add rax, r9
    rax = t215;

    // 0x18081b5ae: imul rsi, rdi
    rsi = t216;

    // 0x18081b5bc: imul rdi, r8
    rdi = t217;

    // 0x18081b5c0: add rdi, rsi
    rdi = t218;

    // 0x18081b5c3: mov r13, qword ptr [rbp - 0x48]
    r13 = v10930;

    // 0x18081b5c7: imul rdi, r13
    rdi = v12109;

    // 0x18081b5cb: add rax, rdi
    rax = t219;

    // 0x18081b5ce: sub rsi, rdi
    rsi = t220;

    // 0x18081b5d1: mov rdi, r8
    rdi = v12058;

    // 0x18081b5d4: imul rdi, rcx
    rdi = t221;

    // 0x18081b5db: imul rcx, r8
    rcx = t222;

    // 0x18081b5e9: imul r9, r8
    r9 = t223;

    // 0x18081b5ed: add rdi, rsi
    rdi = t224;

    // 0x18081b5f0: add rcx, qword ptr [rbp - 0x88]
    rcx = v12152;

    // 0x18081b5f7: add rcx, rsi
    rcx = t225;

    // 0x18081b5fa: add r9, rsi
    r9 = t226;

    // 0x18081b5fd: mov r8, qword ptr [rbp - 0x40]
    r8 = v11360;

    // 0x18081b605: add rax, rdi
    rax = v12123;

    // 0x18081b608: sub rcx, rdi
    rcx = v12178;

    // 0x18081b60b: sub r9, rdi
    r9 = v12186;

    // 0x18081b60e: mov rdx, rbx
    rdx = v11872;

    // 0x18081b611: imul rcx, rbx
    rcx = v12208;

    // 0x18081b615: add rax, rcx
    rax = t227;

    // 0x18081b618: sub r9, rcx
    r9 = t228;

    // 0x18081b61b: mov r14, qword ptr [rbp - 0x28]
    r14 = v11778;

    // 0x18081b61f: imul r9, r14
    r9 = t229;

    // 0x18081b623: add r9, rax
    r9 = t230;

    // 0x18081b62a: mov rax, qword ptr [rbp - 0xc0]
    rax = v10129;

    // 0x18081b638: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v10320;

    // 0x18081b650: mov rax, qword ptr [rbp - 0xc8]
    rax = v9122;

    // 0x18081b657: imul rdi, rax
    rdi = t231;

    // 0x18081b65b: mov rcx, r13
    rcx = v12117;

    // 0x18081b661: mov r9, r8
    r9 = v12194;

    // 0x18081b664: or r9, r10
    r9 = v12064;

    // 0x18081b667: mov r8, r9
    r8 = v12310;

    // 0x18081b66a: or r8, rcx
    r8 = v12301;

    // 0x18081b670: mov r10, r8
    r10 = v12319;

    // 0x18081b677: imul rbx, rax
    rbx = v12293;

    // 0x18081b67b: mov r11, rbx
    r11 = v12346;

    // 0x18081b688: imul r11, r8
    r11 = t232;

    // 0x18081b68c: add r11, rdi
    r11 = t233;

    // 0x18081b68f: imul rbx, rsi
    rbx = t234;

    // 0x18081b693: imul rax, r8
    rax = t235;

    // 0x18081b697: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9823;

    // 0x18081b69e: add rsi, rbx
    rsi = t236;

    // 0x18081b6a1: add rax, rbx
    rax = t237;

    // 0x18081b6a4: imul rsi, rdx
    rsi = v12376;

    // 0x18081b6a8: add r11, rsi
    r11 = t238;

    // 0x18081b6ab: sub rax, rsi
    rax = t239;

    // 0x18081b6ae: imul rax, r14
    rax = t240;

    // 0x18081b6b2: mov r8, r14
    r8 = v12246;

    // 0x18081b6b5: add rax, r11
    rax = t241;

    // 0x18081b6ca: mov rax, qword ptr [rbp - 0x108]
    rax = v9135;

    // 0x18081b6d1: imul rbx, rax
    rbx = t242;

    // 0x18081b6d5: mov rdi, r10
    rdi = v12333;

    // 0x18081b6d8: imul rdi, rax
    rdi = v12441;

    // 0x18081b6ea: imul rsi, rdi
    rsi = t243;

    // 0x18081b6ee: add rsi, rbx
    rsi = t244;

    // 0x18081b6f1: imul rdi, r11
    rdi = t245;

    // 0x18081b6f5: imul r14, rax
    r14 = t246;

    // 0x18081b6f9: mov r13, qword ptr [rbp - 0xf0]
    r13 = v8823;

    // 0x18081b700: mov r11, qword ptr [rbp - 0x100]
    r11 = v9440;

    // 0x18081b70a: add r11, r14
    r11 = t247;

    // 0x18081b70d: mov rbx, r11
    rbx = v12489;

    // 0x18081b71a: add r11, rbx
    r11 = t248;

    // 0x18081b727: imul rbx, rax
    rbx = t249;

    // 0x18081b72b: add r11, rdi
    r11 = t250;

    // 0x18081b72e: add rbx, rdi
    rbx = t251;

    // 0x18081b731: mov rax, rdx
    rax = v12224;

    // 0x18081b734: imul r11, rdx
    r11 = v12515;

    // 0x18081b738: add rsi, r11
    rsi = t252;

    // 0x18081b73b: sub rbx, r11
    rbx = t253;

    // 0x18081b73e: mov rdi, r8
    rdi = v12416;

    // 0x18081b741: imul rbx, r8
    rbx = t254;

    // 0x18081b745: add rbx, rsi
    rbx = t255;

    // 0x18081b748: mov rdx, r15
    rdx = v12019;

    // 0x18081b755: mov r8, rax
    r8 = v12531;

    // 0x18081b758: or rcx, r9
    rcx = v12580;

    // 0x18081b75b: mov rsi, rcx
    rsi = v12589;

    // 0x18081b75e: or rsi, rdi
    rsi = t256;

    // 0x18081b761: mov r15, rdi
    r15 = v12553;

    // 0x18081b76e: imul rdi, rsi
    rdi = t257;

    // 0x18081b77c: add rsi, rdi
    rsi = t258;

    // 0x18081b78e: mov rax, qword ptr [rbp - 0x118]
    rax = v9161;

    // 0x18081b795: mov rsi, rax
    rsi = v12638;

    // 0x18081b798: and rsi, 0xffffffffffffff00
    rsi = t259;

    // 0x18081b79f: add rsi, qword ptr [rbp - 0x30]
    rsi = t260;

    // 0x18081b7ad: imul rdi, rsi
    rdi = t261;

    // 0x18081b7b1: add rdi, rax
    rdi = t262;

    // 0x18081b7be: imul rbx, rsi
    rbx = t263;

    // 0x18081b7cc: imul r11, rsi
    r11 = t264;

    // 0x18081b7d0: mov r10, qword ptr [rbp - 0x78]
    r10 = v10337;

    // 0x18081b7d4: mov rsi, r10
    rsi = v12683;

    // 0x18081b7d7: or rsi, r12
    rsi = v12070;

    // 0x18081b7da: imul rsi, rdi
    rsi = v12663;

    // 0x18081b7de: add rbx, rsi
    rbx = t265;

    // 0x18081b7e1: sub r11, rsi
    r11 = t266;

    // 0x18081b7e4: sub rdi, rsi
    rdi = t267;

    // 0x18081b7e7: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10930;

    // 0x18081b7eb: imul r11, rsi
    r11 = v12706;

    // 0x18081b7ef: add rbx, r11
    rbx = t268;

    // 0x18081b7f2: sub rdi, r11
    rdi = t269;

    // 0x18081b7f5: mov rax, r15
    rax = v12605;

    // 0x18081b7f8: or rax, r8
    rax = t270;

    // 0x18081b7ff: mov r11, qword ptr [rbp - 0x40]
    r11 = v11360;

    // 0x18081b803: or r11, rax
    r11 = v12746;

    // 0x18081b806: imul rdi, r11
    rdi = t271;

    // 0x18081b80a: add rdi, rbx
    rdi = t272;

    // 0x18081b81e: mov r8, r13
    r8 = v12477;

    // 0x18081b82f: mov rax, qword ptr [rbp - 0x128]
    rax = v9174;

    // 0x18081b836: imul rbx, rax
    rbx = t273;

    // 0x18081b83a: add rbx, rdi
    rbx = t274;

    // 0x18081b83d: add rdi, rax
    rdi = t275;

    // 0x18081b84a: add rbx, r14
    rbx = t276;

    // 0x18081b851: sub rdi, rbx
    rdi = v12820;

    // 0x18081b854: add rdi, r14
    rdi = t277;

    // 0x18081b857: mov r14, rdi
    r14 = v12850;

    // 0x18081b85a: imul r14, r12
    r14 = v12858;

    // 0x18081b86c: sub r13, rbx
    r13 = v12866;

    // 0x18081b86f: sub r13, r14
    r13 = t278;

    // 0x18081b87c: add rax, r13
    rax = t279;

    // 0x18081b87f: imul rax, rsi
    rax = v12888;

    // 0x18081b883: sub rdi, r14
    rdi = t280;

    // 0x18081b886: sub rdi, rax
    rdi = t281;

    // 0x18081b889: imul rdi, r11
    rdi = t282;

    // 0x18081b89b: add rbx, r11
    rbx = v12922;

    // 0x18081b89e: add rbx, r14
    rbx = t283;

    // 0x18081b8a1: add rbx, rax
    rbx = t284;

    // 0x18081b8ae: add rax, rbx
    rax = t285;

    // 0x18081b8b1: add rax, rdi
    rax = t286;

    // 0x18081b8c9: mov rsi, qword ptr [rbp - 0x130]
    rsi = v9187;

    // 0x18081b8d0: imul rbx, rsi
    rbx = t287;

    // 0x18081b8d4: mov r14, qword ptr [rbp - 0x10]
    r14 = v12319;

    // 0x18081b8d8: imul r14, rsi
    r14 = v12983;

    // 0x18081b8ea: imul rdi, r14
    rdi = t288;

    // 0x18081b8ee: add rdi, rbx
    rdi = t289;

    // 0x18081b8f1: imul r14, rax
    r14 = t290;

    // 0x18081b8f5: imul r11, rsi
    r11 = t291;

    // 0x18081b903: imul rax, rsi
    rax = t292;

    // 0x18081b907: add r11, qword ptr [rbp - 0x38]
    r11 = v13015;

    // 0x18081b90b: add r11, r14
    r11 = t293;

    // 0x18081b90e: add rax, r14
    rax = t294;

    // 0x18081b911: mov r13, qword ptr [rbp - 0x58]
    r13 = v11413;

    // 0x18081b915: imul r11, r13
    r11 = v13033;

    // 0x18081b919: add rdi, r11
    rdi = t295;

    // 0x18081b91c: sub rax, r11
    rax = t296;

    // 0x18081b91f: imul rax, r15
    rax = t297;

    // 0x18081b923: add rax, rdi
    rax = t298;

    // 0x18081b937: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9200;

    // 0x18081b93b: imul rax, rdi
    rax = t299;

    // 0x18081b93f: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9385;

    // 0x18081b946: sub rdi, rsi
    rdi = t300;

    // 0x18081b949: or rcx, r10
    rcx = v12589;

    // 0x18081b94c: imul rcx, rdi
    rcx = v13104;

    // 0x18081b950: sub rax, rsi
    rax = t301;

    // 0x18081b953: sub rax, rcx
    rax = t302;

    // 0x18081b956: imul rax, r15
    rax = t303;

    // 0x18081b95a: add rax, rcx
    rax = t304;

    // 0x18081b95d: add rax, rsi
    rax = t305;

    // 0x18081b97f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v9213;

    // 0x18081b9a1: mov r14, r10
    r14 = v12683;

    // 0x18081b9a4: sub rcx, rax
    rcx = v13172;

    // 0x18081b9c6: imul r12, rsi
    r12 = v13224;

    // 0x18081b9ca: sub rcx, rax
    rcx = v13240;

    // 0x18081b9dd: mov r8, qword ptr [rbp - 0x48]
    r8 = v10930;

    // 0x18081b9e1: imul rbx, r8
    rbx = v13266;

    // 0x18081b9eb: add rdi, qword ptr [rbp - 0x88]
    rdi = v13194;

    // 0x18081b9f5: sub rdi, rax
    rdi = v13304;

    // 0x18081b9f8: add rax, r11
    rax = v13234;

    // 0x18081b9fe: mov rcx, rsi
    rcx = v13288;

    // 0x18081ba01: mov r10, qword ptr [rbp - 0x40]
    r10 = v11360;

    // 0x18081ba09: sub rdi, rcx
    rdi = v13312;

    // 0x18081ba12: mov rdx, rsi
    rdx = v13288;

    // 0x18081ba15: sub rdx, rcx
    rdx = v13368;

    // 0x18081ba18: add rax, rcx
    rax = v13360;

    // 0x18081ba1b: imul rdi, r13
    rdi = v13352;

    // 0x18081ba32: imul rdx, r15
    rdx = t306;

    // 0x18081ba36: add rcx, rdx
    rcx = v13416;

    // 0x18081ba39: mov r12, qword ptr [rbp - 0x68]
    r12 = v7395;

    // 0x18081ba4f: mov r13, qword ptr [rbp - 0x148]
    r13 = v9226;

    // 0x18081ba56: imul rcx, r13
    rcx = t307;

    // 0x18081ba5a: mov rdx, r14
    rdx = v13214;

    // 0x18081ba6f: add rax, rcx
    rax = v13445;

    // 0x18081ba8a: mov r11, r13
    r11 = v13443;

    // 0x18081ba8d: imul r11, rdx
    r11 = t308;

    // 0x18081ba91: mov r15, qword ptr [rbp - 0x80]
    r15 = v9278;

    // 0x18081baa6: add rdi, r11
    rdi = v13479;

    // 0x18081baa9: add r11, rcx
    r11 = v13479;

    // 0x18081baac: add rdi, rbx
    rdi = v13493;

    // 0x18081baaf: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10554;

    // 0x18081bab3: imul rdi, rsi
    rdi = v13509;

    // 0x18081bab7: sub rbx, rdi
    rbx = t309;

    // 0x18081baba: add r11, rbx
    r11 = t310;

    // 0x18081bac2: mov rcx, r10
    rcx = v13338;

    // 0x18081bac5: or rcx, r8
    rcx = v13274;

    // 0x18081bacb: imul rdx, r13
    rdx = t311;

    // 0x18081bacf: add rdx, rbx
    rdx = t312;

    // 0x18081bad2: sub rdx, r11
    rdx = v13563;

    // 0x18081bad5: imul rdx, rcx
    rdx = v13571;

    // 0x18081bae3: imul rcx, r13
    rcx = t313;

    // 0x18081bae7: add rcx, rbx
    rcx = t314;

    // 0x18081baea: sub rcx, r11
    rcx = v13589;

    // 0x18081baed: sub rcx, rdx
    rcx = t315;

    // 0x18081baf0: imul rcx, qword ptr [rbp - 0x30]
    rcx = t316;

    // 0x18081baf5: add rdi, rax
    rdi = t317;

    // 0x18081baf8: add rdi, r11
    rdi = v13617;

    // 0x18081bafb: add rdi, rdx
    rdi = t318;

    // 0x18081bafe: add rdi, rcx
    rdi = t319;

    // 0x18081bb13: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9239;

    // 0x18081bb1a: imul rcx, rdi
    rcx = t320;

    // 0x18081bb1e: mov rdx, rsi
    rdx = v13517;

    // 0x18081bb21: mov r11, rsi
    r11 = v13517;

    // 0x18081bb24: imul rdx, rdi
    rdx = v13662;

    // 0x18081bb32: imul rax, rdx
    rax = t321;

    // 0x18081bb36: add rax, rcx
    rax = t322;

    // 0x18081bb43: imul rcx, rdx
    rcx = t323;

    // 0x18081bb55: imul rsi, rdi
    rsi = t324;

    // 0x18081bb59: add rsi, rcx
    rsi = t325;

    // 0x18081bb5c: or r9, r8
    r9 = v13274;

    // 0x18081bb5f: mov r10, r8
    r10 = v13274;

    // 0x18081bb62: imul r9, rsi
    r9 = v13704;

    // 0x18081bb66: imul rdx, rdi
    rdx = t326;

    // 0x18081bb6a: add rdx, qword ptr [rbp - 0x38]
    rdx = v13725;

    // 0x18081bb78: imul rsi, rdi
    rsi = t327;

    // 0x18081bb7c: sub rcx, r9
    rcx = t328;

    // 0x18081bb7f: add rdx, rcx
    rdx = t329;

    // 0x18081bb82: add rsi, rcx
    rsi = t330;

    // 0x18081bb85: add r9, rax
    r9 = t331;

    // 0x18081bb88: mov r13, qword ptr [rbp - 0x58]
    r13 = v11413;

    // 0x18081bb8c: imul rdx, r13
    rdx = v13751;

    // 0x18081bb90: sub rsi, rdx
    rsi = t332;

    // 0x18081bb93: add r9, rdx
    r9 = t333;

    // 0x18081bb96: mov r14, qword ptr [rbp - 0x28]
    r14 = v11778;

    // 0x18081bb9a: imul rsi, r14
    rsi = t334;

    // 0x18081bb9e: add r9, rsi
    r9 = t335;

    // 0x18081bbb3: mov rax, qword ptr [rbp - 0x18]
    rax = v11899;

    // 0x18081bbb7: imul rcx, rax
    rcx = t336;

    // 0x18081bbc5: mul rdx
    rax = t337;
    rdx = t338;

    // 0x18081bbc8: or rdx, rcx
    rdx = t339;

    // 0x18081bbd5: add rax, rcx
    rax = t340;

    // 0x18081bbe2: adc rcx, rdx
    rcx = t341;

    // 0x18081bbe5: mov rdx, qword ptr [rbp - 0x160]
    rdx = v9265;

    // 0x18081bbf0: mov rsi, qword ptr [rbp - 0x168]
    rsi = v9252;

    // 0x18081bbfe: add rdx, rsi
    rdx = v13872;

    // 0x18081bc01: add rdx, rcx
    rdx = v13866;

    // 0x18081bc22: mov r8, qword ptr [rbp - 0x78]
    r8 = v10337;

    // 0x18081bc26: mov rdx, r8
    rdx = v13925;

    // 0x18081bc3b: add rax, rcx
    rax = v13921;

    // 0x18081bc5a: add rdx, rcx
    rdx = v13949;

    // 0x18081bc61: add rax, rdx
    rax = v13967;

    // 0x18081bc64: sub rcx, rdx
    rcx = v13949;

    // 0x18081bc75: add rdx, rcx
    rdx = v13979;

    // 0x18081bc78: mov rdi, rdx
    rdi = v13993;

    // 0x18081bc8e: add rsi, rcx
    rsi = v13979;

    // 0x18081bc91: sub rsi, rdi
    rsi = v14013;

    // 0x18081bc9c: add rax, r9
    rax = v14033;

    // 0x18081bc9f: sub rdx, r9
    rdx = v13993;

    // 0x18081bcbe: add r11, rcx
    r11 = v13979;

    // 0x18081bcc1: add r9, rcx
    r9 = v13979;

    // 0x18081bcc4: sub r11, rdi
    r11 = v14063;

    // 0x18081bcc7: sub r9, rdi
    r9 = v14071;

    // 0x18081bcca: sub r11, rsi
    r11 = v14079;

    // 0x18081bccd: sub r9, rsi
    r9 = v14087;

    // 0x18081bcd0: mov r15, qword ptr [rbp - 0x40]
    r15 = v11360;

    // 0x18081bcd8: add rax, rdx
    rax = v14113;

    // 0x18081bcdb: sub r11, rdx
    r11 = v14095;

    // 0x18081bcde: sub r9, rdx
    r9 = v14103;

    // 0x18081bce5: add rax, r11
    rax = v14141;

    // 0x18081bce8: sub r9, r11
    r9 = v14133;

    // 0x18081bcef: add r9, rax
    r9 = v14145;

    // 0x18081bd04: mov rdi, qword ptr [rbp - 0x170]
    rdi = v9280;

    // 0x18081bd0b: imul rcx, rdi
    rcx = t342;

    // 0x18081bd0f: mov rdx, r8
    rdx = v13925;

    // 0x18081bd24: add rax, rcx
    rax = v14188;

    // 0x18081bd43: imul rcx, rdi
    rcx = t343;

    // 0x18081bd47: imul rdi, rdx
    rdi = t344;

    // 0x18081bd4b: add rdi, qword ptr [rbp - 0x90]
    rdi = t345;

    // 0x18081bd52: add rcx, rsi
    rcx = v14222;

    // 0x18081bd55: add rdi, rsi
    rdi = v14230;

    // 0x18081bd58: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12319;

    // 0x18081bd5c: imul rdx, rcx
    rdx = v14238;

    // 0x18081bd60: add rax, rdx
    rax = t346;

    // 0x18081bd63: sub rdi, rdx
    rdi = t347;

    // 0x18081bd66: sub rcx, rdx
    rcx = t348;

    // 0x18081bd69: imul rdi, r13
    rdi = v14268;

    // 0x18081bd6d: add rax, rdi
    rax = t349;

    // 0x18081bd70: sub rcx, rdi
    rcx = t350;

    // 0x18081bd73: mov r9, r14
    r9 = v13797;

    // 0x18081bd76: imul rcx, r14
    rcx = t351;

    // 0x18081bd7a: add rcx, rax
    rcx = t352;

    // 0x18081bd8f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11899;

    // 0x18081bd93: imul rax, rcx
    rax = t353;

    // 0x18081bda1: imul rdx, rcx
    rdx = t354;

    // 0x18081bdaf: add rcx, rdx
    rcx = t355;

    // 0x18081bdbc: adc rsi, rax
    rsi = t356;

    // 0x18081bdbf: mov rdx, qword ptr [rbp - 0x178]
    rdx = v9306;

    // 0x18081bdca: mov rax, rcx
    rax = v14345;

    // 0x18081bdd0: mov rdi, qword ptr [rbp - 0x180]
    rdi = v9293;

    // 0x18081bddb: add rdx, rdi
    rdx = v14378;

    // 0x18081bdde: add rdx, rsi
    rdx = v14365;

    // 0x18081be02: mov r10, r8
    r10 = v13925;

    // 0x18081be13: sub rax, rcx
    rax = v14436;

    // 0x18081be16: mov r8, qword ptr [rbp - 0x60]
    r8 = v10554;

    // 0x18081be1a: imul rax, r8
    rax = v14438;

    // 0x18081be1e: add rax, rcx
    rax = v14448;

    // 0x18081be2e: mov r11, qword ptr [rbp - 0x48]
    r11 = v10930;

    // 0x18081be32: imul rcx, r11
    rcx = v14462;

    // 0x18081be36: mov rdx, qword ptr [rbp - 0x120]
    rdx = v11206;

    // 0x18081be43: mov rsi, rdx
    rsi = v14486;

    // 0x18081be53: mov r14, r15
    r14 = v14111;

    // 0x18081be5a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v11676;

    // 0x18081be61: sub rsi, rax
    rsi = t357;

    // 0x18081be64: sub rsi, rcx
    rsi = t358;

    // 0x18081be67: sub rsi, rdx
    rsi = v14522;

    // 0x18081be6a: mov rdi, rsi
    rdi = v14530;

    // 0x18081be77: add rsi, rdi
    rsi = t359;

    // 0x18081be84: add rax, rdx
    rax = v14558;

    // 0x18081be94: imul rsi, r9
    rsi = t360;

    // 0x18081be98: mov rbx, r9
    rbx = v14304;

    // 0x18081be9b: add rcx, rsi
    rcx = t361;

    // 0x18081beb4: add rax, qword ptr [rbp - 0x188]
    rax = v9109;

    // 0x18081bed3: add r15, rcx
    r15 = v14629;

    // 0x18081bed6: imul r15, r8
    r15 = v14631;

    // 0x18081beef: sub rcx, rdx
    rcx = v14643;

    // 0x18081beff: imul rsi, r11
    rsi = v14675;

    // 0x18081bf17: sub rcx, rdi
    rcx = v14687;

    // 0x18081bf27: imul r9, r13
    r9 = v14719;

    // 0x18081bf3b: imul r10, rbx
    r10 = t362;

    // 0x18081bf3f: mov rcx, r15
    rcx = v14639;

    // 0x18081bf45: add rcx, rdx
    rcx = v14755;

    // 0x18081bf4b: add rcx, rdi
    rcx = v14771;

    // 0x18081bf51: add rcx, r10
    rcx = t363;

    // 0x18081bf5e: add rax, rcx
    rax = t364;

    // 0x18081bf61: add rax, qword ptr [rbp - 0x20]
    rax = t365;

    // 0x18081bf6c: pop rbp
    rbp = v8796;

    // 0x1803af487: mov rsp, r12
    rsp = v13428;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12252;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12418;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12559;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v12623;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12777;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12960;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13075;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13151;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13420;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13641;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13803;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14165;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14310;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v14853;

    // 0x180019c53: mov rbp, rdx
    rbp = v14863;

    // 0x180019c56: mov rsi, rcx
    rsi = v14861;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v11591;

    // 0x180019c6b: mov rdi, r9
    rdi = v14875;

    // 0x180019c6e: imul rdi, rdx
    rdi = t366;

    // 0x180019c72: mov r8, rdi
    r8 = v15041;

    // 0x180019c75: shr r8, 0x20
    r8 = t367;

    // 0x180019c79: mov rcx, rdi
    rcx = v15041;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t368;

    // 0x180019c80: shr r8, cl
    r8 = t369;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v15080;

    // 0x180019c97: sub rcx, r12
    rcx = v15082;

    // 0x180019ca3: xor rdi, r8
    rdi = t370;

    // 0x180019ca6: imul rdi, rdx
    rdi = t371;

    // 0x180019caa: xor rdi, r9
    rdi = t372;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v15078;

    // 0x180019cb8: sub rcx, r13
    rcx = v15132;

    // 0x180019cc4: sub rax, r13
    rax = v15080;

    // 0x180019cd1: imul rcx, rdi
    rcx = t373;

    // 0x180019cdf: xor r15, rcx
    r15 = t374;

    // 0x180019ce7: mov rbp, rax
    rbp = v15155;

    // 0x180019cea: mov ecx, r15d
    rcx = t375;

    // 0x180019cfa: imul rcx, rdi
    rcx = t376;

    // 0x180019d08: xor rdx, rcx
    rdx = t377;

    // 0x180019d0b: mov rcx, rdx
    rcx = v15209;

    // 0x180019d0e: xor rcx, rbp
    rcx = v15216;

    // 0x180019d11: add rbp, rax
    rbp = v15155;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v15153;

    // 0x180019d23: cmova rbp, rdx
    rbp = t378;

    // 0x180019d31: imul rax, rdi
    rax = t379;

    // 0x180019d44: xor rcx, r9
    rcx = t380;

    // 0x180019d47: xor rcx, rax
    rcx = t381;

    // 0x180019d54: imul rax, rdi
    rax = t382;

    // 0x180019d5f: sub r8, rax
    r8 = t383;

    // 0x180019d62: mov rdx, rbp
    rdx = v15262;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t384;
    *(uint8_t*)0x7fff001fee4e = t385;
    *(uint8_t*)0x7fff001fee4d = t386;
    *(uint8_t*)0x7fff001fee4c = t387;
    *(uint8_t*)0x7fff001fee4b = t388;
    *(uint8_t*)0x7fff001fee4a = t389;
    *(uint8_t*)0x7fff001fee49 = t390;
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
    *(uint8_t*)0x7fff001fee7f = t391;
    *(uint8_t*)0x7fff001fee7e = t392;
    *(uint8_t*)0x7fff001fee7d = t393;
    *(uint8_t*)0x7fff001fee7c = t394;
    *(uint8_t*)0x7fff001fee7b = t395;
    *(uint8_t*)0x7fff001fee7a = t396;
    *(uint8_t*)0x7fff001fee79 = t397;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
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
    *(uint8_t*)0x7fff001feebf = t405;
    *(uint8_t*)0x7fff001feebe = t406;
    *(uint8_t*)0x7fff001feebd = t407;
    *(uint8_t*)0x7fff001feebc = t408;
    *(uint8_t*)0x7fff001feebb = t409;
    *(uint8_t*)0x7fff001feeba = t410;
    *(uint8_t*)0x7fff001feeb9 = t411;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t412;
    *(uint8_t*)0x7fff001feec6 = t413;
    *(uint8_t*)0x7fff001feec5 = t414;
    *(uint8_t*)0x7fff001feec4 = t415;
    *(uint8_t*)0x7fff001feec3 = t416;
    *(uint8_t*)0x7fff001feec2 = t417;
    *(uint8_t*)0x7fff001feec1 = t418;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t419;
    *(uint8_t*)0x7fff001feee6 = t420;
    *(uint8_t*)0x7fff001feee5 = t421;
    *(uint8_t*)0x7fff001feee4 = t422;
    *(uint8_t*)0x7fff001feee3 = t423;
    *(uint8_t*)0x7fff001feee2 = t424;
    *(uint8_t*)0x7fff001feee1 = t425;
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
    *(uint8_t*)0x7fff001feeff = t426;
    *(uint8_t*)0x7fff001feefe = t427;
    *(uint8_t*)0x7fff001feefd = t428;
    *(uint8_t*)0x7fff001feefc = t429;
    *(uint8_t*)0x7fff001feefb = t430;
    *(uint8_t*)0x7fff001feefa = t431;
    *(uint8_t*)0x7fff001feef9 = t432;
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
    *(uint8_t*)0x7fff001fef0f = t433;
    *(uint8_t*)0x7fff001fef0e = t434;
    *(uint8_t*)0x7fff001fef0d = t435;
    *(uint8_t*)0x7fff001fef0c = t436;
    *(uint8_t*)0x7fff001fef0b = t437;
    *(uint8_t*)0x7fff001fef0a = t438;
    *(uint8_t*)0x7fff001fef09 = t439;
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
    *(uint8_t*)0x7fff001fef37 = t440;
    *(uint8_t*)0x7fff001fef36 = t441;
    *(uint8_t*)0x7fff001fef35 = t442;
    *(uint8_t*)0x7fff001fef34 = t443;
    *(uint8_t*)0x7fff001fef33 = t444;
    *(uint8_t*)0x7fff001fef32 = t445;
    *(uint8_t*)0x7fff001fef31 = t446;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t447;
    *(uint8_t*)0x7fff001fef66 = t448;
    *(uint8_t*)0x7fff001fef65 = t449;
    *(uint8_t*)0x7fff001fef64 = t450;
    *(uint8_t*)0x7fff001fef63 = t451;
    *(uint8_t*)0x7fff001fef62 = t452;
    *(uint8_t*)0x7fff001fef61 = t453;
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
    *(uint8_t*)0x7fff001fef7f = t454;
    *(uint8_t*)0x7fff001fef7e = t455;
    *(uint8_t*)0x7fff001fef7d = t456;
    *(uint8_t*)0x7fff001fef7c = t457;
    *(uint8_t*)0x7fff001fef7b = t458;
    *(uint8_t*)0x7fff001fef7a = t459;
    *(uint8_t*)0x7fff001fef79 = t460;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t461;
    *(uint8_t*)0x7fff001fefbe = t462;
    *(uint8_t*)0x7fff001fefbd = t463;
    *(uint8_t*)0x7fff001fefbc = t464;
    *(uint8_t*)0x7fff001fefbb = t465;
    *(uint8_t*)0x7fff001fefba = t466;
    *(uint8_t*)0x7fff001fefb9 = t467;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ff518: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808ddd6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808ddd80: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18081aa90: push rbp
    *(uint8_t*)0x7fff001fee37 = t461;
    *(uint8_t*)0x7fff001fee36 = t462;
    *(uint8_t*)0x7fff001fee35 = t463;
    *(uint8_t*)0x7fff001fee34 = t464;
    *(uint8_t*)0x7fff001fee33 = t465;
    *(uint8_t*)0x7fff001fee32 = t466;
    *(uint8_t*)0x7fff001fee31 = t467;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18081aac2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd451694aa55c093;

    // 0x18081aad5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd451694aa55c094;

    // 0x18081ab0a: cmp r15, r9
    *(bytes<0>*)<sym> = 0xd0562a58479dba6b;

    // 0x18081ab1d: cmp r15, r9
    *(bytes<0>*)<sym> = 0xd0562a58479dba6c;

    // 0x18081ab47: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2903;

    // 0x18081ab57: cmp r15, r9
    *(bytes<0>*)<sym> = 0x8360ad0e203f0f54;

    // 0x18081ab6b: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v2998;

    // 0x18081ab7c: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3027;

    // 0x18081ab8f: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v3052;

    // 0x18081ab9b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t468;
    *(uint8_t*)0x7fff001fed4e = t469;
    *(uint8_t*)0x7fff001fed4d = t470;
    *(uint8_t*)0x7fff001fed4c = t471;
    *(uint8_t*)0x7fff001fed4b = t472;
    *(uint8_t*)0x7fff001fed4a = t473;
    *(uint8_t*)0x7fff001fed49 = t474;
    *(uint64_t*)0x7fff001fed48 = v3065;

    // 0x18081aba7: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v3078;

    // 0x18081abb3: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t475;
    *(uint8_t*)0x7fff001fed6e = t476;
    *(uint8_t*)0x7fff001fed6d = t477;
    *(uint8_t*)0x7fff001fed6c = t478;
    *(uint8_t*)0x7fff001fed6b = t479;
    *(uint8_t*)0x7fff001fed6a = t480;
    *(uint8_t*)0x7fff001fed69 = t481;
    *(uint64_t*)0x7fff001fed68 = v3091;

    // 0x18081abc2: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t482;
    *(uint8_t*)0x7fff001fed2e = t483;
    *(uint8_t*)0x7fff001fed2d = t484;
    *(uint8_t*)0x7fff001fed2c = t485;
    *(uint8_t*)0x7fff001fed2b = t486;
    *(uint8_t*)0x7fff001fed2a = t487;
    *(uint8_t*)0x7fff001fed29 = t488;
    *(uint64_t*)0x7fff001fed28 = v3104;

    // 0x18081abd1: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v3117;

    // 0x18081abe0: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t489;
    *(uint8_t*)0x7fff001fed1e = t490;
    *(uint8_t*)0x7fff001fed1d = t491;
    *(uint8_t*)0x7fff001fed1c = t492;
    *(uint8_t*)0x7fff001fed1b = t493;
    *(uint8_t*)0x7fff001fed1a = t494;
    *(uint8_t*)0x7fff001fed19 = t495;
    *(uint64_t*)0x7fff001fed18 = v3130;

    // 0x18081abef: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t496;
    *(uint8_t*)0x7fff001fed0e = t497;
    *(uint8_t*)0x7fff001fed0d = t498;
    *(uint8_t*)0x7fff001fed0c = t499;
    *(uint8_t*)0x7fff001fed0b = t500;
    *(uint8_t*)0x7fff001fed0a = t501;
    *(uint8_t*)0x7fff001fed09 = t502;
    *(uint64_t*)0x7fff001fed08 = v3143;

    // 0x18081abfe: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t503;
    *(uint8_t*)0x7fff001fed06 = t504;
    *(uint8_t*)0x7fff001fed05 = t505;
    *(uint8_t*)0x7fff001fed04 = t506;
    *(uint8_t*)0x7fff001fed03 = t507;
    *(uint8_t*)0x7fff001fed02 = t508;
    *(uint8_t*)0x7fff001fed01 = t509;
    *(uint64_t*)0x7fff001fed00 = v3156;

    // 0x18081ac0d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t510;
    *(uint8_t*)0x7fff001fedc6 = t511;
    *(uint8_t*)0x7fff001fedc5 = t512;
    *(uint8_t*)0x7fff001fedc4 = t513;
    *(uint8_t*)0x7fff001fedc3 = t514;
    *(uint8_t*)0x7fff001fedc2 = t515;
    *(uint8_t*)0x7fff001fedc1 = t516;
    *(uint64_t*)0x7fff001fedc0 = v3169;

    // 0x18081ac19: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v3182;

    // 0x18081ac28: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t517;
    *(uint8_t*)0x7fff001fecee = t518;
    *(uint8_t*)0x7fff001feced = t519;
    *(uint8_t*)0x7fff001fecec = t520;
    *(uint8_t*)0x7fff001feceb = t521;
    *(uint8_t*)0x7fff001fecea = t522;
    *(uint8_t*)0x7fff001fece9 = t523;
    *(uint64_t*)0x7fff001fece8 = v3195;

    // 0x18081ac37: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t524;
    *(uint8_t*)0x7fff001fece6 = t525;
    *(uint8_t*)0x7fff001fece5 = t526;
    *(uint8_t*)0x7fff001fece4 = t527;
    *(uint8_t*)0x7fff001fece3 = t528;
    *(uint8_t*)0x7fff001fece2 = t529;
    *(uint8_t*)0x7fff001fece1 = t530;
    *(uint64_t*)0x7fff001fece0 = v3208;

    // 0x18081ac46: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v3221;

    // 0x18081ac55: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v3234;

    // 0x18081ac6c: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t531;
    *(uint8_t*)0x7fff001fecc6 = t532;
    *(uint8_t*)0x7fff001fecc5 = t533;
    *(uint8_t*)0x7fff001fecc4 = t534;
    *(uint8_t*)0x7fff001fecc3 = t535;
    *(uint8_t*)0x7fff001fecc2 = t536;
    *(uint8_t*)0x7fff001fecc1 = t537;
    *(uint64_t*)0x7fff001fecc0 = v3249;

    // 0x18081ac7b: mov qword ptr [rbp - 0x180], rdi
    *(uint64_t*)0x7fff001fecb0 = v3262;

    // 0x18081ac8a: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v3275;

    // 0x18081ac9f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3290;

    // 0x18081acdb: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v3354;

    // 0x18081ad15: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3409;

    // 0x18081ad2f: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x18081ad43: mov ecx, r9d
    *(bytes<0>*)<sym> = t538;

    // 0x18081ad46: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3247;

    // 0x18081ad5e: mov byte ptr [rcx + rsi], al
    *(uint8_t*)0x7fff001ff042 = 0x0;

    // 0x18081ada2: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3577;

    // 0x18081adaf: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081adcc: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ae2a: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3761;

    // 0x18081ae4b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t539;
    *(uint8_t*)0x7fff001fed66 = t540;
    *(uint8_t*)0x7fff001fed65 = t541;
    *(uint8_t*)0x7fff001fed64 = t542;
    *(uint8_t*)0x7fff001fed63 = t543;
    *(uint8_t*)0x7fff001fed62 = t544;
    *(uint8_t*)0x7fff001fed61 = t545;
    *(uint64_t*)0x7fff001fed60 = v3792;

    // 0x18081ae5f: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x18081aefe: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2972;

    // 0x18081af06: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4017;

    // 0x18081af0e: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v4032;

    // 0x18081af15: mov qword ptr [rbp - 0x158], r10
    *(uint64_t*)0x7fff001fecd8 = v4047;

    // 0x18081af3e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4098;

    // 0x18081af86: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4185;

    // 0x18081afd1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc1122b3e0dd9dda4;

    // 0x18081afd7: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4289;

    // 0x18081afeb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4306;

    // 0x18081b0a7: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4523;

    // 0x18081b0fe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd8689190a9801d65;

    // 0x18081b115: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4645;

    // 0x18081b1cb: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x18081b1df: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4899;

    // 0x18081b1f6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3c91e6e15c027603;

    // 0x18081b1ff: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4940;

    // 0x18081b23f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf288896b5c8f91;

    // 0x18081b290: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x64f1823e428a2aa0;

    // 0x18081b2c6: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v5175;

    // 0x18081b349: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5329;

    // 0x18081b371: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5382;

    // 0x18081b386: cmp r10, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x18081b389: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t547;
    *(uint8_t*)0x7fff001fee2f = t547;

    // 0x18081b3c6: cmp r10, rax
    *(bytes<0>*)<sym> = t548;

    // 0x18081b409: cmp r9, rax
    *(bytes<0>*)<sym> = t549;

    // 0x18081b41e: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001fed97 = 0x54;
    *(uint8_t*)0x7fff001fed96 = 0x37;
    *(uint8_t*)0x7fff001fed95 = 0x98;
    *(uint8_t*)0x7fff001fed94 = 0x66;
    *(uint8_t*)0x7fff001fed93 = 0x4d;
    *(uint8_t*)0x7fff001fed92 = 0x24;
    *(uint8_t*)0x7fff001fed91 = 0x53;
    *(uint64_t*)0x7fff001fed90 = v5560;

    // 0x18081b452: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5621;

    // 0x18081b460: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t550;
    *(uint8_t*)0x7fff001fed3e = t551;
    *(uint8_t*)0x7fff001fed3d = t552;
    *(uint8_t*)0x7fff001fed3c = t553;
    *(uint8_t*)0x7fff001fed3b = t554;
    *(uint8_t*)0x7fff001fed3a = t555;
    *(uint8_t*)0x7fff001fed39 = t556;
    *(uint64_t*)0x7fff001fed38 = v5645;

    // 0x18081b48a: mov ecx, r13d
    *(bytes<0>*)<sym> = t557;

    // 0x18081b496: movzx ecx, cl
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x18081b49f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5746;

    // 0x18081b4b0: movzx esi, bl
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x18081b4ea: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5866;

    // 0x18081b559: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5967;

    // 0x18081b561: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fee40 = v5967;

    // 0x18081b564: mov qword ptr [r15 + 0x20], rdx
    *(uint64_t*)0x7fff001fee60 = v5949;

    // 0x18081b568: mov qword ptr [r15 + 0x18], rax
    *(uint64_t*)0x7fff001fee58 = v5936;

    // 0x18081b626: mov qword ptr [r15 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t562;
    *(uint8_t*)0x7fff001fee7e = t563;
    *(uint8_t*)0x7fff001fee7d = t564;
    *(uint8_t*)0x7fff001fee7c = t565;
    *(uint8_t*)0x7fff001fee7b = t566;
    *(uint8_t*)0x7fff001fee7a = t567;
    *(uint8_t*)0x7fff001fee79 = t568;
    *(uint64_t*)0x7fff001fee78 = v6219;

    // 0x18081b673: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6286;

    // 0x18081b6b8: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t569;
    *(uint8_t*)0x7fff001feebe = t570;
    *(uint8_t*)0x7fff001feebd = t571;
    *(uint8_t*)0x7fff001feebc = t572;
    *(uint8_t*)0x7fff001feebb = t573;
    *(uint8_t*)0x7fff001feeba = t574;
    *(uint8_t*)0x7fff001feeb9 = t575;
    *(uint64_t*)0x7fff001feeb8 = v6385;

    // 0x18081b74b: mov qword ptr [r15 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t576;
    *(uint8_t*)0x7fff001feec6 = t577;
    *(uint8_t*)0x7fff001feec5 = t578;
    *(uint8_t*)0x7fff001feec4 = t579;
    *(uint8_t*)0x7fff001feec3 = t580;
    *(uint8_t*)0x7fff001feec2 = t581;
    *(uint8_t*)0x7fff001feec1 = t582;
    *(uint64_t*)0x7fff001feec0 = v6526;

    // 0x18081b787: mov qword ptr [rdx + 0x88], rsi
    *(uint64_t*)0x7fff001feec8 = v6590;

    // 0x18081b7fb: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6713;

    // 0x18081b80d: mov qword ptr [rdx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t583;
    *(uint8_t*)0x7fff001feee6 = t584;
    *(uint8_t*)0x7fff001feee5 = t585;
    *(uint8_t*)0x7fff001feee4 = t586;
    *(uint8_t*)0x7fff001feee3 = t587;
    *(uint8_t*)0x7fff001feee2 = t588;
    *(uint8_t*)0x7fff001feee1 = t589;
    *(uint64_t*)0x7fff001feee0 = v6744;

    // 0x18081b8b4: mov qword ptr [rdx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t590;
    *(uint8_t*)0x7fff001feefe = t591;
    *(uint8_t*)0x7fff001feefd = t592;
    *(uint8_t*)0x7fff001feefc = t593;
    *(uint8_t*)0x7fff001feefb = t594;
    *(uint8_t*)0x7fff001feefa = t595;
    *(uint8_t*)0x7fff001feef9 = t596;
    *(uint64_t*)0x7fff001feef8 = v6927;

    // 0x18081b926: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t597;
    *(uint8_t*)0x7fff001fef0e = t598;
    *(uint8_t*)0x7fff001fef0d = t599;
    *(uint8_t*)0x7fff001fef0c = t600;
    *(uint8_t*)0x7fff001fef0b = t601;
    *(uint8_t*)0x7fff001fef0a = t602;
    *(uint8_t*)0x7fff001fef09 = t603;
    *(uint64_t*)0x7fff001fef08 = v7042;

    // 0x18081b960: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t604;
    *(uint8_t*)0x7fff001fef36 = t605;
    *(uint8_t*)0x7fff001fef35 = t606;
    *(uint8_t*)0x7fff001fef34 = t607;
    *(uint8_t*)0x7fff001fef33 = t608;
    *(uint8_t*)0x7fff001fef32 = t609;
    *(uint8_t*)0x7fff001fef31 = t610;
    *(uint64_t*)0x7fff001fef30 = v7118;

    // 0x18081ba3d: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v7387;

    // 0x18081bb01: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t611;
    *(uint8_t*)0x7fff001fef66 = t612;
    *(uint8_t*)0x7fff001fef65 = t613;
    *(uint8_t*)0x7fff001fef64 = t614;
    *(uint8_t*)0x7fff001fef63 = t615;
    *(uint8_t*)0x7fff001fef62 = t616;
    *(uint8_t*)0x7fff001fef61 = t617;
    *(uint64_t*)0x7fff001fef60 = v7608;

    // 0x18081bba1: mov qword ptr [r12 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t618;
    *(uint8_t*)0x7fff001fef7e = t619;
    *(uint8_t*)0x7fff001fef7d = t620;
    *(uint8_t*)0x7fff001fef7c = t621;
    *(uint8_t*)0x7fff001fef7b = t622;
    *(uint8_t*)0x7fff001fef7a = t623;
    *(uint8_t*)0x7fff001fef79 = t624;
    *(uint64_t*)0x7fff001fef78 = v7770;

    // 0x18081bc04: mov qword ptr [r12 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v7856;

    // 0x18081bc0c: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v7843;

    // 0x18081bcf2: mov qword ptr [r12 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v8132;

    // 0x18081bd7d: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t625;
    *(uint8_t*)0x7fff001fefbe = t626;
    *(uint8_t*)0x7fff001fefbd = t627;
    *(uint8_t*)0x7fff001fefbc = t628;
    *(uint8_t*)0x7fff001fefbb = t629;
    *(uint8_t*)0x7fff001fefba = t630;
    *(uint8_t*)0x7fff001fefb9 = t631;
    *(uint64_t*)0x7fff001fefb8 = v8277;

    // 0x18081bde1: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8357;

    // 0x18081bde9: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8338;

    // 0x18081be9e: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8557;

    // 0x18081aa90: push rbp
    *(uint8_t*)0x7fff001fee37 = t632;
    *(uint8_t*)0x7fff001fee36 = t633;
    *(uint8_t*)0x7fff001fee35 = t634;
    *(uint8_t*)0x7fff001fee34 = t635;
    *(uint8_t*)0x7fff001fee33 = t636;
    *(uint8_t*)0x7fff001fee32 = t637;
    *(uint8_t*)0x7fff001fee31 = t638;
    *(uint64_t*)0x7fff001fee30 = v8796;

    // 0x18081aac2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc0fcfefd1900aa15;

    // 0x18081aad5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc0fcfefd1900aa16;

    // 0x18081ab0a: cmp r15, r9
    *(bytes<0>*)<sym> = 0x840e12c0b648a3ed;

    // 0x18081ab0d: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18081ab1d: cmp r15, r9
    *(bytes<0>*)<sym> = 0x840e12c0b648a3ee;

    // 0x18081ab47: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8934;

    // 0x18081ab57: cmp r15, r9
    *(bytes<0>*)<sym> = 0x371895768ee9f8d6;

    // 0x18081ab6b: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9029;

    // 0x18081ab7c: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x5c;
    *(uint8_t*)0x7fff001fed9e = 0x16;
    *(uint8_t*)0x7fff001fed9d = 0xa3;
    *(uint8_t*)0x7fff001fed9c = 0x37;
    *(uint8_t*)0x7fff001fed9b = 0x3d;
    *(uint8_t*)0x7fff001fed9a = 0x67;
    *(uint8_t*)0x7fff001fed99 = 0x99;
    *(uint64_t*)0x7fff001fed98 = v9058;

    // 0x18081ab8f: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9083;

    // 0x18081ab9b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t639;
    *(uint8_t*)0x7fff001fed4e = t640;
    *(uint8_t*)0x7fff001fed4d = t641;
    *(uint8_t*)0x7fff001fed4c = t642;
    *(uint8_t*)0x7fff001fed4b = t643;
    *(uint8_t*)0x7fff001fed4a = t644;
    *(uint8_t*)0x7fff001fed49 = t645;
    *(uint64_t*)0x7fff001fed48 = v9096;

    // 0x18081aba7: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v9109;

    // 0x18081abb3: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t646;
    *(uint8_t*)0x7fff001fed6e = t647;
    *(uint8_t*)0x7fff001fed6d = t648;
    *(uint8_t*)0x7fff001fed6c = t649;
    *(uint8_t*)0x7fff001fed6b = t650;
    *(uint8_t*)0x7fff001fed6a = t651;
    *(uint8_t*)0x7fff001fed69 = t652;
    *(uint64_t*)0x7fff001fed68 = v9122;

    // 0x18081abc2: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t653;
    *(uint8_t*)0x7fff001fed2e = t654;
    *(uint8_t*)0x7fff001fed2d = t655;
    *(uint8_t*)0x7fff001fed2c = t656;
    *(uint8_t*)0x7fff001fed2b = t657;
    *(uint8_t*)0x7fff001fed2a = t658;
    *(uint8_t*)0x7fff001fed29 = t659;
    *(uint64_t*)0x7fff001fed28 = v9135;

    // 0x18081abd1: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9148;

    // 0x18081abe0: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t660;
    *(uint8_t*)0x7fff001fed1e = t661;
    *(uint8_t*)0x7fff001fed1d = t662;
    *(uint8_t*)0x7fff001fed1c = t663;
    *(uint8_t*)0x7fff001fed1b = t664;
    *(uint8_t*)0x7fff001fed1a = t665;
    *(uint8_t*)0x7fff001fed19 = t666;
    *(uint64_t*)0x7fff001fed18 = v9161;

    // 0x18081abef: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t667;
    *(uint8_t*)0x7fff001fed0e = t668;
    *(uint8_t*)0x7fff001fed0d = t669;
    *(uint8_t*)0x7fff001fed0c = t670;
    *(uint8_t*)0x7fff001fed0b = t671;
    *(uint8_t*)0x7fff001fed0a = t672;
    *(uint8_t*)0x7fff001fed09 = t673;
    *(uint64_t*)0x7fff001fed08 = v9174;

    // 0x18081abfe: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t674;
    *(uint8_t*)0x7fff001fed06 = t675;
    *(uint8_t*)0x7fff001fed05 = t676;
    *(uint8_t*)0x7fff001fed04 = t677;
    *(uint8_t*)0x7fff001fed03 = t678;
    *(uint8_t*)0x7fff001fed02 = t679;
    *(uint8_t*)0x7fff001fed01 = t680;
    *(uint64_t*)0x7fff001fed00 = v9187;

    // 0x18081ac0d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t681;
    *(uint8_t*)0x7fff001fedc6 = t682;
    *(uint8_t*)0x7fff001fedc5 = t683;
    *(uint8_t*)0x7fff001fedc4 = t684;
    *(uint8_t*)0x7fff001fedc3 = t685;
    *(uint8_t*)0x7fff001fedc2 = t686;
    *(uint8_t*)0x7fff001fedc1 = t687;
    *(uint64_t*)0x7fff001fedc0 = v9200;

    // 0x18081ac19: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v9213;

    // 0x18081ac28: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t688;
    *(uint8_t*)0x7fff001fecee = t689;
    *(uint8_t*)0x7fff001feced = t690;
    *(uint8_t*)0x7fff001fecec = t691;
    *(uint8_t*)0x7fff001feceb = t692;
    *(uint8_t*)0x7fff001fecea = t693;
    *(uint8_t*)0x7fff001fece9 = t694;
    *(uint64_t*)0x7fff001fece8 = v9226;

    // 0x18081ac37: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t695;
    *(uint8_t*)0x7fff001fece6 = t696;
    *(uint8_t*)0x7fff001fece5 = t697;
    *(uint8_t*)0x7fff001fece4 = t698;
    *(uint8_t*)0x7fff001fece3 = t699;
    *(uint8_t*)0x7fff001fece2 = t700;
    *(uint8_t*)0x7fff001fece1 = t701;
    *(uint64_t*)0x7fff001fece0 = v9239;

    // 0x18081ac46: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9252;

    // 0x18081ac55: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9265;

    // 0x18081ac6c: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t702;
    *(uint8_t*)0x7fff001fecc6 = t703;
    *(uint8_t*)0x7fff001fecc5 = t704;
    *(uint8_t*)0x7fff001fecc4 = t705;
    *(uint8_t*)0x7fff001fecc3 = t706;
    *(uint8_t*)0x7fff001fecc2 = t707;
    *(uint8_t*)0x7fff001fecc1 = t708;
    *(uint64_t*)0x7fff001fecc0 = v9280;

    // 0x18081ac7b: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9293;

    // 0x18081ac8a: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9306;

    // 0x18081ac9f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v9321;

    // 0x18081acdb: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x54;
    *(uint8_t*)0x7fff001fecfe = 0x37;
    *(uint8_t*)0x7fff001fecfd = 0x98;
    *(uint8_t*)0x7fff001fecfc = 0x66;
    *(uint8_t*)0x7fff001fecfb = 0x4d;
    *(uint8_t*)0x7fff001fecfa = 0x24;
    *(uint8_t*)0x7fff001fecf9 = 0x53;
    *(uint64_t*)0x7fff001fecf8 = v9385;

    // 0x18081ad15: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x17;
    *(uint8_t*)0x7fff001fed36 = 0xd;
    *(uint8_t*)0x7fff001fed35 = 0xa4;
    *(uint8_t*)0x7fff001fed34 = 0x97;
    *(uint8_t*)0x7fff001fed33 = 0xbf;
    *(uint8_t*)0x7fff001fed32 = 0xe8;
    *(uint8_t*)0x7fff001fed31 = 0x1a;
    *(uint64_t*)0x7fff001fed30 = v9440;

    // 0x18081ad2f: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v8823;

    // 0x18081ad43: mov ecx, r9d
    *(bytes<0>*)<sym> = t709;

    // 0x18081ad46: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9278;

    // 0x18081ad5e: mov byte ptr [rcx + rsi], al
    *(uint8_t*)0x7fff001ff1c0 = t710;
    *(uint8_t*)0x7fff001ff1c0 = t710;

    // 0x18081ada2: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9608;

    // 0x18081adaf: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081adcc: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ae2a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9792;

    // 0x18081ae4b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t711;
    *(uint8_t*)0x7fff001fed66 = t712;
    *(uint8_t*)0x7fff001fed65 = t713;
    *(uint8_t*)0x7fff001fed64 = t714;
    *(uint8_t*)0x7fff001fed63 = t715;
    *(uint8_t*)0x7fff001fed62 = t716;
    *(uint8_t*)0x7fff001fed61 = t717;
    *(uint64_t*)0x7fff001fed60 = v9823;

    // 0x18081ae5f: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v8825;

    // 0x18081aefe: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9003;

    // 0x18081af06: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v10048;

    // 0x18081af0e: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v10063;

    // 0x18081af15: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x4;
    *(uint8_t*)0x7fff001fecde = 0x35;
    *(uint8_t*)0x7fff001fecdd = 0xe;
    *(uint8_t*)0x7fff001fecdc = 0xe9;
    *(uint8_t*)0x7fff001fecdb = 0xd4;
    *(uint8_t*)0x7fff001fecda = 0x43;
    *(uint8_t*)0x7fff001fecd9 = 0x1d;
    *(uint64_t*)0x7fff001fecd8 = v10078;

    // 0x18081af3e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10129;

    // 0x18081af86: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10216;

    // 0x18081afd1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x596a6d2ad476dc26;

    // 0x18081afd7: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10320;

    // 0x18081afeb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10337;

    // 0x18081b0a7: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10554;

    // 0x18081b0fe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd8689190a9801d65;

    // 0x18081b115: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10676;

    // 0x18081b1cb: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v7395;

    // 0x18081b1df: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10930;

    // 0x18081b1f6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5059ea87355c1982;

    // 0x18081b1ff: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10971;

    // 0x18081b23f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc8de3b95f217404f;

    // 0x18081b245: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18081b290: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe4a982b409b4a10e;

    // 0x18081b2c6: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x7e;
    *(uint8_t*)0x7fff001fed16 = 0x7;
    *(uint8_t*)0x7fff001fed15 = 0x8e;
    *(uint8_t*)0x7fff001fed14 = 0xbd;
    *(uint8_t*)0x7fff001fed13 = 0xda;
    *(uint8_t*)0x7fff001fed12 = 0xd8;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v11206;

    // 0x18081b349: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11360;

    // 0x18081b371: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11413;

    // 0x18081b386: cmp r10, rcx
    *(bytes<0>*)<sym> = t718;

    // 0x18081b389: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t719;
    *(uint8_t*)0x7fff001fee2f = t719;

    // 0x18081b3c6: cmp r10, rax
    *(bytes<0>*)<sym> = t720;

    // 0x18081b409: cmp r9, rax
    *(bytes<0>*)<sym> = t721;

    // 0x18081b41e: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v11591;

    // 0x18081b452: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11652;

    // 0x18081b460: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t722;
    *(uint8_t*)0x7fff001fed3e = t723;
    *(uint8_t*)0x7fff001fed3d = t724;
    *(uint8_t*)0x7fff001fed3c = t725;
    *(uint8_t*)0x7fff001fed3b = t726;
    *(uint8_t*)0x7fff001fed3a = t727;
    *(uint8_t*)0x7fff001fed39 = t728;
    *(uint64_t*)0x7fff001fed38 = v11676;

    // 0x18081b48a: mov ecx, r13d
    *(bytes<0>*)<sym> = t729;

    // 0x18081b496: movzx ecx, cl
    *(bytes<0>*)<sym> = t730;
    *(bytes<0>*)<sym> = t731;

    // 0x18081b49d: and ecx, eax
    *(bytes<0>*)<sym> = t732;

    // 0x18081b49f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t733;
    *(uint8_t*)0x7fff001fee0e = t734;
    *(uint8_t*)0x7fff001fee0d = t735;
    *(uint8_t*)0x7fff001fee0c = t736;
    *(uint8_t*)0x7fff001fee0b = t737;
    *(uint8_t*)0x7fff001fee0a = t738;
    *(uint8_t*)0x7fff001fee09 = t739;
    *(uint64_t*)0x7fff001fee08 = v11778;

    // 0x18081b4b0: movzx esi, bl
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x18081b4b3: and esi, eax
    *(bytes<0>*)<sym> = t742;

    // 0x18081b4ea: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t743;
    *(uint8_t*)0x7fff001fee1e = t744;
    *(uint8_t*)0x7fff001fee1d = t745;
    *(uint8_t*)0x7fff001fee1c = t746;
    *(uint8_t*)0x7fff001fee1b = t747;
    *(uint8_t*)0x7fff001fee1a = t748;
    *(uint8_t*)0x7fff001fee19 = t749;
    *(uint64_t*)0x7fff001fee18 = v11899;

    // 0x18081b559: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t750;
    *(uint8_t*)0x7fff001fee16 = t751;
    *(uint8_t*)0x7fff001fee15 = t752;
    *(uint8_t*)0x7fff001fee14 = t753;
    *(uint8_t*)0x7fff001fee13 = t754;
    *(uint8_t*)0x7fff001fee12 = t755;
    *(uint8_t*)0x7fff001fee11 = t756;
    *(uint64_t*)0x7fff001fee10 = v12000;

    // 0x18081b561: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t750;
    *(uint8_t*)0x7fff001fee46 = t751;
    *(uint8_t*)0x7fff001fee45 = t752;
    *(uint8_t*)0x7fff001fee44 = t753;
    *(uint8_t*)0x7fff001fee43 = t754;
    *(uint8_t*)0x7fff001fee42 = t755;
    *(uint8_t*)0x7fff001fee41 = t756;
    *(uint64_t*)0x7fff001fee40 = v12000;

    // 0x18081b564: mov qword ptr [r15 + 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v11982;

    // 0x18081b568: mov qword ptr [r15 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v11969;

    // 0x18081b626: mov qword ptr [r15 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t757;
    *(uint8_t*)0x7fff001fee7e = t758;
    *(uint8_t*)0x7fff001fee7d = t759;
    *(uint8_t*)0x7fff001fee7c = t760;
    *(uint8_t*)0x7fff001fee7b = t761;
    *(uint8_t*)0x7fff001fee7a = t762;
    *(uint8_t*)0x7fff001fee79 = t763;
    *(uint64_t*)0x7fff001fee78 = v12252;

    // 0x18081b673: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12319;

    // 0x18081b6b8: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t764;
    *(uint8_t*)0x7fff001feebe = t765;
    *(uint8_t*)0x7fff001feebd = t766;
    *(uint8_t*)0x7fff001feebc = t767;
    *(uint8_t*)0x7fff001feebb = t768;
    *(uint8_t*)0x7fff001feeba = t769;
    *(uint8_t*)0x7fff001feeb9 = t770;
    *(uint64_t*)0x7fff001feeb8 = v12418;

    // 0x18081b74b: mov qword ptr [r15 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t771;
    *(uint8_t*)0x7fff001feec6 = t772;
    *(uint8_t*)0x7fff001feec5 = t773;
    *(uint8_t*)0x7fff001feec4 = t774;
    *(uint8_t*)0x7fff001feec3 = t775;
    *(uint8_t*)0x7fff001feec2 = t776;
    *(uint8_t*)0x7fff001feec1 = t777;
    *(uint64_t*)0x7fff001feec0 = v12559;

    // 0x18081b787: mov qword ptr [rdx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12623;

    // 0x18081b7fb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t778;
    *(uint8_t*)0x7fff001fee06 = t779;
    *(uint8_t*)0x7fff001fee05 = t780;
    *(uint8_t*)0x7fff001fee04 = t781;
    *(uint8_t*)0x7fff001fee03 = t782;
    *(uint8_t*)0x7fff001fee02 = t783;
    *(uint8_t*)0x7fff001fee01 = t784;
    *(uint64_t*)0x7fff001fee00 = v12746;

    // 0x18081b80d: mov qword ptr [rdx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t785;
    *(uint8_t*)0x7fff001feee6 = t786;
    *(uint8_t*)0x7fff001feee5 = t787;
    *(uint8_t*)0x7fff001feee4 = t788;
    *(uint8_t*)0x7fff001feee3 = t789;
    *(uint8_t*)0x7fff001feee2 = t790;
    *(uint8_t*)0x7fff001feee1 = t791;
    *(uint64_t*)0x7fff001feee0 = v12777;

    // 0x18081b8b4: mov qword ptr [rdx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t792;
    *(uint8_t*)0x7fff001feefe = t793;
    *(uint8_t*)0x7fff001feefd = t794;
    *(uint8_t*)0x7fff001feefc = t795;
    *(uint8_t*)0x7fff001feefb = t796;
    *(uint8_t*)0x7fff001feefa = t797;
    *(uint8_t*)0x7fff001feef9 = t798;
    *(uint64_t*)0x7fff001feef8 = v12960;

    // 0x18081b926: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t799;
    *(uint8_t*)0x7fff001fef0e = t800;
    *(uint8_t*)0x7fff001fef0d = t801;
    *(uint8_t*)0x7fff001fef0c = t802;
    *(uint8_t*)0x7fff001fef0b = t803;
    *(uint8_t*)0x7fff001fef0a = t804;
    *(uint8_t*)0x7fff001fef09 = t805;
    *(uint64_t*)0x7fff001fef08 = v13075;

    // 0x18081b960: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t806;
    *(uint8_t*)0x7fff001fef36 = t807;
    *(uint8_t*)0x7fff001fef35 = t808;
    *(uint8_t*)0x7fff001fef34 = t809;
    *(uint8_t*)0x7fff001fef33 = t810;
    *(uint8_t*)0x7fff001fef32 = t811;
    *(uint8_t*)0x7fff001fef31 = t812;
    *(uint64_t*)0x7fff001fef30 = v13151;

    // 0x18081ba3d: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t813;
    *(uint8_t*)0x7fff001fef3e = t814;
    *(uint8_t*)0x7fff001fef3d = t815;
    *(uint8_t*)0x7fff001fef3c = t816;
    *(uint8_t*)0x7fff001fef3b = t817;
    *(uint8_t*)0x7fff001fef3a = t818;
    *(uint8_t*)0x7fff001fef39 = t819;
    *(uint64_t*)0x7fff001fef38 = v13420;

    // 0x18081bb01: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t820;
    *(uint8_t*)0x7fff001fef66 = t821;
    *(uint8_t*)0x7fff001fef65 = t822;
    *(uint8_t*)0x7fff001fef64 = t823;
    *(uint8_t*)0x7fff001fef63 = t824;
    *(uint8_t*)0x7fff001fef62 = t825;
    *(uint8_t*)0x7fff001fef61 = t826;
    *(uint64_t*)0x7fff001fef60 = v13641;

    // 0x18081bba1: mov qword ptr [r12 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t827;
    *(uint8_t*)0x7fff001fef7e = t828;
    *(uint8_t*)0x7fff001fef7d = t829;
    *(uint8_t*)0x7fff001fef7c = t830;
    *(uint8_t*)0x7fff001fef7b = t831;
    *(uint8_t*)0x7fff001fef7a = t832;
    *(uint8_t*)0x7fff001fef79 = t833;
    *(uint64_t*)0x7fff001fef78 = v13803;

    // 0x18081bc04: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v13889;

    // 0x18081bc0c: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v13876;

    // 0x18081bcf2: mov qword ptr [r12 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v14165;

    // 0x18081bd7d: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t834;
    *(uint8_t*)0x7fff001fefbe = t835;
    *(uint8_t*)0x7fff001fefbd = t836;
    *(uint8_t*)0x7fff001fefbc = t837;
    *(uint8_t*)0x7fff001fefbb = t838;
    *(uint8_t*)0x7fff001fefba = t839;
    *(uint8_t*)0x7fff001fefb9 = t840;
    *(uint64_t*)0x7fff001fefb8 = v14310;

    // 0x18081bde1: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v14390;

    // 0x18081bde9: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v14371;

    // 0x18081be9e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t841;
    *(uint8_t*)0x7fff001fefde = t842;
    *(uint8_t*)0x7fff001fefdd = t843;
    *(uint8_t*)0x7fff001fefdc = t844;
    *(uint8_t*)0x7fff001fefdb = t845;
    *(uint8_t*)0x7fff001fefda = t846;
    *(uint8_t*)0x7fff001fefd9 = t847;
    *(uint64_t*)0x7fff001fefd8 = v14590;

    // 0x1803af48a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf4;
    *(uint64_t*)0x7fff001fee38 = 0x1803af48f;

    // 0x1803af497: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x1803af49c;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t848;
    *(uint8_t*)0x7fff001feff6 = t849;
    *(uint8_t*)0x7fff001feff5 = t850;
    *(uint8_t*)0x7fff001feff4 = t851;
    *(uint8_t*)0x7fff001feff3 = t852;
    *(uint8_t*)0x7fff001feff2 = t853;
    *(uint8_t*)0x7fff001feff1 = t854;
    *(uint64_t*)0x7fff001feff0 = v14869;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t855;
    *(uint8_t*)0x7fff001fefee = t856;
    *(uint8_t*)0x7fff001fefed = t857;
    *(uint8_t*)0x7fff001fefec = t858;
    *(uint8_t*)0x7fff001fefeb = t859;
    *(uint8_t*)0x7fff001fefea = t860;
    *(uint8_t*)0x7fff001fefe9 = t861;
    *(uint64_t*)0x7fff001fefe8 = v14873;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t862;
    *(uint8_t*)0x7fff001fefe6 = t863;
    *(uint8_t*)0x7fff001fefe5 = t864;
    *(uint8_t*)0x7fff001fefe4 = t865;
    *(uint8_t*)0x7fff001fefe3 = t866;
    *(uint8_t*)0x7fff001fefe2 = t867;
    *(uint8_t*)0x7fff001fefe1 = t868;
    *(uint64_t*)0x7fff001fefe0 = v14893;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = t869;
    *(uint8_t*)0x7fff001fefde = t870;
    *(uint8_t*)0x7fff001fefdd = t871;
    *(uint8_t*)0x7fff001fefdc = t872;
    *(uint8_t*)0x7fff001fefdb = t873;
    *(uint8_t*)0x7fff001fefda = t874;
    *(uint8_t*)0x7fff001fefd9 = t875;
    *(uint64_t*)0x7fff001fefd8 = v14883;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t876;
    *(uint8_t*)0x7fff001fefd6 = t877;
    *(uint8_t*)0x7fff001fefd5 = t878;
    *(uint8_t*)0x7fff001fefd4 = t879;
    *(uint8_t*)0x7fff001fefd3 = t880;
    *(uint8_t*)0x7fff001fefd2 = t881;
    *(uint8_t*)0x7fff001fefd1 = t882;
    *(uint64_t*)0x7fff001fefd0 = v14889;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t883;
    *(uint8_t*)0x7fff001fefce = t884;
    *(uint8_t*)0x7fff001fefcd = t885;
    *(uint8_t*)0x7fff001fefcc = t886;
    *(uint8_t*)0x7fff001fefcb = t887;
    *(uint8_t*)0x7fff001fefca = t888;
    *(uint8_t*)0x7fff001fefc9 = t889;
    *(uint64_t*)0x7fff001fefc8 = v14847;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t890;
    *(uint8_t*)0x7fff001fefc6 = t891;
    *(uint8_t*)0x7fff001fefc5 = t892;
    *(uint8_t*)0x7fff001fefc4 = t893;
    *(uint8_t*)0x7fff001fefc3 = t894;
    *(uint8_t*)0x7fff001fefc2 = t895;
    *(uint8_t*)0x7fff001fefc1 = t896;
    *(uint64_t*)0x7fff001fefc0 = v14903;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t897;
    *(uint8_t*)0x7fff001fefbe = t898;
    *(uint8_t*)0x7fff001fefbd = t899;
    *(uint8_t*)0x7fff001fefbc = t900;
    *(uint8_t*)0x7fff001fefbb = t901;
    *(uint8_t*)0x7fff001fefba = t902;
    *(uint8_t*)0x7fff001fefb9 = t903;
    *(uint64_t*)0x7fff001fefb8 = v14881;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v15035;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v15035;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t904;
    *(uint8_t*)0x7fff001fefb6 = t905;
    *(uint8_t*)0x7fff001fefb5 = t906;
    *(uint8_t*)0x7fff001fefb4 = t907;
    *(uint8_t*)0x7fff001fefb3 = t908;
    *(uint8_t*)0x7fff001fefb2 = t909;
    *(uint8_t*)0x7fff001fefb1 = t910;
    *(uint64_t*)0x7fff001fefb0 = v15029;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v15134;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t911;
    *(uint8_t*)0x7fff001fef86 = t912;
    *(uint8_t*)0x7fff001fef85 = t913;
    *(uint8_t*)0x7fff001fef84 = t914;
    *(uint8_t*)0x7fff001fef83 = t915;
    *(uint8_t*)0x7fff001fef82 = t916;
    *(uint8_t*)0x7fff001fef81 = t917;
    *(uint64_t*)0x7fff001fef80 = v15031;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t918;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v15153;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t919;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t920;
    *(uint8_t*)0x7fff001fefa6 = t921;
    *(uint8_t*)0x7fff001fefa5 = t922;
    *(uint8_t*)0x7fff001fefa4 = t923;
    *(uint8_t*)0x7fff001fefa3 = t924;
    *(uint8_t*)0x7fff001fefa2 = t925;
    *(uint8_t*)0x7fff001fefa1 = t926;
    *(uint64_t*)0x7fff001fefa0 = v14875;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;
```
