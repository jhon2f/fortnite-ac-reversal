# Devirtualized pseudocode — chain bdll_18040bce1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040bce1` |
| seed | `0x7c72792b27d099ed` |
| insns_emulated | `4000` |
| expected_insns | `1568` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa05c75dd9232c927` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2729 |
| raw mem_writes | 4327 |
| stmts after lifting | 5186 |
| constant-only writes before fold | 3092 |
| constant-only writes after fold  | 3092 |
| byte-stores coalesced | 240 |
| stmts killed by DCE | 2317 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.61 |

## Final register state (meta.final_regs)

```
   rax = 0xa05c75dd9232c189
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef08
   rip = 0xa05c75dd9232c929
```

## CSE common sub-expressions

```
    t1 = (v2942 * v2247)
    t2 = (v2967 * v2057)
    t3 = (v7647 ^ v7643)
    t4 = (v7649 * v7643)
    t5 = (v7660 >> 0x3c)
    t6 = (v7669 >> 0x20)
    t7 = (v7671 >> (zext<64>(extract<7:0>(v7662)) & 0x3f))
    t8 = (v7678 ^ v7656)
    t9 = (v7695 * v7643)
   t10 = (v7708 ^ v7706)
   t11 = (v7710 * v7706)
   t12 = (v7721 >> 0x3c)
   t13 = (v7730 >> 0x20)
   t14 = (v7732 >> (zext<64>(extract<7:0>(v7723)) & 0x3f))
   t15 = (v7739 ^ v7717)
   t16 = (v7746 * v7706)
   t17 = (v7753 ^ v7702)
   t18 = concat(0x0, ((v7803 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v7807)
   t20 = (v7819 ^ v7817)
   t21 = (v7823 * v7817)
   t22 = (v7834 >> 0x3c)
   t23 = (v7843 >> 0x20)
   t24 = (v7845 >> (zext<64>(extract<7:0>(v7836)) & 0x3f))
   t25 = (v7852 ^ v7830)
   t26 = (v7859 * v7817)
   t27 = (v7866 ^ v7702)
   t28 = concat(0x0, ((v7892 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v7896)
   t30 = (v7908 ^ v7906)
   t31 = (v7910 * v7906)
   t32 = (v7921 >> 0x3c)
   t33 = (v7930 >> 0x20)
   t34 = (v7932 >> (zext<64>(extract<7:0>(v7923)) & 0x3f))
   t35 = (v7939 ^ v7917)
   t36 = (v7946 * v7906)
   t37 = concat(extract<63:8>(v7957), (((v7803 == 1) ? 0x1 : 0x0) & ((v7892 == 1) ? 0x1 : 0x0)))
   t38 = concat(extract<63:8>(v7957), 0x0)
   t39 = (v7953 ^ v7702)
   t40 = concat(0x0, ((v7995 == 1) ? 0x1 : 0x0))
   t41 = (v8014 ^ v8012)
   t42 = (v8016 * v8012)
   t43 = (v8027 >> 0x3c)
   t44 = (v8036 >> 0x20)
   t45 = (v8038 >> (zext<64>(extract<7:0>(v8029)) & 0x3f))
   t46 = (v8045 ^ v8023)
   t47 = (v8054 * v8012)
   t48 = (v8061 ^ v7702)
   t49 = (v8065 - v7215)
   t50 = (v8091 - v7528)
   t51 = (v8117 + v8109)
   t52 = -(v8488)
   t53 = (v8476 - v9017)
   t54 = -(v9146)
   t55 = (v9346 - v9324)
   t56 = (v9348 - v9342)
   t57 = (v9576 - v9368)
   t58 = (v9596 + v9598)
   t59 = (v9366 - v9598)
   t60 = (v9626 - v9368)
   t61 = (v9634 - v9368)
   t62 = -(v9840)
   t63 = (v9828 - v9840)
   t64 = (v10169 + v2944)
   t65 = (v10173 - v10135)
   t66 = (v10185 - v10181)
   t67 = (v10203 + v10201)
   t68 = (v10278 * v10280)
   t69 = (v10309 * v10311)
   t70 = zext<?>(v10393)
   t71 = zext<?>(v10396)
   t72 = zext<?>(v10406)
   t73 = (v10833 - v10805)
   t74 = (v10851 + v10843)
   t75 = (v11243 ^ v11241)
   t76 = (v11245 * v11241)
   t77 = (v11256 >> 0x3c)
   t78 = (v11265 >> 0x20)
   t79 = (v11267 >> (zext<64>(extract<7:0>(v11258)) & 0x3f))
   t80 = (v11283 ^ v11281)
   t81 = (v11285 * v11281)
   t82 = (v11296 >> 0x3c)
   t83 = (v11305 >> 0x20)
   t84 = (v11307 >> (zext<64>(extract<7:0>(v11298)) & 0x3f))
   t85 = (v11274 ^ v11252)
   t86 = (v11321 * v11241)
   t87 = (v11314 ^ v11292)
   t88 = (v11332 * v11281)
   t89 = (v11339 ^ v11328)
   t90 = (v11350 ^ v11343)
   t91 = (v11372 ^ v11359)
   t92 = (v11374 * v11359)
   t93 = (v11385 >> 0x3c)
   t94 = (v11394 >> 0x20)
   t95 = (v11396 >> (zext<64>(extract<7:0>(v11387)) & 0x3f))
   t96 = (v11403 ^ v11381)
   t97 = (v11410 * v11359)
   t98 = (v11417 ^ v11328)
   t99 = (v11439 ^ v11432)
  t100 = (v11441 | v11352)
  t101 = concat(0x0, ((v11460 == 1) ? 0x1 : 0x0))
  t102 = (v11466 ^ v11464)
  t103 = (v11468 * v11464)
  t104 = (v11479 >> 0x3c)
  t105 = (v11488 >> 0x20)
  t106 = (v11490 >> (zext<64>(extract<7:0>(v11481)) & 0x3f))
  t107 = (v11497 ^ v11475)
  t108 = (v11504 * v11464)
  t109 = (v11511 ^ v11328)
  t110 = concat(0x0, ((v11530 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v11538)
  t112 = (v11559 ^ v11557)
  t113 = (v11563 * v11557)
  t114 = (v11574 >> 0x3c)
  t115 = (v11583 >> 0x20)
  t116 = (v11585 >> (zext<64>(extract<7:0>(v11576)) & 0x3f))
  t117 = (v11601 ^ v11599)
  t118 = (v11603 * v11599)
  t119 = (v11614 >> 0x3c)
  t120 = (v11623 >> 0x20)
  t121 = (v11625 >> (zext<64>(extract<7:0>(v11616)) & 0x3f))
  t122 = (v11592 ^ v11570)
  t123 = (v11639 * v11557)
  t124 = (v11632 ^ v11610)
  t125 = (v11650 * v11599)
  t126 = (v11657 ^ v11646)
  t127 = (v11668 ^ v11661)
  t128 = (v11692 ^ v11690)
  t129 = (v11694 * v11690)
  t130 = (v11705 >> 0x3c)
  t131 = (v11714 >> 0x20)
  t132 = (v11716 >> (zext<64>(extract<7:0>(v11707)) & 0x3f))
  t133 = (v11723 ^ v11701)
  t134 = (v11730 * v11690)
  t135 = (v11737 ^ v11646)
  t136 = (v11759 ^ v11752)
  t137 = (v11783 ^ v11781)
  t138 = (v11796 * v11781)
  t139 = (v11807 >> 0x3c)
  t140 = (v11816 >> 0x20)
  t141 = (v11818 >> (zext<64>(extract<7:0>(v11809)) & 0x3f))
  t142 = (v11825 ^ v11803)
  t143 = (v11832 * v11781)
  t144 = (v11839 ^ v11646)
  t145 = (v11894 ^ v11843)
  t146 = (v11896 | v11768)
  t147 = (v12193 | v11677)
  t148 = concat(0x0, ((v12205 == 0) ? 0x1 : 0x0))
  t149 = concat(0x0, (((v12205 == 0) ? 0x1 : 0x0) | 0x1))
  t150 = zext<?>(v12217)
  t151 = (v12238 * v12231)
  t152 = (v12244 + v12240)
  t153 = (v12246 * 0x600000000400)
  t154 = (v12280 * v11539)
  t155 = (v12282 + v2234)
  t156 = (v14397 ^ v14395)
  t157 = (v14399 * v14395)
  t158 = (v14410 >> 0x3c)
  t159 = (v14419 >> 0x20)
  t160 = (v14421 >> (zext<64>(extract<7:0>(v14412)) & 0x3f))
  t161 = (v14428 ^ v14406)
  t162 = (v14443 * v14395)
  t163 = (v14450 ^ v11328)
  t164 = (v14478 ^ v14474)
  t165 = (v14480 * v14474)
  t166 = (v14491 >> 0x3c)
  t167 = (v14500 >> 0x20)
  t168 = (v14502 >> (zext<64>(extract<7:0>(v14493)) & 0x3f))
  t169 = (v14518 ^ v14516)
  t170 = (v14522 * v14516)
  t171 = (v14533 >> 0x3c)
  t172 = (v14542 >> 0x20)
  t173 = (v14544 >> (zext<64>(extract<7:0>(v14535)) & 0x3f))
  t174 = (v14509 ^ v14487)
  t175 = (v14558 * v14474)
  t176 = (v14551 ^ v14529)
  t177 = (v14569 * v14516)
  t178 = (v14576 ^ v14565)
  t179 = (v14587 ^ v14580)
  t180 = (v14600 ^ v14596)
  t181 = (v14602 * v14596)
  t182 = (v14613 >> 0x3c)
  t183 = (v14622 >> 0x20)
  t184 = (v14624 >> (zext<64>(extract<7:0>(v14615)) & 0x3f))
  t185 = (v14631 ^ v14609)
  t186 = (v14638 * v14596)
  t187 = (v14645 ^ v14565)
  t188 = (v14656 ^ v14649)
  t189 = (v14667 ^ v14665)
  t190 = (v14669 * v14665)
  t191 = (v14680 >> 0x3c)
  t192 = (v14689 >> 0x20)
  t193 = (v14691 >> (zext<64>(extract<7:0>(v14682)) & 0x3f))
  t194 = (v14658 | v14589)
  t195 = (v14698 ^ v14676)
  t196 = (v14712 * v14665)
  t197 = (v14719 ^ v14565)
  t198 = (v14730 ^ v14723)
  t199 = (v14739 + v14461)
  t200 = (v14741 * v14749)
  t201 = (v14755 - v14751)
  t202 = (v14732 | v14705)
  t203 = concat(extract<63:8>(v14789), ((v14794 == 0) ? 0x1 : 0x0))
  t204 = (v14940 - v14938)
  t205 = (v14950 + v14942)
  t206 = (v14964 - v14938)
  t207 = (v14982 | v11670)
  t208 = (v14984 | v11896)
  t209 = concat(0x0, ((v15038 == 1) ? 0x1 : 0x0))
  t210 = (v15061 ^ v15059)
  t211 = (v15063 * v15059)
  t212 = (v15074 >> 0x3c)
  t213 = (v15083 >> 0x20)
  t214 = (v15085 >> (zext<64>(extract<7:0>(v15076)) & 0x3f))
  t215 = (v15092 ^ v15070)
  t216 = (v15123 * v15059)
  t217 = (v15130 ^ v11646)
  t218 = (v15152 - v14938)
  t219 = (v15218 + v15170)
  t220 = (v15257 - v14938)
  t221 = (v15295 + v15287)
  t222 = (v14751 + v12305)
  t223 = (v15345 + v15337)
  t224 = concat(extract<63:8>(v15387), (v12216 & 0x91))
  t225 = zext<?>(v15407)
  t226 = (v15398 * v15410)
  t227 = (v15450 * v14749)
  t228 = -(v15671)
  t229 = concat(extract<63:8>(v15432), 0x0)
  t230 = (v15930 * v12331)
  t231 = (v15932 - v15671)
  t232 = (v15982 - v15671)
  t233 = (v16021 + v16013)
  t234 = (v15442 - v16039)
  t235 = (v16154 - v16147)
  t236 = (v16156 + v16164)
  t237 = (v16174 * v16178)
  t238 = (v16147 + v16180)
  t239 = -(v16184)
  t240 = (v16192 + v16164)
  t241 = (v16176 - v16212)
  t242 = (v16237 - v16184)
  t243 = (v16239 + v16230)
  t244 = (v16281 + v16279)
  t245 = (v16335 + v16327)
  t246 = (v16401 * v16178)
  t247 = concat(extract<63:8>(v16178), 0x0)
  t248 = (v16481 - v16488)
  t249 = -(v16488)
  t250 = (v16556 * v16387)
  t251 = (v16558 - v16488)
  t252 = (v16614 - v16488)
  t253 = (v16653 + v16645)
  t254 = (v16393 - v16671)
  t255 = (v16764 - v16766)
  t256 = (v16768 * v15410)
  t257 = (v16776 + v16766)
  t258 = (v16834 - v16808)
  t259 = (v16849 + v16857)
  t260 = (v16859 * v16861)
  t261 = (v16857 - v16863)
  t262 = (v16899 - v16836)
  t263 = (v16891 + v16849)
  t264 = (v16971 * v16861)
  t265 = (v16977 + v16973)
  t266 = (v16863 + v16808)
  t267 = (v17139 + v17131)
  t268 = (v17226 - v17224)
  t269 = (v17236 + v17228)
  t270 = (v17250 ^ v17246)
  t271 = (v17252 * v17246)
  t272 = (v17263 >> 0x3c)
  t273 = (v17272 >> 0x20)
  t274 = (v17274 >> (zext<64>(extract<7:0>(v17265)) & 0x3f))
  t275 = (v17281 ^ v17259)
  t276 = (v17288 * v17246)
  t277 = (v17301 ^ v17299)
  t278 = (v17303 * v17299)
  t279 = (v17314 >> 0x3c)
  t280 = (v17310 >> 0x20)
  t281 = (v17325 >> (zext<64>(extract<7:0>(v17318)) & 0x3f))
  t282 = (v17332 ^ v17316)
  t283 = (v17339 * v17299)
  t284 = (v17346 ^ v17295)
  t285 = (v17357 ^ v17350)
  t286 = (v17366 * v17359)
  t287 = (v17368 - v17224)
  t288 = (v17394 + v17386)
  t289 = (v17461 - v17459)
  t290 = (v17463 * v15410)
  t291 = (v17471 + v17459)
  t292 = (v17535 - v17533)
  t293 = (v17545 + v17537)
  t294 = (v17561 - v17559)
  t295 = (v17571 + v17563)
  t296 = (v17581 - v17559)
  t297 = (v17603 + v17595)
  t298 = (v17533 + v12305)
  t299 = (v17637 + v17629)
  t300 = (v17678 + v17670)
  t301 = (v17700 + v17692)
  t302 = (v17722 + v17714)
  t303 = (v17744 + v17736)
  t304 = (v17798 + v17790)
  t305 = (v17800 + v15361)
  t306 = zext<?>(v18033)
  t307 = (v18031 << 0x2a)
  t308 = (v18038 | v17858)
  t309 = (v18054 * v18052)
  t310 = (v18060 >> 0x20)
  t311 = (v18069 >> 0x3c)
  t312 = (v18062 >> (zext<64>(extract<7:0>(v18071)) & 0x3f))
  t313 = (v18078 ^ v18056)
  t314 = (v18085 * v18052)
  t315 = (v18092 ^ v18045)
  t316 = zext<?>(v18103)
  t317 = zext<?>(v18106)
  t318 = zext<?>(v18114)
  t319 = zext<?>(v18123)
  t320 = concat(extract<63:8>(v18124), (extract<7:0>(v18123) ^ 0x57))
  t321 = zext<?>(v18141)
  t322 = zext<?>(v18160)
  t323 = zext<?>(v18165)
  t324 = zext<?>(v18173)
  t325 = zext<?>(v18178)
  t326 = zext<?>(v18186)
  t327 = zext<?>(v18196)
  t328 = zext<?>(v18204)
  t329 = concat(extract<63:8>(v18205), (extract<7:0>(v18204) ^ 0xf4))
  t330 = zext<?>(v18218)
  t331 = zext<?>(v18226)
  t332 = zext<?>(v18231)
  t333 = zext<?>(v18239)
  t334 = zext<?>(v18244)
  t335 = zext<?>(v18256)
  t336 = zext<?>(v18264)
  t337 = zext<?>(v18272)
  t338 = zext<?>(v18280)
  t339 = zext<?>(v18285)
  t340 = zext<?>(v18293)
  t341 = zext<?>(v18301)
  t342 = zext<?>(v18309)
  t343 = zext<?>(v18314)
  t344 = zext<?>(v18322)
  t345 = zext<?>(v18330)
  t346 = concat(extract<63:8>(v18331), ~(extract<7:0>(v18330)))
  t347 = zext<?>(v18339)
  t348 = zext<?>(v18354)
  t349 = zext<?>(v18362)
  t350 = concat(extract<63:8>(v18363), (extract<7:0>(v18362) ^ 0xd2))
  t351 = zext<?>(v18374)
  t352 = zext<?>(v18382)
  t353 = zext<?>(v18390)
  t354 = zext<?>(v18398)
  t355 = zext<?>(v18403)
  t356 = zext<?>(v18426)
  t357 = zext<?>(v18431)
  t358 = zext<?>(v18439)
  t359 = (v18454 * v18096)
  t360 = -(v18456)
  t361 = (v18472 * v18096)
  t362 = -(v18474)
  t363 = (v18452 * v18096)
  t364 = -(v18507)
  t365 = (v18519 * v18096)
  t366 = (v18525 ^ v18045)
  t367 = (v18527 ^ v18521)
  t368 = (v18450 * v18096)
  t369 = (v18545 - v18541)
  t370 = extract<63:56>(v2059)
  t371 = extract<55:48>(v2059)
  t372 = extract<47:40>(v2059)
  t373 = extract<39:32>(v2059)
  t374 = extract<31:24>(v2059)
  t375 = extract<23:16>(v2059)
  t376 = extract<15:8>(v2059)
  t377 = extract<63:56>(v2050)
  t378 = extract<55:48>(v2050)
  t379 = extract<47:40>(v2050)
  t380 = extract<39:32>(v2050)
  t381 = extract<31:24>(v2050)
  t382 = extract<23:16>(v2050)
  t383 = extract<15:8>(v2050)
  t384 = extract<63:56>(v2056)
  t385 = extract<55:48>(v2056)
  t386 = extract<47:40>(v2056)
  t387 = extract<39:32>(v2056)
  t388 = extract<31:24>(v2056)
  t389 = extract<23:16>(v2056)
  t390 = extract<15:8>(v2056)
  t391 = extract<63:56>(v2048)
  t392 = extract<55:48>(v2048)
  t393 = extract<47:40>(v2048)
  t394 = extract<39:32>(v2048)
  t395 = extract<31:24>(v2048)
  t396 = extract<23:16>(v2048)
  t397 = extract<15:8>(v2048)
  t398 = extract<63:56>(v2049)
  t399 = extract<55:48>(v2049)
  t400 = extract<47:40>(v2049)
  t401 = extract<39:32>(v2049)
  t402 = extract<31:24>(v2049)
  t403 = extract<23:16>(v2049)
  t404 = extract<15:8>(v2049)
  t405 = extract<63:56>(v2055)
  t406 = extract<55:48>(v2055)
  t407 = extract<47:40>(v2055)
  t408 = extract<39:32>(v2055)
  t409 = extract<31:24>(v2055)
  t410 = extract<23:16>(v2055)
  t411 = extract<15:8>(v2055)
  t412 = extract<63:56>(v2054)
  t413 = extract<55:48>(v2054)
  t414 = extract<47:40>(v2054)
  t415 = extract<39:32>(v2054)
  t416 = extract<31:24>(v2054)
  t417 = extract<23:16>(v2054)
  t418 = extract<15:8>(v2054)
  t419 = extract<63:56>(v2051)
  t420 = extract<55:48>(v2051)
  t421 = extract<47:40>(v2051)
  t422 = extract<39:32>(v2051)
  t423 = extract<31:24>(v2051)
  t424 = extract<23:16>(v2051)
  t425 = extract<15:8>(v2051)
  t426 = extract<63:56>(v2247)
  t427 = extract<55:48>(v2247)
  t428 = extract<47:40>(v2247)
  t429 = extract<39:32>(v2247)
  t430 = extract<31:24>(v2247)
  t431 = extract<23:16>(v2247)
  t432 = extract<15:8>(v2247)
  t433 = extract<63:56>(v2058)
  t434 = extract<55:48>(v2058)
  t435 = extract<47:40>(v2058)
  t436 = extract<39:32>(v2058)
  t437 = extract<31:24>(v2058)
  t438 = extract<23:16>(v2058)
  t439 = extract<15:8>(v2058)
  t440 = extract<63:56>(v2053)
  t441 = extract<55:48>(v2053)
  t442 = extract<47:40>(v2053)
  t443 = extract<39:32>(v2053)
  t444 = extract<31:24>(v2053)
  t445 = extract<23:16>(v2053)
  t446 = extract<15:8>(v2053)
  t447 = extract<63:56>(v2057)
  t448 = extract<55:48>(v2057)
  t449 = extract<47:40>(v2057)
  t450 = extract<39:32>(v2057)
  t451 = extract<31:24>(v2057)
  t452 = extract<23:16>(v2057)
  t453 = extract<15:8>(v2057)
  t454 = extract<63:56>(v2805)
  t455 = extract<55:48>(v2805)
  t456 = extract<47:40>(v2805)
  t457 = extract<39:32>(v2805)
  t458 = extract<31:24>(v2805)
  t459 = extract<23:16>(v2805)
  t460 = extract<15:8>(v2805)
  t461 = extract<63:56>(v2831)
  t462 = extract<55:48>(v2831)
  t463 = extract<47:40>(v2831)
  t464 = extract<39:32>(v2831)
  t465 = extract<31:24>(v2831)
  t466 = extract<23:16>(v2831)
  t467 = extract<15:8>(v2831)
  t468 = extract<63:56>(v2844)
  t469 = extract<55:48>(v2844)
  t470 = extract<47:40>(v2844)
  t471 = extract<39:32>(v2844)
  t472 = extract<31:24>(v2844)
  t473 = extract<23:16>(v2844)
  t474 = extract<15:8>(v2844)
  t475 = extract<63:56>(v2944)
  t476 = extract<55:48>(v2944)
  t477 = extract<47:40>(v2944)
  t478 = extract<39:32>(v2944)
  t479 = extract<31:24>(v2944)
  t480 = extract<23:16>(v2944)
  t481 = extract<15:8>(v2944)
  t482 = extract<63:56>(v2980)
  t483 = extract<55:48>(v2980)
  t484 = extract<47:40>(v2980)
  t485 = extract<39:32>(v2980)
  t486 = extract<31:24>(v2980)
  t487 = extract<23:16>(v2980)
  t488 = extract<15:8>(v2980)
  t489 = extract<63:56>(v2995)
  t490 = extract<55:48>(v2995)
  t491 = extract<47:40>(v2995)
  t492 = extract<39:32>(v2995)
  t493 = extract<31:24>(v2995)
  t494 = extract<23:16>(v2995)
  t495 = extract<15:8>(v2995)
  t496 = extract<63:56>(v3008)
  t497 = extract<55:48>(v3008)
  t498 = extract<47:40>(v3008)
  t499 = extract<39:32>(v3008)
  t500 = extract<31:24>(v3008)
  t501 = extract<23:16>(v3008)
  t502 = extract<15:8>(v3008)
  t503 = extract<63:56>(v3021)
  t504 = extract<55:48>(v3021)
  t505 = extract<47:40>(v3021)
  t506 = extract<39:32>(v3021)
  t507 = extract<31:24>(v3021)
  t508 = extract<23:16>(v3021)
  t509 = extract<15:8>(v3021)
  t510 = (v7781 - v7788)
  t511 = extract<31:0>(v7805)
  t512 = ((v7803 == 1) ? 0x1 : 0x0)
  t513 = (v7870 - v7877)
  t514 = extract<31:0>(v7894)
  t515 = (v7973 - v7980)
  t516 = ((v7995 == 1) ? 0x1 : 0x0)
  t517 = extract<31:0>(v8003)
  t518 = extract<63:56>(v8072)
  t519 = extract<55:48>(v8072)
  t520 = extract<47:40>(v8072)
  t521 = extract<39:32>(v8072)
  t522 = extract<31:24>(v8072)
  t523 = extract<23:16>(v8072)
  t524 = extract<15:8>(v8072)
  t525 = extract<63:56>(v9129)
  t526 = extract<55:48>(v9129)
  t527 = extract<47:40>(v9129)
  t528 = extract<39:32>(v9129)
  t529 = extract<31:24>(v9129)
  t530 = extract<23:16>(v9129)
  t531 = extract<15:8>(v9129)
  t532 = extract<63:56>(v9207)
  t533 = extract<55:48>(v9207)
  t534 = extract<47:40>(v9207)
  t535 = extract<39:32>(v9207)
  t536 = extract<31:24>(v9207)
  t537 = extract<23:16>(v9207)
  t538 = extract<15:8>(v9207)
  t539 = extract<63:56>(v9728)
  t540 = extract<55:48>(v9728)
  t541 = extract<47:40>(v9728)
  t542 = extract<39:32>(v9728)
  t543 = extract<31:24>(v9728)
  t544 = extract<23:16>(v9728)
  t545 = extract<15:8>(v9728)
  t546 = extract<63:56>(v10077)
  t547 = extract<55:48>(v10077)
  t548 = extract<47:40>(v10077)
  t549 = extract<39:32>(v10077)
  t550 = extract<31:24>(v10077)
  t551 = extract<23:16>(v10077)
  t552 = extract<15:8>(v10077)
  t553 = extract<63:56>(v10290)
  t554 = extract<55:48>(v10290)
  t555 = extract<47:40>(v10290)
  t556 = extract<39:32>(v10290)
  t557 = extract<31:24>(v10290)
  t558 = extract<23:16>(v10290)
  t559 = extract<15:8>(v10290)
  t560 = extract<63:56>(v10321)
  t561 = extract<55:48>(v10321)
  t562 = extract<47:40>(v10321)
  t563 = extract<39:32>(v10321)
  t564 = extract<31:24>(v10321)
  t565 = extract<23:16>(v10321)
  t566 = extract<15:8>(v10321)
  t567 = (v10393 & extract<31:0>(v7805))
  t568 = extract<63:56>(v11030)
  t569 = extract<55:48>(v11030)
  t570 = extract<47:40>(v11030)
  t571 = extract<39:32>(v11030)
  t572 = extract<31:24>(v11030)
  t573 = extract<23:16>(v11030)
  t574 = extract<15:8>(v11030)
  t575 = extract<63:56>(v11057)
  t576 = extract<55:48>(v11057)
  t577 = extract<47:40>(v11057)
  t578 = extract<39:32>(v11057)
  t579 = extract<31:24>(v11057)
  t580 = extract<23:16>(v11057)
  t581 = extract<15:8>(v11057)
  t582 = extract<63:56>(v11328)
  t583 = extract<55:48>(v11328)
  t584 = extract<47:40>(v11328)
  t585 = extract<39:32>(v11328)
  t586 = extract<31:24>(v11328)
  t587 = extract<23:16>(v11328)
  t588 = extract<15:8>(v11328)
  t589 = (v11515 - v11522)
  t590 = (extract<31:0>(v11536) & extract<31:0>(v11462))
  t591 = extract<63:56>(v11539)
  t592 = extract<55:48>(v11539)
  t593 = extract<47:40>(v11539)
  t594 = extract<39:32>(v11539)
  t595 = extract<31:24>(v11538)
  t596 = extract<23:16>(v11538)
  t597 = extract<15:8>(v11538)
  t598 = extract<63:56>(v11670)
  t599 = extract<55:48>(v11670)
  t600 = extract<47:40>(v11670)
  t601 = extract<39:32>(v11670)
  t602 = extract<31:24>(v11670)
  t603 = extract<23:16>(v11670)
  t604 = extract<15:8>(v11670)
  t605 = extract<63:56>(v11646)
  t606 = extract<55:48>(v11646)
  t607 = extract<47:40>(v11646)
  t608 = extract<39:32>(v11646)
  t609 = extract<31:24>(v11646)
  t610 = extract<23:16>(v11646)
  t611 = extract<15:8>(v11646)
  t612 = extract<63:56>(v11761)
  t613 = extract<55:48>(v11761)
  t614 = extract<47:40>(v11761)
  t615 = extract<39:32>(v11761)
  t616 = extract<31:24>(v11761)
  t617 = extract<23:16>(v11761)
  t618 = extract<15:8>(v11761)
  t619 = extract<63:56>(v11561)
  t620 = extract<55:48>(v11561)
  t621 = extract<47:40>(v11561)
  t622 = extract<39:32>(v11561)
  t623 = extract<31:24>(v11561)
  t624 = extract<23:16>(v11561)
  t625 = extract<15:8>(v11561)
  t626 = extract<63:56>(v11896)
  t627 = extract<55:48>(v11896)
  t628 = extract<47:40>(v11896)
  t629 = extract<39:32>(v11896)
  t630 = extract<31:24>(v11896)
  t631 = extract<23:16>(v11896)
  t632 = extract<15:8>(v11896)
  t633 = (((v12205 == 0) ? 0x1 : 0x0) | 0x1)
  t634 = zext<?>(v12216)
  t635 = extract<63:56>(v12218)
  t636 = extract<55:48>(v12218)
  t637 = extract<47:40>(v12218)
  t638 = extract<39:32>(v12218)
  t639 = extract<31:24>(v12217)
  t640 = extract<23:16>(v12217)
  t641 = extract<15:8>(v12217)
  t642 = extract<63:56>(v12265)
  t643 = extract<55:48>(v12265)
  t644 = extract<47:40>(v12265)
  t645 = extract<39:32>(v12265)
  t646 = extract<31:24>(v12265)
  t647 = extract<23:16>(v12265)
  t648 = extract<15:8>(v12265)
  t649 = extract<63:56>(v12286)
  t650 = extract<55:48>(v12286)
  t651 = extract<47:40>(v12286)
  t652 = extract<39:32>(v12286)
  t653 = extract<31:24>(v12286)
  t654 = extract<23:16>(v12286)
  t655 = extract<15:8>(v12286)
  t656 = extract<63:56>(v12318)
  t657 = extract<55:48>(v12318)
  t658 = extract<47:40>(v12318)
  t659 = extract<39:32>(v12318)
  t660 = extract<31:24>(v12318)
  t661 = extract<23:16>(v12318)
  t662 = extract<15:8>(v12318)
  t663 = extract<63:56>(v12331)
  t664 = extract<55:48>(v12331)
  t665 = extract<47:40>(v12331)
  t666 = extract<39:32>(v12331)
  t667 = extract<31:24>(v12331)
  t668 = extract<23:16>(v12331)
  t669 = extract<15:8>(v12331)
  t670 = extract<63:56>(v12344)
  t671 = extract<55:48>(v12344)
  t672 = extract<47:40>(v12344)
  t673 = extract<39:32>(v12344)
  t674 = extract<31:24>(v12344)
  t675 = extract<23:16>(v12344)
  t676 = extract<15:8>(v12344)
  t677 = extract<63:56>(v12357)
  t678 = extract<55:48>(v12357)
  t679 = extract<47:40>(v12357)
  t680 = extract<39:32>(v12357)
  t681 = extract<31:24>(v12357)
  t682 = extract<23:16>(v12357)
  t683 = extract<15:8>(v12357)
  t684 = extract<63:56>(v12370)
  t685 = extract<55:48>(v12370)
  t686 = extract<47:40>(v12370)
  t687 = extract<39:32>(v12370)
  t688 = extract<31:24>(v12370)
  t689 = extract<23:16>(v12370)
  t690 = extract<15:8>(v12370)
  t691 = extract<63:56>(v12396)
  t692 = extract<55:48>(v12396)
  t693 = extract<47:40>(v12396)
  t694 = extract<39:32>(v12396)
  t695 = extract<31:24>(v12396)
  t696 = extract<23:16>(v12396)
  t697 = extract<15:8>(v12396)
  t698 = extract<63:56>(v12409)
  t699 = extract<55:48>(v12409)
  t700 = extract<47:40>(v12409)
  t701 = extract<39:32>(v12409)
  t702 = extract<31:24>(v12409)
  t703 = extract<23:16>(v12409)
  t704 = extract<15:8>(v12409)
  t705 = extract<63:56>(v14454)
  t706 = extract<55:48>(v14454)
  t707 = extract<47:40>(v14454)
  t708 = extract<39:32>(v14454)
  t709 = extract<31:24>(v14454)
  t710 = extract<23:16>(v14454)
  t711 = extract<15:8>(v14454)
  t712 = extract<63:56>(v15134)
  t713 = extract<55:48>(v15134)
  t714 = extract<47:40>(v15134)
  t715 = extract<39:32>(v15134)
  t716 = extract<31:24>(v15134)
  t717 = extract<23:16>(v15134)
  t718 = extract<15:8>(v15134)
  t719 = extract<63:56>(v15361)
  t720 = extract<55:48>(v15361)
  t721 = extract<47:40>(v15361)
  t722 = extract<39:32>(v15361)
  t723 = extract<31:24>(v15361)
  t724 = extract<23:16>(v15361)
  t725 = extract<15:8>(v15361)
  t726 = (v12216 & 0x91)
  t727 = zext<?>(v15406)
  t728 = extract<63:56>(v15410)
  t729 = extract<55:48>(v15410)
  t730 = extract<47:40>(v15410)
  t731 = extract<39:32>(v15410)
  t732 = extract<31:24>(v15407)
  t733 = extract<23:16>(v15407)
  t734 = extract<15:8>(v15407)
  t735 = extract<63:56>(v15838)
  t736 = extract<55:48>(v15838)
  t737 = extract<47:40>(v15838)
  t738 = extract<39:32>(v15838)
  t739 = extract<31:24>(v15838)
  t740 = extract<23:16>(v15838)
  t741 = extract<15:8>(v15838)
  t742 = extract<63:56>(v15432)
  t743 = extract<55:48>(v15432)
  t744 = extract<47:40>(v15432)
  t745 = extract<39:32>(v15432)
  t746 = extract<31:24>(v15432)
  t747 = extract<23:16>(v15432)
  t748 = extract<15:8>(v15432)
  t749 = extract<63:56>(v16122)
  t750 = extract<55:48>(v16122)
  t751 = extract<47:40>(v16122)
  t752 = extract<39:32>(v16122)
  t753 = extract<31:24>(v16122)
  t754 = extract<23:16>(v16122)
  t755 = extract<15:8>(v16122)
  t756 = extract<63:56>(v16349)
  t757 = extract<55:48>(v16349)
  t758 = extract<47:40>(v16349)
  t759 = extract<39:32>(v16349)
  t760 = extract<31:24>(v16349)
  t761 = extract<23:16>(v16349)
  t762 = extract<15:8>(v16349)
  t763 = extract<63:56>(v16743)
  t764 = extract<55:48>(v16743)
  t765 = extract<47:40>(v16743)
  t766 = extract<39:32>(v16743)
  t767 = extract<31:24>(v16743)
  t768 = extract<23:16>(v16743)
  t769 = extract<15:8>(v16743)
  t770 = extract<63:56>(v16780)
  t771 = extract<55:48>(v16780)
  t772 = extract<47:40>(v16780)
  t773 = extract<39:32>(v16780)
  t774 = extract<31:24>(v16780)
  t775 = extract<23:16>(v16780)
  t776 = extract<15:8>(v16780)
  t777 = extract<63:56>(v17149)
  t778 = extract<55:48>(v17149)
  t779 = extract<47:40>(v17149)
  t780 = extract<39:32>(v17149)
  t781 = extract<31:24>(v17149)
  t782 = extract<23:16>(v17149)
  t783 = extract<15:8>(v17149)
  t784 = extract<63:56>(v17209)
  t785 = extract<55:48>(v17209)
  t786 = extract<47:40>(v17209)
  t787 = extract<39:32>(v17209)
  t788 = extract<31:24>(v17209)
  t789 = extract<23:16>(v17209)
  t790 = extract<15:8>(v17209)
  t791 = extract<63:56>(v17440)
  t792 = extract<55:48>(v17440)
  t793 = extract<47:40>(v17440)
  t794 = extract<39:32>(v17440)
  t795 = extract<31:24>(v17440)
  t796 = extract<23:16>(v17440)
  t797 = extract<15:8>(v17440)
  t798 = extract<63:56>(v17475)
  t799 = extract<55:48>(v17475)
  t800 = extract<47:40>(v17475)
  t801 = extract<39:32>(v17475)
  t802 = extract<31:24>(v17475)
  t803 = extract<23:16>(v17475)
  t804 = extract<15:8>(v17475)
  t805 = extract<63:56>(v17651)
  t806 = extract<55:48>(v17651)
  t807 = extract<47:40>(v17651)
  t808 = extract<39:32>(v17651)
  t809 = extract<31:24>(v17651)
  t810 = extract<23:16>(v17651)
  t811 = extract<15:8>(v17651)
  t812 = extract<63:56>(v17864)
  t813 = extract<55:48>(v17864)
  t814 = extract<47:40>(v17864)
  t815 = extract<39:32>(v17864)
  t816 = extract<31:24>(v17864)
  t817 = extract<23:16>(v17864)
  t818 = extract<15:8>(v17864)
  t819 = extract<63:56>(v17868)
  t820 = extract<55:48>(v17868)
  t821 = extract<47:40>(v17868)
  t822 = extract<39:32>(v17868)
  t823 = extract<31:24>(v17868)
  t824 = extract<23:16>(v17868)
  t825 = extract<15:8>(v17868)
  t826 = extract<63:56>(v17888)
  t827 = extract<55:48>(v17888)
  t828 = extract<47:40>(v17888)
  t829 = extract<39:32>(v17888)
  t830 = extract<31:24>(v17888)
  t831 = extract<23:16>(v17888)
  t832 = extract<15:8>(v17888)
  t833 = extract<63:56>(v17878)
  t834 = extract<55:48>(v17878)
  t835 = extract<47:40>(v17878)
  t836 = extract<39:32>(v17878)
  t837 = extract<31:24>(v17878)
  t838 = extract<23:16>(v17878)
  t839 = extract<15:8>(v17878)
  t840 = extract<63:56>(v17884)
  t841 = extract<55:48>(v17884)
  t842 = extract<47:40>(v17884)
  t843 = extract<39:32>(v17884)
  t844 = extract<31:24>(v17884)
  t845 = extract<23:16>(v17884)
  t846 = extract<15:8>(v17884)
  t847 = extract<63:56>(v17842)
  t848 = extract<55:48>(v17842)
  t849 = extract<47:40>(v17842)
  t850 = extract<39:32>(v17842)
  t851 = extract<31:24>(v17842)
  t852 = extract<23:16>(v17842)
  t853 = extract<15:8>(v17842)
  t854 = extract<31:24>(v17870)
  t855 = extract<23:16>(v17870)
  t856 = extract<15:8>(v17870)
  t857 = extract<7:0>(v17870)
  t858 = extract<31:0>(v17870)
  t859 = extract<31:0>(v17856)
  t860 = extract<31:0>(v18096)
  t861 = (v18103 << 0x5)
  t862 = (v18106 - extract<31:0>(v18096))
  t863 = (v18114 - extract<31:0>(v18096))
  t864 = (v18033 >> (zext<32>((extract<7:0>(v18123) ^ 0x57)) & 0x1f))
  t865 = (extract<31:0>(v18096) * 0x14781104)
  t866 = (v18160 ^ 0x4142be84)
  t867 = (extract<31:0>(v18096) * 0x2f3e9400)
  t868 = (v18173 ^ 0xe4feb404)
  t869 = (v18178 & v18141)
  t870 = (v18141 & v18165)
  t871 = (extract<31:0>(v18096) * 0xffffffbe)
  t872 = (v18033 >> (zext<32>((extract<7:0>(v18204) ^ 0xf4)) & 0x1f))
  t873 = (extract<31:0>(v18096) * 0xaf7c6fc3)
  t874 = (v18226 ^ 0x157fa9f3)
  t875 = (extract<31:0>(v18096) * 0x124bd7cd)
  t876 = (v18239 ^ 0x78204004)
  t877 = (v18033 >> (zext<32>(extract<7:0>(v18244)) & 0x1f))
  t878 = (v18231 & v18218)
  t879 = (v18264 | v18196)
  t880 = (extract<31:0>(v18096) * 0x136707fe)
  t881 = (v18280 ^ 0x4da8ed2e)
  t882 = (v18285 & v18256)
  t883 = (v18186 | v18293)
  t884 = (extract<31:0>(v18096) * 0xbf1f52f6)
  t885 = (v18309 ^ 0x43951ce6)
  t886 = (v18314 & v18033)
  t887 = (extract<31:0>(v18096) * 0x6d)
  t888 = (v18322 >> (zext<32>(~(extract<7:0>(v18330))) & 0x1f))
  t889 = extract<31:24>(v18339)
  t890 = extract<23:16>(v18339)
  t891 = extract<15:8>(v18339)
  t892 = (v18301 | v18272)
  t893 = (extract<31:0>(v18096) * 0x7c)
  t894 = (v18322 >> (zext<32>((extract<7:0>(v18362) ^ 0xd2)) & 0x1f))
  t895 = (v18374 | v18354)
  t896 = (v18382 ^ v18165)
  t897 = (extract<31:0>(v18096) * 0x52a6c610)
  t898 = (v18398 ^ 0xb4584c90)
  t899 = extract<31:24>(v17856)
  t900 = extract<23:16>(v17856)
  t901 = extract<15:8>(v17856)
  t902 = (v18033 & v18403)
  t903 = (extract<31:0>(v18096) * 0xe967ec14)
  t904 = (v18426 ^ 0x3f19a874)
  t905 = (v18390 | v18431)
  t906 = extract<63:56>(v18490)
  t907 = extract<55:48>(v18490)
  t908 = extract<47:40>(v18490)
  t909 = extract<39:32>(v18490)
  t910 = extract<31:24>(v18490)
  t911 = extract<23:16>(v18490)
  t912 = extract<15:8>(v18490)
  t913 = extract<63:56>(v18541)
  t914 = extract<55:48>(v18541)
  t915 = extract<47:40>(v18541)
  t916 = extract<39:32>(v18541)
  t917 = extract<31:24>(v18541)
  t918 = extract<23:16>(v18541)
  t919 = extract<15:8>(v18541)
  t920 = extract<7:0>(v18558)
  t921 = (0x2 * extract<7:0>(v18558))
  t922 = (0x3 * extract<7:0>(v18558))
  t923 = (0x4 * extract<7:0>(v18558))
  t924 = (0x5 * extract<7:0>(v18558))
  t925 = (0x6 * extract<7:0>(v18558))
  t926 = (0x7 * extract<7:0>(v18558))
  t927 = (0x8 * extract<7:0>(v18558))
  t928 = (0x9 * extract<7:0>(v18558))
  t929 = (0xa * extract<7:0>(v18558))
  t930 = (0xb * extract<7:0>(v18558))
  t931 = (0xc * extract<7:0>(v18558))
  t932 = (0xd * extract<7:0>(v18558))
  t933 = (0xe * extract<7:0>(v18558))
  t934 = (0xf * extract<7:0>(v18558))
  t935 = (0x10 * extract<7:0>(v18558))
  t936 = (0x11 * extract<7:0>(v18558))
  t937 = (0x12 * extract<7:0>(v18558))
  t938 = (0x13 * extract<7:0>(v18558))
  t939 = (0x14 * extract<7:0>(v18558))
  t940 = (0x15 * extract<7:0>(v18558))
  t941 = (0x16 * extract<7:0>(v18558))
  t942 = (0x17 * extract<7:0>(v18558))
  t943 = (0x18 * extract<7:0>(v18558))
  t944 = (0x19 * extract<7:0>(v18558))
  t945 = (0x1a * extract<7:0>(v18558))
  t946 = (0x1b * extract<7:0>(v18558))
  t947 = (0x1c * extract<7:0>(v18558))
  t948 = (0x1d * extract<7:0>(v18558))
  t949 = (0x1e * extract<7:0>(v18558))
  t950 = (0x1f * extract<7:0>(v18558))
  t951 = (0x20 * extract<7:0>(v18558))
  t952 = (0x21 * extract<7:0>(v18558))
  t953 = (0x22 * extract<7:0>(v18558))
  t954 = (0x23 * extract<7:0>(v18558))
  t955 = (0x24 * extract<7:0>(v18558))
  t956 = (0x25 * extract<7:0>(v18558))
  t957 = (0x26 * extract<7:0>(v18558))
  t958 = (0x27 * extract<7:0>(v18558))
  t959 = (0x28 * extract<7:0>(v18558))
  t960 = (0x29 * extract<7:0>(v18558))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18100235b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806f9dba: mov rbp, rsp
    rbp = v2770;

    // 0x1806f9dc4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1806f9dcf: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1806f9ddb: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1806f9de7: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1806f9df3: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1806f9e02: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1806f9e0a: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1806f9e71: imul rcx, qword ptr [r12 + 0xf0]
    rcx = t1;

    // 0x1806f9e81: add rax, rdx
    rax = v2934;

    // 0x1806f9e95: imul rcx, qword ptr [r12 + 0x178]
    rcx = t2;

    // 0x1806f9ea5: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1806f9eb4: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1806f9ec3: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1806f9ef0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1806f9f3f: mov rax, rsi
    rax = v2857;

    // 0x1806f9f45: mov rdx, rcx
    rdx = v3116;

    // 0x1806f9f58: mov r8, rdi
    r8 = v2901;

    // 0x1806f9f62: add r9, rsi
    r9 = v3150;

    // 0x1806f9f65: mov r10, r9
    r10 = v3158;

    // 0x1806f9f79: mov rsi, rcx
    rsi = v3116;

    // 0x1806f9f90: mov r9, r8
    r9 = v3144;

    // 0x1806f9f96: add rdx, rdi
    rdx = v3214;

    // 0x1806f9fa6: mov rsi, rcx
    rsi = v3116;

    // 0x1806f9fb9: mov rbx, r9
    rbx = v3212;

    // 0x1806f9fc3: add rdi, r8
    rdi = v3265;

    // 0x1806fa003: mov r9, rcx
    r9 = v3116;

    // 0x1806fa01d: add rdi, r10
    rdi = v3343;

    // 0x1806fa05b: mov rdi, rcx
    rdi = v3116;

    // 0x1806fa07c: add rdx, r8
    rdx = v3454;

    // 0x1806fa0d2: add r9, rdx
    r9 = v3544;

    // 0x1806fa0e2: mov rsi, r11
    rsi = v2859;

    // 0x1806fa100: mov rbx, r12
    rbx = v3101;

    // 0x1806fa103: xor rbx, r11
    rbx = v3600;

    // 0x1806fa10a: mov rcx, rbx
    rcx = v3611;

    // 0x1806fa111: mov rdx, rbx
    rdx = v3611;

    // 0x1806fa13d: mov rbx, r12
    rbx = v3101;

    // 0x1806fa140: xor rbx, r11
    rbx = v3672;

    // 0x1806fa147: mov rcx, rbx
    rcx = v3683;

    // 0x1806fa14e: mov r10, rbx
    r10 = v3683;

    // 0x1806fa179: mov r14, r12
    r14 = v3101;

    // 0x1806fa17c: xor r14, rbx
    r14 = v3739;

    // 0x1806fa183: mov rcx, r14
    rcx = v3750;

    // 0x1806fa18a: mov rdx, r14
    rdx = v3750;

    // 0x1806fa1a8: mov r14, r12
    r14 = v3101;

    // 0x1806fa1ab: xor r14, rbx
    r14 = v3797;

    // 0x1806fa1b2: mov rcx, r14
    rcx = v3808;

    // 0x1806fa1b9: mov r15, r14
    r15 = v3808;

    // 0x1806fa203: mov r8, r12
    r8 = v3101;

    // 0x1806fa206: mov rcx, r12
    rcx = v3101;

    // 0x1806fa20d: mov rdx, r12
    rdx = v3101;

    // 0x1806fa226: sub r11, r12
    r11 = v3947;

    // 0x1806fa25b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3573;

    // 0x1806fa26c: mov rdx, r8
    rdx = v3917;

    // 0x1806fa26f: xor rdx, rbx
    rdx = v4060;

    // 0x1806fa276: mov rcx, rdx
    rcx = v4071;

    // 0x1806fa27d: mov rax, rdx
    rax = v4071;

    // 0x1806fa29b: mov rsi, rax
    rsi = v4117;

    // 0x1806fa2a8: mov rdx, r8
    rdx = v3917;

    // 0x1806fa2ab: xor rdx, rax
    rdx = v4123;

    // 0x1806fa2b2: mov rcx, rdx
    rcx = v4134;

    // 0x1806fa2b9: mov rbx, rdx
    rbx = v4134;

    // 0x1806fa2df: mov r13, qword ptr [rbp - 0x28]
    r13 = v3642;

    // 0x1806fa2e3: imul r13, rax
    r13 = v4215;

    // 0x1806fa316: mov rdx, r8
    rdx = v3917;

    // 0x1806fa319: xor rdx, rax
    rdx = v4266;

    // 0x1806fa320: mov rcx, rdx
    rcx = v4277;

    // 0x1806fa327: mov rbx, rdx
    rbx = v4277;

    // 0x1806fa33b: mov r12, qword ptr [rbp - 0x10]
    r12 = v3158;

    // 0x1806fa34d: mov r10, rsi
    r10 = v4121;

    // 0x1806fa37f: mov rdx, r8
    rdx = v3917;

    // 0x1806fa382: xor rdx, rax
    rdx = v4383;

    // 0x1806fa389: mov rcx, rdx
    rcx = v4394;

    // 0x1806fa390: mov rsi, rdx
    rsi = v4394;

    // 0x1806fa3e9: imul r14, rax
    r14 = v4102;

    // 0x1806fa415: add rdi, rax
    rdi = v4562;

    // 0x1806fa434: add rax, rdx
    rax = v4597;

    // 0x1806fa448: mov rcx, rax
    rcx = v4616;

    // 0x1806fa45f: mov r15, rdx
    r15 = v4655;

    // 0x1806fa46c: mov r14, r8
    r14 = v3917;

    // 0x1806fa475: mov rdx, r8
    rdx = v3917;

    // 0x1806fa4c5: mov r9, r14
    r9 = v4677;

    // 0x1806fa4e9: mov rbx, r12
    rbx = v4905;

    // 0x1806fa4ef: mov r13, rbx
    r13 = v4909;

    // 0x1806fa50f: or rax, rdi
    rax = v4969;

    // 0x1806fa51a: lea r10, [rax + rdi]
    r10 = v4990;

    // 0x1806fa5b0: mov r10, rax
    r10 = v4976;

    // 0x1806fa5b3: xor r10, r9
    r10 = v5214;

    // 0x1806fa5ba: mov rcx, r10
    rcx = v5225;

    // 0x1806fa5c1: mov rdx, r10
    rdx = v5225;

    // 0x1806fa5d5: mov rbx, rax
    rbx = v4976;

    // 0x1806fa5d8: xor rbx, r11
    rbx = v5254;

    // 0x1806fa5df: mov rcx, rbx
    rcx = v5265;

    // 0x1806fa5e6: mov r8, rbx
    r8 = v5265;

    // 0x1806fa618: mov r10, rax
    r10 = v4976;

    // 0x1806fa61b: xor r10, rdx
    r10 = v5332;

    // 0x1806fa622: mov rcx, r10
    rcx = v5343;

    // 0x1806fa629: mov r11, r10
    r11 = v5343;

    // 0x1806fa657: xor rax, r9
    rax = v5406;

    // 0x1806fa65e: mov rcx, rax
    rcx = v5415;

    // 0x1806fa665: mov r10, rax
    r10 = v5415;

    // 0x1806fa6a0: mov rcx, rax
    rcx = v5503;

    // 0x1806fa6ae: imul r13, rcx
    r13 = v4917;

    // 0x1806fa6cc: mov rdx, r14
    rdx = v4677;

    // 0x1806fa6d6: mov r15, rdx
    r15 = v5575;

    // 0x1806fa700: mov rbx, r14
    rbx = v4677;

    // 0x1806fa703: mov r9, r14
    r9 = v4677;

    // 0x1806fa740: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4584;

    // 0x1806fa744: mov rax, rcx
    rax = v5777;

    // 0x1806fa755: mov rax, rcx
    rax = v5777;

    // 0x1806fa75e: mov rdx, rax
    rdx = v5811;

    // 0x1806fa7ae: mov rdx, r15
    rdx = v5584;

    // 0x1806fa7d2: mov r15, rdx
    r15 = v5949;

    // 0x1806fa81c: mov r10, qword ptr [rbp - 0x80]
    r10 = v5781;

    // 0x1806fa82b: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4677;

    // 0x1806fa862: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4584;

    // 0x1806fa88f: mov rax, qword ptr [rbp - 0xe0]
    rax = v5811;

    // 0x1806fa898: mov rsi, rdx
    rsi = v6330;

    // 0x1806fa8ec: mov rax, qword ptr [rbp - 0x78]
    rax = v5951;

    // 0x1806fa8f4: or r9, rax
    r9 = v6497;

    // 0x1806fa90b: or r9, r14
    r9 = v6519;

    // 0x1806fa918: mov r8, r9
    r8 = v6535;

    // 0x1806fa91b: xor r8, rax
    r8 = v6542;

    // 0x1806fa922: mov rcx, r8
    rcx = v6553;

    // 0x1806fa929: mov rsi, r8
    rsi = v6553;

    // 0x1806fa93d: mov r10, r9
    r10 = v6535;

    // 0x1806fa940: xor r10, rdi
    r10 = v6582;

    // 0x1806fa947: mov rcx, r10
    rcx = v6593;

    // 0x1806fa94e: mov r11, r10
    r11 = v6593;

    // 0x1806fa980: mov r8, r9
    r8 = v6535;

    // 0x1806fa983: xor r8, rdi
    r8 = v6660;

    // 0x1806fa98a: mov rcx, r8
    rcx = v6671;

    // 0x1806fa991: mov r10, r8
    r10 = v6671;

    // 0x1806fa9bf: xor r9, rax
    r9 = v6734;

    // 0x1806fa9c6: mov rcx, r9
    rcx = v6743;

    // 0x1806fa9cd: mov r8, r9
    r8 = v6743;

    // 0x1806faa03: mov r11, qword ptr [rbp - 0x10]
    r11 = v4498;

    // 0x1806faa0a: imul rax, qword ptr [rbp - 0x38]
    rax = v5739;

    // 0x1806faa0f: mov r12, qword ptr [rbp - 0x60]
    r12 = v5758;

    // 0x1806faa24: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3569;

    // 0x1806faa2e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3573;

    // 0x1806faa32: mov rcx, rsi
    rcx = v6886;

    // 0x1806faa62: imul rdx, r11
    rdx = v6927;

    // 0x1806faa6c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4202;

    // 0x1806faa70: imul rax, rbx
    rax = v6900;

    // 0x1806faa8e: mov r14, qword ptr [rbp - 0x88]
    r14 = v3259;

    // 0x1806faa99: add rdi, rdx
    rdi = v6987;

    // 0x1806faaad: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4425;

    // 0x1806faab4: mov rdx, r8
    rdx = v7022;

    // 0x1806faab7: xor rdx, rax
    rdx = v7020;

    // 0x1806faabe: mov rcx, rdx
    rcx = v7033;

    // 0x1806faac5: mov r9, rdx
    r9 = v7033;

    // 0x1806faadc: mov rdi, r8
    rdi = v7022;

    // 0x1806faadf: xor rdi, rsi
    rdi = v7069;

    // 0x1806faae6: mov rcx, rdi
    rcx = v7080;

    // 0x1806faaed: mov rdx, rdi
    rdx = v7080;

    // 0x1806fab0c: mov rsi, r8
    rsi = v7022;

    // 0x1806fab0f: mov r10, r8
    r10 = v7022;

    // 0x1806fab12: xor rsi, rax
    rsi = v7124;

    // 0x1806fab19: mov rcx, rsi
    rcx = v7137;

    // 0x1806fab20: mov rdi, rsi
    rdi = v7137;

    // 0x1806fab4c: mov r13, r9
    r13 = v7181;

    // 0x1806fab72: xor r8, rdi
    r8 = v7253;

    // 0x1806fab79: mov rcx, r8
    rcx = v7262;

    // 0x1806fab80: mov r9, r8
    r9 = v7262;

    // 0x1806fabab: mov r9, r10
    r9 = v7128;

    // 0x1806fabae: xor r9, r8
    r9 = v7318;

    // 0x1806fabb5: mov rcx, r9
    rcx = v7329;

    // 0x1806fabbc: mov r10, r9
    r10 = v7329;

    // 0x1806fabf3: imul rax, rcx
    rax = v7207;

    // 0x1806fac0c: imul rsi, rbx
    rsi = v7440;

    // 0x1806fac1d: mov r10, qword ptr [rbp - 0x68]
    r10 = v4677;

    // 0x1806fac21: xor r10, rdi
    r10 = v7460;

    // 0x1806fac28: mov rcx, r10
    rcx = v7471;

    // 0x1806fac2f: mov rbx, r10
    rbx = v7471;

    // 0x1806fac54: mov rdx, r14
    rdx = v6995;

    // 0x1806fac5c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6831;

    // 0x1806fac62: mov r15, r14
    r15 = v6995;

    // 0x1806fac73: or rax, rdx
    rax = v7558;

    // 0x1806fac7e: mov rdx, rbx
    rdx = v7521;

    // 0x1806fac8b: sub rdx, r8
    rdx = v7627;

    // 0x1806fac98: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2944;

    // 0x1806fac9f: mov rbx, r14
    rbx = v7645;

    // 0x1806faca2: xor rbx, r10
    rbx = t3;

    // 0x1806faca5: imul rbx, r10
    rbx = t4;

    // 0x1806faca9: mov rcx, rbx
    rcx = v7656;

    // 0x1806facac: shr rcx, 0x3c
    rcx = t5;

    // 0x1806facb0: mov rax, rbx
    rax = v7656;

    // 0x1806facb3: shr rax, 0x20
    rax = t6;

    // 0x1806facb7: shr rax, cl
    rax = t7;

    // 0x1806facc7: xor rax, rbx
    rax = t8;

    // 0x1806facca: imul rax, r10
    rax = t9;

    // 0x1806facd8: mov r10, r14
    r10 = v7645;

    // 0x1806facdb: xor r10, rdx
    r10 = t10;

    // 0x1806facde: imul r10, rdx
    r10 = t11;

    // 0x1806face2: mov rcx, r10
    rcx = v7717;

    // 0x1806face5: shr rcx, 0x3c
    rcx = t12;

    // 0x1806face9: mov rbx, r10
    rbx = v7717;

    // 0x1806facec: shr rbx, 0x20
    rbx = t13;

    // 0x1806facf0: shr rbx, cl
    rbx = t14;

    // 0x1806facf3: xor rbx, r10
    rbx = t15;

    // 0x1806facf6: imul rbx, rdx
    rbx = t16;

    // 0x1806facfa: mov rcx, r11
    rcx = v6844;

    // 0x1806fad08: xor rbx, rax
    rbx = t17;

    // 0x1806fad1a: sete dl
    rdx = t18;

    // 0x1806fad1d: mov r11d, edx
    r11 = t19;

    // 0x1806fad30: mov r10, r14
    r10 = v7645;

    // 0x1806fad33: mov r13, r14
    r13 = v7645;

    // 0x1806fad36: xor r10, rdx
    r10 = t20;

    // 0x1806fad39: imul r10, rdx
    r10 = t21;

    // 0x1806fad3d: mov rcx, r10
    rcx = v7830;

    // 0x1806fad40: shr rcx, 0x3c
    rcx = t22;

    // 0x1806fad44: mov rbx, r10
    rbx = v7830;

    // 0x1806fad47: shr rbx, 0x20
    rbx = t23;

    // 0x1806fad4b: shr rbx, cl
    rbx = t24;

    // 0x1806fad4e: xor rbx, r10
    rbx = t25;

    // 0x1806fad51: imul rbx, rdx
    rbx = t26;

    // 0x1806fad55: xor rbx, rax
    rbx = t27;

    // 0x1806fad67: sete dl
    rdx = t28;

    // 0x1806fad6a: mov r14d, edx
    r14 = t29;

    // 0x1806fad7d: mov r10, r13
    r10 = v7821;

    // 0x1806fad80: xor r10, rdx
    r10 = t30;

    // 0x1806fad83: imul r10, rdx
    r10 = t31;

    // 0x1806fad87: mov rcx, r10
    rcx = v7917;

    // 0x1806fad8a: shr rcx, 0x3c
    rcx = t32;

    // 0x1806fad8e: mov rbx, r10
    rbx = v7917;

    // 0x1806fad91: shr rbx, 0x20
    rbx = t33;

    // 0x1806fad95: shr rbx, cl
    rbx = t34;

    // 0x1806fad98: xor rbx, r10
    rbx = t35;

    // 0x1806fad9b: imul rbx, rdx
    rbx = t36;

    // 0x1806fad9f: mov edx, r11d
    rdx = t19;

    // 0x1806fada2: and dl, r14b
    rdx = t37;

    // 0x1806fada5: and dl, r15b
    rdx = t38;

    // 0x1806fada8: xor rbx, rax
    rbx = t39;

    // 0x1806fadbb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5536;

    // 0x1806fadbf: mov r10, qword ptr [rbp - 0x30]
    r10 = v4655;

    // 0x1806fadc7: sete r11b
    r11 = t40;

    // 0x1806faddc: mov r15, r13
    r15 = v7821;

    // 0x1806faddf: xor r15, r14
    r15 = t41;

    // 0x1806fade2: imul r15, r14
    r15 = t42;

    // 0x1806fade6: mov rcx, r15
    rcx = v8023;

    // 0x1806fade9: shr rcx, 0x3c
    rcx = t43;

    // 0x1806faded: mov rbx, r15
    rbx = v8023;

    // 0x1806fadf0: shr rbx, 0x20
    rbx = t44;

    // 0x1806fadf4: shr rbx, cl
    rbx = t45;

    // 0x1806fadfb: xor rbx, r15
    rbx = t46;

    // 0x1806fadfe: imul rbx, r14
    rbx = t47;

    // 0x1806fae02: xor rbx, rax
    rbx = t48;

    // 0x1806fae05: sub rbx, qword ptr [rbp - 0x60]
    rbx = t49;

    // 0x1806fae10: mov rax, rbx
    rax = v8072;

    // 0x1806fae13: sub rax, rsi
    rax = t50;

    // 0x1806fae16: sub rax, r8
    rax = v8093;

    // 0x1806fae19: sub rax, rdi
    rax = v8101;

    // 0x1806fae26: add rcx, rax
    rcx = t51;

    // 0x1806fae30: add rsi, r8
    rsi = v8127;

    // 0x1806fae33: add rsi, rdi
    rsi = v8135;

    // 0x1806fae51: add rax, rcx
    rax = v8153;

    // 0x1806fae60: mov rcx, rdx
    rcx = v8204;

    // 0x1806fae63: or rcx, rax
    rcx = v8206;

    // 0x1806fae69: lea rsi, [rdx + rcx]
    rsi = v8217;

    // 0x1806fae74: lea rdi, [rdx + rax]
    rdi = v8206;

    // 0x1806fae97: or rcx, rsi
    rcx = v8256;

    // 0x1806faea2: mov r9, qword ptr [rbp - 0x20]
    r9 = v7240;

    // 0x1806faeb0: mov rdx, rsi
    rdx = v8329;

    // 0x1806faeb3: or rdx, rax
    rdx = v8206;

    // 0x1806faeb6: add rax, rsi
    rax = v8206;

    // 0x1806faebc: lea rdi, [rsi + rdx]
    rdi = v8348;

    // 0x1806faedc: or rdx, rdi
    rdx = v8383;

    // 0x1806faeed: sub r10, rcx
    r10 = v8422;

    // 0x1806faef4: add r10, rcx
    r10 = v8286;

    // 0x1806faef7: sub rdx, r10
    rdx = v8413;

    // 0x1806faeff: mov r11, qword ptr [rbp - 0x188]
    r11 = v2805;

    // 0x1806faf06: sub r11, r10
    r11 = v8458;

    // 0x1806faf09: add r10, rdx
    r10 = v8454;

    // 0x1806faf0c: sub r11, rdx
    r11 = v8460;

    // 0x1806faf0f: mov rbx, r11
    rbx = v8476;

    // 0x1806faf12: mov r13, qword ptr [rbp - 0x48]
    r13 = v4202;

    // 0x1806faf16: imul rbx, r13
    rbx = v8484;

    // 0x1806faf1a: mov rcx, r12
    rcx = v8052;

    // 0x1806faf43: mov r15, r12
    r15 = v8052;

    // 0x1806faf6b: mov r14, r9
    r14 = v8607;

    // 0x1806faf72: or rdx, r14
    rdx = v8617;

    // 0x1806fafb8: or rdx, r9
    rdx = v8722;

    // 0x1806fafbb: mov rdi, rdx
    rdi = v8738;

    // 0x1806fafbe: sub rdi, r10
    rdi = v8745;

    // 0x1806fafc1: sub rdi, rbx
    rdi = t52;

    // 0x1806fafc9: mov r8, qword ptr [rbp - 0x68]
    r8 = v4677;

    // 0x1806fb003: mov rsi, rax
    rsi = v8860;

    // 0x1806fb00a: or r8, rsi
    r8 = v8870;

    // 0x1806fb00d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5949;

    // 0x1806fb044: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7001;

    // 0x1806fb058: sub r8, r10
    r8 = v8988;

    // 0x1806fb05b: add r8, rax
    r8 = v8981;

    // 0x1806fb06c: lea rax, [rbx + rdi]
    rax = v8488;

    // 0x1806fb070: sub r11, rax
    r11 = t53;

    // 0x1806fb073: add rax, r10
    rax = v9017;

    // 0x1806fb076: sub rsi, r10
    rsi = v9013;

    // 0x1806fb079: sub r8, rbx
    r8 = t52;

    // 0x1806fb07c: sub rsi, rbx
    rsi = t52;

    // 0x1806fb07f: sub r8, rdi
    r8 = v9043;

    // 0x1806fb082: sub rsi, rdi
    rsi = v9051;

    // 0x1806fb08a: add rax, r8
    rax = v9027;

    // 0x1806fb08d: sub r11, r8
    r11 = v9019;

    // 0x1806fb090: sub rsi, r8
    rsi = v9067;

    // 0x1806fb098: add rax, r11
    rax = v9079;

    // 0x1806fb09b: sub rsi, r11
    rsi = v9095;

    // 0x1806fb09e: mov r8, qword ptr [rbp - 0x18]
    r8 = v8163;

    // 0x1806fb0a6: add rsi, rax
    rsi = v9107;

    // 0x1806fb0a9: mov rax, qword ptr [rbp - 0x170]
    rax = v4354;

    // 0x1806fb0b0: or rax, qword ptr [rbp - 0x178]
    rax = v4237;

    // 0x1806fb0b7: mov rdi, qword ptr [rbp - 0x190]
    rdi = v2831;

    // 0x1806fb0be: sub r9, rdi
    r9 = t54;

    // 0x1806fb0c1: or rax, qword ptr [rbp - 0x168]
    rax = v4467;

    // 0x1806fb0ce: mov r14, r13
    r14 = v8486;

    // 0x1806fb0e8: add rdx, rdi
    rdx = v9146;

    // 0x1806fb0eb: mov rax, qword ptr [rbp - 0x148]
    rax = v5026;

    // 0x1806fb0f2: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5044;

    // 0x1806fb0f9: add rax, rcx
    rax = v9217;

    // 0x1806fb114: mov r15, qword ptr [rbp - 0x90]
    r15 = v5135;

    // 0x1806fb123: or r15, rax
    r15 = v9237;

    // 0x1806fb12d: mov r11, qword ptr [rbp - 0x150]
    r11 = v5163;

    // 0x1806fb138: add r11, qword ptr [rbp - 0x160]
    r11 = v5103;

    // 0x1806fb150: mov r12, qword ptr [rbp - 0x20]
    r12 = v8311;

    // 0x1806fb158: add rax, r15
    rax = v9269;

    // 0x1806fb15e: mov r13, qword ptr [rbp - 0x70]
    r13 = v5503;

    // 0x1806fb162: imul r11, r13
    r11 = v9332;

    // 0x1806fb166: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v2844;

    // 0x1806fb16d: sub rdi, rax
    rdi = t55;

    // 0x1806fb170: sub rdi, r11
    rdi = t56;

    // 0x1806fb173: mov rcx, rdi
    rcx = v9356;

    // 0x1806fb176: mov r10, rdi
    r10 = v9356;

    // 0x1806fb179: imul rcx, r14
    rcx = v9364;

    // 0x1806fb17d: mov r8, qword ptr [rbp - 0x128]
    r8 = v6272;

    // 0x1806fb190: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6293;

    // 0x1806fb19a: mov r9, qword ptr [rbp - 0x120]
    r9 = v6330;

    // 0x1806fb1af: or r8, r9
    r8 = v9384;

    // 0x1806fb1b8: mov r9, qword ptr [rbp - 0x198]
    r9 = v2673;

    // 0x1806fb1bf: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8185;

    // 0x1806fb1ec: or r8, rdx
    r8 = v9498;

    // 0x1806fb1ef: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6340;

    // 0x1806fb1fa: or rbx, rdx
    rbx = v9514;

    // 0x1806fb200: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6444;

    // 0x1806fb20e: add rbx, rdx
    rbx = v9544;

    // 0x1806fb21f: mov rsi, r8
    rsi = v9505;

    // 0x1806fb228: sub rsi, rcx
    rsi = t57;

    // 0x1806fb234: lea r8, [rcx + rsi]
    r8 = v9368;

    // 0x1806fb238: add rdi, r8
    rdi = t58;

    // 0x1806fb23b: sub r10, r8
    r10 = t59;

    // 0x1806fb241: mov rax, rbx
    rax = v9552;

    // 0x1806fb24a: sub rax, rcx
    rax = t60;

    // 0x1806fb24d: sub rdx, rcx
    rdx = t61;

    // 0x1806fb250: sub rax, rsi
    rax = v9642;

    // 0x1806fb253: sub rdx, rsi
    rdx = v9650;

    // 0x1806fb256: mov r15, qword ptr [rbp - 0x50]
    r15 = v7571;

    // 0x1806fb25e: add rdi, rax
    rdi = v9600;

    // 0x1806fb261: sub r10, rax
    r10 = v9608;

    // 0x1806fb264: sub rdx, rax
    rdx = v9666;

    // 0x1806fb26c: add rdi, r10
    rdi = v9680;

    // 0x1806fb26f: sub rdx, r10
    rdx = v9696;

    // 0x1806fb277: add rdx, rdi
    rdx = v9708;

    // 0x1806fb281: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3569;

    // 0x1806fb291: mov r10, qword ptr [rbp - 0xf0]
    r10 = v8052;

    // 0x1806fb298: mov rax, r10
    rax = v9766;

    // 0x1806fb29e: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v2995;

    // 0x1806fb2a5: sub r8, rax
    r8 = v9777;

    // 0x1806fb2ac: add rax, r12
    rax = v9787;

    // 0x1806fb2af: mov r11, qword ptr [rbp - 0x28]
    r11 = v4584;

    // 0x1806fb2b6: sub r11, rax
    r11 = v9801;

    // 0x1806fb2bd: add r12, r11
    r12 = v9816;

    // 0x1806fb2c0: sub r8, r12
    r8 = v9779;

    // 0x1806fb2c3: mov rdx, r8
    rdx = v9828;

    // 0x1806fb2c6: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4202;

    // 0x1806fb2ca: imul rdx, rbx
    rdx = v9836;

    // 0x1806fb2d1: mov r12, r14
    r12 = v9747;

    // 0x1806fb2eb: sub r10, rax
    r10 = v9863;

    // 0x1806fb2ee: sub r10, rdx
    r10 = t62;

    // 0x1806fb2f1: sub r10, r11
    r10 = v9884;

    // 0x1806fb2f9: mov r13, qword ptr [rbp - 0x68]
    r13 = v4677;

    // 0x1806fb2fd: mov rdi, r13
    rdi = v9904;

    // 0x1806fb303: sub rdi, rax
    rdi = v9908;

    // 0x1806fb306: sub rdi, rdx
    rdi = t62;

    // 0x1806fb309: sub rdi, r11
    rdi = v9923;

    // 0x1806fb30c: sub rdi, r10
    rdi = v9931;

    // 0x1806fb313: sub r8, rdx
    r8 = t63;

    // 0x1806fb316: sub r8, r10
    r8 = v9951;

    // 0x1806fb319: sub rsi, rax
    rsi = v9872;

    // 0x1806fb31c: sub rsi, rdx
    rsi = t62;

    // 0x1806fb31f: sub rsi, r11
    rsi = v9975;

    // 0x1806fb322: add r11, rax
    r11 = v9791;

    // 0x1806fb325: add r11, rdx
    r11 = v9840;

    // 0x1806fb328: sub rsi, r10
    rsi = v9983;

    // 0x1806fb32b: add r11, r10
    r11 = v9999;

    // 0x1806fb32e: mov rax, r8
    rax = v9959;

    // 0x1806fb331: sub rax, rdi
    rax = v10023;

    // 0x1806fb334: sub rsi, rdi
    rsi = v10007;

    // 0x1806fb337: add r11, rdi
    r11 = v10015;

    // 0x1806fb33a: mov r8, qword ptr [rbp - 0x10]
    r8 = v7759;

    // 0x1806fb342: sub rsi, rax
    rsi = v10033;

    // 0x1806fb345: add r11, rax
    r11 = v10041;

    // 0x1806fb348: mov r14, qword ptr [rbp - 0x18]
    r14 = v8163;

    // 0x1806fb350: add r11, rsi
    r11 = v10063;

    // 0x1806fb382: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3114;

    // 0x1806fb390: mov r15, qword ptr [rbp - 0x118]
    r15 = v7408;

    // 0x1806fb397: imul rax, r15
    rax = v10125;

    // 0x1806fb3cb: add rdi, qword ptr [rbp - 0xe8]
    rdi = t64;

    // 0x1806fb3d2: imul rsi, rbx
    rsi = v10155;

    // 0x1806fb3d6: sub rdi, rax
    rdi = t65;

    // 0x1806fb3d9: sub rdi, rsi
    rdi = t66;

    // 0x1806fb3dc: mov rcx, rdi
    rcx = v10193;

    // 0x1806fb3e9: add rdi, rcx
    rdi = t67;

    // 0x1806fb3ff: or r14, r8
    r14 = v10049;

    // 0x1806fb402: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7584;

    // 0x1806fb406: or rsi, r14
    rsi = v10239;

    // 0x1806fb40d: add rdx, rdi
    rdx = v10231;

    // 0x1806fb421: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3008;

    // 0x1806fb428: imul rax, rdx
    rax = t68;

    // 0x1806fb430: add rax, rdx
    rax = v10280;

    // 0x1806fb444: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3021;

    // 0x1806fb44b: imul rax, rdx
    rax = t69;

    // 0x1806fb453: add rax, rdx
    rax = v10311;

    // 0x1806fb460: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v3047;

    // 0x1806fb467: sub r11, rdi
    r11 = v10333;

    // 0x1806fb46f: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3034;

    // 0x1806fb476: sbb rdx, r8
    rdx = v10345;

    // 0x1806fb492: mov r10, qword ptr [rbp - 0x88]
    r10 = v3259;

    // 0x1806fb49e: mov eax, dword ptr [rbp - 0xa8]
    rax = t70;

    // 0x1806fb4a4: and eax, dword ptr [rbp - 0xac]
    rax = t71;

    // 0x1806fb4aa: mov rbx, r10
    rbx = v10377;

    // 0x1806fb4ad: mov r10d, dword ptr [rbp - 0xa4]
    r10 = t72;

    // 0x1806fb4c4: mov rax, qword ptr [rbp - 0x58]
    rax = v6831;

    // 0x1806fb4d0: mov r10, rdx
    r10 = v10462;

    // 0x1806fb4d3: mov rbx, rax
    rbx = v10455;

    // 0x1806fb4d9: add rdx, r10
    rdx = v10466;

    // 0x1806fb4dc: add rax, rdi
    rax = v10331;

    // 0x1806fb4f0: mov rax, r13
    rax = v9904;

    // 0x1806fb4f3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9269;

    // 0x1806fb4fd: mov rdi, qword ptr [rbp - 0x180]
    rdi = v5518;

    // 0x1806fb504: mov r12, qword ptr [rbp - 0x20]
    r12 = v8311;

    // 0x1806fb508: or rdi, r12
    rdi = v10533;

    // 0x1806fb50b: imul rdi, rax
    rdi = v10525;

    // 0x1806fb50f: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v3060;

    // 0x1806fb520: add rdx, rdi
    rdx = v10544;

    // 0x1806fb53b: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4425;

    // 0x1806fb55c: add rax, rdi
    rax = v10603;

    // 0x1806fb575: add r11, qword ptr [rbp - 0x1d8]
    r11 = v2980;

    // 0x1806fb57c: add rdx, r15
    rdx = v10627;

    // 0x1806fb57f: add r11, r15
    r11 = v10641;

    // 0x1806fb582: mov r10, qword ptr [rbp - 0x48]
    r10 = v4202;

    // 0x1806fb58a: add rax, rdx
    rax = v10667;

    // 0x1806fb58d: sub r11, rdx
    r11 = v10657;

    // 0x1806fb594: add r11, rax
    r11 = v10671;

    // 0x1806fb5a8: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3086;

    // 0x1806fb5af: sub rdx, rsi
    rdx = v10714;

    // 0x1806fb5b7: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3073;

    // 0x1806fb5be: sbb rax, rdi
    rax = v10726;

    // 0x1806fb5c5: mov r8, rax
    r8 = v10736;

    // 0x1806fb5c8: mov rax, rbx
    rax = v10468;

    // 0x1806fb5ce: add rdx, r8
    rdx = v10740;

    // 0x1806fb5d1: add rax, rsi
    rax = v10712;

    // 0x1806fb5f3: imul rax, r10
    rax = v10797;

    // 0x1806fb5f7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7608;

    // 0x1806fb610: mov rcx, qword ptr [rbp - 0x100]
    rcx = v8072;

    // 0x1806fb617: sub rcx, rax
    rcx = t73;

    // 0x1806fb61a: sub rcx, rdx
    rcx = v10835;

    // 0x1806fb627: add rsi, rcx
    rsi = t74;

    // 0x1806fb636: add rax, rdx
    rax = v10865;

    // 0x1806fb646: add rdx, rsi
    rdx = v10883;

    // 0x1806fb650: mov rax, qword ptr [rbp - 0x70]
    rax = v5503;

    // 0x1806fb65c: or rax, r10
    rax = v10665;

    // 0x1806fb669: imul rdx, rax
    rdx = v10930;

    // 0x1806fb67e: imul rsi, rax
    rsi = v10944;

    // 0x1806fb694: sub rsi, rax
    rsi = v10946;

    // 0x1806fb6a8: add rax, rdx
    rax = v10936;

    // 0x1806fb6ab: add rax, rdi
    rax = v10986;

    // 0x1806fb6bf: mov r12, r9
    r12 = v9440;

    // 0x1806fb6c9: pop rbp
    rbp = v2057;

    // 0x18169be12: mov rbp, rsp
    rbp = v11035;

    // 0x18169be1c: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x18169be24: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18169be30: mov rdx, qword ptr [r12 + 0x198]
    rdx = v10891;

    // 0x18169be92: add rbx, rcx
    rbx = v11170;

    // 0x18169beca: mov rsi, r10
    rsi = v11057;

    // 0x18169becd: xor rsi, rax
    rsi = t75;

    // 0x18169bed0: imul rsi, rax
    rsi = t76;

    // 0x18169bed4: mov rcx, rsi
    rcx = v11252;

    // 0x18169bed7: shr rcx, 0x3c
    rcx = t77;

    // 0x18169bedb: mov r11, rsi
    r11 = v11252;

    // 0x18169bede: shr r11, 0x20
    r11 = t78;

    // 0x18169bee2: shr r11, cl
    r11 = t79;

    // 0x18169beef: mov r8, r10
    r8 = v11057;

    // 0x18169bef2: xor r8, rdi
    r8 = t80;

    // 0x18169bef5: imul r8, rdi
    r8 = t81;

    // 0x18169bef9: mov rcx, r8
    rcx = v11292;

    // 0x18169befc: shr rcx, 0x3c
    rcx = t82;

    // 0x18169bf00: mov r9, r8
    r9 = v11292;

    // 0x18169bf03: shr r9, 0x20
    r9 = t83;

    // 0x18169bf07: shr r9, cl
    r9 = t84;

    // 0x18169bf0a: xor r11, rsi
    r11 = t85;

    // 0x18169bf0d: imul r11, rax
    r11 = t86;

    // 0x18169bf11: xor r9, r8
    r9 = t87;

    // 0x18169bf14: imul r9, rdi
    r9 = t88;

    // 0x18169bf18: xor r9, r11
    r9 = t89;

    // 0x18169bf25: xor rsi, r9
    rsi = t90;

    // 0x18169bf36: mov rdi, r10
    rdi = v11057;

    // 0x18169bf39: xor rdi, rax
    rdi = t91;

    // 0x18169bf3c: imul rdi, rax
    rdi = t92;

    // 0x18169bf40: mov rcx, rdi
    rcx = v11381;

    // 0x18169bf43: shr rcx, 0x3c
    rcx = t93;

    // 0x18169bf47: mov r8, rdi
    r8 = v11381;

    // 0x18169bf4a: shr r8, 0x20
    r8 = t94;

    // 0x18169bf4e: shr r8, cl
    r8 = t95;

    // 0x18169bf51: xor r8, rdi
    r8 = t96;

    // 0x18169bf54: imul r8, rax
    r8 = t97;

    // 0x18169bf5c: xor r8, r11
    r8 = t98;

    // 0x18169bf69: xor rcx, r8
    rcx = t99;

    // 0x18169bf6e: or rcx, rsi
    rcx = t100;

    // 0x18169bf71: sete al
    rax = t101;

    // 0x18169bf7e: mov rdi, r10
    rdi = v11057;

    // 0x18169bf81: xor rdi, rsi
    rdi = t102;

    // 0x18169bf84: imul rdi, rsi
    rdi = t103;

    // 0x18169bf88: mov rcx, rdi
    rcx = v11475;

    // 0x18169bf8b: shr rcx, 0x3c
    rcx = t104;

    // 0x18169bf8f: mov r8, rdi
    r8 = v11475;

    // 0x18169bf92: shr r8, 0x20
    r8 = t105;

    // 0x18169bf96: shr r8, cl
    r8 = t106;

    // 0x18169bf99: xor r8, rdi
    r8 = t107;

    // 0x18169bf9c: imul r8, rsi
    r8 = t108;

    // 0x18169bfa0: xor r8, r11
    r8 = t109;

    // 0x18169bfb0: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18169bfbe: sete r11b
    r11 = t110;

    // 0x18169bfc2: and r11d, eax
    r11 = t111;

    // 0x18169bfd6: mov rsi, rcx
    rsi = v11532;

    // 0x18169bfd9: mov r10, rcx
    r10 = v11532;

    // 0x18169bfdc: xor rsi, rax
    rsi = t112;

    // 0x18169bfdf: imul rsi, rax
    rsi = t113;

    // 0x18169bfe3: mov rcx, rsi
    rcx = v11570;

    // 0x18169bfe6: shr rcx, 0x3c
    rcx = t114;

    // 0x18169bfea: mov r14, rsi
    r14 = v11570;

    // 0x18169bfed: shr r14, 0x20
    r14 = t115;

    // 0x18169bff1: shr r14, cl
    r14 = t116;

    // 0x18169bffe: mov r8, r10
    r8 = v11561;

    // 0x18169c001: xor r8, rdi
    r8 = t117;

    // 0x18169c004: imul r8, rdi
    r8 = t118;

    // 0x18169c008: mov rcx, r8
    rcx = v11610;

    // 0x18169c00b: shr rcx, 0x3c
    rcx = t119;

    // 0x18169c00f: mov r9, r8
    r9 = v11610;

    // 0x18169c012: shr r9, 0x20
    r9 = t120;

    // 0x18169c016: shr r9, cl
    r9 = t121;

    // 0x18169c019: xor r14, rsi
    r14 = t122;

    // 0x18169c01c: imul r14, rax
    r14 = t123;

    // 0x18169c020: xor r9, r8
    r9 = t124;

    // 0x18169c023: imul r9, rdi
    r9 = t125;

    // 0x18169c027: xor r9, r14
    r9 = t126;

    // 0x18169c034: xor rax, r9
    rax = t127;

    // 0x18169c037: mov r15, rax
    r15 = v11670;

    // 0x18169c04b: mov rsi, r10
    rsi = v11561;

    // 0x18169c04e: xor rsi, rax
    rsi = t128;

    // 0x18169c051: imul rsi, rax
    rsi = t129;

    // 0x18169c055: mov rcx, rsi
    rcx = v11701;

    // 0x18169c058: shr rcx, 0x3c
    rcx = t130;

    // 0x18169c05c: mov rdi, rsi
    rdi = v11701;

    // 0x18169c05f: shr rdi, 0x20
    rdi = t131;

    // 0x18169c063: shr rdi, cl
    rdi = t132;

    // 0x18169c066: xor rdi, rsi
    rdi = t133;

    // 0x18169c069: imul rdi, rax
    rdi = t134;

    // 0x18169c074: xor rdi, r14
    rdi = t135;

    // 0x18169c081: xor rax, rdi
    rax = t136;

    // 0x18169c084: mov r13, rax
    r13 = v11761;

    // 0x18169c095: mov rdi, r10
    rdi = v11561;

    // 0x18169c09f: xor rdi, rax
    rdi = t137;

    // 0x18169c0a2: imul rdi, rax
    rdi = t138;

    // 0x18169c0a6: mov rcx, rdi
    rcx = v11803;

    // 0x18169c0a9: shr rcx, 0x3c
    rcx = t139;

    // 0x18169c0ad: mov rsi, rdi
    rsi = v11803;

    // 0x18169c0b0: shr rsi, 0x20
    rsi = t140;

    // 0x18169c0b4: shr rsi, cl
    rsi = t141;

    // 0x18169c0b7: xor rsi, rdi
    rsi = t142;

    // 0x18169c0ba: imul rsi, rax
    rsi = t143;

    // 0x18169c0be: xor rsi, r14
    rsi = t144;

    // 0x18169c0c1: mov rax, qword ptr [r12 + 0x170]
    rax = v10578;

    // 0x18169c0d3: mov r8, rax
    r8 = v11850;

    // 0x18169c0d6: mov r9, rax
    r9 = v11850;

    // 0x18169c0d9: xor r8, rdi
    r8 = v11852;

    // 0x18169c0e0: mov rcx, r8
    rcx = v11865;

    // 0x18169c0e7: mov rax, r8
    rax = v11865;

    // 0x18169c0fb: xor rdx, rsi
    rdx = t145;

    // 0x18169c116: mov rdi, r9
    rdi = v11856;

    // 0x18169c119: xor rdi, rsi
    rdi = v11925;

    // 0x18169c120: mov rcx, rdi
    rcx = v11936;

    // 0x18169c127: mov r8, rdi
    r8 = v11936;

    // 0x18169c13b: mov r14, r8
    r14 = v11972;

    // 0x18169c148: mov rdi, r9
    rdi = v11856;

    // 0x18169c152: xor rdi, rsi
    rdi = v11985;

    // 0x18169c159: mov rcx, rdi
    rcx = v12007;

    // 0x18169c160: mov r8, rdi
    r8 = v12007;

    // 0x18169c1a5: mov rdi, r9
    rdi = v11856;

    // 0x18169c1a8: xor rdi, rsi
    rdi = v12092;

    // 0x18169c1af: mov rcx, rdi
    rcx = v12103;

    // 0x18169c1b6: mov r8, rdi
    r8 = v12103;

    // 0x18169c1c7: mov r9, qword ptr [rbp - 0x30]
    r9 = v11228;

    // 0x18169c1f2: or rdx, r13
    rdx = t146;

    // 0x18169c1f5: or rdx, r15
    rdx = t147;

    // 0x18169c1f8: setne al
    rax = t148;

    // 0x18169c1fb: or al, byte ptr [rbp - 1]
    rax = t149;

    // 0x18169c1fe: movzx eax, al
    rax = t150;

    // 0x18169c208: or rax, rcx
    rax = v12218;

    // 0x18169c215: imul rcx, rax
    rcx = t151;

    // 0x18169c223: add rax, rcx
    rax = t152;

    // 0x18169c22d: imul rax, qword ptr [r12 + 0xf8]
    rax = t153;

    // 0x18169c247: imul rax, r11
    rax = t154;

    // 0x18169c24b: add rax, qword ptr [r12 + 0x50]
    rax = t155;

    // 0x18169c257: mov rax, qword ptr [r12]
    rax = v9442;

    // 0x18169c262: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18169c26e: mov rax, qword ptr [r12 + 0x38]
    rax = v9129;

    // 0x18169c27a: mov rax, qword ptr [r12 + 0x78]
    rax = v9207;

    // 0x18169c286: mov rax, qword ptr [r12 + 0x80]
    rax = v9728;

    // 0x18169c295: mov rax, qword ptr [r12 + 0xc8]
    rax = v10077;

    // 0x18169c2a4: mov rax, qword ptr [r12 + 0xf0]
    rax = v10259;

    // 0x18169c2b3: mov rax, qword ptr [r12 + 0x120]
    rax = v10290;

    // 0x18169c2c2: mov rax, qword ptr [r12 + 0x138]
    rax = v10321;

    // 0x18169c2d1: mov rax, qword ptr [r12 + 0x178]
    rax = v10691;

    // 0x18169c2f8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11072;

    // 0x18169c2ff: mov r8, qword ptr [rbp - 0x28]
    r8 = v11129;

    // 0x18169c303: mov rcx, r8
    rcx = v12459;

    // 0x18169c31b: mov r13, qword ptr [rbp - 0x48]
    r13 = v11059;

    // 0x18169c322: add rax, rdx
    rax = v12487;

    // 0x18169c34d: mov r11, rdi
    r11 = v12450;

    // 0x18169c350: mov rax, r8
    rax = v12459;

    // 0x18169c36d: imul rdx, r15
    rdx = v12552;

    // 0x18169c381: mov r10, qword ptr [rdx + rcx]
    r10 = v4354;

    // 0x18169c38f: mov rsi, r10
    rsi = v12593;

    // 0x18169c392: xor rsi, rdx
    rsi = v12595;

    // 0x18169c399: mov rcx, rsi
    rcx = v12606;

    // 0x18169c3a0: mov rdi, rsi
    rdi = v12606;

    // 0x18169c3b1: mov r8, rdi
    r8 = v12642;

    // 0x18169c3be: mov rdi, r10
    rdi = v12593;

    // 0x18169c3c1: xor rdi, rsi
    rdi = v12648;

    // 0x18169c3c8: mov rcx, rdi
    rcx = v12659;

    // 0x18169c3cf: mov rdx, rdi
    rdx = v12659;

    // 0x18169c3d6: shr rdx, cl
    rdx = v12674;

    // 0x18169c3e3: mov r9, r8
    r9 = v12646;

    // 0x18169c3f0: mov rdi, r10
    rdi = v12593;

    // 0x18169c3f3: xor rdi, rsi
    rdi = v12708;

    // 0x18169c3fa: mov rcx, rdi
    rcx = v12719;

    // 0x18169c401: mov r8, rdi
    r8 = v12719;

    // 0x18169c422: mov rbx, r9
    rbx = v12706;

    // 0x18169c440: mov r14, r11
    r14 = v12538;

    // 0x18169c467: or r9, rcx
    r9 = v12750;

    // 0x18169c478: mov r9, r10
    r9 = v12593;

    // 0x18169c47b: xor r9, r8
    r9 = v12866;

    // 0x18169c482: mov rcx, r9
    rcx = v12877;

    // 0x18169c489: mov r11, r9
    r11 = v12877;

    // 0x18169c4bf: imul rcx, r8
    rcx = v12956;

    // 0x18169c4ca: imul rsi, r15
    rsi = v12970;

    // 0x18169c4fc: mov r12, r10
    r12 = v12593;

    // 0x18169c52f: mov rcx, r10
    rcx = v12593;

    // 0x18169c532: mov r9, r10
    r9 = v12593;

    // 0x18169c53d: mov rdi, rcx
    rdi = v13142;

    // 0x18169c54c: mov r10, qword ptr [rcx + rdx]
    r10 = v4354;

    // 0x18169c579: mov rax, r10
    rax = v13161;

    // 0x18169c58d: mov r8, r10
    r8 = v13161;

    // 0x18169c619: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12593;

    // 0x18169c661: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v13048;

    // 0x18169c6b0: or r9, rsi
    r9 = v13766;

    // 0x18169c6c7: or r9, rax
    r9 = v13782;

    // 0x18169c6d4: mov rdx, r9
    rdx = v13798;

    // 0x18169c6d7: xor rdx, rax
    rdx = v13805;

    // 0x18169c6de: mov rcx, rdx
    rcx = v13816;

    // 0x18169c6e5: mov rdi, rdx
    rdi = v13816;

    // 0x18169c70a: mov rsi, r9
    rsi = v13798;

    // 0x18169c70d: xor rsi, rdx
    rsi = v13870;

    // 0x18169c714: mov rcx, rsi
    rcx = v13881;

    // 0x18169c71b: mov rax, rsi
    rax = v13881;

    // 0x18169c746: mov rdi, r9
    rdi = v13798;

    // 0x18169c749: xor rdi, rdx
    rdi = v13937;

    // 0x18169c750: mov rcx, rdi
    rcx = v13948;

    // 0x18169c757: mov r10, rdi
    r10 = v13948;

    // 0x18169c782: xor r9, rdx
    r9 = v14004;

    // 0x18169c789: mov rcx, r9
    rcx = v14013;

    // 0x18169c790: mov rdi, r9
    rdi = v14013;

    // 0x18169c7d8: mov r9, qword ptr [rbp - 0x70]
    r9 = v12938;

    // 0x18169c7ee: mov r12, qword ptr [rbp - 0x20]
    r12 = v13008;

    // 0x18169c7f5: mov rdx, rcx
    rdx = v14163;

    // 0x18169c7f8: mov r8, qword ptr [rbp - 0x48]
    r8 = v11059;

    // 0x18169c809: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11114;

    // 0x18169c811: sub rcx, rdx
    rcx = v14199;

    // 0x18169c814: mov rax, r12
    rax = v14161;

    // 0x18169c81a: add rax, rdx
    rax = v14223;

    // 0x18169c81d: mov r10, qword ptr [rbp - 0x30]
    r10 = v11228;

    // 0x18169c825: add rax, rcx
    rax = v14231;

    // 0x18169c836: mov rbx, qword ptr [rbp - 0x38]
    rbx = v11072;

    // 0x18169c83d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12821;

    // 0x18169c86e: imul rcx, r9
    rcx = v14287;

    // 0x18169c872: mov r12, r9
    r12 = v14146;

    // 0x18169c88c: sub rax, rsi
    rax = v14349;

    // 0x18169c89f: add rdx, rsi
    rdx = v14375;

    // 0x18169c8b0: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11057;

    // 0x18169c8b4: xor rsi, rax
    rsi = t156;

    // 0x18169c8b7: imul rsi, rax
    rsi = t157;

    // 0x18169c8bb: mov rcx, rsi
    rcx = v14406;

    // 0x18169c8be: shr rcx, 0x3c
    rcx = t158;

    // 0x18169c8c2: mov r8, rsi
    r8 = v14406;

    // 0x18169c8c5: shr r8, 0x20
    r8 = t159;

    // 0x18169c8c9: shr r8, cl
    r8 = t160;

    // 0x18169c8cc: add rdx, rdi
    rdx = v14383;

    // 0x18169c8cf: xor r8, rsi
    r8 = t161;

    // 0x18169c8d2: imul r8, rax
    r8 = t162;

    // 0x18169c8d6: xor r8, qword ptr [rbp - 0x60]
    r8 = t163;

    // 0x18169c8da: mov r14, r8
    r14 = v14454;

    // 0x18169c8ee: mov r10, qword ptr [rbp - 0xa0]
    r10 = v12409;

    // 0x18169c8f5: mov rdi, r10
    rdi = v14476;

    // 0x18169c8f8: xor rdi, rsi
    rdi = t164;

    // 0x18169c8fb: imul rdi, rsi
    rdi = t165;

    // 0x18169c8ff: mov rcx, rdi
    rcx = v14487;

    // 0x18169c902: shr rcx, 0x3c
    rcx = t166;

    // 0x18169c906: mov rax, rdi
    rax = v14487;

    // 0x18169c909: shr rax, 0x20
    rax = t167;

    // 0x18169c90d: shr rax, cl
    rax = t168;

    // 0x18169c91a: mov r9, r10
    r9 = v14476;

    // 0x18169c91d: mov r11, r10
    r11 = v14476;

    // 0x18169c920: xor r9, r8
    r9 = t169;

    // 0x18169c923: imul r9, r8
    r9 = t170;

    // 0x18169c927: mov rcx, r9
    rcx = v14529;

    // 0x18169c92a: shr rcx, 0x3c
    rcx = t171;

    // 0x18169c92e: mov r10, r9
    r10 = v14529;

    // 0x18169c931: shr r10, 0x20
    r10 = t172;

    // 0x18169c935: shr r10, cl
    r10 = t173;

    // 0x18169c938: xor rax, rdi
    rax = t174;

    // 0x18169c93b: imul rax, rsi
    rax = t175;

    // 0x18169c93f: xor r10, r9
    r10 = t176;

    // 0x18169c942: imul r10, r8
    r10 = t177;

    // 0x18169c946: xor r10, rax
    r10 = t178;

    // 0x18169c953: xor rsi, r10
    rsi = t179;

    // 0x18169c960: mov r10, r11
    r10 = v14520;

    // 0x18169c963: mov r8, r11
    r8 = v14520;

    // 0x18169c966: xor r8, rdi
    r8 = t180;

    // 0x18169c969: imul r8, rdi
    r8 = t181;

    // 0x18169c96d: mov rcx, r8
    rcx = v14609;

    // 0x18169c970: shr rcx, 0x3c
    rcx = t182;

    // 0x18169c974: mov r9, r8
    r9 = v14609;

    // 0x18169c977: shr r9, 0x20
    r9 = t183;

    // 0x18169c97b: shr r9, cl
    r9 = t184;

    // 0x18169c97e: xor r9, r8
    r9 = t185;

    // 0x18169c981: imul r9, rdi
    r9 = t186;

    // 0x18169c985: xor r9, rax
    r9 = t187;

    // 0x18169c992: xor r11, r9
    r11 = t188;

    // 0x18169c99f: mov r8, r10
    r8 = v14598;

    // 0x18169c9a2: xor r8, rdi
    r8 = t189;

    // 0x18169c9a5: imul r8, rdi
    r8 = t190;

    // 0x18169c9a9: mov rcx, r8
    rcx = v14676;

    // 0x18169c9ac: shr rcx, 0x3c
    rcx = t191;

    // 0x18169c9b0: mov r9, r8
    r9 = v14676;

    // 0x18169c9b3: shr r9, 0x20
    r9 = t192;

    // 0x18169c9b7: shr r9, cl
    r9 = t193;

    // 0x18169c9ba: or r11, rsi
    r11 = t194;

    // 0x18169c9bd: xor r9, r8
    r9 = t195;

    // 0x18169c9c0: imul r9, rdi
    r9 = t196;

    // 0x18169c9c4: xor r9, rax
    r9 = t197;

    // 0x18169c9d1: xor rax, r9
    rax = t198;

    // 0x18169c9de: add r15, r14
    r15 = t199;

    // 0x18169c9e1: mov r13, qword ptr [rbp - 0xa8]
    r13 = v11539;

    // 0x18169c9e8: imul r15, r13
    r15 = t200;

    // 0x18169c9f6: sub r14, r15
    r14 = t201;

    // 0x18169c9fb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11114;

    // 0x18169ca01: mov rdi, rsi
    rdi = v14769;

    // 0x18169ca08: or rax, r11
    rax = t202;

    // 0x18169ca0b: setne al
    rax = t203;

    // 0x18169ca20: mov r8, rax
    r8 = v14825;

    // 0x18169ca31: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12593;

    // 0x18169ca35: xor rsi, rax
    rsi = v14845;

    // 0x18169ca3c: mov rcx, rsi
    rcx = v14856;

    // 0x18169ca43: mov r10, rsi
    r10 = v14856;

    // 0x18169ca5c: mov rax, r8
    rax = v14832;

    // 0x18169ca5f: or rax, rdi
    rax = v14776;

    // 0x18169ca6a: lea r8, [r15 + r14]
    r8 = v14751;

    // 0x18169ca6e: mov rax, r10
    rax = v14896;

    // 0x18169ca71: sub rax, r8
    rax = t204;

    // 0x18169ca7e: add rsi, rax
    rsi = t205;

    // 0x18169ca8f: sub rax, r8
    rax = t206;

    // 0x18169ca92: sub rax, rsi
    rax = v14966;

    // 0x18169ca95: mov r10, qword ptr [rbp - 0x50]
    r10 = v11761;

    // 0x18169ca99: or r10, qword ptr [rbp - 0xf8]
    r10 = t207;

    // 0x18169caa0: mov rcx, rbx
    rcx = v14266;

    // 0x18169caa6: mov r12, qword ptr [rbp - 0x30]
    r12 = v11228;

    // 0x18169cabb: or r10, qword ptr [rbp - 0x100]
    r10 = t208;

    // 0x18169cacc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v14245;

    // 0x18169cad8: sete r9b
    r9 = t209;

    // 0x18169cae6: mov r10, qword ptr [rbp - 0xd8]
    r10 = v11561;

    // 0x18169caed: xor r10, rdi
    r10 = t210;

    // 0x18169caf0: imul r10, rdi
    r10 = t211;

    // 0x18169caf4: mov rcx, r10
    rcx = v15070;

    // 0x18169caf7: shr rcx, 0x3c
    rcx = t212;

    // 0x18169cafb: mov r11, r10
    r11 = v15070;

    // 0x18169cafe: shr r11, 0x20
    r11 = t213;

    // 0x18169cb02: shr r11, cl
    r11 = t214;

    // 0x18169cb16: mov r12, r9
    r12 = v15103;

    // 0x18169cb1d: xor r11, r10
    r11 = t215;

    // 0x18169cb20: imul r11, rdi
    r11 = t216;

    // 0x18169cb24: xor r11, qword ptr [rbp - 0x98]
    r11 = t217;

    // 0x18169cb32: mov r9, r11
    r9 = v15134;

    // 0x18169cb35: sub r9, r8
    r9 = t218;

    // 0x18169cb38: sub r9, rsi
    r9 = v15154;

    // 0x18169cb3b: sub r9, rax
    r9 = v15162;

    // 0x18169cb48: mov r11, qword ptr [rbp - 0x120]
    r11 = v11856;

    // 0x18169cb4f: xor r11, r10
    r11 = v15178;

    // 0x18169cb56: mov rcx, r11
    rcx = v15189;

    // 0x18169cb5d: mov rdi, r11
    rdi = v15189;

    // 0x18169cb71: add rcx, r9
    rcx = t219;

    // 0x18169cb89: mov r9, rdi
    r9 = v15239;

    // 0x18169cb8c: sub r9, r8
    r9 = t220;

    // 0x18169cb93: sub r9, rsi
    r9 = v15259;

    // 0x18169cb96: sub r9, rax
    r9 = v15271;

    // 0x18169cb99: sub r9, rcx
    r9 = v15279;

    // 0x18169cba6: add rdi, r9
    rdi = t221;

    // 0x18169cba9: add r15, qword ptr [rbp - 0xe8]
    r15 = t222;

    // 0x18169cbb0: add r15, r14
    r15 = v15305;

    // 0x18169cbb3: add r15, rsi
    r15 = v15313;

    // 0x18169cbb6: add r15, rax
    r15 = v15321;

    // 0x18169cbb9: add r15, rcx
    r15 = v15329;

    // 0x18169cbc6: add rax, r15
    rax = t223;

    // 0x18169cbc9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12175;

    // 0x18169cbd4: add rax, rdi
    rax = v15347;

    // 0x18169cbde: mov rsi, qword ptr [rbp - 0x128]
    rsi = v12218;

    // 0x18169cbe5: and sil, bl
    rsi = t224;

    // 0x18169cbe8: mov r11, qword ptr [rbp - 0xe0]
    r11 = v12318;

    // 0x18169cbef: sub r11, rdx
    r11 = v15396;

    // 0x18169cbf2: movzx eax, sil
    rax = t225;

    // 0x18169cbf6: or rax, rcx
    rax = v15408;

    // 0x18169cbfd: imul r11, rax
    r11 = t226;

    // 0x18169cc01: add r11, rdx
    r11 = v15428;

    // 0x18169cc04: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v12331;

    // 0x18169cc0b: sub rcx, rdx
    rcx = v15440;

    // 0x18169cc0e: mov r15, rcx
    r15 = v15442;

    // 0x18169cc11: imul r15, r13
    r15 = t227;

    // 0x18169cc15: mov rax, qword ptr [rbp - 0x18]
    rax = v15044;

    // 0x18169cc63: mov r9, r8
    r9 = v15552;

    // 0x18169cc6a: or r10, r9
    r10 = v15562;

    // 0x18169ccad: lea rsi, [r15 + rdx]
    rsi = v15452;

    // 0x18169ccb1: sub r10, rsi
    r10 = t228;

    // 0x18169ccb4: add r10, r8
    r10 = v15673;

    // 0x18169ccbc: mov rax, qword ptr [rbp - 0x10]
    rax = v12593;

    // 0x18169ccfc: mov r13, r9
    r13 = v15776;

    // 0x18169cd03: or rbx, r13
    rbx = v15786;

    // 0x18169cd06: mov rax, qword ptr [rbp - 0xc0]
    rax = v13048;

    // 0x18169cd20: mov r9, qword ptr [rbp - 0xb0]
    r9 = v11020;

    // 0x18169cd27: mov r14, qword ptr [rbp - 0x30]
    r14 = v15361;

    // 0x18169cd32: mov r14, r9
    r14 = v15836;

    // 0x18169cd35: seta r11b
    r11 = t229;

    // 0x18169cd53: sub rbx, rsi
    rbx = t228;

    // 0x18169cd56: add rbx, rax
    rbx = v15914;

    // 0x18169cd63: imul rax, qword ptr [rbp - 0xc8]
    rax = t230;

    // 0x18169cd6b: sub rbx, r10
    rbx = v15922;

    // 0x18169cd73: sub rax, rsi
    rax = t231;

    // 0x18169cd76: sub rax, r10
    rax = v15948;

    // 0x18169cd79: sub rax, rbx
    rax = v15956;

    // 0x18169cd7c: mov r12, qword ptr [rbp - 0x70]
    r12 = v14798;

    // 0x18169cd8e: mov r11, qword ptr [rbp - 0x38]
    r11 = v11072;

    // 0x18169cd95: sub rdi, rsi
    rdi = t232;

    // 0x18169cd98: sub rdi, r10
    rdi = v15989;

    // 0x18169cd9b: sub rdi, rbx
    rdi = v15997;

    // 0x18169cd9e: sub rdi, rax
    rdi = v16005;

    // 0x18169cdab: add r8, rdi
    r8 = t233;

    // 0x18169cdae: add rsi, r10
    rsi = v15671;

    // 0x18169cdb1: add r10, r15
    r10 = v15452;

    // 0x18169cdb4: sub rcx, r10
    rcx = t234;

    // 0x18169cdb7: add rsi, rbx
    rsi = v16031;

    // 0x18169cdba: sub rcx, rbx
    rcx = v16047;

    // 0x18169cdbd: add rsi, rax
    rsi = v16055;

    // 0x18169cdc0: sub rcx, rax
    rcx = v16063;

    // 0x18169cdc3: mov r13, qword ptr [rbp - 0x50]
    r13 = v15009;

    // 0x18169cdcb: add rsi, r8
    rsi = v16071;

    // 0x18169cdce: sub rcx, r8
    rcx = v16079;

    // 0x18169cdd1: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v12175;

    // 0x18169cdd8: or rbx, qword ptr [rbp - 0x28]
    rbx = v15103;

    // 0x18169cde0: add rcx, rsi
    rcx = v16093;

    // 0x18169cde3: mov r10, r14
    r10 = v15862;

    // 0x18169cdf4: mov r14, r11
    r14 = v15980;

    // 0x18169cdfa: mov rdi, qword ptr [rbp - 0x130]
    rdi = v12344;

    // 0x18169ce01: sub rdi, rax
    rdi = t235;

    // 0x18169ce0e: add rdi, rcx
    rdi = t236;

    // 0x18169ce11: mov rsi, rdi
    rsi = v16166;

    // 0x18169ce14: mov r8, rdi
    r8 = v16166;

    // 0x18169ce17: mov r11, qword ptr [rbp - 0xa8]
    r11 = v11539;

    // 0x18169ce1e: imul rsi, r11
    rsi = t237;

    // 0x18169ce22: add rax, rsi
    rax = t238;

    // 0x18169ce25: sub rdx, rax
    rdx = t239;

    // 0x18169ce28: add rdx, rcx
    rdx = t240;

    // 0x18169ce30: add rsi, rdx
    rsi = v16180;

    // 0x18169ce33: sub r8, rsi
    r8 = t241;

    // 0x18169ce43: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11059;

    // 0x18169ce47: sub rsi, rax
    rsi = t242;

    // 0x18169ce4a: add rsi, rcx
    rsi = t243;

    // 0x18169ce4d: mov rcx, r12
    rcx = v15972;

    // 0x18169ce50: mov r15, r12
    r15 = v15972;

    // 0x18169ce57: sub rsi, rcx
    rsi = v16247;

    // 0x18169ce5a: sub rsi, rdx
    rsi = v16263;

    // 0x18169ce5d: mov rdi, rsi
    rdi = v16271;

    // 0x18169ce6a: add rsi, rdi
    rsi = t244;

    // 0x18169ce6d: add rdx, rax
    rdx = v16184;

    // 0x18169ce70: sub r8, rcx
    r8 = v16220;

    // 0x18169ce73: add rdx, rcx
    rdx = v16291;

    // 0x18169ce7a: sub r8, rsi
    r8 = v16299;

    // 0x18169ce7d: add rdx, rsi
    rdx = v16307;

    // 0x18169ce8a: add rax, rdx
    rax = t245;

    // 0x18169ce91: add rax, r8
    rax = v16337;

    // 0x18169ce98: mov r9, qword ptr [rbp - 0x118]
    r9 = v13547;

    // 0x18169ceab: mov r8, qword ptr [rbp - 0x138]
    r8 = v12357;

    // 0x18169ceb2: mov rax, r8
    rax = v16387;

    // 0x18169ceb5: mov r14, qword ptr [rbp - 0x18]
    r14 = v15044;

    // 0x18169ceb9: sub rax, r14
    rax = v16389;

    // 0x18169cebc: mov rcx, rax
    rcx = v16393;

    // 0x18169cebf: imul rcx, r11
    rcx = t246;

    // 0x18169cecc: mov r10, qword ptr [rbp - 0x110]
    r10 = v13653;

    // 0x18169ced7: mov rdi, rsi
    rdi = v16426;

    // 0x18169cede: or r9, rdi
    r9 = v16380;

    // 0x18169ceee: mov r11b, byte ptr [rbp - 0x78]
    r11 = t247;

    // 0x18169cf09: lea rdx, [rcx + r14]
    rdx = v16403;

    // 0x18169cf0d: sub r9, rdx
    r9 = t248;

    // 0x18169cf10: add r9, rsi
    r9 = v16490;

    // 0x18169cf13: mov rsi, r10
    rsi = v16424;

    // 0x18169cf1a: mov r10, qword ptr [rbp - 0x108]
    r10 = v13568;

    // 0x18169cf21: or r10, rsi
    r10 = v16508;

    // 0x18169cf2f: sub r10, rdx
    r10 = t249;

    // 0x18169cf32: add r10, rsi
    r10 = v16540;

    // 0x18169cf3f: imul rsi, r8
    rsi = t250;

    // 0x18169cf43: mov r14, qword ptr [rbp - 0x58]
    r14 = v14769;

    // 0x18169cf4b: sub r10, r9
    r10 = v16548;

    // 0x18169cf4e: mov r12, qword ptr [rbp - 0x60]
    r12 = v14825;

    // 0x18169cf56: sub rsi, rdx
    rsi = t251;

    // 0x18169cf59: sub rsi, r9
    rsi = v16582;

    // 0x18169cf5c: sub rsi, r10
    rsi = v16590;

    // 0x18169cf6d: mov r11, qword ptr [rbp - 0x38]
    r11 = v11072;

    // 0x18169cf74: sub rdi, rdx
    rdi = t252;

    // 0x18169cf77: sub rdi, r9
    rdi = v16621;

    // 0x18169cf7a: sub rdi, r10
    rdi = v16629;

    // 0x18169cf7d: sub rdi, rsi
    rdi = v16637;

    // 0x18169cf8a: add r8, rdi
    r8 = t253;

    // 0x18169cf8d: add rdx, r9
    rdx = v16488;

    // 0x18169cf90: add r9, rcx
    r9 = v16403;

    // 0x18169cf93: sub rax, r9
    rax = t254;

    // 0x18169cf96: add rdx, r10
    rdx = v16663;

    // 0x18169cf99: sub rax, r10
    rax = v16679;

    // 0x18169cf9c: add rdx, rsi
    rdx = v16687;

    // 0x18169cf9f: sub rax, rsi
    rax = v16695;

    // 0x18169cfa6: add rdx, r8
    rdx = v16703;

    // 0x18169cfa9: sub rax, r8
    rax = v16711;

    // 0x18169cfb0: add rax, rdx
    rax = v16723;

    // 0x18169cfb3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11020;

    // 0x18169cfc1: mov rax, qword ptr [rbp - 0x68]
    rax = v11057;

    // 0x18169cfc5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12409;

    // 0x18169cfcc: sub rax, rcx
    rax = t255;

    // 0x18169cfcf: imul rax, qword ptr [rbp - 0x20]
    rax = t256;

    // 0x18169cfd4: add rax, rcx
    rax = t257;

    // 0x18169cfeb: mov rdx, rax
    rdx = v16801;

    // 0x18169cff8: mov rax, r11
    rax = v16612;

    // 0x18169d004: mov rax, qword ptr [rbp - 0x140]
    rax = v12370;

    // 0x18169d00b: mov rsi, rdx
    rsi = v16808;

    // 0x18169d012: sub rax, rdx
    rax = t258;

    // 0x18169d01f: lea r10, [rax + r9]
    r10 = t259;

    // 0x18169d023: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11539;

    // 0x18169d02a: imul r10, r8
    r10 = t260;

    // 0x18169d034: mov rdi, qword ptr [rbp - 0x18]
    rdi = v15044;

    // 0x18169d03b: sub r9, r10
    r9 = t261;

    // 0x18169d03e: mov rdx, r9
    rdx = v16891;

    // 0x18169d041: sub rdx, rsi
    rdx = t262;

    // 0x18169d044: add rdi, rdx
    rdi = v16901;

    // 0x18169d047: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12593;

    // 0x18169d052: add rsi, rdx
    rsi = v16901;

    // 0x18169d055: sub rsi, rdi
    rsi = v16930;

    // 0x18169d058: mov rcx, rdi
    rcx = v16926;

    // 0x18169d063: add r9, rax
    r9 = t263;

    // 0x18169d070: imul r15, r8
    r15 = t264;

    // 0x18169d07e: add rdx, r15
    rdx = t265;

    // 0x18169d081: mov rsi, qword ptr [rbp - 0x40]
    rsi = v14916;

    // 0x18169d089: mov r13, qword ptr [rbp - 0x70]
    r13 = v14798;

    // 0x18169d08d: or rsi, r13
    rsi = v16993;

    // 0x18169d090: mov rdi, rsi
    rdi = v16995;

    // 0x18169d093: mov r11, qword ptr [rbp - 0x148]
    r11 = v12383;

    // 0x18169d0ba: add r12, r8
    r12 = v17012;

    // 0x18169d0bd: mov r8, qword ptr [rbp - 0xd0]
    r8 = v12422;

    // 0x18169d0e8: add r8, r14
    r8 = v17049;

    // 0x18169d0eb: mov r14, qword ptr [rbp - 0x50]
    r14 = v15009;

    // 0x18169d0ef: or rbx, r14
    rbx = v17067;

    // 0x18169d0fa: or rbx, r13
    rbx = v16993;

    // 0x18169d0fd: mov rax, rcx
    rax = v16946;

    // 0x18169d100: sub r9, rcx
    r9 = v16963;

    // 0x18169d103: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16948;

    // 0x18169d107: sub r9, rcx
    r9 = v17093;

    // 0x18169d10e: add r10, qword ptr [rbp - 0x48]
    r10 = t266;

    // 0x18169d112: add r10, rax
    r10 = v17115;

    // 0x18169d115: add r10, rcx
    r10 = v17123;

    // 0x18169d122: add rax, r10
    rax = t267;

    // 0x18169d125: add rax, r9
    rax = v17141;

    // 0x18169d128: mov r10, qword ptr [rbp - 0xb0]
    r10 = v11020;

    // 0x18169d152: add r9, rax
    r9 = v17172;

    // 0x18169d155: add r12, r9
    r12 = v17182;

    // 0x18169d15f: mov rax, qword ptr [rbp - 0x158]
    rax = v12265;

    // 0x18169d16d: mov r12, r10
    r12 = v17157;

    // 0x18169d170: mov rbx, qword ptr [rbp - 0x150]
    rbx = v12396;

    // 0x18169d177: mov rcx, qword ptr [rbp - 0x68]
    rcx = v16814;

    // 0x18169d17b: sub rcx, rbx
    rcx = t268;

    // 0x18169d188: add rax, rcx
    rax = t269;

    // 0x18169d195: mov r11, qword ptr [rbp - 0xd8]
    r11 = v11561;

    // 0x18169d19c: mov r9, r11
    r9 = v17248;

    // 0x18169d19f: xor r9, rsi
    r9 = t270;

    // 0x18169d1a2: imul r9, rsi
    r9 = t271;

    // 0x18169d1a6: mov rcx, r9
    rcx = v17259;

    // 0x18169d1a9: shr rcx, 0x3c
    rcx = t272;

    // 0x18169d1ad: mov r10, r9
    r10 = v17259;

    // 0x18169d1b0: shr r10, 0x20
    r10 = t273;

    // 0x18169d1b4: shr r10, cl
    r10 = t274;

    // 0x18169d1b7: xor r10, r9
    r10 = t275;

    // 0x18169d1ba: imul r10, rsi
    r10 = t276;

    // 0x18169d1c8: mov r9, r11
    r9 = v17248;

    // 0x18169d1cb: xor r9, rsi
    r9 = t277;

    // 0x18169d1ce: imul r9, rsi
    r9 = t278;

    // 0x18169d1d2: mov rcx, r9
    rcx = v17310;

    // 0x18169d1d5: mov r11, r9
    r11 = v17310;

    // 0x18169d1d8: shr rcx, 0x3c
    rcx = t279;

    // 0x18169d1dc: shr r9, 0x20
    r9 = t280;

    // 0x18169d1e0: shr r9, cl
    r9 = t281;

    // 0x18169d1e3: xor r9, r11
    r9 = t282;

    // 0x18169d1e6: imul r9, rsi
    r9 = t283;

    // 0x18169d1ea: xor r9, r10
    r9 = t284;

    // 0x18169d1f7: xor rcx, r9
    rcx = t285;

    // 0x18169d204: imul rsi, rcx
    rsi = t286;

    // 0x18169d20c: mov r9, rbx
    r9 = v17224;

    // 0x18169d20f: sub rsi, rbx
    rsi = t287;

    // 0x18169d212: sub rsi, rax
    rsi = v17378;

    // 0x18169d21f: add rcx, rsi
    rcx = t288;

    // 0x18169d222: mov r10, qword ptr [rbp - 0x28]
    r10 = v15103;

    // 0x18169d22a: add rcx, rax
    rcx = v17372;

    // 0x18169d22d: add r9, rcx
    r9 = v17376;

    // 0x18169d233: mov r11, qword ptr [rbp - 0xb8]
    r11 = v12175;

    // 0x18169d23e: add rcx, r9
    rcx = v17418;

    // 0x18169d249: mov rax, qword ptr [rbp - 0xe0]
    rax = v12318;

    // 0x18169d250: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12409;

    // 0x18169d257: sub rcx, rax
    rcx = t289;

    // 0x18169d25a: imul rcx, qword ptr [rbp - 0x20]
    rcx = t290;

    // 0x18169d25f: add rcx, rax
    rcx = t291;

    // 0x18169d28b: add rcx, rax
    rcx = v17496;

    // 0x18169d28e: add r8, rcx
    r8 = v17506;

    // 0x18169d299: mov rdi, qword ptr [rbp - 0x90]
    rdi = v14454;

    // 0x18169d2a0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14896;

    // 0x18169d2a4: sub rcx, rdi
    rcx = t292;

    // 0x18169d2b1: add rax, rcx
    rax = t293;

    // 0x18169d2b8: lea rcx, [rdi + rax]
    rcx = v17533;

    // 0x18169d2bc: mov r8, qword ptr [rbp - 0x98]
    r8 = v15134;

    // 0x18169d2c3: sub r8, rcx
    r8 = t294;

    // 0x18169d2d0: add rsi, r8
    rsi = t295;

    // 0x18169d2d3: mov r9, qword ptr [rbp - 0x88]
    r9 = v15239;

    // 0x18169d2da: sub r9, rcx
    r9 = t296;

    // 0x18169d2e1: sub r9, rsi
    r9 = v17583;

    // 0x18169d2ee: add rcx, r9
    rcx = t297;

    // 0x18169d2f1: add rdi, qword ptr [rbp - 0xe8]
    rdi = t298;

    // 0x18169d2f8: add rdi, rax
    rdi = v17613;

    // 0x18169d2fb: add rdi, rsi
    rdi = v17621;

    // 0x18169d308: add rax, rdi
    rax = t299;

    // 0x18169d30f: add rax, rcx
    rax = v17639;

    // 0x18169d31a: sub r15, rdx
    r15 = v16973;

    // 0x18169d327: add rax, r15
    rax = t300;

    // 0x18169d32e: sub r15, rax
    r15 = v17670;

    // 0x18169d33b: add rcx, r15
    rcx = t301;

    // 0x18169d342: sub r15, rcx
    r15 = v17692;

    // 0x18169d34f: add rsi, r15
    rsi = t302;

    // 0x18169d356: sub r15, rsi
    r15 = v17714;

    // 0x18169d363: add rdi, r15
    rdi = t303;

    // 0x18169d36a: add rdx, qword ptr [rbp - 0x160]
    rdx = v12286;

    // 0x18169d371: add rdx, rax
    rdx = v17758;

    // 0x18169d374: add rdx, rcx
    rdx = v17766;

    // 0x18169d377: add rdx, rsi
    rdx = v17774;

    // 0x18169d37a: add rdx, rdi
    rdx = v17782;

    // 0x18169d387: add rax, rdx
    rax = t304;

    // 0x18169d38a: add rax, qword ptr [rbp - 0x30]
    rax = t305;

    // 0x18169d395: pop rbp
    rbp = v11030;

    // 0x1803efb5d: mov rsp, r12
    rsp = v17222;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v15432;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16122;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16349;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16743;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v16780;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v17149;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v17190;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v17209;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v17440;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v17475;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10578;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v17514;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18019c84d: mov r12, r8
    r12 = v17848;

    // 0x18019c850: mov edi, ecx
    rdi = t306;

    // 0x18019c859: shl r12, 0x2a
    r12 = t307;

    // 0x18019c85d: or r12, rdx
    r12 = t308;

    // 0x18019c86a: mov rdx, r12
    rdx = v18045;

    // 0x18019c86d: imul rdx, rax
    rdx = t309;

    // 0x18019c871: mov rsi, rdx
    rsi = v18056;

    // 0x18019c874: shr rsi, 0x20
    rsi = t310;

    // 0x18019c878: mov rcx, rdx
    rcx = v18056;

    // 0x18019c87b: shr rcx, 0x3c
    rcx = t311;

    // 0x18019c87f: shr rsi, cl
    rsi = t312;

    // 0x18019c882: xor rsi, rdx
    rsi = t313;

    // 0x18019c885: imul rsi, rax
    rsi = t314;

    // 0x18019c889: xor rsi, r12
    rsi = t315;

    // 0x18019c88c: mov ecx, esi
    rcx = t316;

    // 0x18019c88e: shl ecx, 5
    rcx = t317;

    // 0x18019c891: sub ecx, esi
    rcx = t318;

    // 0x18019c893: sub ecx, esi
    rcx = t319;

    // 0x18019c895: xor cl, 0x57
    rcx = t320;

    // 0x18019c898: mov eax, edi
    rax = t306;

    // 0x18019c89a: shr eax, cl
    rax = t321;

    // 0x18019c8a5: imul edx, esi, 0x14781104
    rdx = t322;

    // 0x18019c8ab: xor edx, 0x4142be84
    rdx = t323;

    // 0x18019c8b1: imul r8d, esi, 0x2f3e9400
    r8 = t324;

    // 0x18019c8b8: xor r8d, 0xe4feb404
    r8 = t325;

    // 0x18019c8bf: and r8d, eax
    r8 = t326;

    // 0x18019c8c2: mov r9d, eax
    r9 = t321;

    // 0x18019c8c5: and r9d, edx
    r9 = t327;

    // 0x18019c8c8: imul ecx, esi, -0x42
    rcx = t328;

    // 0x18019c8cb: xor cl, 0xf4
    rcx = t329;

    // 0x18019c8ce: mov r10d, edi
    r10 = t306;

    // 0x18019c8d1: shr r10d, cl
    r10 = t330;

    // 0x18019c8d4: imul r11d, esi, 0xaf7c6fc3
    r11 = t331;

    // 0x18019c8db: xor r11d, 0x157fa9f3
    r11 = t332;

    // 0x18019c8e2: imul eax, esi, 0x124bd7cd
    rax = t333;

    // 0x18019c8e8: xor eax, 0x78204004
    rax = t334;

    // 0x18019c8ed: mov ebx, edi
    rbx = t306;

    // 0x18019c8ef: mov ecx, eax
    rcx = t334;

    // 0x18019c8f1: shr ebx, cl
    rbx = t335;

    // 0x18019c8f3: and r11d, r10d
    r11 = t336;

    // 0x18019c8f6: or r11d, r9d
    r11 = t337;

    // 0x18019c8f9: imul ecx, esi, 0x136707fe
    rcx = t338;

    // 0x18019c8ff: xor ecx, 0x4da8ed2e
    rcx = t339;

    // 0x18019c905: and ecx, ebx
    rcx = t340;

    // 0x18019c907: or r8d, ecx
    r8 = t341;

    // 0x18019c90a: imul r14d, esi, 0xbf1f52f6
    r14 = t342;

    // 0x18019c911: xor r14d, 0x43951ce6
    r14 = t343;

    // 0x18019c918: and r14d, edi
    r14 = t344;

    // 0x18019c91b: imul ecx, esi, 0x6d
    rcx = t345;

    // 0x18019c91e: not cl
    rcx = t346;

    // 0x18019c920: mov r9d, r14d
    r9 = t344;

    // 0x18019c923: shr r9d, cl
    r9 = t347;

    // 0x18019c92b: or r8d, r11d
    r8 = t348;

    // 0x18019c92e: imul ecx, esi, 0x7c
    rcx = t349;

    // 0x18019c931: xor cl, 0xd2
    rcx = t350;

    // 0x18019c934: shr r14d, cl
    r14 = t351;

    // 0x18019c937: or r14d, r8d
    r14 = t352;

    // 0x18019c93a: xor r14d, edx
    r14 = t353;

    // 0x18019c93d: imul ecx, esi, 0x52a6c610
    rcx = t354;

    // 0x18019c943: xor ecx, 0xb4584c90
    rcx = t355;

    // 0x18019c96e: imul eax, esi, 0xe967ec14
    rax = t356;

    // 0x18019c974: xor eax, 0x3f19a874
    rax = t357;

    // 0x18019c979: or r14d, eax
    r14 = t358;

    // 0x18019c9ae: movabs rdi, 0xcf33f9fb56559535
    rdi = 0xcf33f9fb56559535;

    // 0x18019c9d6: imul rax, rsi
    rax = t359;

    // 0x18019c9e1: neg rax
    rax = t360;

    // 0x18019c9e4: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019c9f2: imul rax, rsi
    rax = t361;

    // 0x18019c9fd: neg rax
    rax = t362;

    // 0x18019ca00: mov rbp, qword ptr [rdx + rax]
    rbp = 0x0;

    // 0x18019ca04: imul r9, rsi
    r9 = t363;

    // 0x18019ca14: mov rdx, r9
    rdx = v18490;

    // 0x18019ca17: neg rdx
    rdx = t364;

    // 0x18019ca1a: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x18019ca28: imul rax, rsi
    rax = t365;

    // 0x18019ca36: xor r15, r12
    r15 = t366;

    // 0x18019ca39: xor r15, rax
    r15 = t367;

    // 0x18019ca3c: imul r8, rsi
    r8 = t368;

    // 0x18019ca4c: sub rax, r8
    rax = t369;

    // 0x18019ca4f: mov r8, r15
    r8 = v18534;

    // 0x18019ca52: call rax
    rsp = 0x7fff001fef08;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t370;
    *(uint8_t*)0x7fff001fee4e = t371;
    *(uint8_t*)0x7fff001fee4d = t372;
    *(uint8_t*)0x7fff001fee4c = t373;
    *(uint8_t*)0x7fff001fee4b = t374;
    *(uint8_t*)0x7fff001fee4a = t375;
    *(uint8_t*)0x7fff001fee49 = t376;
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
    *(uint8_t*)0x7fff001fee7f = t377;
    *(uint8_t*)0x7fff001fee7e = t378;
    *(uint8_t*)0x7fff001fee7d = t379;
    *(uint8_t*)0x7fff001fee7c = t380;
    *(uint8_t*)0x7fff001fee7b = t381;
    *(uint8_t*)0x7fff001fee7a = t382;
    *(uint8_t*)0x7fff001fee79 = t383;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t384;
    *(uint8_t*)0x7fff001fee26 = t385;
    *(uint8_t*)0x7fff001fee25 = t386;
    *(uint8_t*)0x7fff001fee24 = t387;
    *(uint8_t*)0x7fff001fee23 = t388;
    *(uint8_t*)0x7fff001fee22 = t389;
    *(uint8_t*)0x7fff001fee21 = t390;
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
    *(uint8_t*)0x7fff001feebf = t391;
    *(uint8_t*)0x7fff001feebe = t392;
    *(uint8_t*)0x7fff001feebd = t393;
    *(uint8_t*)0x7fff001feebc = t394;
    *(uint8_t*)0x7fff001feebb = t395;
    *(uint8_t*)0x7fff001feeba = t396;
    *(uint8_t*)0x7fff001feeb9 = t397;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t398;
    *(uint8_t*)0x7fff001feec6 = t399;
    *(uint8_t*)0x7fff001feec5 = t400;
    *(uint8_t*)0x7fff001feec4 = t401;
    *(uint8_t*)0x7fff001feec3 = t402;
    *(uint8_t*)0x7fff001feec2 = t403;
    *(uint8_t*)0x7fff001feec1 = t404;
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
    *(uint8_t*)0x7fff001feee7 = t405;
    *(uint8_t*)0x7fff001feee6 = t406;
    *(uint8_t*)0x7fff001feee5 = t407;
    *(uint8_t*)0x7fff001feee4 = t408;
    *(uint8_t*)0x7fff001feee3 = t409;
    *(uint8_t*)0x7fff001feee2 = t410;
    *(uint8_t*)0x7fff001feee1 = t411;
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
    *(uint8_t*)0x7fff001feeff = t412;
    *(uint8_t*)0x7fff001feefe = t413;
    *(uint8_t*)0x7fff001feefd = t414;
    *(uint8_t*)0x7fff001feefc = t415;
    *(uint8_t*)0x7fff001feefb = t416;
    *(uint8_t*)0x7fff001feefa = t417;
    *(uint8_t*)0x7fff001feef9 = t418;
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
    *(uint8_t*)0x7fff001fef0f = t419;
    *(uint8_t*)0x7fff001fef0e = t420;
    *(uint8_t*)0x7fff001fef0d = t421;
    *(uint8_t*)0x7fff001fef0c = t422;
    *(uint8_t*)0x7fff001fef0b = t423;
    *(uint8_t*)0x7fff001fef0a = t424;
    *(uint8_t*)0x7fff001fef09 = t425;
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
    *(uint8_t*)0x7fff001fef37 = t426;
    *(uint8_t*)0x7fff001fef36 = t427;
    *(uint8_t*)0x7fff001fef35 = t428;
    *(uint8_t*)0x7fff001fef34 = t429;
    *(uint8_t*)0x7fff001fef33 = t430;
    *(uint8_t*)0x7fff001fef32 = t431;
    *(uint8_t*)0x7fff001fef31 = t432;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t433;
    *(uint8_t*)0x7fff001fef66 = t434;
    *(uint8_t*)0x7fff001fef65 = t435;
    *(uint8_t*)0x7fff001fef64 = t436;
    *(uint8_t*)0x7fff001fef63 = t437;
    *(uint8_t*)0x7fff001fef62 = t438;
    *(uint8_t*)0x7fff001fef61 = t439;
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
    *(uint8_t*)0x7fff001fef7f = t440;
    *(uint8_t*)0x7fff001fef7e = t441;
    *(uint8_t*)0x7fff001fef7d = t442;
    *(uint8_t*)0x7fff001fef7c = t443;
    *(uint8_t*)0x7fff001fef7b = t444;
    *(uint8_t*)0x7fff001fef7a = t445;
    *(uint8_t*)0x7fff001fef79 = t446;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t447;
    *(uint8_t*)0x7fff001fefbe = t448;
    *(uint8_t*)0x7fff001fefbd = t449;
    *(uint8_t*)0x7fff001fefbc = t450;
    *(uint8_t*)0x7fff001fefbb = t451;
    *(uint8_t*)0x7fff001fefba = t452;
    *(uint8_t*)0x7fff001fefb9 = t453;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040bcf8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18100236c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18100237d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806f9db9: push rbp
    *(uint8_t*)0x7fff001fee37 = t447;
    *(uint8_t*)0x7fff001fee36 = t448;
    *(uint8_t*)0x7fff001fee35 = t449;
    *(uint8_t*)0x7fff001fee34 = t450;
    *(uint8_t*)0x7fff001fee33 = t451;
    *(uint8_t*)0x7fff001fee32 = t452;
    *(uint8_t*)0x7fff001fee31 = t453;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806f9dc8: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1806f9dd4: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t454;
    *(uint8_t*)0x7fff001fecae = t455;
    *(uint8_t*)0x7fff001fecad = t456;
    *(uint8_t*)0x7fff001fecac = t457;
    *(uint8_t*)0x7fff001fecab = t458;
    *(uint8_t*)0x7fff001fecaa = t459;
    *(uint8_t*)0x7fff001feca9 = t460;
    *(uint64_t*)0x7fff001feca8 = v2805;

    // 0x1806f9de0: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x1;
    *(uint8_t*)0x7fff001fec43 = 0x7f;
    *(uint8_t*)0x7fff001fec42 = 0xff;
    *(uint8_t*)0x7fff001fec41 = 0xb6;
    *(uint64_t*)0x7fff001fec40 = v2818;

    // 0x1806f9dec: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t461;
    *(uint8_t*)0x7fff001feca6 = t462;
    *(uint8_t*)0x7fff001feca5 = t463;
    *(uint8_t*)0x7fff001feca4 = t464;
    *(uint8_t*)0x7fff001feca3 = t465;
    *(uint8_t*)0x7fff001feca2 = t466;
    *(uint8_t*)0x7fff001feca1 = t467;
    *(uint64_t*)0x7fff001feca0 = v2831;

    // 0x1806f9dfb: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t468;
    *(uint8_t*)0x7fff001fec96 = t469;
    *(uint8_t*)0x7fff001fec95 = t470;
    *(uint8_t*)0x7fff001fec94 = t471;
    *(uint8_t*)0x7fff001fec93 = t472;
    *(uint8_t*)0x7fff001fec92 = t473;
    *(uint8_t*)0x7fff001fec91 = t474;
    *(uint64_t*)0x7fff001fec90 = v2844;

    // 0x1806f9e29: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf0ee52d47d420ad3;

    // 0x1806f9e3c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf0ee52d47d420ad4;

    // 0x1806f9e7a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t475;
    *(uint8_t*)0x7fff001fed4e = t476;
    *(uint8_t*)0x7fff001fed4d = t477;
    *(uint8_t*)0x7fff001fed4c = t478;
    *(uint8_t*)0x7fff001fed4b = t479;
    *(uint8_t*)0x7fff001fed4a = t480;
    *(uint8_t*)0x7fff001fed49 = t481;
    *(uint64_t*)0x7fff001fed48 = v2944;

    // 0x1806f9e8e: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x1806f9e9e: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t482;
    *(uint8_t*)0x7fff001fec5e = t483;
    *(uint8_t*)0x7fff001fec5d = t484;
    *(uint8_t*)0x7fff001fec5c = t485;
    *(uint8_t*)0x7fff001fec5b = t486;
    *(uint8_t*)0x7fff001fec5a = t487;
    *(uint8_t*)0x7fff001fec59 = t488;
    *(uint64_t*)0x7fff001fec58 = v2980;

    // 0x1806f9ead: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t489;
    *(uint8_t*)0x7fff001fec8e = t490;
    *(uint8_t*)0x7fff001fec8d = t491;
    *(uint8_t*)0x7fff001fec8c = t492;
    *(uint8_t*)0x7fff001fec8b = t493;
    *(uint8_t*)0x7fff001fec8a = t494;
    *(uint8_t*)0x7fff001fec89 = t495;
    *(uint64_t*)0x7fff001fec88 = v2995;

    // 0x1806f9ebc: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t496;
    *(uint8_t*)0x7fff001fec86 = t497;
    *(uint8_t*)0x7fff001fec85 = t498;
    *(uint8_t*)0x7fff001fec84 = t499;
    *(uint8_t*)0x7fff001fec83 = t500;
    *(uint8_t*)0x7fff001fec82 = t501;
    *(uint8_t*)0x7fff001fec81 = t502;
    *(uint64_t*)0x7fff001fec80 = v3008;

    // 0x1806f9ecb: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t503;
    *(uint8_t*)0x7fff001fec7e = t504;
    *(uint8_t*)0x7fff001fec7d = t505;
    *(uint8_t*)0x7fff001fec7c = t506;
    *(uint8_t*)0x7fff001fec7b = t507;
    *(uint8_t*)0x7fff001fec7a = t508;
    *(uint8_t*)0x7fff001fec79 = t509;
    *(uint64_t*)0x7fff001fec78 = v3021;

    // 0x1806f9eda: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3034;

    // 0x1806f9ee9: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3047;

    // 0x1806f9ef8: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3060;

    // 0x1806f9f07: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3073;

    // 0x1806f9f16: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3086;

    // 0x1806f9f68: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3158;

    // 0x1806f9ff0: movdqu xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x1806fa02a: movdqu xmmword ptr [r9 + rdi], xmm1
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x1806fa04a: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x0;
    *(uint8_t*)0x7fff001ff344 = 0x0;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x0;
    *(uint8_t*)0x7fff001ff341 = 0x0;
    *(uint64_t*)0x7fff001ff340 = v3391;

    // 0x1806fa06e: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3259;

    // 0x1806fa0a3: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff34f = 0x0;
    *(uint8_t*)0x7fff001ff34e = 0x0;
    *(uint8_t*)0x7fff001ff34d = 0x0;
    *(uint8_t*)0x7fff001ff34c = 0x0;
    *(uint8_t*)0x7fff001ff34b = 0x0;
    *(uint8_t*)0x7fff001ff34a = 0x0;
    *(uint8_t*)0x7fff001ff349 = 0x0;
    *(uint64_t*)0x7fff001ff348 = v3481;

    // 0x1806fa0c8: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3114;

    // 0x1806fa0ef: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3573;

    // 0x1806fa128: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3642;

    // 0x1806fa1ea: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3569;

    // 0x1806fa22c: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1806fa233: cmp r11, rdx
    *(bytes<0>*)<sym> = v3957;

    // 0x1806fa2db: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4202;

    // 0x1806fa2f9: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4237;

    // 0x1806fa306: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x1806fa33f: mov byte ptr [rcx + r12], r10b
    *(uint8_t*)0x7fff001ff330 = 0x0;

    // 0x1806fa350: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4121;

    // 0x1806fa363: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4354;

    // 0x1806fa36f: mov dword ptr [rbp - 0xc4], eax
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x1806fa3a8: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4425;

    // 0x1806fa3cb: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4467;

    // 0x1806fa3da: mov dword ptr [rbp - 0xbc], ecx
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x1806fa3e5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4498;

    // 0x1806fa426: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4584;

    // 0x1806fa44f: cmp ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa462: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4655;

    // 0x1806fa502: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa52b: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa547: mov qword ptr [rbp - 0x140], r11
    *(uint64_t*)0x7fff001fecf0 = v5044;

    // 0x1806fa54e: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v5026;

    // 0x1806fa55c: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v5075;

    // 0x1806fa56e: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v5103;

    // 0x1806fa57f: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5135;

    // 0x1806fa586: cmp rcx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa58f: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v5163;

    // 0x1806fa69c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5503;

    // 0x1806fa6a7: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5518;

    // 0x1806fa6b2: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v5536;

    // 0x1806fa6de: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfe000008;

    // 0x1806fa6e3: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1806fa706: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4677;

    // 0x1806fa70e: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x1806fa734: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v5739;

    // 0x1806fa73c: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v5758;

    // 0x1806fa74b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5781;

    // 0x1806fa761: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5811;

    // 0x1806fa76f: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1806fa776: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1806fa785: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa79c: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa7b4: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v5951;

    // 0x1806fa7cb: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1806fa7d5: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v5949;

    // 0x1806fa7e3: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa7f6: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa7ff: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa812: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa835: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa849: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa85e: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v6249;

    // 0x1806fa86c: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v6272;

    // 0x1806fa87b: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v6293;

    // 0x1806fa884: cmp dword ptr [rbp - 0x50], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa89b: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v6330;

    // 0x1806fa8a2: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v6340;

    // 0x1806fa8ad: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1806fa8b5: cmp dword ptr [rbp - 0x58], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa8bd: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fa8ca: mov dword ptr [rbp - 0xb4], edx
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x1806fa8d5: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v6444;

    // 0x1806fa9ff: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6831;

    // 0x1806faa9c: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v7001;

    // 0x1806fab64: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7240;

    // 0x1806fabec: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v7408;

    // 0x1806fabfb: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v7215;

    // 0x1806fac68: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7558;

    // 0x1806fac6f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7571;

    // 0x1806fac76: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7584;

    // 0x1806fac84: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7608;

    // 0x1806fad00: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7759;

    // 0x1806fad17: cmp rbx, rcx
    *(bytes<0>*)<sym> = t510;

    // 0x1806fad1d: mov r11d, edx
    *(bytes<0>*)<sym> = t511;

    // 0x1806fad20: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed84 = t512;
    *(uint32_t*)0x7fff001fed84 = t511;

    // 0x1806fad64: cmp rbx, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x1806fad6a: mov r14d, edx
    *(bytes<0>*)<sym> = t514;

    // 0x1806fad6d: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = t514;

    // 0x1806fadb8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x1806fadcb: mov dword ptr [rbp - 0xa4], r11d
    *(uint8_t*)0x7fff001fed8c = t516;
    *(uint32_t*)0x7fff001fed8c = t517;

    // 0x1806fae09: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t518;
    *(uint8_t*)0x7fff001fed36 = t519;
    *(uint8_t*)0x7fff001fed35 = t520;
    *(uint8_t*)0x7fff001fed34 = t521;
    *(uint8_t*)0x7fff001fed33 = t522;
    *(uint8_t*)0x7fff001fed32 = t523;
    *(uint8_t*)0x7fff001fed31 = t524;
    *(uint64_t*)0x7fff001fed30 = v8072;

    // 0x1806fae49: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8163;

    // 0x1806fae54: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8185;

    // 0x1806fae7a: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1806fae8d: cmp rdi, rsi
    *(bytes<0>*)<sym> = v8235;

    // 0x1806fae9c: test r9, r9
    *(bytes<0>*)<sym> = v7385;

    // 0x1806faea9: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v8311;

    // 0x1806faec9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1806faed2: cmp rax, rdi
    *(bytes<0>*)<sym> = v8340;

    // 0x1806faf46: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v8052;

    // 0x1806faf56: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806faf5f: cmp edx, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806faf82: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806faf9c: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fafe9: cmp dword ptr [rbp - 0xb0], esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806faff6: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806fb01c: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fb033: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fb10d: cmp rax, qword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = v9237;

    // 0x1806fb126: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v9269;

    // 0x1806fb197: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x27;

    // 0x1806fb1b2: cmp edi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806fb1c3: mov qword ptr [r9], rdi
    *(uint64_t*)0x7fff001fee40 = v9442;

    // 0x1806fb1c6: mov qword ptr [r9 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t525;
    *(uint8_t*)0x7fff001fee7e = t526;
    *(uint8_t*)0x7fff001fee7d = t527;
    *(uint8_t*)0x7fff001fee7c = t528;
    *(uint8_t*)0x7fff001fee7b = t529;
    *(uint8_t*)0x7fff001fee7a = t530;
    *(uint8_t*)0x7fff001fee79 = t531;
    *(uint64_t*)0x7fff001fee78 = v9129;

    // 0x1806fb1d4: mov qword ptr [r9 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t532;
    *(uint8_t*)0x7fff001feebe = t533;
    *(uint8_t*)0x7fff001feebd = t534;
    *(uint8_t*)0x7fff001feebc = t535;
    *(uint8_t*)0x7fff001feebb = t536;
    *(uint8_t*)0x7fff001feeba = t537;
    *(uint8_t*)0x7fff001feeb9 = t538;
    *(uint64_t*)0x7fff001feeb8 = v9207;

    // 0x1806fb27a: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t539;
    *(uint8_t*)0x7fff001feec6 = t540;
    *(uint8_t*)0x7fff001feec5 = t541;
    *(uint8_t*)0x7fff001feec4 = t542;
    *(uint8_t*)0x7fff001feec3 = t543;
    *(uint8_t*)0x7fff001feec2 = t544;
    *(uint8_t*)0x7fff001feec1 = t545;
    *(uint64_t*)0x7fff001feec0 = v9728;

    // 0x1806fb353: mov qword ptr [r9 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t546;
    *(uint8_t*)0x7fff001fef0e = t547;
    *(uint8_t*)0x7fff001fef0d = t548;
    *(uint8_t*)0x7fff001fef0c = t549;
    *(uint8_t*)0x7fff001fef0b = t550;
    *(uint8_t*)0x7fff001fef0a = t551;
    *(uint8_t*)0x7fff001fef09 = t552;
    *(uint64_t*)0x7fff001fef08 = v10077;

    // 0x1806fb410: mov qword ptr [r9 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v10259;

    // 0x1806fb433: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t553;
    *(uint8_t*)0x7fff001fef66 = t554;
    *(uint8_t*)0x7fff001fef65 = t555;
    *(uint8_t*)0x7fff001fef64 = t556;
    *(uint8_t*)0x7fff001fef63 = t557;
    *(uint8_t*)0x7fff001fef62 = t558;
    *(uint8_t*)0x7fff001fef61 = t559;
    *(uint64_t*)0x7fff001fef60 = v10290;

    // 0x1806fb479: mov qword ptr [r9 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t560;
    *(uint8_t*)0x7fff001fef7e = t561;
    *(uint8_t*)0x7fff001fef7d = t562;
    *(uint8_t*)0x7fff001fef7c = t563;
    *(uint8_t*)0x7fff001fef7b = t564;
    *(uint8_t*)0x7fff001fef7a = t565;
    *(uint8_t*)0x7fff001fef79 = t566;
    *(uint64_t*)0x7fff001fef78 = v10321;

    // 0x1806fb49e: mov eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t514;

    // 0x1806fb4a4: and eax, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t567;

    // 0x1806fb4ad: mov r10d, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t517;

    // 0x1806fb4e2: mov qword ptr [r9 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v10491;

    // 0x1806fb4e9: mov qword ptr [r9 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10483;

    // 0x1806fb526: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10578;

    // 0x1806fb597: mov qword ptr [r9 + 0x178], r11
    *(uint64_t*)0x7fff001fefb8 = v10691;

    // 0x1806fb5d7: mov qword ptr [r9 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v10765;

    // 0x1806fb5de: mov qword ptr [r9 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v10757;

    // 0x1806fb649: mov qword ptr [r9 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10891;

    // 0x18169be11: push rbp
    *(uint8_t*)0x7fff001fee37 = t568;
    *(uint8_t*)0x7fff001fee36 = t569;
    *(uint8_t*)0x7fff001fee35 = t570;
    *(uint8_t*)0x7fff001fee34 = t571;
    *(uint8_t*)0x7fff001fee33 = t572;
    *(uint8_t*)0x7fff001fee32 = t573;
    *(uint8_t*)0x7fff001fee31 = t574;
    *(uint64_t*)0x7fff001fee30 = v11030;

    // 0x18169be2c: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v11059;

    // 0x18169be4f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdc193f9d7c11ad73;

    // 0x18169be62: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdc193f9d7c11ad74;

    // 0x18169be69: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v11114;

    // 0x18169be77: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11129;

    // 0x18169be9f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v11072;

    // 0x18169bea3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcefa547a212cb97d;

    // 0x18169bea6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18169beb6: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcefa547a212cb97e;

    // 0x18169bebc: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11228;

    // 0x18169bf32: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t575;
    *(uint8_t*)0x7fff001fedce = t576;
    *(uint8_t*)0x7fff001fedcd = t577;
    *(uint8_t*)0x7fff001fedcc = t578;
    *(uint8_t*)0x7fff001fedcb = t579;
    *(uint8_t*)0x7fff001fedca = t580;
    *(uint8_t*)0x7fff001fedc9 = t581;
    *(uint64_t*)0x7fff001fedc8 = v11057;

    // 0x18169bf58: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t582;
    *(uint8_t*)0x7fff001fedd6 = t583;
    *(uint8_t*)0x7fff001fedd5 = t584;
    *(uint8_t*)0x7fff001fedd4 = t585;
    *(uint8_t*)0x7fff001fedd3 = t586;
    *(uint8_t*)0x7fff001fedd2 = t587;
    *(uint8_t*)0x7fff001fedd1 = t588;
    *(uint64_t*)0x7fff001fedd0 = v11328;

    // 0x18169bfad: cmp r8, rcx
    *(bytes<0>*)<sym> = t589;

    // 0x18169bfc2: and r11d, eax
    *(bytes<0>*)<sym> = t590;

    // 0x18169bfc5: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t591;
    *(uint8_t*)0x7fff001fed8e = t592;
    *(uint8_t*)0x7fff001fed8d = t593;
    *(uint8_t*)0x7fff001fed8c = t594;
    *(uint8_t*)0x7fff001fed8b = t595;
    *(uint8_t*)0x7fff001fed8a = t596;
    *(uint8_t*)0x7fff001fed89 = t597;
    *(uint64_t*)0x7fff001fed88 = v11539;

    // 0x18169c03a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t598;
    *(uint8_t*)0x7fff001fed3e = t599;
    *(uint8_t*)0x7fff001fed3d = t600;
    *(uint8_t*)0x7fff001fed3c = t601;
    *(uint8_t*)0x7fff001fed3b = t602;
    *(uint8_t*)0x7fff001fed3a = t603;
    *(uint8_t*)0x7fff001fed39 = t604;
    *(uint64_t*)0x7fff001fed38 = v11670;

    // 0x18169c06d: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t605;
    *(uint8_t*)0x7fff001fed9e = t606;
    *(uint8_t*)0x7fff001fed9d = t607;
    *(uint8_t*)0x7fff001fed9c = t608;
    *(uint8_t*)0x7fff001fed9b = t609;
    *(uint8_t*)0x7fff001fed9a = t610;
    *(uint8_t*)0x7fff001fed99 = t611;
    *(uint64_t*)0x7fff001fed98 = v11646;

    // 0x18169c087: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t612;
    *(uint8_t*)0x7fff001fede6 = t613;
    *(uint8_t*)0x7fff001fede5 = t614;
    *(uint8_t*)0x7fff001fede4 = t615;
    *(uint8_t*)0x7fff001fede3 = t616;
    *(uint8_t*)0x7fff001fede2 = t617;
    *(uint8_t*)0x7fff001fede1 = t618;
    *(uint64_t*)0x7fff001fede0 = v11761;

    // 0x18169c098: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t619;
    *(uint8_t*)0x7fff001fed5e = t620;
    *(uint8_t*)0x7fff001fed5d = t621;
    *(uint8_t*)0x7fff001fed5c = t622;
    *(uint8_t*)0x7fff001fed5b = t623;
    *(uint8_t*)0x7fff001fed5a = t624;
    *(uint8_t*)0x7fff001fed59 = t625;
    *(uint64_t*)0x7fff001fed58 = v11561;

    // 0x18169c0fe: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t626;
    *(uint8_t*)0x7fff001fed36 = t627;
    *(uint8_t*)0x7fff001fed35 = t628;
    *(uint8_t*)0x7fff001fed34 = t629;
    *(uint8_t*)0x7fff001fed33 = t630;
    *(uint8_t*)0x7fff001fed32 = t631;
    *(uint8_t*)0x7fff001fed31 = t632;
    *(uint64_t*)0x7fff001fed30 = v11896;

    // 0x18169c14b: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11856;

    // 0x18169c17e: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v11983;

    // 0x18169c1db: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1f906acb5b7b1f7;

    // 0x18169c1eb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12175;

    // 0x18169c1fe: movzx eax, al
    *(bytes<0>*)<sym> = t633;
    *(bytes<0>*)<sym> = t634;

    // 0x18169c201: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t635;
    *(uint8_t*)0x7fff001fed0e = t636;
    *(uint8_t*)0x7fff001fed0d = t637;
    *(uint8_t*)0x7fff001fed0c = t638;
    *(uint8_t*)0x7fff001fed0b = t639;
    *(uint8_t*)0x7fff001fed0a = t640;
    *(uint8_t*)0x7fff001fed09 = t641;
    *(uint64_t*)0x7fff001fed08 = v12218;

    // 0x18169c226: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v11020;

    // 0x18169c236: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t642;
    *(uint8_t*)0x7fff001fecde = t643;
    *(uint8_t*)0x7fff001fecdd = t644;
    *(uint8_t*)0x7fff001fecdc = t645;
    *(uint8_t*)0x7fff001fecdb = t646;
    *(uint8_t*)0x7fff001fecda = t647;
    *(uint8_t*)0x7fff001fecd9 = t648;
    *(uint64_t*)0x7fff001fecd8 = v12265;

    // 0x18169c250: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t649;
    *(uint8_t*)0x7fff001fecd6 = t650;
    *(uint8_t*)0x7fff001fecd5 = t651;
    *(uint8_t*)0x7fff001fecd4 = t652;
    *(uint8_t*)0x7fff001fecd3 = t653;
    *(uint8_t*)0x7fff001fecd2 = t654;
    *(uint8_t*)0x7fff001fecd1 = t655;
    *(uint64_t*)0x7fff001fecd0 = v12286;

    // 0x18169c25b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x40;
    *(uint8_t*)0x7fff001fed4e = 0xf5;
    *(uint8_t*)0x7fff001fed4d = 0x43;
    *(uint8_t*)0x7fff001fed4c = 0x3e;
    *(uint8_t*)0x7fff001fed4b = 0xfe;
    *(uint8_t*)0x7fff001fed4a = 0x12;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v12305;

    // 0x18169c267: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t656;
    *(uint8_t*)0x7fff001fed56 = t657;
    *(uint8_t*)0x7fff001fed55 = t658;
    *(uint8_t*)0x7fff001fed54 = t659;
    *(uint8_t*)0x7fff001fed53 = t660;
    *(uint8_t*)0x7fff001fed52 = t661;
    *(uint8_t*)0x7fff001fed51 = t662;
    *(uint64_t*)0x7fff001fed50 = v12318;

    // 0x18169c273: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t663;
    *(uint8_t*)0x7fff001fed6e = t664;
    *(uint8_t*)0x7fff001fed6d = t665;
    *(uint8_t*)0x7fff001fed6c = t666;
    *(uint8_t*)0x7fff001fed6b = t667;
    *(uint8_t*)0x7fff001fed6a = t668;
    *(uint8_t*)0x7fff001fed69 = t669;
    *(uint64_t*)0x7fff001fed68 = v12331;

    // 0x18169c27f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t670;
    *(uint8_t*)0x7fff001fed06 = t671;
    *(uint8_t*)0x7fff001fed05 = t672;
    *(uint8_t*)0x7fff001fed04 = t673;
    *(uint8_t*)0x7fff001fed03 = t674;
    *(uint8_t*)0x7fff001fed02 = t675;
    *(uint8_t*)0x7fff001fed01 = t676;
    *(uint64_t*)0x7fff001fed00 = v12344;

    // 0x18169c28e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t677;
    *(uint8_t*)0x7fff001fecfe = t678;
    *(uint8_t*)0x7fff001fecfd = t679;
    *(uint8_t*)0x7fff001fecfc = t680;
    *(uint8_t*)0x7fff001fecfb = t681;
    *(uint8_t*)0x7fff001fecfa = t682;
    *(uint8_t*)0x7fff001fecf9 = t683;
    *(uint64_t*)0x7fff001fecf8 = v12357;

    // 0x18169c29d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t684;
    *(uint8_t*)0x7fff001fecf6 = t685;
    *(uint8_t*)0x7fff001fecf5 = t686;
    *(uint8_t*)0x7fff001fecf4 = t687;
    *(uint8_t*)0x7fff001fecf3 = t688;
    *(uint8_t*)0x7fff001fecf2 = t689;
    *(uint8_t*)0x7fff001fecf1 = t690;
    *(uint64_t*)0x7fff001fecf0 = v12370;

    // 0x18169c2ac: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x38;
    *(uint8_t*)0x7fff001fecee = 0x55;
    *(uint8_t*)0x7fff001feced = 0x20;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x6a;
    *(uint8_t*)0x7fff001fecea = 0xf6;
    *(uint8_t*)0x7fff001fece9 = 0x17;
    *(uint64_t*)0x7fff001fece8 = v12383;

    // 0x18169c2bb: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t691;
    *(uint8_t*)0x7fff001fece6 = t692;
    *(uint8_t*)0x7fff001fece5 = t693;
    *(uint8_t*)0x7fff001fece4 = t694;
    *(uint8_t*)0x7fff001fece3 = t695;
    *(uint8_t*)0x7fff001fece2 = t696;
    *(uint8_t*)0x7fff001fece1 = t697;
    *(uint64_t*)0x7fff001fece0 = v12396;

    // 0x18169c2ca: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t698;
    *(uint8_t*)0x7fff001fed96 = t699;
    *(uint8_t*)0x7fff001fed95 = t700;
    *(uint8_t*)0x7fff001fed94 = t701;
    *(uint8_t*)0x7fff001fed93 = t702;
    *(uint8_t*)0x7fff001fed92 = t703;
    *(uint8_t*)0x7fff001fed91 = t704;
    *(uint64_t*)0x7fff001fed90 = v12409;

    // 0x18169c2d9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12422;

    // 0x18169c2ea: mov qword ptr [rax + rbx], r10
    *(uint8_t*)0x7fff001ff02f = t619;
    *(uint8_t*)0x7fff001ff02e = t620;
    *(uint8_t*)0x7fff001ff02d = t621;
    *(uint8_t*)0x7fff001ff02c = t622;
    *(uint8_t*)0x7fff001ff02b = t623;
    *(uint8_t*)0x7fff001ff02a = t624;
    *(uint8_t*)0x7fff001ff029 = t625;
    *(uint64_t*)0x7fff001ff028 = v11561;

    // 0x18169c33d: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x18169c425: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v12706;

    // 0x18169c44d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12808;

    // 0x18169c454: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v12821;

    // 0x18169c4a7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169c4b7: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v12938;

    // 0x18169c4e4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13008;

    // 0x18169c50a: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xf0000008;

    // 0x18169c514: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13048;

    // 0x18169c535: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v12593;

    // 0x18169c540: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x18169c555: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13149;

    // 0x18169c580: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v13242;

    // 0x18169c5b1: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169c5d1: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x1000;

    // 0x18169c5e5: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169c5eb: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169c5fa: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169c60e: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169c62b: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13547;

    // 0x18169c638: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13568;

    // 0x18169c641: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169c64a: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169c65b: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169c66e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13653;

    // 0x18169c689: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169c693: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169c7d1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14133;

    // 0x18169c828: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14245;

    // 0x18169c8dd: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t705;
    *(uint8_t*)0x7fff001feda6 = t706;
    *(uint8_t*)0x7fff001feda5 = t707;
    *(uint8_t*)0x7fff001feda4 = t708;
    *(uint8_t*)0x7fff001feda3 = t709;
    *(uint8_t*)0x7fff001feda2 = t710;
    *(uint8_t*)0x7fff001feda1 = t711;
    *(uint64_t*)0x7fff001feda0 = v14454;

    // 0x18169ca04: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14769;

    // 0x18169ca11: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14798;

    // 0x18169ca23: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14825;

    // 0x18169ca58: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xe;
    *(uint8_t*)0x7fff001fedb6 = 0xd3;
    *(uint8_t*)0x7fff001fedb5 = 0x7d;
    *(uint8_t*)0x7fff001fedb4 = 0x5f;
    *(uint8_t*)0x7fff001fedb3 = 0xf5;
    *(uint8_t*)0x7fff001fedb2 = 0xb6;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v14896;

    // 0x18169ca62: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14916;

    // 0x18169cab0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15009;

    // 0x18169cad4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15044;

    // 0x18169cb19: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15103;

    // 0x18169cb2b: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t712;
    *(uint8_t*)0x7fff001fed9e = t713;
    *(uint8_t*)0x7fff001fed9d = t714;
    *(uint8_t*)0x7fff001fed9c = t715;
    *(uint8_t*)0x7fff001fed9b = t716;
    *(uint8_t*)0x7fff001fed9a = t717;
    *(uint8_t*)0x7fff001fed99 = t718;
    *(uint64_t*)0x7fff001fed98 = v15134;

    // 0x18169cb82: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x60;
    *(uint8_t*)0x7fff001fedae = 0x58;
    *(uint8_t*)0x7fff001fedad = 0xb;
    *(uint8_t*)0x7fff001fedac = 0xdc;
    *(uint8_t*)0x7fff001fedab = 0xac;
    *(uint8_t*)0x7fff001fedaa = 0xbe;
    *(uint8_t*)0x7fff001feda9 = 0xa5;
    *(uint64_t*)0x7fff001feda8 = v15239;

    // 0x18169cbd7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t719;
    *(uint8_t*)0x7fff001fee06 = t720;
    *(uint8_t*)0x7fff001fee05 = t721;
    *(uint8_t*)0x7fff001fee04 = t722;
    *(uint8_t*)0x7fff001fee03 = t723;
    *(uint8_t*)0x7fff001fee02 = t724;
    *(uint8_t*)0x7fff001fee01 = t725;
    *(uint64_t*)0x7fff001fee00 = v15361;

    // 0x18169cbf2: movzx eax, sil
    *(bytes<0>*)<sym> = t726;
    *(bytes<0>*)<sym> = t727;

    // 0x18169cbf9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t728;
    *(uint8_t*)0x7fff001fee16 = t729;
    *(uint8_t*)0x7fff001fee15 = t730;
    *(uint8_t*)0x7fff001fee14 = t731;
    *(uint8_t*)0x7fff001fee13 = t732;
    *(uint8_t*)0x7fff001fee12 = t733;
    *(uint8_t*)0x7fff001fee11 = t734;
    *(uint64_t*)0x7fff001fee10 = v15410;

    // 0x18169cc4e: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18169cc56: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18169cc77: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169cc8e: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169cce6: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169ccef: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18169cd1d: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169cd2b: mov qword ptr [r9], r14
    *(uint8_t*)0x7fff001fee47 = t735;
    *(uint8_t*)0x7fff001fee46 = t736;
    *(uint8_t*)0x7fff001fee45 = t737;
    *(uint8_t*)0x7fff001fee44 = t738;
    *(uint8_t*)0x7fff001fee43 = t739;
    *(uint8_t*)0x7fff001fee42 = t740;
    *(uint8_t*)0x7fff001fee41 = t741;
    *(uint64_t*)0x7fff001fee40 = v15838;

    // 0x18169cd2e: mov qword ptr [r9 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t742;
    *(uint8_t*)0x7fff001fee4e = t743;
    *(uint8_t*)0x7fff001fee4d = t744;
    *(uint8_t*)0x7fff001fee4c = t745;
    *(uint8_t*)0x7fff001fee4b = t746;
    *(uint8_t*)0x7fff001fee4a = t747;
    *(uint8_t*)0x7fff001fee49 = t748;
    *(uint64_t*)0x7fff001fee48 = v15432;

    // 0x18169cde6: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t749;
    *(uint8_t*)0x7fff001fee7e = t750;
    *(uint8_t*)0x7fff001fee7d = t751;
    *(uint8_t*)0x7fff001fee7c = t752;
    *(uint8_t*)0x7fff001fee7b = t753;
    *(uint8_t*)0x7fff001fee7a = t754;
    *(uint8_t*)0x7fff001fee79 = t755;
    *(uint64_t*)0x7fff001fee78 = v16122;

    // 0x18169ce94: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t756;
    *(uint8_t*)0x7fff001feebe = t757;
    *(uint8_t*)0x7fff001feebd = t758;
    *(uint8_t*)0x7fff001feebc = t759;
    *(uint8_t*)0x7fff001feebb = t760;
    *(uint8_t*)0x7fff001feeba = t761;
    *(uint8_t*)0x7fff001feeb9 = t762;
    *(uint64_t*)0x7fff001feeb8 = v16349;

    // 0x18169cec5: cmp r9d, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169cee1: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18169cfba: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t763;
    *(uint8_t*)0x7fff001feec6 = t764;
    *(uint8_t*)0x7fff001feec5 = t765;
    *(uint8_t*)0x7fff001feec4 = t766;
    *(uint8_t*)0x7fff001feec3 = t767;
    *(uint8_t*)0x7fff001feec2 = t768;
    *(uint8_t*)0x7fff001feec1 = t769;
    *(uint64_t*)0x7fff001feec0 = v16743;

    // 0x18169cfd7: mov qword ptr [rdx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t770;
    *(uint8_t*)0x7fff001feefe = t771;
    *(uint8_t*)0x7fff001feefd = t772;
    *(uint8_t*)0x7fff001feefc = t773;
    *(uint8_t*)0x7fff001feefb = t774;
    *(uint8_t*)0x7fff001feefa = t775;
    *(uint8_t*)0x7fff001feef9 = t776;
    *(uint64_t*)0x7fff001feef8 = v16780;

    // 0x18169cffe: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xb4;
    *(uint8_t*)0x7fff001fedce = 0xde;
    *(uint8_t*)0x7fff001fedcd = 0x80;
    *(uint8_t*)0x7fff001fedcc = 0xe;
    *(uint8_t*)0x7fff001fedcb = 0xb0;
    *(uint8_t*)0x7fff001fedca = 0x77;
    *(uint8_t*)0x7fff001fedc9 = 0x72;
    *(uint64_t*)0x7fff001fedc8 = v16814;

    // 0x18169d00e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x7f;
    *(uint8_t*)0x7fff001fedee = 0x98;
    *(uint8_t*)0x7fff001feded = 0x4d;
    *(uint8_t*)0x7fff001fedec = 0x49;
    *(uint8_t*)0x7fff001fedeb = 0xfb;
    *(uint8_t*)0x7fff001fedea = 0xb3;
    *(uint8_t*)0x7fff001fede9 = 0x54;
    *(uint64_t*)0x7fff001fede8 = v16808;

    // 0x18169d05f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v16948;

    // 0x18169d0c8: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17032;

    // 0x18169d12f: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t777;
    *(uint8_t*)0x7fff001fef0e = t778;
    *(uint8_t*)0x7fff001fef0d = t779;
    *(uint8_t*)0x7fff001fef0c = t780;
    *(uint8_t*)0x7fff001fef0b = t781;
    *(uint8_t*)0x7fff001fef0a = t782;
    *(uint8_t*)0x7fff001fef09 = t783;
    *(uint64_t*)0x7fff001fef08 = v17149;

    // 0x18169d158: mov qword ptr [r10 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf1;
    *(uint64_t*)0x7fff001fef30 = v17190;

    // 0x18169d166: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t784;
    *(uint8_t*)0x7fff001fef3e = t785;
    *(uint8_t*)0x7fff001fef3d = t786;
    *(uint8_t*)0x7fff001fef3c = t787;
    *(uint8_t*)0x7fff001fef3b = t788;
    *(uint8_t*)0x7fff001fef3a = t789;
    *(uint8_t*)0x7fff001fef39 = t790;
    *(uint64_t*)0x7fff001fef38 = v17209;

    // 0x18169d241: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t791;
    *(uint8_t*)0x7fff001fef66 = t792;
    *(uint8_t*)0x7fff001fef65 = t793;
    *(uint8_t*)0x7fff001fef64 = t794;
    *(uint8_t*)0x7fff001fef63 = t795;
    *(uint8_t*)0x7fff001fef62 = t796;
    *(uint8_t*)0x7fff001fef61 = t797;
    *(uint64_t*)0x7fff001fef60 = v17440;

    // 0x18169d262: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t798;
    *(uint8_t*)0x7fff001fef7e = t799;
    *(uint8_t*)0x7fff001fef7d = t800;
    *(uint8_t*)0x7fff001fef7c = t801;
    *(uint8_t*)0x7fff001fef7b = t802;
    *(uint8_t*)0x7fff001fef7a = t803;
    *(uint8_t*)0x7fff001fef79 = t804;
    *(uint64_t*)0x7fff001fef78 = v17475;

    // 0x18169d291: mov qword ptr [r12 + 0x178], r8
    *(uint64_t*)0x7fff001fefb8 = v17514;

    // 0x18169d312: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t805;
    *(uint8_t*)0x7fff001fefde = t806;
    *(uint8_t*)0x7fff001fefdd = t807;
    *(uint8_t*)0x7fff001fefdc = t808;
    *(uint8_t*)0x7fff001fefdb = t809;
    *(uint8_t*)0x7fff001fefda = t810;
    *(uint8_t*)0x7fff001fefd9 = t811;
    *(uint64_t*)0x7fff001fefd8 = v17651;

    // 0x1803efb60: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x1803efb65;

    // 0x1803efb6d: call 0x18019c835
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x1803efb72;

    // 0x18019c835: push r15
    *(uint8_t*)0x7fff001feff7 = t812;
    *(uint8_t*)0x7fff001feff6 = t813;
    *(uint8_t*)0x7fff001feff5 = t814;
    *(uint8_t*)0x7fff001feff4 = t815;
    *(uint8_t*)0x7fff001feff3 = t816;
    *(uint8_t*)0x7fff001feff2 = t817;
    *(uint8_t*)0x7fff001feff1 = t818;
    *(uint64_t*)0x7fff001feff0 = v17864;

    // 0x18019c837: push r14
    *(uint8_t*)0x7fff001fefef = t819;
    *(uint8_t*)0x7fff001fefee = t820;
    *(uint8_t*)0x7fff001fefed = t821;
    *(uint8_t*)0x7fff001fefec = t822;
    *(uint8_t*)0x7fff001fefeb = t823;
    *(uint8_t*)0x7fff001fefea = t824;
    *(uint8_t*)0x7fff001fefe9 = t825;
    *(uint64_t*)0x7fff001fefe8 = v17868;

    // 0x18019c839: push r13
    *(uint8_t*)0x7fff001fefe7 = t826;
    *(uint8_t*)0x7fff001fefe6 = t827;
    *(uint8_t*)0x7fff001fefe5 = t828;
    *(uint8_t*)0x7fff001fefe4 = t829;
    *(uint8_t*)0x7fff001fefe3 = t830;
    *(uint8_t*)0x7fff001fefe2 = t831;
    *(uint8_t*)0x7fff001fefe1 = t832;
    *(uint64_t*)0x7fff001fefe0 = v17888;

    // 0x18019c83b: push r12
    *(uint8_t*)0x7fff001fefdf = t833;
    *(uint8_t*)0x7fff001fefde = t834;
    *(uint8_t*)0x7fff001fefdd = t835;
    *(uint8_t*)0x7fff001fefdc = t836;
    *(uint8_t*)0x7fff001fefdb = t837;
    *(uint8_t*)0x7fff001fefda = t838;
    *(uint8_t*)0x7fff001fefd9 = t839;
    *(uint64_t*)0x7fff001fefd8 = v17878;

    // 0x18019c83d: push rsi
    *(uint8_t*)0x7fff001fefd7 = t840;
    *(uint8_t*)0x7fff001fefd6 = t841;
    *(uint8_t*)0x7fff001fefd5 = t842;
    *(uint8_t*)0x7fff001fefd4 = t843;
    *(uint8_t*)0x7fff001fefd3 = t844;
    *(uint8_t*)0x7fff001fefd2 = t845;
    *(uint8_t*)0x7fff001fefd1 = t846;
    *(uint64_t*)0x7fff001fefd0 = v17884;

    // 0x18019c83e: push rdi
    *(uint8_t*)0x7fff001fefcf = t847;
    *(uint8_t*)0x7fff001fefce = t848;
    *(uint8_t*)0x7fff001fefcd = t849;
    *(uint8_t*)0x7fff001fefcc = t850;
    *(uint8_t*)0x7fff001fefcb = t851;
    *(uint8_t*)0x7fff001fefca = t852;
    *(uint8_t*)0x7fff001fefc9 = t853;
    *(uint64_t*)0x7fff001fefc8 = v17842;

    // 0x18019c83f: push rbp
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v17898;

    // 0x18019c840: push rbx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x7f;
    *(uint8_t*)0x7fff001fefbc = 0xff;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x1f;
    *(uint8_t*)0x7fff001fefb9 = 0xf1;
    *(uint64_t*)0x7fff001fefb8 = v17876;

    // 0x18019c848: mov dword ptr [rsp + 0x34], r9d
    *(uint8_t*)0x7fff001fef47 = t854;
    *(uint8_t*)0x7fff001fef46 = t855;
    *(uint8_t*)0x7fff001fef45 = t856;
    *(uint8_t*)0x7fff001fef44 = t857;
    *(uint32_t*)0x7fff001fef44 = t858;

    // 0x18019c850: mov edi, ecx
    *(bytes<0>*)<sym> = t859;

    // 0x18019c88c: mov ecx, esi
    *(bytes<0>*)<sym> = t860;

    // 0x18019c88e: shl ecx, 5
    *(bytes<0>*)<sym> = t861;

    // 0x18019c891: sub ecx, esi
    *(bytes<0>*)<sym> = t862;

    // 0x18019c893: sub ecx, esi
    *(bytes<0>*)<sym> = t863;

    // 0x18019c89a: shr eax, cl
    *(bytes<0>*)<sym> = t864;

    // 0x18019c89c: mov qword ptr [rsp + 0x50], 0
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = 0x0;

    // 0x18019c8a5: imul edx, esi, 0x14781104
    *(bytes<0>*)<sym> = t865;

    // 0x18019c8ab: xor edx, 0x4142be84
    *(bytes<0>*)<sym> = t866;

    // 0x18019c8b1: imul r8d, esi, 0x2f3e9400
    *(bytes<0>*)<sym> = t867;

    // 0x18019c8b8: xor r8d, 0xe4feb404
    *(bytes<0>*)<sym> = t868;

    // 0x18019c8bf: and r8d, eax
    *(bytes<0>*)<sym> = t869;

    // 0x18019c8c5: and r9d, edx
    *(bytes<0>*)<sym> = t870;

    // 0x18019c8c8: imul ecx, esi, -0x42
    *(bytes<0>*)<sym> = t871;

    // 0x18019c8d1: shr r10d, cl
    *(bytes<0>*)<sym> = t872;

    // 0x18019c8d4: imul r11d, esi, 0xaf7c6fc3
    *(bytes<0>*)<sym> = t873;

    // 0x18019c8db: xor r11d, 0x157fa9f3
    *(bytes<0>*)<sym> = t874;

    // 0x18019c8e2: imul eax, esi, 0x124bd7cd
    *(bytes<0>*)<sym> = t875;

    // 0x18019c8e8: xor eax, 0x78204004
    *(bytes<0>*)<sym> = t876;

    // 0x18019c8f1: shr ebx, cl
    *(bytes<0>*)<sym> = t877;

    // 0x18019c8f3: and r11d, r10d
    *(bytes<0>*)<sym> = t878;

    // 0x18019c8f6: or r11d, r9d
    *(bytes<0>*)<sym> = t879;

    // 0x18019c8f9: imul ecx, esi, 0x136707fe
    *(bytes<0>*)<sym> = t880;

    // 0x18019c8ff: xor ecx, 0x4da8ed2e
    *(bytes<0>*)<sym> = t881;

    // 0x18019c905: and ecx, ebx
    *(bytes<0>*)<sym> = t882;

    // 0x18019c907: or r8d, ecx
    *(bytes<0>*)<sym> = t883;

    // 0x18019c90a: imul r14d, esi, 0xbf1f52f6
    *(bytes<0>*)<sym> = t884;

    // 0x18019c911: xor r14d, 0x43951ce6
    *(bytes<0>*)<sym> = t885;

    // 0x18019c918: and r14d, edi
    *(bytes<0>*)<sym> = t886;

    // 0x18019c91b: imul ecx, esi, 0x6d
    *(bytes<0>*)<sym> = t887;

    // 0x18019c923: shr r9d, cl
    *(bytes<0>*)<sym> = t888;

    // 0x18019c926: mov dword ptr [rsp + 0x28], r9d
    *(uint8_t*)0x7fff001fef3b = t889;
    *(uint8_t*)0x7fff001fef3a = t890;
    *(uint8_t*)0x7fff001fef39 = t891;
    *(uint32_t*)0x7fff001fef38 = v18339;

    // 0x18019c92b: or r8d, r11d
    *(bytes<0>*)<sym> = t892;

    // 0x18019c92e: imul ecx, esi, 0x7c
    *(bytes<0>*)<sym> = t893;

    // 0x18019c934: shr r14d, cl
    *(bytes<0>*)<sym> = t894;

    // 0x18019c937: or r14d, r8d
    *(bytes<0>*)<sym> = t895;

    // 0x18019c93a: xor r14d, edx
    *(bytes<0>*)<sym> = t896;

    // 0x18019c93d: imul ecx, esi, 0x52a6c610
    *(bytes<0>*)<sym> = t897;

    // 0x18019c943: xor ecx, 0xb4584c90
    *(bytes<0>*)<sym> = t898;

    // 0x18019c949: mov dword ptr [rsp + 0x30], edi
    *(uint8_t*)0x7fff001fef43 = t899;
    *(uint8_t*)0x7fff001fef42 = t900;
    *(uint8_t*)0x7fff001fef41 = t901;
    *(uint32_t*)0x7fff001fef40 = v18033;

    // 0x18019c94d: test edi, ecx
    *(bytes<0>*)<sym> = t902;

    // 0x18019c96e: imul eax, esi, 0xe967ec14
    *(bytes<0>*)<sym> = t903;

    // 0x18019c974: xor eax, 0x3f19a874
    *(bytes<0>*)<sym> = t904;

    // 0x18019c979: or r14d, eax
    *(bytes<0>*)<sym> = t905;

    // 0x18019ca0f: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef4f = t906;
    *(uint8_t*)0x7fff001fef4e = t907;
    *(uint8_t*)0x7fff001fef4d = t908;
    *(uint8_t*)0x7fff001fef4c = t909;
    *(uint8_t*)0x7fff001fef4b = t910;
    *(uint8_t*)0x7fff001fef4a = t911;
    *(uint8_t*)0x7fff001fef49 = t912;
    *(uint64_t*)0x7fff001fef48 = v18490;

    // 0x18019ca47: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fef57 = t913;
    *(uint8_t*)0x7fff001fef56 = t914;
    *(uint8_t*)0x7fff001fef55 = t915;
    *(uint8_t*)0x7fff001fef54 = t916;
    *(uint8_t*)0x7fff001fef53 = t917;
    *(uint8_t*)0x7fff001fef52 = t918;
    *(uint8_t*)0x7fff001fef51 = t919;
    *(uint64_t*)0x7fff001fef50 = v18541;

    // 0x18019ca52: call rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x19;
    *(uint8_t*)0x7fff001fef09 = 0xca;
    *(uint64_t*)0x7fff001fef08 = 0x18019ca54;

    // 0xa05c75dd9232c189: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t920;
    *(uint8_t*)0xa05c75dd9232c189 = t920;

    // 0xa05c75dd9232c18b: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t921;
    *(uint8_t*)0xa05c75dd9232c189 = t921;

    // 0xa05c75dd9232c18d: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t922;
    *(uint8_t*)0xa05c75dd9232c189 = t922;

    // 0xa05c75dd9232c18f: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t923;
    *(uint8_t*)0xa05c75dd9232c189 = t923;

    // 0xa05c75dd9232c191: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t924;
    *(uint8_t*)0xa05c75dd9232c189 = t924;

    // 0xa05c75dd9232c193: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t925;
    *(uint8_t*)0xa05c75dd9232c189 = t925;

    // 0xa05c75dd9232c195: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t926;
    *(uint8_t*)0xa05c75dd9232c189 = t926;

    // 0xa05c75dd9232c197: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t927;
    *(uint8_t*)0xa05c75dd9232c189 = t927;

    // 0xa05c75dd9232c199: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t928;
    *(uint8_t*)0xa05c75dd9232c189 = t928;

    // 0xa05c75dd9232c19b: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t929;
    *(uint8_t*)0xa05c75dd9232c189 = t929;

    // 0xa05c75dd9232c19d: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t930;
    *(uint8_t*)0xa05c75dd9232c189 = t930;

    // 0xa05c75dd9232c19f: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t931;
    *(uint8_t*)0xa05c75dd9232c189 = t931;

    // 0xa05c75dd9232c1a1: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t932;
    *(uint8_t*)0xa05c75dd9232c189 = t932;

    // 0xa05c75dd9232c1a3: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t933;
    *(uint8_t*)0xa05c75dd9232c189 = t933;

    // 0xa05c75dd9232c1a5: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t934;
    *(uint8_t*)0xa05c75dd9232c189 = t934;

    // 0xa05c75dd9232c1a7: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t935;
    *(uint8_t*)0xa05c75dd9232c189 = t935;

    // 0xa05c75dd9232c1a9: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t936;
    *(uint8_t*)0xa05c75dd9232c189 = t936;

    // 0xa05c75dd9232c1ab: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t937;
    *(uint8_t*)0xa05c75dd9232c189 = t937;

    // 0xa05c75dd9232c1ad: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t938;
    *(uint8_t*)0xa05c75dd9232c189 = t938;

    // 0xa05c75dd9232c1af: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t939;
    *(uint8_t*)0xa05c75dd9232c189 = t939;

    // 0xa05c75dd9232c1b1: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t940;
    *(uint8_t*)0xa05c75dd9232c189 = t940;

    // 0xa05c75dd9232c1b3: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t941;
    *(uint8_t*)0xa05c75dd9232c189 = t941;

    // 0xa05c75dd9232c1b5: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t942;
    *(uint8_t*)0xa05c75dd9232c189 = t942;

    // 0xa05c75dd9232c1b7: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t943;
    *(uint8_t*)0xa05c75dd9232c189 = t943;

    // 0xa05c75dd9232c1b9: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t944;
    *(uint8_t*)0xa05c75dd9232c189 = t944;

    // 0xa05c75dd9232c1bb: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t945;
    *(uint8_t*)0xa05c75dd9232c189 = t945;

    // 0xa05c75dd9232c1bd: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t946;
    *(uint8_t*)0xa05c75dd9232c189 = t946;

    // 0xa05c75dd9232c1bf: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t947;
    *(uint8_t*)0xa05c75dd9232c189 = t947;

    // 0xa05c75dd9232c1c1: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t948;
    *(uint8_t*)0xa05c75dd9232c189 = t948;

    // 0xa05c75dd9232c1c3: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t949;
    *(uint8_t*)0xa05c75dd9232c189 = t949;

    // 0xa05c75dd9232c1c5: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t950;
    *(uint8_t*)0xa05c75dd9232c189 = t950;

    // 0xa05c75dd9232c1c7: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t951;
    *(uint8_t*)0xa05c75dd9232c189 = t951;

    // 0xa05c75dd9232c1c9: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t952;
    *(uint8_t*)0xa05c75dd9232c189 = t952;

    // 0xa05c75dd9232c1cb: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t953;
    *(uint8_t*)0xa05c75dd9232c189 = t953;

    // 0xa05c75dd9232c1cd: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t954;
    *(uint8_t*)0xa05c75dd9232c189 = t954;

    // 0xa05c75dd9232c1cf: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t955;
    *(uint8_t*)0xa05c75dd9232c189 = t955;

    // 0xa05c75dd9232c1d1: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t956;
    *(uint8_t*)0xa05c75dd9232c189 = t956;

    // 0xa05c75dd9232c1d3: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t957;
    *(uint8_t*)0xa05c75dd9232c189 = t957;

    // 0xa05c75dd9232c1d5: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t958;
    *(uint8_t*)0xa05c75dd9232c189 = t958;

    // 0xa05c75dd9232c1d7: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t959;
    *(uint8_t*)0xa05c75dd9232c189 = t959;

    // 0xa05c75dd9232c1d9: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t960;
    *(uint8_t*)0xa05c75dd9232c189 = t960;
```
