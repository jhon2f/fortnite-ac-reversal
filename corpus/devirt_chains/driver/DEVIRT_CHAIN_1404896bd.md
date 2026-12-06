# Devirtualized pseudocode — chain driver_1404896bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404896bd` |
| seed | `0xb2deb0cd7ad6979d` |
| insns_emulated | `4000` |
| expected_insns | `900` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd253f6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1982 |
| raw mem_writes | 5869 |
| stmts after lifting | 4375 |
| constant-only writes before fold | 2476 |
| constant-only writes after fold  | 2476 |
| byte-stores coalesced | 236 |
| stmts killed by DCE | 1684 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd253f8
```

## CSE common sub-expressions

```
    t1 = (v2798 + v2053)
    t2 = (v2888 - v2878)
    t3 = (v2898 + v2890)
    t4 = (v4399 ^ v4395)
    t5 = (v4401 * v4395)
    t6 = (v4412 >> 0x3c)
    t7 = (v4421 >> 0x20)
    t8 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
    t9 = (v4430 ^ v4408)
   t10 = (v4459 * v4395)
   t11 = (v4472 ^ v4470)
   t12 = (v4474 * v4470)
   t13 = (v4485 >> 0x3c)
   t14 = (v4494 >> 0x20)
   t15 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t16 = (v4503 ^ v4481)
   t17 = (v4510 * v4470)
   t18 = (v4466 ^ v4517)
   t19 = (v4530 ^ v4528)
   t20 = (v4532 * v4528)
   t21 = (v4543 >> 0x3c)
   t22 = (v4552 >> 0x20)
   t23 = (v4554 >> (zext<64>(extract<7:0>(v4545)) & 0x3f))
   t24 = (v4568 ^ v4521)
   t25 = (v4561 ^ v4539)
   t26 = (v4577 * v4528)
   t27 = (v4584 ^ v4517)
   t28 = (v4595 ^ v4588)
   t29 = (v4597 | v4570)
   t30 = concat(0x0, ((v4630 == 1) ? 0x1 : 0x0))
   t31 = (v4636 ^ v4634)
   t32 = (v4640 * v4634)
   t33 = (v4651 >> 0x3c)
   t34 = (v4660 >> 0x20)
   t35 = (v4662 >> (zext<64>(extract<7:0>(v4653)) & 0x3f))
   t36 = (v4669 ^ v4647)
   t37 = (v4676 * v4634)
   t38 = (v4683 ^ v4517)
   t39 = concat(0x0, ((v4709 == 1) ? 0x1 : 0x0))
   t40 = (v4717 ^ v4715)
   t41 = (v4719 * v4715)
   t42 = (v4730 >> 0x3c)
   t43 = (v4739 >> 0x20)
   t44 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t45 = zext<?>(v4755)
   t46 = (v4748 ^ v4726)
   t47 = (v4774 * v4715)
   t48 = (v4781 ^ v4517)
   t49 = (v4785 - v4614)
   t50 = (v4800 + v4792)
   t51 = (v4802 * v4756)
   t52 = (v4810 + v4614)
   t53 = (v5033 - v4856)
   t54 = (v5228 - v4856)
   t55 = (v5246 + v5238)
   t56 = (v5327 - v4856)
   t57 = (v5373 + v5365)
   t58 = (v5452 - v5402)
   t59 = (v5820 - v4856)
   t60 = (v5862 + v5854)
   t61 = (v4856 + v3343)
   t62 = (v5904 + v5896)
   t63 = (v5978 * v5980)
   t64 = (v5986 * v5980)
   t65 = (v6020 | v3246)
   t66 = (v5992 * v6029)
   t67 = (v6040 - v6036)
   t68 = (v5982 - v6050)
   t69 = (v5988 - v6050)
   t70 = (v6296 + v6304)
   t71 = (v6312 * v6304)
   t72 = (v6314 + v6296)
   t73 = (v6318 - v6308)
   t74 = (v6308 + v6287)
   t75 = (v6342 + v6334)
   t76 = (v6375 * v6377)
   t77 = (v6393 * v6385)
   t78 = (v5970 - v6395)
   t79 = (v6385 - v6413)
   t80 = (v6379 - v6413)
   t81 = (v6612 * v6614)
   t82 = (v6614 - v6605)
   t83 = (v6620 + v6628)
   t84 = (v6029 * v6630)
   t85 = (v6605 + v6638)
   t86 = (v6596 - v6642)
   t87 = (v6680 + v6661)
   t88 = (v6630 - v6638)
   t89 = (v6616 - v6642)
   t90 = (v6734 + v6628)
   t91 = (v6845 * v4756)
   t92 = (v6839 - v6853)
   t93 = (v6865 + v6857)
   t94 = (v6887 + v6879)
   t95 = (v6909 + v6901)
   t96 = (v6931 + v6923)
   t97 = (v6973 * v6975)
   t98 = -(v7037)
   t99 = (v7053 - v7037)
  t100 = (v7071 + v7063)
  t101 = (v7150 + v7142)
  t102 = (v7232 + v6853)
  t103 = (v7264 + v5918)
  t104 = (v7282 + v7272)
  t105 = (v7363 - v7333)
  t106 = (v7510 ^ v7508)
  t107 = (v7512 * v7508)
  t108 = (v7523 >> 0x3c)
  t109 = (v7532 >> 0x20)
  t110 = (v7534 >> (zext<64>(extract<7:0>(v7525)) & 0x3f))
  t111 = (v7541 ^ v7519)
  t112 = (v7548 * v7508)
  t113 = (v7561 ^ v7559)
  t114 = (v7563 * v7559)
  t115 = (v7574 >> 0x3c)
  t116 = (v7583 >> 0x20)
  t117 = (v7585 >> (zext<64>(extract<7:0>(v7576)) & 0x3f))
  t118 = (v7601 ^ v7599)
  t119 = (v7603 * v7599)
  t120 = (v7614 >> 0x3c)
  t121 = (v7623 >> 0x20)
  t122 = (v7625 >> (zext<64>(extract<7:0>(v7616)) & 0x3f))
  t123 = (v7592 ^ v7570)
  t124 = (v7639 * v7559)
  t125 = (v7632 ^ v7610)
  t126 = (v7650 * v7599)
  t127 = (v7663 ^ v7661)
  t128 = (v7665 * v7661)
  t129 = (v7676 >> 0x3c)
  t130 = (v7685 >> 0x20)
  t131 = (v7687 >> (zext<64>(extract<7:0>(v7678)) & 0x3f))
  t132 = (v7694 ^ v7672)
  t133 = (v7701 * v7661)
  t134 = (v7646 ^ v7555)
  t135 = (v7657 ^ v7555)
  t136 = (v7708 ^ v7555)
  t137 = concat(0x0, ((v7792 == 0) ? 0x1 : 0x0))
  t138 = concat(0x0, ((v7792 == 1) ? 0x1 : 0x0))
  t139 = (v7809 ^ v7756)
  t140 = concat(0x0, ((v7823 == 0) ? 0x1 : 0x0))
  t141 = (v7838 ^ v7749)
  t142 = concat(0x0, ((v7852 == 0) ? 0x1 : 0x0))
  t143 = (v7847 | v7818)
  t144 = concat(0x0, ((v7879 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v7883)
  t146 = (v7895 & v7893)
  t147 = (v7897 + v7897)
  t148 = (v7893 + v7346)
  t149 = (v7912 - v7904)
  t150 = (v7943 & v7941)
  t151 = (v7931 & v7941)
  t152 = (v7933 & v7941)
  t153 = (v7966 >> 0x29)
  t154 = (v7346 >> 0x28)
  t155 = zext<?>(v7982)
  t156 = concat(0x0, (((~(v7999) & ~(v8003)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v8007)
  t158 = zext<?>(v8023)
  t159 = zext<?>(v8032)
  t160 = zext<?>(v8041)
  t161 = (v8042 << 0x29)
  t162 = (v8050 | v7959)
  t163 = (v8440 * v7891)
  t164 = (v8468 * v8453)
  t165 = (v8470 - v8057)
  t166 = (v8311 + v8474)
  t167 = (v8631 * v8309)
  t168 = (v8659 * v8644)
  t169 = (v8676 - v8309)
  t170 = (v9627 ^ v9623)
  t171 = (v9629 * v9623)
  t172 = (v9640 >> 0x3c)
  t173 = (v9649 >> 0x20)
  t174 = (v9651 >> (zext<64>(extract<7:0>(v9642)) & 0x3f))
  t175 = (v9658 ^ v9636)
  t176 = (v9665 * v9623)
  t177 = (v9672 ^ v7555)
  t178 = (v9800 + v9683)
  t179 = (v9802 * v7891)
  t180 = (v9838 - v9810)
  t181 = (v9848 + v9810)
  t182 = (v10160 - v10167)
  t183 = (v10183 + v10175)
  t184 = (v10355 - v10217)
  t185 = (v10722 - v10217)
  t186 = (v10740 + v10732)
  t187 = (v9625 ^ v10750)
  t188 = (v10754 * v10750)
  t189 = (v10765 >> 0x3c)
  t190 = (v10774 >> 0x20)
  t191 = (v10776 >> (zext<64>(extract<7:0>(v10767)) & 0x3f))
  t192 = (v10792 ^ v10790)
  t193 = (v10796 * v10790)
  t194 = (v10807 >> 0x3c)
  t195 = (v10816 >> 0x20)
  t196 = (v10818 >> (zext<64>(extract<7:0>(v10809)) & 0x3f))
  t197 = (v10783 ^ v10761)
  t198 = (v10832 * v10750)
  t199 = (v10825 ^ v10803)
  t200 = (v10843 * v10790)
  t201 = (v10899 - v10891)
  t202 = (v10839 ^ v10850)
  t203 = (v10951 ^ v10947)
  t204 = (v10953 * v10947)
  t205 = (v10964 >> 0x3c)
  t206 = (v10973 >> 0x20)
  t207 = (v10975 >> (zext<64>(extract<7:0>(v10966)) & 0x3f))
  t208 = (v10982 ^ v10960)
  t209 = (v11012 * v10947)
  t210 = (v11019 ^ v10850)
  t211 = concat(0x4fd4db618b0900, ((v11038 == 1) ? 0x1 : 0x0))
  t212 = (v11044 ^ v11042)
  t213 = (v11046 * v11042)
  t214 = (v11057 >> 0x3c)
  t215 = (v11066 >> 0x20)
  t216 = (v11068 >> (zext<64>(extract<7:0>(v11059)) & 0x3f))
  t217 = (v11075 ^ v11053)
  t218 = (v11105 * v11042)
  t219 = (v11112 ^ v10850)
  t220 = concat(extract<63:8>(v11053), ((v11131 == 1) ? 0x1 : 0x0))
  t221 = (v11141 ^ v11139)
  t222 = (v11143 * v11139)
  t223 = (v11154 >> 0x3c)
  t224 = (v11163 >> 0x20)
  t225 = (v11165 >> (zext<64>(extract<7:0>(v11156)) & 0x3f))
  t226 = (v11172 ^ v11150)
  t227 = (v11202 * v11139)
  t228 = (v11209 ^ v10850)
  t229 = (v11213 - v10217)
  t230 = (v11252 + v11244)
  t231 = (v10891 + v8151)
  t232 = (v11278 + v11270)
  t233 = zext<?>(v11288)
  t234 = concat(extract<63:8>(v11289), (((v11038 == 1) ? 0x1 : 0x0) & ((v10941 == 1) ? 0x1 : 0x0)))
  t235 = concat(extract<63:8>(v11289), ((((v11038 == 1) ? 0x1 : 0x0) & ((v10941 == 1) ? 0x1 : 0x0)) & ((v11131 == 1) ? 0x1 : 0x0)))
  t236 = zext<?>(v11306)
  t237 = (v11350 * v8453)
  t238 = (v11400 - v11396)
  t239 = (v11384 + v11425)
  t240 = (v11418 + v11427)
  t241 = (v11429 - v11396)
  t242 = (v11453 + v11445)
  t243 = (v11465 + v11384)
  t244 = (v11469 - v11396)
  t245 = (v11505 + v11497)
  t246 = (v11517 + v11427)
  t247 = (v11352 + v8057)
  t248 = (v11532 + v11396)
  t249 = (v11524 - v11396)
  t250 = (v11594 + v11586)
  t251 = (v11681 | v7825)
  t252 = (v11690 | v11683)
  t253 = concat(0x4fd4db618b0900, (((v11038 == 1) ? 0x1 : 0x0) & ((v11131 == 1) ? 0x1 : 0x0)))
  t254 = concat(0x4fd4db618b0900, ((((v11038 == 1) ? 0x1 : 0x0) & ((v11131 == 1) ? 0x1 : 0x0)) & ((v10941 == 1) ? 0x1 : 0x0)))
  t255 = zext<?>(v11799)
  t256 = zext<?>(v11802)
  t257 = (v11728 | v11394)
  t258 = (v11849 * v11842)
  t259 = (v11855 * v11868)
  t260 = extract<127:64>((zext<?>(v11855) * 0xb9fa58e218f39ce0))
  t261 = (v11871 + v11851)
  t262 = (v11870 + v11883)
  t263 = ((v11893 + v11875) + zext<?>(v11887))
  t264 = (v11983 * v11985)
  t265 = (v11991 * v11987)
  t266 = (v11997 * v11987)
  t267 = (v11993 + v11985)
  t268 = (v12013 - v12011)
  t269 = (v12023 + v12015)
  t270 = (v11999 - v12033)
  t271 = (v12057 + v12015)
  t272 = (v12064 - v12033)
  t273 = (v12088 + v12080)
  t274 = (v12100 + v12015)
  t275 = (v12003 + v12033)
  t276 = (v12107 - v12033)
  t277 = (v12177 + v12169)
  t278 = (v12250 * v12252)
  t279 = (v12258 * v12252)
  t280 = (v12264 * v12260)
  t281 = (v12266 + v12254)
  t282 = (v12278 * v12252)
  t283 = (v12284 * v12260)
  t284 = (v12286 + v12280)
  t285 = (v12344 + v12270)
  t286 = (v12378 * v12380)
  t287 = (v12380 * v12386)
  t288 = extract<127:64>((zext<?>(v12380) * 0x21775c40bb79b9d8))
  t289 = (v12389 + v12382)
  t290 = (v12388 + v12401)
  t291 = ((v12411 + v12393) + zext<?>(v12405))
  t292 = (v12476 - v12478)
  t293 = (v12337 | v11981)
  t294 = (v12488 * v12480)
  t295 = (v12495 + v12478)
  t296 = zext<?>(v12670)
  t297 = zext<?>(v12678)
  t298 = zext<?>(v12695)
  t299 = zext<?>(v12700)
  t300 = zext<?>(v12708)
  t301 = (v12732 >> 0x1c)
  t302 = zext<?>(v12743)
  t303 = zext<?>(v12746)
  t304 = zext<?>(v12754)
  t305 = zext<?>(v12757)
  t306 = concat(0x0, (((~(v12791) & ~(v12795)) == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v12809)
  t308 = zext<?>(v12825)
  t309 = zext<?>(v12834)
  t310 = (v12826 << 0x1c)
  t311 = (v12856 >> 0x38)
  t312 = concat(0x0, extract<7:0>(v12858))
  t313 = concat(extract<63:8>(v12747), 0x0)
  t314 = concat(0x0, (((~(v12969) & ~(v12973)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v13122)
  t316 = zext<?>(v13131)
  t317 = concat(extract<63:8>(v13132), ((v13145 == 1) ? 0x1 : 0x0))
  t318 = concat(0x0, ((((~(v12791) & ~(v12795)) == 1) ? 0x1 : 0x0) & ((v13145 == 1) ? 0x1 : 0x0)))
  t319 = concat(0x0, (((((~(v12791) & ~(v12795)) == 1) ? 0x1 : 0x0) & ((v13145 == 1) ? 0x1 : 0x0)) | (((~(v12969) & ~(v12973)) == 1) ? 0x1 : 0x0)))
  t320 = concat(0x0, ((((((~(v12791) & ~(v12795)) == 1) ? 0x1 : 0x0) & ((v13145 == 1) ? 0x1 : 0x0)) | (((~(v12969) & ~(v12973)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12858)))
  t321 = zext<?>(v13171)
  t322 = concat(extract<63:16>(v13172), (zext<16>(((((((~(v12791) & ~(v12795)) == 1) ? 0x1 : 0x0) & ((v13145 == 1) ? 0x1 : 0x0)) | (((~(v12969) & ~(v12973)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12858))) * 0xff))
  t323 = (v13198 & v12849)
  t324 = concat(0x0, (extract<7:0>(v12858) + extract<7:0>((zext<16>(((((((~(v12791) & ~(v12795)) == 1) ? 0x1 : 0x0) & ((v13145 == 1) ? 0x1 : 0x0)) | (((~(v12969) & ~(v12973)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12858))) * 0xff))))
  t325 = zext<?>(v13216)
  t326 = (v13217 << 0x38)
  t327 = (v13200 | v13219)
  t328 = (v13274 - v13226)
  t329 = (v13371 - v13226)
  t330 = (v13511 * v8644)
  t331 = (v13513 + v8309)
  t332 = (v13533 * v13535)
  t333 = (v13541 + v13537)
  t334 = (v13555 - v13529)
  t335 = (v13537 - v13551)
  t336 = (v13573 + v13565)
  t337 = (v13595 + v13602)
  t338 = (v13604 - v13529)
  t339 = (v13628 + v13620)
  t340 = (v13644 + v13602)
  t341 = (v13517 + v13529)
  t342 = (v13651 - v13529)
  t343 = (v13699 + v13691)
  t344 = (v13774 - v13772)
  t345 = (v13784 + v13776)
  t346 = (v13772 + v8151)
  t347 = (v13804 + v13802)
  t348 = (v13839 * v13535)
  t349 = (v13853 + v13845)
  t350 = (v13875 + v13867)
  t351 = (v13897 + v13889)
  t352 = (v13919 + v13911)
  t353 = (v13841 + v8075)
  t354 = (v13933 + v13551)
  t355 = (v13989 + v13981)
  t356 = (v13991 + v11331)
  t357 = (v14175 * v14173)
  t358 = (v14181 >> 0x20)
  t359 = (v14190 >> 0x3c)
  t360 = (v14183 >> (zext<64>(extract<7:0>(v14192)) & 0x3f))
  t361 = (v14199 ^ v14177)
  t362 = (v14208 * v14173)
  t363 = (v14215 ^ v14169)
  t364 = (v14171 << 0x30)
  t365 = (v14226 | v14065)
  t366 = (v14240 * v14219)
  t367 = -(v14242)
  t368 = (v14258 * v14219)
  t369 = (v14264 ^ v14169)
  t370 = (v14266 ^ v14260)
  t371 = (v14280 * v14219)
  t372 = (v14286 - v14282)
  t373 = extract<63:56>(v2048)
  t374 = extract<55:48>(v2048)
  t375 = extract<47:40>(v2048)
  t376 = extract<39:32>(v2048)
  t377 = extract<31:24>(v2048)
  t378 = extract<23:16>(v2048)
  t379 = extract<15:8>(v2048)
  t380 = extract<63:56>(v2050)
  t381 = extract<55:48>(v2050)
  t382 = extract<47:40>(v2050)
  t383 = extract<39:32>(v2050)
  t384 = extract<31:24>(v2050)
  t385 = extract<23:16>(v2050)
  t386 = extract<15:8>(v2050)
  t387 = extract<63:56>(v2054)
  t388 = extract<55:48>(v2054)
  t389 = extract<47:40>(v2054)
  t390 = extract<39:32>(v2054)
  t391 = extract<31:24>(v2054)
  t392 = extract<23:16>(v2054)
  t393 = extract<15:8>(v2054)
  t394 = extract<63:56>(v2058)
  t395 = extract<55:48>(v2058)
  t396 = extract<47:40>(v2058)
  t397 = extract<39:32>(v2058)
  t398 = extract<31:24>(v2058)
  t399 = extract<23:16>(v2058)
  t400 = extract<15:8>(v2058)
  t401 = extract<63:56>(v2056)
  t402 = extract<55:48>(v2056)
  t403 = extract<47:40>(v2056)
  t404 = extract<39:32>(v2056)
  t405 = extract<31:24>(v2056)
  t406 = extract<23:16>(v2056)
  t407 = extract<15:8>(v2056)
  t408 = extract<63:56>(v2051)
  t409 = extract<55:48>(v2051)
  t410 = extract<47:40>(v2051)
  t411 = extract<39:32>(v2051)
  t412 = extract<31:24>(v2051)
  t413 = extract<23:16>(v2051)
  t414 = extract<15:8>(v2051)
  t415 = extract<63:56>(v2053)
  t416 = extract<55:48>(v2053)
  t417 = extract<47:40>(v2053)
  t418 = extract<39:32>(v2053)
  t419 = extract<31:24>(v2053)
  t420 = extract<23:16>(v2053)
  t421 = extract<15:8>(v2053)
  t422 = extract<63:56>(v2055)
  t423 = extract<55:48>(v2055)
  t424 = extract<47:40>(v2055)
  t425 = extract<39:32>(v2055)
  t426 = extract<31:24>(v2055)
  t427 = extract<23:16>(v2055)
  t428 = extract<15:8>(v2055)
  t429 = extract<63:56>(v2057)
  t430 = extract<55:48>(v2057)
  t431 = extract<47:40>(v2057)
  t432 = extract<39:32>(v2057)
  t433 = extract<31:24>(v2057)
  t434 = extract<23:16>(v2057)
  t435 = extract<15:8>(v2057)
  t436 = extract<63:56>(v2403)
  t437 = extract<55:48>(v2403)
  t438 = extract<47:40>(v2403)
  t439 = extract<39:32>(v2403)
  t440 = extract<31:24>(v2403)
  t441 = extract<23:16>(v2403)
  t442 = extract<15:8>(v2403)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2049)
  t451 = extract<55:48>(v2049)
  t452 = extract<47:40>(v2049)
  t453 = extract<39:32>(v2049)
  t454 = extract<31:24>(v2049)
  t455 = extract<23:16>(v2049)
  t456 = extract<15:8>(v2049)
  t457 = extract<63:56>(v3356)
  t458 = extract<55:48>(v3356)
  t459 = extract<47:40>(v3356)
  t460 = extract<39:32>(v3356)
  t461 = extract<31:24>(v3356)
  t462 = extract<23:16>(v3356)
  t463 = extract<15:8>(v3356)
  t464 = extract<63:56>(v3395)
  t465 = extract<55:48>(v3395)
  t466 = extract<47:40>(v3395)
  t467 = extract<39:32>(v3395)
  t468 = extract<31:24>(v3395)
  t469 = extract<23:16>(v3395)
  t470 = extract<15:8>(v3395)
  t471 = extract<63:56>(v3421)
  t472 = extract<55:48>(v3421)
  t473 = extract<47:40>(v3421)
  t474 = extract<39:32>(v3421)
  t475 = extract<31:24>(v3421)
  t476 = extract<23:16>(v3421)
  t477 = extract<15:8>(v3421)
  t478 = extract<63:56>(v3460)
  t479 = extract<55:48>(v3460)
  t480 = extract<47:40>(v3460)
  t481 = extract<39:32>(v3460)
  t482 = extract<31:24>(v3460)
  t483 = extract<23:16>(v3460)
  t484 = extract<15:8>(v3460)
  t485 = extract<63:56>(v3486)
  t486 = extract<55:48>(v3486)
  t487 = extract<47:40>(v3486)
  t488 = extract<39:32>(v3486)
  t489 = extract<31:24>(v3486)
  t490 = extract<23:16>(v3486)
  t491 = extract<15:8>(v3486)
  t492 = extract<63:56>(v3499)
  t493 = extract<55:48>(v3499)
  t494 = extract<47:40>(v3499)
  t495 = extract<39:32>(v3499)
  t496 = extract<31:24>(v3499)
  t497 = extract<23:16>(v3499)
  t498 = extract<15:8>(v3499)
  t499 = (v4687 - v4694)
  t500 = (extract<31:0>(v4713) & extract<31:0>(v4632))
  t501 = extract<63:56>(v4756)
  t502 = extract<55:48>(v4756)
  t503 = extract<47:40>(v4756)
  t504 = extract<39:32>(v4756)
  t505 = extract<31:24>(v4755)
  t506 = extract<23:16>(v4755)
  t507 = extract<15:8>(v4755)
  t508 = extract<63:56>(v5918)
  t509 = extract<55:48>(v5918)
  t510 = extract<47:40>(v5918)
  t511 = extract<39:32>(v5918)
  t512 = extract<31:24>(v5918)
  t513 = extract<23:16>(v5918)
  t514 = extract<15:8>(v5918)
  t515 = extract<63:56>(v5926)
  t516 = extract<55:48>(v5926)
  t517 = extract<47:40>(v5926)
  t518 = extract<39:32>(v5926)
  t519 = extract<31:24>(v5926)
  t520 = extract<23:16>(v5926)
  t521 = extract<15:8>(v5926)
  t522 = extract<63:56>(v6130)
  t523 = extract<55:48>(v6130)
  t524 = extract<47:40>(v6130)
  t525 = extract<39:32>(v6130)
  t526 = extract<31:24>(v6130)
  t527 = extract<23:16>(v6130)
  t528 = extract<15:8>(v6130)
  t529 = extract<63:56>(v6356)
  t530 = extract<55:48>(v6356)
  t531 = extract<47:40>(v6356)
  t532 = extract<39:32>(v6356)
  t533 = extract<31:24>(v6356)
  t534 = extract<23:16>(v6356)
  t535 = extract<15:8>(v6356)
  t536 = extract<63:56>(v6477)
  t537 = extract<55:48>(v6477)
  t538 = extract<47:40>(v6477)
  t539 = extract<39:32>(v6477)
  t540 = extract<31:24>(v6477)
  t541 = extract<23:16>(v6477)
  t542 = extract<15:8>(v6477)
  t543 = extract<63:56>(v6642)
  t544 = extract<55:48>(v6642)
  t545 = extract<47:40>(v6642)
  t546 = extract<39:32>(v6642)
  t547 = extract<31:24>(v6642)
  t548 = extract<23:16>(v6642)
  t549 = extract<15:8>(v6642)
  t550 = extract<63:56>(v6985)
  t551 = extract<55:48>(v6985)
  t552 = extract<47:40>(v6985)
  t553 = extract<39:32>(v6985)
  t554 = extract<31:24>(v6985)
  t555 = extract<23:16>(v6985)
  t556 = extract<15:8>(v6985)
  t557 = extract<63:56>(v7113)
  t558 = extract<55:48>(v7113)
  t559 = extract<47:40>(v7113)
  t560 = extract<39:32>(v7113)
  t561 = extract<31:24>(v7113)
  t562 = extract<23:16>(v7113)
  t563 = extract<15:8>(v7113)
  t564 = extract<63:56>(v7160)
  t565 = extract<55:48>(v7160)
  t566 = extract<47:40>(v7160)
  t567 = extract<39:32>(v7160)
  t568 = extract<31:24>(v7160)
  t569 = extract<23:16>(v7160)
  t570 = extract<15:8>(v7160)
  t571 = extract<63:56>(v7306)
  t572 = extract<55:48>(v7306)
  t573 = extract<47:40>(v7306)
  t574 = extract<39:32>(v7306)
  t575 = extract<31:24>(v7306)
  t576 = extract<23:16>(v7306)
  t577 = extract<15:8>(v7306)
  t578 = extract<63:56>(v7333)
  t579 = extract<55:48>(v7333)
  t580 = extract<47:40>(v7333)
  t581 = extract<39:32>(v7333)
  t582 = extract<31:24>(v7333)
  t583 = extract<23:16>(v7333)
  t584 = extract<15:8>(v7333)
  t585 = extract<63:56>(v7365)
  t586 = extract<55:48>(v7365)
  t587 = extract<47:40>(v7365)
  t588 = extract<39:32>(v7365)
  t589 = extract<31:24>(v7365)
  t590 = extract<23:16>(v7365)
  t591 = extract<15:8>(v7365)
  t592 = extract<63:56>(v7555)
  t593 = extract<55:48>(v7555)
  t594 = extract<47:40>(v7555)
  t595 = extract<39:32>(v7555)
  t596 = extract<31:24>(v7555)
  t597 = extract<23:16>(v7555)
  t598 = extract<15:8>(v7555)
  t599 = (v7763 - v7770)
  t600 = (extract<31:0>(v7807) & extract<31:0>(v7881))
  t601 = extract<63:56>(v7346)
  t602 = extract<55:48>(v7346)
  t603 = extract<47:40>(v7346)
  t604 = extract<39:32>(v7346)
  t605 = extract<31:24>(v7346)
  t606 = extract<23:16>(v7346)
  t607 = extract<15:8>(v7346)
  t608 = (extract<31:0>(v7975) & 0xd8f88)
  t609 = (v7959 - v7952)
  t610 = (extract<31:0>(v8005) | v7982)
  t611 = (v7952 - v7945)
  t612 = (extract<31:0>(v7968) + zext<?>(v8017))
  t613 = (v8023 - v8007)
  t614 = (v8032 + 0x6c7c4)
  t615 = extract<63:56>(v8151)
  t616 = extract<55:48>(v8151)
  t617 = extract<47:40>(v8151)
  t618 = extract<39:32>(v8151)
  t619 = extract<31:24>(v8151)
  t620 = extract<23:16>(v8151)
  t621 = extract<15:8>(v8151)
  t622 = extract<63:56>(v8177)
  t623 = extract<55:48>(v8177)
  t624 = extract<47:40>(v8177)
  t625 = extract<39:32>(v8177)
  t626 = extract<31:24>(v8177)
  t627 = extract<23:16>(v8177)
  t628 = extract<15:8>(v8177)
  t629 = extract<63:56>(v8244)
  t630 = extract<55:48>(v8244)
  t631 = extract<47:40>(v8244)
  t632 = extract<39:32>(v8244)
  t633 = extract<31:24>(v8244)
  t634 = extract<23:16>(v8244)
  t635 = extract<15:8>(v8244)
  t636 = extract<63:56>(v8270)
  t637 = extract<55:48>(v8270)
  t638 = extract<47:40>(v8270)
  t639 = extract<39:32>(v8270)
  t640 = extract<31:24>(v8270)
  t641 = extract<23:16>(v8270)
  t642 = extract<15:8>(v8270)
  t643 = extract<63:56>(v8283)
  t644 = extract<55:48>(v8283)
  t645 = extract<47:40>(v8283)
  t646 = extract<39:32>(v8283)
  t647 = extract<31:24>(v8283)
  t648 = extract<23:16>(v8283)
  t649 = extract<15:8>(v8283)
  t650 = extract<63:56>(v8296)
  t651 = extract<55:48>(v8296)
  t652 = extract<47:40>(v8296)
  t653 = extract<39:32>(v8296)
  t654 = extract<31:24>(v8296)
  t655 = extract<23:16>(v8296)
  t656 = extract<15:8>(v8296)
  t657 = extract<63:56>(v8057)
  t658 = extract<55:48>(v8057)
  t659 = extract<47:40>(v8057)
  t660 = extract<39:32>(v8057)
  t661 = extract<31:24>(v8057)
  t662 = extract<23:16>(v8057)
  t663 = extract<15:8>(v8057)
  t664 = extract<63:56>(v7891)
  t665 = extract<55:48>(v7891)
  t666 = extract<47:40>(v7891)
  t667 = extract<39:32>(v7891)
  t668 = extract<31:24>(v7883)
  t669 = extract<23:16>(v7883)
  t670 = extract<15:8>(v7883)
  t671 = extract<63:56>(v8453)
  t672 = extract<55:48>(v8453)
  t673 = extract<47:40>(v8453)
  t674 = extract<39:32>(v8453)
  t675 = extract<31:24>(v8453)
  t676 = extract<23:16>(v8453)
  t677 = extract<15:8>(v8453)
  t678 = extract<63:56>(v8474)
  t679 = extract<55:48>(v8474)
  t680 = extract<47:40>(v8474)
  t681 = extract<39:32>(v8474)
  t682 = extract<31:24>(v8474)
  t683 = extract<23:16>(v8474)
  t684 = extract<15:8>(v8474)
  t685 = extract<63:56>(v8493)
  t686 = extract<55:48>(v8493)
  t687 = extract<47:40>(v8493)
  t688 = extract<39:32>(v8493)
  t689 = extract<31:24>(v8493)
  t690 = extract<23:16>(v8493)
  t691 = extract<15:8>(v8493)
  t692 = extract<15:0>(v8270)
  t693 = extract<63:56>(v8309)
  t694 = extract<55:48>(v8309)
  t695 = extract<47:40>(v8309)
  t696 = extract<39:32>(v8309)
  t697 = extract<31:24>(v8309)
  t698 = extract<23:16>(v8309)
  t699 = extract<15:8>(v8309)
  t700 = extract<63:56>(v8644)
  t701 = extract<55:48>(v8644)
  t702 = extract<47:40>(v8644)
  t703 = extract<39:32>(v8644)
  t704 = extract<31:24>(v8644)
  t705 = extract<23:16>(v8644)
  t706 = extract<15:8>(v8644)
  t707 = extract<63:56>(v8661)
  t708 = extract<55:48>(v8661)
  t709 = extract<47:40>(v8661)
  t710 = extract<39:32>(v8661)
  t711 = extract<31:24>(v8661)
  t712 = extract<23:16>(v8661)
  t713 = extract<15:8>(v8661)
  t714 = extract<63:56>(v8678)
  t715 = extract<55:48>(v8678)
  t716 = extract<47:40>(v8678)
  t717 = extract<39:32>(v8678)
  t718 = extract<31:24>(v8678)
  t719 = extract<23:16>(v8678)
  t720 = extract<15:8>(v8678)
  t721 = extract<63:56>(v8697)
  t722 = extract<55:48>(v8697)
  t723 = extract<47:40>(v8697)
  t724 = extract<39:32>(v8697)
  t725 = extract<31:24>(v8697)
  t726 = extract<23:16>(v8697)
  t727 = extract<15:8>(v8697)
  t728 = extract<63:56>(v9676)
  t729 = extract<55:48>(v9676)
  t730 = extract<47:40>(v9676)
  t731 = extract<39:32>(v9676)
  t732 = extract<31:24>(v9676)
  t733 = extract<23:16>(v9676)
  t734 = extract<15:8>(v9676)
  t735 = (v10926 - v10933)
  t736 = (v11023 - v11030)
  t737 = (v11116 - v11123)
  t738 = extract<31:0>(v11040)
  t739 = ((((v11038 == 1) ? 0x1 : 0x0) & ((v10941 == 1) ? 0x1 : 0x0)) & ((v11131 == 1) ? 0x1 : 0x0))
  t740 = zext<?>(v11305)
  t741 = extract<63:56>(v11331)
  t742 = extract<55:48>(v11331)
  t743 = extract<47:40>(v11331)
  t744 = extract<39:32>(v11331)
  t745 = extract<31:24>(v11331)
  t746 = extract<23:16>(v11331)
  t747 = extract<15:8>(v11331)
  t748 = extract<63:56>(v11662)
  t749 = extract<55:48>(v11662)
  t750 = extract<47:40>(v11662)
  t751 = extract<39:32>(v11662)
  t752 = extract<31:24>(v11662)
  t753 = extract<23:16>(v11662)
  t754 = extract<15:8>(v11662)
  t755 = ((((v11038 == 1) ? 0x1 : 0x0) & ((v11131 == 1) ? 0x1 : 0x0)) & ((v10941 == 1) ? 0x1 : 0x0))
  t756 = zext<?>(v11798)
  t757 = (v11799 | 0x8b090059)
  t758 = extract<63:56>(v11842)
  t759 = extract<55:48>(v11842)
  t760 = extract<47:40>(v11842)
  t761 = extract<39:32>(v11842)
  t762 = extract<31:24>(v11842)
  t763 = extract<23:16>(v11842)
  t764 = extract<15:8>(v11842)
  t765 = extract<63:56>(v12231)
  t766 = extract<55:48>(v12231)
  t767 = extract<47:40>(v12231)
  t768 = extract<39:32>(v12231)
  t769 = extract<31:24>(v12231)
  t770 = extract<23:16>(v12231)
  t771 = extract<15:8>(v12231)
  t772 = extract<63:56>(v12359)
  t773 = extract<55:48>(v12359)
  t774 = extract<47:40>(v12359)
  t775 = extract<39:32>(v12359)
  t776 = extract<31:24>(v12359)
  t777 = extract<23:16>(v12359)
  t778 = extract<15:8>(v12359)
  t779 = extract<63:56>(v12499)
  t780 = extract<55:48>(v12499)
  t781 = extract<47:40>(v12499)
  t782 = extract<39:32>(v12499)
  t783 = extract<31:24>(v12499)
  t784 = extract<23:16>(v12499)
  t785 = extract<15:8>(v12499)
  t786 = extract<31:0>(v12668)
  t787 = (v12695 & 0xfffffff)
  t788 = (v12678 & 0xfffffff)
  t789 = extract<31:0>(v12736)
  t790 = (v12743 & 0xfffffff)
  t791 = -(v12708)
  t792 = (v12754 & 0xfffffff)
  t793 = -(extract<31:0>(v12797))
  t794 = (0xfffffff & v12825)
  t795 = (v12834 - v12809)
  t796 = extract<63:56>(v12977)
  t797 = extract<55:48>(v12977)
  t798 = extract<47:40>(v12977)
  t799 = extract<39:32>(v12977)
  t800 = extract<31:24>(v12977)
  t801 = extract<23:16>(v12977)
  t802 = extract<15:8>(v12977)
  t803 = extract<63:56>(v12990)
  t804 = extract<55:48>(v12990)
  t805 = extract<47:40>(v12990)
  t806 = extract<39:32>(v12990)
  t807 = extract<31:24>(v12990)
  t808 = extract<23:16>(v12990)
  t809 = extract<15:8>(v12990)
  t810 = extract<63:56>(v13029)
  t811 = extract<55:48>(v13029)
  t812 = extract<47:40>(v13029)
  t813 = extract<39:32>(v13029)
  t814 = extract<31:24>(v13029)
  t815 = extract<23:16>(v13029)
  t816 = extract<15:8>(v13029)
  t817 = extract<63:56>(v13042)
  t818 = extract<55:48>(v13042)
  t819 = extract<47:40>(v13042)
  t820 = extract<39:32>(v13042)
  t821 = extract<31:24>(v13042)
  t822 = extract<23:16>(v13042)
  t823 = extract<15:8>(v13042)
  t824 = extract<63:56>(v13081)
  t825 = extract<55:48>(v13081)
  t826 = extract<47:40>(v13081)
  t827 = extract<39:32>(v13081)
  t828 = extract<31:24>(v13081)
  t829 = extract<23:16>(v13081)
  t830 = extract<15:8>(v13081)
  t831 = (v12757 + extract<31:0>(v12797))
  t832 = -(v13122)
  t833 = (v13131 & 0xfffffff)
  t834 = extract<31:0>(v13163)
  t835 = (extract<7:0>(v12858) + extract<7:0>((zext<16>(((((((~(v12791) & ~(v12795)) == 1) ? 0x1 : 0x0) & ((v13145 == 1) ? 0x1 : 0x0)) | (((~(v12969) & ~(v12973)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12858))) * 0xff)))
  t836 = zext<?>(v13215)
  t837 = extract<63:56>(v13288)
  t838 = extract<55:48>(v13288)
  t839 = extract<47:40>(v13288)
  t840 = extract<39:32>(v13288)
  t841 = extract<31:24>(v13288)
  t842 = extract<23:16>(v13288)
  t843 = extract<15:8>(v13288)
  t844 = extract<63:56>(v13385)
  t845 = extract<55:48>(v13385)
  t846 = extract<47:40>(v13385)
  t847 = extract<39:32>(v13385)
  t848 = extract<31:24>(v13385)
  t849 = extract<23:16>(v13385)
  t850 = extract<15:8>(v13385)
  t851 = extract<63:56>(v13496)
  t852 = extract<55:48>(v13496)
  t853 = extract<47:40>(v13496)
  t854 = extract<39:32>(v13496)
  t855 = extract<31:24>(v13496)
  t856 = extract<23:16>(v13496)
  t857 = extract<15:8>(v13496)
  t858 = extract<63:56>(v13753)
  t859 = extract<55:48>(v13753)
  t860 = extract<47:40>(v13753)
  t861 = extract<39:32>(v13753)
  t862 = extract<31:24>(v13753)
  t863 = extract<23:16>(v13753)
  t864 = extract<15:8>(v13753)
  t865 = extract<63:56>(v13820)
  t866 = extract<55:48>(v13820)
  t867 = extract<47:40>(v13820)
  t868 = extract<39:32>(v13820)
  t869 = extract<31:24>(v13820)
  t870 = extract<23:16>(v13820)
  t871 = extract<15:8>(v13820)
  t872 = extract<63:56>(v14047)
  t873 = extract<55:48>(v14047)
  t874 = extract<47:40>(v14047)
  t875 = extract<39:32>(v14047)
  t876 = extract<31:24>(v14047)
  t877 = extract<23:16>(v14047)
  t878 = extract<15:8>(v14047)
  t879 = extract<63:56>(v14055)
  t880 = extract<55:48>(v14055)
  t881 = extract<47:40>(v14055)
  t882 = extract<39:32>(v14055)
  t883 = extract<31:24>(v14055)
  t884 = extract<23:16>(v14055)
  t885 = extract<15:8>(v14055)
  t886 = extract<63:56>(v14087)
  t887 = extract<55:48>(v14087)
  t888 = extract<47:40>(v14087)
  t889 = extract<39:32>(v14087)
  t890 = extract<31:24>(v14087)
  t891 = extract<23:16>(v14087)
  t892 = extract<15:8>(v14087)
  t893 = extract<7:0>(v14233)
  t894 = (0x2 * extract<7:0>(v14233))
  t895 = (0x3 * extract<7:0>(v14233))
  t896 = (0x4 * extract<7:0>(v14233))
  t897 = (0x5 * extract<7:0>(v14233))
  t898 = (0x6 * extract<7:0>(v14233))
  t899 = (0x7 * extract<7:0>(v14233))
  t900 = (0x8 * extract<7:0>(v14233))
  t901 = (0x9 * extract<7:0>(v14233))
  t902 = (0xa * extract<7:0>(v14233))
  t903 = (0xb * extract<7:0>(v14233))
  t904 = (0xc * extract<7:0>(v14233))
  t905 = (0xd * extract<7:0>(v14233))
  t906 = (0xe * extract<7:0>(v14233))
  t907 = (0xf * extract<7:0>(v14233))
  t908 = (0x10 * extract<7:0>(v14233))
  t909 = (0x11 * extract<7:0>(v14233))
  t910 = (0x12 * extract<7:0>(v14233))
  t911 = (0x13 * extract<7:0>(v14233))
  t912 = (0x14 * extract<7:0>(v14233))
  t913 = (0x15 * extract<7:0>(v14233))
  t914 = (0x16 * extract<7:0>(v14233))
  t915 = (0x17 * extract<7:0>(v14233))
  t916 = (0x18 * extract<7:0>(v14233))
  t917 = (0x19 * extract<7:0>(v14233))
  t918 = (0x1a * extract<7:0>(v14233))
  t919 = (0x1b * extract<7:0>(v14233))
  t920 = (0x1c * extract<7:0>(v14233))
  t921 = (0x1d * extract<7:0>(v14233))
  t922 = (0x1e * extract<7:0>(v14233))
  t923 = (0x1f * extract<7:0>(v14233))
  t924 = (0x20 * extract<7:0>(v14233))
  t925 = (0x21 * extract<7:0>(v14233))
  t926 = (0x22 * extract<7:0>(v14233))
  t927 = (0x23 * extract<7:0>(v14233))
  t928 = (0x24 * extract<7:0>(v14233))
  t929 = (0x25 * extract<7:0>(v14233))
  t930 = (0x26 * extract<7:0>(v14233))
  t931 = (0x27 * extract<7:0>(v14233))
  t932 = (0x28 * extract<7:0>(v14233))
  t933 = (0x29 * extract<7:0>(v14233))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142537bab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ef8d7d: mov rbp, rsp
    rbp = v2770;

    // 0x141ef8d87: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141ef8d8f: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141ef8dd3: mov rdi, rdx
    rdi = v2863;

    // 0x141ef8dda: add rsi, qword ptr [r12 + 0xf8]
    rsi = t1;

    // 0x141ef8de9: mov rcx, rax
    rcx = v2886;

    // 0x141ef8dec: sub rcx, rsi
    rcx = t2;

    // 0x141ef8df9: add rdx, rcx
    rdx = t3;

    // 0x141ef8e0a: mov r9, r13
    r9 = v2792;

    // 0x141ef8e0d: xor r9, rdi
    r9 = v2912;

    // 0x141ef8e14: mov rcx, r9
    rcx = v2923;

    // 0x141ef8e1b: mov r8, r9
    r8 = v2923;

    // 0x141ef8e25: add rdx, rsi
    rdx = v2878;

    // 0x141ef8e39: mov r9, r13
    r9 = v2792;

    // 0x141ef8e3c: xor r9, rsi
    r9 = v2971;

    // 0x141ef8e43: mov rcx, r9
    rcx = v2982;

    // 0x141ef8e4a: mov rdi, r9
    rdi = v2982;

    // 0x141ef8e75: mov r8, r13
    r8 = v2792;

    // 0x141ef8e78: xor r8, rsi
    r8 = v3038;

    // 0x141ef8e7f: mov rcx, r8
    rcx = v3049;

    // 0x141ef8e86: mov r10, r8
    r10 = v3049;

    // 0x141ef8e90: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141ef8edd: or rcx, r11
    rcx = v3031;

    // 0x141ef8eed: mov r14, r13
    r14 = v2792;

    // 0x141ef8ef0: xor r14, r11
    r14 = v3174;

    // 0x141ef8ef7: mov rcx, r14
    rcx = v3185;

    // 0x141ef8efe: mov r15, r14
    r15 = v3185;

    // 0x141ef8f30: imul rcx, r11
    rcx = v3253;

    // 0x141ef8f34: mov r14, r11
    r14 = v3246;

    // 0x141ef8f45: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2794;

    // 0x141ef8f7f: mov rbx, qword ptr [r12]
    rbx = v2710;

    // 0x141ef8f8a: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x141ef8fae: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x141ef8fc6: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x141ef8fea: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141ef8ff6: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141ef9002: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x141ef9011: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x141ef9031: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3078;

    // 0x141ef9038: sub r10, r11
    r10 = v3535;

    // 0x141ef9044: add r9, r11
    r9 = v3567;

    // 0x141ef904f: add r9, r10
    r9 = v3575;

    // 0x141ef9064: sub rax, rcx
    rax = v2886;

    // 0x141ef9067: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2822;

    // 0x141ef906b: or rcx, r15
    rcx = v3629;

    // 0x141ef906e: imul rcx, rax
    rcx = v3621;

    // 0x141ef9093: mov r8, rbx
    r8 = v3533;

    // 0x141ef90ad: mov r15, rsi
    r15 = v3274;

    // 0x141ef90c4: mov r9, rcx
    r9 = v3711;

    // 0x141ef90c7: mov r10, rcx
    r10 = v3711;

    // 0x141ef90ca: xor r9, rsi
    r9 = v3724;

    // 0x141ef90d1: mov rcx, r9
    rcx = v3737;

    // 0x141ef90d8: mov r12, r9
    r12 = v3737;

    // 0x141ef9100: mov r8, r10
    r8 = v3728;

    // 0x141ef9103: mov r11, r10
    r11 = v3728;

    // 0x141ef9106: xor r8, rsi
    r8 = v3787;

    // 0x141ef910d: mov rcx, r8
    rcx = v3800;

    // 0x141ef9114: mov r10, r8
    r10 = v3800;

    // 0x141ef9125: mov rsi, r14
    rsi = v3259;

    // 0x141ef9128: imul rsi, rax
    rsi = v3672;

    // 0x141ef9152: mov r10, r11
    r10 = v3791;

    // 0x141ef9159: xor r10, r8
    r10 = v3882;

    // 0x141ef9160: mov rcx, r10
    rcx = v3904;

    // 0x141ef9167: mov r14, r10
    r14 = v3904;

    // 0x141ef9199: or rcx, r9
    rcx = v3862;

    // 0x141ef91aa: mov r10, r11
    r10 = v3791;

    // 0x141ef91ad: xor r10, r9
    r10 = v3996;

    // 0x141ef91b4: mov rcx, r10
    rcx = v4007;

    // 0x141ef91bb: mov r14, r10
    r14 = v4007;

    // 0x141ef91f9: imul rdx, rcx
    rdx = v3768;

    // 0x141ef9200: add rax, rdx
    rax = v4106;

    // 0x141ef9203: mov r9, qword ptr [rbp - 8]
    r9 = v2863;

    // 0x141ef921e: sub rcx, rax
    rcx = v4149;

    // 0x141ef9234: add rdi, rax
    rdi = v4183;

    // 0x141ef9237: mov r8, qword ptr [rbp - 0x18]
    r8 = v3330;

    // 0x141ef923f: add rdi, rdx
    rdi = v4191;

    // 0x141ef9287: sub rcx, rdx
    rcx = v4273;

    // 0x141ef929b: add rax, rdx
    rax = v4299;

    // 0x141ef92af: add rcx, rsi
    rcx = v4317;

    // 0x141ef92c3: xor r13, rax
    r13 = v4348;

    // 0x141ef92ca: mov rcx, r13
    rcx = v4357;

    // 0x141ef92d1: mov rsi, r13
    rsi = v4357;

    // 0x141ef92de: mov r10, rsi
    r10 = v4386;

    // 0x141ef92eb: mov r9, qword ptr [rbp - 0x70]
    r9 = v3460;

    // 0x141ef92ef: mov r8, r9
    r8 = v4397;

    // 0x141ef92f2: xor r8, rsi
    r8 = t4;

    // 0x141ef92f5: imul r8, rsi
    r8 = t5;

    // 0x141ef92f9: mov rcx, r8
    rcx = v4408;

    // 0x141ef92fc: shr rcx, 0x3c
    rcx = t6;

    // 0x141ef9300: mov rdx, r8
    rdx = v4408;

    // 0x141ef9303: shr rdx, 0x20
    rdx = t7;

    // 0x141ef9307: shr rdx, cl
    rdx = t8;

    // 0x141ef9319: xor rdx, r8
    rdx = t9;

    // 0x141ef931c: imul rdx, rsi
    rdx = t10;

    // 0x141ef932a: mov rdi, r9
    rdi = v4397;

    // 0x141ef932d: xor rdi, rsi
    rdi = t11;

    // 0x141ef9330: imul rdi, rsi
    rdi = t12;

    // 0x141ef9334: mov rcx, rdi
    rcx = v4481;

    // 0x141ef9337: shr rcx, 0x3c
    rcx = t13;

    // 0x141ef933b: mov rax, rdi
    rax = v4481;

    // 0x141ef933e: shr rax, 0x20
    rax = t14;

    // 0x141ef9342: shr rax, cl
    rax = t15;

    // 0x141ef9345: xor rax, rdi
    rax = t16;

    // 0x141ef9348: imul rax, rsi
    rax = t17;

    // 0x141ef934c: xor rdx, rax
    rdx = t18;

    // 0x141ef9359: mov rdi, r9
    rdi = v4397;

    // 0x141ef935c: xor rdi, rsi
    rdi = t19;

    // 0x141ef935f: imul rdi, rsi
    rdi = t20;

    // 0x141ef9363: mov rcx, rdi
    rcx = v4539;

    // 0x141ef9366: shr rcx, 0x3c
    rcx = t21;

    // 0x141ef936a: mov r8, rdi
    r8 = v4539;

    // 0x141ef936d: shr r8, 0x20
    r8 = t22;

    // 0x141ef9371: shr r8, cl
    r8 = t23;

    // 0x141ef937e: xor rcx, rdx
    rcx = t24;

    // 0x141ef9381: xor r8, rdi
    r8 = t25;

    // 0x141ef9384: imul r8, rsi
    r8 = t26;

    // 0x141ef9388: xor r8, rax
    r8 = t27;

    // 0x141ef9395: xor rdi, r8
    rdi = t28;

    // 0x141ef93a5: imul rsi, qword ptr [rbp - 0x48]
    rsi = v4606;

    // 0x141ef93ac: or rdi, rcx
    rdi = t29;

    // 0x141ef93af: sete dl
    rdx = t30;

    // 0x141ef93bc: mov r8, r9
    r8 = v4397;

    // 0x141ef93bf: mov r10, r9
    r10 = v4397;

    // 0x141ef93c2: xor r8, rdi
    r8 = t31;

    // 0x141ef93c5: imul r8, rdi
    r8 = t32;

    // 0x141ef93c9: mov rcx, r8
    rcx = v4647;

    // 0x141ef93cc: shr rcx, 0x3c
    rcx = t33;

    // 0x141ef93d0: mov r9, r8
    r9 = v4647;

    // 0x141ef93d3: shr r9, 0x20
    r9 = t34;

    // 0x141ef93d7: shr r9, cl
    r9 = t35;

    // 0x141ef93da: xor r9, r8
    r9 = t36;

    // 0x141ef93dd: imul r9, rdi
    r9 = t37;

    // 0x141ef93e1: xor r9, rax
    r9 = t38;

    // 0x141ef93f3: sete dil
    rdi = t39;

    // 0x141ef93f7: mov rbx, rdi
    rbx = v4711;

    // 0x141ef9404: mov r8, r10
    r8 = v4638;

    // 0x141ef9407: xor r8, rdi
    r8 = t40;

    // 0x141ef940a: imul r8, rdi
    r8 = t41;

    // 0x141ef940e: mov rcx, r8
    rcx = v4726;

    // 0x141ef9411: shr rcx, 0x3c
    rcx = t42;

    // 0x141ef9415: mov r9, r8
    r9 = v4726;

    // 0x141ef9418: shr r9, 0x20
    r9 = t43;

    // 0x141ef941c: shr r9, cl
    r9 = t44;

    // 0x141ef941f: and ebx, edx
    rbx = t45;

    // 0x141ef9425: xor r9, r8
    r9 = t46;

    // 0x141ef9428: imul r9, rdi
    r9 = t47;

    // 0x141ef942c: xor r9, rax
    r9 = t48;

    // 0x141ef942f: sub r9, rsi
    r9 = t49;

    // 0x141ef943c: add rdx, r9
    rdx = t50;

    // 0x141ef943f: imul rdx, rbx
    rdx = t51;

    // 0x141ef944d: mov r13, qword ptr [rbp - 0x40]
    r13 = v3608;

    // 0x141ef9451: mov r8, r13
    r8 = v4816;

    // 0x141ef9454: xor r8, rdi
    r8 = v4814;

    // 0x141ef945b: mov rcx, r8
    rcx = v4827;

    // 0x141ef9462: mov rax, r8
    rax = v4827;

    // 0x141ef946c: add rdx, rsi
    rdx = t52;

    // 0x141ef9480: mov rdi, r13
    rdi = v4816;

    // 0x141ef9483: xor rdi, rsi
    rdi = v4875;

    // 0x141ef948a: mov rcx, rdi
    rcx = v4886;

    // 0x141ef9491: mov r8, rdi
    r8 = v4886;

    // 0x141ef94bc: mov r8, r13
    r8 = v4816;

    // 0x141ef94bf: xor r8, rdi
    r8 = v4942;

    // 0x141ef94c6: mov rcx, r8
    rcx = v4953;

    // 0x141ef94cd: mov r9, r8
    r9 = v4953;

    // 0x141ef94ee: mov rbx, r15
    rbx = v3701;

    // 0x141ef94f3: mov r9, qword ptr [rbp - 8]
    r9 = v2863;

    // 0x141ef9508: sub r11, rdx
    r11 = t53;

    // 0x141ef9520: mov r8, r13
    r8 = v4816;

    // 0x141ef9523: xor r8, rdi
    r8 = v5056;

    // 0x141ef952a: mov rcx, r8
    rcx = v5067;

    // 0x141ef9531: mov r10, r8
    r10 = v5067;

    // 0x141ef9566: mov r15, rsi
    r15 = v5139;

    // 0x141ef9577: mov rdi, r13
    rdi = v4816;

    // 0x141ef957a: xor rdi, rsi
    rdi = v5159;

    // 0x141ef9581: mov rcx, rdi
    rcx = v5170;

    // 0x141ef9588: mov r8, rdi
    r8 = v5170;

    // 0x141ef95a3: mov rax, r8
    rax = v5210;

    // 0x141ef95a6: sub rax, rdx
    rax = t54;

    // 0x141ef95a9: sub rax, r11
    rax = v5230;

    // 0x141ef95b6: add r14, rax
    r14 = t55;

    // 0x141ef95b9: mov r10, qword ptr [rbp - 0x38]
    r10 = v4088;

    // 0x141ef95ce: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3791;

    // 0x141ef95d2: xor rdi, rax
    rdi = v5276;

    // 0x141ef95d9: mov rcx, rdi
    rcx = v5287;

    // 0x141ef95e0: mov rsi, rdi
    rsi = v5287;

    // 0x141ef95f8: sub rsi, rdx
    rsi = t56;

    // 0x141ef9602: sub rsi, r11
    rsi = v5338;

    // 0x141ef9605: sub rsi, r14
    rsi = v5357;

    // 0x141ef9612: add r8, rsi
    r8 = t57;

    // 0x141ef9621: lea r10, [rax + rdx]
    r10 = v4856;

    // 0x141ef9625: add r10, r8
    r10 = v5400;

    // 0x141ef9632: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3408;

    // 0x141ef9639: mov r15, r9
    r15 = v5412;

    // 0x141ef9643: mov rcx, r15
    rcx = v5423;

    // 0x141ef964a: mov rax, r15
    rax = v5423;

    // 0x141ef965e: sub rdi, r10
    rdi = t58;

    // 0x141ef9672: mov r15, r9
    r15 = v5412;

    // 0x141ef967c: mov rcx, r15
    rcx = v5484;

    // 0x141ef9683: mov r10, r15
    r10 = v5484;

    // 0x141ef96a1: mov r15, r9
    r15 = v5412;

    // 0x141ef96ab: mov rcx, r15
    rcx = v5542;

    // 0x141ef96b2: mov r12, r15
    r12 = v5542;

    // 0x141ef96ed: mov r15, r9
    r15 = v5412;

    // 0x141ef96f7: mov rcx, r15
    rcx = v5625;

    // 0x141ef96fe: mov r12, r15
    r12 = v5625;

    // 0x141ef971f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3330;

    // 0x141ef9726: mov r12, rbx
    r12 = v5009;

    // 0x141ef973d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x141ef9741: mov r10, qword ptr [rbp - 0x58]
    r10 = v3638;

    // 0x141ef975d: mov rcx, r9
    rcx = v5747;

    // 0x141ef9764: mov r11, r9
    r11 = v5747;

    // 0x141ef9767: mov r15, r9
    r15 = v5747;

    // 0x141ef977b: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4205;

    // 0x141ef9782: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4329;

    // 0x141ef9799: mov rax, r11
    rax = v5813;

    // 0x141ef979c: sub rax, rdx
    rax = t59;

    // 0x141ef979f: sub rax, qword ptr [rbp - 0x98]
    rax = v5822;

    // 0x141ef97a6: sub rax, r14
    rax = v5830;

    // 0x141ef97a9: sub rax, r8
    rax = v5838;

    // 0x141ef97ac: sub rax, rdi
    rax = v5846;

    // 0x141ef97b9: add rcx, rax
    rcx = t60;

    // 0x141ef97bc: add rdx, qword ptr [rbp - 0x88]
    rdx = t61;

    // 0x141ef97c3: add rdx, qword ptr [rbp - 8]
    rdx = v5872;

    // 0x141ef97c7: add rdx, r8
    rdx = v5880;

    // 0x141ef97ca: add rdx, rdi
    rdx = v5888;

    // 0x141ef97d7: add rax, rdx
    rax = t62;

    // 0x141ef97de: add rax, rcx
    rax = v5906;

    // 0x141ef97e1: mov rsi, rax
    rsi = v5918;

    // 0x141ef97f5: mov r13, r12
    r13 = v5685;

    // 0x141ef97fc: mov r9, qword ptr [rbp - 0x40]
    r9 = v3608;

    // 0x141ef9800: sub rax, r9
    rax = v5950;

    // 0x141ef981a: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3356;

    // 0x141ef9821: imul rax, rdi
    rax = t63;

    // 0x141ef982f: imul rdx, rdi
    rdx = t64;

    // 0x141ef9833: sub rdi, r9
    rdi = v5980;

    // 0x141ef9836: mov r8, qword ptr [rbp - 0x20]
    r8 = v5139;

    // 0x141ef983a: or r8, qword ptr [rbp - 0x68]
    r8 = v5015;

    // 0x141ef9842: mov r14, qword ptr [rbp - 0x10]
    r14 = v4756;

    // 0x141ef9846: or r14, qword ptr [rbp - 0x48]
    r14 = t65;

    // 0x141ef984a: or r14, r8
    r14 = v6022;

    // 0x141ef984d: imul rdi, r14
    rdi = t66;

    // 0x141ef9851: mov r8, rcx
    r8 = v5970;

    // 0x141ef9854: sub r8, rdi
    r8 = t67;

    // 0x141ef9857: add rdi, r9
    rdi = v6036;

    // 0x141ef985a: mov r10, qword ptr [rbp - 0x38]
    r10 = v5258;

    // 0x141ef9862: sub rax, rdi
    rax = t68;

    // 0x141ef9865: sub rdx, rdi
    rdx = t69;

    // 0x141ef9868: add rdi, r8
    rdi = v6050;

    // 0x141ef986b: sub rax, r8
    rax = v6064;

    // 0x141ef986e: sub rdx, r8
    rdx = v6072;

    // 0x141ef9871: mov r12, qword ptr [rbp - 0x50]
    r12 = v5694;

    // 0x141ef9879: add rdi, rax
    rdi = v6080;

    // 0x141ef987c: sub rdx, rax
    rdx = v6096;

    // 0x141ef9883: add rdx, rdi
    rdx = v6110;

    // 0x141ef9886: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x141ef9891: mov rsi, rax
    rsi = v6138;

    // 0x141ef9894: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3369;

    // 0x141ef989b: mov rax, r15
    rax = v6164;

    // 0x141ef98bd: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3382;

    // 0x141ef98cc: add r8, rdx
    r8 = v6181;

    // 0x141ef98cf: add r8, rdi
    r8 = v6174;

    // 0x141ef98d2: add rax, r15
    rax = v6164;

    // 0x141ef98e0: mov rax, qword ptr [rbp - 0x30]
    rax = v2822;

    // 0x141ef98e4: or rax, r12
    rax = v6249;

    // 0x141ef98e7: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3869;

    // 0x141ef98ee: or rdx, rax
    rdx = v6251;

    // 0x141ef98f1: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3967;

    // 0x141ef98f8: or r9, qword ptr [rbp - 0xc0]
    r9 = v4071;

    // 0x141ef98ff: or r9, rdx
    r9 = v6260;

    // 0x141ef990c: mov r15, r13
    r15 = v5948;

    // 0x141ef991f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3395;

    // 0x141ef9926: lea rdi, [rdx + r8]
    rdi = t70;

    // 0x141ef992a: imul r9, rdi
    r9 = v6306;

    // 0x141ef9938: imul rdi, r8
    rdi = t71;

    // 0x141ef993c: add rdi, rdx
    rdi = t72;

    // 0x141ef993f: sub rdi, r9
    rdi = t73;

    // 0x141ef9942: add r9, rax
    r9 = t74;

    // 0x141ef994f: add rax, r9
    rax = t75;

    // 0x141ef9956: add rax, rdi
    rax = v6344;

    // 0x141ef9967: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3421;

    // 0x141ef996e: imul rax, rdx
    rax = t76;

    // 0x141ef9972: mov r8, qword ptr [rbp - 0x40]
    r8 = v3608;

    // 0x141ef9976: sub rdx, r8
    rdx = v6377;

    // 0x141ef9979: mov rdi, r14
    rdi = v6029;

    // 0x141ef997c: imul rdi, rdx
    rdi = t77;

    // 0x141ef9980: sub rcx, rdi
    rcx = t78;

    // 0x141ef9983: mov r13, r10
    r13 = v6058;

    // 0x141ef998a: add rcx, rdi
    rcx = v6395;

    // 0x141ef998d: sub rdx, rcx
    rdx = t79;

    // 0x141ef9990: sub rax, rcx
    rax = t80;

    // 0x141ef9993: add rcx, r8
    rcx = v6413;

    // 0x141ef999a: add rcx, rdx
    rcx = v6437;

    // 0x141ef999d: sub rax, r8
    rax = v6429;

    // 0x141ef99a0: sub rax, rdx
    rax = v6457;

    // 0x141ef99a7: add rax, rcx
    rax = v6449;

    // 0x141ef99ae: mov r9, qword ptr [rbp - 0x108]
    r9 = v3434;

    // 0x141ef99b5: mov rcx, r9
    rcx = v6496;

    // 0x141ef99ca: mov rax, rcx
    rax = v6500;

    // 0x141ef99de: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3447;

    // 0x141ef99ed: add rdi, rdx
    rdi = v6520;

    // 0x141ef99f0: add rdi, r8
    rdi = v6526;

    // 0x141ef99f3: add rax, r9
    rax = v6496;

    // 0x141ef9a25: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3499;

    // 0x141ef9a2c: imul r8, rdi
    r8 = t81;

    // 0x141ef9a30: sub rdi, rsi
    rdi = t82;

    // 0x141ef9a3d: add rdi, rcx
    rdi = t83;

    // 0x141ef9a40: imul r14, rdi
    r14 = t84;

    // 0x141ef9a44: add rsi, r14
    rsi = t85;

    // 0x141ef9a4b: sub rax, rsi
    rax = t86;

    // 0x141ef9a5c: add r10, rax
    r10 = t87;

    // 0x141ef9a5f: sub rdi, r14
    rdi = t88;

    // 0x141ef9a62: mov rdx, r13
    rdx = v6407;

    // 0x141ef9a69: sub rdi, r10
    rdi = v6690;

    // 0x141ef9a6c: mov rbx, r12
    rbx = v6104;

    // 0x141ef9a73: sub r8, rsi
    r8 = t89;

    // 0x141ef9a76: sub r8, r10
    r8 = v6718;

    // 0x141ef9a79: sub r8, rdi
    r8 = v6726;

    // 0x141ef9a7c: add r8, rcx
    r8 = t90;

    // 0x141ef9a89: mov rax, qword ptr [rbp - 0xd0]
    rax = v4441;

    // 0x141ef9a98: add rsi, rax
    rsi = v6752;

    // 0x141ef9a9b: mov rax, qword ptr [rbp - 0xa0]
    rax = v5210;

    // 0x141ef9abe: sub r11, rcx
    r11 = v6809;

    // 0x141ef9ace: mov r12, rax
    r12 = v6827;

    // 0x141ef9adb: imul rax, qword ptr [rbp - 0x48]
    rax = v6837;

    // 0x141ef9aed: imul r15, qword ptr [rbp - 0x10]
    r15 = t91;

    // 0x141ef9af2: sub rax, r15
    rax = t92;

    // 0x141ef9aff: add r13, rax
    r13 = t93;

    // 0x141ef9b07: sub rax, r13
    rax = v6857;

    // 0x141ef9b14: add r11, rax
    r11 = t94;

    // 0x141ef9b1b: sub rax, r11
    rax = v6879;

    // 0x141ef9b28: add r9, rax
    r9 = t95;

    // 0x141ef9b2f: sub rax, r9
    rax = v6901;

    // 0x141ef9b3c: add r14, rax
    r14 = t96;

    // 0x141ef9b3f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5795;

    // 0x141ef9b53: or rdx, rbx
    rdx = v6712;

    // 0x141ef9b60: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3460;

    // 0x141ef9b64: imul r12, rcx
    r12 = t97;

    // 0x141ef9b6c: add r12, rcx
    r12 = v6975;

    // 0x141ef9b6f: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x141ef9b84: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x141ef9b90: add r12, rcx
    r12 = v7008;

    // 0x141ef9b9a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3486;

    // 0x141ef9ba1: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3608;

    // 0x141ef9ba5: sub rbx, rcx
    rbx = t98;

    // 0x141ef9bad: mov rax, qword ptr [rbp - 0x28]
    rax = v6596;

    // 0x141ef9bb1: sub rax, rcx
    rax = t99;

    // 0x141ef9bb4: sub rax, rbx
    rax = v7055;

    // 0x141ef9bc1: add r12, rax
    r12 = t100;

    // 0x141ef9bc9: add r12, rbx
    r12 = v7049;

    // 0x141ef9bcc: add rcx, r12
    rcx = v7037;

    // 0x141ef9bd6: add r12, rcx
    r12 = v7093;

    // 0x141ef9bd9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x141ef9be4: add r10, qword ptr [rbp - 0x30]
    r10 = v6642;

    // 0x141ef9be8: add r10, rdi
    r10 = v7134;

    // 0x141ef9bf5: add rax, r10
    rax = t101;

    // 0x141ef9bf8: add rax, r8
    rax = v7152;

    // 0x141ef9c09: add rsi, qword ptr [rbp - 0x20]
    rsi = v7179;

    // 0x141ef9c1a: add rax, qword ptr [rbp - 0x10]
    rax = v7197;

    // 0x141ef9c25: mov r12, rcx
    r12 = v7121;

    // 0x141ef9c32: imul rax, qword ptr [rbp - 0x48]
    rax = v7226;

    // 0x141ef9c3b: add rax, r15
    rax = t102;

    // 0x141ef9c3e: add rax, r13
    rax = v7240;

    // 0x141ef9c41: add rax, r11
    rax = v7248;

    // 0x141ef9c44: add rax, r9
    rax = v7256;

    // 0x141ef9c47: add rax, qword ptr [rbp - 0x18]
    rax = t103;

    // 0x141ef9c55: add rcx, r14
    rcx = v7280;

    // 0x141ef9c58: add rcx, rax
    rcx = t104;

    // 0x141ef9c62: pop rbp
    rbp = v2057;

    // 0x1420b0092: mov rbp, rsp
    rbp = v7311;

    // 0x1420b009c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6477;

    // 0x1420b00a5: mov rdx, qword ptr [r12 + 0x88]
    rdx = v6985;

    // 0x1420b00ad: mov rsi, r12
    rsi = v7224;

    // 0x1420b00be: mov rax, r12
    rax = v7361;

    // 0x1420b00c1: sub rax, rcx
    rax = t105;

    // 0x1420b00c8: mov r14, qword ptr [rsi + 0x198]
    r14 = v7205;

    // 0x1420b0129: mov r13, rdi
    r13 = v7493;

    // 0x1420b013d: mov r8, rdx
    r8 = v7346;

    // 0x1420b0140: xor r8, rdi
    r8 = t106;

    // 0x1420b0143: imul r8, rdi
    r8 = t107;

    // 0x1420b0147: mov rcx, r8
    rcx = v7519;

    // 0x1420b014a: shr rcx, 0x3c
    rcx = t108;

    // 0x1420b014e: mov rax, r8
    rax = v7519;

    // 0x1420b0151: shr rax, 0x20
    rax = t109;

    // 0x1420b0155: shr rax, cl
    rax = t110;

    // 0x1420b0158: xor rax, r8
    rax = t111;

    // 0x1420b015b: imul rax, rdi
    rax = t112;

    // 0x1420b0169: mov r10, rdx
    r10 = v7346;

    // 0x1420b016c: xor r10, r9
    r10 = t113;

    // 0x1420b016f: imul r10, r9
    r10 = t114;

    // 0x1420b0173: mov rcx, r10
    rcx = v7570;

    // 0x1420b0176: shr rcx, 0x3c
    rcx = t115;

    // 0x1420b017a: mov rdi, r10
    rdi = v7570;

    // 0x1420b017d: shr rdi, 0x20
    rdi = t116;

    // 0x1420b0181: shr rdi, cl
    rdi = t117;

    // 0x1420b018e: mov rbx, rdx
    rbx = v7346;

    // 0x1420b0191: xor rbx, r11
    rbx = t118;

    // 0x1420b0194: imul rbx, r11
    rbx = t119;

    // 0x1420b0198: mov rcx, rbx
    rcx = v7610;

    // 0x1420b019b: shr rcx, 0x3c
    rcx = t120;

    // 0x1420b019f: mov r8, rbx
    r8 = v7610;

    // 0x1420b01a2: shr r8, 0x20
    r8 = t121;

    // 0x1420b01a6: shr r8, cl
    r8 = t122;

    // 0x1420b01a9: xor rdi, r10
    rdi = t123;

    // 0x1420b01ac: imul rdi, r9
    rdi = t124;

    // 0x1420b01b0: xor r8, rbx
    r8 = t125;

    // 0x1420b01b3: imul r8, r11
    r8 = t126;

    // 0x1420b01c1: mov r10, rdx
    r10 = v7346;

    // 0x1420b01c4: xor r10, r9
    r10 = t127;

    // 0x1420b01c7: imul r10, r9
    r10 = t128;

    // 0x1420b01cb: mov rcx, r10
    rcx = v7672;

    // 0x1420b01ce: shr rcx, 0x3c
    rcx = t129;

    // 0x1420b01d2: mov r11, r10
    r11 = v7672;

    // 0x1420b01d5: shr r11, 0x20
    r11 = t130;

    // 0x1420b01d9: shr r11, cl
    r11 = t131;

    // 0x1420b01dc: xor r11, r10
    r11 = t132;

    // 0x1420b01df: imul r11, r9
    r11 = t133;

    // 0x1420b01e3: mov rcx, r13
    rcx = v7495;

    // 0x1420b01e6: or rcx, r15
    rcx = v7433;

    // 0x1420b01e9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7365;

    // 0x1420b01f9: xor rdi, rax
    rdi = t134;

    // 0x1420b01fc: xor r8, rax
    r8 = t135;

    // 0x1420b01ff: xor r11, rax
    r11 = t136;

    // 0x1420b0214: setne sil
    rsi = t137;

    // 0x1420b021c: sete r10b
    r10 = t138;

    // 0x1420b022c: xor r9, r8
    r9 = t139;

    // 0x1420b022f: setne sil
    rsi = t140;

    // 0x1420b0246: xor r8, rdi
    r8 = t141;

    // 0x1420b0249: setne sil
    rsi = t142;

    // 0x1420b0256: or r8, r9
    r8 = t143;

    // 0x1420b0259: sete dil
    rdi = t144;

    // 0x1420b025d: and r10d, edi
    r10 = t145;

    // 0x1420b0260: mov r11, r10
    r11 = v7884;

    // 0x1420b026d: mov r9, rdx
    r9 = v7346;

    // 0x1420b0270: and r9, rdi
    r9 = t146;

    // 0x1420b0273: add r9, r9
    r9 = t147;

    // 0x1420b0276: add rdi, rdx
    rdi = t148;

    // 0x1420b027d: mov r8, rdi
    r8 = v7912;

    // 0x1420b0280: sub rdi, r9
    rdi = t149;

    // 0x1420b028d: mov r10, rdx
    r10 = v7346;

    // 0x1420b0290: and r10, r9
    r10 = t150;

    // 0x1420b0293: and r8, r9
    r8 = t151;

    // 0x1420b0296: and rdi, r9
    rdi = t152;

    // 0x1420b0299: mov r13, rdx
    r13 = v7346;

    // 0x1420b029c: shr r13, 0x29
    r13 = t153;

    // 0x1420b02a0: shr rdx, 0x28
    rdx = t154;

    // 0x1420b02a4: and edx, 0xd8f88
    rdx = t155;

    // 0x1420b02af: seta bl
    rbx = t156;

    // 0x1420b02b2: or ebx, edx
    rbx = t157;

    // 0x1420b02b7: adc r13d, 0
    r13 = t158;

    // 0x1420b02bb: sub r13d, ebx
    r13 = t159;

    // 0x1420b02be: add r13d, 0x6c7c4
    r13 = t160;

    // 0x1420b02c5: shl r13, 0x29
    r13 = t161;

    // 0x1420b02c9: or r13, rdi
    r13 = t162;

    // 0x1420b02d9: mov rax, qword ptr [rbp - 0xe8]
    rax = v7224;

    // 0x1420b02e0: mov rbx, qword ptr [rax + 0xc0]
    rbx = v2390;

    // 0x1420b02e7: mov rdi, r12
    rdi = v7361;

    // 0x1420b02ed: mov r8, rdi
    r8 = v8079;

    // 0x1420b030e: add r9, r10
    r9 = v8111;

    // 0x1420b0311: mov rdx, qword ptr [rax + 0x18]
    rdx = v6219;

    // 0x1420b031c: mov r8, qword ptr [rax]
    r8 = v5926;

    // 0x1420b0326: mov rdx, qword ptr [rax + 0x10]
    rdx = v6211;

    // 0x1420b0331: mov rdx, qword ptr [rax + 0x30]
    rdx = v6356;

    // 0x1420b033c: mov rdx, qword ptr [rax + 0x60]
    rdx = v6564;

    // 0x1420b0347: mov rdx, qword ptr [rax + 0x58]
    rdx = v6556;

    // 0x1420b0352: mov r15, qword ptr [rax + 0xa8]
    r15 = v2315;

    // 0x1420b0375: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x1420b0383: mov rdx, qword ptr [rax + 0xf0]
    rdx = v7018;

    // 0x1420b0391: mov rsi, qword ptr [rax + 0x100]
    rsi = v7113;

    // 0x1420b039f: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x1420b03ad: mov r8, qword ptr [rax + 0x158]
    r8 = v2059;

    // 0x1420b03bb: mov r8, qword ptr [rax + 0x170]
    r8 = v7160;

    // 0x1420b03c2: mov rax, qword ptr [rax + 8]
    rax = v6130;

    // 0x1420b03c6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7333;

    // 0x1420b03ca: mov r10, qword ptr [rbp - 0x10]
    r10 = v7723;

    // 0x1420b040f: add rdx, r9
    rdx = v8376;

    // 0x1420b0422: mov rcx, r12
    rcx = v8401;

    // 0x1420b0439: mov r10, r13
    r10 = v8057;

    // 0x1420b0443: imul r10, r11
    r10 = t163;

    // 0x1420b0458: imul rcx, r10
    rcx = t164;

    // 0x1420b045c: sub rcx, r13
    rcx = t165;

    // 0x1420b0466: add rax, rcx
    rax = t166;

    // 0x1420b0486: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7403;

    // 0x1420b048d: or rcx, rax
    rcx = v8542;

    // 0x1420b0490: imul r9, rcx
    r9 = v8421;

    // 0x1420b04c3: mov rdi, r12
    rdi = v8401;

    // 0x1420b04d6: imul r9, rcx
    r9 = v8603;

    // 0x1420b04e0: mov r9, r11
    r9 = v7891;

    // 0x1420b04ea: imul r9, r8
    r9 = t167;

    // 0x1420b04ff: imul rdi, r9
    rdi = t168;

    // 0x1420b050a: mov r9, rdi
    r9 = v8661;

    // 0x1420b050d: sub r9, r8
    r9 = t169;

    // 0x1420b0517: add r10, r9
    r10 = v8678;

    // 0x1420b0580: mov rdi, r12
    rdi = v8401;

    // 0x1420b0593: imul r9, rcx
    r9 = v8831;

    // 0x1420b05b9: mov rdi, r12
    rdi = v8401;

    // 0x1420b05cc: imul r9, rcx
    r9 = v8901;

    // 0x1420b05f2: mov rdx, r12
    rdx = v8401;

    // 0x1420b0605: imul rdi, rcx
    rdi = v8971;

    // 0x1420b061c: mov rdi, r12
    rdi = v8401;

    // 0x1420b062f: imul r9, rcx
    r9 = v9020;

    // 0x1420b0646: mov rdi, r12
    rdi = v8401;

    // 0x1420b0659: imul r9, rcx
    r9 = v9069;

    // 0x1420b0674: mov rdi, r12
    rdi = v8401;

    // 0x1420b0687: imul rbx, rcx
    rbx = v9129;

    // 0x1420b06a2: mov rdi, r12
    rdi = v8401;

    // 0x1420b06b5: imul rbx, rcx
    rbx = v9189;

    // 0x1420b06e0: imul rdi, rcx
    rdi = v9247;

    // 0x1420b0702: mov r11, r14
    r11 = v7384;

    // 0x1420b0725: mov r8, qword ptr [rbp - 0x60]
    r8 = v7463;

    // 0x1420b0729: imul r9, r8
    r9 = v9327;

    // 0x1420b074d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7433;

    // 0x1420b0765: sub rax, rcx
    rax = v9391;

    // 0x1420b0778: add r9, rcx
    r9 = v9417;

    // 0x1420b077b: mov r12, qword ptr [rbp - 0x28]
    r12 = v8529;

    // 0x1420b0783: add r9, rdi
    r9 = v9425;

    // 0x1420b07b7: imul rax, r8
    rax = v9486;

    // 0x1420b07bb: mov r15, r8
    r15 = v9335;

    // 0x1420b07f2: sub rcx, rdi
    rcx = v9548;

    // 0x1420b0809: add rax, rdi
    rax = v9574;

    // 0x1420b081d: add rcx, rbx
    rcx = v9592;

    // 0x1420b0831: mov r12, qword ptr [rbp - 0x50]
    r12 = v7346;

    // 0x1420b0835: mov rdi, r12
    rdi = v9625;

    // 0x1420b0838: xor rdi, rax
    rdi = t170;

    // 0x1420b083b: imul rdi, rax
    rdi = t171;

    // 0x1420b083f: mov rcx, rdi
    rcx = v9636;

    // 0x1420b0842: shr rcx, 0x3c
    rcx = t172;

    // 0x1420b0846: mov rsi, rdi
    rsi = v9636;

    // 0x1420b0849: shr rsi, 0x20
    rsi = t173;

    // 0x1420b084d: shr rsi, cl
    rsi = t174;

    // 0x1420b0850: xor rsi, rdi
    rsi = t175;

    // 0x1420b0853: imul rsi, rax
    rsi = t176;

    // 0x1420b0857: xor rsi, qword ptr [rbp - 0x18]
    rsi = t177;

    // 0x1420b085b: mov r9, rsi
    r9 = v9676;

    // 0x1420b086f: mov r8, qword ptr [rbp - 0x10]
    r8 = v8332;

    // 0x1420b0873: mov rax, r8
    rax = v9698;

    // 0x1420b0876: xor rax, rsi
    rax = v9696;

    // 0x1420b087d: mov rcx, rax
    rcx = v9709;

    // 0x1420b0884: mov rbx, rax
    rbx = v9709;

    // 0x1420b088b: shr rbx, cl
    rbx = v9724;

    // 0x1420b089b: mov r14, r8
    r14 = v9698;

    // 0x1420b089e: xor r14, rdi
    r14 = v9745;

    // 0x1420b08a5: mov rcx, r14
    rcx = v9756;

    // 0x1420b08ac: mov rax, r14
    rax = v9756;

    // 0x1420b08cb: add rdi, r9
    rdi = t178;

    // 0x1420b08ce: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t179;

    // 0x1420b08d9: mov r13, r11
    r13 = v9299;

    // 0x1420b08dc: mov r9, r15
    r9 = v9498;

    // 0x1420b08f3: sub rsi, rdi
    rsi = t180;

    // 0x1420b08f6: imul rsi, rcx
    rsi = v9840;

    // 0x1420b0911: mov r11, r14
    r11 = v9876;

    // 0x1420b0925: mov r14, r8
    r14 = v9698;

    // 0x1420b0928: xor r14, rbx
    r14 = v9891;

    // 0x1420b092f: mov rcx, r14
    rcx = v9902;

    // 0x1420b0936: mov r15, r14
    r15 = v9902;

    // 0x1420b0979: mov rbx, r8
    rbx = v9698;

    // 0x1420b097c: xor rbx, r10
    rbx = v9986;

    // 0x1420b0983: mov rcx, rbx
    rcx = v9997;

    // 0x1420b098a: mov r14, rbx
    r14 = v9997;

    // 0x1420b09da: mov r14, r8
    r14 = v9698;

    // 0x1420b09dd: xor r14, rdx
    r14 = v10109;

    // 0x1420b09e4: mov rcx, r14
    rcx = v10120;

    // 0x1420b09eb: mov r15, r14
    r15 = v10120;

    // 0x1420b09ff: add rsi, rdi
    rsi = t181;

    // 0x1420b0a02: sub r15, rsi
    r15 = t182;

    // 0x1420b0a0f: add r8, r15
    r8 = t183;

    // 0x1420b0a23: add r8, rsi
    r8 = v10167;

    // 0x1420b0a30: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8257;

    // 0x1420b0a37: mov rdi, rdx
    rdi = v10227;

    // 0x1420b0a3a: xor rdi, rsi
    rdi = v10225;

    // 0x1420b0a41: mov rcx, rdi
    rcx = v10238;

    // 0x1420b0a48: mov rax, rdi
    rax = v10238;

    // 0x1420b0a5f: mov r14, rdx
    r14 = v10227;

    // 0x1420b0a62: mov r15, rdx
    r15 = v10227;

    // 0x1420b0a65: xor r14, rdi
    r14 = v10274;

    // 0x1420b0a6c: mov rcx, r14
    rcx = v10287;

    // 0x1420b0a73: mov r10, r14
    r10 = v10287;

    // 0x1420b0a88: mov r11, r13
    r11 = v9816;

    // 0x1420b0a95: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7433;

    // 0x1420b0aa6: sub r9, r8
    r9 = t184;

    // 0x1420b0ad6: mov rdx, rdi
    rdx = v10426;

    // 0x1420b0ae7: mov rdi, r15
    rdi = v10278;

    // 0x1420b0aea: xor rdi, rax
    rdi = v10441;

    // 0x1420b0af1: mov rcx, rdi
    rcx = v10452;

    // 0x1420b0af8: mov r14, rdi
    r14 = v10452;

    // 0x1420b0b35: mov rdi, r15
    rdi = v10278;

    // 0x1420b0b38: xor rdi, rax
    rdi = v10535;

    // 0x1420b0b3f: mov rcx, rdi
    rcx = v10546;

    // 0x1420b0b46: mov r14, rdi
    r14 = v10546;

    // 0x1420b0b90: xor r15, r14
    r15 = v10655;

    // 0x1420b0b97: mov rcx, r15
    rcx = v10664;

    // 0x1420b0b9e: mov rax, r15
    rax = v10664;

    // 0x1420b0bb9: mov rcx, rax
    rcx = v10704;

    // 0x1420b0bbc: sub rcx, r8
    rcx = t185;

    // 0x1420b0bbf: sub rcx, r9
    rcx = v10724;

    // 0x1420b0bcc: add r10, rcx
    r10 = t186;

    // 0x1420b0bd9: mov rax, r12
    rax = v9625;

    // 0x1420b0bdc: xor r12, r15
    r12 = t187;

    // 0x1420b0bdf: imul r12, r15
    r12 = t188;

    // 0x1420b0be3: mov rcx, r12
    rcx = v10761;

    // 0x1420b0be6: shr rcx, 0x3c
    rcx = t189;

    // 0x1420b0bea: mov r14, r12
    r14 = v10761;

    // 0x1420b0bed: shr r14, 0x20
    r14 = t190;

    // 0x1420b0bf1: shr r14, cl
    r14 = t191;

    // 0x1420b0bfe: mov r13, rax
    r13 = v10752;

    // 0x1420b0c01: mov rdi, rax
    rdi = v10752;

    // 0x1420b0c04: xor r13, rsi
    r13 = t192;

    // 0x1420b0c07: imul r13, rsi
    r13 = t193;

    // 0x1420b0c0b: mov rcx, r13
    rcx = v10803;

    // 0x1420b0c0e: shr rcx, 0x3c
    rcx = t194;

    // 0x1420b0c12: mov rax, r13
    rax = v10803;

    // 0x1420b0c15: shr rax, 0x20
    rax = t195;

    // 0x1420b0c19: shr rax, cl
    rax = t196;

    // 0x1420b0c1c: xor r14, r12
    r14 = t197;

    // 0x1420b0c1f: imul r14, r15
    r14 = t198;

    // 0x1420b0c23: xor rax, r13
    rax = t199;

    // 0x1420b0c26: imul rax, rsi
    rax = t200;

    // 0x1420b0c3a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8529;

    // 0x1420b0c47: add r15, r8
    r15 = v10217;

    // 0x1420b0c54: sub rdx, r15
    rdx = t201;

    // 0x1420b0c62: xor r14, rax
    r14 = t202;

    // 0x1420b0c80: mov r13, rdi
    r13 = v10794;

    // 0x1420b0c83: mov r14, rdi
    r14 = v10794;

    // 0x1420b0c86: xor r14, rsi
    r14 = t203;

    // 0x1420b0c89: imul r14, rsi
    r14 = t204;

    // 0x1420b0c8d: mov rcx, r14
    rcx = v10960;

    // 0x1420b0c90: shr rcx, 0x3c
    rcx = t205;

    // 0x1420b0c94: mov r12, r14
    r12 = v10960;

    // 0x1420b0c97: shr r12, 0x20
    r12 = t206;

    // 0x1420b0c9b: shr r12, cl
    r12 = t207;

    // 0x1420b0ca8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9089;

    // 0x1420b0cb1: xor r12, r14
    r12 = t208;

    // 0x1420b0cb4: imul r12, rsi
    r12 = t209;

    // 0x1420b0cb8: xor r12, rax
    r12 = t210;

    // 0x1420b0cc8: sete r11b
    r11 = t211;

    // 0x1420b0cd6: mov r14, r13
    r14 = v10949;

    // 0x1420b0cd9: xor r14, rsi
    r14 = t212;

    // 0x1420b0cdc: imul r14, rsi
    r14 = t213;

    // 0x1420b0ce0: mov rcx, r14
    rcx = v11053;

    // 0x1420b0ce3: shr rcx, 0x3c
    rcx = t214;

    // 0x1420b0ce7: mov r12, r14
    r12 = v11053;

    // 0x1420b0cea: shr r12, 0x20
    r12 = t215;

    // 0x1420b0cee: shr r12, cl
    r12 = t216;

    // 0x1420b0cfb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9149;

    // 0x1420b0d04: xor r12, r14
    r12 = t217;

    // 0x1420b0d07: imul r12, rsi
    r12 = t218;

    // 0x1420b0d0b: xor r12, rax
    r12 = t219;

    // 0x1420b0d1b: sete r14b
    r14 = t220;

    // 0x1420b0d2d: mov r12, r13
    r12 = v10949;

    // 0x1420b0d30: xor r12, rsi
    r12 = t221;

    // 0x1420b0d33: imul r12, rsi
    r12 = t222;

    // 0x1420b0d37: mov rcx, r12
    rcx = v11150;

    // 0x1420b0d3a: shr rcx, 0x3c
    rcx = t223;

    // 0x1420b0d3e: mov r13, r12
    r13 = v11150;

    // 0x1420b0d41: shr r13, 0x20
    r13 = t224;

    // 0x1420b0d45: shr r13, cl
    r13 = t225;

    // 0x1420b0d52: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9209;

    // 0x1420b0d5b: xor r13, r12
    r13 = t226;

    // 0x1420b0d5e: imul r13, rsi
    r13 = t227;

    // 0x1420b0d62: xor r13, rax
    r13 = t228;

    // 0x1420b0d65: sub r13, r8
    r13 = t229;

    // 0x1420b0d68: sub r13, r9
    r13 = v11220;

    // 0x1420b0d6b: sub r13, r10
    r13 = v11228;

    // 0x1420b0d6e: sub r13, rdx
    r13 = v11236;

    // 0x1420b0d7b: add rax, r13
    rax = t230;

    // 0x1420b0d7e: add r15, qword ptr [rbp - 0x110]
    r15 = t231;

    // 0x1420b0d85: add r15, rdx
    r15 = v11262;

    // 0x1420b0d92: add rdx, r15
    rdx = t232;

    // 0x1420b0d95: mov ecx, r11d
    rcx = t233;

    // 0x1420b0d98: and cl, byte ptr [rbp - 0x40]
    rcx = t234;

    // 0x1420b0d9b: and cl, r14b
    rcx = t235;

    // 0x1420b0d9e: movzx r14d, cl
    r14 = t236;

    // 0x1420b0dad: add rdx, rax
    rdx = v11280;

    // 0x1420b0dbe: imul rax, qword ptr [rbp - 0x130]
    rax = t237;

    // 0x1420b0dc6: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v9816;

    // 0x1420b0dd5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8332;

    // 0x1420b0ddc: mov r12, qword ptr [rbp - 0x140]
    r12 = v8474;

    // 0x1420b0de3: add rdx, r12
    rdx = v11384;

    // 0x1420b0de6: mov r13, qword ptr [rbp - 0xe0]
    r13 = v9820;

    // 0x1420b0ded: imul rdx, r13
    rdx = v11386;

    // 0x1420b0df1: mov r15, qword ptr [rbp - 0xb8]
    r15 = v8493;

    // 0x1420b0df8: sub r15, rdx
    r15 = t238;

    // 0x1420b0dfb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10195;

    // 0x1420b0e13: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8216;

    // 0x1420b0e1a: lea r10, [r12 + rdi]
    r10 = t239;

    // 0x1420b0e1e: add r8, r10
    r8 = t240;

    // 0x1420b0e21: sub r8, rdx
    r8 = t241;

    // 0x1420b0e24: sub r8, rcx
    r8 = v11437;

    // 0x1420b0e31: add rsi, r8
    rsi = t242;

    // 0x1420b0e42: add r9, r12
    r9 = t243;

    // 0x1420b0e4a: sub r9, rdx
    r9 = t244;

    // 0x1420b0e4d: sub r9, rcx
    r9 = v11481;

    // 0x1420b0e50: sub r9, rsi
    r9 = v11489;

    // 0x1420b0e5d: add r8, r9
    r8 = t245;

    // 0x1420b0e6d: add r9, r10
    r9 = t246;

    // 0x1420b0e70: add rax, qword ptr [rbp - 0x68]
    rax = t247;

    // 0x1420b0e74: add rax, rdx
    rax = t248;

    // 0x1420b0e77: sub r9, rdx
    r9 = t249;

    // 0x1420b0e7a: sub r9, rcx
    r9 = v11548;

    // 0x1420b0e7d: add rcx, rsi
    rcx = v11477;

    // 0x1420b0e80: sub r9, rsi
    r9 = v11556;

    // 0x1420b0e83: mov r12, qword ptr [rbp - 0xd8]
    r12 = v10856;

    // 0x1420b0e8e: sub r9, r8
    r9 = v11572;

    // 0x1420b0e9b: add rdx, r9
    rdx = t250;

    // 0x1420b0e9e: add rax, rcx
    rax = v11540;

    // 0x1420b0ea1: mov rsi, r15
    rsi = v11402;

    // 0x1420b0ea4: sub rsi, rcx
    rsi = v11612;

    // 0x1420b0ea7: add rax, r8
    rax = v11604;

    // 0x1420b0eaa: sub rsi, r8
    rsi = v11614;

    // 0x1420b0eb2: add rax, rdx
    rax = v11622;

    // 0x1420b0eb5: sub rsi, rdx
    rsi = v11630;

    // 0x1420b0ebc: add rsi, rax
    rsi = v11642;

    // 0x1420b0ec6: mov rax, qword ptr [rbp - 0x180]
    rax = v7854;

    // 0x1420b0ecd: or rax, qword ptr [rbp - 0x90]
    rax = t251;

    // 0x1420b0ed4: mov r9, qword ptr [rbp - 0x38]
    r9 = v7794;

    // 0x1420b0ed8: or r9, rax
    r9 = t252;

    // 0x1420b0ee4: mov rax, qword ptr [rbp - 0x30]
    rax = v7433;

    // 0x1420b0eec: mov rcx, rbx
    rcx = v11356;

    // 0x1420b0ef1: or r9, rax
    r9 = v11692;

    // 0x1420b0f03: mov rdi, qword ptr [rbp - 0x118]
    rdi = v9876;

    // 0x1420b0f0f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10426;

    // 0x1420b0f19: and r11b, byte ptr [rbp - 0x80]
    r11 = t253;

    // 0x1420b0f1d: and r11b, byte ptr [rbp - 0x40]
    r11 = t254;

    // 0x1420b0f21: movzx ebx, r11b
    rbx = t255;

    // 0x1420b0f25: or ebx, ecx
    rbx = t256;

    // 0x1420b0f27: mov r8, rcx
    r8 = v11719;

    // 0x1420b0f2d: mov r10, r13
    r10 = v11394;

    // 0x1420b0f30: or r9, r13
    r9 = t257;

    // 0x1420b0f33: or r9, rbx
    r9 = v11821;

    // 0x1420b0f36: or r9, rdx
    r9 = v11828;

    // 0x1420b0f39: or r9, rdi
    r9 = v11835;

    // 0x1420b0f46: imul rcx, r9
    rcx = t258;

    // 0x1420b0f4a: mov rax, r9
    rax = v11842;

    // 0x1420b0f5b: mul rdx
    rax = t259;
    rdx = t260;

    // 0x1420b0f5e: add rdx, rcx
    rdx = t261;

    // 0x1420b0f6b: add rax, rcx
    rax = t262;

    // 0x1420b0f78: adc rcx, rdx
    rcx = t263;

    // 0x1420b0f85: mov rdi, qword ptr [rbp - 0x128]
    rdi = v9278;

    // 0x1420b0f91: mov rdx, qword ptr [rbp - 0x170]
    rdx = v8164;

    // 0x1420b0f9c: mov rdi, qword ptr [rbp - 0x178]
    rdi = v8138;

    // 0x1420b0fae: add rdx, rdi
    rdx = v11934;

    // 0x1420b0fb1: add rdx, rcx
    rdx = v11928;

    // 0x1420b0fb8: mov r11, qword ptr [rbp - 0xc0]
    r11 = v7891;

    // 0x1420b0fbf: mov rcx, r11
    rcx = v11981;

    // 0x1420b0fc2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8177;

    // 0x1420b0fc9: imul rcx, rdx
    rcx = t264;

    // 0x1420b0fd7: imul rax, rcx
    rax = t265;

    // 0x1420b0fe5: imul r9, rcx
    r9 = t266;

    // 0x1420b0fe9: add rax, rdx
    rax = t267;

    // 0x1420b0fec: mov rcx, rdx
    rcx = v11985;

    // 0x1420b0fef: mov rdx, r9
    rdx = v11999;

    // 0x1420b0ff2: sub rdx, rcx
    rdx = t268;

    // 0x1420b0ff5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8296;

    // 0x1420b0ffc: add rcx, rdx
    rcx = t269;

    // 0x1420b0fff: imul rcx, r13
    rcx = v12025;

    // 0x1420b1003: sub r9, rcx
    r9 = t270;

    // 0x1420b1006: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10195;

    // 0x1420b100d: mov rsi, r15
    rsi = v12045;

    // 0x1420b101e: mov r14, r8
    r14 = v11810;

    // 0x1420b1024: add rdi, rdx
    rdi = t271;

    // 0x1420b1027: sub rdi, rcx
    rdi = t272;

    // 0x1420b102a: sub rdi, rsi
    rdi = v12072;

    // 0x1420b1037: add r8, rdi
    r8 = t273;

    // 0x1420b1047: add rdi, rdx
    rdi = t274;

    // 0x1420b104a: add rax, rcx
    rax = t275;

    // 0x1420b104d: sub rdi, rcx
    rdi = t276;

    // 0x1420b1050: mov r14, r12
    r14 = v11580;

    // 0x1420b1053: mov rcx, r12
    rcx = v11580;

    // 0x1420b1056: mov r12, qword ptr [rbp - 0x18]
    r12 = v10365;

    // 0x1420b105a: or rcx, r12
    rcx = v12135;

    // 0x1420b1065: sub rdi, rsi
    rdi = v12123;

    // 0x1420b106c: sub rdi, r8
    rdi = v12159;

    // 0x1420b1079: add rdx, rdi
    rdx = t277;

    // 0x1420b107c: add rax, rcx
    rax = v12115;

    // 0x1420b107f: sub r9, rcx
    r9 = v12037;

    // 0x1420b1082: mov r8, qword ptr [rbp - 0x78]
    r8 = v10909;

    // 0x1420b108a: add rax, rdx
    rax = v12187;

    // 0x1420b108d: sub r9, rdx
    r9 = v12195;

    // 0x1420b1090: mov r13, qword ptr [rbp - 0x48]
    r13 = v11309;

    // 0x1420b1098: add r9, rax
    r9 = v12209;

    // 0x1420b10a9: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7333;

    // 0x1420b10ad: imul rax, rdi
    rax = t278;

    // 0x1420b10b1: mov rcx, r11
    rcx = v11981;

    // 0x1420b10b4: imul rcx, rdi
    rcx = t279;

    // 0x1420b10c2: imul rdx, rcx
    rdx = t280;

    // 0x1420b10c6: add rdx, rax
    rdx = t281;

    // 0x1420b10d3: imul rax, rdi
    rax = t282;

    // 0x1420b10e1: imul rdi, rcx
    rdi = t283;

    // 0x1420b10e5: add rdi, rax
    rdi = t284;

    // 0x1420b10e8: or r12, r8
    r12 = v12203;

    // 0x1420b10eb: or r12, r10
    r12 = v11819;

    // 0x1420b10ee: or r14, r13
    r14 = v12225;

    // 0x1420b10f5: or r12, r14
    r12 = v12305;

    // 0x1420b10f8: or r12, r15
    r12 = v12330;

    // 0x1420b10fb: imul rdi, r12
    rdi = v12290;

    // 0x1420b1106: add rdi, rdx
    rdi = t285;

    // 0x1420b111a: mov rax, qword ptr [rbp - 0x38]
    rax = v11842;

    // 0x1420b111e: imul rcx, rax
    rcx = t286;

    // 0x1420b112c: mul rdx
    rax = t287;
    rdx = t288;

    // 0x1420b112f: add rdx, rcx
    rdx = t289;

    // 0x1420b113c: add rax, rcx
    rax = t290;

    // 0x1420b1149: adc rcx, rdx
    rcx = t291;

    // 0x1420b114c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8203;

    // 0x1420b1157: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8190;

    // 0x1420b116c: add rdx, rdi
    rdx = v12429;

    // 0x1420b116f: add rdx, rcx
    rdx = v12423;

    // 0x1420b1179: mov rax, qword ptr [rbp - 0x50]
    rax = v7346;

    // 0x1420b117d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8057;

    // 0x1420b1181: sub rax, rcx
    rax = t292;

    // 0x1420b1184: or r12, r11
    r12 = t293;

    // 0x1420b1187: imul r12, rax
    r12 = t294;

    // 0x1420b118b: add r12, rcx
    r12 = t295;

    // 0x1420b1192: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v8231;

    // 0x1420b11aa: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v8218;

    // 0x1420b11c4: mov rsi, rdx
    rsi = v12550;

    // 0x1420b11c7: mov r14, qword ptr [rbp - 0xa8]
    r14 = v9816;

    // 0x1420b11dd: mov rax, qword ptr [rbp - 0xc8]
    rax = v7403;

    // 0x1420b11e4: or rax, rdx
    rax = v12586;

    // 0x1420b11e7: or rax, qword ptr [rbp - 0x20]
    rax = v12588;

    // 0x1420b11eb: or rax, rbx
    rax = v12595;

    // 0x1420b11ee: imul rsi, rax
    rsi = v12558;

    // 0x1420b11f2: mul rcx
    rax = v12542;

    // 0x1420b11f5: add rdx, rsi
    rdx = v12609;

    // 0x1420b120e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8332;

    // 0x1420b1214: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8270;

    // 0x1420b121b: or eax, ecx
    rax = t296;

    // 0x1420b121d: lea r12d, [rdx + rcx]
    r12 = t297;

    // 0x1420b1221: mov r15, rdx
    r15 = v12664;

    // 0x1420b1224: mov edi, r12d
    rdi = t297;

    // 0x1420b122f: mov ebx, ecx
    rbx = t298;

    // 0x1420b1231: mov rsi, rcx
    rsi = v12668;

    // 0x1420b1234: and ebx, edx
    rbx = t299;

    // 0x1420b1236: and edi, edx
    rdi = t300;

    // 0x1420b123b: mov rcx, r15
    rcx = v12681;

    // 0x1420b1242: mov rax, rsi
    rax = v12698;

    // 0x1420b1245: mov r10, rsi
    r10 = v12698;

    // 0x1420b1248: shr rax, 0x1c
    rax = t301;

    // 0x1420b124c: mov r11d, eax
    r11 = t302;

    // 0x1420b124f: and r11d, edx
    r11 = t303;

    // 0x1420b1252: lea r9d, [rcx + rax]
    r9 = t304;

    // 0x1420b1256: or eax, ecx
    rax = t305;

    // 0x1420b1265: seta bl
    rbx = t306;

    // 0x1420b1268: add r9d, esi
    r9 = t304;

    // 0x1420b126b: mov r8d, r9d
    r8 = t304;

    // 0x1420b126e: and r8d, edx
    r8 = t307;

    // 0x1420b1274: sub r9d, ebx
    r9 = t308;

    // 0x1420b1277: and edx, r9d
    rdx = t309;

    // 0x1420b127a: shl r9, 0x1c
    r9 = t310;

    // 0x1420b127e: or r12, r9
    r12 = v12842;

    // 0x1420b1281: mov r9, r10
    r9 = v12734;

    // 0x1420b1284: shr r9, 0x38
    r9 = t311;

    // 0x1420b1293: or r10b, r9b
    r10 = t312;

    // 0x1420b12a4: seta r11b
    r11 = t313;

    // 0x1420b12b2: mov r13, qword ptr [rbp - 0x168]
    r13 = v9439;

    // 0x1420b12b9: mov r14, qword ptr [rbp - 0x160]
    r14 = v9604;

    // 0x1420b12d8: mov r15, qword ptr [rbp - 0xe8]
    r15 = v7224;

    // 0x1420b12df: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11331;

    // 0x1420b12e6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11662;

    // 0x1420b12f1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11938;

    // 0x1420b12f9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11962;

    // 0x1420b1301: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12231;

    // 0x1420b1309: mov rcx, qword ptr [rbp - 0x88]
    rcx = v12359;

    // 0x1420b1314: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12433;

    // 0x1420b131f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12457;

    // 0x1420b132a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12499;

    // 0x1420b1335: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12645;

    // 0x1420b1340: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12626;

    // 0x1420b134b: seta cl
    rcx = t314;

    // 0x1420b134e: add eax, ebx
    rax = t315;

    // 0x1420b1350: neg eax
    rax = t316;

    // 0x1420b1357: sete al
    rax = t317;

    // 0x1420b135a: and bl, al
    rbx = t318;

    // 0x1420b135c: or bl, cl
    rbx = t319;

    // 0x1420b135e: add bl, r10b
    rbx = t320;

    // 0x1420b1361: mov eax, ebx
    rax = t321;

    // 0x1420b1363: mul dil
    rax = t322;

    // 0x1420b1366: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12865;

    // 0x1420b136a: add cl, r9b
    rcx = t312;

    // 0x1420b136d: add cl, sil
    rcx = t312;

    // 0x1420b1370: mov rdx, rcx
    rdx = v13188;

    // 0x1420b137d: and rcx, r12
    rcx = t323;

    // 0x1420b1380: add dl, al
    rdx = t324;

    // 0x1420b1382: movzx eax, dl
    rax = t325;

    // 0x1420b1385: shl rax, 0x38
    rax = t326;

    // 0x1420b1389: or rcx, rax
    rcx = t327;

    // 0x1420b138c: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v7493;

    // 0x1420b1393: or rdi, qword ptr [rbp - 0x38]
    rdi = v12568;

    // 0x1420b1397: mov r9, qword ptr [rbp - 0x78]
    r9 = v10909;

    // 0x1420b139b: or rdi, r9
    rdi = v13242;

    // 0x1420b139e: or rdi, qword ptr [rbp - 0x18]
    rdi = v10365;

    // 0x1420b13a2: or rdi, qword ptr [rbp - 0x70]
    rdi = v12312;

    // 0x1420b13a6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v10195;

    // 0x1420b13ad: or rdi, r8
    rdi = v13265;

    // 0x1420b13b0: mov rax, qword ptr [rbp - 0x1d0]
    rax = v8244;

    // 0x1420b13b7: sub rax, rcx
    rax = t328;

    // 0x1420b13be: add rax, rcx
    rax = v13226;

    // 0x1420b13d2: mov r12, qword ptr [rbp - 0xa8]
    r12 = v9816;

    // 0x1420b13dc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8257;

    // 0x1420b13f3: imul rdx, qword ptr [rbp - 0x90]
    rdx = v13330;

    // 0x1420b1412: mov rax, qword ptr [rbp - 0xf8]
    rax = v8270;

    // 0x1420b1419: sub rax, rcx
    rax = t329;

    // 0x1420b1420: add rax, rcx
    rax = v13226;

    // 0x1420b142a: mov rax, qword ptr [rbp - 0x1e0]
    rax = v8283;

    // 0x1420b1431: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v8317;

    // 0x1420b1438: sub rax, rcx
    rax = v13404;

    // 0x1420b143f: add rax, rcx
    rax = v13406;

    // 0x1420b1449: mov rax, qword ptr [rbp - 0xc8]
    rax = v7403;

    // 0x1420b1450: or rax, r9
    rax = v13439;

    // 0x1420b145a: or rax, qword ptr [rbp - 0x150]
    rax = v13448;

    // 0x1420b1468: mov r13, qword ptr [rbp - 0x48]
    r13 = v11309;

    // 0x1420b146c: or rax, r13
    rax = v13462;

    // 0x1420b146f: mov rcx, rax
    rcx = v13471;

    // 0x1420b147c: imul rax, rcx
    rax = v13480;

    // 0x1420b148d: imul rcx, qword ptr [rbp - 0x108]
    rcx = v8296;

    // 0x1420b14a6: imul rax, qword ptr [rbp - 0x1b8]
    rax = t330;

    // 0x1420b14ae: add rax, qword ptr [rbp - 0x1c0]
    rax = t331;

    // 0x1420b14b5: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v8697;

    // 0x1420b14bc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9820;

    // 0x1420b14c3: imul r11, rsi
    r11 = v13525;

    // 0x1420b14d1: mov r14, qword ptr [rbp - 0xc0]
    r14 = v7891;

    // 0x1420b14d8: imul rdx, r14
    rdx = t332;

    // 0x1420b14e6: add rcx, rdx
    rcx = t333;

    // 0x1420b14e9: imul rcx, rsi
    rcx = v13543;

    // 0x1420b14ed: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v8661;

    // 0x1420b14f4: sub r10, r11
    r10 = t334;

    // 0x1420b14f7: sub rdx, rcx
    rdx = t335;

    // 0x1420b1504: add rsi, rdx
    rsi = t336;

    // 0x1420b1507: mov rdi, r8
    rdi = v13265;

    // 0x1420b151f: mov rbx, qword ptr [rbp - 0x1f0]
    rbx = v8678;

    // 0x1420b1526: add r8, rbx
    r8 = t337;

    // 0x1420b1529: sub r8, r11
    r8 = t338;

    // 0x1420b152c: sub r8, rdi
    r8 = v13612;

    // 0x1420b1539: add r9, r8
    r9 = t339;

    // 0x1420b154e: add r8, rbx
    r8 = t340;

    // 0x1420b1551: add rax, r11
    rax = t341;

    // 0x1420b1554: sub r8, r11
    r8 = t342;

    // 0x1420b1557: sub r8, rdi
    r8 = v13667;

    // 0x1420b155a: add rdi, r9
    rdi = v13638;

    // 0x1420b155d: sub r8, r9
    r8 = v13675;

    // 0x1420b156a: add r9, r8
    r9 = t343;

    // 0x1420b156d: add rax, rdi
    rax = v13659;

    // 0x1420b1570: mov r8, r10
    r8 = v13557;

    // 0x1420b1573: sub r8, rdi
    r8 = v13717;

    // 0x1420b1576: mov r10, qword ptr [rbp - 0x78]
    r10 = v10909;

    // 0x1420b157e: add rax, r9
    rax = v13709;

    // 0x1420b1581: sub r8, r9
    r8 = v13719;

    // 0x1420b1588: add r8, rax
    r8 = v13733;

    // 0x1420b1592: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v9676;

    // 0x1420b1599: mov r8, qword ptr [rbp - 0x158]
    r8 = v10704;

    // 0x1420b15a0: sub r8, rdi
    r8 = t344;

    // 0x1420b15ad: add rax, r8
    rax = t345;

    // 0x1420b15b0: add rdi, qword ptr [rbp - 0x110]
    rdi = t346;

    // 0x1420b15b7: mov r8, rdi
    r8 = v13794;

    // 0x1420b15c4: add rdi, r8
    rdi = t347;

    // 0x1420b15c7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v10856;

    // 0x1420b15d2: add rdi, rax
    rdi = v13806;

    // 0x1420b15e6: imul rax, r14
    rax = t348;

    // 0x1420b15ea: sub rdx, rsi
    rdx = v13565;

    // 0x1420b15f7: add rdi, rdx
    rdi = t349;

    // 0x1420b15ff: sub rdx, rdi
    rdx = v13845;

    // 0x1420b160c: add r8, rdx
    r8 = t350;

    // 0x1420b1613: sub rdx, r8
    rdx = v13867;

    // 0x1420b1620: add r9, rdx
    r9 = t351;

    // 0x1420b1627: sub rdx, r9
    rdx = v13889;

    // 0x1420b1634: add r10, rdx
    r10 = t352;

    // 0x1420b163b: add rax, qword ptr [rbp - 0x100]
    rax = t353;

    // 0x1420b1642: add rax, rcx
    rax = t354;

    // 0x1420b1645: add rax, rsi
    rax = v13941;

    // 0x1420b1648: add rax, rdi
    rax = v13949;

    // 0x1420b164b: add rax, r8
    rax = v13957;

    // 0x1420b164e: add rax, r9
    rax = v13965;

    // 0x1420b1651: add rax, r10
    rax = v13973;

    // 0x1420b165e: add rcx, rax
    rcx = t355;

    // 0x1420b1661: add rcx, qword ptr [rbp - 0x58]
    rcx = t356;

    // 0x1420b1665: mov r12, r15
    r12 = v12975;

    // 0x1420b166f: pop rbp
    rbp = v7306;

    // 0x140428e7d: mov rsp, r12
    rsp = v14007;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12990;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13029;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13042;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13081;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13288;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13352;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13385;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13420;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13496;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13753;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14041;

    // 0x14014ff7b: mov rax, rcx
    rax = v14035;

    // 0x14014ff88: mov r10, rsi
    r10 = v14169;

    // 0x14014ff8b: imul r10, r8
    r10 = t357;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14177;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t358;

    // 0x14014ff96: mov rcx, r10
    rcx = v14177;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t359;

    // 0x14014ff9d: shr rbx, cl
    rbx = t360;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14091;

    // 0x14014ffa3: xor rbx, r10
    rbx = t361;

    // 0x14014ffa6: imul rbx, r8
    rbx = t362;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t363;

    // 0x14014ffad: shl rax, 0x30
    rax = t364;

    // 0x14014ffb1: or rax, r9
    rax = t365;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t366;

    // 0x14014ffc9: neg rcx
    rcx = t367;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t368;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t369;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t370;

    // 0x14014fff8: imul rdx, rbx
    rdx = t371;

    // 0x140150003: sub r9, rdx
    r9 = t372;

    // 0x140150006: mov rdx, rax
    rdx = v14233;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t373;
    *(uint8_t*)0x7fff001fee4e = t374;
    *(uint8_t*)0x7fff001fee4d = t375;
    *(uint8_t*)0x7fff001fee4c = t376;
    *(uint8_t*)0x7fff001fee4b = t377;
    *(uint8_t*)0x7fff001fee4a = t378;
    *(uint8_t*)0x7fff001fee49 = t379;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t380;
    *(uint8_t*)0x7fff001fee76 = t381;
    *(uint8_t*)0x7fff001fee75 = t382;
    *(uint8_t*)0x7fff001fee74 = t383;
    *(uint8_t*)0x7fff001fee73 = t384;
    *(uint8_t*)0x7fff001fee72 = t385;
    *(uint8_t*)0x7fff001fee71 = t386;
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
    *(uint8_t*)0x7fff001fee97 = t387;
    *(uint8_t*)0x7fff001fee96 = t388;
    *(uint8_t*)0x7fff001fee95 = t389;
    *(uint8_t*)0x7fff001fee94 = t390;
    *(uint8_t*)0x7fff001fee93 = t391;
    *(uint8_t*)0x7fff001fee92 = t392;
    *(uint8_t*)0x7fff001fee91 = t393;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t394;
    *(uint8_t*)0x7fff001feece = t395;
    *(uint8_t*)0x7fff001feecd = t396;
    *(uint8_t*)0x7fff001feecc = t397;
    *(uint8_t*)0x7fff001feecb = t398;
    *(uint8_t*)0x7fff001feeca = t399;
    *(uint8_t*)0x7fff001feec9 = t400;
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
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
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
    *(uint8_t*)0x7fff001fef2f = t408;
    *(uint8_t*)0x7fff001fef2e = t409;
    *(uint8_t*)0x7fff001fef2d = t410;
    *(uint8_t*)0x7fff001fef2c = t411;
    *(uint8_t*)0x7fff001fef2b = t412;
    *(uint8_t*)0x7fff001fef2a = t413;
    *(uint8_t*)0x7fff001fef29 = t414;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t415;
    *(uint8_t*)0x7fff001fef3e = t416;
    *(uint8_t*)0x7fff001fef3d = t417;
    *(uint8_t*)0x7fff001fef3c = t418;
    *(uint8_t*)0x7fff001fef3b = t419;
    *(uint8_t*)0x7fff001fef3a = t420;
    *(uint8_t*)0x7fff001fef39 = t421;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t422;
    *(uint8_t*)0x7fff001fef46 = t423;
    *(uint8_t*)0x7fff001fef45 = t424;
    *(uint8_t*)0x7fff001fef44 = t425;
    *(uint8_t*)0x7fff001fef43 = t426;
    *(uint8_t*)0x7fff001fef42 = t427;
    *(uint8_t*)0x7fff001fef41 = t428;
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
    *(uint8_t*)0x7fff001fef67 = t429;
    *(uint8_t*)0x7fff001fef66 = t430;
    *(uint8_t*)0x7fff001fef65 = t431;
    *(uint8_t*)0x7fff001fef64 = t432;
    *(uint8_t*)0x7fff001fef63 = t433;
    *(uint8_t*)0x7fff001fef62 = t434;
    *(uint8_t*)0x7fff001fef61 = t435;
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
    *(uint8_t*)0x7fff001fef97 = t436;
    *(uint8_t*)0x7fff001fef96 = t437;
    *(uint8_t*)0x7fff001fef95 = t438;
    *(uint8_t*)0x7fff001fef94 = t439;
    *(uint8_t*)0x7fff001fef93 = t440;
    *(uint8_t*)0x7fff001fef92 = t441;
    *(uint8_t*)0x7fff001fef91 = t442;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t443;
    *(uint8_t*)0x7fff001fef9e = t444;
    *(uint8_t*)0x7fff001fef9d = t445;
    *(uint8_t*)0x7fff001fef9c = t446;
    *(uint8_t*)0x7fff001fef9b = t447;
    *(uint8_t*)0x7fff001fef9a = t448;
    *(uint8_t*)0x7fff001fef99 = t449;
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
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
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

    // 0x1404896d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142537bbc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142537bcd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ef8d7c: push rbp
    *(uint8_t*)0x7fff001fee37 = t429;
    *(uint8_t*)0x7fff001fee36 = t430;
    *(uint8_t*)0x7fff001fee35 = t431;
    *(uint8_t*)0x7fff001fee34 = t432;
    *(uint8_t*)0x7fff001fee33 = t433;
    *(uint8_t*)0x7fff001fee32 = t434;
    *(uint8_t*)0x7fff001fee31 = t435;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ef8db0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xea044baf552a407b;

    // 0x141ef8db6: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x141ef8dc6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xea044baf552a407c;

    // 0x141ef8dc9: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x141ef8dd6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2863;

    // 0x141ef8e98: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3078;

    // 0x141ef8eb3: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3018;

    // 0x141ef8f1c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef8f37: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3246;

    // 0x141ef8f74: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0xbe1cd4c27bd0830a;

    // 0x141ef8f7b: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x141ef8f83: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3343;

    // 0x141ef8f8f: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t457;
    *(uint8_t*)0x7fff001fed56 = t458;
    *(uint8_t*)0x7fff001fed55 = t459;
    *(uint8_t*)0x7fff001fed54 = t460;
    *(uint8_t*)0x7fff001fed53 = t461;
    *(uint8_t*)0x7fff001fed52 = t462;
    *(uint8_t*)0x7fff001fed51 = t463;
    *(uint64_t*)0x7fff001fed50 = v3356;

    // 0x141ef8f9b: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v3369;

    // 0x141ef8fa7: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v3382;

    // 0x141ef8fb3: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t464;
    *(uint8_t*)0x7fff001fed3e = t465;
    *(uint8_t*)0x7fff001fed3d = t466;
    *(uint8_t*)0x7fff001fed3c = t467;
    *(uint8_t*)0x7fff001fed3b = t468;
    *(uint8_t*)0x7fff001fed3a = t469;
    *(uint8_t*)0x7fff001fed39 = t470;
    *(uint64_t*)0x7fff001fed38 = v3395;

    // 0x141ef8fbf: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3408;

    // 0x141ef8fcb: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t471;
    *(uint8_t*)0x7fff001fed36 = t472;
    *(uint8_t*)0x7fff001fed35 = t473;
    *(uint8_t*)0x7fff001fed34 = t474;
    *(uint8_t*)0x7fff001fed33 = t475;
    *(uint8_t*)0x7fff001fed32 = t476;
    *(uint8_t*)0x7fff001fed31 = t477;
    *(uint64_t*)0x7fff001fed30 = v3421;

    // 0x141ef8fd7: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v3434;

    // 0x141ef8fe3: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v3447;

    // 0x141ef8ff2: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t478;
    *(uint8_t*)0x7fff001fedc6 = t479;
    *(uint8_t*)0x7fff001fedc5 = t480;
    *(uint8_t*)0x7fff001fedc4 = t481;
    *(uint8_t*)0x7fff001fedc3 = t482;
    *(uint8_t*)0x7fff001fedc2 = t483;
    *(uint8_t*)0x7fff001fedc1 = t484;
    *(uint64_t*)0x7fff001fedc0 = v3460;

    // 0x141ef8ffe: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3473;

    // 0x141ef900a: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t485;
    *(uint8_t*)0x7fff001fed16 = t486;
    *(uint8_t*)0x7fff001fed15 = t487;
    *(uint8_t*)0x7fff001fed14 = t488;
    *(uint8_t*)0x7fff001fed13 = t489;
    *(uint8_t*)0x7fff001fed12 = t490;
    *(uint8_t*)0x7fff001fed11 = t491;
    *(uint64_t*)0x7fff001fed10 = v3486;

    // 0x141ef9019: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t492;
    *(uint8_t*)0x7fff001fed1e = t493;
    *(uint8_t*)0x7fff001fed1d = t494;
    *(uint8_t*)0x7fff001fed1c = t495;
    *(uint8_t*)0x7fff001fed1b = t496;
    *(uint8_t*)0x7fff001fed1a = t497;
    *(uint8_t*)0x7fff001fed19 = t498;
    *(uint64_t*)0x7fff001fed18 = v3499;

    // 0x141ef902a: mov qword ptr [rbx + rdx], r13
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint64_t*)0x68 = v2792;

    // 0x141ef9047: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3330;

    // 0x141ef9060: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3608;

    // 0x141ef9072: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3638;

    // 0x141ef90b6: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141ef9141: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3869;

    // 0x141ef9155: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3791;

    // 0x141ef918f: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3967;

    // 0x141ef91dc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef91e3: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v4071;

    // 0x141ef91f5: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4088;

    // 0x141ef9242: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4205;

    // 0x141ef92b2: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4329;

    // 0x141ef9312: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v4441;

    // 0x141ef93f0: cmp r9, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x141ef941f: and ebx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x141ef9421: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t501;
    *(uint8_t*)0x7fff001fee26 = t502;
    *(uint8_t*)0x7fff001fee25 = t503;
    *(uint8_t*)0x7fff001fee24 = t504;
    *(uint8_t*)0x7fff001fee23 = t505;
    *(uint8_t*)0x7fff001fee22 = t506;
    *(uint8_t*)0x7fff001fee21 = t507;
    *(uint64_t*)0x7fff001fee20 = v4756;

    // 0x141ef94fa: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5015;

    // 0x141ef9555: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xf9573850bb628483;

    // 0x141ef9569: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5139;

    // 0x141ef959c: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v5210;

    // 0x141ef95c0: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v5258;

    // 0x141ef95fb: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5043;

    // 0x141ef961d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5387;

    // 0x141ef9730: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v5694;

    // 0x141ef9745: mov dword ptr [r10 + r13], ecx
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x141ef9789: mov qword ptr [rcx + r9], r13
    *(uint64_t*)0x7fff001fed08 = v5782;

    // 0x141ef97e4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t508;
    *(uint8_t*)0x7fff001fee1e = t509;
    *(uint8_t*)0x7fff001fee1d = t510;
    *(uint8_t*)0x7fff001fee1c = t511;
    *(uint8_t*)0x7fff001fee1b = t512;
    *(uint8_t*)0x7fff001fee1a = t513;
    *(uint8_t*)0x7fff001fee19 = t514;
    *(uint64_t*)0x7fff001fee18 = v5918;

    // 0x141ef983e: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6002;

    // 0x141ef988a: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t515;
    *(uint8_t*)0x7fff001fee46 = t516;
    *(uint8_t*)0x7fff001fee45 = t517;
    *(uint8_t*)0x7fff001fee44 = t518;
    *(uint8_t*)0x7fff001fee43 = t519;
    *(uint8_t*)0x7fff001fee42 = t520;
    *(uint8_t*)0x7fff001fee41 = t521;
    *(uint64_t*)0x7fff001fee40 = v5926;

    // 0x141ef988d: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t522;
    *(uint8_t*)0x7fff001fee4e = t523;
    *(uint8_t*)0x7fff001fee4d = t524;
    *(uint8_t*)0x7fff001fee4c = t525;
    *(uint8_t*)0x7fff001fee4b = t526;
    *(uint8_t*)0x7fff001fee4a = t527;
    *(uint8_t*)0x7fff001fee49 = t528;
    *(uint64_t*)0x7fff001fee48 = v6130;

    // 0x141ef98d8: mov qword ptr [rsi + 0x18], r8
    *(uint64_t*)0x7fff001fee58 = v6219;

    // 0x141ef98dc: mov qword ptr [rsi + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v6211;

    // 0x141ef9959: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t529;
    *(uint8_t*)0x7fff001fee76 = t530;
    *(uint8_t*)0x7fff001fee75 = t531;
    *(uint8_t*)0x7fff001fee74 = t532;
    *(uint8_t*)0x7fff001fee73 = t533;
    *(uint8_t*)0x7fff001fee72 = t534;
    *(uint8_t*)0x7fff001fee71 = t535;
    *(uint64_t*)0x7fff001fee70 = v6356;

    // 0x141ef99aa: mov qword ptr [rsi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t536;
    *(uint8_t*)0x7fff001fee96 = t537;
    *(uint8_t*)0x7fff001fee95 = t538;
    *(uint8_t*)0x7fff001fee94 = t539;
    *(uint8_t*)0x7fff001fee93 = t540;
    *(uint8_t*)0x7fff001fee92 = t541;
    *(uint8_t*)0x7fff001fee91 = t542;
    *(uint64_t*)0x7fff001fee90 = v6477;

    // 0x141ef99bc: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5795;

    // 0x141ef99f9: mov qword ptr [rsi + 0x60], rdi
    *(uint64_t*)0x7fff001feea0 = v6564;

    // 0x141ef99fd: mov qword ptr [rsi + 0x58], rax
    *(uint64_t*)0x7fff001fee98 = v6556;

    // 0x141ef9a47: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6596;

    // 0x141ef9a4e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t543;
    *(uint8_t*)0x7fff001fee06 = t544;
    *(uint8_t*)0x7fff001fee05 = t545;
    *(uint8_t*)0x7fff001fee04 = t546;
    *(uint8_t*)0x7fff001fee03 = t547;
    *(uint8_t*)0x7fff001fee02 = t548;
    *(uint8_t*)0x7fff001fee01 = t549;
    *(uint64_t*)0x7fff001fee00 = v6642;

    // 0x141ef9ab7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6794;

    // 0x141ef9b4b: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v6947;

    // 0x141ef9b73: mov qword ptr [rax + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t550;
    *(uint8_t*)0x7fff001feece = t551;
    *(uint8_t*)0x7fff001feecd = t552;
    *(uint8_t*)0x7fff001feecc = t553;
    *(uint8_t*)0x7fff001feecb = t554;
    *(uint8_t*)0x7fff001feeca = t555;
    *(uint8_t*)0x7fff001feec9 = t556;
    *(uint64_t*)0x7fff001feec8 = v6985;

    // 0x141ef9b93: mov qword ptr [rax + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v7018;

    // 0x141ef9bdd: mov qword ptr [rcx + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t557;
    *(uint8_t*)0x7fff001fef46 = t558;
    *(uint8_t*)0x7fff001fef45 = t559;
    *(uint8_t*)0x7fff001fef44 = t560;
    *(uint8_t*)0x7fff001fef43 = t561;
    *(uint8_t*)0x7fff001fef42 = t562;
    *(uint8_t*)0x7fff001fef41 = t563;
    *(uint64_t*)0x7fff001fef40 = v7113;

    // 0x141ef9bfb: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t564;
    *(uint8_t*)0x7fff001fefb6 = t565;
    *(uint8_t*)0x7fff001fefb5 = t566;
    *(uint8_t*)0x7fff001fefb4 = t567;
    *(uint8_t*)0x7fff001fefb3 = t568;
    *(uint8_t*)0x7fff001fefb2 = t569;
    *(uint8_t*)0x7fff001fefb1 = t570;
    *(uint64_t*)0x7fff001fefb0 = v7160;

    // 0x141ef9c1e: mov qword ptr [rcx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7205;

    // 0x1420b0091: push rbp
    *(uint8_t*)0x7fff001fee37 = t571;
    *(uint8_t*)0x7fff001fee36 = t572;
    *(uint8_t*)0x7fff001fee35 = t573;
    *(uint8_t*)0x7fff001fee34 = t574;
    *(uint8_t*)0x7fff001fee33 = t575;
    *(uint8_t*)0x7fff001fee32 = t576;
    *(uint8_t*)0x7fff001fee31 = t577;
    *(uint64_t*)0x7fff001fee30 = v7306;

    // 0x1420b00a1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t578;
    *(uint8_t*)0x7fff001fedc6 = t579;
    *(uint8_t*)0x7fff001fedc5 = t580;
    *(uint8_t*)0x7fff001fedc4 = t581;
    *(uint8_t*)0x7fff001fedc3 = t582;
    *(uint8_t*)0x7fff001fedc2 = t583;
    *(uint8_t*)0x7fff001fedc1 = t584;
    *(uint64_t*)0x7fff001fedc0 = v7333;

    // 0x1420b00b0: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v7224;

    // 0x1420b00c4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t585;
    *(uint8_t*)0x7fff001fee26 = t586;
    *(uint8_t*)0x7fff001fee25 = t587;
    *(uint8_t*)0x7fff001fee24 = t588;
    *(uint8_t*)0x7fff001fee23 = t589;
    *(uint8_t*)0x7fff001fee22 = t590;
    *(uint8_t*)0x7fff001fee21 = t591;
    *(uint64_t*)0x7fff001fee20 = v7365;

    // 0x1420b00db: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc451043a1460a0cd;

    // 0x1420b00e1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7403;

    // 0x1420b00f5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc451043a1460a0ce;

    // 0x1420b00fc: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v7433;

    // 0x1420b010c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa48dea6d150f598;

    // 0x1420b0112: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7463;

    // 0x1420b0122: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa48dea6d150f597;

    // 0x1420b012c: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v7493;

    // 0x1420b01f1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7723;

    // 0x1420b01f5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t592;
    *(uint8_t*)0x7fff001fee1e = t593;
    *(uint8_t*)0x7fff001fee1d = t594;
    *(uint8_t*)0x7fff001fee1c = t595;
    *(uint8_t*)0x7fff001fee1b = t596;
    *(uint8_t*)0x7fff001fee1a = t597;
    *(uint8_t*)0x7fff001fee19 = t598;
    *(uint64_t*)0x7fff001fee18 = v7555;

    // 0x1420b0211: cmp r11, r9
    *(bytes<0>*)<sym> = t599;

    // 0x1420b0218: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7794;

    // 0x1420b0233: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v7825;

    // 0x1420b024d: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7854;

    // 0x1420b025d: and r10d, edi
    *(bytes<0>*)<sym> = t600;

    // 0x1420b0279: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t601;
    *(uint8_t*)0x7fff001fede6 = t602;
    *(uint8_t*)0x7fff001fede5 = t603;
    *(uint8_t*)0x7fff001fede4 = t604;
    *(uint8_t*)0x7fff001fede3 = t605;
    *(uint8_t*)0x7fff001fede2 = t606;
    *(uint8_t*)0x7fff001fede1 = t607;
    *(uint64_t*)0x7fff001fede0 = v7346;

    // 0x1420b02a4: and edx, 0xd8f88
    *(bytes<0>*)<sym> = t608;

    // 0x1420b02ac: cmp rdi, r8
    *(bytes<0>*)<sym> = t609;

    // 0x1420b02b2: or ebx, edx
    *(bytes<0>*)<sym> = t610;

    // 0x1420b02b4: cmp r8, r10
    *(bytes<0>*)<sym> = t611;

    // 0x1420b02b7: adc r13d, 0
    *(bytes<0>*)<sym> = t612;

    // 0x1420b02bb: sub r13d, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x1420b02be: add r13d, 0x6c7c4
    *(bytes<0>*)<sym> = t614;

    // 0x1420b0307: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v8075;

    // 0x1420b0315: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8138;

    // 0x1420b031f: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t615;
    *(uint8_t*)0x7fff001fed26 = t616;
    *(uint8_t*)0x7fff001fed25 = t617;
    *(uint8_t*)0x7fff001fed24 = t618;
    *(uint8_t*)0x7fff001fed23 = t619;
    *(uint8_t*)0x7fff001fed22 = t620;
    *(uint8_t*)0x7fff001fed21 = t621;
    *(uint64_t*)0x7fff001fed20 = v8151;

    // 0x1420b032a: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8164;

    // 0x1420b0335: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t622;
    *(uint8_t*)0x7fff001fedae = t623;
    *(uint8_t*)0x7fff001fedad = t624;
    *(uint8_t*)0x7fff001fedac = t625;
    *(uint8_t*)0x7fff001fedab = t626;
    *(uint8_t*)0x7fff001fedaa = t627;
    *(uint8_t*)0x7fff001feda9 = t628;
    *(uint64_t*)0x7fff001feda8 = v8177;

    // 0x1420b0340: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v8190;

    // 0x1420b034b: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v8203;

    // 0x1420b0360: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8218;

    // 0x1420b036e: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8231;

    // 0x1420b037c: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t629;
    *(uint8_t*)0x7fff001fec66 = t630;
    *(uint8_t*)0x7fff001fec65 = t631;
    *(uint8_t*)0x7fff001fec64 = t632;
    *(uint8_t*)0x7fff001fec63 = t633;
    *(uint8_t*)0x7fff001fec62 = t634;
    *(uint8_t*)0x7fff001fec61 = t635;
    *(uint64_t*)0x7fff001fec60 = v8244;

    // 0x1420b038a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8257;

    // 0x1420b0398: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t636;
    *(uint8_t*)0x7fff001fed3e = t637;
    *(uint8_t*)0x7fff001fed3d = t638;
    *(uint8_t*)0x7fff001fed3c = t639;
    *(uint8_t*)0x7fff001fed3b = t640;
    *(uint8_t*)0x7fff001fed3a = t641;
    *(uint8_t*)0x7fff001fed39 = t642;
    *(uint64_t*)0x7fff001fed38 = v8270;

    // 0x1420b03a6: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t643;
    *(uint8_t*)0x7fff001fec56 = t644;
    *(uint8_t*)0x7fff001fec55 = t645;
    *(uint8_t*)0x7fff001fec54 = t646;
    *(uint8_t*)0x7fff001fec53 = t647;
    *(uint8_t*)0x7fff001fec52 = t648;
    *(uint8_t*)0x7fff001fec51 = t649;
    *(uint64_t*)0x7fff001fec50 = v8283;

    // 0x1420b03b4: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t650;
    *(uint8_t*)0x7fff001fed2e = t651;
    *(uint8_t*)0x7fff001fed2d = t652;
    *(uint8_t*)0x7fff001fed2c = t653;
    *(uint8_t*)0x7fff001fed2b = t654;
    *(uint8_t*)0x7fff001fed2a = t655;
    *(uint8_t*)0x7fff001fed29 = t656;
    *(uint64_t*)0x7fff001fed28 = v8296;

    // 0x1420b03d2: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v8317;

    // 0x1420b03e7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8332;

    // 0x1420b0435: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t657;
    *(uint8_t*)0x7fff001fedce = t658;
    *(uint8_t*)0x7fff001fedcd = t659;
    *(uint8_t*)0x7fff001fedcc = t660;
    *(uint8_t*)0x7fff001fedcb = t661;
    *(uint8_t*)0x7fff001fedca = t662;
    *(uint8_t*)0x7fff001fedc9 = t663;
    *(uint64_t*)0x7fff001fedc8 = v8057;

    // 0x1420b043c: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t664;
    *(uint8_t*)0x7fff001fed76 = t665;
    *(uint8_t*)0x7fff001fed75 = t666;
    *(uint8_t*)0x7fff001fed74 = t667;
    *(uint8_t*)0x7fff001fed73 = t668;
    *(uint8_t*)0x7fff001fed72 = t669;
    *(uint8_t*)0x7fff001fed71 = t670;
    *(uint64_t*)0x7fff001fed70 = v7891;

    // 0x1420b0447: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t671;
    *(uint8_t*)0x7fff001fed06 = t672;
    *(uint8_t*)0x7fff001fed05 = t673;
    *(uint8_t*)0x7fff001fed04 = t674;
    *(uint8_t*)0x7fff001fed03 = t675;
    *(uint8_t*)0x7fff001fed02 = t676;
    *(uint8_t*)0x7fff001fed01 = t677;
    *(uint64_t*)0x7fff001fed00 = v8453;

    // 0x1420b045f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t678;
    *(uint8_t*)0x7fff001fecf6 = t679;
    *(uint8_t*)0x7fff001fecf5 = t680;
    *(uint8_t*)0x7fff001fecf4 = t681;
    *(uint8_t*)0x7fff001fecf3 = t682;
    *(uint8_t*)0x7fff001fecf2 = t683;
    *(uint8_t*)0x7fff001fecf1 = t684;
    *(uint64_t*)0x7fff001fecf0 = v8474;

    // 0x1420b0469: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t685;
    *(uint8_t*)0x7fff001fed7e = t686;
    *(uint8_t*)0x7fff001fed7d = t687;
    *(uint8_t*)0x7fff001fed7c = t688;
    *(uint8_t*)0x7fff001fed7b = t689;
    *(uint8_t*)0x7fff001fed7a = t690;
    *(uint8_t*)0x7fff001fed79 = t691;
    *(uint64_t*)0x7fff001fed78 = v8493;

    // 0x1420b047c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x99ec98cb44fbb17a;

    // 0x1420b0482: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8529;

    // 0x1420b04b2: mov word ptr [rdx + rdi], si
    *(uint8_t*)0x7fff001fec21 = t642;
    *(uint16_t*)0x7fff001fec20 = t692;

    // 0x1420b04e3: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t693;
    *(uint8_t*)0x7fff001fec76 = t694;
    *(uint8_t*)0x7fff001fec75 = t695;
    *(uint8_t*)0x7fff001fec74 = t696;
    *(uint8_t*)0x7fff001fec73 = t697;
    *(uint8_t*)0x7fff001fec72 = t698;
    *(uint8_t*)0x7fff001fec71 = t699;
    *(uint64_t*)0x7fff001fec70 = v8309;

    // 0x1420b04ee: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t700;
    *(uint8_t*)0x7fff001fec7e = t701;
    *(uint8_t*)0x7fff001fec7d = t702;
    *(uint8_t*)0x7fff001fec7c = t703;
    *(uint8_t*)0x7fff001fec7b = t704;
    *(uint8_t*)0x7fff001fec7a = t705;
    *(uint8_t*)0x7fff001fec79 = t706;
    *(uint64_t*)0x7fff001fec78 = v8644;

    // 0x1420b0503: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = t707;
    *(uint8_t*)0x7fff001fec4e = t708;
    *(uint8_t*)0x7fff001fec4d = t709;
    *(uint8_t*)0x7fff001fec4c = t710;
    *(uint8_t*)0x7fff001fec4b = t711;
    *(uint8_t*)0x7fff001fec4a = t712;
    *(uint8_t*)0x7fff001fec49 = t713;
    *(uint64_t*)0x7fff001fec48 = v8661;

    // 0x1420b0510: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = t714;
    *(uint8_t*)0x7fff001fec46 = t715;
    *(uint8_t*)0x7fff001fec45 = t716;
    *(uint8_t*)0x7fff001fec44 = t717;
    *(uint8_t*)0x7fff001fec43 = t718;
    *(uint8_t*)0x7fff001fec42 = t719;
    *(uint8_t*)0x7fff001fec41 = t720;
    *(uint64_t*)0x7fff001fec40 = v8678;

    // 0x1420b051a: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = t721;
    *(uint8_t*)0x7fff001fec6e = t722;
    *(uint8_t*)0x7fff001fec6d = t723;
    *(uint8_t*)0x7fff001fec6c = t724;
    *(uint8_t*)0x7fff001fec6b = t725;
    *(uint8_t*)0x7fff001fec6a = t726;
    *(uint8_t*)0x7fff001fec69 = t727;
    *(uint64_t*)0x7fff001fec68 = v8697;

    // 0x1420b052e: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0xd6;
    *(uint8_t*)0x7fff001fecae = 0x64;
    *(uint8_t*)0x7fff001fecad = 0xf0;
    *(uint8_t*)0x7fff001fecac = 0x8e;
    *(uint8_t*)0x7fff001fecab = 0x21;
    *(uint8_t*)0x7fff001fecaa = 0xc5;
    *(uint8_t*)0x7fff001feca9 = 0xcd;
    *(uint64_t*)0x7fff001feca8 = v8718;

    // 0x1420b0544: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0xc7;
    *(uint8_t*)0x7fff001feca6 = 0xa7;
    *(uint8_t*)0x7fff001feca5 = 0x50;
    *(uint8_t*)0x7fff001feca4 = 0xfe;
    *(uint8_t*)0x7fff001feca3 = 0xf2;
    *(uint8_t*)0x7fff001feca2 = 0x1;
    *(uint8_t*)0x7fff001feca1 = 0x7e;
    *(uint64_t*)0x7fff001feca0 = v8745;

    // 0x1420b054f: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8764;

    // 0x1420b0663: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xe9;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0x63;
    *(uint8_t*)0x7fff001fedb4 = 0xbb;
    *(uint8_t*)0x7fff001fedb3 = 0x91;
    *(uint8_t*)0x7fff001fedb2 = 0xb2;
    *(uint8_t*)0x7fff001fedb1 = 0x7a;
    *(uint64_t*)0x7fff001fedb0 = v9089;

    // 0x1420b0691: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9149;

    // 0x1420b06bf: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9209;

    // 0x1420b06e7: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v8216;

    // 0x1420b06f1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x2c;
    *(uint8_t*)0x7fff001fed0e = 0xbf;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xd6;
    *(uint8_t*)0x7fff001fed0b = 0x5c;
    *(uint8_t*)0x7fff001fed0a = 0x73;
    *(uint8_t*)0x7fff001fed09 = 0x7b;
    *(uint64_t*)0x7fff001fed08 = v9278;

    // 0x1420b0786: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0xfc;
    *(uint8_t*)0x7fff001fecce = 0xd0;
    *(uint8_t*)0x7fff001feccd = 0x4e;
    *(uint8_t*)0x7fff001feccc = 0xc6;
    *(uint8_t*)0x7fff001feccb = 0x14;
    *(uint8_t*)0x7fff001fecca = 0x65;
    *(uint8_t*)0x7fff001fecc9 = 0x3c;
    *(uint64_t*)0x7fff001fecc8 = v9439;

    // 0x1420b0820: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x14;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v9604;

    // 0x1420b085e: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t728;
    *(uint8_t*)0x7fff001fec96 = t729;
    *(uint8_t*)0x7fff001fec95 = t730;
    *(uint8_t*)0x7fff001fec94 = t731;
    *(uint8_t*)0x7fff001fec93 = t732;
    *(uint8_t*)0x7fff001fec92 = t733;
    *(uint8_t*)0x7fff001fec91 = t734;
    *(uint64_t*)0x7fff001fec90 = v9676;

    // 0x1420b08e2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9820;

    // 0x1420b090a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6d64ab46487d0c42;

    // 0x1420b0914: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9876;

    // 0x1420b0964: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2e3ed74b1fdb56c7;

    // 0x1420b096b: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1420b09c2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x63b973fd382b2643;

    // 0x1420b09ca: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1420b0a18: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10195;

    // 0x1420b0a8b: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x4f;
    *(uint8_t*)0x7fff001fed8e = 0xd4;
    *(uint8_t*)0x7fff001fed8d = 0xdb;
    *(uint8_t*)0x7fff001fed8c = 0x61;
    *(uint8_t*)0x7fff001fed8b = 0x8b;
    *(uint8_t*)0x7fff001fed8a = 0x9;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9816;

    // 0x1420b0aac: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10365;

    // 0x1420b0ac5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xca54a5db85e4ac27;

    // 0x1420b0acb: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10413;

    // 0x1420b0ad9: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v10426;

    // 0x1420b0b18: cmp r14, rax
    *(bytes<0>*)<sym> = 0x555cf287a02f693;

    // 0x1420b0b1e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10516;

    // 0x1420b0b28: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1420b0b6d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbfb17318e236c13e;

    // 0x1420b0b73: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10631;

    // 0x1420b0b80: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1420b0bb2: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xf3;
    *(uint8_t*)0x7fff001fecde = 0xfc;
    *(uint8_t*)0x7fff001fecdd = 0x2b;
    *(uint8_t*)0x7fff001fecdc = 0xd1;
    *(uint8_t*)0x7fff001fecdb = 0x9f;
    *(uint8_t*)0x7fff001fecda = 0x91;
    *(uint8_t*)0x7fff001fecd9 = 0x46;
    *(uint64_t*)0x7fff001fecd8 = v10704;

    // 0x1420b0c2f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10856;

    // 0x1420b0c5a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10909;

    // 0x1420b0c6f: cmp r14, rcx
    *(bytes<0>*)<sym> = t735;

    // 0x1420b0cc5: cmp r12, rcx
    *(bytes<0>*)<sym> = t736;

    // 0x1420b0d18: cmp r12, rcx
    *(bytes<0>*)<sym> = t737;

    // 0x1420b0d95: mov ecx, r11d
    *(bytes<0>*)<sym> = t738;

    // 0x1420b0d9e: movzx r14d, cl
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x1420b0da9: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11309;

    // 0x1420b0db0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t741;
    *(uint8_t*)0x7fff001fedde = t742;
    *(uint8_t*)0x7fff001feddd = t743;
    *(uint8_t*)0x7fff001feddc = t744;
    *(uint8_t*)0x7fff001feddb = t745;
    *(uint8_t*)0x7fff001fedda = t746;
    *(uint8_t*)0x7fff001fedd9 = t747;
    *(uint64_t*)0x7fff001fedd8 = v11331;

    // 0x1420b0ebf: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t748;
    *(uint8_t*)0x7fff001fed7e = t749;
    *(uint8_t*)0x7fff001fed7d = t750;
    *(uint8_t*)0x7fff001fed7c = t751;
    *(uint8_t*)0x7fff001fed7b = t752;
    *(uint8_t*)0x7fff001fed7a = t753;
    *(uint8_t*)0x7fff001fed79 = t754;
    *(uint64_t*)0x7fff001fed78 = v11662;

    // 0x1420b0f15: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11766;

    // 0x1420b0f21: movzx ebx, r11b
    *(bytes<0>*)<sym> = t755;
    *(bytes<0>*)<sym> = t756;

    // 0x1420b0f25: or ebx, ecx
    *(bytes<0>*)<sym> = t757;

    // 0x1420b0f4d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t758;
    *(uint8_t*)0x7fff001fedfe = t759;
    *(uint8_t*)0x7fff001fedfd = t760;
    *(uint8_t*)0x7fff001fedfc = t761;
    *(uint8_t*)0x7fff001fedfb = t762;
    *(uint8_t*)0x7fff001fedfa = t763;
    *(uint8_t*)0x7fff001fedf9 = t764;
    *(uint64_t*)0x7fff001fedf8 = v11842;

    // 0x1420b0f8c: movdqu xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint8_t*)0x7fff001fec27 = 0xc7;
    *(uint8_t*)0x7fff001fec26 = 0xa7;
    *(uint8_t*)0x7fff001fec25 = 0x50;
    *(uint8_t*)0x7fff001fec24 = 0xfe;
    *(uint8_t*)0x7fff001fec23 = 0xf2;
    *(uint8_t*)0x7fff001fec22 = 0x1;
    *(uint8_t*)0x7fff001fec21 = 0x7e;
    *(uint128_t*)0x7fff001fec20 = 0xc7a750fef2017ebc;

    // 0x1420b0faa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11938;

    // 0x1420b0fb4: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11962;

    // 0x1420b105d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12137;

    // 0x1420b109b: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t765;
    *(uint8_t*)0x7fff001fedf6 = t766;
    *(uint8_t*)0x7fff001fedf5 = t767;
    *(uint8_t*)0x7fff001fedf4 = t768;
    *(uint8_t*)0x7fff001fedf3 = t769;
    *(uint8_t*)0x7fff001fedf2 = t770;
    *(uint8_t*)0x7fff001fedf1 = t771;
    *(uint64_t*)0x7fff001fedf0 = v12231;

    // 0x1420b10f1: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12312;

    // 0x1420b10ff: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12337;

    // 0x1420b1109: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t772;
    *(uint8_t*)0x7fff001fedae = t773;
    *(uint8_t*)0x7fff001fedad = t774;
    *(uint8_t*)0x7fff001fedac = t775;
    *(uint8_t*)0x7fff001fedab = t776;
    *(uint8_t*)0x7fff001fedaa = t777;
    *(uint8_t*)0x7fff001feda9 = t778;
    *(uint64_t*)0x7fff001feda8 = v12359;

    // 0x1420b1165: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12433;

    // 0x1420b1172: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12457;

    // 0x1420b118e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t779;
    *(uint8_t*)0x7fff001fedce = t780;
    *(uint8_t*)0x7fff001fedcd = t781;
    *(uint8_t*)0x7fff001fedcc = t782;
    *(uint8_t*)0x7fff001fedcb = t783;
    *(uint8_t*)0x7fff001fedca = t784;
    *(uint8_t*)0x7fff001fedc9 = t785;
    *(uint64_t*)0x7fff001fedc8 = v12499;

    // 0x1420b11d9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12568;

    // 0x1420b11ff: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12626;

    // 0x1420b120a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12645;

    // 0x1420b121b: or eax, ecx
    *(bytes<0>*)<sym> = t786;

    // 0x1420b121d: lea r12d, [rdx + rcx]
    *(bytes<0>*)<sym> = t786;

    // 0x1420b122f: mov ebx, ecx
    *(bytes<0>*)<sym> = t786;

    // 0x1420b1234: and ebx, edx
    *(bytes<0>*)<sym> = t787;

    // 0x1420b1236: and edi, edx
    *(bytes<0>*)<sym> = t788;

    // 0x1420b124c: mov r11d, eax
    *(bytes<0>*)<sym> = t789;

    // 0x1420b124f: and r11d, edx
    *(bytes<0>*)<sym> = t790;

    // 0x1420b1252: lea r9d, [rcx + rax]
    *(bytes<0>*)<sym> = t789;

    // 0x1420b1256: or eax, ecx
    *(bytes<0>*)<sym> = t789;

    // 0x1420b125a: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b1262: cmp r12d, edi
    *(bytes<0>*)<sym> = t791;

    // 0x1420b126e: and r8d, edx
    *(bytes<0>*)<sym> = t792;

    // 0x1420b1274: sub r9d, ebx
    *(bytes<0>*)<sym> = t793;

    // 0x1420b1277: and edx, r9d
    *(bytes<0>*)<sym> = t794;

    // 0x1420b128c: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12865;

    // 0x1420b12a1: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b12c0: mov qword ptr [r15 + r13], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12923;

    // 0x1420b12c6: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b12d5: cmp edx, r8d
    *(bytes<0>*)<sym> = t795;

    // 0x1420b12e3: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t796;
    *(uint8_t*)0x7fff001fee46 = t797;
    *(uint8_t*)0x7fff001fee45 = t798;
    *(uint8_t*)0x7fff001fee44 = t799;
    *(uint8_t*)0x7fff001fee43 = t800;
    *(uint8_t*)0x7fff001fee42 = t801;
    *(uint8_t*)0x7fff001fee41 = t802;
    *(uint64_t*)0x7fff001fee40 = v12977;

    // 0x1420b12ed: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t803;
    *(uint8_t*)0x7fff001fee4e = t804;
    *(uint8_t*)0x7fff001fee4d = t805;
    *(uint8_t*)0x7fff001fee4c = t806;
    *(uint8_t*)0x7fff001fee4b = t807;
    *(uint8_t*)0x7fff001fee4a = t808;
    *(uint8_t*)0x7fff001fee49 = t809;
    *(uint64_t*)0x7fff001fee48 = v12990;

    // 0x1420b12f5: mov qword ptr [r15 + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v13003;

    // 0x1420b12fd: mov qword ptr [r15 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v13016;

    // 0x1420b1305: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t810;
    *(uint8_t*)0x7fff001fee76 = t811;
    *(uint8_t*)0x7fff001fee75 = t812;
    *(uint8_t*)0x7fff001fee74 = t813;
    *(uint8_t*)0x7fff001fee73 = t814;
    *(uint8_t*)0x7fff001fee72 = t815;
    *(uint8_t*)0x7fff001fee71 = t816;
    *(uint64_t*)0x7fff001fee70 = v13029;

    // 0x1420b1310: mov qword ptr [r15 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t817;
    *(uint8_t*)0x7fff001fee96 = t818;
    *(uint8_t*)0x7fff001fee95 = t819;
    *(uint8_t*)0x7fff001fee94 = t820;
    *(uint8_t*)0x7fff001fee93 = t821;
    *(uint8_t*)0x7fff001fee92 = t822;
    *(uint8_t*)0x7fff001fee91 = t823;
    *(uint64_t*)0x7fff001fee90 = v13042;

    // 0x1420b131b: mov qword ptr [r15 + 0x58], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v13055;

    // 0x1420b1326: mov qword ptr [r15 + 0x60], rcx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v13068;

    // 0x1420b132e: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t824;
    *(uint8_t*)0x7fff001feece = t825;
    *(uint8_t*)0x7fff001feecd = t826;
    *(uint8_t*)0x7fff001feecc = t827;
    *(uint8_t*)0x7fff001feecb = t828;
    *(uint8_t*)0x7fff001feeca = t829;
    *(uint8_t*)0x7fff001feec9 = t830;
    *(uint64_t*)0x7fff001feec8 = v13081;

    // 0x1420b1339: mov qword ptr [r15 + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v13094;

    // 0x1420b1344: mov qword ptr [r15 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v13107;

    // 0x1420b134e: add eax, ebx
    *(bytes<0>*)<sym> = t831;

    // 0x1420b1350: neg eax
    *(bytes<0>*)<sym> = t832;

    // 0x1420b1352: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t833;

    // 0x1420b1361: mov eax, ebx
    *(bytes<0>*)<sym> = t834;

    // 0x1420b1382: movzx eax, dl
    *(bytes<0>*)<sym> = t835;
    *(bytes<0>*)<sym> = t836;

    // 0x1420b13c1: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t837;
    *(uint8_t*)0x7fff001fef2e = t838;
    *(uint8_t*)0x7fff001fef2d = t839;
    *(uint8_t*)0x7fff001fef2c = t840;
    *(uint8_t*)0x7fff001fef2b = t841;
    *(uint8_t*)0x7fff001fef2a = t842;
    *(uint8_t*)0x7fff001fef29 = t843;
    *(uint64_t*)0x7fff001fef28 = v13288;

    // 0x1420b140b: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13352;

    // 0x1420b1423: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t844;
    *(uint8_t*)0x7fff001fef46 = t845;
    *(uint8_t*)0x7fff001fef45 = t846;
    *(uint8_t*)0x7fff001fef44 = t847;
    *(uint8_t*)0x7fff001fef43 = t848;
    *(uint8_t*)0x7fff001fef42 = t849;
    *(uint8_t*)0x7fff001fef41 = t850;
    *(uint64_t*)0x7fff001fef40 = v13385;

    // 0x1420b1442: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v13420;

    // 0x1420b1495: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t851;
    *(uint8_t*)0x7fff001fef9e = t852;
    *(uint8_t*)0x7fff001fef9d = t853;
    *(uint8_t*)0x7fff001fef9c = t854;
    *(uint8_t*)0x7fff001fef9b = t855;
    *(uint8_t*)0x7fff001fef9a = t856;
    *(uint8_t*)0x7fff001fef99 = t857;
    *(uint64_t*)0x7fff001fef98 = v13496;

    // 0x1420b158b: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t858;
    *(uint8_t*)0x7fff001fefb6 = t859;
    *(uint8_t*)0x7fff001fefb5 = t860;
    *(uint8_t*)0x7fff001fefb4 = t861;
    *(uint8_t*)0x7fff001fefb3 = t862;
    *(uint8_t*)0x7fff001fefb2 = t863;
    *(uint8_t*)0x7fff001fefb1 = t864;
    *(uint64_t*)0x7fff001fefb0 = v13753;

    // 0x1420b15d5: mov qword ptr [r15 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t865;
    *(uint8_t*)0x7fff001fefde = t866;
    *(uint8_t*)0x7fff001fefdd = t867;
    *(uint8_t*)0x7fff001fefdc = t868;
    *(uint8_t*)0x7fff001fefdb = t869;
    *(uint8_t*)0x7fff001fefda = t870;
    *(uint8_t*)0x7fff001fefd9 = t871;
    *(uint64_t*)0x7fff001fefd8 = v13820;

    // 0x140428e80: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x140428e85;

    // 0x140428e8d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x140428e91;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t872;
    *(uint8_t*)0x7fff001feff6 = t873;
    *(uint8_t*)0x7fff001feff5 = t874;
    *(uint8_t*)0x7fff001feff4 = t875;
    *(uint8_t*)0x7fff001feff3 = t876;
    *(uint8_t*)0x7fff001feff2 = t877;
    *(uint8_t*)0x7fff001feff1 = t878;
    *(uint64_t*)0x7fff001feff0 = v14047;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t879;
    *(uint8_t*)0x7fff001fefee = t880;
    *(uint8_t*)0x7fff001fefed = t881;
    *(uint8_t*)0x7fff001fefec = t882;
    *(uint8_t*)0x7fff001fefeb = t883;
    *(uint8_t*)0x7fff001fefea = t884;
    *(uint8_t*)0x7fff001fefe9 = t885;
    *(uint64_t*)0x7fff001fefe8 = v14055;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t886;
    *(uint8_t*)0x7fff001fefe6 = t887;
    *(uint8_t*)0x7fff001fefe5 = t888;
    *(uint8_t*)0x7fff001fefe4 = t889;
    *(uint8_t*)0x7fff001fefe3 = t890;
    *(uint8_t*)0x7fff001fefe2 = t891;
    *(uint8_t*)0x7fff001fefe1 = t892;
    *(uint64_t*)0x7fff001fefe0 = v14087;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v14085;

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
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;
```
