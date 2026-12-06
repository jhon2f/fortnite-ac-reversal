# Devirtualized pseudocode — chain driver_14041f92d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041f92d` |
| seed | `0x887829fc8ebcc114` |
| insns_emulated | `2241` |
| expected_insns | `2180` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14043a264` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2006 |
| raw mem_writes | 2091 |
| stmts after lifting | 4097 |
| constant-only writes before fold | 2451 |
| constant-only writes after fold  | 2451 |
| byte-stores coalesced | 226 |
| stmts killed by DCE | 1817 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff090
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2995 - v2988)
    t2 = (v3005 + v2997)
    t3 = (v3216 - v3115)
    t4 = (v3533 - v3526)
    t5 = (v3543 + v3535)
    t6 = (v5532 ^ v5528)
    t7 = (v5534 * v5528)
    t8 = (v5545 >> 0x3c)
    t9 = (v5554 >> 0x20)
   t10 = (v5556 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
   t11 = (v5563 ^ v5541)
   t12 = (v5578 * v5528)
   t13 = (v5591 ^ v5589)
   t14 = (v5593 * v5589)
   t15 = (v5604 >> 0x3c)
   t16 = (v5613 >> 0x20)
   t17 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
   t18 = (v5622 ^ v5600)
   t19 = (v5629 * v5589)
   t20 = (v5636 ^ v5585)
   t21 = (v5647 ^ v5640)
   t22 = (v5658 ^ v5656)
   t23 = (v5660 * v5656)
   t24 = (v5671 >> 0x3c)
   t25 = (v5680 >> 0x20)
   t26 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
   t27 = (v5689 ^ v5667)
   t28 = (v5696 * v5656)
   t29 = (v5703 ^ v5585)
   t30 = (v5716 ^ v5714)
   t31 = (v5720 * v5714)
   t32 = (v5731 >> 0x3c)
   t33 = (v5740 >> 0x20)
   t34 = (v5742 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
   t35 = (v5756 ^ v5707)
   t36 = (v5758 | v5649)
   t37 = (v5749 ^ v5727)
   t38 = (v5772 * v5714)
   t39 = (v5779 ^ v5585)
   t40 = (v5790 ^ v5783)
   t41 = (v5792 | v5765)
   t42 = concat(0x0, ((v5853 == 1) ? 0x1 : 0x0))
   t43 = (v5861 ^ v5859)
   t44 = (v5863 * v5859)
   t45 = (v5874 >> 0x3c)
   t46 = (v5883 >> 0x20)
   t47 = (v5885 >> (zext<64>(extract<7:0>(v5876)) & 0x3f))
   t48 = concat(extract<63:8>(v5783), 0x36)
   t49 = (v5892 ^ v5870)
   t50 = (v5925 * v5859)
   t51 = (v5932 ^ v5585)
   t52 = (v5972 + v5964)
   t53 = (v6013 ^ v6009)
   t54 = (v6015 * v6009)
   t55 = (v6026 >> 0x3c)
   t56 = (v6035 >> 0x20)
   t57 = (v6037 >> (zext<64>(extract<7:0>(v6028)) & 0x3f))
   t58 = (v6044 ^ v6022)
   t59 = (v6066 * v6009)
   t60 = (v6079 ^ v6077)
   t61 = (v6081 * v6077)
   t62 = (v6092 >> 0x3c)
   t63 = (v6101 >> 0x20)
   t64 = (v6103 >> (zext<64>(extract<7:0>(v6094)) & 0x3f))
   t65 = (v6110 ^ v6088)
   t66 = (v6117 * v6077)
   t67 = (v6124 ^ v6073)
   t68 = (v6137 ^ v6135)
   t69 = (v6139 * v6135)
   t70 = (v6150 >> 0x3c)
   t71 = (v6159 >> 0x20)
   t72 = (v6161 >> (zext<64>(extract<7:0>(v6152)) & 0x3f))
   t73 = (v6175 ^ v6128)
   t74 = (v6168 ^ v6146)
   t75 = (v6184 * v6135)
   t76 = (v6191 ^ v6073)
   t77 = (v6202 ^ v6195)
   t78 = (v6204 | v6177)
   t79 = (v6220 ^ v6218)
   t80 = (v6222 * v6218)
   t81 = (v6233 >> 0x3c)
   t82 = (v6242 >> 0x20)
   t83 = (v6244 >> (zext<64>(extract<7:0>(v6235)) & 0x3f))
   t84 = (v6251 ^ v6229)
   t85 = (v6258 * v6218)
   t86 = (v6265 ^ v6073)
   t87 = (v6276 ^ v6269)
   t88 = (v6278 | v6211)
   t89 = concat(0x0, ((v6367 == 1) ? 0x1 : 0x0))
   t90 = (v6393 ^ v6391)
   t91 = (v6395 * v6391)
   t92 = (v6406 >> 0x3c)
   t93 = (v6415 >> 0x20)
   t94 = (v6417 >> (zext<64>(extract<7:0>(v6408)) & 0x3f))
   t95 = (v6424 ^ v6402)
   t96 = (v6431 * v6391)
   t97 = (v6438 ^ v6073)
   t98 = (v6481 + v6473)
   t99 = (v6520 ^ v6516)
  t100 = (v6522 * v6516)
  t101 = (v6533 >> 0x3c)
  t102 = (v6542 >> 0x20)
  t103 = (v6544 >> (zext<64>(extract<7:0>(v6535)) & 0x3f))
  t104 = (v6551 ^ v6529)
  t105 = (v6568 * v6516)
  t106 = (v6581 ^ v6579)
  t107 = (v6583 * v6579)
  t108 = (v6594 >> 0x3c)
  t109 = (v6603 >> 0x20)
  t110 = (v6605 >> (zext<64>(extract<7:0>(v6596)) & 0x3f))
  t111 = (v6612 ^ v6590)
  t112 = (v6619 * v6579)
  t113 = (v6626 ^ v6575)
  t114 = (v6639 ^ v6637)
  t115 = (v6641 * v6637)
  t116 = (v6652 >> 0x3c)
  t117 = (v6661 >> 0x20)
  t118 = (v6663 >> (zext<64>(extract<7:0>(v6654)) & 0x3f))
  t119 = (v6677 ^ v6630)
  t120 = (v6670 ^ v6648)
  t121 = (v6686 * v6637)
  t122 = (v6693 ^ v6575)
  t123 = (v6704 ^ v6697)
  t124 = (v6706 | v6679)
  t125 = concat(0xb92f14, ((v6735 == 1) ? 0x1 : 0x0))
  t126 = (v6741 ^ v6739)
  t127 = (v6743 * v6739)
  t128 = (v6754 >> 0x3c)
  t129 = (v6763 >> 0x20)
  t130 = (v6765 >> (zext<64>(extract<7:0>(v6756)) & 0x3f))
  t131 = (v6772 ^ v6750)
  t132 = (v6786 * v6739)
  t133 = (v6793 ^ v6575)
  t134 = concat(0x0, ((v6819 == 1) ? 0x1 : 0x0))
  t135 = (v6518 ^ v6823)
  t136 = (v6825 * v6823)
  t137 = (v6836 >> 0x3c)
  t138 = (v6845 >> 0x20)
  t139 = (v6847 >> (zext<64>(extract<7:0>(v6838)) & 0x3f))
  t140 = (v6854 ^ v6832)
  t141 = (v6870 * v6823)
  t142 = (v6877 ^ v6575)
  t143 = (v6936 + v6928)
  t144 = (v7128 - v7122)
  t145 = (v7207 - v7199)
  t146 = (v7217 + v7209)
  t147 = (v7249 + v7243)
  t148 = (v7298 - v7296)
  t149 = (v7312 - v7296)
  t150 = (v7367 - v7374)
  t151 = (v7384 + v7376)
  t152 = (v7402 - v7374)
  t153 = (v7425 + v7417)
  t154 = (v7640 - v7296)
  t155 = (v7647 - v7634)
  t156 = (v7663 + v7655)
  t157 = (v7677 + v7296)
  t158 = (v7764 + v5936)
  t159 = (v7804 + v7796)
  t160 = zext<?>(v8131)
  t161 = zext<?>(v8192)
  t162 = zext<?>(v8283)
  t163 = zext<?>(v8344)
  t164 = zext<?>(v8375)
  t165 = zext<?>(v8406)
  t166 = zext<?>(v8587)
  t167 = zext<?>(v8678)
  t168 = zext<?>(v8739)
  t169 = zext<?>(v8830)
  t170 = (v9157 - v9150)
  t171 = (v9167 + v9159)
  t172 = (v11694 ^ v11690)
  t173 = (v11696 * v11690)
  t174 = (v11707 >> 0x3c)
  t175 = (v11716 >> 0x20)
  t176 = (v11718 >> (zext<64>(extract<7:0>(v11709)) & 0x3f))
  t177 = (v11725 ^ v11703)
  t178 = (v11740 * v11690)
  t179 = (v11753 ^ v11751)
  t180 = (v11755 * v11751)
  t181 = (v11766 >> 0x3c)
  t182 = (v11775 >> 0x20)
  t183 = (v11777 >> (zext<64>(extract<7:0>(v11768)) & 0x3f))
  t184 = (v11784 ^ v11762)
  t185 = (v11791 * v11751)
  t186 = (v11798 ^ v11747)
  t187 = (v11809 ^ v11802)
  t188 = (v11820 ^ v11818)
  t189 = (v11822 * v11818)
  t190 = (v11833 >> 0x3c)
  t191 = (v11842 >> 0x20)
  t192 = (v11844 >> (zext<64>(extract<7:0>(v11835)) & 0x3f))
  t193 = (v11851 ^ v11829)
  t194 = (v11858 * v11818)
  t195 = (v11865 ^ v11747)
  t196 = (v11878 ^ v11876)
  t197 = (v11882 * v11876)
  t198 = (v11893 >> 0x3c)
  t199 = (v11902 >> 0x20)
  t200 = (v11904 >> (zext<64>(extract<7:0>(v11895)) & 0x3f))
  t201 = (v11918 ^ v11869)
  t202 = (v11920 | v11811)
  t203 = (v11911 ^ v11889)
  t204 = (v11934 * v11876)
  t205 = (v11941 ^ v11747)
  t206 = (v11952 ^ v11945)
  t207 = (v11954 | v11927)
  t208 = concat(0x0, ((v12015 == 1) ? 0x1 : 0x0))
  t209 = (v12023 ^ v12021)
  t210 = (v12025 * v12021)
  t211 = (v12036 >> 0x3c)
  t212 = (v12045 >> 0x20)
  t213 = (v12047 >> (zext<64>(extract<7:0>(v12038)) & 0x3f))
  t214 = concat(extract<63:8>(v11945), 0x5e)
  t215 = zext<?>(v12069)
  t216 = (v12054 ^ v12032)
  t217 = (v12088 * v12021)
  t218 = (v12095 ^ v11747)
  t219 = (v12117 - v11732)
  t220 = (v12119 - v12001)
  t221 = (v12135 + v12127)
  t222 = (v12137 * v12070)
  t223 = (v12176 ^ v12172)
  t224 = (v12178 * v12172)
  t225 = (v12189 >> 0x3c)
  t226 = (v12198 >> 0x20)
  t227 = (v12200 >> (zext<64>(extract<7:0>(v12191)) & 0x3f))
  t228 = (v12207 ^ v12185)
  t229 = (v12229 * v12172)
  t230 = (v12242 ^ v12240)
  t231 = (v12244 * v12240)
  t232 = (v12255 >> 0x3c)
  t233 = (v12264 >> 0x20)
  t234 = (v12266 >> (zext<64>(extract<7:0>(v12257)) & 0x3f))
  t235 = (v12273 ^ v12251)
  t236 = (v12280 * v12240)
  t237 = (v12287 ^ v12236)
  t238 = (v12300 ^ v12298)
  t239 = (v12302 * v12298)
  t240 = (v12313 >> 0x3c)
  t241 = (v12322 >> 0x20)
  t242 = (v12324 >> (zext<64>(extract<7:0>(v12315)) & 0x3f))
  t243 = (v12338 ^ v12291)
  t244 = (v12331 ^ v12309)
  t245 = (v12347 * v12298)
  t246 = (v12354 ^ v12236)
  t247 = (v12365 ^ v12358)
  t248 = (v12367 | v12340)
  t249 = (v12383 ^ v12381)
  t250 = (v12385 * v12381)
  t251 = (v12396 >> 0x3c)
  t252 = (v12405 >> 0x20)
  t253 = (v12407 >> (zext<64>(extract<7:0>(v12398)) & 0x3f))
  t254 = (v12414 ^ v12392)
  t255 = (v12421 * v12381)
  t256 = (v12428 ^ v12236)
  t257 = (v12439 ^ v12432)
  t258 = (v12001 + v12145)
  t259 = (v12470 + v11732)
  t260 = (v12491 - v12483)
  t261 = (v12441 | v12374)
  t262 = concat(0x0, ((v12530 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v12534)
  t264 = (v12557 ^ v12555)
  t265 = (v12559 * v12555)
  t266 = (v12570 >> 0x3c)
  t267 = (v12579 >> 0x20)
  t268 = (v12581 >> (zext<64>(extract<7:0>(v12572)) & 0x3f))
  t269 = (v12588 ^ v12566)
  t270 = (v12595 * v12555)
  t271 = (v12602 ^ v12236)
  t272 = (v12606 - v11732)
  t273 = (v12613 - v12001)
  t274 = (v12621 - v12145)
  t275 = (v12629 - v12514)
  t276 = (v12645 + v12637)
  t277 = (v12647 * v12542)
  t278 = (v12514 + v12655)
  t279 = (v12483 + v12659)
  t280 = (v12684 ^ v12680)
  t281 = (v12686 * v12680)
  t282 = (v12697 >> 0x3c)
  t283 = (v12706 >> 0x20)
  t284 = (v12708 >> (zext<64>(extract<7:0>(v12699)) & 0x3f))
  t285 = (v12722 - v12672)
  t286 = (v12715 ^ v12693)
  t287 = (v12732 * v12680)
  t288 = (v12745 ^ v12743)
  t289 = (v12747 * v12743)
  t290 = (v12758 >> 0x3c)
  t291 = (v12767 >> 0x20)
  t292 = (v12769 >> (zext<64>(extract<7:0>(v12760)) & 0x3f))
  t293 = (v12776 ^ v12754)
  t294 = (v12783 * v12743)
  t295 = (v12790 ^ v12739)
  t296 = (v12803 ^ v12801)
  t297 = (v12805 * v12801)
  t298 = (v12816 >> 0x3c)
  t299 = (v12825 >> 0x20)
  t300 = (v12827 >> (zext<64>(extract<7:0>(v12818)) & 0x3f))
  t301 = (v12841 ^ v12794)
  t302 = (v12834 ^ v12812)
  t303 = (v12850 * v12801)
  t304 = (v12857 ^ v12739)
  t305 = (v12868 ^ v12861)
  t306 = (v12870 | v12843)
  t307 = concat(0xfbfe00, ((v12899 == 1) ? 0x1 : 0x0))
  t308 = (v12905 ^ v12903)
  t309 = (v12907 * v12903)
  t310 = (v12918 >> 0x3c)
  t311 = (v12927 >> 0x20)
  t312 = (v12929 >> (zext<64>(extract<7:0>(v12920)) & 0x3f))
  t313 = (v12936 ^ v12914)
  t314 = (v12950 * v12903)
  t315 = (v12957 ^ v12739)
  t316 = concat(0x0, ((v12983 == 1) ? 0x1 : 0x0))
  t317 = (v12682 ^ v12987)
  t318 = (v12989 * v12987)
  t319 = (v13000 >> 0x3c)
  t320 = (v13009 >> 0x20)
  t321 = (v13011 >> (zext<64>(extract<7:0>(v13002)) & 0x3f))
  t322 = (v13018 ^ v12996)
  t323 = (v13034 * v12987)
  t324 = (v13041 ^ v12739)
  t325 = (v13045 - v11732)
  t326 = (v13052 - v12001)
  t327 = (v13060 - v12145)
  t328 = (v13068 - v12514)
  t329 = (v13076 - v12655)
  t330 = (v13100 + v13092)
  t331 = (v13110 + v12470)
  t332 = (v13118 + v12659)
  t333 = (v13142 + v13134)
  t334 = (v13192 - v13194)
  t335 = (v13208 | v12070)
  t336 = (v13215 | v12535)
  t337 = concat(extract<63:8>(v12514), 0x1)
  t338 = concat(extract<63:8>(v12514), 0x0)
  t339 = (v13196 * v13279)
  t340 = (v13292 - v13286)
  t341 = (v13286 + v13194)
  t342 = (v13371 - v13363)
  t343 = (v13381 + v13373)
  t344 = (v13400 * v13383)
  t345 = (v13413 + v13407)
  t346 = (v13440 | v13206)
  t347 = -(v13460)
  t348 = (v13464 * v13442)
  t349 = (v13476 - v13460)
  t350 = (v13486 - v13472)
  t351 = (v13472 + v13460)
  t352 = (v13531 - v13538)
  t353 = (v13548 + v13540)
  t354 = (v13566 - v13538)
  t355 = (v13573 - v13560)
  t356 = (v13589 + v13581)
  t357 = (v13538 + v13605)
  t358 = -(v13605)
  t359 = (v13621 * v13393)
  t360 = (v13629 + v13613)
  t361 = (v13664 * v13279)
  t362 = (v13676 - v13672)
  t363 = (v13672 + v9890)
  t364 = (v13222 | v13558)
  t365 = (v13736 * v13721)
  t366 = (v13751 - v13745)
  t367 = (v13771 + v13719)
  t368 = (v13488 * v13279)
  t369 = (v13804 - v13460)
  t370 = (v13811 - v13798)
  t371 = (v13827 + v13819)
  t372 = (v13841 + v13460)
  t373 = (v13928 + v12099)
  t374 = (v13946 - v13956)
  t375 = (v13968 + v13960)
  t376 = (v13970 * v13978)
  t377 = (v13978 | v13954)
  t378 = (v13889 * v13984)
  t379 = (v13991 + v13877)
  t380 = (v14024 + v13980)
  t381 = (v14091 * v13984)
  t382 = (v14085 - v14099)
  t383 = (v14111 + v14103)
  t384 = (v14113 * v13442)
  t385 = (v14103 - v14121)
  t386 = (v14133 + v14125)
  t387 = (v14147 + v14099)
  t388 = (v14155 + v14121)
  t389 = (v14179 + v14171)
  t390 = (v14181 + v13156)
  t391 = extract<63:56>(v2048)
  t392 = extract<55:48>(v2048)
  t393 = extract<47:40>(v2048)
  t394 = extract<39:32>(v2048)
  t395 = extract<31:24>(v2048)
  t396 = extract<23:16>(v2048)
  t397 = extract<15:8>(v2048)
  t398 = extract<63:56>(v2050)
  t399 = extract<55:48>(v2050)
  t400 = extract<47:40>(v2050)
  t401 = extract<39:32>(v2050)
  t402 = extract<31:24>(v2050)
  t403 = extract<23:16>(v2050)
  t404 = extract<15:8>(v2050)
  t405 = extract<63:56>(v2054)
  t406 = extract<55:48>(v2054)
  t407 = extract<47:40>(v2054)
  t408 = extract<39:32>(v2054)
  t409 = extract<31:24>(v2054)
  t410 = extract<23:16>(v2054)
  t411 = extract<15:8>(v2054)
  t412 = extract<63:56>(v2058)
  t413 = extract<55:48>(v2058)
  t414 = extract<47:40>(v2058)
  t415 = extract<39:32>(v2058)
  t416 = extract<31:24>(v2058)
  t417 = extract<23:16>(v2058)
  t418 = extract<15:8>(v2058)
  t419 = extract<63:56>(v2056)
  t420 = extract<55:48>(v2056)
  t421 = extract<47:40>(v2056)
  t422 = extract<39:32>(v2056)
  t423 = extract<31:24>(v2056)
  t424 = extract<23:16>(v2056)
  t425 = extract<15:8>(v2056)
  t426 = extract<63:56>(v2051)
  t427 = extract<55:48>(v2051)
  t428 = extract<47:40>(v2051)
  t429 = extract<39:32>(v2051)
  t430 = extract<31:24>(v2051)
  t431 = extract<23:16>(v2051)
  t432 = extract<15:8>(v2051)
  t433 = extract<63:56>(v2053)
  t434 = extract<55:48>(v2053)
  t435 = extract<47:40>(v2053)
  t436 = extract<39:32>(v2053)
  t437 = extract<31:24>(v2053)
  t438 = extract<23:16>(v2053)
  t439 = extract<15:8>(v2053)
  t440 = extract<63:56>(v2055)
  t441 = extract<55:48>(v2055)
  t442 = extract<47:40>(v2055)
  t443 = extract<39:32>(v2055)
  t444 = extract<31:24>(v2055)
  t445 = extract<23:16>(v2055)
  t446 = extract<15:8>(v2055)
  t447 = extract<63:56>(v2057)
  t448 = extract<55:48>(v2057)
  t449 = extract<47:40>(v2057)
  t450 = extract<39:32>(v2057)
  t451 = extract<31:24>(v2057)
  t452 = extract<23:16>(v2057)
  t453 = extract<15:8>(v2057)
  t454 = extract<63:56>(v2403)
  t455 = extract<55:48>(v2403)
  t456 = extract<47:40>(v2403)
  t457 = extract<39:32>(v2403)
  t458 = extract<31:24>(v2403)
  t459 = extract<23:16>(v2403)
  t460 = extract<15:8>(v2403)
  t461 = extract<63:56>(v2059)
  t462 = extract<55:48>(v2059)
  t463 = extract<47:40>(v2059)
  t464 = extract<39:32>(v2059)
  t465 = extract<31:24>(v2059)
  t466 = extract<23:16>(v2059)
  t467 = extract<15:8>(v2059)
  t468 = extract<63:56>(v2049)
  t469 = extract<55:48>(v2049)
  t470 = extract<47:40>(v2049)
  t471 = extract<39:32>(v2049)
  t472 = extract<31:24>(v2049)
  t473 = extract<23:16>(v2049)
  t474 = extract<15:8>(v2049)
  t475 = extract<63:56>(v2805)
  t476 = extract<55:48>(v2805)
  t477 = extract<47:40>(v2805)
  t478 = extract<39:32>(v2805)
  t479 = extract<31:24>(v2805)
  t480 = extract<23:16>(v2805)
  t481 = extract<15:8>(v2805)
  t482 = extract<63:56>(v3050)
  t483 = extract<55:48>(v3050)
  t484 = extract<47:40>(v3050)
  t485 = extract<39:32>(v3050)
  t486 = extract<31:24>(v3050)
  t487 = extract<23:16>(v3050)
  t488 = extract<15:8>(v3050)
  t489 = extract<63:56>(v3063)
  t490 = extract<55:48>(v3063)
  t491 = extract<47:40>(v3063)
  t492 = extract<39:32>(v3063)
  t493 = extract<31:24>(v3063)
  t494 = extract<23:16>(v3063)
  t495 = extract<15:8>(v3063)
  t496 = extract<63:56>(v3089)
  t497 = extract<55:48>(v3089)
  t498 = extract<47:40>(v3089)
  t499 = extract<39:32>(v3089)
  t500 = extract<31:24>(v3089)
  t501 = extract<23:16>(v3089)
  t502 = extract<15:8>(v3089)
  t503 = extract<63:56>(v3117)
  t504 = extract<55:48>(v3117)
  t505 = extract<47:40>(v3117)
  t506 = extract<39:32>(v3117)
  t507 = extract<31:24>(v3117)
  t508 = extract<23:16>(v3117)
  t509 = extract<15:8>(v3117)
  t510 = extract<63:56>(v3115)
  t511 = extract<55:48>(v3115)
  t512 = extract<47:40>(v3115)
  t513 = extract<39:32>(v3115)
  t514 = extract<31:24>(v3115)
  t515 = extract<23:16>(v3115)
  t516 = extract<15:8>(v3115)
  t517 = extract<63:56>(v5936)
  t518 = extract<55:48>(v5936)
  t519 = extract<47:40>(v5936)
  t520 = extract<39:32>(v5936)
  t521 = extract<31:24>(v5936)
  t522 = extract<23:16>(v5936)
  t523 = extract<15:8>(v5936)
  t524 = (v6797 - v6804)
  t525 = extract<63:56>(v7156)
  t526 = extract<55:48>(v7156)
  t527 = extract<47:40>(v7156)
  t528 = extract<39:32>(v7156)
  t529 = extract<31:24>(v7156)
  t530 = extract<23:16>(v7156)
  t531 = extract<15:8>(v7156)
  t532 = extract<63:56>(v7257)
  t533 = extract<55:48>(v7257)
  t534 = extract<47:40>(v7257)
  t535 = extract<39:32>(v7257)
  t536 = extract<31:24>(v7257)
  t537 = extract<23:16>(v7257)
  t538 = extract<15:8>(v7257)
  t539 = extract<63:56>(v7346)
  t540 = extract<55:48>(v7346)
  t541 = extract<47:40>(v7346)
  t542 = extract<39:32>(v7346)
  t543 = extract<31:24>(v7346)
  t544 = extract<23:16>(v7346)
  t545 = extract<15:8>(v7346)
  t546 = extract<63:56>(v7469)
  t547 = extract<55:48>(v7469)
  t548 = extract<47:40>(v7469)
  t549 = extract<39:32>(v7469)
  t550 = extract<31:24>(v7469)
  t551 = extract<23:16>(v7469)
  t552 = extract<15:8>(v7469)
  t553 = extract<63:56>(v7685)
  t554 = extract<55:48>(v7685)
  t555 = extract<47:40>(v7685)
  t556 = extract<39:32>(v7685)
  t557 = extract<31:24>(v7685)
  t558 = extract<23:16>(v7685)
  t559 = extract<15:8>(v7685)
  t560 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7694, v7695, v7696, v7697, v7698, v7699, v7700, v7701)
  t561 = concat(v7624, v7625, v7626, v7627, v7628, v7629, v7630, v7631, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t562 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t563 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t564 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v7543, v7544, v7545, v7546, v7547, v7548, v7549, v7550)
  t565 = concat(v7478, v7479, v7480, v7481, v7482, v7483, v7484, v7485, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t566 = concat(v7355, v7356, v7357, v7358, v7359, v7360, v7361, v7362, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t567 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t568 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7266, v7267, v7268, v7269, v7270, v7271, v7272, v7273)
  t569 = concat(v7178, v7179, v7180, v7181, v7182, v7183, v7184, v7185, v7167, v7168, v7169, v7170, v7171, v7172, v7173, v7174)
  t570 = extract<63:56>(v8041)
  t571 = extract<55:48>(v8041)
  t572 = extract<47:40>(v8041)
  t573 = extract<39:32>(v8041)
  t574 = extract<31:24>(v8041)
  t575 = extract<23:16>(v8041)
  t576 = extract<15:8>(v8041)
  t577 = extract<63:56>(v8967)
  t578 = extract<55:48>(v8967)
  t579 = extract<47:40>(v8967)
  t580 = extract<39:32>(v8967)
  t581 = extract<31:24>(v8967)
  t582 = extract<23:16>(v8967)
  t583 = extract<15:8>(v8967)
  t584 = extract<63:56>(v9212)
  t585 = extract<55:48>(v9212)
  t586 = extract<47:40>(v9212)
  t587 = extract<39:32>(v9212)
  t588 = extract<31:24>(v9212)
  t589 = extract<23:16>(v9212)
  t590 = extract<15:8>(v9212)
  t591 = extract<63:56>(v9225)
  t592 = extract<55:48>(v9225)
  t593 = extract<47:40>(v9225)
  t594 = extract<39:32>(v9225)
  t595 = extract<31:24>(v9225)
  t596 = extract<23:16>(v9225)
  t597 = extract<15:8>(v9225)
  t598 = extract<63:56>(v9251)
  t599 = extract<55:48>(v9251)
  t600 = extract<47:40>(v9251)
  t601 = extract<39:32>(v9251)
  t602 = extract<31:24>(v9251)
  t603 = extract<23:16>(v9251)
  t604 = extract<15:8>(v9251)
  t605 = extract<63:56>(v9279)
  t606 = extract<55:48>(v9279)
  t607 = extract<47:40>(v9279)
  t608 = extract<39:32>(v9279)
  t609 = extract<31:24>(v9279)
  t610 = extract<23:16>(v9279)
  t611 = extract<15:8>(v9279)
  t612 = (extract<31:0>(v12019) & 0x1)
  t613 = extract<63:56>(v12070)
  t614 = extract<55:48>(v12070)
  t615 = extract<47:40>(v12070)
  t616 = extract<39:32>(v12070)
  t617 = extract<31:24>(v12069)
  t618 = extract<23:16>(v12069)
  t619 = extract<15:8>(v12069)
  t620 = extract<63:56>(v12099)
  t621 = extract<55:48>(v12099)
  t622 = extract<47:40>(v12099)
  t623 = extract<39:32>(v12099)
  t624 = extract<31:24>(v12099)
  t625 = extract<23:16>(v12099)
  t626 = extract<15:8>(v12099)
  t627 = extract<63:56>(v12470)
  t628 = extract<55:48>(v12470)
  t629 = extract<47:40>(v12470)
  t630 = extract<39:32>(v12470)
  t631 = extract<31:24>(v12470)
  t632 = extract<23:16>(v12470)
  t633 = extract<15:8>(v12470)
  t634 = (0x1 & extract<31:0>(v12532))
  t635 = extract<63:56>(v12535)
  t636 = extract<55:48>(v12535)
  t637 = extract<47:40>(v12535)
  t638 = extract<39:32>(v12535)
  t639 = extract<31:24>(v12534)
  t640 = extract<23:16>(v12534)
  t641 = extract<15:8>(v12534)
  t642 = extract<63:56>(v12659)
  t643 = extract<55:48>(v12659)
  t644 = extract<47:40>(v12659)
  t645 = extract<39:32>(v12659)
  t646 = extract<31:24>(v12659)
  t647 = extract<23:16>(v12659)
  t648 = extract<15:8>(v12659)
  t649 = (v12961 - v12968)
  t650 = extract<63:56>(v13156)
  t651 = extract<55:48>(v13156)
  t652 = extract<47:40>(v13156)
  t653 = extract<39:32>(v13156)
  t654 = extract<31:24>(v13156)
  t655 = extract<23:16>(v13156)
  t656 = extract<15:8>(v13156)
  t657 = extract<63:56>(v13164)
  t658 = extract<55:48>(v13164)
  t659 = extract<47:40>(v13164)
  t660 = extract<39:32>(v13164)
  t661 = extract<31:24>(v13164)
  t662 = extract<23:16>(v13164)
  t663 = extract<15:8>(v13164)
  t664 = extract<63:56>(v13320)
  t665 = extract<55:48>(v13320)
  t666 = extract<47:40>(v13320)
  t667 = extract<39:32>(v13320)
  t668 = extract<31:24>(v13320)
  t669 = extract<23:16>(v13320)
  t670 = extract<15:8>(v13320)
  t671 = extract<63:56>(v13421)
  t672 = extract<55:48>(v13421)
  t673 = extract<47:40>(v13421)
  t674 = extract<39:32>(v13421)
  t675 = extract<31:24>(v13421)
  t676 = extract<23:16>(v13421)
  t677 = extract<15:8>(v13421)
  t678 = extract<63:56>(v13442)
  t679 = extract<55:48>(v13442)
  t680 = extract<47:40>(v13442)
  t681 = extract<39:32>(v13442)
  t682 = extract<31:24>(v13442)
  t683 = extract<23:16>(v13442)
  t684 = extract<15:8>(v13442)
  t685 = extract<63:56>(v13510)
  t686 = extract<55:48>(v13510)
  t687 = extract<47:40>(v13510)
  t688 = extract<39:32>(v13510)
  t689 = extract<31:24>(v13510)
  t690 = extract<23:16>(v13510)
  t691 = extract<15:8>(v13510)
  t692 = extract<63:56>(v13633)
  t693 = extract<55:48>(v13633)
  t694 = extract<47:40>(v13633)
  t695 = extract<39:32>(v13633)
  t696 = extract<31:24>(v13633)
  t697 = extract<23:16>(v13633)
  t698 = extract<15:8>(v13633)
  t699 = extract<63:56>(v13698)
  t700 = extract<55:48>(v13698)
  t701 = extract<47:40>(v13698)
  t702 = extract<39:32>(v13698)
  t703 = extract<31:24>(v13698)
  t704 = extract<23:16>(v13698)
  t705 = extract<15:8>(v13698)
  t706 = extract<63:56>(v13779)
  t707 = extract<55:48>(v13779)
  t708 = extract<47:40>(v13779)
  t709 = extract<39:32>(v13779)
  t710 = extract<31:24>(v13779)
  t711 = extract<23:16>(v13779)
  t712 = extract<15:8>(v13779)
  t713 = extract<63:56>(v13849)
  t714 = extract<55:48>(v13849)
  t715 = extract<47:40>(v13849)
  t716 = extract<39:32>(v13849)
  t717 = extract<31:24>(v13849)
  t718 = extract<23:16>(v13849)
  t719 = extract<15:8>(v13849)
  t720 = extract<63:56>(v13995)
  t721 = extract<55:48>(v13995)
  t722 = extract<47:40>(v13995)
  t723 = extract<39:32>(v13995)
  t724 = extract<31:24>(v13995)
  t725 = extract<23:16>(v13995)
  t726 = extract<15:8>(v13995)
  t727 = extract<63:56>(v14032)
  t728 = extract<55:48>(v14032)
  t729 = extract<47:40>(v14032)
  t730 = extract<39:32>(v14032)
  t731 = extract<31:24>(v14032)
  t732 = extract<23:16>(v14032)
  t733 = extract<15:8>(v14032)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14174abf2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142aab6fb: mov rbp, rsp
    rbp = v2783;

    // 0x142aab705: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x142aab711: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142aab719: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x142aab759: mov r14, rcx
    r14 = v2864;

    // 0x142aab75c: mov r9, rcx
    r9 = v2864;

    // 0x142aab762: mov rcx, r14
    rcx = v2870;

    // 0x142aab78c: mov r15, rdi
    r15 = v2919;

    // 0x142aab79f: sub rcx, rdx
    rcx = v2932;

    // 0x142aab7b6: add rax, rdx
    rax = v2962;

    // 0x142aab7b9: add rax, rdi
    rax = v2970;

    // 0x142aab7c9: mov rdx, r8
    rdx = v2805;

    // 0x142aab7cc: sub rdx, rcx
    rdx = t1;

    // 0x142aab7d9: add rdi, rdx
    rdi = t2;

    // 0x142aab7e9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142aab7f8: add rdx, rdi
    rdx = v3038;

    // 0x142aab7fb: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142aab807: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142aab810: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142aab81c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142aab82b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142aab837: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x142aab83f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142aab84e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x142aab878: mov rcx, r14
    rcx = v2870;

    // 0x142aab896: add rax, rdx
    rax = v3200;

    // 0x142aab899: mov rcx, r9
    rcx = v2868;

    // 0x142aab89c: sub rcx, rbx
    rcx = t3;

    // 0x142aab8d5: mov rax, r8
    rax = v3076;

    // 0x142aab8ff: mov rdx, r14
    rdx = v2870;

    // 0x142aab905: sub rdx, r8
    rdx = v3320;

    // 0x142aab918: add rdi, r8
    rdi = v3346;

    // 0x142aab923: add rdi, r9
    rdi = v3354;

    // 0x142aab92f: imul rcx, rsi
    rcx = v3218;

    // 0x142aab95e: mov rdi, r14
    rdi = v2870;

    // 0x142aab971: imul r8, rsi
    r8 = v3449;

    // 0x142aab99f: add rcx, r9
    rcx = v3504;

    // 0x142aab9af: mov r8, rbx
    r8 = v3115;

    // 0x142aab9b2: sub r8, rdi
    r8 = t4;

    // 0x142aab9bf: add r9, r8
    r9 = t5;

    // 0x142aab9d3: add r8, r9
    r8 = v3555;

    // 0x142aab9f1: mov rcx, r14
    rcx = v2870;

    // 0x142aaba04: imul r8, rsi
    r8 = v3609;

    // 0x142aaba15: mov r9, rcx
    r9 = v3623;

    // 0x142aaba35: add rdi, rbx
    rdi = v3666;

    // 0x142aaba73: mov rbx, rdx
    rbx = v3688;

    // 0x142aaba7d: add r9, r8
    r9 = v3728;

    // 0x142aaba80: mov rdx, r8
    rdx = v3728;

    // 0x142aabaa5: mov r8, r14
    r8 = v2870;

    // 0x142aabac8: imul r9, rsi
    r9 = v3804;

    // 0x142aabaed: add rdi, rax
    rdi = v3867;

    // 0x142aabb12: add rax, rdx
    rax = v3757;

    // 0x142aabb30: mov rax, r14
    rax = v2870;

    // 0x142aabb43: imul rcx, rsi
    rcx = v3992;

    // 0x142aabb57: mov rdx, r13
    rdx = v3411;

    // 0x142aabb5a: mov rdi, r13
    rdi = v3411;

    // 0x142aabb5d: xor rdi, rax
    rdi = v4020;

    // 0x142aabb64: mov rcx, rdi
    rcx = v4033;

    // 0x142aabb6b: mov r9, rdi
    r9 = v4033;

    // 0x142aabb7f: mov r15, r13
    r15 = v3411;

    // 0x142aabb82: xor r15, rbx
    r15 = v4062;

    // 0x142aabb89: mov rcx, r15
    rcx = v4073;

    // 0x142aabb97: mov r12, r15
    r12 = v4073;

    // 0x142aabbf5: mov r12, r13
    r12 = v3411;

    // 0x142aabbfc: xor r12, rdi
    r12 = v4207;

    // 0x142aabc03: mov rcx, r12
    rcx = v4229;

    // 0x142aabc0a: mov r13, r12
    r13 = v4229;

    // 0x142aabc48: mov r12, rdx
    r12 = v4022;

    // 0x142aabc4b: xor r12, rdi
    r12 = v4319;

    // 0x142aabc52: mov rcx, r12
    rcx = v4330;

    // 0x142aabc59: mov r13, r12
    r13 = v4330;

    // 0x142aabcbd: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2818;

    // 0x142aabcc7: mov r13, rax
    r13 = v4465;

    // 0x142aabceb: imul rcx, rsi
    rcx = v4505;

    // 0x142aabd15: mov rax, qword ptr [rbp - 0x20]
    rax = v2921;

    // 0x142aabd1d: add r8, rbx
    r8 = v4560;

    // 0x142aabd5f: mov r10, rdx
    r10 = v4639;

    // 0x142aabd66: mov rdx, rax
    rdx = v4568;

    // 0x142aabd73: mov rax, qword ptr [rbp - 0x70]
    rax = v3102;

    // 0x142aabd77: mov r14, rax
    r14 = v4657;

    // 0x142aabd7a: xor r14, rsi
    r14 = v4655;

    // 0x142aabd81: mov rcx, r14
    rcx = v4668;

    // 0x142aabd88: mov rbx, r14
    rbx = v4668;

    // 0x142aabd92: add r10, r11
    r10 = v4647;

    // 0x142aabdaa: mov r14, rax
    r14 = v4657;

    // 0x142aabdad: xor r14, rsi
    r14 = v4727;

    // 0x142aabdb4: mov rcx, r14
    rcx = v4738;

    // 0x142aabdbb: mov r11, r14
    r11 = v4738;

    // 0x142aabde6: mov r15, rax
    r15 = v4657;

    // 0x142aabde9: xor r15, r14
    r15 = v4795;

    // 0x142aabdf0: mov rcx, r15
    rcx = v4806;

    // 0x142aabdf7: mov rbx, r15
    rbx = v4806;

    // 0x142aabe15: mov r15, rax
    r15 = v4657;

    // 0x142aabe18: mov r10, rax
    r10 = v4657;

    // 0x142aabe1b: xor r15, r14
    r15 = v4853;

    // 0x142aabe22: mov rcx, r15
    rcx = v4866;

    // 0x142aabe29: mov r12, r15
    r12 = v4866;

    // 0x142aabe57: mov r12, r13
    r12 = v4473;

    // 0x142aabe68: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2820;

    // 0x142aabe87: mov rax, r10
    rax = v4857;

    // 0x142aabe8a: xor rax, r15
    rax = v4986;

    // 0x142aabe91: mov rcx, rax
    rcx = v4997;

    // 0x142aabe98: mov r13, rax
    r13 = v4997;

    // 0x142aabec7: mov r14, rax
    r14 = v5065;

    // 0x142aabecc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2862;

    // 0x142aabed2: mov r13, rax
    r13 = v5075;

    // 0x142aabeea: mov r10, qword ptr [rbp - 0x58]
    r10 = v3415;

    // 0x142aabeee: mov rdi, r10
    rdi = v5106;

    // 0x142aabef1: xor rdi, rax
    rdi = v5104;

    // 0x142aabef8: mov rcx, rdi
    rcx = v5117;

    // 0x142aabeff: mov r11, rdi
    r11 = v5117;

    // 0x142aabf1d: mov rdi, r10
    rdi = v5106;

    // 0x142aabf20: xor rdi, rdx
    rdi = v5164;

    // 0x142aabf27: mov rcx, rdi
    rcx = v5175;

    // 0x142aabf2e: mov rax, rdi
    rax = v5175;

    // 0x142aabf59: mov rbx, r10
    rbx = v5106;

    // 0x142aabf5c: xor rbx, rdx
    rbx = v5231;

    // 0x142aabf63: mov rcx, rbx
    rcx = v5242;

    // 0x142aabf6a: mov r11, rbx
    r11 = v5242;

    // 0x142aabf71: shr r11, cl
    r11 = v5257;

    // 0x142aabf88: mov rbx, r10
    rbx = v5106;

    // 0x142aabf8b: xor rbx, rdx
    rbx = v5289;

    // 0x142aabf92: mov rcx, rbx
    rcx = v5300;

    // 0x142aabf99: mov r15, rbx
    r15 = v5300;

    // 0x142aabfdb: sub rax, r14
    rax = v5372;

    // 0x142aabff9: mov rsi, rcx
    rsi = v5420;

    // 0x142aac00a: mov r10, qword ptr [rbp - 0x18]
    r10 = v3411;

    // 0x142aac00e: xor r10, rdx
    r10 = v5440;

    // 0x142aac015: mov rcx, r10
    rcx = v5451;

    // 0x142aac01c: mov rdi, r10
    rdi = v5451;

    // 0x142aac030: add rax, r14
    rax = v5069;

    // 0x142aac033: sub rdi, rax
    rdi = v5491;

    // 0x142aac051: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3063;

    // 0x142aac055: mov r9, rsi
    r9 = v5530;

    // 0x142aac058: xor r9, rdi
    r9 = t6;

    // 0x142aac05b: imul r9, rdi
    r9 = t7;

    // 0x142aac05f: mov rcx, r9
    rcx = v5541;

    // 0x142aac062: shr rcx, 0x3c
    rcx = t8;

    // 0x142aac066: mov rdx, r9
    rdx = v5541;

    // 0x142aac069: shr rdx, 0x20
    rdx = t9;

    // 0x142aac06d: shr rdx, cl
    rdx = t10;

    // 0x142aac070: add r10, rax
    r10 = v5498;

    // 0x142aac073: xor rdx, r9
    rdx = t11;

    // 0x142aac076: imul rdx, rdi
    rdx = t12;

    // 0x142aac084: mov rdi, rsi
    rdi = v5530;

    // 0x142aac087: xor rdi, rax
    rdi = t13;

    // 0x142aac08a: imul rdi, rax
    rdi = t14;

    // 0x142aac08e: mov rcx, rdi
    rcx = v5600;

    // 0x142aac091: shr rcx, 0x3c
    rcx = t15;

    // 0x142aac095: mov r9, rdi
    r9 = v5600;

    // 0x142aac098: shr r9, 0x20
    r9 = t16;

    // 0x142aac09c: shr r9, cl
    r9 = t17;

    // 0x142aac09f: xor r9, rdi
    r9 = t18;

    // 0x142aac0a2: imul r9, rax
    r9 = t19;

    // 0x142aac0a6: xor r9, rdx
    r9 = t20;

    // 0x142aac0b3: xor rax, r9
    rax = t21;

    // 0x142aac0c0: mov r11, rsi
    r11 = v5530;

    // 0x142aac0c3: xor r11, r9
    r11 = t22;

    // 0x142aac0c6: imul r11, r9
    r11 = t23;

    // 0x142aac0ca: mov rcx, r11
    rcx = v5667;

    // 0x142aac0cd: shr rcx, 0x3c
    rcx = t24;

    // 0x142aac0d1: mov rdi, r11
    rdi = v5667;

    // 0x142aac0d4: shr rdi, 0x20
    rdi = t25;

    // 0x142aac0d8: shr rdi, cl
    rdi = t26;

    // 0x142aac0db: xor rdi, r11
    rdi = t27;

    // 0x142aac0de: imul rdi, r9
    rdi = t28;

    // 0x142aac0e2: xor rdi, rdx
    rdi = t29;

    // 0x142aac0ef: mov r11, rsi
    r11 = v5530;

    // 0x142aac0f2: mov rbx, rsi
    rbx = v5530;

    // 0x142aac0f5: xor r11, r9
    r11 = t30;

    // 0x142aac0f8: imul r11, r9
    r11 = t31;

    // 0x142aac0fc: mov rcx, r11
    rcx = v5727;

    // 0x142aac0ff: shr rcx, 0x3c
    rcx = t32;

    // 0x142aac103: mov r15, r11
    r15 = v5727;

    // 0x142aac106: shr r15, 0x20
    r15 = t33;

    // 0x142aac10a: shr r15, cl
    r15 = t34;

    // 0x142aac117: xor rcx, rdi
    rcx = t35;

    // 0x142aac11a: or rcx, rax
    rcx = t36;

    // 0x142aac11d: xor r15, r11
    r15 = t37;

    // 0x142aac120: imul r15, r9
    r15 = t38;

    // 0x142aac124: xor r15, rdx
    r15 = t39;

    // 0x142aac131: xor rax, r15
    rax = t40;

    // 0x142aac134: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2820;

    // 0x142aac13a: mov r9, qword ptr [rbp - 0x10]
    r9 = v3243;

    // 0x142aac14b: sub r11, r10
    r11 = v5812;

    // 0x142aac15a: mov r14, r11
    r14 = v5835;

    // 0x142aac15f: or rax, rcx
    rax = t41;

    // 0x142aac162: sete dil
    rdi = t42;

    // 0x142aac166: mov r11, rdi
    r11 = v5855;

    // 0x142aac173: mov rdi, rbx
    rdi = v5718;

    // 0x142aac176: xor rdi, rax
    rdi = t43;

    // 0x142aac179: imul rdi, rax
    rdi = t44;

    // 0x142aac17d: mov rcx, rdi
    rcx = v5870;

    // 0x142aac180: shr rcx, 0x3c
    rcx = t45;

    // 0x142aac184: mov rbx, rdi
    rbx = v5870;

    // 0x142aac187: shr rbx, 0x20
    rbx = t46;

    // 0x142aac18b: shr rbx, cl
    rbx = t47;

    // 0x142aac195: mov r15b, byte ptr [rbp - 0x40]
    r15 = t48;

    // 0x142aac1a4: xor rbx, rdi
    rbx = t49;

    // 0x142aac1a7: imul rbx, rax
    rbx = t50;

    // 0x142aac1ab: xor rbx, rdx
    rbx = t51;

    // 0x142aac1b2: mov rax, rbx
    rax = v5936;

    // 0x142aac1b5: sub rax, r10
    rax = v5954;

    // 0x142aac1b8: sub rax, r14
    rax = v5956;

    // 0x142aac1c5: add r15, rax
    r15 = t52;

    // 0x142aac1db: mov rbx, rsi
    rbx = v5799;

    // 0x142aac1e1: mov r11, rcx
    r11 = v6005;

    // 0x142aac1ee: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2805;

    // 0x142aac1f2: mov rdi, rsi
    rdi = v6011;

    // 0x142aac1f5: xor rdi, rax
    rdi = t53;

    // 0x142aac1f8: imul rdi, rax
    rdi = t54;

    // 0x142aac1fc: mov rcx, rdi
    rcx = v6022;

    // 0x142aac1ff: shr rcx, 0x3c
    rcx = t55;

    // 0x142aac203: mov rdx, rdi
    rdx = v6022;

    // 0x142aac206: shr rdx, 0x20
    rdx = t56;

    // 0x142aac20a: shr rdx, cl
    rdx = t57;

    // 0x142aac217: mov r9, qword ptr [rbp - 0x38]
    r9 = v4697;

    // 0x142aac21f: xor rdx, rdi
    rdx = t58;

    // 0x142aac222: imul rdx, rax
    rdx = t59;

    // 0x142aac230: mov rdi, rsi
    rdi = v6011;

    // 0x142aac233: xor rdi, rax
    rdi = t60;

    // 0x142aac236: imul rdi, rax
    rdi = t61;

    // 0x142aac23a: mov rcx, rdi
    rcx = v6088;

    // 0x142aac23d: shr rcx, 0x3c
    rcx = t62;

    // 0x142aac241: mov r8, rdi
    r8 = v6088;

    // 0x142aac244: shr r8, 0x20
    r8 = t63;

    // 0x142aac248: shr r8, cl
    r8 = t64;

    // 0x142aac24b: xor r8, rdi
    r8 = t65;

    // 0x142aac24e: imul r8, rax
    r8 = t66;

    // 0x142aac252: xor r8, rdx
    r8 = t67;

    // 0x142aac25f: mov rdi, rsi
    rdi = v6011;

    // 0x142aac262: xor rdi, rax
    rdi = t68;

    // 0x142aac265: imul rdi, rax
    rdi = t69;

    // 0x142aac269: mov rcx, rdi
    rcx = v6146;

    // 0x142aac26c: shr rcx, 0x3c
    rcx = t70;

    // 0x142aac270: mov r9, rdi
    r9 = v6146;

    // 0x142aac273: shr r9, 0x20
    r9 = t71;

    // 0x142aac277: shr r9, cl
    r9 = t72;

    // 0x142aac284: xor rcx, r8
    rcx = t73;

    // 0x142aac287: xor r9, rdi
    r9 = t74;

    // 0x142aac28a: imul r9, rax
    r9 = t75;

    // 0x142aac28e: xor r9, rdx
    r9 = t76;

    // 0x142aac29b: xor rax, r9
    rax = t77;

    // 0x142aac29e: or rax, rcx
    rax = t78;

    // 0x142aac2ab: mov r8, rsi
    r8 = v6011;

    // 0x142aac2ae: xor r8, rdi
    r8 = t79;

    // 0x142aac2b1: imul r8, rdi
    r8 = t80;

    // 0x142aac2b5: mov rcx, r8
    rcx = v6229;

    // 0x142aac2b8: shr rcx, 0x3c
    rcx = t81;

    // 0x142aac2bc: mov r9, r8
    r9 = v6229;

    // 0x142aac2bf: shr r9, 0x20
    r9 = t82;

    // 0x142aac2c3: shr r9, cl
    r9 = t83;

    // 0x142aac2c6: xor r9, r8
    r9 = t84;

    // 0x142aac2c9: imul r9, rdi
    r9 = t85;

    // 0x142aac2cd: xor r9, rdx
    r9 = t86;

    // 0x142aac2da: xor rcx, r9
    rcx = t87;

    // 0x142aac2dd: mov r9, rbx
    r9 = v6003;

    // 0x142aac2f8: add r8, r10
    r8 = v5570;

    // 0x142aac305: sub rbx, r8
    rbx = v6328;

    // 0x142aac316: or rcx, rax
    rcx = t88;

    // 0x142aac319: sete dil
    rdi = t89;

    // 0x142aac320: mov r13, r11
    r13 = v6371;

    // 0x142aac331: mov rdi, rsi
    rdi = v6011;

    // 0x142aac334: xor rdi, rax
    rdi = t90;

    // 0x142aac337: imul rdi, rax
    rdi = t91;

    // 0x142aac33b: mov rcx, rdi
    rcx = v6402;

    // 0x142aac33e: shr rcx, 0x3c
    rcx = t92;

    // 0x142aac342: mov r12, rdi
    r12 = v6402;

    // 0x142aac345: shr r12, 0x20
    r12 = t93;

    // 0x142aac349: shr r12, cl
    r12 = t94;

    // 0x142aac34c: xor r12, rdi
    r12 = t95;

    // 0x142aac34f: imul r12, rax
    r12 = t96;

    // 0x142aac353: xor r12, rdx
    r12 = t97;

    // 0x142aac356: sub r12, r10
    r12 = v6442;

    // 0x142aac359: sub r12, r14
    r12 = v6449;

    // 0x142aac35c: sub r12, r15
    r12 = v6457;

    // 0x142aac35f: sub r12, rbx
    r12 = v6465;

    // 0x142aac36c: add r11, r12
    r11 = t98;

    // 0x142aac37e: add r8, rax
    r8 = v6495;

    // 0x142aac38b: mov r14, qword ptr [rbp - 0x88]
    r14 = v3117;

    // 0x142aac392: mov r12, r14
    r12 = v6518;

    // 0x142aac395: xor r12, rax
    r12 = t99;

    // 0x142aac398: imul r12, rax
    r12 = t100;

    // 0x142aac39c: mov rcx, r12
    rcx = v6529;

    // 0x142aac39f: shr rcx, 0x3c
    rcx = t101;

    // 0x142aac3a3: mov rdx, r12
    rdx = v6529;

    // 0x142aac3a6: shr rdx, 0x20
    rdx = t102;

    // 0x142aac3aa: shr rdx, cl
    rdx = t103;

    // 0x142aac3b7: sub r13, r8
    r13 = v6558;

    // 0x142aac3ba: xor rdx, r12
    rdx = t104;

    // 0x142aac3bd: imul rdx, rax
    rdx = t105;

    // 0x142aac3cb: mov r8, r14
    r8 = v6518;

    // 0x142aac3ce: xor r8, rax
    r8 = t106;

    // 0x142aac3d1: imul r8, rax
    r8 = t107;

    // 0x142aac3d5: mov rcx, r8
    rcx = v6590;

    // 0x142aac3d8: shr rcx, 0x3c
    rcx = t108;

    // 0x142aac3dc: mov r12, r8
    r12 = v6590;

    // 0x142aac3df: shr r12, 0x20
    r12 = t109;

    // 0x142aac3e3: shr r12, cl
    r12 = t110;

    // 0x142aac3e6: xor r12, r8
    r12 = t111;

    // 0x142aac3e9: imul r12, rax
    r12 = t112;

    // 0x142aac3ed: xor r12, rdx
    r12 = t113;

    // 0x142aac3fa: mov rax, r14
    rax = v6518;

    // 0x142aac3fd: xor rax, rsi
    rax = t114;

    // 0x142aac400: imul rax, rsi
    rax = t115;

    // 0x142aac404: mov rcx, rax
    rcx = v6648;

    // 0x142aac407: shr rcx, 0x3c
    rcx = t116;

    // 0x142aac40b: mov r8, rax
    r8 = v6648;

    // 0x142aac40e: shr r8, 0x20
    r8 = t117;

    // 0x142aac412: shr r8, cl
    r8 = t118;

    // 0x142aac41f: xor rcx, r12
    rcx = t119;

    // 0x142aac422: xor r8, rax
    r8 = t120;

    // 0x142aac425: imul r8, rsi
    r8 = t121;

    // 0x142aac429: xor r8, rdx
    r8 = t122;

    // 0x142aac436: xor rax, r8
    rax = t123;

    // 0x142aac43c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2921;

    // 0x142aac44b: or rax, rcx
    rax = t124;

    // 0x142aac44e: sete sil
    rsi = t125;

    // 0x142aac45c: mov rax, r14
    rax = v6518;

    // 0x142aac45f: xor rax, r9
    rax = t126;

    // 0x142aac462: imul rax, r9
    rax = t127;

    // 0x142aac466: mov rcx, rax
    rcx = v6750;

    // 0x142aac469: shr rcx, 0x3c
    rcx = t128;

    // 0x142aac46d: mov r8, rax
    r8 = v6750;

    // 0x142aac470: shr r8, 0x20
    r8 = t129;

    // 0x142aac474: shr r8, cl
    r8 = t130;

    // 0x142aac47a: xor r8, rax
    r8 = t131;

    // 0x142aac47d: imul r8, r9
    r8 = t132;

    // 0x142aac481: xor r8, rdx
    r8 = t133;

    // 0x142aac494: sete r9b
    r9 = t134;

    // 0x142aac4a2: xor r14, rdi
    r14 = t135;

    // 0x142aac4a5: imul r14, rdi
    r14 = t136;

    // 0x142aac4a9: mov rcx, r14
    rcx = v6832;

    // 0x142aac4ac: shr rcx, 0x3c
    rcx = t137;

    // 0x142aac4b0: mov r8, r14
    r8 = v6832;

    // 0x142aac4b3: shr r8, 0x20
    r8 = t138;

    // 0x142aac4b7: shr r8, cl
    r8 = t139;

    // 0x142aac4c1: xor r8, r14
    r8 = t140;

    // 0x142aac4c4: imul r8, rdi
    r8 = t141;

    // 0x142aac4c8: xor r8, rdx
    r8 = t142;

    // 0x142aac4cb: sub r8, r10
    r8 = v6881;

    // 0x142aac4ce: sub r8, qword ptr [rbp - 0xa0]
    r8 = v6888;

    // 0x142aac4d5: sub r8, r15
    r8 = v6896;

    // 0x142aac4d8: sub r8, rbx
    r8 = v6904;

    // 0x142aac4db: sub r8, r11
    r8 = v6912;

    // 0x142aac4de: sub r8, r13
    r8 = v6920;

    // 0x142aac4eb: add rax, r8
    rax = t143;

    // 0x142aac4ee: add r10, qword ptr [rbp - 0x90]
    r10 = v3025;

    // 0x142aac4f5: add r10, qword ptr [rbp - 0xb0]
    r10 = v6946;

    // 0x142aac4fc: add r10, qword ptr [rbp - 0xa8]
    r10 = v6954;

    // 0x142aac503: add r10, r13
    r10 = v6962;

    // 0x142aac517: add rcx, rax
    rcx = v6980;

    // 0x142aac51a: mov r13, rcx
    r13 = v6992;

    // 0x142aac521: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4285;

    // 0x142aac528: or rcx, qword ptr [rbp - 0xd0]
    rcx = v4185;

    // 0x142aac52f: mov r10, qword ptr [rbp - 0x50]
    r10 = v2820;

    // 0x142aac538: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3050;

    // 0x142aac53f: mov r15, qword ptr [rbp - 0x58]
    r15 = v3415;

    // 0x142aac543: sub r8, r15
    r8 = v7028;

    // 0x142aac546: mov rax, qword ptr [rbp - 0x28]
    rax = v5822;

    // 0x142aac54a: mov r11, qword ptr [rbp - 0x38]
    r11 = v6338;

    // 0x142aac54e: or rax, r11
    rax = v7042;

    // 0x142aac551: or rax, qword ptr [rbp - 0x18]
    rax = v5907;

    // 0x142aac555: or rax, qword ptr [rbp - 0x10]
    rax = v6371;

    // 0x142aac560: or rcx, qword ptr [rbp - 0xc0]
    rcx = v4386;

    // 0x142aac56a: or r9, r12
    r9 = v6724;

    // 0x142aac578: mov r14, rax
    r14 = v7058;

    // 0x142aac57b: or r14, rdi
    r14 = v7111;

    // 0x142aac57e: imul r8, r14
    r8 = v7032;

    // 0x142aac582: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4465;

    // 0x142aac586: sub rsi, r15
    rsi = v7126;

    // 0x142aac589: sub rsi, r8
    rsi = t144;

    // 0x142aac58c: add r8, r15
    r8 = v7122;

    // 0x142aac593: add rsi, r8
    rsi = v7144;

    // 0x142aac596: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x142aac5b3: mov r15, r10
    r15 = v7022;

    // 0x142aac5ba: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3063;

    // 0x142aac5be: sub rsi, r8
    rsi = t145;

    // 0x142aac5cb: add r10, rsi
    r10 = t146;

    // 0x142aac5ce: mov rsi, rax
    rsi = v7058;

    // 0x142aac5d1: or rsi, r9
    rsi = v7083;

    // 0x142aac5d4: or rdi, rsi
    rdi = v7111;

    // 0x142aac5d7: imul rdi, r10
    rdi = v7219;

    // 0x142aac5e8: add r10, rdi
    r10 = t147;

    // 0x142aac5f0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6371;

    // 0x142aac5f4: or rdx, r11
    rdx = v7042;

    // 0x142aac5fb: mov r11, qword ptr [rbp - 0x80]
    r11 = v2805;

    // 0x142aac5ff: mov r10, qword ptr [rbp - 0x108]
    r10 = v3130;

    // 0x142aac606: sub r10, r11
    r10 = t148;

    // 0x142aac60d: mov r8, qword ptr [rbp - 0x88]
    r8 = v3117;

    // 0x142aac614: sub r8, r11
    r8 = t149;

    // 0x142aac617: mov rdi, r8
    rdi = v7314;

    // 0x142aac61a: mov rbx, r8
    rbx = v7314;

    // 0x142aac61d: sub rdi, r10
    rdi = v7322;

    // 0x142aac620: add r10, r11
    r10 = v7296;

    // 0x142aac627: add rdi, r10
    rdi = v7334;

    // 0x142aac63f: mov r13, qword ptr [rbp - 0x110]
    r13 = v3089;

    // 0x142aac646: sub rdi, r13
    rdi = t150;

    // 0x142aac653: add r8, rdi
    r8 = t151;

    // 0x142aac656: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5075;

    // 0x142aac66b: sub rdi, r13
    rdi = t152;

    // 0x142aac66e: sub rdi, r8
    rdi = v7409;

    // 0x142aac67b: add r10, rdi
    r10 = t153;

    // 0x142aac67e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5420;

    // 0x142aac686: add r10, r8
    r10 = v7396;

    // 0x142aac689: add r13, r10
    r13 = v7374;

    // 0x142aac693: add r10, r13
    r10 = v7449;

    // 0x142aac69e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3102;

    // 0x142aac6b6: imul rsi, r14
    rsi = v7500;

    // 0x142aac6ba: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3927;

    // 0x142aac6cf: add rsi, rdi
    rsi = v7530;

    // 0x142aac6da: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3115;

    // 0x142aac6e1: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3247;

    // 0x142aac6e8: sub rsi, rdi
    rsi = v7553;

    // 0x142aac6eb: or rax, rdx
    rax = v7394;

    // 0x142aac6ee: or rax, rcx
    rax = v7435;

    // 0x142aac6f1: mov r13, rcx
    r13 = v7435;

    // 0x142aac6f8: mov r8, qword ptr [rbp - 0x78]
    r8 = v4465;

    // 0x142aac6fc: sub r8, rdi
    r8 = v7585;

    // 0x142aac6ff: sub r8, rax
    r8 = v7587;

    // 0x142aac706: add r8, rax
    r8 = v7581;

    // 0x142aac709: add r8, rdi
    r8 = v7555;

    // 0x142aac714: imul rbx, r14
    rbx = v7324;

    // 0x142aac725: sub rax, r11
    rax = t154;

    // 0x142aac728: sub rax, rbx
    rax = t155;

    // 0x142aac735: add rsi, rax
    rsi = t156;

    // 0x142aac73c: add rsi, rbx
    rsi = v7634;

    // 0x142aac73f: add rsi, r11
    rsi = t157;

    // 0x142aac757: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3415;

    // 0x142aac75b: sub rdx, rbx
    rdx = v7706;

    // 0x142aac778: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3025;

    // 0x142aac77f: mov r11, qword ptr [rbp - 0x60]
    r11 = v3076;

    // 0x142aac7a3: add rdi, qword ptr [rbp - 0x40]
    rdi = t158;

    // 0x142aac7a7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5822;

    // 0x142aac7af: sub rdi, r8
    rdi = v7782;

    // 0x142aac7bc: add r10, rdi
    r10 = t159;

    // 0x142aac7bf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5907;

    // 0x142aac7c7: or rdi, rcx
    rdi = v7790;

    // 0x142aac7ce: add rax, rbx
    rax = v7713;

    // 0x142aac7d9: add r8, rdx
    r8 = v7735;

    // 0x142aac7e9: add rax, r10
    rax = v7860;

    // 0x142aac7f4: add rsi, qword ptr [rbp - 0xb8]
    rsi = v7756;

    // 0x142aac803: or r13, qword ptr [rbp - 0x30]
    r13 = v5075;

    // 0x142aac82d: add rdx, r13
    rdx = v7925;

    // 0x142aac834: sub r13, rdx
    r13 = v7921;

    // 0x142aac841: add rsi, r13
    rsi = v7947;

    // 0x142aac849: sub r13, rsi
    r13 = v7939;

    // 0x142aac856: add rdi, r13
    rdi = v7969;

    // 0x142aac85d: add rax, r11
    rax = v7744;

    // 0x142aac860: add rax, rdx
    rax = v7983;

    // 0x142aac863: add rax, rsi
    rax = v7991;

    // 0x142aac866: add rax, rdi
    rax = v7999;

    // 0x142aac881: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7868;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7887;

    // 0x14038d65a: mov rsp, r12
    rsp = v7164;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;

    // 0x14038d691: mov r12, rsp
    r12 = v8853;

    // 0x142aab6fb: mov rbp, rsp
    rbp = v8945;

    // 0x142aab705: mov r8, qword ptr [r12 + 0x88]
    r8 = v7346;

    // 0x142aab719: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v8906;

    // 0x142aab759: mov r14, rcx
    r14 = v9026;

    // 0x142aab75c: mov r9, rcx
    r9 = v9026;

    // 0x142aab762: mov rcx, r14
    rcx = v9032;

    // 0x142aab775: imul rdx, rsi
    rdx = v9052;

    // 0x142aab78c: mov r15, rdi
    r15 = v9081;

    // 0x142aab7b9: add rax, rdi
    rax = v9132;

    // 0x142aab7c9: mov rdx, r8
    rdx = v8967;

    // 0x142aab7cc: sub rdx, rcx
    rdx = t170;

    // 0x142aab7d9: add rdi, rdx
    rdi = t171;

    // 0x142aab7e9: mov rcx, qword ptr [r12]
    rcx = v8885;

    // 0x142aab7f8: add rdx, rdi
    rdx = v9179;

    // 0x142aab7fb: mov rcx, qword ptr [r12 + 8]
    rcx = v7156;

    // 0x142aab807: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7257;

    // 0x142aab81c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7469;

    // 0x142aab83f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7685;

    // 0x142aab878: mov rcx, r14
    rcx = v9032;

    // 0x142aab88b: imul rdx, rsi
    rdx = v9339;

    // 0x142aab899: mov rcx, r9
    rcx = v9030;

    // 0x142aab89c: sub rcx, rbx
    rcx = v9378;

    // 0x142aab8bd: mov rax, qword ptr [rdx + rax]
    rax = v9204;

    // 0x142aab8d5: mov rax, r8
    rax = v9238;

    // 0x142aab8fb: imul r8, rsi
    r8 = v9468;

    // 0x142aab8ff: mov rdx, r14
    rdx = v9032;

    // 0x142aab91f: imul r9, r13
    r9 = v9500;

    // 0x142aab92f: imul rcx, rsi
    rcx = v9380;

    // 0x142aab949: mov rcx, qword ptr [rcx + rdi]
    rcx = v9204;

    // 0x142aab95e: mov rdi, r14
    rdi = v9032;

    // 0x142aab971: imul r8, rsi
    r8 = v9611;

    // 0x142aab99f: add rcx, r9
    rcx = v9666;

    // 0x142aab9af: mov r8, rbx
    r8 = v9277;

    // 0x142aab9d3: add r8, r9
    r8 = v9717;

    // 0x142aab9f1: mov rcx, r14
    rcx = v9032;

    // 0x142aaba04: imul r8, rsi
    r8 = v9771;

    // 0x142aaba15: mov r9, rcx
    r9 = v9785;

    // 0x142aaba35: add rdi, rbx
    rdi = v9828;

    // 0x142aaba73: mov rbx, rdx
    rbx = v9850;

    // 0x142aaba7d: add r9, r8
    r9 = v9890;

    // 0x142aaba80: mov rdx, r8
    rdx = v9890;

    // 0x142aabaa5: mov r8, r14
    r8 = v9032;

    // 0x142aabac8: imul r9, rsi
    r9 = v9966;

    // 0x142aabaed: add rdi, rax
    rdi = v10029;

    // 0x142aabb12: add rax, rdx
    rax = v9919;

    // 0x142aabb30: mov rax, r14
    rax = v9032;

    // 0x142aabb43: imul rcx, rsi
    rcx = v10154;

    // 0x142aabb57: mov rdx, r13
    rdx = v9573;

    // 0x142aabb5a: mov rdi, r13
    rdi = v9573;

    // 0x142aabb64: mov rcx, rdi
    rcx = v10195;

    // 0x142aabb6b: mov r9, rdi
    r9 = v10195;

    // 0x142aabb7f: mov r15, r13
    r15 = v9573;

    // 0x142aabb89: mov rcx, r15
    rcx = v10235;

    // 0x142aabb97: mov r12, r15
    r12 = v10235;

    // 0x142aabbf5: mov r12, r13
    r12 = v9573;

    // 0x142aabc03: mov rcx, r12
    rcx = v10391;

    // 0x142aabc0a: mov r13, r12
    r13 = v10391;

    // 0x142aabc48: mov r12, rdx
    r12 = v10184;

    // 0x142aabc52: mov rcx, r12
    rcx = v10492;

    // 0x142aabc59: mov r13, r12
    r13 = v10492;

    // 0x142aabcbd: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8980;

    // 0x142aabcc7: mov r13, rax
    r13 = v10627;

    // 0x142aabceb: imul rcx, rsi
    rcx = v10667;

    // 0x142aabd15: mov rax, qword ptr [rbp - 0x20]
    rax = v9083;

    // 0x142aabd1d: add r8, rbx
    r8 = v10722;

    // 0x142aabd5f: mov r10, rdx
    r10 = v10801;

    // 0x142aabd66: mov rdx, rax
    rdx = v10730;

    // 0x142aabd73: mov rax, qword ptr [rbp - 0x70]
    rax = v9264;

    // 0x142aabd77: mov r14, rax
    r14 = v10819;

    // 0x142aabd7a: xor r14, rsi
    r14 = v10817;

    // 0x142aabd81: mov rcx, r14
    rcx = v10830;

    // 0x142aabd88: mov rbx, r14
    rbx = v10830;

    // 0x142aabd92: add r10, r11
    r10 = v10809;

    // 0x142aabdaa: mov r14, rax
    r14 = v10819;

    // 0x142aabdad: xor r14, rsi
    r14 = v10889;

    // 0x142aabdb4: mov rcx, r14
    rcx = v10900;

    // 0x142aabdbb: mov r11, r14
    r11 = v10900;

    // 0x142aabde6: mov r15, rax
    r15 = v10819;

    // 0x142aabde9: xor r15, r14
    r15 = v10957;

    // 0x142aabdf0: mov rcx, r15
    rcx = v10968;

    // 0x142aabdf7: mov rbx, r15
    rbx = v10968;

    // 0x142aabe15: mov r15, rax
    r15 = v10819;

    // 0x142aabe18: mov r10, rax
    r10 = v10819;

    // 0x142aabe1b: xor r15, r14
    r15 = v11015;

    // 0x142aabe22: mov rcx, r15
    rcx = v11028;

    // 0x142aabe29: mov r12, r15
    r12 = v11028;

    // 0x142aabe57: mov r12, r13
    r12 = v10635;

    // 0x142aabe68: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8982;

    // 0x142aabe87: mov rax, r10
    rax = v11019;

    // 0x142aabe8a: xor rax, r15
    rax = v11148;

    // 0x142aabe91: mov rcx, rax
    rcx = v11159;

    // 0x142aabe98: mov r13, rax
    r13 = v11159;

    // 0x142aabec7: mov r14, rax
    r14 = v11227;

    // 0x142aabecc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9024;

    // 0x142aabed2: mov r13, rax
    r13 = v11237;

    // 0x142aabeea: mov r10, qword ptr [rbp - 0x58]
    r10 = v9577;

    // 0x142aabeee: mov rdi, r10
    rdi = v11268;

    // 0x142aabef8: mov rcx, rdi
    rcx = v11279;

    // 0x142aabeff: mov r11, rdi
    r11 = v11279;

    // 0x142aabf1d: mov rdi, r10
    rdi = v11268;

    // 0x142aabf27: mov rcx, rdi
    rcx = v11337;

    // 0x142aabf2e: mov rax, rdi
    rax = v11337;

    // 0x142aabf59: mov rbx, r10
    rbx = v11268;

    // 0x142aabf63: mov rcx, rbx
    rcx = v11404;

    // 0x142aabf6a: mov r11, rbx
    r11 = v11404;

    // 0x142aabf88: mov rbx, r10
    rbx = v11268;

    // 0x142aabf92: mov rcx, rbx
    rcx = v11462;

    // 0x142aabf99: mov r15, rbx
    r15 = v11462;

    // 0x142aabfa0: shr r15, cl
    r15 = v11477;

    // 0x142aabfdb: sub rax, r14
    rax = v11534;

    // 0x142aabfe4: imul rax, r13
    rax = v11555;

    // 0x142aabff9: mov rsi, rcx
    rsi = v11582;

    // 0x142aac00a: mov r10, qword ptr [rbp - 0x18]
    r10 = v9573;

    // 0x142aac015: mov rcx, r10
    rcx = v11613;

    // 0x142aac01c: mov rdi, r10
    rdi = v11613;

    // 0x142aac030: add rax, r14
    rax = v11563;

    // 0x142aac051: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9225;

    // 0x142aac055: mov r9, rsi
    r9 = v11692;

    // 0x142aac058: xor r9, rdi
    r9 = t172;

    // 0x142aac05b: imul r9, rdi
    r9 = t173;

    // 0x142aac05f: mov rcx, r9
    rcx = v11703;

    // 0x142aac062: shr rcx, 0x3c
    rcx = t174;

    // 0x142aac066: mov rdx, r9
    rdx = v11703;

    // 0x142aac069: shr rdx, 0x20
    rdx = t175;

    // 0x142aac06d: shr rdx, cl
    rdx = t176;

    // 0x142aac070: add r10, rax
    r10 = v11660;

    // 0x142aac073: xor rdx, r9
    rdx = t177;

    // 0x142aac076: imul rdx, rdi
    rdx = t178;

    // 0x142aac084: mov rdi, rsi
    rdi = v11692;

    // 0x142aac087: xor rdi, rax
    rdi = t179;

    // 0x142aac08a: imul rdi, rax
    rdi = t180;

    // 0x142aac08e: mov rcx, rdi
    rcx = v11762;

    // 0x142aac091: shr rcx, 0x3c
    rcx = t181;

    // 0x142aac095: mov r9, rdi
    r9 = v11762;

    // 0x142aac098: shr r9, 0x20
    r9 = t182;

    // 0x142aac09c: shr r9, cl
    r9 = t183;

    // 0x142aac09f: xor r9, rdi
    r9 = t184;

    // 0x142aac0a2: imul r9, rax
    r9 = t185;

    // 0x142aac0a6: xor r9, rdx
    r9 = t186;

    // 0x142aac0b3: xor rax, r9
    rax = t187;

    // 0x142aac0c0: mov r11, rsi
    r11 = v11692;

    // 0x142aac0c3: xor r11, r9
    r11 = t188;

    // 0x142aac0c6: imul r11, r9
    r11 = t189;

    // 0x142aac0ca: mov rcx, r11
    rcx = v11829;

    // 0x142aac0cd: shr rcx, 0x3c
    rcx = t190;

    // 0x142aac0d1: mov rdi, r11
    rdi = v11829;

    // 0x142aac0d4: shr rdi, 0x20
    rdi = t191;

    // 0x142aac0d8: shr rdi, cl
    rdi = t192;

    // 0x142aac0db: xor rdi, r11
    rdi = t193;

    // 0x142aac0de: imul rdi, r9
    rdi = t194;

    // 0x142aac0e2: xor rdi, rdx
    rdi = t195;

    // 0x142aac0ef: mov r11, rsi
    r11 = v11692;

    // 0x142aac0f2: mov rbx, rsi
    rbx = v11692;

    // 0x142aac0f5: xor r11, r9
    r11 = t196;

    // 0x142aac0f8: imul r11, r9
    r11 = t197;

    // 0x142aac0fc: mov rcx, r11
    rcx = v11889;

    // 0x142aac0ff: shr rcx, 0x3c
    rcx = t198;

    // 0x142aac103: mov r15, r11
    r15 = v11889;

    // 0x142aac106: shr r15, 0x20
    r15 = t199;

    // 0x142aac10a: shr r15, cl
    r15 = t200;

    // 0x142aac117: xor rcx, rdi
    rcx = t201;

    // 0x142aac11a: or rcx, rax
    rcx = t202;

    // 0x142aac11d: xor r15, r11
    r15 = t203;

    // 0x142aac120: imul r15, r9
    r15 = t204;

    // 0x142aac124: xor r15, rdx
    r15 = t205;

    // 0x142aac131: xor rax, r15
    rax = t206;

    // 0x142aac134: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8982;

    // 0x142aac13a: mov r9, qword ptr [rbp - 0x10]
    r9 = v9405;

    // 0x142aac156: imul r11, rdi
    r11 = v11976;

    // 0x142aac15a: mov r14, r11
    r14 = v11997;

    // 0x142aac15f: or rax, rcx
    rax = t207;

    // 0x142aac162: sete dil
    rdi = t208;

    // 0x142aac166: mov r11, rdi
    r11 = v12017;

    // 0x142aac173: mov rdi, rbx
    rdi = v11880;

    // 0x142aac176: xor rdi, rax
    rdi = t209;

    // 0x142aac179: imul rdi, rax
    rdi = t210;

    // 0x142aac17d: mov rcx, rdi
    rcx = v12032;

    // 0x142aac180: shr rcx, 0x3c
    rcx = t211;

    // 0x142aac184: mov rbx, rdi
    rbx = v12032;

    // 0x142aac187: shr rbx, 0x20
    rbx = t212;

    // 0x142aac18b: shr rbx, cl
    rbx = t213;

    // 0x142aac195: mov r15b, byte ptr [rbp - 0x40]
    r15 = t214;

    // 0x142aac19d: and r11d, r9d
    r11 = t215;

    // 0x142aac1a4: xor rbx, rdi
    rbx = t216;

    // 0x142aac1a7: imul rbx, rax
    rbx = t217;

    // 0x142aac1ab: xor rbx, rdx
    rbx = t218;

    // 0x142aac1b2: mov rax, rbx
    rax = v12099;

    // 0x142aac1b5: sub rax, r10
    rax = t219;

    // 0x142aac1b8: sub rax, r14
    rax = t220;

    // 0x142aac1c5: add r15, rax
    r15 = t221;

    // 0x142aac1c8: imul r15, r11
    r15 = t222;

    // 0x142aac1db: mov rbx, rsi
    rbx = v11961;

    // 0x142aac1e1: mov r11, rcx
    r11 = v12168;

    // 0x142aac1ee: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8967;

    // 0x142aac1f2: mov rdi, rsi
    rdi = v12174;

    // 0x142aac1f5: xor rdi, rax
    rdi = t223;

    // 0x142aac1f8: imul rdi, rax
    rdi = t224;

    // 0x142aac1fc: mov rcx, rdi
    rcx = v12185;

    // 0x142aac1ff: shr rcx, 0x3c
    rcx = t225;

    // 0x142aac203: mov rdx, rdi
    rdx = v12185;

    // 0x142aac206: shr rdx, 0x20
    rdx = t226;

    // 0x142aac20a: shr rdx, cl
    rdx = t227;

    // 0x142aac217: mov r9, qword ptr [rbp - 0x38]
    r9 = v10859;

    // 0x142aac21f: xor rdx, rdi
    rdx = t228;

    // 0x142aac222: imul rdx, rax
    rdx = t229;

    // 0x142aac230: mov rdi, rsi
    rdi = v12174;

    // 0x142aac233: xor rdi, rax
    rdi = t230;

    // 0x142aac236: imul rdi, rax
    rdi = t231;

    // 0x142aac23a: mov rcx, rdi
    rcx = v12251;

    // 0x142aac23d: shr rcx, 0x3c
    rcx = t232;

    // 0x142aac241: mov r8, rdi
    r8 = v12251;

    // 0x142aac244: shr r8, 0x20
    r8 = t233;

    // 0x142aac248: shr r8, cl
    r8 = t234;

    // 0x142aac24b: xor r8, rdi
    r8 = t235;

    // 0x142aac24e: imul r8, rax
    r8 = t236;

    // 0x142aac252: xor r8, rdx
    r8 = t237;

    // 0x142aac25f: mov rdi, rsi
    rdi = v12174;

    // 0x142aac262: xor rdi, rax
    rdi = t238;

    // 0x142aac265: imul rdi, rax
    rdi = t239;

    // 0x142aac269: mov rcx, rdi
    rcx = v12309;

    // 0x142aac26c: shr rcx, 0x3c
    rcx = t240;

    // 0x142aac270: mov r9, rdi
    r9 = v12309;

    // 0x142aac273: shr r9, 0x20
    r9 = t241;

    // 0x142aac277: shr r9, cl
    r9 = t242;

    // 0x142aac284: xor rcx, r8
    rcx = t243;

    // 0x142aac287: xor r9, rdi
    r9 = t244;

    // 0x142aac28a: imul r9, rax
    r9 = t245;

    // 0x142aac28e: xor r9, rdx
    r9 = t246;

    // 0x142aac29b: xor rax, r9
    rax = t247;

    // 0x142aac29e: or rax, rcx
    rax = t248;

    // 0x142aac2ab: mov r8, rsi
    r8 = v12174;

    // 0x142aac2ae: xor r8, rdi
    r8 = t249;

    // 0x142aac2b1: imul r8, rdi
    r8 = t250;

    // 0x142aac2b5: mov rcx, r8
    rcx = v12392;

    // 0x142aac2b8: shr rcx, 0x3c
    rcx = t251;

    // 0x142aac2bc: mov r9, r8
    r9 = v12392;

    // 0x142aac2bf: shr r9, 0x20
    r9 = t252;

    // 0x142aac2c3: shr r9, cl
    r9 = t253;

    // 0x142aac2c6: xor r9, r8
    r9 = t254;

    // 0x142aac2c9: imul r9, rdi
    r9 = t255;

    // 0x142aac2cd: xor r9, rdx
    r9 = t256;

    // 0x142aac2da: xor rcx, r9
    rcx = t257;

    // 0x142aac2dd: mov r9, rbx
    r9 = v12166;

    // 0x142aac2ed: lea r8, [r14 + r15]
    r8 = t258;

    // 0x142aac2f8: add r8, r10
    r8 = t259;

    // 0x142aac305: sub rbx, r8
    rbx = t260;

    // 0x142aac310: imul rbx, rdi
    rbx = v12493;

    // 0x142aac316: or rcx, rax
    rcx = t261;

    // 0x142aac319: sete dil
    rdi = t262;

    // 0x142aac31d: and r11d, edi
    r11 = t263;

    // 0x142aac320: mov r13, r11
    r13 = v12535;

    // 0x142aac331: mov rdi, rsi
    rdi = v12174;

    // 0x142aac334: xor rdi, rax
    rdi = t264;

    // 0x142aac337: imul rdi, rax
    rdi = t265;

    // 0x142aac33b: mov rcx, rdi
    rcx = v12566;

    // 0x142aac33e: shr rcx, 0x3c
    rcx = t266;

    // 0x142aac342: mov r12, rdi
    r12 = v12566;

    // 0x142aac345: shr r12, 0x20
    r12 = t267;

    // 0x142aac349: shr r12, cl
    r12 = t268;

    // 0x142aac34c: xor r12, rdi
    r12 = t269;

    // 0x142aac34f: imul r12, rax
    r12 = t270;

    // 0x142aac353: xor r12, rdx
    r12 = t271;

    // 0x142aac356: sub r12, r10
    r12 = t272;

    // 0x142aac359: sub r12, r14
    r12 = t273;

    // 0x142aac35c: sub r12, r15
    r12 = t274;

    // 0x142aac35f: sub r12, rbx
    r12 = t275;

    // 0x142aac36c: add r11, r12
    r11 = t276;

    // 0x142aac36f: imul r11, r13
    r11 = t277;

    // 0x142aac373: lea rax, [rbx + r11]
    rax = t278;

    // 0x142aac37e: add r8, rax
    r8 = t279;

    // 0x142aac38b: mov r14, qword ptr [rbp - 0x88]
    r14 = v9279;

    // 0x142aac392: mov r12, r14
    r12 = v12682;

    // 0x142aac395: xor r12, rax
    r12 = t280;

    // 0x142aac398: imul r12, rax
    r12 = t281;

    // 0x142aac39c: mov rcx, r12
    rcx = v12693;

    // 0x142aac39f: shr rcx, 0x3c
    rcx = t282;

    // 0x142aac3a3: mov rdx, r12
    rdx = v12693;

    // 0x142aac3a6: shr rdx, 0x20
    rdx = t283;

    // 0x142aac3aa: shr rdx, cl
    rdx = t284;

    // 0x142aac3b7: sub r13, r8
    r13 = t285;

    // 0x142aac3ba: xor rdx, r12
    rdx = t286;

    // 0x142aac3bd: imul rdx, rax
    rdx = t287;

    // 0x142aac3cb: mov r8, r14
    r8 = v12682;

    // 0x142aac3ce: xor r8, rax
    r8 = t288;

    // 0x142aac3d1: imul r8, rax
    r8 = t289;

    // 0x142aac3d5: mov rcx, r8
    rcx = v12754;

    // 0x142aac3d8: shr rcx, 0x3c
    rcx = t290;

    // 0x142aac3dc: mov r12, r8
    r12 = v12754;

    // 0x142aac3df: shr r12, 0x20
    r12 = t291;

    // 0x142aac3e3: shr r12, cl
    r12 = t292;

    // 0x142aac3e6: xor r12, r8
    r12 = t293;

    // 0x142aac3e9: imul r12, rax
    r12 = t294;

    // 0x142aac3ed: xor r12, rdx
    r12 = t295;

    // 0x142aac3fa: mov rax, r14
    rax = v12682;

    // 0x142aac3fd: xor rax, rsi
    rax = t296;

    // 0x142aac400: imul rax, rsi
    rax = t297;

    // 0x142aac404: mov rcx, rax
    rcx = v12812;

    // 0x142aac407: shr rcx, 0x3c
    rcx = t298;

    // 0x142aac40b: mov r8, rax
    r8 = v12812;

    // 0x142aac40e: shr r8, 0x20
    r8 = t299;

    // 0x142aac412: shr r8, cl
    r8 = t300;

    // 0x142aac41f: xor rcx, r12
    rcx = t301;

    // 0x142aac422: xor r8, rax
    r8 = t302;

    // 0x142aac425: imul r8, rsi
    r8 = t303;

    // 0x142aac429: xor r8, rdx
    r8 = t304;

    // 0x142aac436: xor rax, r8
    rax = t305;

    // 0x142aac43c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9083;

    // 0x142aac44b: or rax, rcx
    rax = t306;

    // 0x142aac44e: sete sil
    rsi = t307;

    // 0x142aac45c: mov rax, r14
    rax = v12682;

    // 0x142aac45f: xor rax, r9
    rax = t308;

    // 0x142aac462: imul rax, r9
    rax = t309;

    // 0x142aac466: mov rcx, rax
    rcx = v12914;

    // 0x142aac469: shr rcx, 0x3c
    rcx = t310;

    // 0x142aac46d: mov r8, rax
    r8 = v12914;

    // 0x142aac470: shr r8, 0x20
    r8 = t311;

    // 0x142aac474: shr r8, cl
    r8 = t312;

    // 0x142aac47a: xor r8, rax
    r8 = t313;

    // 0x142aac47d: imul r8, r9
    r8 = t314;

    // 0x142aac481: xor r8, rdx
    r8 = t315;

    // 0x142aac494: sete r9b
    r9 = t316;

    // 0x142aac4a2: xor r14, rdi
    r14 = t317;

    // 0x142aac4a5: imul r14, rdi
    r14 = t318;

    // 0x142aac4a9: mov rcx, r14
    rcx = v12996;

    // 0x142aac4ac: shr rcx, 0x3c
    rcx = t319;

    // 0x142aac4b0: mov r8, r14
    r8 = v12996;

    // 0x142aac4b3: shr r8, 0x20
    r8 = t320;

    // 0x142aac4b7: shr r8, cl
    r8 = t321;

    // 0x142aac4c1: xor r8, r14
    r8 = t322;

    // 0x142aac4c4: imul r8, rdi
    r8 = t323;

    // 0x142aac4c8: xor r8, rdx
    r8 = t324;

    // 0x142aac4cb: sub r8, r10
    r8 = t325;

    // 0x142aac4ce: sub r8, qword ptr [rbp - 0xa0]
    r8 = t326;

    // 0x142aac4d5: sub r8, r15
    r8 = t327;

    // 0x142aac4d8: sub r8, rbx
    r8 = t328;

    // 0x142aac4db: sub r8, r11
    r8 = t329;

    // 0x142aac4de: sub r8, r13
    r8 = v13084;

    // 0x142aac4eb: add rax, r8
    rax = t330;

    // 0x142aac4f5: add r10, qword ptr [rbp - 0xb0]
    r10 = t331;

    // 0x142aac4fc: add r10, qword ptr [rbp - 0xa8]
    r10 = t332;

    // 0x142aac503: add r10, r13
    r10 = v13126;

    // 0x142aac510: add rcx, r10
    rcx = t333;

    // 0x142aac517: add rcx, rax
    rcx = v13144;

    // 0x142aac51a: mov r13, rcx
    r13 = v13156;

    // 0x142aac521: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10447;

    // 0x142aac52f: mov r10, qword ptr [rbp - 0x50]
    r10 = v8982;

    // 0x142aac538: mov r8, qword ptr [rbp - 0xf8]
    r8 = v9212;

    // 0x142aac53f: mov r15, qword ptr [rbp - 0x58]
    r15 = v9577;

    // 0x142aac543: sub r8, r15
    r8 = t334;

    // 0x142aac546: mov rax, qword ptr [rbp - 0x28]
    rax = v11984;

    // 0x142aac54a: mov r11, qword ptr [rbp - 0x38]
    r11 = v12501;

    // 0x142aac54e: or rax, r11
    rax = v13204;

    // 0x142aac551: or rax, qword ptr [rbp - 0x18]
    rax = t335;

    // 0x142aac555: or rax, qword ptr [rbp - 0x10]
    rax = t336;

    // 0x142aac567: setne bl
    rbx = t337;

    // 0x142aac56a: or r9, r12
    r9 = v12888;

    // 0x142aac56d: or bl, sil
    rbx = t337;

    // 0x142aac570: or bl, byte ptr [rbp - 2]
    rbx = t337;

    // 0x142aac573: and bl, dl
    rbx = t338;

    // 0x142aac578: mov r14, rax
    r14 = v13222;

    // 0x142aac57b: or r14, rdi
    r14 = v13277;

    // 0x142aac57e: imul r8, r14
    r8 = t339;

    // 0x142aac582: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10627;

    // 0x142aac589: sub rsi, r8
    rsi = t340;

    // 0x142aac58c: add r8, r15
    r8 = t341;

    // 0x142aac593: add rsi, r8
    rsi = v13308;

    // 0x142aac596: mov r12, qword ptr [rbp - 0xd8]
    r12 = v8862;

    // 0x142aac5b3: mov r15, r10
    r15 = v13186;

    // 0x142aac5ba: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9225;

    // 0x142aac5be: sub rsi, r8
    rsi = t342;

    // 0x142aac5cb: add r10, rsi
    r10 = t343;

    // 0x142aac5ce: mov rsi, rax
    rsi = v13222;

    // 0x142aac5d1: or rsi, r9
    rsi = v13391;

    // 0x142aac5d4: or rdi, rsi
    rdi = v13393;

    // 0x142aac5d7: imul rdi, r10
    rdi = t344;

    // 0x142aac5e8: add r10, rdi
    r10 = t345;

    // 0x142aac5f0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12535;

    // 0x142aac5f4: or rdx, r11
    rdx = t346;

    // 0x142aac5fb: mov r11, qword ptr [rbp - 0x80]
    r11 = v8967;

    // 0x142aac5ff: mov r10, qword ptr [rbp - 0x108]
    r10 = v9292;

    // 0x142aac606: sub r10, r11
    r10 = t347;

    // 0x142aac609: imul r10, rdx
    r10 = t348;

    // 0x142aac60d: mov r8, qword ptr [rbp - 0x88]
    r8 = v9279;

    // 0x142aac614: sub r8, r11
    r8 = t349;

    // 0x142aac617: mov rdi, r8
    rdi = v13478;

    // 0x142aac61a: mov rbx, r8
    rbx = v13478;

    // 0x142aac61d: sub rdi, r10
    rdi = t350;

    // 0x142aac620: add r10, r11
    r10 = t351;

    // 0x142aac627: add rdi, r10
    rdi = v13498;

    // 0x142aac63f: mov r13, qword ptr [rbp - 0x110]
    r13 = v9251;

    // 0x142aac646: sub rdi, r13
    rdi = t352;

    // 0x142aac653: add r8, rdi
    r8 = t353;

    // 0x142aac656: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11237;

    // 0x142aac65a: imul r8, rdx
    r8 = v13550;

    // 0x142aac66b: sub rdi, r13
    rdi = t354;

    // 0x142aac66e: sub rdi, r8
    rdi = t355;

    // 0x142aac67b: add r10, rdi
    r10 = t356;

    // 0x142aac67e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11582;

    // 0x142aac686: add r10, r8
    r10 = v13560;

    // 0x142aac689: add r13, r10
    r13 = t357;

    // 0x142aac68c: neg r10
    r10 = t358;

    // 0x142aac68f: imul r10, rsi
    r10 = t359;

    // 0x142aac693: add r10, r13
    r10 = t360;

    // 0x142aac69e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9264;

    // 0x142aac6b6: imul rsi, r14
    rsi = t361;

    // 0x142aac6ba: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10089;

    // 0x142aac6c1: sub rdi, rsi
    rdi = t362;

    // 0x142aac6c4: add rsi, qword ptr [rbp - 0xf0]
    rsi = t363;

    // 0x142aac6cf: add rsi, rdi
    rsi = v13686;

    // 0x142aac6da: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9277;

    // 0x142aac6e1: mov rdi, qword ptr [rbp - 0x118]
    rdi = v9409;

    // 0x142aac6eb: or rax, rdx
    rax = t364;

    // 0x142aac6ee: or rax, rcx
    rax = v13729;

    // 0x142aac6f1: mov r13, rcx
    r13 = v13599;

    // 0x142aac6f4: imul rax, rsi
    rax = t365;

    // 0x142aac6f8: mov r8, qword ptr [rbp - 0x78]
    r8 = v10627;

    // 0x142aac6ff: sub r8, rax
    r8 = t366;

    // 0x142aac706: add r8, rax
    r8 = v13745;

    // 0x142aac709: add r8, rdi
    r8 = t367;

    // 0x142aac714: imul rbx, r14
    rbx = t368;

    // 0x142aac725: sub rax, r11
    rax = t369;

    // 0x142aac728: sub rax, rbx
    rax = t370;

    // 0x142aac735: add rsi, rax
    rsi = t371;

    // 0x142aac73c: add rsi, rbx
    rsi = v13798;

    // 0x142aac73f: add rsi, r11
    rsi = t372;

    // 0x142aac757: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9577;

    // 0x142aac778: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9187;

    // 0x142aac77f: mov r11, qword ptr [rbp - 0x60]
    r11 = v9238;

    // 0x142aac7a3: add rdi, qword ptr [rbp - 0x40]
    rdi = t373;

    // 0x142aac7a7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11984;

    // 0x142aac7ab: imul r8, rcx
    r8 = v13938;

    // 0x142aac7af: sub rdi, r8
    rdi = t374;

    // 0x142aac7bc: add r10, rdi
    r10 = t375;

    // 0x142aac7bf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v12070;

    // 0x142aac7c3: imul r10, rdi
    r10 = t376;

    // 0x142aac7c7: or rdi, rcx
    rdi = t377;

    // 0x142aac7ca: imul rax, rdi
    rax = t378;

    // 0x142aac7ce: add rax, rbx
    rax = t379;

    // 0x142aac7e9: add rax, r10
    rax = t380;

    // 0x142aac7f4: add rsi, qword ptr [rbp - 0xb8]
    rsi = v13920;

    // 0x142aac803: or r13, qword ptr [rbp - 0x30]
    r13 = v11237;

    // 0x142aac811: imul rax, r13
    rax = v14077;

    // 0x142aac81f: imul r13, rdx
    r13 = v14083;

    // 0x142aac830: imul rdx, rdi
    rdx = t381;

    // 0x142aac834: sub r13, rdx
    r13 = t382;

    // 0x142aac841: add rsi, r13
    rsi = t383;

    // 0x142aac844: imul rsi, qword ptr [rbp - 0x10]
    rsi = t384;

    // 0x142aac849: sub r13, rsi
    r13 = t385;

    // 0x142aac856: add rdi, r13
    rdi = t386;

    // 0x142aac860: add rax, rdx
    rax = t387;

    // 0x142aac863: add rax, rsi
    rax = t388;

    // 0x142aac866: add rax, rdi
    rax = v14163;

    // 0x142aac873: add rdx, rax
    rdx = t389;

    // 0x142aac876: add rdx, qword ptr [rbp - 0x20]
    rdx = t390;

    // 0x142aac881: pop rbp
    rbp = v8041;

    // 0x14043a254: mov rsp, r12
    rsp = v13328;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13320;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13421;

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
    rsi = v13510;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13633;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13698;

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
    rdi = v13779;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13849;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043a264: ret
    rsp = 0x7fff001ff090;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t391;
    *(uint8_t*)0x7fff001fee4e = t392;
    *(uint8_t*)0x7fff001fee4d = t393;
    *(uint8_t*)0x7fff001fee4c = t394;
    *(uint8_t*)0x7fff001fee4b = t395;
    *(uint8_t*)0x7fff001fee4a = t396;
    *(uint8_t*)0x7fff001fee49 = t397;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t398;
    *(uint8_t*)0x7fff001fee76 = t399;
    *(uint8_t*)0x7fff001fee75 = t400;
    *(uint8_t*)0x7fff001fee74 = t401;
    *(uint8_t*)0x7fff001fee73 = t402;
    *(uint8_t*)0x7fff001fee72 = t403;
    *(uint8_t*)0x7fff001fee71 = t404;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t405;
    *(uint8_t*)0x7fff001fee96 = t406;
    *(uint8_t*)0x7fff001fee95 = t407;
    *(uint8_t*)0x7fff001fee94 = t408;
    *(uint8_t*)0x7fff001fee93 = t409;
    *(uint8_t*)0x7fff001fee92 = t410;
    *(uint8_t*)0x7fff001fee91 = t411;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t412;
    *(uint8_t*)0x7fff001feece = t413;
    *(uint8_t*)0x7fff001feecd = t414;
    *(uint8_t*)0x7fff001feecc = t415;
    *(uint8_t*)0x7fff001feecb = t416;
    *(uint8_t*)0x7fff001feeca = t417;
    *(uint8_t*)0x7fff001feec9 = t418;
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
    *(uint8_t*)0x7fff001fee27 = t419;
    *(uint8_t*)0x7fff001fee26 = t420;
    *(uint8_t*)0x7fff001fee25 = t421;
    *(uint8_t*)0x7fff001fee24 = t422;
    *(uint8_t*)0x7fff001fee23 = t423;
    *(uint8_t*)0x7fff001fee22 = t424;
    *(uint8_t*)0x7fff001fee21 = t425;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t426;
    *(uint8_t*)0x7fff001fef2e = t427;
    *(uint8_t*)0x7fff001fef2d = t428;
    *(uint8_t*)0x7fff001fef2c = t429;
    *(uint8_t*)0x7fff001fef2b = t430;
    *(uint8_t*)0x7fff001fef2a = t431;
    *(uint8_t*)0x7fff001fef29 = t432;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t433;
    *(uint8_t*)0x7fff001fef3e = t434;
    *(uint8_t*)0x7fff001fef3d = t435;
    *(uint8_t*)0x7fff001fef3c = t436;
    *(uint8_t*)0x7fff001fef3b = t437;
    *(uint8_t*)0x7fff001fef3a = t438;
    *(uint8_t*)0x7fff001fef39 = t439;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t440;
    *(uint8_t*)0x7fff001fef46 = t441;
    *(uint8_t*)0x7fff001fef45 = t442;
    *(uint8_t*)0x7fff001fef44 = t443;
    *(uint8_t*)0x7fff001fef43 = t444;
    *(uint8_t*)0x7fff001fef42 = t445;
    *(uint8_t*)0x7fff001fef41 = t446;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t447;
    *(uint8_t*)0x7fff001fef66 = t448;
    *(uint8_t*)0x7fff001fef65 = t449;
    *(uint8_t*)0x7fff001fef64 = t450;
    *(uint8_t*)0x7fff001fef63 = t451;
    *(uint8_t*)0x7fff001fef62 = t452;
    *(uint8_t*)0x7fff001fef61 = t453;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t454;
    *(uint8_t*)0x7fff001fef96 = t455;
    *(uint8_t*)0x7fff001fef95 = t456;
    *(uint8_t*)0x7fff001fef94 = t457;
    *(uint8_t*)0x7fff001fef93 = t458;
    *(uint8_t*)0x7fff001fef92 = t459;
    *(uint8_t*)0x7fff001fef91 = t460;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t461;
    *(uint8_t*)0x7fff001fef9e = t462;
    *(uint8_t*)0x7fff001fef9d = t463;
    *(uint8_t*)0x7fff001fef9c = t464;
    *(uint8_t*)0x7fff001fef9b = t465;
    *(uint8_t*)0x7fff001fef9a = t466;
    *(uint8_t*)0x7fff001fef99 = t467;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t468;
    *(uint8_t*)0x7fff001fefb6 = t469;
    *(uint8_t*)0x7fff001fefb5 = t470;
    *(uint8_t*)0x7fff001fefb4 = t471;
    *(uint8_t*)0x7fff001fefb3 = t472;
    *(uint8_t*)0x7fff001fefb2 = t473;
    *(uint8_t*)0x7fff001fefb1 = t474;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14041f944: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14174ac03: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14174ac11: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14174ac26: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142aab6fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t447;
    *(uint8_t*)0x7fff001fee36 = t448;
    *(uint8_t*)0x7fff001fee35 = t449;
    *(uint8_t*)0x7fff001fee34 = t450;
    *(uint8_t*)0x7fff001fee33 = t451;
    *(uint8_t*)0x7fff001fee32 = t452;
    *(uint8_t*)0x7fff001fee31 = t453;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142aab70d: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t475;
    *(uint8_t*)0x7fff001fedb6 = t476;
    *(uint8_t*)0x7fff001fedb5 = t477;
    *(uint8_t*)0x7fff001fedb4 = t478;
    *(uint8_t*)0x7fff001fedb3 = t479;
    *(uint8_t*)0x7fff001fedb2 = t480;
    *(uint8_t*)0x7fff001fedb1 = t481;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x142aab738: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xff147ffa7e267537;

    // 0x142aab74b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xff147ffa7e267538;

    // 0x142aab785: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8e83b74c46db43dc;

    // 0x142aab7ed: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3025;

    // 0x142aab800: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t482;
    *(uint8_t*)0x7fff001fed3e = t483;
    *(uint8_t*)0x7fff001fed3d = t484;
    *(uint8_t*)0x7fff001fed3c = t485;
    *(uint8_t*)0x7fff001fed3b = t486;
    *(uint8_t*)0x7fff001fed3a = t487;
    *(uint8_t*)0x7fff001fed39 = t488;
    *(uint64_t*)0x7fff001fed38 = v3050;

    // 0x142aab80c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t489;
    *(uint8_t*)0x7fff001fedce = t490;
    *(uint8_t*)0x7fff001fedcd = t491;
    *(uint8_t*)0x7fff001fedcc = t492;
    *(uint8_t*)0x7fff001fedcb = t493;
    *(uint8_t*)0x7fff001fedca = t494;
    *(uint8_t*)0x7fff001fedc9 = t495;
    *(uint64_t*)0x7fff001fedc8 = v3063;

    // 0x142aab818: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3076;

    // 0x142aab824: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t496;
    *(uint8_t*)0x7fff001fed26 = t497;
    *(uint8_t*)0x7fff001fed25 = t498;
    *(uint8_t*)0x7fff001fed24 = t499;
    *(uint8_t*)0x7fff001fed23 = t500;
    *(uint8_t*)0x7fff001fed22 = t501;
    *(uint8_t*)0x7fff001fed21 = t502;
    *(uint64_t*)0x7fff001fed20 = v3089;

    // 0x142aab833: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3102;

    // 0x142aab847: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t503;
    *(uint8_t*)0x7fff001fedae = t504;
    *(uint8_t*)0x7fff001fedad = t505;
    *(uint8_t*)0x7fff001fedac = t506;
    *(uint8_t*)0x7fff001fedab = t507;
    *(uint8_t*)0x7fff001fedaa = t508;
    *(uint8_t*)0x7fff001feda9 = t509;
    *(uint64_t*)0x7fff001feda8 = v3117;

    // 0x142aab856: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x78;
    *(uint8_t*)0x7fff001fed2e = 0xb0;
    *(uint8_t*)0x7fff001fed2d = 0x4d;
    *(uint8_t*)0x7fff001fed2c = 0x26;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x56;
    *(uint8_t*)0x7fff001fed29 = 0xc4;
    *(uint64_t*)0x7fff001fed28 = v3130;

    // 0x142aab867: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001ff070 = v3042;

    // 0x142aab88f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2862;

    // 0x142aab8ac: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xdad1b87bc87df1b6;

    // 0x142aab8c1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3247;

    // 0x142aab91b: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3243;

    // 0x142aab933: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t510;
    *(uint8_t*)0x7fff001fed36 = t511;
    *(uint8_t*)0x7fff001fed35 = t512;
    *(uint8_t*)0x7fff001fed34 = t513;
    *(uint8_t*)0x7fff001fed33 = t514;
    *(uint8_t*)0x7fff001fed32 = t515;
    *(uint8_t*)0x7fff001fed31 = t516;
    *(uint64_t*)0x7fff001fed30 = v3115;

    // 0x142aab94d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3415;

    // 0x142aab9e0: mov qword ptr [rdi + rcx], r8
    *(uint64_t*)0x7fff001fed98 = v3567;

    // 0x142aaba76: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x5;
    *(uint8_t*)0x7fff001fed56 = 0x37;
    *(uint8_t*)0x7fff001fed55 = 0xcd;
    *(uint8_t*)0x7fff001fed54 = 0x95;
    *(uint8_t*)0x7fff001fed53 = 0xef;
    *(uint8_t*)0x7fff001fed52 = 0xa6;
    *(uint8_t*)0x7fff001fed51 = 0x8f;
    *(uint64_t*)0x7fff001fed50 = v3688;

    // 0x142aaba83: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xd3;
    *(uint8_t*)0x7fff001fed46 = 0x91;
    *(uint8_t*)0x7fff001fed45 = 0xad;
    *(uint8_t*)0x7fff001fed44 = 0xa2;
    *(uint8_t*)0x7fff001fed43 = 0x29;
    *(uint8_t*)0x7fff001fed42 = 0xcf;
    *(uint8_t*)0x7fff001fed41 = 0xf2;
    *(uint64_t*)0x7fff001fed40 = v3728;

    // 0x142aaba94: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fed98 = v3749;

    // 0x142aabae5: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2921;

    // 0x142aabaf3: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x142aabb07: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xc0;
    *(uint8_t*)0x7fff001fed4e = 0x3e;
    *(uint8_t*)0x7fff001fed4d = 0x1e;
    *(uint8_t*)0x7fff001fed4c = 0xa9;
    *(uint8_t*)0x7fff001fed4b = 0x1f;
    *(uint8_t*)0x7fff001fed4a = 0x28;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v3927;

    // 0x142aabb1f: mov qword ptr [rcx + rdi], rax
    *(uint64_t*)0x7fff001fed98 = v3950;

    // 0x142aabb90: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x142aabbde: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4185;

    // 0x142aabbf8: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3411;

    // 0x142aabc2d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4285;

    // 0x142aabc3a: mov dword ptr [rbp - 0x48], r11d
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x142aabc7c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4386;

    // 0x142aabca2: mov dword ptr [rbx + r8], ecx
    *(uint32_t*)0x7fff001fed98 = 0xe9f0dbaa;

    // 0x142aabcca: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4465;

    // 0x142aabd2a: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x142aabd95: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4697;

    // 0x142aabeb6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x291685c1afc47ecb;

    // 0x142aabed5: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5075;

    // 0x142aabfd4: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5069;

    // 0x142aabffc: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5420;

    // 0x142aac152: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5822;

    // 0x142aac1a0: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5907;

    // 0x142aac1ae: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t517;
    *(uint8_t*)0x7fff001fedf6 = t518;
    *(uint8_t*)0x7fff001fedf5 = t519;
    *(uint8_t*)0x7fff001fedf4 = t520;
    *(uint8_t*)0x7fff001fedf3 = t521;
    *(uint8_t*)0x7fff001fedf2 = t522;
    *(uint8_t*)0x7fff001fedf1 = t523;
    *(uint64_t*)0x7fff001fedf0 = v5936;

    // 0x142aac1d8: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x97bd09b681b4bbb0;

    // 0x142aac21b: mov qword ptr [rcx + r8], r9
    *(uint64_t*)0x7fff001fed98 = v6053;

    // 0x142aac2e6: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5839;

    // 0x142aac2f1: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6307;

    // 0x142aac30c: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6338;

    // 0x142aac323: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6371;

    // 0x142aac377: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6495;

    // 0x142aac491: cmp r8, rax
    *(bytes<0>*)<sym> = t524;

    // 0x142aac51d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6992;

    // 0x142aac59d: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v7000;

    // 0x142aac5a1: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v7156;

    // 0x142aac5eb: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t532;
    *(uint8_t*)0x7fff001fee76 = t533;
    *(uint8_t*)0x7fff001fee75 = t534;
    *(uint8_t*)0x7fff001fee74 = t535;
    *(uint8_t*)0x7fff001fee73 = t536;
    *(uint8_t*)0x7fff001fee72 = t537;
    *(uint8_t*)0x7fff001fee71 = t538;
    *(uint64_t*)0x7fff001fee70 = v7257;

    // 0x142aac5f7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7278;

    // 0x142aac62a: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t539;
    *(uint8_t*)0x7fff001feece = t540;
    *(uint8_t*)0x7fff001feecd = t541;
    *(uint8_t*)0x7fff001feecc = t542;
    *(uint8_t*)0x7fff001feecb = t543;
    *(uint8_t*)0x7fff001feeca = t544;
    *(uint8_t*)0x7fff001feec9 = t545;
    *(uint64_t*)0x7fff001feec8 = v7346;

    // 0x142aac696: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t546;
    *(uint8_t*)0x7fff001fef2e = t547;
    *(uint8_t*)0x7fff001fef2d = t548;
    *(uint8_t*)0x7fff001fef2c = t549;
    *(uint8_t*)0x7fff001fef2b = t550;
    *(uint8_t*)0x7fff001fef2a = t551;
    *(uint8_t*)0x7fff001fef29 = t552;
    *(uint64_t*)0x7fff001fef28 = v7469;

    // 0x142aac6d2: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v7534;

    // 0x142aac70c: mov qword ptr [r12 + 0x158], r8
    *(uint64_t*)0x7fff001fef98 = v7615;

    // 0x142aac742: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t553;
    *(uint8_t*)0x7fff001fefb6 = t554;
    *(uint8_t*)0x7fff001fefb5 = t555;
    *(uint8_t*)0x7fff001fefb4 = t556;
    *(uint8_t*)0x7fff001fefb3 = t557;
    *(uint8_t*)0x7fff001fefb2 = t558;
    *(uint8_t*)0x7fff001fefb1 = t559;
    *(uint64_t*)0x7fff001fefb0 = v7685;

    // 0x142aac7d1: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7831;

    // 0x142aac7ec: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7868;

    // 0x142aac7fb: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7887;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v8045;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t560;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2644;
    *(uint8_t*)0x7fff001ff046 = v2645;
    *(uint8_t*)0x7fff001ff045 = v2646;
    *(uint8_t*)0x7fff001ff044 = v2647;
    *(uint8_t*)0x7fff001ff043 = v2648;
    *(uint8_t*)0x7fff001ff042 = v2649;
    *(uint8_t*)0x7fff001ff041 = v2650;
    *(uint8_t*)0x7fff001ff040 = v2651;
    *(uint8_t*)0x7fff001ff03f = v7694;
    *(uint8_t*)0x7fff001ff03e = v7695;
    *(uint8_t*)0x7fff001ff03d = v7696;
    *(uint8_t*)0x7fff001ff03c = v7697;
    *(uint8_t*)0x7fff001ff03b = v7698;
    *(uint8_t*)0x7fff001ff03a = v7699;
    *(uint8_t*)0x7fff001ff039 = v7700;
    *(uint128_t*)0x7fff001ff038 = v8131;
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
    *(bytes<0>*)<sym> = t561;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v7624;
    *(uint8_t*)0x7fff001ff026 = v7625;
    *(uint8_t*)0x7fff001ff025 = v7626;
    *(uint8_t*)0x7fff001ff024 = v7627;
    *(uint8_t*)0x7fff001ff023 = v7628;
    *(uint8_t*)0x7fff001ff022 = v7629;
    *(uint8_t*)0x7fff001ff021 = v7630;
    *(uint8_t*)0x7fff001ff01f = v2584;
    *(uint8_t*)0x7fff001ff01e = v2585;
    *(uint8_t*)0x7fff001ff01d = v2586;
    *(uint8_t*)0x7fff001ff01c = v2587;
    *(uint8_t*)0x7fff001ff01b = v2588;
    *(uint8_t*)0x7fff001ff01a = v2589;
    *(uint8_t*)0x7fff001ff019 = v2590;
    *(uint128_t*)0x7fff001ff018 = v8192;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t562;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2535;
    *(uint8_t*)0x7fff001feff6 = v2536;
    *(uint8_t*)0x7fff001feff5 = v2537;
    *(uint8_t*)0x7fff001feff4 = v2538;
    *(uint8_t*)0x7fff001feff3 = v2539;
    *(uint8_t*)0x7fff001feff2 = v2540;
    *(uint8_t*)0x7fff001feff1 = v2541;
    *(uint8_t*)0x7fff001feff0 = v2542;
    *(uint8_t*)0x7fff001fefef = v2524;
    *(uint8_t*)0x7fff001fefee = v2525;
    *(uint8_t*)0x7fff001fefed = v2526;
    *(uint8_t*)0x7fff001fefec = v2527;
    *(uint8_t*)0x7fff001fefeb = v2528;
    *(uint8_t*)0x7fff001fefea = v2529;
    *(uint8_t*)0x7fff001fefe9 = v2530;
    *(uint128_t*)0x7fff001fefe8 = v8283;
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
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t563;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2494;
    *(uint8_t*)0x7fff001fefd6 = v2495;
    *(uint8_t*)0x7fff001fefd5 = v2496;
    *(uint8_t*)0x7fff001fefd4 = v2497;
    *(uint8_t*)0x7fff001fefd3 = v2498;
    *(uint8_t*)0x7fff001fefd2 = v2499;
    *(uint8_t*)0x7fff001fefd1 = v2500;
    *(uint8_t*)0x7fff001fefd0 = v2501;
    *(uint8_t*)0x7fff001fefcf = v2483;
    *(uint8_t*)0x7fff001fefce = v2484;
    *(uint8_t*)0x7fff001fefcd = v2485;
    *(uint8_t*)0x7fff001fefcc = v2486;
    *(uint8_t*)0x7fff001fefcb = v2487;
    *(uint8_t*)0x7fff001fefca = v2488;
    *(uint8_t*)0x7fff001fefc9 = v2489;
    *(uint128_t*)0x7fff001fefc8 = v8344;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t564;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2472;
    *(uint8_t*)0x7fff001fefc6 = v2473;
    *(uint8_t*)0x7fff001fefc5 = v2474;
    *(uint8_t*)0x7fff001fefc4 = v2475;
    *(uint8_t*)0x7fff001fefc3 = v2476;
    *(uint8_t*)0x7fff001fefc2 = v2477;
    *(uint8_t*)0x7fff001fefc1 = v2478;
    *(uint8_t*)0x7fff001fefc0 = v2479;
    *(uint8_t*)0x7fff001fefbf = v7543;
    *(uint8_t*)0x7fff001fefbe = v7544;
    *(uint8_t*)0x7fff001fefbd = v7545;
    *(uint8_t*)0x7fff001fefbc = v7546;
    *(uint8_t*)0x7fff001fefbb = v7547;
    *(uint8_t*)0x7fff001fefba = v7548;
    *(uint8_t*)0x7fff001fefb9 = v7549;
    *(uint128_t*)0x7fff001fefb8 = v8375;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t565;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v7478;
    *(uint8_t*)0x7fff001fefb6 = v7479;
    *(uint8_t*)0x7fff001fefb5 = v7480;
    *(uint8_t*)0x7fff001fefb4 = v7481;
    *(uint8_t*)0x7fff001fefb3 = v7482;
    *(uint8_t*)0x7fff001fefb2 = v7483;
    *(uint8_t*)0x7fff001fefb1 = v7484;
    *(uint8_t*)0x7fff001fefaf = v2431;
    *(uint8_t*)0x7fff001fefae = v2432;
    *(uint8_t*)0x7fff001fefad = v2433;
    *(uint8_t*)0x7fff001fefac = v2434;
    *(uint8_t*)0x7fff001fefab = v2435;
    *(uint8_t*)0x7fff001fefaa = v2436;
    *(uint8_t*)0x7fff001fefa9 = v2437;
    *(uint128_t*)0x7fff001fefa8 = v8406;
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
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x3d;
    *(uint128_t*)0x7fff001fef88 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef75 = 0x7f;
    *(uint8_t*)0x7fff001fef74 = 0xff;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x1f;
    *(uint8_t*)0x7fff001fef71 = 0xf0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef58 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t566;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v7355;
    *(uint8_t*)0x7fff001fef56 = v7356;
    *(uint8_t*)0x7fff001fef55 = v7357;
    *(uint8_t*)0x7fff001fef54 = v7358;
    *(uint8_t*)0x7fff001fef53 = v7359;
    *(uint8_t*)0x7fff001fef52 = v7360;
    *(uint8_t*)0x7fff001fef51 = v7361;
    *(uint8_t*)0x7fff001fef4f = v2214;
    *(uint8_t*)0x7fff001fef4e = v2215;
    *(uint8_t*)0x7fff001fef4d = v2216;
    *(uint8_t*)0x7fff001fef4c = v2217;
    *(uint8_t*)0x7fff001fef4b = v2218;
    *(uint8_t*)0x7fff001fef4a = v2219;
    *(uint8_t*)0x7fff001fef49 = v2220;
    *(uint128_t*)0x7fff001fef48 = v8587;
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
    *(bytes<0>*)<sym> = t567;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2184;
    *(uint8_t*)0x7fff001fef26 = v2185;
    *(uint8_t*)0x7fff001fef25 = v2186;
    *(uint8_t*)0x7fff001fef24 = v2187;
    *(uint8_t*)0x7fff001fef23 = v2188;
    *(uint8_t*)0x7fff001fef22 = v2189;
    *(uint8_t*)0x7fff001fef21 = v2190;
    *(uint8_t*)0x7fff001fef20 = v2191;
    *(uint8_t*)0x7fff001fef1f = v2165;
    *(uint8_t*)0x7fff001fef1e = v2166;
    *(uint8_t*)0x7fff001fef1d = v2167;
    *(uint8_t*)0x7fff001fef1c = v2168;
    *(uint8_t*)0x7fff001fef1b = v2169;
    *(uint8_t*)0x7fff001fef1a = v2170;
    *(uint8_t*)0x7fff001fef19 = v2171;
    *(uint128_t*)0x7fff001fef18 = v8678;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x60;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x4;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t568;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2143;
    *(uint8_t*)0x7fff001fef06 = v2144;
    *(uint8_t*)0x7fff001fef05 = v2145;
    *(uint8_t*)0x7fff001fef04 = v2146;
    *(uint8_t*)0x7fff001fef03 = v2147;
    *(uint8_t*)0x7fff001fef02 = v2148;
    *(uint8_t*)0x7fff001fef01 = v2149;
    *(uint8_t*)0x7fff001feeff = v7266;
    *(uint8_t*)0x7fff001feefe = v7267;
    *(uint8_t*)0x7fff001feefd = v7268;
    *(uint8_t*)0x7fff001feefc = v7269;
    *(uint8_t*)0x7fff001feefb = v7270;
    *(uint8_t*)0x7fff001feefa = v7271;
    *(uint8_t*)0x7fff001feef9 = v7272;
    *(uint128_t*)0x7fff001feef8 = v8739;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t569;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v7178;
    *(uint8_t*)0x7fff001feed6 = v7179;
    *(uint8_t*)0x7fff001feed5 = v7180;
    *(uint8_t*)0x7fff001feed4 = v7181;
    *(uint8_t*)0x7fff001feed3 = v7182;
    *(uint8_t*)0x7fff001feed2 = v7183;
    *(uint8_t*)0x7fff001feed1 = v7184;
    *(uint8_t*)0x7fff001feecf = v7167;
    *(uint8_t*)0x7fff001feece = v7168;
    *(uint8_t*)0x7fff001feecd = v7169;
    *(uint8_t*)0x7fff001feecc = v7170;
    *(uint8_t*)0x7fff001feecb = v7171;
    *(uint8_t*)0x7fff001feeca = v7172;
    *(uint8_t*)0x7fff001feec9 = v7173;
    *(uint128_t*)0x7fff001feec8 = v8830;

    // 0x141b14e8b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feec8 = v8885;

    // 0x141b14e9c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff068 = v8906;

    // 0x142aab6fa: push rbp
    *(uint8_t*)0x7fff001feeb7 = t570;
    *(uint8_t*)0x7fff001feeb6 = t571;
    *(uint8_t*)0x7fff001feeb5 = t572;
    *(uint8_t*)0x7fff001feeb4 = t573;
    *(uint8_t*)0x7fff001feeb3 = t574;
    *(uint8_t*)0x7fff001feeb2 = t575;
    *(uint8_t*)0x7fff001feeb1 = t576;
    *(uint64_t*)0x7fff001feeb0 = v8041;

    // 0x142aab70d: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fee37 = t577;
    *(uint8_t*)0x7fff001fee36 = t578;
    *(uint8_t*)0x7fff001fee35 = t579;
    *(uint8_t*)0x7fff001fee34 = t580;
    *(uint8_t*)0x7fff001fee33 = t581;
    *(uint8_t*)0x7fff001fee32 = t582;
    *(uint8_t*)0x7fff001fee31 = t583;
    *(uint64_t*)0x7fff001fee30 = v8967;

    // 0x142aab738: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x69748b99c0f5618f;

    // 0x142aab73b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001feeaf = 0x0;

    // 0x142aab74b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x69748b99c0f56190;

    // 0x142aab785: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf8e3c2eb89aa3034;

    // 0x142aab7ed: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee27 = 0xb4;
    *(uint8_t*)0x7fff001fee26 = 0x44;
    *(uint8_t*)0x7fff001fee25 = 0x39;
    *(uint8_t*)0x7fff001fee24 = 0xf3;
    *(uint8_t*)0x7fff001fee23 = 0x98;
    *(uint8_t*)0x7fff001fee22 = 0xa;
    *(uint8_t*)0x7fff001fee21 = 0xec;
    *(uint64_t*)0x7fff001fee20 = v9187;

    // 0x142aab800: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fedbf = t584;
    *(uint8_t*)0x7fff001fedbe = t585;
    *(uint8_t*)0x7fff001fedbd = t586;
    *(uint8_t*)0x7fff001fedbc = t587;
    *(uint8_t*)0x7fff001fedbb = t588;
    *(uint8_t*)0x7fff001fedba = t589;
    *(uint8_t*)0x7fff001fedb9 = t590;
    *(uint64_t*)0x7fff001fedb8 = v9212;

    // 0x142aab80c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v9225;

    // 0x142aab818: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x1;
    *(uint8_t*)0x7fff001fee53 = 0x40;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x3d;
    *(uint64_t*)0x7fff001fee50 = v9238;

    // 0x142aab824: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001feda7 = t598;
    *(uint8_t*)0x7fff001feda6 = t599;
    *(uint8_t*)0x7fff001feda5 = t600;
    *(uint8_t*)0x7fff001feda4 = t601;
    *(uint8_t*)0x7fff001feda3 = t602;
    *(uint8_t*)0x7fff001feda2 = t603;
    *(uint8_t*)0x7fff001feda1 = t604;
    *(uint64_t*)0x7fff001feda0 = v9251;

    // 0x142aab833: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v9264;

    // 0x142aab847: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee2f = t605;
    *(uint8_t*)0x7fff001fee2e = t606;
    *(uint8_t*)0x7fff001fee2d = t607;
    *(uint8_t*)0x7fff001fee2c = t608;
    *(uint8_t*)0x7fff001fee2b = t609;
    *(uint8_t*)0x7fff001fee2a = t610;
    *(uint8_t*)0x7fff001fee29 = t611;
    *(uint64_t*)0x7fff001fee28 = v9279;

    // 0x142aab856: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9292;

    // 0x142aab867: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fee18 = v9204;

    // 0x142aab88f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee88 = v9024;

    // 0x142aab8ac: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x4531c41b0b4cde0e;

    // 0x142aab8c1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed9f = 0xa9;
    *(uint8_t*)0x7fff001fed9e = 0x9f;
    *(uint8_t*)0x7fff001fed9d = 0xf4;
    *(uint8_t*)0x7fff001fed9c = 0xa0;
    *(uint8_t*)0x7fff001fed9b = 0xbe;
    *(uint8_t*)0x7fff001fed9a = 0x51;
    *(uint8_t*)0x7fff001fed99 = 0xb;
    *(uint64_t*)0x7fff001fed98 = v9409;

    // 0x142aab91b: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001feea0 = v9405;

    // 0x142aab933: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9277;

    // 0x142aab94d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee5f = 0xa9;
    *(uint8_t*)0x7fff001fee5e = 0x9f;
    *(uint8_t*)0x7fff001fee5d = 0xf4;
    *(uint8_t*)0x7fff001fee5c = 0xa0;
    *(uint8_t*)0x7fff001fee5b = 0xbe;
    *(uint8_t*)0x7fff001fee5a = 0x51;
    *(uint8_t*)0x7fff001fee59 = 0xb;
    *(uint64_t*)0x7fff001fee58 = v9577;

    // 0x142aab9e0: mov qword ptr [rdi + rcx], r8
    *(uint64_t*)0x7fff001fee18 = v9729;

    // 0x142aaba76: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xef;
    *(uint8_t*)0x7fff001fedd6 = 0x57;
    *(uint8_t*)0x7fff001fedd5 = 0xd9;
    *(uint8_t*)0x7fff001fedd4 = 0x76;
    *(uint8_t*)0x7fff001fedd3 = 0xad;
    *(uint8_t*)0x7fff001fedd2 = 0x77;
    *(uint8_t*)0x7fff001fedd1 = 0x9b;
    *(uint64_t*)0x7fff001fedd0 = v9850;

    // 0x142aaba83: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fedc7 = 0xbd;
    *(uint8_t*)0x7fff001fedc6 = 0xb1;
    *(uint8_t*)0x7fff001fedc5 = 0xb9;
    *(uint8_t*)0x7fff001fedc4 = 0x82;
    *(uint8_t*)0x7fff001fedc3 = 0xe7;
    *(uint8_t*)0x7fff001fedc2 = 0xa0;
    *(uint8_t*)0x7fff001fedc1 = 0xfe;
    *(uint64_t*)0x7fff001fedc0 = v9890;

    // 0x142aaba94: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fee18 = v9911;

    // 0x142aabae5: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee90 = v9083;

    // 0x142aabaf3: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee80 = v8980;

    // 0x142aabb07: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fedcf = 0x2c;
    *(uint8_t*)0x7fff001fedce = 0x3e;
    *(uint8_t*)0x7fff001fedcd = 0x1f;
    *(uint8_t*)0x7fff001fedcc = 0x69;
    *(uint8_t*)0x7fff001fedcb = 0x1f;
    *(uint8_t*)0x7fff001fedca = 0x86;
    *(uint8_t*)0x7fff001fedc9 = 0xb2;
    *(uint64_t*)0x7fff001fedc8 = v10089;

    // 0x142aabb1f: mov qword ptr [rcx + rdi], rax
    *(uint64_t*)0x7fff001fee18 = v10112;

    // 0x142aabb90: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v8862;

    // 0x142aabbde: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fede7 = 0x45;
    *(uint8_t*)0x7fff001fede6 = 0x69;
    *(uint8_t*)0x7fff001fede5 = 0xa1;
    *(uint8_t*)0x7fff001fede4 = 0xfc;
    *(uint8_t*)0x7fff001fede3 = 0xb9;
    *(uint8_t*)0x7fff001fede2 = 0x12;
    *(uint8_t*)0x7fff001fede1 = 0x98;
    *(uint64_t*)0x7fff001fede0 = v10347;

    // 0x142aabbf8: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee98 = v9573;

    // 0x142aabc2d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fedef = 0xfb;
    *(uint8_t*)0x7fff001fedee = 0x7c;
    *(uint8_t*)0x7fff001feded = 0xf9;
    *(uint8_t*)0x7fff001fedec = 0x26;
    *(uint8_t*)0x7fff001fedeb = 0x6;
    *(uint8_t*)0x7fff001fedea = 0xc1;
    *(uint8_t*)0x7fff001fede9 = 0x18;
    *(uint64_t*)0x7fff001fede8 = v10447;

    // 0x142aabc3a: mov dword ptr [rbp - 0x48], r11d
    *(uint32_t*)0x7fff001fee68 = 0x0;

    // 0x142aabc7c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fedf7 = 0x64;
    *(uint8_t*)0x7fff001fedf6 = 0x6f;
    *(uint8_t*)0x7fff001fedf5 = 0x95;
    *(uint8_t*)0x7fff001fedf4 = 0x3c;
    *(uint8_t*)0x7fff001fedf3 = 0x58;
    *(uint8_t*)0x7fff001fedf2 = 0xf7;
    *(uint8_t*)0x7fff001fedf1 = 0xa1;
    *(uint64_t*)0x7fff001fedf0 = v10548;

    // 0x142aabca2: mov dword ptr [rbx + r8], ecx
    *(uint32_t*)0x7fff001fee18 = 0x57a10ac2;

    // 0x142aabcca: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee3f = 0x2e;
    *(uint8_t*)0x7fff001fee3e = 0xf;
    *(uint8_t*)0x7fff001fee3d = 0x56;
    *(uint8_t*)0x7fff001fee3c = 0xf0;
    *(uint8_t*)0x7fff001fee3b = 0x6;
    *(uint8_t*)0x7fff001fee3a = 0xd7;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = v10627;

    // 0x142aabd2a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fee67 = 0xbf;
    *(uint8_t*)0x7fff001fee66 = 0x7f;
    *(uint8_t*)0x7fff001fee65 = 0xb2;
    *(uint8_t*)0x7fff001fee64 = 0x45;
    *(uint8_t*)0x7fff001fee63 = 0xfb;
    *(uint8_t*)0x7fff001fee62 = 0xfe;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v8982;

    // 0x142aabd95: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fee78 = v10859;

    // 0x142aabeb6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x291685c1afc47ecb;

    // 0x142aabed5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v11237;

    // 0x142aabfd4: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11231;

    // 0x142aabff3: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001feeae = 0x0;

    // 0x142aabffc: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v11582;

    // 0x142aac152: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v11984;

    // 0x142aac19d: and r11d, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x142aac1a0: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee9f = t613;
    *(uint8_t*)0x7fff001fee9e = t614;
    *(uint8_t*)0x7fff001fee9d = t615;
    *(uint8_t*)0x7fff001fee9c = t616;
    *(uint8_t*)0x7fff001fee9b = t617;
    *(uint8_t*)0x7fff001fee9a = t618;
    *(uint8_t*)0x7fff001fee99 = t619;
    *(uint64_t*)0x7fff001fee98 = v12070;

    // 0x142aac1ae: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fee77 = t620;
    *(uint8_t*)0x7fff001fee76 = t621;
    *(uint8_t*)0x7fff001fee75 = t622;
    *(uint8_t*)0x7fff001fee74 = t623;
    *(uint8_t*)0x7fff001fee73 = t624;
    *(uint8_t*)0x7fff001fee72 = t625;
    *(uint8_t*)0x7fff001fee71 = t626;
    *(uint64_t*)0x7fff001fee70 = v12099;

    // 0x142aac1d8: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x21d1555c483a808;

    // 0x142aac21b: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001fee1f = 0xd2;
    *(uint8_t*)0x7fff001fee1e = 0xef;
    *(uint8_t*)0x7fff001fee1d = 0xc5;
    *(uint8_t*)0x7fff001fee1c = 0x83;
    *(uint8_t*)0x7fff001fee1b = 0xe8;
    *(uint8_t*)0x7fff001fee1a = 0xbd;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12216;

    // 0x142aac2e6: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fee17 = 0x85;
    *(uint8_t*)0x7fff001fee16 = 0xfb;
    *(uint8_t*)0x7fff001fee15 = 0x1f;
    *(uint8_t*)0x7fff001fee14 = 0xd5;
    *(uint8_t*)0x7fff001fee13 = 0x5f;
    *(uint8_t*)0x7fff001fee12 = 0x64;
    *(uint8_t*)0x7fff001fee11 = 0x71;
    *(uint64_t*)0x7fff001fee10 = v12001;

    // 0x142aac2f1: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fee07 = t627;
    *(uint8_t*)0x7fff001fee06 = t628;
    *(uint8_t*)0x7fff001fee05 = t629;
    *(uint8_t*)0x7fff001fee04 = t630;
    *(uint8_t*)0x7fff001fee03 = t631;
    *(uint8_t*)0x7fff001fee02 = t632;
    *(uint8_t*)0x7fff001fee01 = t633;
    *(uint64_t*)0x7fff001fee00 = v12470;

    // 0x142aac30c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v12501;

    // 0x142aac31d: and r11d, edi
    *(bytes<0>*)<sym> = t634;

    // 0x142aac323: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001feea7 = t635;
    *(uint8_t*)0x7fff001feea6 = t636;
    *(uint8_t*)0x7fff001feea5 = t637;
    *(uint8_t*)0x7fff001feea4 = t638;
    *(uint8_t*)0x7fff001feea3 = t639;
    *(uint8_t*)0x7fff001feea2 = t640;
    *(uint8_t*)0x7fff001feea1 = t641;
    *(uint64_t*)0x7fff001feea0 = v12535;

    // 0x142aac377: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fee0f = t642;
    *(uint8_t*)0x7fff001fee0e = t643;
    *(uint8_t*)0x7fff001fee0d = t644;
    *(uint8_t*)0x7fff001fee0c = t645;
    *(uint8_t*)0x7fff001fee0b = t646;
    *(uint8_t*)0x7fff001fee0a = t647;
    *(uint8_t*)0x7fff001fee09 = t648;
    *(uint64_t*)0x7fff001fee08 = v12659;

    // 0x142aac491: cmp r8, rax
    *(bytes<0>*)<sym> = t649;

    // 0x142aac51d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee97 = t650;
    *(uint8_t*)0x7fff001fee96 = t651;
    *(uint8_t*)0x7fff001fee95 = t652;
    *(uint8_t*)0x7fff001fee94 = t653;
    *(uint8_t*)0x7fff001fee93 = t654;
    *(uint8_t*)0x7fff001fee92 = t655;
    *(uint8_t*)0x7fff001fee91 = t656;
    *(uint64_t*)0x7fff001fee90 = v13156;

    // 0x142aac59d: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001feecf = t657;
    *(uint8_t*)0x7fff001feece = t658;
    *(uint8_t*)0x7fff001feecd = t659;
    *(uint8_t*)0x7fff001feecc = t660;
    *(uint8_t*)0x7fff001feecb = t661;
    *(uint8_t*)0x7fff001feeca = t662;
    *(uint8_t*)0x7fff001feec9 = t663;
    *(uint64_t*)0x7fff001feec8 = v13164;

    // 0x142aac5a1: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001feed7 = t664;
    *(uint8_t*)0x7fff001feed6 = t665;
    *(uint8_t*)0x7fff001feed5 = t666;
    *(uint8_t*)0x7fff001feed4 = t667;
    *(uint8_t*)0x7fff001feed3 = t668;
    *(uint8_t*)0x7fff001feed2 = t669;
    *(uint8_t*)0x7fff001feed1 = t670;
    *(uint64_t*)0x7fff001feed0 = v13320;

    // 0x142aac5eb: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001feeff = t671;
    *(uint8_t*)0x7fff001feefe = t672;
    *(uint8_t*)0x7fff001feefd = t673;
    *(uint8_t*)0x7fff001feefc = t674;
    *(uint8_t*)0x7fff001feefb = t675;
    *(uint8_t*)0x7fff001feefa = t676;
    *(uint8_t*)0x7fff001feef9 = t677;
    *(uint64_t*)0x7fff001feef8 = v13421;

    // 0x142aac5f7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001feea7 = t678;
    *(uint8_t*)0x7fff001feea6 = t679;
    *(uint8_t*)0x7fff001feea5 = t680;
    *(uint8_t*)0x7fff001feea4 = t681;
    *(uint8_t*)0x7fff001feea3 = t682;
    *(uint8_t*)0x7fff001feea2 = t683;
    *(uint8_t*)0x7fff001feea1 = t684;
    *(uint64_t*)0x7fff001feea0 = v13442;

    // 0x142aac62a: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001fef57 = t685;
    *(uint8_t*)0x7fff001fef56 = t686;
    *(uint8_t*)0x7fff001fef55 = t687;
    *(uint8_t*)0x7fff001fef54 = t688;
    *(uint8_t*)0x7fff001fef53 = t689;
    *(uint8_t*)0x7fff001fef52 = t690;
    *(uint8_t*)0x7fff001fef51 = t691;
    *(uint64_t*)0x7fff001fef50 = v13510;

    // 0x142aac696: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fefb7 = t692;
    *(uint8_t*)0x7fff001fefb6 = t693;
    *(uint8_t*)0x7fff001fefb5 = t694;
    *(uint8_t*)0x7fff001fefb4 = t695;
    *(uint8_t*)0x7fff001fefb3 = t696;
    *(uint8_t*)0x7fff001fefb2 = t697;
    *(uint8_t*)0x7fff001fefb1 = t698;
    *(uint64_t*)0x7fff001fefb0 = v13633;

    // 0x142aac6d2: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fefbf = t699;
    *(uint8_t*)0x7fff001fefbe = t700;
    *(uint8_t*)0x7fff001fefbd = t701;
    *(uint8_t*)0x7fff001fefbc = t702;
    *(uint8_t*)0x7fff001fefbb = t703;
    *(uint8_t*)0x7fff001fefba = t704;
    *(uint8_t*)0x7fff001fefb9 = t705;
    *(uint64_t*)0x7fff001fefb8 = v13698;

    // 0x142aac70c: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001ff027 = t706;
    *(uint8_t*)0x7fff001ff026 = t707;
    *(uint8_t*)0x7fff001ff025 = t708;
    *(uint8_t*)0x7fff001ff024 = t709;
    *(uint8_t*)0x7fff001ff023 = t710;
    *(uint8_t*)0x7fff001ff022 = t711;
    *(uint8_t*)0x7fff001ff021 = t712;
    *(uint64_t*)0x7fff001ff020 = v13779;

    // 0x142aac742: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001ff03f = t713;
    *(uint8_t*)0x7fff001ff03e = t714;
    *(uint8_t*)0x7fff001ff03d = t715;
    *(uint8_t*)0x7fff001ff03c = t716;
    *(uint8_t*)0x7fff001ff03b = t717;
    *(uint8_t*)0x7fff001ff03a = t718;
    *(uint8_t*)0x7fff001ff039 = t719;
    *(uint64_t*)0x7fff001ff038 = v13849;

    // 0x142aac7d1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff067 = t720;
    *(uint8_t*)0x7fff001ff066 = t721;
    *(uint8_t*)0x7fff001ff065 = t722;
    *(uint8_t*)0x7fff001ff064 = t723;
    *(uint8_t*)0x7fff001ff063 = t724;
    *(uint8_t*)0x7fff001ff062 = t725;
    *(uint8_t*)0x7fff001ff061 = t726;
    *(uint64_t*)0x7fff001ff060 = v13995;

    // 0x142aac7ec: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff06f = t727;
    *(uint8_t*)0x7fff001ff06e = t728;
    *(uint8_t*)0x7fff001ff06d = t729;
    *(uint8_t*)0x7fff001ff06c = t730;
    *(uint8_t*)0x7fff001ff06b = t731;
    *(uint8_t*)0x7fff001ff06a = t732;
    *(uint8_t*)0x7fff001ff069 = t733;
    *(uint64_t*)0x7fff001ff068 = v14032;

    // 0x142aac7fb: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x1;
    *(uint8_t*)0x7fff001ff073 = 0x40;
    *(uint8_t*)0x7fff001ff072 = 0x43;
    *(uint8_t*)0x7fff001ff071 = 0xa;
    *(uint64_t*)0x7fff001ff070 = v14051;

    // 0x14043a257: call 0x14038d18e
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x40;
    *(uint8_t*)0x7fff001feec2 = 0x43;
    *(uint8_t*)0x7fff001feec1 = 0xa2;
    *(uint64_t*)0x7fff001feec0 = 0x14043a25c;
```
