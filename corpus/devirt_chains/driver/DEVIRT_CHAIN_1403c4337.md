# Devirtualized pseudocode — chain driver_1403c4337

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4337` |
| seed | `0xb3ea215bfc997980` |
| insns_emulated | `2450` |
| expected_insns | `2389` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404659f9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2160 |
| raw mem_writes | 2447 |
| stmts after lifting | 4607 |
| constant-only writes before fold | 2537 |
| constant-only writes after fold  | 2537 |
| byte-stores coalesced | 251 |
| stmts killed by DCE | 1909 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0d0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3095 * v3035)
    t2 = (v3087 + v3097)
    t3 = (v6371 & 0xffffffffffffff00)
    t4 = (v6373 | v6026)
    t5 = (v6389 * v6382)
    t6 = (v6391 - v6369)
    t7 = zext<?>(v6417)
    t8 = zext<?>(v6425)
    t9 = (v6683 * v6685)
   t10 = (v6687 + v6665)
   t11 = (v6712 - v6699)
   t12 = (v6685 + v6714)
   t13 = (v6734 * v6426)
   t14 = (v6426 + v6714)
   t15 = (v6736 + v6714)
   t16 = (v6714 + v6764)
   t17 = (v6699 + v6675)
   t18 = (v6870 - v6409)
   t19 = (v6382 - v6409)
   t20 = (v6665 + v6981)
   t21 = (v7046 + v6675)
   t22 = (v7148 - v7150)
   t23 = (v6981 - v7150)
   t24 = (v7634 - v7627)
   t25 = (v7636 + v7644)
   t26 = (v7759 - v7660)
   t27 = (v7785 + v7644)
   t28 = (v7851 & v7847)
   t29 = (v7853 + v7853)
   t30 = (v7847 + v7849)
   t31 = (v7868 - v7860)
   t32 = (v7888 & v7886)
   t33 = (v7876 & v7886)
   t34 = (v7878 & v7886)
   t35 = (v7911 >> 0x2a)
   t36 = (v7849 >> 0x29)
   t37 = zext<?>(v7927)
   t38 = concat(0x0, (((~(v7946) & ~(v7950)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v7954)
   t40 = zext<?>(v8068)
   t41 = zext<?>(v8077)
   t42 = zext<?>(v8086)
   t43 = (v8087 << 0x2a)
   t44 = (v8095 | v7904)
   t45 = (v8109 - v8102)
   t46 = (v8119 + v8102)
   t47 = (v8166 - v8123)
   t48 = (v8244 - v8123)
   t49 = (v9812 ^ v9810)
   t50 = (v9814 * v9810)
   t51 = (v9825 >> 0x3c)
   t52 = (v9834 >> 0x20)
   t53 = (v9836 >> (zext<64>(extract<7:0>(v9827)) & 0x3f))
   t54 = (v9852 ^ v9850)
   t55 = (v9854 * v9850)
   t56 = (v9865 >> 0x3c)
   t57 = (v9874 >> 0x20)
   t58 = (v9876 >> (zext<64>(extract<7:0>(v9867)) & 0x3f))
   t59 = (v9843 ^ v9821)
   t60 = (v9890 * v9810)
   t61 = (v9883 ^ v9861)
   t62 = (v9901 * v9850)
   t63 = (v9897 ^ v9908)
   t64 = (v9919 + v9912)
   t65 = (v9931 ^ v9929)
   t66 = (v9933 * v9929)
   t67 = (v9944 >> 0x3c)
   t68 = (v9953 >> 0x20)
   t69 = (v9955 >> (zext<64>(extract<7:0>(v9946)) & 0x3f))
   t70 = (v9962 ^ v9940)
   t71 = (v9969 * v9929)
   t72 = (v9976 ^ v9908)
   t73 = (v9987 ^ v9980)
   t74 = (v9998 ^ v9996)
   t75 = (v10000 * v9996)
   t76 = (v10011 >> 0x3c)
   t77 = (v10020 >> 0x20)
   t78 = (v10022 >> (zext<64>(extract<7:0>(v10013)) & 0x3f))
   t79 = (v10029 ^ v10007)
   t80 = (v10036 * v9996)
   t81 = (v10043 ^ v9908)
   t82 = (v10054 ^ v10047)
   t83 = (v10056 | v9989)
   t84 = concat(0x0, ((v10079 == 1) ? 0x1 : 0x0))
   t85 = (v9808 ^ v10083)
   t86 = (v10085 * v10083)
   t87 = (v10096 >> 0x3c)
   t88 = (v10105 >> 0x20)
   t89 = (v10107 >> (zext<64>(extract<7:0>(v10098)) & 0x3f))
   t90 = (v10114 ^ v10092)
   t91 = (v10121 * v10083)
   t92 = (v10128 ^ v9908)
   t93 = concat(0x0, ((v10147 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v10153)
   t95 = (v10154 * v9921)
   t96 = (v10393 - v10165)
   t97 = (v10785 - v10802)
   t98 = (v10804 - v10812)
   t99 = (v10822 + v10814)
  t100 = (v10812 + v10832)
  t101 = (v10834 + v10802)
  t102 = (v10850 + v10842)
  t103 = (v10881 * v10883)
  t104 = (v10889 + v10883)
  t105 = -(v10956)
  t106 = (v10966 + v10956)
  t107 = -(v10989)
  t108 = (v10999 + v10989)
  t109 = -(v11092)
  t110 = (v11102 + v11092)
  t111 = -(v11156)
  t112 = (v11168 + v11156)
  t113 = -(v11191)
  t114 = (v11203 + v11191)
  t115 = (v11309 - v10802)
  t116 = (v11327 + v11319)
  t117 = (v11317 + v11339)
  t118 = (v11351 + v11347)
  t119 = (v11419 + v10866)
  t120 = (v9806 + v11447)
  t121 = zext<?>(v11533)
  t122 = zext<?>(v11594)
  t123 = zext<?>(v11745)
  t124 = zext<?>(v11776)
  t125 = zext<?>(v11807)
  t126 = zext<?>(v11988)
  t127 = zext<?>(v12079)
  t128 = zext<?>(v12140)
  t129 = zext<?>(v12231)
  t130 = (v11453 + v11447)
  t131 = (v12254 & 0xfffffffffffffff0)
  t132 = (v12265 - 0x8)
  t133 = (v12284 + v12282)
  t134 = (v12305 + v12282)
  t135 = (v12286 + 0x140003dc3)
  t136 = (v12334 + v12326)
  t137 = (v12272 - 0x8)
  t138 = (v12346 - 0xa8)
  t139 = (v12370 ^ v12368)
  t140 = (v12372 * v12368)
  t141 = (v12383 >> 0x3c)
  t142 = (v12392 >> 0x20)
  t143 = (v12394 >> (zext<64>(extract<7:0>(v12385)) & 0x3f))
  t144 = (v12401 ^ v12379)
  t145 = (v12410 * v12368)
  t146 = (v12423 ^ v12421)
  t147 = (v12425 * v12421)
  t148 = (v12436 >> 0x3c)
  t149 = (v12445 >> 0x20)
  t150 = (v12447 >> (zext<64>(extract<7:0>(v12438)) & 0x3f))
  t151 = (v12454 ^ v12432)
  t152 = (v12461 * v12421)
  t153 = (v12468 ^ v12417)
  t154 = (v12490 + v12472)
  t155 = -(v12511)
  t156 = (v12532 - v12472)
  t157 = concat(0x0, (((~(v12567) & ~(v12571)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v12575)
  t159 = zext<?>(v12578)
  t160 = (v12588 ^ v12586)
  t161 = (v12590 * v12586)
  t162 = (v12601 >> 0x3c)
  t163 = (v12610 >> 0x20)
  t164 = (v12612 >> (zext<64>(extract<7:0>(v12603)) & 0x3f))
  t165 = zext<?>(v12628)
  t166 = (v12621 ^ v12597)
  t167 = (v12649 * v12586)
  t168 = (v12656 ^ v12417)
  t169 = (v12667 ^ v12660)
  t170 = (v12682 ^ v12680)
  t171 = (v12684 * v12680)
  t172 = (v12695 >> 0x3c)
  t173 = (v12704 >> 0x20)
  t174 = (v12706 >> (zext<64>(extract<7:0>(v12697)) & 0x3f))
  t175 = (v12713 ^ v12691)
  t176 = (v12720 * v12680)
  t177 = (v12727 ^ v12417)
  t178 = (v12738 ^ v12731)
  t179 = (v12366 ^ v12751)
  t180 = (v12753 * v12751)
  t181 = (v12764 >> 0x3c)
  t182 = (v12773 >> 0x20)
  t183 = (v12775 >> (zext<64>(extract<7:0>(v12766)) & 0x3f))
  t184 = (v12782 ^ v12760)
  t185 = (v12789 * v12751)
  t186 = (v12796 ^ v12417)
  t187 = concat(0x0, ((v12829 == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, ((v12829 == 0) ? 0x1 : 0x0))
  t189 = (v12740 | v12669)
  t190 = concat(0x0, ((v12871 == 0) ? 0x1 : 0x0))
  t191 = (v12892 ^ v12890)
  t192 = (v12894 * v12890)
  t193 = (v12905 >> 0x3c)
  t194 = (v12914 >> 0x20)
  t195 = (v12916 >> (zext<64>(extract<7:0>(v12907)) & 0x3f))
  t196 = (v12923 ^ v12901)
  t197 = (v12939 ^ v12937)
  t198 = (v12941 * v12937)
  t199 = (v12952 >> 0x3c)
  t200 = (v12961 >> 0x20)
  t201 = (v12963 >> (zext<64>(extract<7:0>(v12954)) & 0x3f))
  t202 = (v12930 * v12890)
  t203 = (v12970 ^ v12948)
  t204 = (v12981 * v12937)
  t205 = (v12988 ^ v12977)
  t206 = (v13001 ^ v12999)
  t207 = (v13003 * v12999)
  t208 = (v13014 >> 0x3c)
  t209 = (v13023 >> 0x20)
  t210 = (v13025 >> (zext<64>(extract<7:0>(v13016)) & 0x3f))
  t211 = (v13039 ^ v12992)
  t212 = (v13032 ^ v13010)
  t213 = (v13048 * v12999)
  t214 = (v13055 ^ v12977)
  t215 = (v13066 ^ v13059)
  t216 = (v13068 | v13041)
  t217 = (v13084 ^ v13082)
  t218 = (v13086 * v13082)
  t219 = (v13097 >> 0x3c)
  t220 = (v13106 >> 0x20)
  t221 = (v13108 >> (zext<64>(extract<7:0>(v13099)) & 0x3f))
  t222 = (v13115 ^ v13093)
  t223 = (v13122 * v13082)
  t224 = (v13129 ^ v12977)
  t225 = (v13140 ^ v13133)
  t226 = (v13149 | v12846)
  t227 = (v13151 | v12877)
  t228 = (v12534 * v13158)
  t229 = (v13142 | v13075)
  t230 = concat(0x0, ((v13192 == 1) ? 0x1 : 0x0))
  t231 = (v13200 ^ v13198)
  t232 = (v13202 * v13198)
  t233 = (v13213 >> 0x3c)
  t234 = (v13222 >> 0x20)
  t235 = (v13224 >> (zext<64>(extract<7:0>(v13215)) & 0x3f))
  t236 = zext<?>(v13238)
  t237 = (v13231 ^ v13209)
  t238 = (v13257 * v13198)
  t239 = (v13264 ^ v12977)
  t240 = (v13275 + v13268)
  t241 = (v13285 - v13176)
  t242 = (v13277 + v13287)
  t243 = (v13295 * v13239)
  t244 = concat(0x0, (((~(v13318) & ~(v13322)) == 1) ? 0x1 : 0x0))
  t245 = (v13328 ^ v13326)
  t246 = (v13330 * v13326)
  t247 = (v13341 >> 0x3c)
  t248 = (v13350 >> 0x20)
  t249 = (v13352 >> (zext<64>(extract<7:0>(v13343)) & 0x3f))
  t250 = (v13359 ^ v13337)
  t251 = (v13375 ^ v13373)
  t252 = (v13377 * v13373)
  t253 = (v13388 >> 0x3c)
  t254 = (v13397 >> 0x20)
  t255 = (v13399 >> (zext<64>(extract<7:0>(v13390)) & 0x3f))
  t256 = (v13366 * v13326)
  t257 = (v13406 ^ v13384)
  t258 = (v13417 * v13373)
  t259 = (v13424 ^ v13413)
  t260 = (v13437 ^ v13435)
  t261 = (v13439 * v13435)
  t262 = (v13450 >> 0x3c)
  t263 = (v13459 >> 0x20)
  t264 = (v13461 >> (zext<64>(extract<7:0>(v13452)) & 0x3f))
  t265 = (v13475 ^ v13428)
  t266 = (v13468 ^ v13446)
  t267 = (v13484 * v13435)
  t268 = (v13491 ^ v13413)
  t269 = (v13502 ^ v13495)
  t270 = (v13504 | v13477)
  t271 = (v13520 ^ v13518)
  t272 = (v13522 * v13518)
  t273 = (v13533 >> 0x3c)
  t274 = (v13542 >> 0x20)
  t275 = (v13544 >> (zext<64>(extract<7:0>(v13535)) & 0x3f))
  t276 = (v13551 ^ v13529)
  t277 = (v13558 * v13518)
  t278 = (v13565 ^ v13413)
  t279 = (v13576 ^ v13569)
  t280 = zext<?>(v13585)
  t281 = (v13287 - v13303)
  t282 = (v13612 + v13604)
  t283 = (v13614 * v13586)
  t284 = (v13578 | v13511)
  t285 = concat(0x0, ((v13638 == 1) ? 0x1 : 0x0))
  t286 = (v12873 ^ v13644)
  t287 = (v13646 * v13644)
  t288 = (v13657 >> 0x3c)
  t289 = (v13666 >> 0x20)
  t290 = (v13668 >> (zext<64>(extract<7:0>(v13659)) & 0x3f))
  t291 = zext<?>(v13682)
  t292 = (v13675 ^ v13653)
  t293 = (v13701 * v13644)
  t294 = (v13708 ^ v13413)
  t295 = (v13712 - v12472)
  t296 = (v13738 - v13176)
  t297 = (v13740 - v13303)
  t298 = (v13748 - v13622)
  t299 = (v13764 + v13756)
  t300 = (v13766 * v13683)
  t301 = concat(0xc99a5cb8d2e757, (((~(v13782) & ~(v13786)) == 1) ? 0x1 : 0x0))
  t302 = (v13622 + v13774)
  t303 = (v13803 - v13790)
  t304 = (v13866 + v13805)
  t305 = concat(extract<63:8>(v14021), (extract<7:0>(v14021) & (((~(v13782) & ~(v13786)) == 1) ? 0x1 : 0x0)))
  t306 = zext<?>(v14035)
  t307 = (v13868 * v14036)
  t308 = (v14210 + v13604)
  t309 = (v14217 - v13622)
  t310 = (v14225 - v13774)
  t311 = (v14233 - v14049)
  t312 = (v14249 + v14241)
  t313 = (v13176 + v12492)
  t314 = (v14259 + v13303)
  t315 = (v14267 + v13790)
  t316 = (v14275 + v14049)
  t317 = (v14291 + v14283)
  t318 = (v14341 * v14339)
  t319 = (v14349 * v14339)
  t320 = (v14355 * v14351)
  t321 = (v14357 + v14343)
  t322 = (v14369 * v14351)
  t323 = (v14375 * v14339)
  t324 = (v14381 * v14339)
  t325 = (v14377 + v14371)
  t326 = (v14383 + v14371)
  t327 = (v14403 * v14407)
  t328 = (v14361 + v14409)
  t329 = (v14395 - v14409)
  t330 = (v14405 - v14409)
  t331 = (v14421 * v14437)
  t332 = (v14413 + v14439)
  t333 = (v14429 - v14439)
  t334 = (v14481 | v14437)
  t335 = (v14483 | v12875)
  t336 = (v14497 - v12472)
  t337 = (v14499 * v14347)
  t338 = (v14526 * v14347)
  t339 = (v14543 * v14347)
  t340 = (v14624 | v14407)
  t341 = (v14613 | v14633)
  t342 = (v14635 | v14626)
  t343 = (v14626 | v12844)
  t344 = (v14733 - v14513)
  t345 = (v14743 + v14735)
  t346 = (v14745 * v14437)
  t347 = (v14786 + v14545)
  t348 = (v14788 * v14622)
  t349 = (v14545 - v14796)
  t350 = (v14808 + v14800)
  t351 = (v14810 * v14437)
  t352 = (v14437 | v14622)
  t353 = (v14800 - v14818)
  t354 = (v14848 + v14840)
  t355 = (v14850 * v14633)
  t356 = (v14840 - v14858)
  t357 = (v14870 + v14862)
  t358 = -(v14882)
  t359 = (v14897 * v14615)
  t360 = (v14833 | v14615)
  t361 = (v14872 * v14615)
  t362 = (v14947 | v14633)
  t363 = (v14958 * v14949)
  t364 = (v14960 + v14443)
  t365 = (v15000 | v14642)
  t366 = (v15016 * v15014)
  t367 = (v15022 + v15018)
  t368 = (v15024 * 0x7fff001ff000)
  t369 = (v14905 + v14882)
  t370 = concat(0x8481e536cd1fe1, extract<7:0>(v12408))
  t371 = concat(0x8481e536cd1fe1, ~(extract<7:0>(v12408)))
  t372 = concat(0x8481e536cd1fe1, (~(extract<7:0>(v12408)) | ((v12546 == 1) ? 0x1 : 0x0)))
  t373 = concat(0x8481e536cd1fe1, ((~(extract<7:0>(v12408)) | ((v12546 == 1) ? 0x1 : 0x0)) & ((v12745 == 1) ? 0x1 : 0x0)))
  t374 = concat(0x8481e536cd1fe1, (((~(extract<7:0>(v12408)) | ((v12546 == 1) ? 0x1 : 0x0)) & ((v12745 == 1) ? 0x1 : 0x0)) & ((v12674 == 1) ? 0x1 : 0x0)))
  t375 = zext<?>(v15208)
  t376 = zext<?>(v15213)
  t377 = (v15214 | v14956)
  t378 = (v15221 | v14925)
  t379 = (v15235 * v15228)
  t380 = (v15241 + v15237)
  t381 = (v15243 * v8306)
  t382 = (v15266 - v15268)
  t383 = (v15270 - v15278)
  t384 = (v15290 + v15288)
  t385 = (v15292 * v14956)
  t386 = (v15268 + v12492)
  t387 = (v15304 + v15278)
  t388 = (v15320 + v15312)
  t389 = (v15322 + v15300)
  t390 = (v14796 + v14528)
  t391 = (v15349 + v14818)
  t392 = (v15357 + v14858)
  t393 = (v15365 + v14932)
  t394 = (v15381 + v15373)
  t395 = (v15391 + 0x140003dc3)
  t396 = (v15383 + v15393)
  t397 = (v12358 + 0xa8)
  t398 = (v15411 + 0x8)
  t399 = (v15423 - 0x8)
  t400 = (v15425 + 0x8)
  t401 = (0x1c0 + v15500)
  t402 = (v15501 + 0x8)
  t403 = extract<63:56>(v2048)
  t404 = extract<55:48>(v2048)
  t405 = extract<47:40>(v2048)
  t406 = extract<39:32>(v2048)
  t407 = extract<31:24>(v2048)
  t408 = extract<23:16>(v2048)
  t409 = extract<15:8>(v2048)
  t410 = extract<63:56>(v2050)
  t411 = extract<55:48>(v2050)
  t412 = extract<47:40>(v2050)
  t413 = extract<39:32>(v2050)
  t414 = extract<31:24>(v2050)
  t415 = extract<23:16>(v2050)
  t416 = extract<15:8>(v2050)
  t417 = extract<63:56>(v2054)
  t418 = extract<55:48>(v2054)
  t419 = extract<47:40>(v2054)
  t420 = extract<39:32>(v2054)
  t421 = extract<31:24>(v2054)
  t422 = extract<23:16>(v2054)
  t423 = extract<15:8>(v2054)
  t424 = extract<63:56>(v2058)
  t425 = extract<55:48>(v2058)
  t426 = extract<47:40>(v2058)
  t427 = extract<39:32>(v2058)
  t428 = extract<31:24>(v2058)
  t429 = extract<23:16>(v2058)
  t430 = extract<15:8>(v2058)
  t431 = extract<63:56>(v2056)
  t432 = extract<55:48>(v2056)
  t433 = extract<47:40>(v2056)
  t434 = extract<39:32>(v2056)
  t435 = extract<31:24>(v2056)
  t436 = extract<23:16>(v2056)
  t437 = extract<15:8>(v2056)
  t438 = extract<63:56>(v2051)
  t439 = extract<55:48>(v2051)
  t440 = extract<47:40>(v2051)
  t441 = extract<39:32>(v2051)
  t442 = extract<31:24>(v2051)
  t443 = extract<23:16>(v2051)
  t444 = extract<15:8>(v2051)
  t445 = extract<63:56>(v2053)
  t446 = extract<55:48>(v2053)
  t447 = extract<47:40>(v2053)
  t448 = extract<39:32>(v2053)
  t449 = extract<31:24>(v2053)
  t450 = extract<23:16>(v2053)
  t451 = extract<15:8>(v2053)
  t452 = extract<63:56>(v2055)
  t453 = extract<55:48>(v2055)
  t454 = extract<47:40>(v2055)
  t455 = extract<39:32>(v2055)
  t456 = extract<31:24>(v2055)
  t457 = extract<23:16>(v2055)
  t458 = extract<15:8>(v2055)
  t459 = extract<63:56>(v2057)
  t460 = extract<55:48>(v2057)
  t461 = extract<47:40>(v2057)
  t462 = extract<39:32>(v2057)
  t463 = extract<31:24>(v2057)
  t464 = extract<23:16>(v2057)
  t465 = extract<15:8>(v2057)
  t466 = extract<63:56>(v2403)
  t467 = extract<55:48>(v2403)
  t468 = extract<47:40>(v2403)
  t469 = extract<39:32>(v2403)
  t470 = extract<31:24>(v2403)
  t471 = extract<23:16>(v2403)
  t472 = extract<15:8>(v2403)
  t473 = extract<63:56>(v2059)
  t474 = extract<55:48>(v2059)
  t475 = extract<47:40>(v2059)
  t476 = extract<39:32>(v2059)
  t477 = extract<31:24>(v2059)
  t478 = extract<23:16>(v2059)
  t479 = extract<15:8>(v2059)
  t480 = extract<63:56>(v2049)
  t481 = extract<55:48>(v2049)
  t482 = extract<47:40>(v2049)
  t483 = extract<39:32>(v2049)
  t484 = extract<31:24>(v2049)
  t485 = extract<23:16>(v2049)
  t486 = extract<15:8>(v2049)
  t487 = extract<63:56>(v2805)
  t488 = extract<55:48>(v2805)
  t489 = extract<47:40>(v2805)
  t490 = extract<39:32>(v2805)
  t491 = extract<31:24>(v2805)
  t492 = extract<23:16>(v2805)
  t493 = extract<15:8>(v2805)
  t494 = extract<63:56>(v2818)
  t495 = extract<55:48>(v2818)
  t496 = extract<47:40>(v2818)
  t497 = extract<39:32>(v2818)
  t498 = extract<31:24>(v2818)
  t499 = extract<23:16>(v2818)
  t500 = extract<15:8>(v2818)
  t501 = extract<63:56>(v2844)
  t502 = extract<55:48>(v2844)
  t503 = extract<47:40>(v2844)
  t504 = extract<39:32>(v2844)
  t505 = extract<31:24>(v2844)
  t506 = extract<23:16>(v2844)
  t507 = extract<15:8>(v2844)
  t508 = extract<63:56>(v2957)
  t509 = extract<55:48>(v2957)
  t510 = extract<47:40>(v2957)
  t511 = extract<39:32>(v2957)
  t512 = extract<31:24>(v2957)
  t513 = extract<23:16>(v2957)
  t514 = extract<15:8>(v2957)
  t515 = extract<63:56>(v2983)
  t516 = extract<55:48>(v2983)
  t517 = extract<47:40>(v2983)
  t518 = extract<39:32>(v2983)
  t519 = extract<31:24>(v2983)
  t520 = extract<23:16>(v2983)
  t521 = extract<15:8>(v2983)
  t522 = extract<63:56>(v3009)
  t523 = extract<55:48>(v3009)
  t524 = extract<47:40>(v3009)
  t525 = extract<39:32>(v3009)
  t526 = extract<31:24>(v3009)
  t527 = extract<23:16>(v3009)
  t528 = extract<15:8>(v3009)
  t529 = extract<63:56>(v3022)
  t530 = extract<55:48>(v3022)
  t531 = extract<47:40>(v3022)
  t532 = extract<39:32>(v3022)
  t533 = extract<31:24>(v3022)
  t534 = extract<23:16>(v3022)
  t535 = extract<15:8>(v3022)
  t536 = extract<63:56>(v3035)
  t537 = extract<55:48>(v3035)
  t538 = extract<47:40>(v3035)
  t539 = extract<39:32>(v3035)
  t540 = extract<31:24>(v3035)
  t541 = extract<23:16>(v3035)
  t542 = extract<15:8>(v3035)
  t543 = extract<63:56>(v3048)
  t544 = extract<55:48>(v3048)
  t545 = extract<47:40>(v3048)
  t546 = extract<39:32>(v3048)
  t547 = extract<31:24>(v3048)
  t548 = extract<23:16>(v3048)
  t549 = extract<15:8>(v3048)
  t550 = extract<63:56>(v3097)
  t551 = extract<55:48>(v3097)
  t552 = extract<47:40>(v3097)
  t553 = extract<39:32>(v3097)
  t554 = extract<31:24>(v3097)
  t555 = extract<23:16>(v3097)
  t556 = extract<15:8>(v3097)
  t557 = (extract<31:0>(v6369) & 0xffffff00)
  t558 = (v6417 | 0x56)
  t559 = extract<63:56>(v7050)
  t560 = extract<55:48>(v7050)
  t561 = extract<47:40>(v7050)
  t562 = extract<39:32>(v7050)
  t563 = extract<31:24>(v7050)
  t564 = extract<23:16>(v7050)
  t565 = extract<15:8>(v7050)
  t566 = extract<63:56>(v7233)
  t567 = extract<55:48>(v7233)
  t568 = extract<47:40>(v7233)
  t569 = extract<39:32>(v7233)
  t570 = extract<31:24>(v7233)
  t571 = extract<23:16>(v7233)
  t572 = extract<15:8>(v7233)
  t573 = (extract<31:0>(v7920) & 0x1e90a8)
  t574 = (v7904 - v7897)
  t575 = (extract<31:0>(v7952) | v7927)
  t576 = (v7897 - v7890)
  t577 = extract<63:56>(v6862)
  t578 = extract<55:48>(v6862)
  t579 = extract<47:40>(v6862)
  t580 = extract<39:32>(v6862)
  t581 = extract<31:24>(v6862)
  t582 = extract<23:16>(v6862)
  t583 = extract<15:8>(v6862)
  t584 = extract<63:56>(v6946)
  t585 = extract<55:48>(v6946)
  t586 = extract<47:40>(v6946)
  t587 = extract<39:32>(v6946)
  t588 = extract<31:24>(v6946)
  t589 = extract<23:16>(v6946)
  t590 = extract<15:8>(v6946)
  t591 = extract<63:56>(v8007)
  t592 = extract<55:48>(v8007)
  t593 = extract<47:40>(v8007)
  t594 = extract<39:32>(v8007)
  t595 = extract<31:24>(v8007)
  t596 = extract<23:16>(v8007)
  t597 = extract<15:8>(v8007)
  t598 = extract<63:56>(v8033)
  t599 = extract<55:48>(v8033)
  t600 = extract<47:40>(v8033)
  t601 = extract<39:32>(v8033)
  t602 = extract<31:24>(v8033)
  t603 = extract<23:16>(v8033)
  t604 = extract<15:8>(v8033)
  t605 = (extract<31:0>(v7913) + zext<?>(v7964))
  t606 = (v8068 - v7954)
  t607 = (v8077 + 0xf4854)
  t608 = extract<63:56>(v8306)
  t609 = extract<55:48>(v8306)
  t610 = extract<47:40>(v8306)
  t611 = extract<39:32>(v8306)
  t612 = extract<31:24>(v8306)
  t613 = extract<23:16>(v8306)
  t614 = extract<15:8>(v8306)
  t615 = extract<63:56>(v8597)
  t616 = extract<55:48>(v8597)
  t617 = extract<47:40>(v8597)
  t618 = extract<39:32>(v8597)
  t619 = extract<31:24>(v8597)
  t620 = extract<23:16>(v8597)
  t621 = extract<15:8>(v8597)
  t622 = (v10132 - v10139)
  t623 = (extract<31:0>(v10151) & extract<31:0>(v10081))
  t624 = extract<63:56>(v10161)
  t625 = extract<55:48>(v10161)
  t626 = extract<47:40>(v10161)
  t627 = extract<39:32>(v10161)
  t628 = extract<31:24>(v10161)
  t629 = extract<23:16>(v10161)
  t630 = extract<15:8>(v10161)
  t631 = extract<63:56>(v10403)
  t632 = extract<55:48>(v10403)
  t633 = extract<47:40>(v10403)
  t634 = extract<39:32>(v10403)
  t635 = extract<31:24>(v10403)
  t636 = extract<23:16>(v10403)
  t637 = extract<15:8>(v10403)
  t638 = extract<63:56>(v10482)
  t639 = extract<55:48>(v10482)
  t640 = extract<47:40>(v10482)
  t641 = extract<39:32>(v10482)
  t642 = extract<31:24>(v10482)
  t643 = extract<23:16>(v10482)
  t644 = extract<15:8>(v10482)
  t645 = extract<63:56>(v10508)
  t646 = extract<55:48>(v10508)
  t647 = extract<47:40>(v10508)
  t648 = extract<39:32>(v10508)
  t649 = extract<31:24>(v10508)
  t650 = extract<23:16>(v10508)
  t651 = extract<15:8>(v10508)
  t652 = extract<63:56>(v10521)
  t653 = extract<55:48>(v10521)
  t654 = extract<47:40>(v10521)
  t655 = extract<39:32>(v10521)
  t656 = extract<31:24>(v10521)
  t657 = extract<23:16>(v10521)
  t658 = extract<15:8>(v10521)
  t659 = extract<63:56>(v10547)
  t660 = extract<55:48>(v10547)
  t661 = extract<47:40>(v10547)
  t662 = extract<39:32>(v10547)
  t663 = extract<31:24>(v10547)
  t664 = extract<23:16>(v10547)
  t665 = extract<15:8>(v10547)
  t666 = extract<63:56>(v10573)
  t667 = extract<55:48>(v10573)
  t668 = extract<47:40>(v10573)
  t669 = extract<39:32>(v10573)
  t670 = extract<31:24>(v10573)
  t671 = extract<23:16>(v10573)
  t672 = extract<15:8>(v10573)
  t673 = extract<63:56>(v10586)
  t674 = extract<55:48>(v10586)
  t675 = extract<47:40>(v10586)
  t676 = extract<39:32>(v10586)
  t677 = extract<31:24>(v10586)
  t678 = extract<23:16>(v10586)
  t679 = extract<15:8>(v10586)
  t680 = extract<63:56>(v10866)
  t681 = extract<55:48>(v10866)
  t682 = extract<47:40>(v10866)
  t683 = extract<39:32>(v10866)
  t684 = extract<31:24>(v10866)
  t685 = extract<23:16>(v10866)
  t686 = extract<15:8>(v10866)
  t687 = extract<63:56>(v10893)
  t688 = extract<55:48>(v10893)
  t689 = extract<47:40>(v10893)
  t690 = extract<39:32>(v10893)
  t691 = extract<31:24>(v10893)
  t692 = extract<23:16>(v10893)
  t693 = extract<15:8>(v10893)
  t694 = extract<63:56>(v10970)
  t695 = extract<55:48>(v10970)
  t696 = extract<47:40>(v10970)
  t697 = extract<39:32>(v10970)
  t698 = extract<31:24>(v10970)
  t699 = extract<23:16>(v10970)
  t700 = extract<15:8>(v10970)
  t701 = extract<63:56>(v11003)
  t702 = extract<55:48>(v11003)
  t703 = extract<47:40>(v11003)
  t704 = extract<39:32>(v11003)
  t705 = extract<31:24>(v11003)
  t706 = extract<23:16>(v11003)
  t707 = extract<15:8>(v11003)
  t708 = extract<63:56>(v11106)
  t709 = extract<55:48>(v11106)
  t710 = extract<47:40>(v11106)
  t711 = extract<39:32>(v11106)
  t712 = extract<31:24>(v11106)
  t713 = extract<23:16>(v11106)
  t714 = extract<15:8>(v11106)
  t715 = extract<63:56>(v11172)
  t716 = extract<55:48>(v11172)
  t717 = extract<47:40>(v11172)
  t718 = extract<39:32>(v11172)
  t719 = extract<31:24>(v11172)
  t720 = extract<23:16>(v11172)
  t721 = extract<15:8>(v11172)
  t722 = extract<63:56>(v11207)
  t723 = extract<55:48>(v11207)
  t724 = extract<47:40>(v11207)
  t725 = extract<39:32>(v11207)
  t726 = extract<31:24>(v11207)
  t727 = extract<23:16>(v11207)
  t728 = extract<15:8>(v11207)
  t729 = extract<63:56>(v11359)
  t730 = extract<55:48>(v11359)
  t731 = extract<47:40>(v11359)
  t732 = extract<39:32>(v11359)
  t733 = extract<31:24>(v11359)
  t734 = extract<23:16>(v11359)
  t735 = extract<15:8>(v11359)
  t736 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8315, v8316, v8317, v8318, v8319, v8320, v8321, v8322)
  t737 = concat(v11216, v11217, v11218, v11219, v11220, v11221, v11222, v11223, v11181, v11182, v11183, v11184, v11185, v11186, v11187, v11188)
  t738 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t739 = concat(v11115, v11116, v11117, v11118, v11119, v11120, v11121, v11122, v11082, v11083, v11084, v11085, v11086, v11087, v11088, v11089)
  t740 = concat(v8036, v8037, v8038, v8039, v8040, v8041, v8042, v8043, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t741 = concat(v11012, v11013, v11014, v11015, v11016, v11017, v11018, v11019, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t742 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v10979, v10980, v10981, v10982, v10983, v10984, v10985, v10986)
  t743 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7997, v7998, v7999, v8000, v8001, v8002, v8003, v8004)
  t744 = concat(v10913, v10914, v10915, v10916, v10917, v10918, v10919, v10920, v10902, v10903, v10904, v10905, v10906, v10907, v10908, v10909)
  t745 = extract<63:56>(v12286)
  t746 = extract<55:48>(v12286)
  t747 = extract<47:40>(v12286)
  t748 = extract<39:32>(v12286)
  t749 = extract<31:24>(v12286)
  t750 = extract<23:16>(v12286)
  t751 = extract<15:8>(v12286)
  t752 = extract<63:56>(v12307)
  t753 = extract<55:48>(v12307)
  t754 = extract<47:40>(v12307)
  t755 = extract<39:32>(v12307)
  t756 = extract<31:24>(v12307)
  t757 = extract<23:16>(v12307)
  t758 = extract<15:8>(v12307)
  t759 = extract<63:56>(v11443)
  t760 = extract<55:48>(v11443)
  t761 = extract<47:40>(v11443)
  t762 = extract<39:32>(v11443)
  t763 = extract<31:24>(v11443)
  t764 = extract<23:16>(v11443)
  t765 = extract<15:8>(v11443)
  t766 = extract<63:56>(v12472)
  t767 = extract<55:48>(v12472)
  t768 = extract<47:40>(v12472)
  t769 = extract<39:32>(v12472)
  t770 = extract<31:24>(v12472)
  t771 = extract<23:16>(v12472)
  t772 = extract<15:8>(v12472)
  t773 = extract<63:56>(v12492)
  t774 = extract<55:48>(v12492)
  t775 = extract<47:40>(v12492)
  t776 = extract<39:32>(v12492)
  t777 = extract<31:24>(v12492)
  t778 = extract<23:16>(v12492)
  t779 = extract<15:8>(v12492)
  t780 = extract<63:56>(v12513)
  t781 = extract<55:48>(v12513)
  t782 = extract<47:40>(v12513)
  t783 = extract<39:32>(v12513)
  t784 = extract<31:24>(v12513)
  t785 = extract<23:16>(v12513)
  t786 = extract<15:8>(v12513)
  t787 = (v12408 - v12542)
  t788 = ((v12546 == 1) ? 0x1 : 0x0)
  t789 = (v12408 - v12556)
  t790 = extract<31:0>(v12408)
  t791 = (v12575 & 0xff)
  t792 = (v12578 & extract<31:0>(v12573))
  t793 = extract<63:56>(v12629)
  t794 = extract<55:48>(v12629)
  t795 = extract<47:40>(v12629)
  t796 = extract<39:32>(v12629)
  t797 = extract<31:24>(v12628)
  t798 = extract<23:16>(v12628)
  t799 = extract<15:8>(v12628)
  t800 = ((v12674 == 1) ? 0x1 : 0x0)
  t801 = ((v12745 == 1) ? 0x1 : 0x0)
  t802 = (v12800 - v12807)
  t803 = extract<63:56>(v13158)
  t804 = extract<55:48>(v13158)
  t805 = extract<47:40>(v13158)
  t806 = extract<39:32>(v13158)
  t807 = extract<31:24>(v13158)
  t808 = extract<23:16>(v13158)
  t809 = extract<15:8>(v13158)
  t810 = (extract<31:0>(v13196) & extract<31:0>(v12573))
  t811 = extract<63:56>(v13239)
  t812 = extract<55:48>(v13239)
  t813 = extract<47:40>(v13239)
  t814 = extract<39:32>(v13239)
  t815 = extract<31:24>(v13238)
  t816 = extract<23:16>(v13238)
  t817 = extract<15:8>(v13238)
  t818 = (v12408 - v13307)
  t819 = (v12578 & extract<31:0>(v13324))
  t820 = extract<63:56>(v13586)
  t821 = extract<55:48>(v13586)
  t822 = extract<47:40>(v13586)
  t823 = extract<39:32>(v13586)
  t824 = extract<31:24>(v13585)
  t825 = extract<23:16>(v13585)
  t826 = extract<15:8>(v13585)
  t827 = (extract<31:0>(v13642) & extract<31:0>(v13324))
  t828 = extract<63:56>(v13683)
  t829 = extract<55:48>(v13683)
  t830 = extract<47:40>(v13683)
  t831 = extract<39:32>(v13683)
  t832 = extract<31:24>(v13682)
  t833 = extract<23:16>(v13682)
  t834 = extract<15:8>(v13682)
  t835 = extract<63:56>(v13719)
  t836 = extract<55:48>(v13719)
  t837 = extract<47:40>(v13719)
  t838 = extract<39:32>(v13719)
  t839 = extract<31:24>(v13719)
  t840 = extract<23:16>(v13719)
  t841 = extract<15:8>(v13719)
  t842 = (v12408 - v13778)
  t843 = extract<63:56>(v13790)
  t844 = extract<55:48>(v13790)
  t845 = extract<47:40>(v13790)
  t846 = extract<39:32>(v13790)
  t847 = extract<31:24>(v13790)
  t848 = extract<23:16>(v13790)
  t849 = extract<15:8>(v13790)
  t850 = extract<63:56>(v12263)
  t851 = extract<55:48>(v12263)
  t852 = extract<47:40>(v12263)
  t853 = extract<39:32>(v12263)
  t854 = extract<31:24>(v12263)
  t855 = extract<23:16>(v12263)
  t856 = extract<15:8>(v12263)
  t857 = extract<7:0>(v12408)
  t858 = (extract<7:0>(v14021) & (((~(v13782) & ~(v13786)) == 1) ? 0x1 : 0x0))
  t859 = zext<?>(v14034)
  t860 = extract<63:56>(v14036)
  t861 = extract<55:48>(v14036)
  t862 = extract<47:40>(v14036)
  t863 = extract<39:32>(v14036)
  t864 = extract<31:24>(v14035)
  t865 = extract<23:16>(v14035)
  t866 = extract<15:8>(v14035)
  t867 = extract<63:56>(v14318)
  t868 = extract<55:48>(v14318)
  t869 = extract<47:40>(v14318)
  t870 = extract<39:32>(v14318)
  t871 = extract<31:24>(v14318)
  t872 = extract<23:16>(v14318)
  t873 = extract<15:8>(v14318)
  t874 = extract<63:56>(v14443)
  t875 = extract<55:48>(v14443)
  t876 = extract<47:40>(v14443)
  t877 = extract<39:32>(v14443)
  t878 = extract<31:24>(v14443)
  t879 = extract<23:16>(v14443)
  t880 = extract<15:8>(v14443)
  t881 = extract<63:56>(v14462)
  t882 = extract<55:48>(v14462)
  t883 = extract<47:40>(v14462)
  t884 = extract<39:32>(v14462)
  t885 = extract<31:24>(v14462)
  t886 = extract<23:16>(v14462)
  t887 = extract<15:8>(v14462)
  t888 = extract<63:56>(v14509)
  t889 = extract<55:48>(v14509)
  t890 = extract<47:40>(v14509)
  t891 = extract<39:32>(v14509)
  t892 = extract<31:24>(v14509)
  t893 = extract<23:16>(v14509)
  t894 = extract<15:8>(v14509)
  t895 = extract<63:56>(v14528)
  t896 = extract<55:48>(v14528)
  t897 = extract<47:40>(v14528)
  t898 = extract<39:32>(v14528)
  t899 = extract<31:24>(v14528)
  t900 = extract<23:16>(v14528)
  t901 = extract<15:8>(v14528)
  t902 = extract<63:56>(v14642)
  t903 = extract<55:48>(v14642)
  t904 = extract<47:40>(v14642)
  t905 = extract<39:32>(v14642)
  t906 = extract<31:24>(v14642)
  t907 = extract<23:16>(v14642)
  t908 = extract<15:8>(v14642)
  t909 = extract<63:56>(v14771)
  t910 = extract<55:48>(v14771)
  t911 = extract<47:40>(v14771)
  t912 = extract<39:32>(v14771)
  t913 = extract<31:24>(v14771)
  t914 = extract<23:16>(v14771)
  t915 = extract<15:8>(v14771)
  t916 = extract<63:56>(v14818)
  t917 = extract<55:48>(v14818)
  t918 = extract<47:40>(v14818)
  t919 = extract<39:32>(v14818)
  t920 = extract<31:24>(v14818)
  t921 = extract<23:16>(v14818)
  t922 = extract<15:8>(v14818)
  t923 = extract<63:56>(v14882)
  t924 = extract<55:48>(v14882)
  t925 = extract<47:40>(v14882)
  t926 = extract<39:32>(v14882)
  t927 = extract<31:24>(v14882)
  t928 = extract<23:16>(v14882)
  t929 = extract<15:8>(v14882)
  t930 = extract<63:56>(v14932)
  t931 = extract<55:48>(v14932)
  t932 = extract<47:40>(v14932)
  t933 = extract<39:32>(v14932)
  t934 = extract<31:24>(v14932)
  t935 = extract<23:16>(v14932)
  t936 = extract<15:8>(v14932)
  t937 = extract<63:56>(v14974)
  t938 = extract<55:48>(v14974)
  t939 = extract<47:40>(v14974)
  t940 = extract<39:32>(v14974)
  t941 = extract<31:24>(v14974)
  t942 = extract<23:16>(v14974)
  t943 = extract<15:8>(v14974)
  t944 = extract<63:56>(v14972)
  t945 = extract<55:48>(v14972)
  t946 = extract<47:40>(v14972)
  t947 = extract<39:32>(v14972)
  t948 = extract<31:24>(v14972)
  t949 = extract<23:16>(v14972)
  t950 = extract<15:8>(v14972)
  t951 = extract<63:56>(v15032)
  t952 = extract<55:48>(v15032)
  t953 = extract<47:40>(v15032)
  t954 = extract<39:32>(v15032)
  t955 = extract<31:24>(v15032)
  t956 = extract<23:16>(v15032)
  t957 = extract<15:8>(v15032)
  t958 = extract<63:56>(v15122)
  t959 = extract<55:48>(v15122)
  t960 = extract<47:40>(v15122)
  t961 = extract<39:32>(v15122)
  t962 = extract<31:24>(v15122)
  t963 = extract<23:16>(v15122)
  t964 = extract<15:8>(v15122)
  t965 = (((~(extract<7:0>(v12408)) | ((v12546 == 1) ? 0x1 : 0x0)) & ((v12745 == 1) ? 0x1 : 0x0)) & ((v12674 == 1) ? 0x1 : 0x0))
  t966 = zext<?>(v15207)
  t967 = (extract<31:0>(v15211) & v15208)
  t968 = extract<63:56>(v15251)
  t969 = extract<55:48>(v15251)
  t970 = extract<47:40>(v15251)
  t971 = extract<39:32>(v15251)
  t972 = extract<31:24>(v15251)
  t973 = extract<23:16>(v15251)
  t974 = extract<15:8>(v15251)
  t975 = extract<63:56>(v15330)
  t976 = extract<55:48>(v15330)
  t977 = extract<47:40>(v15330)
  t978 = extract<39:32>(v15330)
  t979 = extract<31:24>(v15330)
  t980 = extract<23:16>(v15330)
  t981 = extract<15:8>(v15330)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416d9362: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141960237: mov rbp, rsp
    rbp = v2770;

    // 0x141960241: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14196024c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141960258: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14196026d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141960279: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141960281: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14196029b: mov rdi, rcx
    rdi = v2878;

    // 0x1419602a5: mov rcx, rdx
    rcx = v2857;

    // 0x1419602a8: mov r9, rdx
    r9 = v2857;

    // 0x1419602cf: mov rbx, rdi
    rbx = v2880;

    // 0x1419602e5: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1419602f4: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141960303: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141960312: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141960321: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x141960330: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14196033f: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x14196034e: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141960387: imul rdx, r8
    rdx = t1;

    // 0x141960392: add rcx, rdx
    rcx = t2;

    // 0x1419603b8: mov r13, r9
    r13 = v2886;

    // 0x1419603bb: mov rcx, rax
    rcx = v3148;

    // 0x1419603dc: mov rdi, rcx
    rdi = v3178;

    // 0x1419603df: mov rbx, rcx
    rbx = v3178;

    // 0x1419603e2: xor rdi, r9
    rdi = v3180;

    // 0x1419603e9: mov rcx, rdi
    rcx = v3193;

    // 0x1419603f0: mov rdx, rdi
    rdx = v3193;

    // 0x141960407: mov r11, rbx
    r11 = v3184;

    // 0x14196040a: xor r11, r10
    r11 = v3229;

    // 0x141960411: mov rcx, r11
    rcx = v3240;

    // 0x141960418: mov rdi, r11
    rdi = v3240;

    // 0x14196043a: mov r10, rbx
    r10 = v3184;

    // 0x141960444: xor r10, r9
    r10 = v3291;

    // 0x14196044b: mov rcx, r10
    rcx = v3313;

    // 0x141960452: mov r11, r10
    r11 = v3313;

    // 0x141960469: mov r15, rcx
    r15 = v3344;

    // 0x141960497: or rcx, r15
    rcx = v3351;

    // 0x1419604a7: mov r10, rbx
    r10 = v3184;

    // 0x1419604aa: xor r10, r9
    r10 = v3429;

    // 0x1419604b1: mov rcx, r10
    rcx = v3440;

    // 0x1419604b8: mov r11, r10
    r11 = v3440;

    // 0x1419604bf: shr r11, cl
    r11 = v3455;

    // 0x1419604ee: imul r8, rcx
    r8 = v3170;

    // 0x141960515: mov r10, r13
    r10 = v3156;

    // 0x141960524: add rsi, rdx
    rsi = v3589;

    // 0x141960557: mov r8, rdi
    r8 = v3611;

    // 0x14196055a: xor r8, rsi
    r8 = v3652;

    // 0x141960561: mov rcx, r8
    rcx = v3663;

    // 0x141960568: mov rdx, r8
    rdx = v3663;

    // 0x141960594: mov rsi, rdi
    rsi = v3611;

    // 0x141960597: xor rsi, rax
    rsi = v3724;

    // 0x14196059e: mov rcx, rsi
    rcx = v3735;

    // 0x1419605a5: mov r8, rsi
    r8 = v3735;

    // 0x1419605ac: shr r8, cl
    r8 = v3750;

    // 0x1419605d0: mov r9, rdi
    r9 = v3611;

    // 0x1419605d3: xor r9, r8
    r9 = v3791;

    // 0x1419605da: mov rcx, r9
    rcx = v3802;

    // 0x1419605e1: mov rsi, r9
    rsi = v3802;

    // 0x1419605ff: mov r9, rdi
    r9 = v3611;

    // 0x141960602: xor r9, r8
    r9 = v3849;

    // 0x141960609: mov rcx, r9
    rcx = v3860;

    // 0x141960610: mov rbx, r9
    rbx = v3860;

    // 0x14196065d: mov rsi, rdi
    rsi = v3611;

    // 0x141960660: xor rsi, rdx
    rsi = v3964;

    // 0x141960667: mov rcx, rsi
    rcx = v3975;

    // 0x14196066e: mov rax, rsi
    rax = v3975;

    // 0x141960689: mov rbx, rdi
    rbx = v3611;

    // 0x14196068c: xor rbx, rsi
    rbx = v4015;

    // 0x141960693: mov rcx, rbx
    rcx = v4026;

    // 0x14196069a: mov rdx, rbx
    rdx = v4026;

    // 0x1419606b8: mov r15, rdi
    r15 = v3611;

    // 0x1419606bb: xor r15, rbx
    r15 = v4073;

    // 0x1419606c2: mov rcx, r15
    rcx = v4084;

    // 0x1419606c9: mov r13, r15
    r13 = v4084;

    // 0x1419606e0: mov r8, rcx
    r8 = v4115;

    // 0x141960711: mov r15, rdi
    r15 = v3611;

    // 0x141960714: xor r15, rdx
    r15 = v4182;

    // 0x14196071b: mov rcx, r15
    rcx = v4193;

    // 0x141960722: mov r13, r15
    r13 = v4193;

    // 0x14196077c: mov r15, rdi
    r15 = v3611;

    // 0x14196077f: xor r15, r14
    r15 = v4312;

    // 0x141960786: mov rcx, r15
    rcx = v4323;

    // 0x14196078d: mov rax, r15
    rax = v4323;

    // 0x1419607b5: mov r14, rdi
    r14 = v3611;

    // 0x1419607b8: xor r14, rbx
    r14 = v4373;

    // 0x1419607bf: mov rcx, r14
    rcx = v4384;

    // 0x1419607c6: mov r10, r14
    r10 = v4384;

    // 0x1419607f1: mov r14, rdi
    r14 = v3611;

    // 0x1419607f4: xor r14, rax
    r14 = v4440;

    // 0x1419607fb: mov rcx, r14
    rcx = v4451;

    // 0x141960802: mov r13, r14
    r13 = v4451;

    // 0x141960827: or rdx, qword ptr [rbp - 0x38]
    rdx = v4267;

    // 0x141960832: mov r14, rdx
    r14 = v4518;

    // 0x141960835: mov r8, qword ptr [rbp - 0x70]
    r8 = v3694;

    // 0x141960839: imul r14, r8
    r14 = v4538;

    // 0x141960856: mov r12, rdi
    r12 = v3611;

    // 0x141960859: xor r12, rbx
    r12 = v4560;

    // 0x141960860: mov rcx, r12
    rcx = v4582;

    // 0x141960867: mov r13, r12
    r13 = v4582;

    // 0x141960897: mov r13, rdi
    r13 = v3611;

    // 0x14196089a: xor r13, r12
    r13 = v4648;

    // 0x1419608a1: mov rcx, r13
    rcx = v4659;

    // 0x1419608a8: mov rbx, r13
    rbx = v4659;

    // 0x1419608c5: mov r13, rdi
    r13 = v3611;

    // 0x1419608c8: xor r13, r12
    r13 = v4706;

    // 0x1419608cf: mov rcx, r13
    rcx = v4717;

    // 0x1419608d6: mov r10, r13
    r10 = v4717;

    // 0x141960901: mov rax, rdi
    rax = v3611;

    // 0x14196090b: xor rax, rbx
    rax = v4773;

    // 0x141960912: mov rcx, rax
    rcx = v4795;

    // 0x141960919: mov r13, rax
    r13 = v4795;

    // 0x14196094c: xor rdi, rax
    rdi = v4867;

    // 0x141960953: mov rcx, rdi
    rcx = v4876;

    // 0x14196095a: mov r13, rdi
    r13 = v4876;

    // 0x141960989: mov r15, rdx
    r15 = v4688;

    // 0x141960997: add rax, r8
    rax = v4538;

    // 0x14196099d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3615;

    // 0x1419609a8: mov rdi, qword ptr [rbp - 8]
    rdi = v2880;

    // 0x1419609b0: add rcx, rax
    rcx = v5005;

    // 0x1419609c1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2859;

    // 0x141960a06: add rbx, r9
    rbx = v5095;

    // 0x141960a21: add r13, rbx
    r13 = v5125;

    // 0x141960a3a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4169;

    // 0x141960a42: mov r14, rcx
    r14 = v5195;

    // 0x141960a4f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3184;

    // 0x141960a56: xor rdx, rax
    rdx = v5204;

    // 0x141960a5d: mov rcx, rdx
    rcx = v5215;

    // 0x141960a64: mov rsi, rdx
    rsi = v5215;

    // 0x141960a86: mov rbx, rax
    rbx = v5264;

    // 0x141960a97: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2996;

    // 0x141960a9e: mov rdi, r9
    rdi = v5287;

    // 0x141960aa1: xor rdi, rdx
    rdi = v5285;

    // 0x141960aa8: mov rcx, rdi
    rcx = v5298;

    // 0x141960aaf: mov rsi, rdi
    rsi = v5298;

    // 0x141960ac3: mov r8, r9
    r8 = v5287;

    // 0x141960ac6: mov r12, r9
    r12 = v5287;

    // 0x141960ac9: xor r8, rax
    r8 = v5327;

    // 0x141960ad0: mov rcx, r8
    rcx = v5340;

    // 0x141960ad7: mov r11, r8
    r11 = v5340;

    // 0x141960ade: shr r11, cl
    r11 = v5355;

    // 0x141960b09: mov rdx, r12
    rdx = v5331;

    // 0x141960b0c: xor rdx, rax
    rdx = v5407;

    // 0x141960b13: mov rcx, rdx
    rcx = v5418;

    // 0x141960b1a: mov rdi, rdx
    rdi = v5418;

    // 0x141960b45: mov rdi, r14
    rdi = v5202;

    // 0x141960b4c: mov r15, r14
    r15 = v5202;

    // 0x141960b73: mov r8, rcx
    r8 = v5507;

    // 0x141960b8f: mov r9, r12
    r9 = v5331;

    // 0x141960b92: xor r9, rax
    r9 = v5540;

    // 0x141960b99: mov rcx, r9
    rcx = v5551;

    // 0x141960ba0: mov r11, r9
    r11 = v5551;

    // 0x141960bc6: mov r11, rcx
    r11 = v5615;

    // 0x141960bd3: mov r9, r12
    r9 = v5331;

    // 0x141960bd6: xor r9, rax
    r9 = v5619;

    // 0x141960bdd: mov rcx, r9
    rcx = v5630;

    // 0x141960be4: mov rdi, r9
    rdi = v5630;

    // 0x141960c03: sub r14, r8
    r14 = v5501;

    // 0x141960c13: add r9, r14
    r9 = v5716;

    // 0x141960c1a: mov rax, r14
    rax = v5706;

    // 0x141960c1d: sub rax, r9
    rax = v5736;

    // 0x141960c2a: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3611;

    // 0x141960c31: mov r11, rdi
    r11 = v5748;

    // 0x141960c34: xor r11, rsi
    r11 = v5746;

    // 0x141960c3b: mov rcx, r11
    rcx = v5759;

    // 0x141960c42: mov rdx, r11
    rdx = v5759;

    // 0x141960c56: add rcx, rax
    rcx = v5788;

    // 0x141960c63: mov rax, qword ptr [rbp - 0x10]
    rax = v2859;

    // 0x141960c67: mov r12, qword ptr [rbp - 8]
    r12 = v2880;

    // 0x141960c76: add rdx, r14
    rdx = v5809;

    // 0x141960c79: sub rdx, r9
    rdx = v5842;

    // 0x141960c7c: sub rdx, rcx
    rdx = v5850;

    // 0x141960c7f: mov r11, rcx
    r11 = v5838;

    // 0x141960c93: mov rsi, rdi
    rsi = v5748;

    // 0x141960c96: xor rsi, rax
    rsi = v5879;

    // 0x141960c9d: mov rcx, rsi
    rcx = v5890;

    // 0x141960ca4: mov r10, rsi
    r10 = v5890;

    // 0x141960cc6: mov rax, qword ptr [rbp - 0x50]
    rax = v4937;

    // 0x141960cd9: add r10, r14
    r10 = v5940;

    // 0x141960cdc: sub r10, r9
    r10 = v5982;

    // 0x141960cdf: sub r10, r11
    r10 = v5990;

    // 0x141960ce2: sub r10, rcx
    r10 = v5998;

    // 0x141960cfc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3124;

    // 0x141960d00: mov rdx, rdi
    rdx = v6026;

    // 0x141960d0a: mov rcx, rdx
    rcx = v6037;

    // 0x141960d11: mov r11, rdx
    r11 = v6037;

    // 0x141960d25: mov rbx, rdi
    rbx = v6026;

    // 0x141960d2f: mov rcx, rbx
    rcx = v6077;

    // 0x141960d36: mov r10, rbx
    r10 = v6077;

    // 0x141960d4e: mov rax, qword ptr [rbp - 0x48]
    rax = v4688;

    // 0x141960d86: mov rdx, rdi
    rdx = v6026;

    // 0x141960d90: mov rcx, rdx
    rcx = v6207;

    // 0x141960d97: mov rsi, rdx
    rsi = v6207;

    // 0x141960d9e: shr rsi, cl
    rsi = v6222;

    // 0x141960dc7: mov rsi, rdi
    rsi = v6026;

    // 0x141960dd1: mov rcx, rsi
    rcx = v6284;

    // 0x141960dd8: mov r10, rsi
    r10 = v6284;

    // 0x141960dec: mov r8, qword ptr [rbp - 0x28]
    r8 = v5019;

    // 0x141960e15: mov r12, rcx
    r12 = v6360;

    // 0x141960e18: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2818;

    // 0x141960e1c: mov rdx, rsi
    rdx = v6369;

    // 0x141960e1f: and rdx, 0xffffffffffffff00
    rdx = t3;

    // 0x141960e26: mov r10, rdi
    r10 = v6026;

    // 0x141960e29: or rdx, rdi
    rdx = t4;

    // 0x141960e36: imul rax, rdx
    rax = t5;

    // 0x141960e3a: sub rax, rsi
    rax = t6;

    // 0x141960e3d: mov r8, qword ptr [rbp - 0x20]
    r8 = v5820;

    // 0x141960e45: add rax, rsi
    rax = v6369;

    // 0x141960e48: and esi, 0xffffff00
    rsi = t7;

    // 0x141960e4e: or esi, r10d
    rsi = t8;

    // 0x141960e62: mov rcx, r10
    rcx = v6442;

    // 0x141960e69: mov r13, r10
    r13 = v6442;

    // 0x141960e84: add r14, r13
    r14 = v6489;

    // 0x141960e87: sub r14, r9
    r14 = v6507;

    // 0x141960e8a: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5838;

    // 0x141960e91: sub r14, r11
    r14 = v6515;

    // 0x141960e94: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5967;

    // 0x141960e98: sub r14, rdi
    r14 = v6525;

    // 0x141960e9b: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6148;

    // 0x141960ea2: sub r14, r10
    r14 = v6535;

    // 0x141960eb2: add r15, qword ptr [rbp - 0xd0]
    r15 = v2792;

    // 0x141960eb9: add r15, qword ptr [rbp - 0xe8]
    r15 = v6563;

    // 0x141960ec0: add r15, r9
    r15 = v6571;

    // 0x141960ec3: add r15, r11
    r15 = v6579;

    // 0x141960ec6: add r15, rdi
    r15 = v6587;

    // 0x141960ec9: add r15, r10
    r15 = v6595;

    // 0x141960edd: add rdi, rcx
    rdi = v6613;

    // 0x141960ef2: mov r14, qword ptr [rbp - 0x40]
    r14 = v3156;

    // 0x141960f1d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2805;

    // 0x141960f24: imul r11, rbx
    r11 = t9;

    // 0x141960f28: add r11, r15
    r11 = t10;

    // 0x141960f2b: imul r11, qword ptr [rbp - 0xa8]
    r11 = v6691;

    // 0x141960f33: mov r9, qword ptr [rbp - 0x30]
    r9 = v5659;

    // 0x141960f37: or r9, r8
    r9 = v6403;

    // 0x141960f3a: mov rcx, r15
    rcx = v6665;

    // 0x141960f3d: sub rcx, r11
    rcx = t11;

    // 0x141960f40: add rbx, rcx
    rbx = t12;

    // 0x141960f51: imul rdi, rsi
    rdi = t13;

    // 0x141960f55: add rsi, rcx
    rsi = t14;

    // 0x141960f58: sub rsi, rbx
    rsi = v6740;

    // 0x141960f5b: add rdi, rcx
    rdi = t15;

    // 0x141960f5e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2831;

    // 0x141960f65: add rcx, r8
    rcx = t16;

    // 0x141960f68: sub rcx, rbx
    rcx = v6766;

    // 0x141960f6b: sub rdi, rbx
    rdi = v6756;

    // 0x141960f6e: add r11, r10
    r11 = t17;

    // 0x141960f71: add r11, rbx
    r11 = v6790;

    // 0x141960f74: mov r8, qword ptr [rbp - 0x50]
    r8 = v5949;

    // 0x141960f7c: sub rcx, rsi
    rcx = v6774;

    // 0x141960f7f: sub rdi, rsi
    rdi = v6782;

    // 0x141960f82: add r11, rsi
    r11 = v6798;

    // 0x141960f85: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6130;

    // 0x141960f8d: sub rdi, rcx
    rdi = v6820;

    // 0x141960f90: add r11, rcx
    r11 = v6828;

    // 0x141960f97: add r11, rdi
    r11 = v6850;

    // 0x141960f9a: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3009;

    // 0x141960fa1: sub r13, rax
    r13 = t18;

    // 0x141960fa4: mov rcx, r8
    rcx = v6806;

    // 0x141960fa7: mov rdi, r8
    rdi = v6806;

    // 0x141960fae: sub rdx, rax
    rdx = t19;

    // 0x141960fb1: add rax, rcx
    rax = v6409;

    // 0x141960fb4: sub rdx, rcx
    rdx = v6888;

    // 0x141960fb7: sub r13, rcx
    r13 = v6872;

    // 0x141960fbe: add rax, rdx
    rax = v6896;

    // 0x141960fc1: sub r13, rdx
    r13 = v6912;

    // 0x141960fc4: mov rdx, r12
    rdx = v6471;

    // 0x141960fcb: add r13, rax
    r13 = v6924;

    // 0x141960fce: mov rax, qword ptr [rbp - 0x38]
    rax = v3511;

    // 0x141960fd2: or rax, r9
    rax = v6954;

    // 0x141960fe0: mov r8, qword ptr [rbp - 0x118]
    r8 = v2844;

    // 0x141960fe7: add r15, r8
    r15 = t20;

    // 0x141960fea: mov rbx, rsi
    rbx = v6836;

    // 0x141960fed: mov r12, rsi
    r12 = v6836;

    // 0x141960ff0: or rbx, rdi
    rbx = v6882;

    // 0x141960ff7: mov rsi, rdi
    rsi = v6882;

    // 0x141960ffa: mov rdi, rbx
    rdi = v6995;

    // 0x141960ffd: or rdi, rdx
    rdi = v6940;

    // 0x141961000: mov rbx, rdx
    rbx = v6940;

    // 0x141961003: mov rcx, rdi
    rcx = v7017;

    // 0x14196100a: or rcx, rax
    rcx = v6963;

    // 0x14196100d: imul rcx, r15
    rcx = v6983;

    // 0x141961011: add rcx, r10
    rcx = t21;

    // 0x141961018: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3489;

    // 0x14196101f: or rcx, qword ptr [rbp - 0x100]
    rcx = v3344;

    // 0x141961028: or rcx, qword ptr [rbp - 0x108]
    rcx = v3395;

    // 0x141961032: mov r10, qword ptr [rbp - 0x58]
    r10 = v5202;

    // 0x141961039: or r9, rdi
    r9 = v7017;

    // 0x14196103c: or r9, rax
    r9 = v7096;

    // 0x141961057: add rcx, rax
    rcx = v7123;

    // 0x141961062: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3022;

    // 0x141961069: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2983;

    // 0x141961070: sub rdx, rcx
    rdx = t22;

    // 0x141961073: mov rax, rsi
    rax = v7013;

    // 0x14196107a: sub r8, rcx
    r8 = t23;

    // 0x14196107d: add rcx, rax
    rcx = v7150;

    // 0x141961080: sub r8, rax
    r8 = v7166;

    // 0x141961083: sub rdx, rax
    rdx = v7152;

    // 0x14196108a: add rcx, r8
    rcx = v7174;

    // 0x14196108d: sub rdx, r8
    rdx = v7190;

    // 0x141961098: add rdx, rcx
    rdx = v7202;

    // 0x1419610a2: mov r14, qword ptr [rbp - 0x98]
    r14 = v3611;

    // 0x1419610b7: mov rsi, r10
    rsi = v7254;

    // 0x1419610f4: add rsi, r14
    rsi = v7290;

    // 0x1419610f7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2996;

    // 0x1419610fe: mov r14, rdi
    r14 = v7302;

    // 0x14196110c: add r14, rcx
    r14 = v7268;

    // 0x14196110f: add rcx, rdi
    rcx = v7302;

    // 0x141961112: add r14, r12
    r14 = v7317;

    // 0x141961115: mov r10, qword ptr [rbp - 0x38]
    r10 = v3511;

    // 0x14196111d: sub r12, r14
    r12 = v7317;

    // 0x141961120: add rcx, r12
    rcx = v7351;

    // 0x141961123: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5659;

    // 0x14196112b: add rax, r12
    rax = v7351;

    // 0x14196112e: sub rax, rcx
    rax = v7373;

    // 0x141961131: mov r15, qword ptr [rbp - 0x20]
    r15 = v5820;

    // 0x141961139: add rdx, r12
    rdx = v7351;

    // 0x14196113c: sub rdx, rcx
    rdx = v7395;

    // 0x14196113f: sub rdx, rax
    rdx = v7403;

    // 0x141961147: add r9, r12
    r9 = v7351;

    // 0x14196114a: add r14, rsi
    r14 = v7294;

    // 0x14196114d: sub r9, rcx
    r9 = v7423;

    // 0x141961150: add r14, rcx
    r14 = v7369;

    // 0x141961153: sub r9, rax
    r9 = v7439;

    // 0x141961156: add r14, rax
    r14 = v7391;

    // 0x141961159: sub r9, rdx
    r9 = v7455;

    // 0x14196115c: add r14, rdx
    r14 = v7419;

    // 0x141961169: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3184;

    // 0x141961170: mov rsi, r8
    rsi = v7489;

    // 0x141961173: xor rsi, rdx
    rsi = v7487;

    // 0x14196117a: mov rcx, rsi
    rcx = v7500;

    // 0x141961181: mov rax, rsi
    rax = v7500;

    // 0x141961188: shr rax, cl
    rax = v7515;

    // 0x14196118f: add r14, r9
    r14 = v7529;

    // 0x1419611a3: xor r8, rdx
    r8 = v7552;

    // 0x1419611aa: mov rcx, r8
    rcx = v7561;

    // 0x1419611b1: mov rsi, r8
    rsi = v7561;

    // 0x1419611ea: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2859;

    // 0x1419611f1: mov r9, qword ptr [rbp - 0x120]
    r9 = v3035;

    // 0x1419611f8: sub r9, rax
    r9 = t24;

    // 0x141961205: add r9, r12
    r9 = t25;

    // 0x141961208: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5202;

    // 0x141961210: add rax, rdx
    rax = v7627;

    // 0x141961213: mov r8, rdx
    r8 = v7656;

    // 0x14196122a: add r8, rdx
    r8 = v7688;

    // 0x14196122d: sub r9, r8
    r9 = v7646;

    // 0x141961244: sub rsi, rdx
    rsi = v7721;

    // 0x141961247: sub rsi, r9
    rsi = v7729;

    // 0x14196125b: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3097;

    // 0x141961262: sub rsi, rax
    rsi = t26;

    // 0x141961265: sub rsi, rdx
    rsi = v7761;

    // 0x141961268: sub rsi, r9
    rsi = v7769;

    // 0x14196126b: sub rsi, r8
    rsi = v7777;

    // 0x14196126e: add rsi, r12
    rsi = t27;

    // 0x141961276: add rdx, rax
    rdx = v7660;

    // 0x141961279: add rdx, r9
    rdx = v7805;

    // 0x14196127c: add rdx, r8
    rdx = v7813;

    // 0x14196128c: add rcx, rsi
    rcx = v7801;

    // 0x141961299: mov r9, qword ptr [rbp - 0x130]
    r9 = v2957;

    // 0x1419612a0: mov rdx, r9
    rdx = v7849;

    // 0x1419612a3: and rdx, rax
    rdx = t28;

    // 0x1419612a6: add rdx, rdx
    rdx = t29;

    // 0x1419612a9: add rax, r9
    rax = t30;

    // 0x1419612ac: mov rsi, rax
    rsi = v7868;

    // 0x1419612af: sub rax, rdx
    rax = t31;

    // 0x1419612bc: mov r8, r9
    r8 = v7849;

    // 0x1419612bf: and r8, rdx
    r8 = t32;

    // 0x1419612c2: and rsi, rdx
    rsi = t33;

    // 0x1419612c5: and rax, rdx
    rax = t34;

    // 0x1419612c8: mov rdx, r9
    rdx = v7849;

    // 0x1419612cb: shr rdx, 0x2a
    rdx = t35;

    // 0x1419612cf: shr r9, 0x29
    r9 = t36;

    // 0x1419612d3: and r9d, 0x1e90a8
    r9 = t37;

    // 0x1419612da: mov r10, r9
    r10 = v7928;

    // 0x1419612e3: seta r9b
    r9 = t38;

    // 0x1419612e7: or r9d, r10d
    r9 = t39;

    // 0x1419612ed: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x1419612f4: mov rdi, qword ptr [rbp - 8]
    rdi = v6625;

    // 0x141961306: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7050;

    // 0x14196130f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7133;

    // 0x14196131b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7233;

    // 0x14196133a: adc edx, 0
    rdx = t40;

    // 0x14196133d: sub edx, r9d
    rdx = t41;

    // 0x141961340: add edx, 0xf4854
    rdx = t42;

    // 0x141961346: shl rdx, 0x2a
    rdx = t43;

    // 0x14196134a: or rdx, rax
    rdx = t44;

    // 0x14196134d: mov r9, qword ptr [rbp - 0x138]
    r9 = v3048;

    // 0x141961354: sub r9, rdx
    r9 = t45;

    // 0x141961357: imul r9, qword ptr [rbp - 0x88]
    r9 = v8111;

    // 0x14196135f: add r9, rdx
    r9 = t46;

    // 0x141961374: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4518;

    // 0x14196137b: imul rcx, rbx
    rcx = v8135;

    // 0x14196138d: imul rbx, rax
    rbx = v8160;

    // 0x141961391: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2831;

    // 0x141961398: sub rdi, r9
    rdi = t47;

    // 0x1419613a8: mov r15, qword ptr [rbp - 0x30]
    r15 = v5659;

    // 0x1419613b0: sub rbx, r10
    rbx = v8162;

    // 0x1419613c0: mov r14, qword ptr [rbp - 0x20]
    r14 = v5820;

    // 0x1419613c8: sub rbx, rcx
    rbx = v8192;

    // 0x1419613d8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5949;

    // 0x1419613e4: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3009;

    // 0x1419613eb: sub r8, r9
    r8 = t48;

    // 0x1419613ee: sub r8, rsi
    r8 = v8246;

    // 0x1419613f1: sub rdi, rsi
    rdi = v8168;

    // 0x1419613f4: add rsi, r9
    rsi = v8123;

    // 0x1419613f7: mov r13, qword ptr [rbp - 0x48]
    r13 = v6130;

    // 0x1419613ff: sub rdi, r8
    rdi = v8262;

    // 0x141961402: add rsi, r8
    rsi = v8270;

    // 0x141961405: mov rax, qword ptr [rbp - 0x68]
    rax = v7024;

    // 0x14196140d: add rsi, rdi
    rsi = v8292;

    // 0x141961418: mov r9, qword ptr [rbp - 0x78]
    r9 = v5264;

    // 0x141961421: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2792;

    // 0x141961428: lea rsi, [r11 + r9]
    rsi = v8331;

    // 0x14196143d: add r9, rdi
    r9 = v8345;

    // 0x14196144a: sub r8, r9
    r8 = v8357;

    // 0x141961451: mov r15, qword ptr [rbp - 0x28]
    r15 = v6489;

    // 0x141961455: sub r15, r9
    r15 = v8371;

    // 0x141961458: sub r15, r8
    r15 = v8373;

    // 0x141961468: add rdi, rsi
    rdi = v8333;

    // 0x14196146b: add rdi, r8
    rdi = v8399;

    // 0x14196147f: add rsi, r9
    rsi = v8417;

    // 0x1419614a3: sub rbx, rdx
    rbx = v8216;

    // 0x1419614b7: sub rbx, rsi
    rbx = v8477;

    // 0x1419614cb: mov r8, qword ptr [rbp - 0x10]
    r8 = v8145;

    // 0x1419614d6: add r8, r10
    r8 = v8523;

    // 0x1419614d9: add r8, rcx
    r8 = v8531;

    // 0x1419614dc: add r8, rdx
    r8 = v8539;

    // 0x1419614df: add r8, rsi
    r8 = v8547;

    // 0x1419614e2: add r8, rdi
    r8 = v8555;

    // 0x1419614fd: pop rbp
    rbp = v2057;

    // 0x142840653: mov rbp, rsp
    rbp = v8602;

    // 0x142840664: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v8020;

    // 0x142840673: mov r8, qword ptr [r12 + 0x198]
    r8 = v8429;

    // 0x142840692: mov r10, rsi
    r10 = v8678;

    // 0x1428406b2: mov rdx, rax
    rdx = v8691;

    // 0x1428406da: mov rdi, rax
    rdi = v8691;

    // 0x14284070a: add r9, rsi
    r9 = v8823;

    // 0x14284072b: imul r9, r10
    r9 = v8831;

    // 0x14284074a: mov r9, rsi
    r9 = v8912;

    // 0x142840771: add rbx, r9
    rbx = v8975;

    // 0x142840774: imul rbx, r10
    rbx = v8983;

    // 0x142840793: mov r9, rsi
    r9 = v9034;

    // 0x1428407ba: add rbx, r9
    rbx = v9097;

    // 0x1428407bd: imul rbx, r10
    rbx = v9105;

    // 0x1428407dc: mov r9, rsi
    r9 = v9156;

    // 0x142840803: add rbx, r9
    rbx = v9219;

    // 0x142840806: imul rbx, r10
    rbx = v9227;

    // 0x142840846: add r9, rsi
    r9 = v9334;

    // 0x142840849: imul r9, r10
    r9 = v9342;

    // 0x14284086b: mov r9, rsi
    r9 = v9393;

    // 0x142840892: add rbx, r9
    rbx = v9456;

    // 0x142840895: imul rbx, r10
    rbx = v9464;

    // 0x1428408d8: add r13, rsi
    r13 = v9573;

    // 0x1428408db: imul r13, r10
    r13 = v9581;

    // 0x1428408df: mov r8, r10
    r8 = v8680;

    // 0x14284091a: add r15, rsi
    r15 = v9681;

    // 0x142840923: imul r15, r8
    r15 = v9689;

    // 0x142840950: add rbx, rax
    rbx = v9790;

    // 0x142840953: mov r12, qword ptr [rbp - 0xa0]
    r12 = v7970;

    // 0x14284095a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v8306;

    // 0x14284096c: mov r11, rsi
    r11 = v9808;

    // 0x14284096f: xor r11, rdi
    r11 = t49;

    // 0x142840972: imul r11, rdi
    r11 = t50;

    // 0x142840976: mov rcx, r11
    rcx = v9821;

    // 0x142840979: shr rcx, 0x3c
    rcx = t51;

    // 0x14284097d: mov r9, r11
    r9 = v9821;

    // 0x142840980: shr r9, 0x20
    r9 = t52;

    // 0x142840984: shr r9, cl
    r9 = t53;

    // 0x142840991: mov rdx, rsi
    rdx = v9808;

    // 0x142840994: xor rdx, r14
    rdx = t54;

    // 0x142840997: imul rdx, r14
    rdx = t55;

    // 0x14284099b: mov rcx, rdx
    rcx = v9861;

    // 0x14284099e: shr rcx, 0x3c
    rcx = t56;

    // 0x1428409a2: mov rax, rdx
    rax = v9861;

    // 0x1428409a5: shr rax, 0x20
    rax = t57;

    // 0x1428409a9: shr rax, cl
    rax = t58;

    // 0x1428409ac: xor r9, r11
    r9 = t59;

    // 0x1428409af: imul r9, rdi
    r9 = t60;

    // 0x1428409b3: xor rax, rdx
    rax = t61;

    // 0x1428409b6: imul rax, r14
    rax = t62;

    // 0x1428409ba: xor r9, rax
    r9 = t63;

    // 0x1428409c7: add rdi, r9
    rdi = t64;

    // 0x1428409d4: mov r9, rsi
    r9 = v9808;

    // 0x1428409d7: xor r9, rdx
    r9 = t65;

    // 0x1428409da: imul r9, rdx
    r9 = t66;

    // 0x1428409de: mov rcx, r9
    rcx = v9940;

    // 0x1428409e1: shr rcx, 0x3c
    rcx = t67;

    // 0x1428409e5: mov r11, r9
    r11 = v9940;

    // 0x1428409e8: shr r11, 0x20
    r11 = t68;

    // 0x1428409ec: shr r11, cl
    r11 = t69;

    // 0x1428409ef: xor r11, r9
    r11 = t70;

    // 0x1428409f2: imul r11, rdx
    r11 = t71;

    // 0x1428409f6: xor r11, rax
    r11 = t72;

    // 0x142840a03: xor rdx, r11
    rdx = t73;

    // 0x142840a10: mov r11, rsi
    r11 = v9808;

    // 0x142840a13: xor r11, r9
    r11 = t74;

    // 0x142840a16: imul r11, r9
    r11 = t75;

    // 0x142840a1a: mov rcx, r11
    rcx = v10007;

    // 0x142840a1d: shr rcx, 0x3c
    rcx = t76;

    // 0x142840a21: mov r14, r11
    r14 = v10007;

    // 0x142840a24: shr r14, 0x20
    r14 = t77;

    // 0x142840a28: shr r14, cl
    r14 = t78;

    // 0x142840a2b: xor r14, r11
    r14 = t79;

    // 0x142840a2e: imul r14, r9
    r14 = t80;

    // 0x142840a32: xor r14, rax
    r14 = t81;

    // 0x142840a3f: xor rcx, r14
    rcx = t82;

    // 0x142840a42: imul rbx, r8
    rbx = v9798;

    // 0x142840a49: or rcx, rdx
    rcx = t83;

    // 0x142840a4c: sete r11b
    r11 = t84;

    // 0x142840a5a: xor rsi, rdx
    rsi = t85;

    // 0x142840a5d: imul rsi, rdx
    rsi = t86;

    // 0x142840a61: mov rcx, rsi
    rcx = v10092;

    // 0x142840a64: shr rcx, 0x3c
    rcx = t87;

    // 0x142840a68: mov r14, rsi
    r14 = v10092;

    // 0x142840a6b: shr r14, 0x20
    r14 = t88;

    // 0x142840a6f: shr r14, cl
    r14 = t89;

    // 0x142840a72: xor r14, rsi
    r14 = t90;

    // 0x142840a75: imul r14, rdx
    r14 = t91;

    // 0x142840a79: xor r14, rax
    r14 = t92;

    // 0x142840a8e: sete al
    rax = t93;

    // 0x142840a91: and eax, r11d
    rax = t94;

    // 0x142840a94: imul rax, rdi
    rax = t95;

    // 0x142840a98: mov rsi, rax
    rsi = v10161;

    // 0x142840a9f: mov rax, qword ptr [r12 + 0xf0]
    rax = v7533;

    // 0x142840ac6: mov r14, r10
    r14 = v10193;

    // 0x142840ac9: xor r14, r11
    r14 = v10197;

    // 0x142840ad0: mov rcx, r14
    rcx = v10208;

    // 0x142840ad7: mov rdi, r14
    rdi = v10208;

    // 0x142840aeb: mov rdx, r10
    rdx = v10193;

    // 0x142840aee: xor rdx, r9
    rdx = v10237;

    // 0x142840af5: mov rcx, rdx
    rcx = v10248;

    // 0x142840afc: mov r8, rdx
    r8 = v10248;

    // 0x142840b03: shr r8, cl
    r8 = v10263;

    // 0x142840b2e: mov rdi, r10
    rdi = v10193;

    // 0x142840b31: xor rdi, rdx
    rdi = v10315;

    // 0x142840b38: mov rcx, rdi
    rcx = v10326;

    // 0x142840b3f: mov r9, rdi
    r9 = v10326;

    // 0x142840b60: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8648;

    // 0x142840b64: mov rax, qword ptr [rbp - 0x38]
    rax = v9593;

    // 0x142840b74: sub rdx, rsi
    rdx = t96;

    // 0x142840b77: imul rdx, rdi
    rdx = v10395;

    // 0x142840b90: mov rsi, r10
    rsi = v10193;

    // 0x142840b93: xor rsi, r11
    rsi = v10429;

    // 0x142840b9a: mov rcx, rsi
    rcx = v10440;

    // 0x142840ba1: mov r9, rsi
    r9 = v10440;

    // 0x142840bab: mov rcx, qword ptr [r12]
    rcx = v7972;

    // 0x142840bb3: mov rcx, qword ptr [r12 + 8]
    rcx = v6862;

    // 0x142840bc5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v8007;

    // 0x142840bce: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142840bda: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142840be9: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142840bf5: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7839;

    // 0x142840c01: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142840c10: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142840c1f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8850;

    // 0x142840c23: mov r14, qword ptr [rbp - 0x28]
    r14 = v8869;

    // 0x142840c4c: mov rcx, rdx
    rcx = v10603;

    // 0x142840c4f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8991;

    // 0x142840c5b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9113;

    // 0x142840c63: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9235;

    // 0x142840c72: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9350;

    // 0x142840c7d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9472;

    // 0x142840cb4: xor r10, rax
    r10 = v10736;

    // 0x142840cbb: mov rcx, r10
    rcx = v10745;

    // 0x142840cc2: mov rdx, r10
    rdx = v10745;

    // 0x142840ce3: mov r10, qword ptr [rbp - 0x68]
    r10 = v10161;

    // 0x142840ce7: sub rdx, r10
    rdx = t97;

    // 0x142840cea: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10403;

    // 0x142840cee: sub rdx, rcx
    rdx = t98;

    // 0x142840cfb: add r8, rdx
    r8 = t99;

    // 0x142840cfe: mov r14, qword ptr [rbp - 0x40]
    r14 = v10469;

    // 0x142840d02: add rcx, r14
    rcx = t100;

    // 0x142840d05: add rcx, r10
    rcx = t101;

    // 0x142840d12: add rax, rcx
    rax = t102;

    // 0x142840d15: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10718;

    // 0x142840d1d: add rax, r8
    rax = v10852;

    // 0x142840d20: or rdi, rcx
    rdi = v10386;

    // 0x142840d2d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10482;

    // 0x142840d31: imul rdx, rcx
    rdx = t103;

    // 0x142840d35: imul rdx, rdi
    rdx = v10885;

    // 0x142840d39: add rdx, rcx
    rdx = t104;

    // 0x142840d45: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10495;

    // 0x142840d4c: imul rsi, rdi
    rsi = v10925;

    // 0x142840d58: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10508;

    // 0x142840d5c: sub r15, rcx
    r15 = t105;

    // 0x142840d5f: imul r15, rdi
    r15 = v10958;

    // 0x142840d63: add r15, rcx
    r15 = t106;

    // 0x142840d6b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10521;

    // 0x142840d6f: sub r9, rcx
    r9 = t107;

    // 0x142840d72: imul r9, rdi
    r9 = v10991;

    // 0x142840d76: add r9, rcx
    r9 = t108;

    // 0x142840d81: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8635;

    // 0x142840d96: imul rsi, rdi
    rsi = v11026;

    // 0x142840da5: mov r8, qword ptr [rbp - 0x78]
    r8 = v10560;

    // 0x142840db0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v10178;

    // 0x142840db7: sub rdx, rsi
    rdx = v11055;

    // 0x142840dbe: add rdx, rsi
    rdx = v11059;

    // 0x142840dc9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10547;

    // 0x142840dcd: sub r13, rdx
    r13 = t109;

    // 0x142840dd0: imul r13, rdi
    r13 = v11094;

    // 0x142840dd4: add r13, rdx
    r13 = t110;

    // 0x142840ddf: sub r11, r8
    r11 = v10670;

    // 0x142840de6: add r11, r8
    r11 = v11053;

    // 0x142840df1: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10573;

    // 0x142840df8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10655;

    // 0x142840dfc: sub rsi, rdx
    rsi = t111;

    // 0x142840dff: imul rsi, rdi
    rsi = v11160;

    // 0x142840e03: add rsi, rdx
    rsi = t112;

    // 0x142840e0e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10586;

    // 0x142840e15: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10674;

    // 0x142840e19: sub rcx, rdx
    rcx = t113;

    // 0x142840e1c: imul rcx, rdi
    rcx = v11195;

    // 0x142840e20: add rcx, rdx
    rcx = t114;

    // 0x142840e35: mov r9, qword ptr [rbp - 0x30]
    r9 = v8648;

    // 0x142840e3c: mov r8, qword ptr [rbp - 0x28]
    r8 = v10699;

    // 0x142840e5d: imul rsi, rdi
    rsi = v11249;

    // 0x142840e6c: mov r11, qword ptr [rbp - 0x98]
    r11 = v10534;

    // 0x142840e86: mov r8, r10
    r8 = v10802;

    // 0x142840e89: sub rdx, r10
    rdx = t115;

    // 0x142840e96: add rsi, rdx
    rsi = t116;

    // 0x142840ea6: imul rsi, rdi
    rsi = v11329;

    // 0x142840eaa: add r8, rdx
    r8 = t117;

    // 0x142840ead: add r8, rsi
    r8 = t118;

    // 0x142840ebd: lea rcx, [rbx + rdx]
    rcx = v11339;

    // 0x142840eda: imul rcx, rdi
    rcx = v11403;

    // 0x142840eee: add rdx, rax
    rdx = t119;

    // 0x142840ef8: pop rbp
    rbp = v8597;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11359;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11384;

    // 0x14038d65a: mov rsp, r12
    rsp = v9806;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t120;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t121;
    zmm0 = t122;
    zmm0 = t123;
    zmm0 = t124;
    zmm0 = t125;
    zmm0 = t126;
    zmm0 = t127;
    zmm0 = t128;
    zmm0 = t129;

    // 0x14038d675: add rsp, rax
    rsp = t130;

    // 0x14038d691: mov r12, rsp
    r12 = v12254;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t131;

    // 0x14038d698: sub rsp, 8
    rsp = t132;

    // 0x14278dbe3: mov rax, qword ptr [r12]
    rax = v10866;

    // 0x14278dbf1: add rcx, rax
    rcx = t133;

    // 0x14278dc02: add rdx, rax
    rdx = t134;

    // 0x14278dc0d: add rcx, qword ptr [r12 + 0xc0]
    rcx = t135;

    // 0x14278dc1f: add rax, rcx
    rax = t136;

    // 0x141438903: push rbp
    rsp = t137;

    // 0x141438904: sub rsp, 0xa8
    rsp = t138;

    // 0x14143890b: mov rax, qword ptr [r12 + 0x158]
    rax = v11207;

    // 0x14143891d: mov rdi, rax
    rdi = v12366;

    // 0x141438920: xor rdi, rdx
    rdi = t139;

    // 0x141438923: imul rdi, rdx
    rdi = t140;

    // 0x141438927: mov rcx, rdi
    rcx = v12379;

    // 0x14143892a: shr rcx, 0x3c
    rcx = t141;

    // 0x14143892e: mov rsi, rdi
    rsi = v12379;

    // 0x141438931: shr rsi, 0x20
    rsi = t142;

    // 0x141438935: shr rsi, cl
    rsi = t143;

    // 0x141438938: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v12307;

    // 0x141438940: xor rsi, rdi
    rsi = t144;

    // 0x141438943: imul rsi, rdx
    rsi = t145;

    // 0x141438951: mov rdi, rax
    rdi = v12366;

    // 0x141438954: xor rdi, rdx
    rdi = t146;

    // 0x141438957: imul rdi, rdx
    rdi = t147;

    // 0x14143895b: mov rcx, rdi
    rcx = v12432;

    // 0x14143895e: shr rcx, 0x3c
    rcx = t148;

    // 0x141438962: mov r8, rdi
    r8 = v12432;

    // 0x141438965: shr r8, 0x20
    r8 = t149;

    // 0x141438969: shr r8, cl
    r8 = t150;

    // 0x14143896c: xor r8, rdi
    r8 = t151;

    // 0x14143896f: imul r8, rdx
    r8 = t152;

    // 0x141438973: xor r8, rsi
    r8 = t153;

    // 0x14143897b: mov rcx, qword ptr [r12]
    rcx = v12286;

    // 0x14143897f: add rcx, r8
    rcx = t154;

    // 0x141438987: mov rcx, r8
    rcx = v12472;

    // 0x14143898a: neg rcx
    rcx = t155;

    // 0x14143899c: sub rbp, r8
    rbp = t156;

    // 0x1414389c0: seta dl
    rdx = t157;

    // 0x1414389c3: mov r13d, r15d
    r13 = t158;

    // 0x1414389c6: and r13d, 0xff
    r13 = t159;

    // 0x1414389d7: mov r8, rax
    r8 = v12366;

    // 0x1414389da: xor r8, rdi
    r8 = t160;

    // 0x1414389dd: imul r8, rdi
    r8 = t161;

    // 0x1414389e1: mov rcx, r8
    rcx = v12597;

    // 0x1414389e4: shr rcx, 0x3c
    rcx = t162;

    // 0x1414389e8: mov r9, r8
    r9 = v12597;

    // 0x1414389eb: shr r9, 0x20
    r9 = t163;

    // 0x1414389ef: mov r10d, r13d
    r10 = t159;

    // 0x1414389f2: shr r9, cl
    r9 = t164;

    // 0x1414389f5: and r10d, edx
    r10 = t165;

    // 0x1414389f8: mov r14, r10
    r14 = v12629;

    // 0x141438a00: xor r9, r8
    r9 = t166;

    // 0x141438a03: imul r9, rdi
    r9 = t167;

    // 0x141438a07: xor r9, rsi
    r9 = t168;

    // 0x141438a14: xor rdi, r9
    rdi = t169;

    // 0x141438a26: mov r9, rax
    r9 = v12366;

    // 0x141438a29: xor r9, r8
    r9 = t170;

    // 0x141438a2c: imul r9, r8
    r9 = t171;

    // 0x141438a30: mov rcx, r9
    rcx = v12691;

    // 0x141438a33: shr rcx, 0x3c
    rcx = t172;

    // 0x141438a37: mov r10, r9
    r10 = v12691;

    // 0x141438a3a: shr r10, 0x20
    r10 = t173;

    // 0x141438a3e: shr r10, cl
    r10 = t174;

    // 0x141438a41: xor r10, r9
    r10 = t175;

    // 0x141438a44: imul r10, r8
    r10 = t176;

    // 0x141438a48: xor r10, rsi
    r10 = t177;

    // 0x141438a55: xor r8, r10
    r8 = t178;

    // 0x141438a67: xor rax, r9
    rax = t179;

    // 0x141438a6a: imul rax, r9
    rax = t180;

    // 0x141438a6e: mov rcx, rax
    rcx = v12760;

    // 0x141438a71: shr rcx, 0x3c
    rcx = t181;

    // 0x141438a75: mov r10, rax
    r10 = v12760;

    // 0x141438a78: shr r10, 0x20
    r10 = t182;

    // 0x141438a7c: shr r10, cl
    r10 = t183;

    // 0x141438a7f: xor r10, rax
    r10 = t184;

    // 0x141438a82: imul r10, r9
    r10 = t185;

    // 0x141438a86: xor r10, rsi
    r10 = t186;

    // 0x141438a9a: sete cl
    rcx = t187;

    // 0x141438aa5: setne sil
    rsi = t188;

    // 0x141438aa9: mov r11, rsi
    r11 = v12844;

    // 0x141438ab3: or r8, rdi
    r8 = t189;

    // 0x141438ab6: mov rax, qword ptr [r12 + 0x50]
    rax = v10970;

    // 0x141438abb: setne cl
    rcx = t190;

    // 0x141438abe: mov rbx, rcx
    rbx = v12875;

    // 0x141438ad0: mov r8, rax
    r8 = v12873;

    // 0x141438ad3: xor r8, rdi
    r8 = t191;

    // 0x141438ad6: imul r8, rdi
    r8 = t192;

    // 0x141438ada: mov rcx, r8
    rcx = v12901;

    // 0x141438add: shr rcx, 0x3c
    rcx = t193;

    // 0x141438ae1: mov rsi, r8
    rsi = v12901;

    // 0x141438ae4: shr rsi, 0x20
    rsi = t194;

    // 0x141438ae8: shr rsi, cl
    rsi = t195;

    // 0x141438aeb: xor rsi, r8
    rsi = t196;

    // 0x141438af8: mov r9, rax
    r9 = v12873;

    // 0x141438afb: xor r9, r8
    r9 = t197;

    // 0x141438afe: imul r9, r8
    r9 = t198;

    // 0x141438b02: mov rcx, r9
    rcx = v12948;

    // 0x141438b05: shr rcx, 0x3c
    rcx = t199;

    // 0x141438b09: mov r10, r9
    r10 = v12948;

    // 0x141438b0c: shr r10, 0x20
    r10 = t200;

    // 0x141438b10: shr r10, cl
    r10 = t201;

    // 0x141438b13: imul rsi, rdi
    rsi = t202;

    // 0x141438b17: xor r10, r9
    r10 = t203;

    // 0x141438b1a: imul r10, r8
    r10 = t204;

    // 0x141438b1e: xor r10, rsi
    r10 = t205;

    // 0x141438b2b: mov r8, rax
    r8 = v12873;

    // 0x141438b2e: xor r8, rdi
    r8 = t206;

    // 0x141438b31: imul r8, rdi
    r8 = t207;

    // 0x141438b35: mov rcx, r8
    rcx = v13010;

    // 0x141438b38: shr rcx, 0x3c
    rcx = t208;

    // 0x141438b3c: mov r9, r8
    r9 = v13010;

    // 0x141438b3f: shr r9, 0x20
    r9 = t209;

    // 0x141438b43: shr r9, cl
    r9 = t210;

    // 0x141438b50: xor rcx, r10
    rcx = t211;

    // 0x141438b53: xor r9, r8
    r9 = t212;

    // 0x141438b56: imul r9, rdi
    r9 = t213;

    // 0x141438b5a: xor r9, rsi
    r9 = t214;

    // 0x141438b67: xor rdi, r9
    rdi = t215;

    // 0x141438b6a: or rdi, rcx
    rdi = t216;

    // 0x141438b77: mov r9, rax
    r9 = v12873;

    // 0x141438b7a: xor r9, r8
    r9 = t217;

    // 0x141438b7d: imul r9, r8
    r9 = t218;

    // 0x141438b81: mov rcx, r9
    rcx = v13093;

    // 0x141438b84: shr rcx, 0x3c
    rcx = t219;

    // 0x141438b88: mov r10, r9
    r10 = v13093;

    // 0x141438b8b: shr r10, 0x20
    r10 = t220;

    // 0x141438b8f: shr r10, cl
    r10 = t221;

    // 0x141438b92: xor r10, r9
    r10 = t222;

    // 0x141438b95: imul r10, r8
    r10 = t223;

    // 0x141438b99: xor r10, rsi
    r10 = t224;

    // 0x141438ba6: xor rcx, r10
    rcx = t225;

    // 0x141438ba9: mov r8, r14
    r8 = v12636;

    // 0x141438bac: or r8, r11
    r8 = t226;

    // 0x141438baf: or r8, rbx
    r8 = t227;

    // 0x141438bb7: imul rbp, r8
    rbp = t228;

    // 0x141438bbe: or rcx, rdi
    rcx = t229;

    // 0x141438bc1: sete r8b
    r8 = t230;

    // 0x141438bc5: mov r10, r8
    r10 = v13194;

    // 0x141438bd2: mov r8, rax
    r8 = v12873;

    // 0x141438bd5: xor r8, rdi
    r8 = t231;

    // 0x141438bd8: imul r8, rdi
    r8 = t232;

    // 0x141438bdc: mov rcx, r8
    rcx = v13209;

    // 0x141438bdf: shr rcx, 0x3c
    rcx = t233;

    // 0x141438be3: mov r9, r8
    r9 = v13209;

    // 0x141438be6: shr r9, 0x20
    r9 = t234;

    // 0x141438bea: shr r9, cl
    r9 = t235;

    // 0x141438bed: and r10d, edx
    r10 = t236;

    // 0x141438bf5: xor r9, r8
    r9 = t237;

    // 0x141438bf8: imul r9, rdi
    r9 = t238;

    // 0x141438bfc: xor r9, rsi
    r9 = t239;

    // 0x141438c09: add rbx, r9
    rbx = t240;

    // 0x141438c0c: mov r14, qword ptr [rsp + 0x10]
    r14 = v12513;

    // 0x141438c11: sub r14, rbp
    r14 = t241;

    // 0x141438c14: add rbx, r14
    rbx = t242;

    // 0x141438c17: imul rbx, r10
    rbx = t243;

    // 0x141438c2a: seta dl
    rdx = t244;

    // 0x141438c37: mov r8, rax
    r8 = v12873;

    // 0x141438c3a: xor r8, rdi
    r8 = t245;

    // 0x141438c3d: imul r8, rdi
    r8 = t246;

    // 0x141438c41: mov rcx, r8
    rcx = v13337;

    // 0x141438c44: shr rcx, 0x3c
    rcx = t247;

    // 0x141438c48: mov rsi, r8
    rsi = v13337;

    // 0x141438c4b: shr rsi, 0x20
    rsi = t248;

    // 0x141438c4f: shr rsi, cl
    rsi = t249;

    // 0x141438c52: xor rsi, r8
    rsi = t250;

    // 0x141438c5f: mov r9, rax
    r9 = v12873;

    // 0x141438c62: xor r9, r8
    r9 = t251;

    // 0x141438c65: imul r9, r8
    r9 = t252;

    // 0x141438c69: mov rcx, r9
    rcx = v13384;

    // 0x141438c6c: shr rcx, 0x3c
    rcx = t253;

    // 0x141438c70: mov r10, r9
    r10 = v13384;

    // 0x141438c73: shr r10, 0x20
    r10 = t254;

    // 0x141438c77: shr r10, cl
    r10 = t255;

    // 0x141438c7a: imul rsi, rdi
    rsi = t256;

    // 0x141438c7e: xor r10, r9
    r10 = t257;

    // 0x141438c81: imul r10, r8
    r10 = t258;

    // 0x141438c85: xor r10, rsi
    r10 = t259;

    // 0x141438c92: mov r8, rax
    r8 = v12873;

    // 0x141438c95: xor r8, rdi
    r8 = t260;

    // 0x141438c98: imul r8, rdi
    r8 = t261;

    // 0x141438c9c: mov rcx, r8
    rcx = v13446;

    // 0x141438c9f: shr rcx, 0x3c
    rcx = t262;

    // 0x141438ca3: mov r9, r8
    r9 = v13446;

    // 0x141438ca6: shr r9, 0x20
    r9 = t263;

    // 0x141438caa: shr r9, cl
    r9 = t264;

    // 0x141438cb7: xor rcx, r10
    rcx = t265;

    // 0x141438cba: xor r9, r8
    r9 = t266;

    // 0x141438cbd: imul r9, rdi
    r9 = t267;

    // 0x141438cc1: xor r9, rsi
    r9 = t268;

    // 0x141438cce: xor rdi, r9
    rdi = t269;

    // 0x141438cd1: or rdi, rcx
    rdi = t270;

    // 0x141438cde: mov r9, rax
    r9 = v12873;

    // 0x141438ce1: xor r9, r8
    r9 = t271;

    // 0x141438ce4: imul r9, r8
    r9 = t272;

    // 0x141438ce8: mov rcx, r9
    rcx = v13529;

    // 0x141438ceb: shr rcx, 0x3c
    rcx = t273;

    // 0x141438cef: mov r10, r9
    r10 = v13529;

    // 0x141438cf2: shr r10, 0x20
    r10 = t274;

    // 0x141438cf6: shr r10, cl
    r10 = t275;

    // 0x141438cf9: xor r10, r9
    r10 = t276;

    // 0x141438cfc: imul r10, r8
    r10 = t277;

    // 0x141438d00: xor r10, rsi
    r10 = t278;

    // 0x141438d0d: xor rcx, r10
    rcx = t279;

    // 0x141438d10: and r13d, edx
    r13 = t280;

    // 0x141438d18: sub r14, rbx
    r14 = t281;

    // 0x141438d25: add r11, r14
    r11 = t282;

    // 0x141438d28: imul r11, r13
    r11 = t283;

    // 0x141438d2f: or rcx, rdi
    rcx = t284;

    // 0x141438d32: sete r9b
    r9 = t285;

    // 0x141438d36: mov r10, r9
    r10 = v13640;

    // 0x141438d43: xor rax, rdi
    rax = t286;

    // 0x141438d46: imul rax, rdi
    rax = t287;

    // 0x141438d4a: mov rcx, rax
    rcx = v13653;

    // 0x141438d4d: shr rcx, 0x3c
    rcx = t288;

    // 0x141438d51: mov r9, rax
    r9 = v13653;

    // 0x141438d54: shr r9, 0x20
    r9 = t289;

    // 0x141438d58: shr r9, cl
    r9 = t290;

    // 0x141438d5b: and r10d, edx
    r10 = t291;

    // 0x141438d66: xor r9, rax
    r9 = t292;

    // 0x141438d69: imul r9, rdi
    r9 = t293;

    // 0x141438d6d: xor r9, rsi
    r9 = t294;

    // 0x141438d70: sub r9, qword ptr [rsp + 0x18]
    r9 = t295;

    // 0x141438d7d: mov rcx, r9
    rcx = v13719;

    // 0x141438d80: sub rcx, rbp
    rcx = t296;

    // 0x141438d83: sub rcx, rbx
    rcx = t297;

    // 0x141438d86: sub rcx, r11
    rcx = t298;

    // 0x141438d93: add r8, rcx
    r8 = t299;

    // 0x141438d96: imul r8, r10
    r8 = t300;

    // 0x141438da7: seta dil
    rdi = t301;

    // 0x141438dab: lea rax, [r11 + r8]
    rax = t302;

    // 0x141438db4: mov r9, r14
    r9 = v13604;

    // 0x141438db7: sub r9, rax
    r9 = t303;

    // 0x141438dd1: mov r12, rsi
    r12 = v13813;

    // 0x141438dd4: xor r12, r10
    r12 = v13815;

    // 0x141438ddb: mov rcx, r12
    rcx = v13837;

    // 0x141438de2: mov rax, r12
    rax = v13837;

    // 0x141438df6: add rdx, r9
    rdx = t304;

    // 0x141438e0a: mov r10, rsi
    r10 = v13813;

    // 0x141438e0d: xor r10, r9
    r10 = v13887;

    // 0x141438e14: mov rcx, r10
    rcx = v13898;

    // 0x141438e1b: mov r12, r10
    r12 = v13898;

    // 0x141438e39: mov r10, rsi
    r10 = v13813;

    // 0x141438e3c: xor r10, r9
    r10 = v13945;

    // 0x141438e43: mov rcx, r10
    rcx = v13956;

    // 0x141438e4a: mov r13, r10
    r13 = v13956;

    // 0x141438e78: mov r10, r15
    r10 = v12408;

    // 0x141438e80: and r10b, dil
    r10 = t305;

    // 0x141438e83: movzx r10d, r10b
    r10 = t306;

    // 0x141438e8c: imul rdx, r10
    rdx = t307;

    // 0x141438ea1: mov r12, rsi
    r12 = v13813;

    // 0x141438ea4: xor r12, r10
    r12 = v14062;

    // 0x141438eab: mov rcx, r12
    rcx = v14073;

    // 0x141438eb2: mov r13, r12
    r13 = v14073;

    // 0x141438edc: mov r15, rdi
    r15 = v14144;

    // 0x141438ee9: mov r10, rsi
    r10 = v13813;

    // 0x141438eec: mov r13, rsi
    r13 = v13813;

    // 0x141438eef: xor r10, rdi
    r10 = v14148;

    // 0x141438ef6: mov rcx, r10
    rcx = v14161;

    // 0x141438efd: mov r12, r10
    r12 = v14161;

    // 0x141438f18: add r12, r14
    r12 = t308;

    // 0x141438f1b: sub r12, r11
    r12 = t309;

    // 0x141438f1e: sub r12, r8
    r12 = t310;

    // 0x141438f21: sub r12, rdx
    r12 = t311;

    // 0x141438f2e: add rax, r12
    rax = t312;

    // 0x141438f31: add rbp, qword ptr [rsp + 0x60]
    rbp = t313;

    // 0x141438f36: add rbp, rbx
    rbp = t314;

    // 0x141438f39: add rbp, qword ptr [rsp + 8]
    rbp = t315;

    // 0x141438f3e: add rbp, rdx
    rbp = t316;

    // 0x141438f4b: add rcx, rbp
    rcx = t317;

    // 0x141438f52: mov r10, r15
    r10 = v14192;

    // 0x141438f5a: add rcx, rax
    rcx = v14293;

    // 0x141438f62: mov rdi, qword ptr [rsp + 0x50]
    rdi = v12263;

    // 0x141438f67: mov rax, qword ptr [rdi + 8]
    rax = v10893;

    // 0x141438f75: imul rcx, rax
    rcx = t318;

    // 0x141438f79: mov rsi, qword ptr [rsp + 0x30]
    rsi = v13158;

    // 0x141438f7e: mov rdx, rsi
    rdx = v14347;

    // 0x141438f81: imul rdx, rax
    rdx = t319;

    // 0x141438f8f: imul r8, rdx
    r8 = t320;

    // 0x141438f93: add r8, rcx
    r8 = t321;

    // 0x141438fa0: imul rcx, rdx
    rcx = t322;

    // 0x141438fae: imul r9, rax
    r9 = t323;

    // 0x141438fbc: imul rdx, rax
    rdx = t324;

    // 0x141438fc0: add r9, rcx
    r9 = t325;

    // 0x141438fc3: add rdx, rcx
    rdx = t326;

    // 0x141438fc6: mov rax, r9
    rax = v14387;

    // 0x141438fc9: mov rcx, r9
    rcx = v14387;

    // 0x141438fcc: mov rbp, qword ptr [rsp + 0x28]
    rbp = v13239;

    // 0x141438fd1: imul rax, rbp
    rax = t327;

    // 0x141438fd5: add r8, rax
    r8 = t328;

    // 0x141438fd8: sub rdx, rax
    rdx = t329;

    // 0x141438fdb: sub rcx, rax
    rcx = t330;

    // 0x141438fde: mov r12, qword ptr [rsp + 0x20]
    r12 = v13586;

    // 0x141438fe3: imul rdx, r12
    rdx = t331;

    // 0x141438fe7: add r8, rdx
    r8 = t332;

    // 0x141438ff2: sub rcx, rdx
    rcx = t333;

    // 0x141438ffd: mov r8, qword ptr [rsp + 0x38]
    r8 = v12629;

    // 0x141439002: or r8, r12
    r8 = t334;

    // 0x141439005: or r8, qword ptr [rsp + 0x40]
    r8 = t335;

    // 0x141439014: sub rax, qword ptr [rsp + 0x18]
    rax = t336;

    // 0x141439019: mov rcx, rsi
    rcx = v14347;

    // 0x14143901c: imul rax, rsi
    rax = t337;

    // 0x141439020: mov r15, rax
    r15 = v14509;

    // 0x141439032: imul rax, rsi
    rax = t338;

    // 0x141439045: imul rax, rsi
    rax = t339;

    // 0x14143907a: add r14, rdx
    r14 = v14585;

    // 0x14143908b: add rsi, rdx
    rsi = v14585;

    // 0x14143908e: mov r9, r10
    r9 = v14305;

    // 0x141439091: mov rcx, qword ptr [rsp + 0x48]
    rcx = v14036;

    // 0x141439096: or r9, rcx
    r9 = v14613;

    // 0x141439099: mov rdx, rbp
    rdx = v14407;

    // 0x14143909c: mov rdi, r8
    rdi = v14490;

    // 0x14143909f: or rdi, rbp
    rdi = t340;

    // 0x1414390a2: mov rbp, qword ptr [rsp + 0x90]
    rbp = v13683;

    // 0x1414390aa: or rcx, rbp
    rcx = t341;

    // 0x1414390ad: or rcx, rdi
    rcx = t342;

    // 0x1414390b5: or rdi, qword ptr [rsp + 0x58]
    rdi = t343;

    // 0x1414390ba: mov r8, r13
    r8 = v14152;

    // 0x1414390cb: mov r13, rdi
    r13 = v14669;

    // 0x1414390d2: mov r10, rdi
    r10 = v14677;

    // 0x1414390ef: add rdi, r10
    rdi = v14681;

    // 0x141439100: add r8, r10
    r8 = v14681;

    // 0x141439103: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12513;

    // 0x141439108: sub rcx, r15
    rcx = t344;

    // 0x141439115: add r15, rcx
    r15 = t345;

    // 0x141439118: mov r10, r14
    r10 = v14589;

    // 0x14143911f: sub rsi, r10
    rsi = v14603;

    // 0x141439126: imul r15, r12
    r15 = t346;

    // 0x141439139: add r11, rax
    r11 = t347;

    // 0x14143913c: imul r11, rdx
    r11 = t348;

    // 0x141439140: sub rax, r11
    rax = t349;

    // 0x14143914d: add r15, rax
    r15 = t350;

    // 0x141439150: imul r15, r12
    r15 = t351;

    // 0x141439159: or r12, rdx
    r12 = t352;

    // 0x14143915c: sub rax, r15
    rax = t353;

    // 0x141439169: add r15, rax
    r15 = t354;

    // 0x14143916c: imul r15, rbp
    r15 = t355;

    // 0x141439170: sub rax, r15
    rax = t356;

    // 0x14143917d: add rdx, rax
    rdx = t357;

    // 0x141439180: mov rbx, qword ptr [rsp + 0x50]
    rbx = v12263;

    // 0x141439185: mov rax, qword ptr [rbx + 0x100]
    rax = v2055;

    // 0x141439198: sub rcx, rax
    rcx = t358;

    // 0x14143919b: imul rcx, r9
    rcx = t359;

    // 0x1414391a3: sub r8, rdi
    r8 = v14725;

    // 0x1414391aa: or r12, r9
    r12 = t360;

    // 0x1414391ad: imul rdx, r9
    rdx = t361;

    // 0x1414391b6: mov rdx, r9
    rdx = v14615;

    // 0x1414391b9: or rdx, rbp
    rdx = t362;

    // 0x1414391bc: mov r9, rbp
    r9 = v14633;

    // 0x1414391bf: mov rax, qword ptr [rsp + 0x80]
    rax = v14462;

    // 0x1414391c7: imul rax, rdx
    rax = t363;

    // 0x1414391cb: add rax, qword ptr [rsp + 0x88]
    rax = t364;

    // 0x1414391d3: mov rbp, rax
    rbp = v14964;

    // 0x1414391d6: mov rax, qword ptr [rsp + 8]
    rax = v14318;

    // 0x1414391e2: mov rax, qword ptr [rsp + 0x68]
    rax = v14192;

    // 0x1414391e7: or rax, qword ptr [rsp + 0x58]
    rax = v12844;

    // 0x1414391ec: or rax, qword ptr [rsp + 0x48]
    rax = t365;

    // 0x1414391f1: mov rbp, rax
    rbp = v15007;

    // 0x1414391fe: imul rax, rbp
    rax = t366;

    // 0x14143920c: add rbp, rax
    rbp = t367;

    // 0x14143920f: imul rbp, qword ptr [rbx + 0xa8]
    rbp = t368;

    // 0x14143923e: add rbp, rax
    rbp = v15049;

    // 0x141439241: add rbp, r10
    rbp = v14755;

    // 0x141439244: sub r14, r10
    r14 = v14589;

    // 0x141439247: add rbp, rsi
    rbp = v14767;

    // 0x14143924a: sub r14, rsi
    r14 = v15075;

    // 0x141439251: add r14, rbp
    r14 = v15083;

    // 0x14143925b: add rcx, qword ptr [rsp + 0x20]
    rcx = t369;

    // 0x141439275: add r13, qword ptr [rsp + 0x30]
    r13 = v14690;

    // 0x14143927a: add r13, rdi
    r13 = v14909;

    // 0x14143927d: add r8, r13
    r8 = v15155;

    // 0x141439287: mov al, byte ptr [rsp + 4]
    rax = t370;

    // 0x14143928b: not al
    rax = t371;

    // 0x14143928d: or al, byte ptr [rsp + 7]
    rax = t372;

    // 0x141439291: and al, byte ptr [rsp + 5]
    rax = t373;

    // 0x141439295: and al, byte ptr [rsp + 6]
    rax = t374;

    // 0x141439299: movzx eax, al
    rax = t375;

    // 0x14143929c: mov rcx, qword ptr [rsp + 0xa0]
    rcx = v12831;

    // 0x1414392a4: and ecx, eax
    rcx = t376;

    // 0x1414392a6: or rcx, r9
    rcx = t377;

    // 0x1414392a9: or rcx, r12
    rcx = t378;

    // 0x1414392b6: imul rax, rcx
    rax = t379;

    // 0x1414392c4: add rcx, rax
    rcx = t380;

    // 0x1414392c7: imul rcx, qword ptr [rbx + 0x170]
    rcx = t381;

    // 0x1414392d6: mov rax, qword ptr [rsp + 0x98]
    rax = v13719;

    // 0x1414392de: mov rdi, qword ptr [rsp + 0x70]
    rdi = v14509;

    // 0x1414392e3: sub rax, rdi
    rax = t382;

    // 0x1414392e6: mov rsi, qword ptr [rsp + 0x10]
    rsi = v14771;

    // 0x1414392eb: sub rax, rsi
    rax = t383;

    // 0x1414392ee: mov rcx, rax
    rcx = v15280;

    // 0x1414392fb: add rax, rcx
    rax = t384;

    // 0x1414392fe: imul rax, r9
    rax = t385;

    // 0x141439302: add rdi, qword ptr [rsp + 0x60]
    rdi = t386;

    // 0x141439307: add rdi, rsi
    rdi = t387;

    // 0x141439314: add rcx, rdi
    rcx = t388;

    // 0x141439317: add rcx, rax
    rcx = t389;

    // 0x141439321: add r11, qword ptr [rsp + 0x18]
    r11 = t390;

    // 0x141439326: add r11, qword ptr [rsp + 0x40]
    r11 = t391;

    // 0x14143932b: add r11, r15
    r11 = t392;

    // 0x14143932e: add r11, qword ptr [rsp + 0x28]
    r11 = t393;

    // 0x14143933d: add rax, r11
    rax = t394;

    // 0x141439340: mov rcx, qword ptr [rsp + 8]
    rcx = v14318;

    // 0x141439345: add rcx, qword ptr [rbx + 0xc0]
    rcx = t395;

    // 0x14143934c: add rax, rcx
    rax = t396;

    // 0x14143934f: mov r12, rbx
    r12 = v14880;

    // 0x141439352: add rsp, 0xa8
    rsp = t397;

    // 0x141439359: pop rbp
    rbp = v11443;
    rsp = t398;

    // 0x1404659e9: mov rsp, r12
    rsp = v15409;

    // 0x1404659ec: call 0x14038d18e
    rsp = t399;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14972;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6946;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10970;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11003;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8033;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15103;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11106;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15122;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15163;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11172;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11207;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15251;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t400;

    // 0x1404659f1: lea rsp, [rsp + 0x1c0]
    rsp = t401;

    // 0x1404659f9: ret
    rsp = t402;

    // 0x1403c433f: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x1403c4344;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t403;
    *(uint8_t*)0x7fff001fee4e = t404;
    *(uint8_t*)0x7fff001fee4d = t405;
    *(uint8_t*)0x7fff001fee4c = t406;
    *(uint8_t*)0x7fff001fee4b = t407;
    *(uint8_t*)0x7fff001fee4a = t408;
    *(uint8_t*)0x7fff001fee49 = t409;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t410;
    *(uint8_t*)0x7fff001fee76 = t411;
    *(uint8_t*)0x7fff001fee75 = t412;
    *(uint8_t*)0x7fff001fee74 = t413;
    *(uint8_t*)0x7fff001fee73 = t414;
    *(uint8_t*)0x7fff001fee72 = t415;
    *(uint8_t*)0x7fff001fee71 = t416;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t417;
    *(uint8_t*)0x7fff001fee96 = t418;
    *(uint8_t*)0x7fff001fee95 = t419;
    *(uint8_t*)0x7fff001fee94 = t420;
    *(uint8_t*)0x7fff001fee93 = t421;
    *(uint8_t*)0x7fff001fee92 = t422;
    *(uint8_t*)0x7fff001fee91 = t423;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t424;
    *(uint8_t*)0x7fff001feece = t425;
    *(uint8_t*)0x7fff001feecd = t426;
    *(uint8_t*)0x7fff001feecc = t427;
    *(uint8_t*)0x7fff001feecb = t428;
    *(uint8_t*)0x7fff001feeca = t429;
    *(uint8_t*)0x7fff001feec9 = t430;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t431;
    *(uint8_t*)0x7fff001fee26 = t432;
    *(uint8_t*)0x7fff001fee25 = t433;
    *(uint8_t*)0x7fff001fee24 = t434;
    *(uint8_t*)0x7fff001fee23 = t435;
    *(uint8_t*)0x7fff001fee22 = t436;
    *(uint8_t*)0x7fff001fee21 = t437;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t438;
    *(uint8_t*)0x7fff001fef2e = t439;
    *(uint8_t*)0x7fff001fef2d = t440;
    *(uint8_t*)0x7fff001fef2c = t441;
    *(uint8_t*)0x7fff001fef2b = t442;
    *(uint8_t*)0x7fff001fef2a = t443;
    *(uint8_t*)0x7fff001fef29 = t444;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t445;
    *(uint8_t*)0x7fff001fef3e = t446;
    *(uint8_t*)0x7fff001fef3d = t447;
    *(uint8_t*)0x7fff001fef3c = t448;
    *(uint8_t*)0x7fff001fef3b = t449;
    *(uint8_t*)0x7fff001fef3a = t450;
    *(uint8_t*)0x7fff001fef39 = t451;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t452;
    *(uint8_t*)0x7fff001fef46 = t453;
    *(uint8_t*)0x7fff001fef45 = t454;
    *(uint8_t*)0x7fff001fef44 = t455;
    *(uint8_t*)0x7fff001fef43 = t456;
    *(uint8_t*)0x7fff001fef42 = t457;
    *(uint8_t*)0x7fff001fef41 = t458;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t459;
    *(uint8_t*)0x7fff001fef66 = t460;
    *(uint8_t*)0x7fff001fef65 = t461;
    *(uint8_t*)0x7fff001fef64 = t462;
    *(uint8_t*)0x7fff001fef63 = t463;
    *(uint8_t*)0x7fff001fef62 = t464;
    *(uint8_t*)0x7fff001fef61 = t465;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t466;
    *(uint8_t*)0x7fff001fef96 = t467;
    *(uint8_t*)0x7fff001fef95 = t468;
    *(uint8_t*)0x7fff001fef94 = t469;
    *(uint8_t*)0x7fff001fef93 = t470;
    *(uint8_t*)0x7fff001fef92 = t471;
    *(uint8_t*)0x7fff001fef91 = t472;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t473;
    *(uint8_t*)0x7fff001fef9e = t474;
    *(uint8_t*)0x7fff001fef9d = t475;
    *(uint8_t*)0x7fff001fef9c = t476;
    *(uint8_t*)0x7fff001fef9b = t477;
    *(uint8_t*)0x7fff001fef9a = t478;
    *(uint8_t*)0x7fff001fef99 = t479;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t480;
    *(uint8_t*)0x7fff001fefb6 = t481;
    *(uint8_t*)0x7fff001fefb5 = t482;
    *(uint8_t*)0x7fff001fefb4 = t483;
    *(uint8_t*)0x7fff001fefb3 = t484;
    *(uint8_t*)0x7fff001fefb2 = t485;
    *(uint8_t*)0x7fff001fefb1 = t486;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403c434e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416d9373: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416d9384: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141960236: push rbp
    *(uint8_t*)0x7fff001fee37 = t459;
    *(uint8_t*)0x7fff001fee36 = t460;
    *(uint8_t*)0x7fff001fee35 = t461;
    *(uint8_t*)0x7fff001fee34 = t462;
    *(uint8_t*)0x7fff001fee33 = t463;
    *(uint8_t*)0x7fff001fee32 = t464;
    *(uint8_t*)0x7fff001fee31 = t465;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141960245: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x81;
    *(uint8_t*)0x7fff001fed66 = 0xf5;
    *(uint8_t*)0x7fff001fed65 = 0xf3;
    *(uint8_t*)0x7fff001fed64 = 0x9c;
    *(uint8_t*)0x7fff001fed63 = 0xba;
    *(uint8_t*)0x7fff001fed62 = 0x65;
    *(uint8_t*)0x7fff001fed61 = 0xd2;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141960251: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t487;
    *(uint8_t*)0x7fff001fedae = t488;
    *(uint8_t*)0x7fff001fedad = t489;
    *(uint8_t*)0x7fff001fedac = t490;
    *(uint8_t*)0x7fff001fedab = t491;
    *(uint8_t*)0x7fff001fedaa = t492;
    *(uint8_t*)0x7fff001feda9 = t493;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x14196025d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t494;
    *(uint8_t*)0x7fff001fedb6 = t495;
    *(uint8_t*)0x7fff001fedb5 = t496;
    *(uint8_t*)0x7fff001fedb4 = t497;
    *(uint8_t*)0x7fff001fedb3 = t498;
    *(uint8_t*)0x7fff001fedb2 = t499;
    *(uint8_t*)0x7fff001fedb1 = t500;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x141960266: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2831;

    // 0x141960272: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t501;
    *(uint8_t*)0x7fff001fed1e = t502;
    *(uint8_t*)0x7fff001fed1d = t503;
    *(uint8_t*)0x7fff001fed1c = t504;
    *(uint8_t*)0x7fff001fed1b = t505;
    *(uint8_t*)0x7fff001fed1a = t506;
    *(uint8_t*)0x7fff001fed19 = t507;
    *(uint64_t*)0x7fff001fed18 = v2844;

    // 0x141960295: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc4c9a414ee7de34c;

    // 0x1419602d2: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2880;

    // 0x1419602ed: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t508;
    *(uint8_t*)0x7fff001fed06 = t509;
    *(uint8_t*)0x7fff001fed05 = t510;
    *(uint8_t*)0x7fff001fed04 = t511;
    *(uint8_t*)0x7fff001fed03 = t512;
    *(uint8_t*)0x7fff001fed02 = t513;
    *(uint8_t*)0x7fff001fed01 = t514;
    *(uint64_t*)0x7fff001fed00 = v2957;

    // 0x1419602fc: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v2970;

    // 0x14196030b: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t515;
    *(uint8_t*)0x7fff001fed26 = t516;
    *(uint8_t*)0x7fff001fed25 = t517;
    *(uint8_t*)0x7fff001fed24 = t518;
    *(uint8_t*)0x7fff001fed23 = t519;
    *(uint8_t*)0x7fff001fed22 = t520;
    *(uint8_t*)0x7fff001fed21 = t521;
    *(uint64_t*)0x7fff001fed20 = v2983;

    // 0x14196031a: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v2996;

    // 0x141960329: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t522;
    *(uint8_t*)0x7fff001fed7e = t523;
    *(uint8_t*)0x7fff001fed7d = t524;
    *(uint8_t*)0x7fff001fed7c = t525;
    *(uint8_t*)0x7fff001fed7b = t526;
    *(uint8_t*)0x7fff001fed7a = t527;
    *(uint8_t*)0x7fff001fed79 = t528;
    *(uint64_t*)0x7fff001fed78 = v3009;

    // 0x141960338: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t529;
    *(uint8_t*)0x7fff001feda6 = t530;
    *(uint8_t*)0x7fff001feda5 = t531;
    *(uint8_t*)0x7fff001feda4 = t532;
    *(uint8_t*)0x7fff001feda3 = t533;
    *(uint8_t*)0x7fff001feda2 = t534;
    *(uint8_t*)0x7fff001feda1 = t535;
    *(uint64_t*)0x7fff001feda0 = v3022;

    // 0x141960347: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t536;
    *(uint8_t*)0x7fff001fed16 = t537;
    *(uint8_t*)0x7fff001fed15 = t538;
    *(uint8_t*)0x7fff001fed14 = t539;
    *(uint8_t*)0x7fff001fed13 = t540;
    *(uint8_t*)0x7fff001fed12 = t541;
    *(uint8_t*)0x7fff001fed11 = t542;
    *(uint64_t*)0x7fff001fed10 = v3035;

    // 0x141960356: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t543;
    *(uint8_t*)0x7fff001fecfe = t544;
    *(uint8_t*)0x7fff001fecfd = t545;
    *(uint8_t*)0x7fff001fecfc = t546;
    *(uint8_t*)0x7fff001fecfb = t547;
    *(uint8_t*)0x7fff001fecfa = t548;
    *(uint8_t*)0x7fff001fecf9 = t549;
    *(uint64_t*)0x7fff001fecf8 = v3048;

    // 0x14196035d: mov dword ptr [rsi + rax], edx
    *(uint8_t*)0x7fff001fecef = 0x81;
    *(uint8_t*)0x7fff001fecee = 0x3f;
    *(uint8_t*)0x7fff001feced = 0xf8;
    *(uint8_t*)0x7fff001fecec = 0x56;
    *(uint32_t*)0x7fff001fecec = 0x813ff856;

    // 0x14196038b: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t550;
    *(uint8_t*)0x7fff001fed0e = t551;
    *(uint8_t*)0x7fff001fed0d = t552;
    *(uint8_t*)0x7fff001fed0c = t553;
    *(uint8_t*)0x7fff001fed0b = t554;
    *(uint8_t*)0x7fff001fed0a = t555;
    *(uint8_t*)0x7fff001fed09 = t556;
    *(uint64_t*)0x7fff001fed08 = v3097;

    // 0x14196039d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3124;

    // 0x14196043d: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3184;

    // 0x14196046c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3344;

    // 0x14196047d: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3280;

    // 0x14196048e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3395;

    // 0x1419604d9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3489;

    // 0x1419604ea: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3511;

    // 0x141960518: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3156;

    // 0x141960542: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3615;

    // 0x141960546: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2859;

    // 0x14196057f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3694;

    // 0x141960646: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1419606e3: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4115;

    // 0x141960703: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4169;

    // 0x141960754: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4267;

    // 0x141960813: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4420;

    // 0x14196082b: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4518;

    // 0x14196084f: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141960887: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf90757c2ea39a6;

    // 0x141960904: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3611;

    // 0x141960978: cmp r13, rax
    *(bytes<0>*)<sym> = 0x478ab157e7677d3f;

    // 0x141960985: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4937;

    // 0x14196098c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4688;

    // 0x1419609b3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5019;

    // 0x141960a26: test r11, r11
    *(bytes<0>*)<sym> = v3898;

    // 0x141960a89: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5264;

    // 0x141960b48: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v5202;

    // 0x141960b76: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5507;

    // 0x141960bc0: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa3b9b3955c5693f8;

    // 0x141960bf1: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5659;

    // 0x141960bff: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5688;

    // 0x141960c6e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5820;

    // 0x141960c82: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5838;

    // 0x141960ccd: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5949;

    // 0x141960cd5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5967;

    // 0x141960d55: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6130;

    // 0x141960d5d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6148;

    // 0x141960d73: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e7eb643fdf8235c;

    // 0x141960db7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xad19dbe63f8db8f0;

    // 0x141960df0: mov qword ptr [rcx + r8], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0x5b;
    *(uint64_t*)0x7fff001fecf0 = v5137;

    // 0x141960e08: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa1ecee50fdd32b0e;

    // 0x141960e48: and esi, 0xffffff00
    *(bytes<0>*)<sym> = t557;

    // 0x141960e4e: or esi, r10d
    *(bytes<0>*)<sym> = t558;

    // 0x141960e80: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v6489;

    // 0x141960ee0: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2e = 0xd;
    *(uint8_t*)0x7fff001fee2d = 0xfc;
    *(uint8_t*)0x7fff001fee2c = 0x48;
    *(uint8_t*)0x7fff001fee2b = 0xe2;
    *(uint8_t*)0x7fff001fee2a = 0x2d;
    *(uint8_t*)0x7fff001fee29 = 0x2;
    *(uint64_t*)0x7fff001fee28 = v6625;

    // 0x141960fd9: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6963;

    // 0x141960ff3: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v6995;

    // 0x141961006: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v7017;

    // 0x141961014: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t559;
    *(uint8_t*)0x7fff001fedb6 = t560;
    *(uint8_t*)0x7fff001fedb5 = t561;
    *(uint8_t*)0x7fff001fedb4 = t562;
    *(uint8_t*)0x7fff001fedb3 = t563;
    *(uint8_t*)0x7fff001fedb2 = t564;
    *(uint8_t*)0x7fff001fedb1 = t565;
    *(uint64_t*)0x7fff001fedb0 = v7050;

    // 0x14196105e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7133;

    // 0x141961094: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v7024;

    // 0x14196109b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t566;
    *(uint8_t*)0x7fff001feda6 = t567;
    *(uint8_t*)0x7fff001feda5 = t568;
    *(uint8_t*)0x7fff001feda4 = t569;
    *(uint8_t*)0x7fff001feda3 = t570;
    *(uint8_t*)0x7fff001feda2 = t571;
    *(uint8_t*)0x7fff001feda1 = t572;
    *(uint64_t*)0x7fff001feda0 = v7233;

    // 0x1419612d3: and r9d, 0x1e90a8
    *(bytes<0>*)<sym> = t573;

    // 0x1419612e0: cmp rax, rsi
    *(bytes<0>*)<sym> = t574;

    // 0x1419612e7: or r9d, r10d
    *(bytes<0>*)<sym> = t575;

    // 0x1419612ea: cmp rsi, r8
    *(bytes<0>*)<sym> = t576;

    // 0x1419612f8: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v7972;

    // 0x1419612fc: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t577;
    *(uint8_t*)0x7fff001fee4e = t578;
    *(uint8_t*)0x7fff001fee4d = t579;
    *(uint8_t*)0x7fff001fee4c = t580;
    *(uint8_t*)0x7fff001fee4b = t581;
    *(uint8_t*)0x7fff001fee4a = t582;
    *(uint8_t*)0x7fff001fee49 = t583;
    *(uint64_t*)0x7fff001fee48 = v6862;

    // 0x141961301: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t584;
    *(uint8_t*)0x7fff001fee76 = t585;
    *(uint8_t*)0x7fff001fee75 = t586;
    *(uint8_t*)0x7fff001fee74 = t587;
    *(uint8_t*)0x7fff001fee73 = t588;
    *(uint8_t*)0x7fff001fee72 = t589;
    *(uint8_t*)0x7fff001fee71 = t590;
    *(uint64_t*)0x7fff001fee70 = v6946;

    // 0x14196130a: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t591;
    *(uint8_t*)0x7fff001fee96 = t592;
    *(uint8_t*)0x7fff001fee95 = t593;
    *(uint8_t*)0x7fff001fee94 = t594;
    *(uint8_t*)0x7fff001fee93 = t595;
    *(uint8_t*)0x7fff001fee92 = t596;
    *(uint8_t*)0x7fff001fee91 = t597;
    *(uint64_t*)0x7fff001fee90 = v8007;

    // 0x141961313: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v8020;

    // 0x141961322: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t598;
    *(uint8_t*)0x7fff001fef2e = t599;
    *(uint8_t*)0x7fff001fef2d = t600;
    *(uint8_t*)0x7fff001fef2c = t601;
    *(uint8_t*)0x7fff001fef2b = t602;
    *(uint8_t*)0x7fff001fef2a = t603;
    *(uint8_t*)0x7fff001fef29 = t604;
    *(uint64_t*)0x7fff001fef28 = v8033;

    // 0x14196132a: mov qword ptr [r12 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v7533;

    // 0x141961332: mov qword ptr [r12 + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v7839;

    // 0x14196133a: adc edx, 0
    *(bytes<0>*)<sym> = t605;

    // 0x14196133d: sub edx, r9d
    *(bytes<0>*)<sym> = t606;

    // 0x141961340: add edx, 0xf4854
    *(bytes<0>*)<sym> = t607;

    // 0x14196137f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8145;

    // 0x141961410: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t608;
    *(uint8_t*)0x7fff001fefb6 = t609;
    *(uint8_t*)0x7fff001fefb5 = t610;
    *(uint8_t*)0x7fff001fefb4 = t611;
    *(uint8_t*)0x7fff001fefb3 = t612;
    *(uint8_t*)0x7fff001fefb2 = t613;
    *(uint8_t*)0x7fff001fefb1 = t614;
    *(uint64_t*)0x7fff001fefb0 = v8306;

    // 0x141961482: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8429;

    // 0x14196149b: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v8458;

    // 0x142840652: push rbp
    *(uint8_t*)0x7fff001fee37 = t615;
    *(uint8_t*)0x7fff001fee36 = t616;
    *(uint8_t*)0x7fff001fee35 = t617;
    *(uint8_t*)0x7fff001fee34 = t618;
    *(uint8_t*)0x7fff001fee33 = t619;
    *(uint8_t*)0x7fff001fee32 = t620;
    *(uint8_t*)0x7fff001fee31 = t621;
    *(uint64_t*)0x7fff001fee30 = v8597;

    // 0x14284065d: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v7970;

    // 0x14284066c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x33;
    *(uint8_t*)0x7fff001fed6e = 0x26;
    *(uint8_t*)0x7fff001fed6d = 0x43;
    *(uint8_t*)0x7fff001fed6c = 0xe5;
    *(uint8_t*)0x7fff001fed6b = 0x1d;
    *(uint8_t*)0x7fff001fed6a = 0xc8;
    *(uint8_t*)0x7fff001fed69 = 0x90;
    *(uint64_t*)0x7fff001fed68 = v8635;

    // 0x142840687: cmp r8, rax
    *(bytes<0>*)<sym> = 0x617e70f51755ec0a;

    // 0x14284068a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xfb;
    *(uint8_t*)0x7fff001fee06 = 0x79;
    *(uint8_t*)0x7fff001fee05 = 0x67;
    *(uint8_t*)0x7fff001fee04 = 0xa;
    *(uint8_t*)0x7fff001fee03 = 0xd7;
    *(uint8_t*)0x7fff001fee02 = 0x6d;
    *(uint8_t*)0x7fff001fee01 = 0xf6;
    *(uint64_t*)0x7fff001fee00 = v8648;

    // 0x1428406c6: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x80;

    // 0x1428406e3: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142840727: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8850;

    // 0x14284072f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v8869;

    // 0x142840740: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x142840757: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x142840778: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v8991;

    // 0x142840789: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1428407a0: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x1428407c1: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v9113;

    // 0x1428407d2: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1428407e9: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x14284080a: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3;
    *(uint64_t*)0x7fff001fed70 = v9235;

    // 0x14284081b: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0xa0;

    // 0x142840830: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14284084d: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3;
    *(uint64_t*)0x7fff001fed78 = v9350;

    // 0x142840861: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x142840878: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x142840899: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3;
    *(uint64_t*)0x7fff001fed80 = v9472;

    // 0x1428408ad: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0xb0;

    // 0x1428408c2: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428408ec: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xb8;

    // 0x142840904: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142840927: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9593;

    // 0x14284092d: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xc0;

    // 0x14284093c: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142840a86: cmp r14, rax
    *(bytes<0>*)<sym> = t622;

    // 0x142840a91: and eax, r11d
    *(bytes<0>*)<sym> = t623;

    // 0x142840a9b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t624;
    *(uint8_t*)0x7fff001fedce = t625;
    *(uint8_t*)0x7fff001fedcd = t626;
    *(uint8_t*)0x7fff001fedcc = t627;
    *(uint8_t*)0x7fff001fedcb = t628;
    *(uint8_t*)0x7fff001fedca = t629;
    *(uint8_t*)0x7fff001fedc9 = t630;
    *(uint64_t*)0x7fff001fedc8 = v10161;

    // 0x142840aa7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10178;

    // 0x142840b7b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t631;
    *(uint8_t*)0x7fff001fedd6 = t632;
    *(uint8_t*)0x7fff001fedd5 = t633;
    *(uint8_t*)0x7fff001fedd4 = t634;
    *(uint8_t*)0x7fff001fedd3 = t635;
    *(uint8_t*)0x7fff001fedd2 = t636;
    *(uint8_t*)0x7fff001fedd1 = t637;
    *(uint64_t*)0x7fff001fedd0 = v10403;

    // 0x142840b82: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142840baf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x2f;
    *(uint8_t*)0x7fff001fedf6 = 0xd;
    *(uint8_t*)0x7fff001fedf5 = 0xfc;
    *(uint8_t*)0x7fff001fedf4 = 0x48;
    *(uint8_t*)0x7fff001fedf3 = 0xe2;
    *(uint8_t*)0x7fff001fedf2 = 0x2d;
    *(uint8_t*)0x7fff001fedf1 = 0x2;
    *(uint64_t*)0x7fff001fedf0 = v10469;

    // 0x142840bb8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t638;
    *(uint8_t*)0x7fff001fedee = t639;
    *(uint8_t*)0x7fff001feded = t640;
    *(uint8_t*)0x7fff001fedec = t641;
    *(uint8_t*)0x7fff001fedeb = t642;
    *(uint8_t*)0x7fff001fedea = t643;
    *(uint8_t*)0x7fff001fede9 = t644;
    *(uint64_t*)0x7fff001fede8 = v10482;

    // 0x142840bc1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v10495;

    // 0x142840bca: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t645;
    *(uint8_t*)0x7fff001fedde = t646;
    *(uint8_t*)0x7fff001feddd = t647;
    *(uint8_t*)0x7fff001feddc = t648;
    *(uint8_t*)0x7fff001feddb = t649;
    *(uint8_t*)0x7fff001fedda = t650;
    *(uint8_t*)0x7fff001fedd9 = t651;
    *(uint64_t*)0x7fff001fedd8 = v10508;

    // 0x142840bd6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t652;
    *(uint8_t*)0x7fff001fedc6 = t653;
    *(uint8_t*)0x7fff001fedc5 = t654;
    *(uint8_t*)0x7fff001fedc4 = t655;
    *(uint8_t*)0x7fff001fedc3 = t656;
    *(uint8_t*)0x7fff001fedc2 = t657;
    *(uint8_t*)0x7fff001fedc1 = t658;
    *(uint64_t*)0x7fff001fedc0 = v10521;

    // 0x142840be2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v10534;

    // 0x142840bf1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t659;
    *(uint8_t*)0x7fff001fedb6 = t660;
    *(uint8_t*)0x7fff001fedb5 = t661;
    *(uint8_t*)0x7fff001fedb4 = t662;
    *(uint8_t*)0x7fff001fedb3 = t663;
    *(uint8_t*)0x7fff001fedb2 = t664;
    *(uint8_t*)0x7fff001fedb1 = t665;
    *(uint64_t*)0x7fff001fedb0 = v10547;

    // 0x142840bfd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10560;

    // 0x142840c09: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t666;
    *(uint8_t*)0x7fff001fedae = t667;
    *(uint8_t*)0x7fff001fedad = t668;
    *(uint8_t*)0x7fff001fedac = t669;
    *(uint8_t*)0x7fff001fedab = t670;
    *(uint8_t*)0x7fff001fedaa = t671;
    *(uint8_t*)0x7fff001feda9 = t672;
    *(uint64_t*)0x7fff001feda8 = v10573;

    // 0x142840c18: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t673;
    *(uint8_t*)0x7fff001feda6 = t674;
    *(uint8_t*)0x7fff001feda5 = t675;
    *(uint8_t*)0x7fff001feda4 = t676;
    *(uint8_t*)0x7fff001feda3 = t677;
    *(uint8_t*)0x7fff001feda2 = t678;
    *(uint8_t*)0x7fff001feda1 = t679;
    *(uint64_t*)0x7fff001feda0 = v10586;

    // 0x142840c2e: mov qword ptr [r14 + rdx], rcx
    *(uint64_t*)0x7fff001ff080 = v10599;

    // 0x142840c49: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfb1fd95d2b1ac69b;

    // 0x142840c57: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10655;

    // 0x142840c6e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10674;

    // 0x142840c95: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10699;

    // 0x142840ca6: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10718;

    // 0x142840d3c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t680;
    *(uint8_t*)0x7fff001fee46 = t681;
    *(uint8_t*)0x7fff001fee45 = t682;
    *(uint8_t*)0x7fff001fee44 = t683;
    *(uint8_t*)0x7fff001fee43 = t684;
    *(uint8_t*)0x7fff001fee42 = t685;
    *(uint8_t*)0x7fff001fee41 = t686;
    *(uint64_t*)0x7fff001fee40 = v10866;

    // 0x142840d40: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t687;
    *(uint8_t*)0x7fff001fee4e = t688;
    *(uint8_t*)0x7fff001fee4d = t689;
    *(uint8_t*)0x7fff001fee4c = t690;
    *(uint8_t*)0x7fff001fee4b = t691;
    *(uint8_t*)0x7fff001fee4a = t692;
    *(uint8_t*)0x7fff001fee49 = t693;
    *(uint64_t*)0x7fff001fee48 = v10893;

    // 0x142840d53: mov qword ptr [r12 + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v10937;

    // 0x142840d66: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t694;
    *(uint8_t*)0x7fff001fee96 = t695;
    *(uint8_t*)0x7fff001fee95 = t696;
    *(uint8_t*)0x7fff001fee94 = t697;
    *(uint8_t*)0x7fff001fee93 = t698;
    *(uint8_t*)0x7fff001fee92 = t699;
    *(uint8_t*)0x7fff001fee91 = t700;
    *(uint64_t*)0x7fff001fee90 = v10970;

    // 0x142840d79: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t701;
    *(uint8_t*)0x7fff001feece = t702;
    *(uint8_t*)0x7fff001feecd = t703;
    *(uint8_t*)0x7fff001feecc = t704;
    *(uint8_t*)0x7fff001feecb = t705;
    *(uint8_t*)0x7fff001feeca = t706;
    *(uint8_t*)0x7fff001feec9 = t707;
    *(uint64_t*)0x7fff001feec8 = v11003;

    // 0x142840d9d: mov qword ptr [r12 + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v11034;

    // 0x142840dc1: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v11073;

    // 0x142840dd7: mov qword ptr [r12 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t708;
    *(uint8_t*)0x7fff001fef3e = t709;
    *(uint8_t*)0x7fff001fef3d = t710;
    *(uint8_t*)0x7fff001fef3c = t711;
    *(uint8_t*)0x7fff001fef3b = t712;
    *(uint8_t*)0x7fff001fef3a = t713;
    *(uint8_t*)0x7fff001fef39 = t714;
    *(uint64_t*)0x7fff001fef38 = v11106;

    // 0x142840de9: mov qword ptr [r12 + 0x120], r11
    *(uint64_t*)0x7fff001fef60 = v11137;

    // 0x142840e06: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t715;
    *(uint8_t*)0x7fff001fef96 = t716;
    *(uint8_t*)0x7fff001fef95 = t717;
    *(uint8_t*)0x7fff001fef94 = t718;
    *(uint8_t*)0x7fff001fef93 = t719;
    *(uint8_t*)0x7fff001fef92 = t720;
    *(uint8_t*)0x7fff001fef91 = t721;
    *(uint64_t*)0x7fff001fef90 = v11172;

    // 0x142840e23: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t722;
    *(uint8_t*)0x7fff001fef9e = t723;
    *(uint8_t*)0x7fff001fef9d = t724;
    *(uint8_t*)0x7fff001fef9c = t725;
    *(uint8_t*)0x7fff001fef9b = t726;
    *(uint8_t*)0x7fff001fef9a = t727;
    *(uint8_t*)0x7fff001fef99 = t728;
    *(uint64_t*)0x7fff001fef98 = v11207;

    // 0x142840e64: mov qword ptr [r12 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v11271;

    // 0x142840eb0: mov qword ptr [r12 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t729;
    *(uint8_t*)0x7fff001fefe6 = t730;
    *(uint8_t*)0x7fff001fefe5 = t731;
    *(uint8_t*)0x7fff001fefe4 = t732;
    *(uint8_t*)0x7fff001fefe3 = t733;
    *(uint8_t*)0x7fff001fefe2 = t734;
    *(uint8_t*)0x7fff001fefe1 = t735;
    *(uint64_t*)0x7fff001fefe0 = v11359;

    // 0x142840ec8: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v11384;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v11447;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t736;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2644;
    *(uint8_t*)0x7fff001ff086 = v2645;
    *(uint8_t*)0x7fff001ff085 = v2646;
    *(uint8_t*)0x7fff001ff084 = v2647;
    *(uint8_t*)0x7fff001ff083 = v2648;
    *(uint8_t*)0x7fff001ff082 = v2649;
    *(uint8_t*)0x7fff001ff081 = v2650;
    *(uint8_t*)0x7fff001ff07f = v8315;
    *(uint8_t*)0x7fff001ff07e = v8316;
    *(uint8_t*)0x7fff001ff07d = v8317;
    *(uint8_t*)0x7fff001ff07c = v8318;
    *(uint8_t*)0x7fff001ff07b = v8319;
    *(uint8_t*)0x7fff001ff07a = v8320;
    *(uint8_t*)0x7fff001ff079 = v8321;
    *(uint128_t*)0x7fff001ff078 = v11533;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t737;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v11216;
    *(uint8_t*)0x7fff001ff066 = v11217;
    *(uint8_t*)0x7fff001ff065 = v11218;
    *(uint8_t*)0x7fff001ff064 = v11219;
    *(uint8_t*)0x7fff001ff063 = v11220;
    *(uint8_t*)0x7fff001ff062 = v11221;
    *(uint8_t*)0x7fff001ff061 = v11222;
    *(uint8_t*)0x7fff001ff060 = v11223;
    *(uint8_t*)0x7fff001ff05f = v11181;
    *(uint8_t*)0x7fff001ff05e = v11182;
    *(uint8_t*)0x7fff001ff05d = v11183;
    *(uint8_t*)0x7fff001ff05c = v11184;
    *(uint8_t*)0x7fff001ff05b = v11185;
    *(uint8_t*)0x7fff001ff05a = v11186;
    *(uint8_t*)0x7fff001ff059 = v11187;
    *(uint128_t*)0x7fff001ff058 = v11594;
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
    *(uint128_t*)0x7fff001ff028 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t738;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2494;
    *(uint8_t*)0x7fff001ff016 = v2495;
    *(uint8_t*)0x7fff001ff015 = v2496;
    *(uint8_t*)0x7fff001ff014 = v2497;
    *(uint8_t*)0x7fff001ff013 = v2498;
    *(uint8_t*)0x7fff001ff012 = v2499;
    *(uint8_t*)0x7fff001ff011 = v2500;
    *(uint8_t*)0x7fff001ff010 = v2501;
    *(uint8_t*)0x7fff001ff00f = v2483;
    *(uint8_t*)0x7fff001ff00e = v2484;
    *(uint8_t*)0x7fff001ff00d = v2485;
    *(uint8_t*)0x7fff001ff00c = v2486;
    *(uint8_t*)0x7fff001ff00b = v2487;
    *(uint8_t*)0x7fff001ff00a = v2488;
    *(uint8_t*)0x7fff001ff009 = v2489;
    *(uint128_t*)0x7fff001ff008 = v11745;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t739;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v11115;
    *(uint8_t*)0x7fff001ff006 = v11116;
    *(uint8_t*)0x7fff001ff005 = v11117;
    *(uint8_t*)0x7fff001ff004 = v11118;
    *(uint8_t*)0x7fff001ff003 = v11119;
    *(uint8_t*)0x7fff001ff002 = v11120;
    *(uint8_t*)0x7fff001ff001 = v11121;
    *(uint8_t*)0x7fff001ff000 = v11122;
    *(uint8_t*)0x7fff001fefff = v11082;
    *(uint8_t*)0x7fff001feffe = v11083;
    *(uint8_t*)0x7fff001feffd = v11084;
    *(uint8_t*)0x7fff001feffc = v11085;
    *(uint8_t*)0x7fff001feffb = v11086;
    *(uint8_t*)0x7fff001feffa = v11087;
    *(uint8_t*)0x7fff001feff9 = v11088;
    *(uint128_t*)0x7fff001feff8 = v11776;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t740;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v8036;
    *(uint8_t*)0x7fff001feff6 = v8037;
    *(uint8_t*)0x7fff001feff5 = v8038;
    *(uint8_t*)0x7fff001feff4 = v8039;
    *(uint8_t*)0x7fff001feff3 = v8040;
    *(uint8_t*)0x7fff001feff2 = v8041;
    *(uint8_t*)0x7fff001feff1 = v8042;
    *(uint8_t*)0x7fff001feff0 = v8043;
    *(uint8_t*)0x7fff001fefef = v2431;
    *(uint8_t*)0x7fff001fefee = v2432;
    *(uint8_t*)0x7fff001fefed = v2433;
    *(uint8_t*)0x7fff001fefec = v2434;
    *(uint8_t*)0x7fff001fefeb = v2435;
    *(uint8_t*)0x7fff001fefea = v2436;
    *(uint8_t*)0x7fff001fefe9 = v2437;
    *(uint128_t*)0x7fff001fefe8 = v11807;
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
    *(uint8_t*)0x7fff001fefcc = 0x1;
    *(uint8_t*)0x7fff001fefcb = 0x40;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x3d;
    *(uint128_t*)0x7fff001fefc8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef98 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t741;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v11012;
    *(uint8_t*)0x7fff001fef96 = v11013;
    *(uint8_t*)0x7fff001fef95 = v11014;
    *(uint8_t*)0x7fff001fef94 = v11015;
    *(uint8_t*)0x7fff001fef93 = v11016;
    *(uint8_t*)0x7fff001fef92 = v11017;
    *(uint8_t*)0x7fff001fef91 = v11018;
    *(uint8_t*)0x7fff001fef8f = v2214;
    *(uint8_t*)0x7fff001fef8e = v2215;
    *(uint8_t*)0x7fff001fef8d = v2216;
    *(uint8_t*)0x7fff001fef8c = v2217;
    *(uint8_t*)0x7fff001fef8b = v2218;
    *(uint8_t*)0x7fff001fef8a = v2219;
    *(uint8_t*)0x7fff001fef89 = v2220;
    *(uint128_t*)0x7fff001fef88 = v11988;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t742;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2184;
    *(uint8_t*)0x7fff001fef66 = v2185;
    *(uint8_t*)0x7fff001fef65 = v2186;
    *(uint8_t*)0x7fff001fef64 = v2187;
    *(uint8_t*)0x7fff001fef63 = v2188;
    *(uint8_t*)0x7fff001fef62 = v2189;
    *(uint8_t*)0x7fff001fef61 = v2190;
    *(uint8_t*)0x7fff001fef5f = v10979;
    *(uint8_t*)0x7fff001fef5e = v10980;
    *(uint8_t*)0x7fff001fef5d = v10981;
    *(uint8_t*)0x7fff001fef5c = v10982;
    *(uint8_t*)0x7fff001fef5b = v10983;
    *(uint8_t*)0x7fff001fef5a = v10984;
    *(uint8_t*)0x7fff001fef59 = v10985;
    *(uint128_t*)0x7fff001fef58 = v12079;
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
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t743;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2143;
    *(uint8_t*)0x7fff001fef46 = v2144;
    *(uint8_t*)0x7fff001fef45 = v2145;
    *(uint8_t*)0x7fff001fef44 = v2146;
    *(uint8_t*)0x7fff001fef43 = v2147;
    *(uint8_t*)0x7fff001fef42 = v2148;
    *(uint8_t*)0x7fff001fef41 = v2149;
    *(uint8_t*)0x7fff001fef3f = v7997;
    *(uint8_t*)0x7fff001fef3e = v7998;
    *(uint8_t*)0x7fff001fef3d = v7999;
    *(uint8_t*)0x7fff001fef3c = v8000;
    *(uint8_t*)0x7fff001fef3b = v8001;
    *(uint8_t*)0x7fff001fef3a = v8002;
    *(uint8_t*)0x7fff001fef39 = v8003;
    *(uint128_t*)0x7fff001fef38 = v12140;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t744;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v10913;
    *(uint8_t*)0x7fff001fef16 = v10914;
    *(uint8_t*)0x7fff001fef15 = v10915;
    *(uint8_t*)0x7fff001fef14 = v10916;
    *(uint8_t*)0x7fff001fef13 = v10917;
    *(uint8_t*)0x7fff001fef12 = v10918;
    *(uint8_t*)0x7fff001fef11 = v10919;
    *(uint8_t*)0x7fff001fef0f = v10902;
    *(uint8_t*)0x7fff001fef0e = v10903;
    *(uint8_t*)0x7fff001fef0d = v10904;
    *(uint8_t*)0x7fff001fef0c = v10905;
    *(uint8_t*)0x7fff001fef0b = v10906;
    *(uint8_t*)0x7fff001fef0a = v10907;
    *(uint8_t*)0x7fff001fef09 = v10908;
    *(uint128_t*)0x7fff001fef08 = v12231;

    // 0x14278dbf4: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fef0f = t745;
    *(uint8_t*)0x7fff001fef0e = t746;
    *(uint8_t*)0x7fff001fef0d = t747;
    *(uint8_t*)0x7fff001fef0c = t748;
    *(uint8_t*)0x7fff001fef0b = t749;
    *(uint8_t*)0x7fff001fef0a = t750;
    *(uint8_t*)0x7fff001fef09 = t751;
    *(uint64_t*)0x7fff001fef08 = v12286;

    // 0x14278dc05: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0af = t752;
    *(uint8_t*)0x7fff001ff0ae = t753;
    *(uint8_t*)0x7fff001ff0ad = t754;
    *(uint8_t*)0x7fff001ff0ac = t755;
    *(uint8_t*)0x7fff001ff0ab = t756;
    *(uint8_t*)0x7fff001ff0aa = t757;
    *(uint8_t*)0x7fff001ff0a9 = t758;
    *(uint64_t*)0x7fff001ff0a8 = v12307;

    // 0x141438903: push rbp
    *(uint8_t*)0x7fff001feef7 = t759;
    *(uint8_t*)0x7fff001feef6 = t760;
    *(uint8_t*)0x7fff001feef5 = t761;
    *(uint8_t*)0x7fff001feef4 = t762;
    *(uint8_t*)0x7fff001feef3 = t763;
    *(uint8_t*)0x7fff001feef2 = t764;
    *(uint8_t*)0x7fff001feef1 = t765;
    *(uint64_t*)0x7fff001feef0 = v11443;

    // 0x141438976: mov qword ptr [rsp + 0x18], r8
    *(uint8_t*)0x7fff001fee67 = t766;
    *(uint8_t*)0x7fff001fee66 = t767;
    *(uint8_t*)0x7fff001fee65 = t768;
    *(uint8_t*)0x7fff001fee64 = t769;
    *(uint8_t*)0x7fff001fee63 = t770;
    *(uint8_t*)0x7fff001fee62 = t771;
    *(uint8_t*)0x7fff001fee61 = t772;
    *(uint64_t*)0x7fff001fee60 = v12472;

    // 0x141438982: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001feeaf = t773;
    *(uint8_t*)0x7fff001feeae = t774;
    *(uint8_t*)0x7fff001feead = t775;
    *(uint8_t*)0x7fff001feeac = t776;
    *(uint8_t*)0x7fff001feeab = t777;
    *(uint8_t*)0x7fff001feeaa = t778;
    *(uint8_t*)0x7fff001feea9 = t779;
    *(uint64_t*)0x7fff001feea8 = v12492;

    // 0x14143898d: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee5f = t780;
    *(uint8_t*)0x7fff001fee5e = t781;
    *(uint8_t*)0x7fff001fee5d = t782;
    *(uint8_t*)0x7fff001fee5c = t783;
    *(uint8_t*)0x7fff001fee5b = t784;
    *(uint8_t*)0x7fff001fee5a = t785;
    *(uint8_t*)0x7fff001fee59 = t786;
    *(uint64_t*)0x7fff001fee58 = v12513;

    // 0x1414389a9: cmp r15, rcx
    *(bytes<0>*)<sym> = t787;

    // 0x1414389ac: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fee4f = t788;
    *(uint8_t*)0x7fff001fee4f = t788;

    // 0x1414389bd: cmp r15, rcx
    *(bytes<0>*)<sym> = t789;

    // 0x1414389c3: mov r13d, r15d
    *(bytes<0>*)<sym> = t790;

    // 0x1414389c6: and r13d, 0xff
    *(bytes<0>*)<sym> = t791;

    // 0x1414389f5: and r10d, edx
    *(bytes<0>*)<sym> = t792;

    // 0x1414389fb: mov qword ptr [rsp + 0x38], r10
    *(uint8_t*)0x7fff001fee87 = t793;
    *(uint8_t*)0x7fff001fee86 = t794;
    *(uint8_t*)0x7fff001fee85 = t795;
    *(uint8_t*)0x7fff001fee84 = t796;
    *(uint8_t*)0x7fff001fee83 = t797;
    *(uint8_t*)0x7fff001fee82 = t798;
    *(uint8_t*)0x7fff001fee81 = t799;
    *(uint64_t*)0x7fff001fee80 = v12629;

    // 0x141438a17: sete byte ptr [rsp + 6]
    *(uint8_t*)0x7fff001fee4e = t800;
    *(uint8_t*)0x7fff001fee4e = t800;

    // 0x141438a58: sete byte ptr [rsp + 5]
    *(uint8_t*)0x7fff001fee4d = t801;
    *(uint8_t*)0x7fff001fee4d = t801;

    // 0x141438a97: cmp r10, rax
    *(bytes<0>*)<sym> = t802;

    // 0x141438a9d: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v12831;

    // 0x141438aac: mov qword ptr [rsp + 0x58], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v12844;

    // 0x141438ac1: mov qword ptr [rsp + 0x40], rcx
    *(uint64_t*)0x7fff001fee88 = v12875;

    // 0x141438bb2: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee7f = t803;
    *(uint8_t*)0x7fff001fee7e = t804;
    *(uint8_t*)0x7fff001fee7d = t805;
    *(uint8_t*)0x7fff001fee7c = t806;
    *(uint8_t*)0x7fff001fee7b = t807;
    *(uint8_t*)0x7fff001fee7a = t808;
    *(uint8_t*)0x7fff001fee79 = t809;
    *(uint64_t*)0x7fff001fee78 = v13158;

    // 0x141438bed: and r10d, edx
    *(bytes<0>*)<sym> = t810;

    // 0x141438bf0: mov qword ptr [rsp + 0x28], r10
    *(uint8_t*)0x7fff001fee77 = t811;
    *(uint8_t*)0x7fff001fee76 = t812;
    *(uint8_t*)0x7fff001fee75 = t813;
    *(uint8_t*)0x7fff001fee74 = t814;
    *(uint8_t*)0x7fff001fee73 = t815;
    *(uint8_t*)0x7fff001fee72 = t816;
    *(uint8_t*)0x7fff001fee71 = t817;
    *(uint64_t*)0x7fff001fee70 = v13239;

    // 0x141438c27: cmp r15, rcx
    *(bytes<0>*)<sym> = t818;

    // 0x141438d10: and r13d, edx
    *(bytes<0>*)<sym> = t819;

    // 0x141438d13: mov qword ptr [rsp + 0x20], r13
    *(uint8_t*)0x7fff001fee6f = t820;
    *(uint8_t*)0x7fff001fee6e = t821;
    *(uint8_t*)0x7fff001fee6d = t822;
    *(uint8_t*)0x7fff001fee6c = t823;
    *(uint8_t*)0x7fff001fee6b = t824;
    *(uint8_t*)0x7fff001fee6a = t825;
    *(uint8_t*)0x7fff001fee69 = t826;
    *(uint64_t*)0x7fff001fee68 = v13586;

    // 0x141438d5b: and r10d, edx
    *(bytes<0>*)<sym> = t827;

    // 0x141438d5e: mov qword ptr [rsp + 0x90], r10
    *(uint8_t*)0x7fff001feedf = t828;
    *(uint8_t*)0x7fff001feede = t829;
    *(uint8_t*)0x7fff001feedd = t830;
    *(uint8_t*)0x7fff001feedc = t831;
    *(uint8_t*)0x7fff001feedb = t832;
    *(uint8_t*)0x7fff001feeda = t833;
    *(uint8_t*)0x7fff001feed9 = t834;
    *(uint64_t*)0x7fff001feed8 = v13683;

    // 0x141438d75: mov qword ptr [rsp + 0x98], r9
    *(uint8_t*)0x7fff001feee7 = t835;
    *(uint8_t*)0x7fff001feee6 = t836;
    *(uint8_t*)0x7fff001feee5 = t837;
    *(uint8_t*)0x7fff001feee4 = t838;
    *(uint8_t*)0x7fff001feee3 = t839;
    *(uint8_t*)0x7fff001feee2 = t840;
    *(uint8_t*)0x7fff001feee1 = t841;
    *(uint64_t*)0x7fff001feee0 = v13719;

    // 0x141438da4: cmp r15, rax
    *(bytes<0>*)<sym> = t842;

    // 0x141438daf: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fee57 = t843;
    *(uint8_t*)0x7fff001fee56 = t844;
    *(uint8_t*)0x7fff001fee55 = t845;
    *(uint8_t*)0x7fff001fee54 = t846;
    *(uint8_t*)0x7fff001fee53 = t847;
    *(uint8_t*)0x7fff001fee52 = t848;
    *(uint8_t*)0x7fff001fee51 = t849;
    *(uint64_t*)0x7fff001fee50 = v13790;

    // 0x141438dcc: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee9f = t850;
    *(uint8_t*)0x7fff001fee9e = t851;
    *(uint8_t*)0x7fff001fee9d = t852;
    *(uint8_t*)0x7fff001fee9c = t853;
    *(uint8_t*)0x7fff001fee9b = t854;
    *(uint8_t*)0x7fff001fee9a = t855;
    *(uint8_t*)0x7fff001fee99 = t856;
    *(uint64_t*)0x7fff001fee98 = v12263;

    // 0x141438e7b: mov byte ptr [rsp + 4], r15b
    *(uint8_t*)0x7fff001fee4c = t857;
    *(uint8_t*)0x7fff001fee4c = t857;

    // 0x141438e83: movzx r10d, r10b
    *(bytes<0>*)<sym> = t858;
    *(bytes<0>*)<sym> = t859;

    // 0x141438e87: mov qword ptr [rsp + 0x48], r10
    *(uint8_t*)0x7fff001fee97 = t860;
    *(uint8_t*)0x7fff001fee96 = t861;
    *(uint8_t*)0x7fff001fee95 = t862;
    *(uint8_t*)0x7fff001fee94 = t863;
    *(uint8_t*)0x7fff001fee93 = t864;
    *(uint8_t*)0x7fff001fee92 = t865;
    *(uint8_t*)0x7fff001fee91 = t866;
    *(uint64_t*)0x7fff001fee90 = v14036;

    // 0x141438ed5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x328938ebaa0db524;

    // 0x141438f55: mov qword ptr [rsp + 0x68], r15
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v14192;

    // 0x141438f5d: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee57 = t867;
    *(uint8_t*)0x7fff001fee56 = t868;
    *(uint8_t*)0x7fff001fee55 = t869;
    *(uint8_t*)0x7fff001fee54 = t870;
    *(uint8_t*)0x7fff001fee53 = t871;
    *(uint8_t*)0x7fff001fee52 = t872;
    *(uint8_t*)0x7fff001fee51 = t873;
    *(uint64_t*)0x7fff001fee50 = v14318;

    // 0x141438fea: mov qword ptr [rsp + 0x88], r8
    *(uint8_t*)0x7fff001feed7 = t874;
    *(uint8_t*)0x7fff001feed6 = t875;
    *(uint8_t*)0x7fff001feed5 = t876;
    *(uint8_t*)0x7fff001feed4 = t877;
    *(uint8_t*)0x7fff001feed3 = t878;
    *(uint8_t*)0x7fff001feed2 = t879;
    *(uint8_t*)0x7fff001feed1 = t880;
    *(uint64_t*)0x7fff001feed0 = v14443;

    // 0x141438ff5: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feecf = t881;
    *(uint8_t*)0x7fff001feece = t882;
    *(uint8_t*)0x7fff001feecd = t883;
    *(uint8_t*)0x7fff001feecc = t884;
    *(uint8_t*)0x7fff001feecb = t885;
    *(uint8_t*)0x7fff001feeca = t886;
    *(uint8_t*)0x7fff001feec9 = t887;
    *(uint64_t*)0x7fff001feec8 = v14462;

    // 0x141439023: mov qword ptr [rsp + 0x70], rax
    *(uint8_t*)0x7fff001feebf = t888;
    *(uint8_t*)0x7fff001feebe = t889;
    *(uint8_t*)0x7fff001feebd = t890;
    *(uint8_t*)0x7fff001feebc = t891;
    *(uint8_t*)0x7fff001feebb = t892;
    *(uint8_t*)0x7fff001feeba = t893;
    *(uint8_t*)0x7fff001feeb9 = t894;
    *(uint64_t*)0x7fff001feeb8 = v14509;

    // 0x141439036: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fee67 = t895;
    *(uint8_t*)0x7fff001fee66 = t896;
    *(uint8_t*)0x7fff001fee65 = t897;
    *(uint8_t*)0x7fff001fee64 = t898;
    *(uint8_t*)0x7fff001fee63 = t899;
    *(uint8_t*)0x7fff001fee62 = t900;
    *(uint8_t*)0x7fff001fee61 = t901;
    *(uint64_t*)0x7fff001fee60 = v14528;

    // 0x141439050: mov qword ptr [rsp + 0x78], rbx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v14549;

    // 0x141439059: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v14562;

    // 0x1414390b0: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fee97 = t902;
    *(uint8_t*)0x7fff001fee96 = t903;
    *(uint8_t*)0x7fff001fee95 = t904;
    *(uint8_t*)0x7fff001fee94 = t905;
    *(uint8_t*)0x7fff001fee93 = t906;
    *(uint8_t*)0x7fff001fee92 = t907;
    *(uint8_t*)0x7fff001fee91 = t908;
    *(uint64_t*)0x7fff001fee90 = v14642;

    // 0x1414390dc: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v14690;

    // 0x14143912a: mov qword ptr [rsp + 0x10], r15
    *(uint8_t*)0x7fff001fee5f = t909;
    *(uint8_t*)0x7fff001fee5e = t910;
    *(uint8_t*)0x7fff001fee5d = t911;
    *(uint8_t*)0x7fff001fee5c = t912;
    *(uint8_t*)0x7fff001fee5b = t913;
    *(uint8_t*)0x7fff001fee5a = t914;
    *(uint8_t*)0x7fff001fee59 = t915;
    *(uint64_t*)0x7fff001fee58 = v14771;

    // 0x141439154: mov qword ptr [rsp + 0x40], r15
    *(uint8_t*)0x7fff001fee8f = t916;
    *(uint8_t*)0x7fff001fee8e = t917;
    *(uint8_t*)0x7fff001fee8d = t918;
    *(uint8_t*)0x7fff001fee8c = t919;
    *(uint8_t*)0x7fff001fee8b = t920;
    *(uint8_t*)0x7fff001fee8a = t921;
    *(uint8_t*)0x7fff001fee89 = t922;
    *(uint64_t*)0x7fff001fee88 = v14818;

    // 0x14143918c: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee6f = t923;
    *(uint8_t*)0x7fff001fee6e = t924;
    *(uint8_t*)0x7fff001fee6d = t925;
    *(uint8_t*)0x7fff001fee6c = t926;
    *(uint8_t*)0x7fff001fee6b = t927;
    *(uint8_t*)0x7fff001fee6a = t928;
    *(uint8_t*)0x7fff001fee69 = t929;
    *(uint64_t*)0x7fff001fee68 = v14882;

    // 0x1414391b1: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fee77 = t930;
    *(uint8_t*)0x7fff001fee76 = t931;
    *(uint8_t*)0x7fff001fee75 = t932;
    *(uint8_t*)0x7fff001fee74 = t933;
    *(uint8_t*)0x7fff001fee73 = t934;
    *(uint8_t*)0x7fff001fee72 = t935;
    *(uint8_t*)0x7fff001fee71 = t936;
    *(uint64_t*)0x7fff001fee70 = v14932;

    // 0x1414391db: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fef0f = t937;
    *(uint8_t*)0x7fff001fef0e = t938;
    *(uint8_t*)0x7fff001fef0d = t939;
    *(uint8_t*)0x7fff001fef0c = t940;
    *(uint8_t*)0x7fff001fef0b = t941;
    *(uint8_t*)0x7fff001fef0a = t942;
    *(uint8_t*)0x7fff001fef09 = t943;
    *(uint64_t*)0x7fff001fef08 = v14974;

    // 0x1414391de: mov qword ptr [rbx + 8], rbp
    *(uint8_t*)0x7fff001fef17 = t944;
    *(uint8_t*)0x7fff001fef16 = t945;
    *(uint8_t*)0x7fff001fef15 = t946;
    *(uint8_t*)0x7fff001fef14 = t947;
    *(uint8_t*)0x7fff001fef13 = t948;
    *(uint8_t*)0x7fff001fef12 = t949;
    *(uint8_t*)0x7fff001fef11 = t950;
    *(uint64_t*)0x7fff001fef10 = v14972;

    // 0x141439217: mov qword ptr [rbx + 0xa8], rbp
    *(uint8_t*)0x7fff001fefb7 = t951;
    *(uint8_t*)0x7fff001fefb6 = t952;
    *(uint8_t*)0x7fff001fefb5 = t953;
    *(uint8_t*)0x7fff001fefb4 = t954;
    *(uint8_t*)0x7fff001fefb3 = t955;
    *(uint8_t*)0x7fff001fefb2 = t956;
    *(uint8_t*)0x7fff001fefb1 = t957;
    *(uint64_t*)0x7fff001fefb0 = v15032;

    // 0x141439254: mov qword ptr [rbx + 0xf0], r14
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v15103;

    // 0x141439260: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001ff00f = t958;
    *(uint8_t*)0x7fff001ff00e = t959;
    *(uint8_t*)0x7fff001ff00d = t960;
    *(uint8_t*)0x7fff001ff00c = t961;
    *(uint8_t*)0x7fff001ff00b = t962;
    *(uint8_t*)0x7fff001ff00a = t963;
    *(uint8_t*)0x7fff001ff009 = t964;
    *(uint64_t*)0x7fff001ff008 = v15122;

    // 0x141439280: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v15163;

    // 0x141439299: movzx eax, al
    *(bytes<0>*)<sym> = t965;
    *(bytes<0>*)<sym> = t966;

    // 0x1414392a4: and ecx, eax
    *(bytes<0>*)<sym> = t967;

    // 0x1414392cf: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001ff07f = t968;
    *(uint8_t*)0x7fff001ff07e = t969;
    *(uint8_t*)0x7fff001ff07d = t970;
    *(uint8_t*)0x7fff001ff07c = t971;
    *(uint8_t*)0x7fff001ff07b = t972;
    *(uint8_t*)0x7fff001ff07a = t973;
    *(uint8_t*)0x7fff001ff079 = t974;
    *(uint64_t*)0x7fff001ff078 = v15251;

    // 0x14143931a: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001ff0a7 = t975;
    *(uint8_t*)0x7fff001ff0a6 = t976;
    *(uint8_t*)0x7fff001ff0a5 = t977;
    *(uint8_t*)0x7fff001ff0a4 = t978;
    *(uint8_t*)0x7fff001ff0a3 = t979;
    *(uint8_t*)0x7fff001ff0a2 = t980;
    *(uint8_t*)0x7fff001ff0a1 = t981;
    *(uint64_t*)0x7fff001ff0a0 = v15330;

    // 0x1404659ec: call 0x14038d18e
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x46;
    *(uint8_t*)0x7fff001fef01 = 0x59;
    *(uint64_t*)0x7fff001fef00 = 0x1404659f1;
```
