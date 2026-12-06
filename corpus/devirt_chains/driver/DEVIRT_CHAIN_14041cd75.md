# Devirtualized pseudocode — chain driver_14041cd75

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041cd75` |
| seed | `0x5efea724c90a27fd` |
| insns_emulated | `3348` |
| expected_insns | `3287` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14041278d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2977 |
| raw mem_writes | 3088 |
| stmts after lifting | 6065 |
| constant-only writes before fold | 3579 |
| constant-only writes after fold  | 3579 |
| byte-stores coalesced | 314 |
| stmts killed by DCE | 2613 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff180
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3596 * v3073)
    t2 = (v3598 + v2972)
    t3 = (v3778 & v3763)
    t4 = (v3750 + v3073)
    t5 = (v3787 & v3763)
    t6 = (v3765 >> 0x26)
    t7 = zext<?>(v3818)
    t8 = (v3819 << 0x26)
    t9 = (v3827 | v3789)
   t10 = (v4144 - v3834)
   t11 = (v6557 & v6559)
   t12 = (v6561 + v6561)
   t13 = (v6555 + v6559)
   t14 = (v6576 - v6568)
   t15 = (v6588 >> 0x25)
   t16 = (v6599 >> 0x25)
   t17 = zext<?>(v6608)
   t18 = (v6632 & v6634)
   t19 = (v6578 & v6634)
   t20 = (v6590 >> 0x26)
   t21 = (v6657 >> 0x26)
   t22 = zext<?>(v6674)
   t23 = (v6580 & v6634)
   t24 = zext<?>(v6698)
   t25 = (v6699 << 0x26)
   t26 = (v6713 + v6683)
   t27 = -(v6620)
   t28 = (v6720 + v6730)
   t29 = (v6730 + v5550)
   t30 = (v6892 * v6888)
   t31 = (v6948 * v6924)
   t32 = (v6924 * v6926)
   t33 = (v6995 + v7022)
   t34 = (v7031 + v6995)
   t35 = (v7265 - v7267)
   t36 = (v7318 - v7320)
   t37 = (v7330 + v7320)
   t38 = (v7355 + v7267)
   t39 = (v7384 * v7380)
   t40 = (v7434 * v7410)
   t41 = (v7436 * v7412)
   t42 = (v7482 + v7467)
   t43 = (v7492 + v7482)
   t44 = zext<?>(v7568)
   t45 = (v7633 * v7635)
   t46 = (v7645 * v7647)
   t47 = (v7649 + v7637)
   t48 = (v7641 * v7631)
   t49 = (v7665 * v7647)
   t50 = (v7671 + v7661)
   t51 = (v7667 + v7661)
   t52 = (v7734 - v7736)
   t53 = (v7746 + v7736)
   t54 = (v7769 - v7771)
   t55 = (v7781 + v7771)
   t56 = (v7804 - v7806)
   t57 = (v7816 + v7806)
   t58 = (v7847 * v7841)
   t59 = (v7867 + v7875)
   t60 = (v7883 * v7841)
   t61 = (v7909 & v7905)
   t62 = (v7911 + v7911)
   t63 = (v7905 + v7907)
   t64 = (v7926 - v7918)
   t65 = (v7946 & v7944)
   t66 = (v7934 & v7944)
   t67 = (v7936 & v7944)
   t68 = (v7841 * v7969)
   t69 = (v7979 >> 0x22)
   t70 = (v7907 >> 0x21)
   t71 = zext<?>(v7995)
   t72 = concat(0x0, (((~(v8014) & ~(v8018)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v8022)
   t74 = zext<?>(v8192)
   t75 = zext<?>(v8201)
   t76 = zext<?>(v8210)
   t77 = (v8211 << 0x22)
   t78 = (v8219 | v7962)
   t79 = (v7867 + v8226)
   t80 = (v8226 * v8235)
   t81 = (v8237 + v7867)
   t82 = (v9571 * v9048)
   t83 = (v9753 & v9738)
   t84 = (v9762 & v9738)
   t85 = (v9740 >> 0x26)
   t86 = zext<?>(v9793)
   t87 = (v9794 << 0x26)
   t88 = (v9802 | v9764)
   t89 = (v10119 - v9809)
   t90 = (v12532 & v12534)
   t91 = (v12536 + v12536)
   t92 = (v12530 + v12534)
   t93 = (v12551 - v12543)
   t94 = (v12563 >> 0x25)
   t95 = (v12574 >> 0x25)
   t96 = zext<?>(v12583)
   t97 = (v12601 * v12597)
   t98 = (v12607 & v12609)
   t99 = (v12553 & v12609)
  t100 = (v12565 >> 0x26)
  t101 = (v12632 >> 0x26)
  t102 = zext<?>(v12649)
  t103 = (v12555 & v12609)
  t104 = zext<?>(v12673)
  t105 = (v12682 * v12597)
  t106 = (v12674 << 0x26)
  t107 = (v12688 + v12658)
  t108 = (v12703 - v12595)
  t109 = (v12603 + v12595)
  t110 = (v12695 + v12705)
  t111 = (v12751 - v12787)
  t112 = (v12759 + v12787)
  t113 = (v12867 * v12863)
  t114 = (v12903 * v12895)
  t115 = (v12905 + v12869)
  t116 = (v12917 * v12895)
  t117 = (v12923 * v12899)
  t118 = (v12899 * v12901)
  t119 = (v12925 + v12919)
  t120 = (v12929 + v12919)
  t121 = (v12970 + v12997)
  t122 = (v13006 + v12970)
  t123 = (v12909 + v13020)
  t124 = (v13004 - v13020)
  t125 = (v13010 - v13020)
  t126 = (v13359 * v13355)
  t127 = (v13389 * v13381)
  t128 = (v13391 + v13361)
  t129 = (v13403 * v13381)
  t130 = (v13409 * v13385)
  t131 = (v13411 * v13387)
  t132 = (v13413 + v13405)
  t133 = (v13421 + v13405)
  t134 = (v13457 + v13442)
  t135 = (v13467 + v13457)
  t136 = (v13395 + v13481)
  t137 = (v13465 - v13481)
  t138 = (v13471 - v13481)
  t139 = zext<?>(v13543)
  t140 = -(v13568)
  t141 = (v13608 * v13610)
  t142 = (v13640 * v13622)
  t143 = (v13628 + v13664)
  t144 = (v13656 - v13664)
  t145 = (v13824 * v13818)
  t146 = (v13832 * v13818)
  t147 = (v13822 * v13816)
  t148 = (v13838 + v13834)
  t149 = (v13858 * v13816)
  t150 = (v13864 + v13860)
  t151 = (v13884 & v13880)
  t152 = (v13886 + v13886)
  t153 = (v13880 + v13882)
  t154 = (v13901 - v13893)
  t155 = (v13921 & v13919)
  t156 = (v13909 & v13919)
  t157 = (v13911 & v13919)
  t158 = (v13816 * v13944)
  t159 = (v13954 >> 0x22)
  t160 = (v13882 >> 0x21)
  t161 = zext<?>(v13970)
  t162 = concat(0x0, (((~(v13989) & ~(v13993)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v13997)
  t164 = zext<?>(v14167)
  t165 = zext<?>(v14176)
  t166 = zext<?>(v14185)
  t167 = (v14186 << 0x22)
  t168 = (v14194 | v13937)
  t169 = (v13842 + v14201)
  t170 = (v14201 * v14210)
  t171 = (v14212 + v13842)
  t172 = (v13826 + v13946)
  t173 = (v14232 - v13950)
  t174 = (v14240 - v13950)
  t175 = (v14248 + v13950)
  t176 = zext<?>(v14805)
  t177 = zext<?>(v15016)
  t178 = zext<?>(v15047)
  t179 = zext<?>(v15078)
  t180 = zext<?>(v15409)
  t181 = zext<?>(v15500)
  t182 = zext<?>(v15656)
  t183 = zext<?>(v15659)
  t184 = zext<?>(v15667)
  t185 = zext<?>(v15670)
  t186 = (v15687 >> 0x16)
  t187 = zext<?>(v15709)
  t188 = zext<?>(v15712)
  t189 = zext<?>(v15747)
  t190 = zext<?>(v15758)
  t191 = (v15748 << 0x16)
  t192 = (v15671 | v15766)
  t193 = (v15689 >> 0x2c)
  t194 = zext<?>(v15796)
  t195 = (v15852 << 0x2c)
  t196 = (v15773 & v15867)
  t197 = (v15869 | v15860)
  t198 = zext<?>(v15988)
  t199 = (v15993 ^ v15991)
  t200 = (v15995 * v15991)
  t201 = (v16006 >> 0x3c)
  t202 = (v16015 >> 0x20)
  t203 = (v16017 >> (zext<64>(extract<7:0>(v16008)) & 0x3f))
  t204 = (v16024 ^ v16002)
  t205 = (v16041 * v15991)
  t206 = (v16054 ^ v16052)
  t207 = (v16056 * v16052)
  t208 = (v16067 >> 0x3c)
  t209 = (v16076 >> 0x20)
  t210 = (v16078 >> (zext<64>(extract<7:0>(v16069)) & 0x3f))
  t211 = (v16085 ^ v16063)
  t212 = (v16092 * v16052)
  t213 = (v16048 ^ v16099)
  t214 = (v16110 ^ v16103)
  t215 = (v16121 ^ v16119)
  t216 = (v16123 * v16119)
  t217 = (v16134 >> 0x3c)
  t218 = (v16143 >> 0x20)
  t219 = (v16145 >> (zext<64>(extract<7:0>(v16136)) & 0x3f))
  t220 = (v16152 ^ v16130)
  t221 = (v16159 * v16119)
  t222 = (v16166 ^ v16099)
  t223 = (v16177 ^ v16170)
  t224 = (v16186 - v15883)
  t225 = (v16179 | v16112)
  t226 = concat(0x0, ((v16244 == 1) ? 0x1 : 0x0))
  t227 = (v16250 ^ v16248)
  t228 = (v16252 * v16248)
  t229 = (v16263 >> 0x3c)
  t230 = (v16272 >> 0x20)
  t231 = (v16274 >> (zext<64>(extract<7:0>(v16265)) & 0x3f))
  t232 = (v16281 ^ v16259)
  t233 = (v16288 * v16248)
  t234 = (v16295 ^ v16099)
  t235 = concat(0x0, ((v16314 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v16320)
  t237 = (v16360 * v16328)
  t238 = (v16377 - v16385)
  t239 = (v16397 + v16389)
  t240 = (v16033 * v16328)
  t241 = (v16423 - v16407)
  t242 = (v16407 + v16411)
  t243 = (v16411 + v16385)
  t244 = (v16469 + v16477)
  t245 = (v16425 - v16385)
  t246 = (v16544 - v16477)
  t247 = (v15989 ^ v16652)
  t248 = (v16654 * v16652)
  t249 = (v16665 >> 0x3c)
  t250 = (v16674 >> 0x20)
  t251 = (v16676 >> (zext<64>(extract<7:0>(v16667)) & 0x3f))
  t252 = (v16683 ^ v16661)
  t253 = (v16690 * v16652)
  t254 = (v16697 ^ v16099)
  t255 = (v16750 + v16701)
  t256 = (v16752 * v16321)
  t257 = (v17046 - v17009)
  t258 = (v17056 + v17009)
  t259 = (v17142 - v17149)
  t260 = (v17165 + v17157)
  t261 = (v17179 ^ v17177)
  t262 = (v17181 * v17177)
  t263 = (v17192 >> 0x3c)
  t264 = (v17201 >> 0x20)
  t265 = (v17203 >> (zext<64>(extract<7:0>(v17194)) & 0x3f))
  t266 = (v17210 ^ v17188)
  t267 = (v17229 * v17177)
  t268 = (v17242 ^ v17240)
  t269 = (v17244 * v17240)
  t270 = (v17255 >> 0x3c)
  t271 = (v17264 >> 0x20)
  t272 = (v17266 >> (zext<64>(extract<7:0>(v17257)) & 0x3f))
  t273 = (v17273 ^ v17251)
  t274 = (v17280 * v17240)
  t275 = (v17287 ^ v17236)
  t276 = (v17300 ^ v17298)
  t277 = (v17302 * v17298)
  t278 = (v17313 >> 0x3c)
  t279 = (v17322 >> 0x20)
  t280 = (v17324 >> (zext<64>(extract<7:0>(v17315)) & 0x3f))
  t281 = (v17338 ^ v17291)
  t282 = (v17331 ^ v17309)
  t283 = (v17360 * v17298)
  t284 = (v17367 ^ v17236)
  t285 = (v17380 ^ v17378)
  t286 = (v17382 * v17378)
  t287 = (v17393 >> 0x3c)
  t288 = (v17402 >> 0x20)
  t289 = (v17404 >> (zext<64>(extract<7:0>(v17395)) & 0x3f))
  t290 = (v17418 ^ v17371)
  t291 = (v17411 ^ v17389)
  t292 = (v17440 * v17378)
  t293 = (v17447 ^ v17236)
  t294 = (v17458 ^ v17451)
  t295 = (v17491 - v17221)
  t296 = (v17518 | v17347)
  t297 = (v17520 | v17467)
  t298 = concat(0x0, ((v17532 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v17538)
  t300 = (v17561 ^ v17559)
  t301 = (v17563 * v17559)
  t302 = (v17574 >> 0x3c)
  t303 = (v17583 >> 0x20)
  t304 = (v17585 >> (zext<64>(extract<7:0>(v17576)) & 0x3f))
  t305 = (v17592 ^ v17570)
  t306 = (v17599 * v17559)
  t307 = (v17606 ^ v17236)
  t308 = (v17610 - v17221)
  t309 = (v17617 - v17514)
  t310 = (v17633 + v17625)
  t311 = (v17635 * v17546)
  t312 = (v17514 + v17643)
  t313 = (v17990 + v17221)
  t314 = (v18000 - v17992)
  t315 = (v18128 - v17221)
  t316 = (v18130 - v17514)
  t317 = (v18138 - v17643)
  t318 = (v18162 + v18154)
  t319 = (v17992 + v18174)
  t320 = (v18203 + v18195)
  t321 = -(v17175)
  t322 = (v18657 * v16321)
  t323 = (v18748 - v17175)
  t324 = (v18786 + v18779)
  t325 = (v18794 - v18696)
  t326 = (v18810 + v18696)
  t327 = (v18822 | v17501)
  t328 = (v17175 + v18814)
  t329 = -(v18814)
  t330 = (v18895 * v18877)
  t331 = (v18903 + v18842)
  t332 = concat(v15059, v15060, v15061, v15062, v15063, v15064, v15065, v15066)
  t333 = (v18921 & v18919)
  t334 = (v18930 >> 0x18)
  t335 = (v18943 & v18919)
  t336 = (v18950 * 0x369afb)
  t337 = (v18961 << 0x18)
  t338 = (v18923 * 0x9565cd)
  t339 = (v18974 << 0x18)
  t340 = (v18923 * 0x369afb)
  t341 = (v18976 + v18983)
  t342 = (v18987 + v18963)
  t343 = (v18995 & v19005)
  t344 = (v19005 & v18997)
  t345 = (v19023 & v19021)
  t346 = (v19025 + v19025)
  t347 = (v18997 + v19021)
  t348 = (v19040 - v19032)
  t349 = (v19048 & v18700)
  t350 = (v19050 & v18700)
  t351 = concat(0x0, (((~(v19081) & ~(v19085)) == 1) ? 0x1 : 0x0))
  t352 = zext<?>(v19089)
  t353 = zext<?>(v19094)
  t354 = zext<?>(v19099)
  t355 = (v18970 >> 0x18)
  t356 = zext<?>(v19115)
  t357 = (v18957 >> 0x18)
  t358 = (v18917 >> 0x30)
  t359 = zext<?>(v19138)
  t360 = zext<?>(v19143)
  t361 = zext<?>(v19152)
  t362 = (v19161 >> 0x24)
  t363 = concat(0x0, (((~(v19179) & ~(v19183)) == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v19195)
  t365 = concat(extract<63:8>(v18983), 0xe4)
  t366 = (v19014 >> 0x23)
  t367 = zext<?>(v19242)
  t368 = zext<?>(v19250)
  t369 = zext<?>(v19258)
  t370 = zext<?>(v19266)
  t371 = zext<?>(v19274)
  t372 = zext<?>(v19309)
  t373 = zext<?>(v19335)
  t374 = zext<?>(v19344)
  t375 = (v19345 << 0x24)
  t376 = (v19353 | v19065)
  t377 = (v19204 - v19360)
  t378 = (v19417 * v19410)
  t379 = (v19425 + v19360)
  t380 = (v19466 * v19429)
  t381 = (v19528 | v19530)
  t382 = (v19532 | v18877)
  t383 = (v19546 * v19539)
  t384 = (v19552 + v19548)
  t385 = (v19554 * v15974)
  t386 = (v19566 | v17340)
  t387 = (v19474 + v19480)
  t388 = (v19568 | v17420)
  t389 = concat(extract<63:8>(v19575), ((v19609 == 0) ? 0x1 : 0x0))
  t390 = concat(extract<63:8>(v19575), (((v19609 == 0) ? 0x1 : 0x0) & 0xfe))
  t391 = zext<?>(v19698)
  t392 = (v19701 * v19587)
  t393 = (v19733 - v19731)
  t394 = (v19735 * v19530)
  t395 = (v19480 - v19731)
  t396 = (v19747 - v19743)
  t397 = (v19765 + v19743)
  t398 = (v19731 + v19769)
  t399 = -(v19769)
  t400 = (v19785 * v18877)
  t401 = (v19793 + v19777)
  t402 = (v19891 * v19530)
  t403 = (v19897 * v19530)
  t404 = (v19903 + v19899)
  t405 = (v19899 - v19913)
  t406 = (v19925 + v19917)
  t407 = (v19947 + v19939)
  t408 = (v19949 * v18824)
  t409 = (v19939 - v19957)
  t410 = (v19969 + v19961)
  t411 = (v19991 + v19983)
  t412 = (v19893 + v16598)
  t413 = (v20005 + v19913)
  t414 = (v20021 + v19957)
  t415 = (v20053 + v20045)
  t416 = (v20055 + v18217)
  t417 = extract<63:56>(v2048)
  t418 = extract<55:48>(v2048)
  t419 = extract<47:40>(v2048)
  t420 = extract<39:32>(v2048)
  t421 = extract<31:24>(v2048)
  t422 = extract<23:16>(v2048)
  t423 = extract<15:8>(v2048)
  t424 = extract<63:56>(v2050)
  t425 = extract<55:48>(v2050)
  t426 = extract<47:40>(v2050)
  t427 = extract<39:32>(v2050)
  t428 = extract<31:24>(v2050)
  t429 = extract<23:16>(v2050)
  t430 = extract<15:8>(v2050)
  t431 = extract<63:56>(v2054)
  t432 = extract<55:48>(v2054)
  t433 = extract<47:40>(v2054)
  t434 = extract<39:32>(v2054)
  t435 = extract<31:24>(v2054)
  t436 = extract<23:16>(v2054)
  t437 = extract<15:8>(v2054)
  t438 = extract<63:56>(v2058)
  t439 = extract<55:48>(v2058)
  t440 = extract<47:40>(v2058)
  t441 = extract<39:32>(v2058)
  t442 = extract<31:24>(v2058)
  t443 = extract<23:16>(v2058)
  t444 = extract<15:8>(v2058)
  t445 = extract<63:56>(v2056)
  t446 = extract<55:48>(v2056)
  t447 = extract<47:40>(v2056)
  t448 = extract<39:32>(v2056)
  t449 = extract<31:24>(v2056)
  t450 = extract<23:16>(v2056)
  t451 = extract<15:8>(v2056)
  t452 = extract<63:56>(v2051)
  t453 = extract<55:48>(v2051)
  t454 = extract<47:40>(v2051)
  t455 = extract<39:32>(v2051)
  t456 = extract<31:24>(v2051)
  t457 = extract<23:16>(v2051)
  t458 = extract<15:8>(v2051)
  t459 = extract<63:56>(v2053)
  t460 = extract<55:48>(v2053)
  t461 = extract<47:40>(v2053)
  t462 = extract<39:32>(v2053)
  t463 = extract<31:24>(v2053)
  t464 = extract<23:16>(v2053)
  t465 = extract<15:8>(v2053)
  t466 = extract<63:56>(v2055)
  t467 = extract<55:48>(v2055)
  t468 = extract<47:40>(v2055)
  t469 = extract<39:32>(v2055)
  t470 = extract<31:24>(v2055)
  t471 = extract<23:16>(v2055)
  t472 = extract<15:8>(v2055)
  t473 = extract<63:56>(v2057)
  t474 = extract<55:48>(v2057)
  t475 = extract<47:40>(v2057)
  t476 = extract<39:32>(v2057)
  t477 = extract<31:24>(v2057)
  t478 = extract<23:16>(v2057)
  t479 = extract<15:8>(v2057)
  t480 = extract<63:56>(v2403)
  t481 = extract<55:48>(v2403)
  t482 = extract<47:40>(v2403)
  t483 = extract<39:32>(v2403)
  t484 = extract<31:24>(v2403)
  t485 = extract<23:16>(v2403)
  t486 = extract<15:8>(v2403)
  t487 = extract<63:56>(v2059)
  t488 = extract<55:48>(v2059)
  t489 = extract<47:40>(v2059)
  t490 = extract<39:32>(v2059)
  t491 = extract<31:24>(v2059)
  t492 = extract<23:16>(v2059)
  t493 = extract<15:8>(v2059)
  t494 = extract<63:56>(v2049)
  t495 = extract<55:48>(v2049)
  t496 = extract<47:40>(v2049)
  t497 = extract<39:32>(v2049)
  t498 = extract<31:24>(v2049)
  t499 = extract<23:16>(v2049)
  t500 = extract<15:8>(v2049)
  t501 = extract<63:56>(v2980)
  t502 = extract<55:48>(v2980)
  t503 = extract<47:40>(v2980)
  t504 = extract<39:32>(v2980)
  t505 = extract<31:24>(v2980)
  t506 = extract<23:16>(v2980)
  t507 = extract<15:8>(v2980)
  t508 = extract<63:56>(v2993)
  t509 = extract<55:48>(v2993)
  t510 = extract<47:40>(v2993)
  t511 = extract<39:32>(v2993)
  t512 = extract<31:24>(v2993)
  t513 = extract<23:16>(v2993)
  t514 = extract<15:8>(v2993)
  t515 = extract<63:56>(v3008)
  t516 = extract<55:48>(v3008)
  t517 = extract<47:40>(v3008)
  t518 = extract<39:32>(v3008)
  t519 = extract<31:24>(v3008)
  t520 = extract<23:16>(v3008)
  t521 = extract<15:8>(v3008)
  t522 = extract<63:56>(v3021)
  t523 = extract<55:48>(v3021)
  t524 = extract<47:40>(v3021)
  t525 = extract<39:32>(v3021)
  t526 = extract<31:24>(v3021)
  t527 = extract<23:16>(v3021)
  t528 = extract<15:8>(v3021)
  t529 = extract<63:56>(v3047)
  t530 = extract<55:48>(v3047)
  t531 = extract<47:40>(v3047)
  t532 = extract<39:32>(v3047)
  t533 = extract<31:24>(v3047)
  t534 = extract<23:16>(v3047)
  t535 = extract<15:8>(v3047)
  t536 = extract<63:56>(v3075)
  t537 = extract<55:48>(v3075)
  t538 = extract<47:40>(v3075)
  t539 = extract<39:32>(v3075)
  t540 = extract<31:24>(v3075)
  t541 = extract<23:16>(v3075)
  t542 = extract<15:8>(v3075)
  t543 = extract<63:56>(v3088)
  t544 = extract<55:48>(v3088)
  t545 = extract<47:40>(v3088)
  t546 = extract<39:32>(v3088)
  t547 = extract<31:24>(v3088)
  t548 = extract<23:16>(v3088)
  t549 = extract<15:8>(v3088)
  t550 = extract<63:56>(v3101)
  t551 = extract<55:48>(v3101)
  t552 = extract<47:40>(v3101)
  t553 = extract<39:32>(v3101)
  t554 = extract<31:24>(v3101)
  t555 = extract<23:16>(v3101)
  t556 = extract<15:8>(v3101)
  t557 = extract<63:56>(v3114)
  t558 = extract<55:48>(v3114)
  t559 = extract<47:40>(v3114)
  t560 = extract<39:32>(v3114)
  t561 = extract<31:24>(v3114)
  t562 = extract<23:16>(v3114)
  t563 = extract<15:8>(v3114)
  t564 = extract<63:56>(v3604)
  t565 = extract<55:48>(v3604)
  t566 = extract<47:40>(v3604)
  t567 = extract<39:32>(v3604)
  t568 = extract<31:24>(v3604)
  t569 = extract<23:16>(v3604)
  t570 = extract<15:8>(v3604)
  t571 = extract<63:56>(v3073)
  t572 = extract<55:48>(v3073)
  t573 = extract<47:40>(v3073)
  t574 = extract<39:32>(v3073)
  t575 = extract<31:24>(v3073)
  t576 = extract<23:16>(v3073)
  t577 = extract<15:8>(v3073)
  t578 = (v3789 - v3780)
  t579 = ((extract<31:0>(v3803) + 0x1e04a67) + zext<?>(v3812))
  t580 = (extract<31:0>(v6592) & extract<31:0>(v6601))
  t581 = (v6643 - v6636)
  t582 = ((extract<31:0>(v6659) + extract<31:0>(v6650)) + zext<?>(v6668))
  t583 = (v6643 - v6683)
  t584 = (v6674 - (v6608 + zext<?>(v6692)))
  t585 = extract<63:56>(v6869)
  t586 = extract<55:48>(v6869)
  t587 = extract<47:40>(v6869)
  t588 = extract<39:32>(v6869)
  t589 = extract<31:24>(v6869)
  t590 = extract<23:16>(v6869)
  t591 = extract<15:8>(v6869)
  t592 = extract<63:56>(v7334)
  t593 = extract<55:48>(v7334)
  t594 = extract<47:40>(v7334)
  t595 = extract<39:32>(v7334)
  t596 = extract<31:24>(v7334)
  t597 = extract<23:16>(v7334)
  t598 = extract<15:8>(v7334)
  t599 = extract<63:56>(v7359)
  t600 = extract<55:48>(v7359)
  t601 = extract<47:40>(v7359)
  t602 = extract<39:32>(v7359)
  t603 = extract<31:24>(v7359)
  t604 = extract<23:16>(v7359)
  t605 = extract<15:8>(v7359)
  t606 = extract<31:0>(v7566)
  t607 = extract<63:56>(v7715)
  t608 = extract<55:48>(v7715)
  t609 = extract<47:40>(v7715)
  t610 = extract<39:32>(v7715)
  t611 = extract<31:24>(v7715)
  t612 = extract<23:16>(v7715)
  t613 = extract<15:8>(v7715)
  t614 = extract<63:56>(v7750)
  t615 = extract<55:48>(v7750)
  t616 = extract<47:40>(v7750)
  t617 = extract<39:32>(v7750)
  t618 = extract<31:24>(v7750)
  t619 = extract<23:16>(v7750)
  t620 = extract<15:8>(v7750)
  t621 = extract<63:56>(v7785)
  t622 = extract<55:48>(v7785)
  t623 = extract<47:40>(v7785)
  t624 = extract<39:32>(v7785)
  t625 = extract<31:24>(v7785)
  t626 = extract<23:16>(v7785)
  t627 = extract<15:8>(v7785)
  t628 = extract<63:56>(v7820)
  t629 = extract<55:48>(v7820)
  t630 = extract<47:40>(v7820)
  t631 = extract<39:32>(v7820)
  t632 = extract<31:24>(v7820)
  t633 = extract<23:16>(v7820)
  t634 = extract<15:8>(v7820)
  t635 = (extract<31:0>(v7988) & 0x3d474a3a)
  t636 = (v7962 - v7955)
  t637 = (extract<31:0>(v8020) | v7995)
  t638 = (v7955 - v7948)
  t639 = extract<63:56>(v8053)
  t640 = extract<55:48>(v8053)
  t641 = extract<47:40>(v8053)
  t642 = extract<39:32>(v8053)
  t643 = extract<31:24>(v8053)
  t644 = extract<23:16>(v8053)
  t645 = extract<15:8>(v8053)
  t646 = extract<63:56>(v7097)
  t647 = extract<55:48>(v7097)
  t648 = extract<47:40>(v7097)
  t649 = extract<39:32>(v7097)
  t650 = extract<31:24>(v7097)
  t651 = extract<23:16>(v7097)
  t652 = extract<15:8>(v7097)
  t653 = extract<63:56>(v8090)
  t654 = extract<55:48>(v8090)
  t655 = extract<47:40>(v8090)
  t656 = extract<39:32>(v8090)
  t657 = extract<31:24>(v8090)
  t658 = extract<23:16>(v8090)
  t659 = extract<15:8>(v8090)
  t660 = extract<63:56>(v8103)
  t661 = extract<55:48>(v8103)
  t662 = extract<47:40>(v8103)
  t663 = extract<39:32>(v8103)
  t664 = extract<31:24>(v8103)
  t665 = extract<23:16>(v8103)
  t666 = extract<15:8>(v8103)
  t667 = extract<63:56>(v7558)
  t668 = extract<55:48>(v7558)
  t669 = extract<47:40>(v7558)
  t670 = extract<39:32>(v7558)
  t671 = extract<31:24>(v7558)
  t672 = extract<23:16>(v7558)
  t673 = extract<15:8>(v7558)
  t674 = extract<63:56>(v8138)
  t675 = extract<55:48>(v8138)
  t676 = extract<47:40>(v8138)
  t677 = extract<39:32>(v8138)
  t678 = extract<31:24>(v8138)
  t679 = extract<23:16>(v8138)
  t680 = extract<15:8>(v8138)
  t681 = extract<63:56>(v8151)
  t682 = extract<55:48>(v8151)
  t683 = extract<47:40>(v8151)
  t684 = extract<39:32>(v8151)
  t685 = extract<31:24>(v8151)
  t686 = extract<23:16>(v8151)
  t687 = extract<15:8>(v8151)
  t688 = extract<63:56>(v8164)
  t689 = extract<55:48>(v8164)
  t690 = extract<47:40>(v8164)
  t691 = extract<39:32>(v8164)
  t692 = extract<31:24>(v8164)
  t693 = extract<23:16>(v8164)
  t694 = extract<15:8>(v8164)
  t695 = extract<63:56>(v8177)
  t696 = extract<55:48>(v8177)
  t697 = extract<47:40>(v8177)
  t698 = extract<39:32>(v8177)
  t699 = extract<31:24>(v8177)
  t700 = extract<23:16>(v8177)
  t701 = extract<15:8>(v8177)
  t702 = (extract<31:0>(v7981) + zext<?>(v8032))
  t703 = (v8192 - v8022)
  t704 = (v8201 + 0x1ea3a51d)
  t705 = extract<63:56>(v8333)
  t706 = extract<55:48>(v8333)
  t707 = extract<47:40>(v8333)
  t708 = extract<39:32>(v8333)
  t709 = extract<31:24>(v8333)
  t710 = extract<23:16>(v8333)
  t711 = extract<15:8>(v8333)
  t712 = extract<63:56>(v8740)
  t713 = extract<55:48>(v8740)
  t714 = extract<47:40>(v8740)
  t715 = extract<39:32>(v8740)
  t716 = extract<31:24>(v8740)
  t717 = extract<23:16>(v8740)
  t718 = extract<15:8>(v8740)
  t719 = extract<63:56>(v8955)
  t720 = extract<55:48>(v8955)
  t721 = extract<47:40>(v8955)
  t722 = extract<39:32>(v8955)
  t723 = extract<31:24>(v8955)
  t724 = extract<23:16>(v8955)
  t725 = extract<15:8>(v8955)
  t726 = extract<63:56>(v8968)
  t727 = extract<55:48>(v8968)
  t728 = extract<47:40>(v8968)
  t729 = extract<39:32>(v8968)
  t730 = extract<31:24>(v8968)
  t731 = extract<23:16>(v8968)
  t732 = extract<15:8>(v8968)
  t733 = extract<63:56>(v8983)
  t734 = extract<55:48>(v8983)
  t735 = extract<47:40>(v8983)
  t736 = extract<39:32>(v8983)
  t737 = extract<31:24>(v8983)
  t738 = extract<23:16>(v8983)
  t739 = extract<15:8>(v8983)
  t740 = extract<63:56>(v8996)
  t741 = extract<55:48>(v8996)
  t742 = extract<47:40>(v8996)
  t743 = extract<39:32>(v8996)
  t744 = extract<31:24>(v8996)
  t745 = extract<23:16>(v8996)
  t746 = extract<15:8>(v8996)
  t747 = extract<63:56>(v9022)
  t748 = extract<55:48>(v9022)
  t749 = extract<47:40>(v9022)
  t750 = extract<39:32>(v9022)
  t751 = extract<31:24>(v9022)
  t752 = extract<23:16>(v9022)
  t753 = extract<15:8>(v9022)
  t754 = extract<63:56>(v9050)
  t755 = extract<55:48>(v9050)
  t756 = extract<47:40>(v9050)
  t757 = extract<39:32>(v9050)
  t758 = extract<31:24>(v9050)
  t759 = extract<23:16>(v9050)
  t760 = extract<15:8>(v9050)
  t761 = extract<63:56>(v9063)
  t762 = extract<55:48>(v9063)
  t763 = extract<47:40>(v9063)
  t764 = extract<39:32>(v9063)
  t765 = extract<31:24>(v9063)
  t766 = extract<23:16>(v9063)
  t767 = extract<15:8>(v9063)
  t768 = extract<63:56>(v9076)
  t769 = extract<55:48>(v9076)
  t770 = extract<47:40>(v9076)
  t771 = extract<39:32>(v9076)
  t772 = extract<31:24>(v9076)
  t773 = extract<23:16>(v9076)
  t774 = extract<15:8>(v9076)
  t775 = extract<63:56>(v9089)
  t776 = extract<55:48>(v9089)
  t777 = extract<47:40>(v9089)
  t778 = extract<39:32>(v9089)
  t779 = extract<31:24>(v9089)
  t780 = extract<23:16>(v9089)
  t781 = extract<15:8>(v9089)
  t782 = extract<63:56>(v9579)
  t783 = extract<55:48>(v9579)
  t784 = extract<47:40>(v9579)
  t785 = extract<39:32>(v9579)
  t786 = extract<31:24>(v9579)
  t787 = extract<23:16>(v9579)
  t788 = extract<15:8>(v9579)
  t789 = extract<63:56>(v9048)
  t790 = extract<55:48>(v9048)
  t791 = extract<47:40>(v9048)
  t792 = extract<39:32>(v9048)
  t793 = extract<31:24>(v9048)
  t794 = extract<23:16>(v9048)
  t795 = extract<15:8>(v9048)
  t796 = extract<31:0>(v9778)
  t797 = (extract<31:0>(v12567) & extract<31:0>(v12576))
  t798 = (v12618 - v12611)
  t799 = ((extract<31:0>(v12634) + extract<31:0>(v12625)) + zext<?>(v12643))
  t800 = (v12618 - v12658)
  t801 = (v12649 - (v12583 + zext<?>(v12667)))
  t802 = extract<63:56>(v12844)
  t803 = extract<55:48>(v12844)
  t804 = extract<47:40>(v12844)
  t805 = extract<39:32>(v12844)
  t806 = extract<31:24>(v12844)
  t807 = extract<23:16>(v12844)
  t808 = extract<15:8>(v12844)
  t809 = extract<31:0>(v13541)
  t810 = extract<63:56>(v13690)
  t811 = extract<55:48>(v13690)
  t812 = extract<47:40>(v13690)
  t813 = extract<39:32>(v13690)
  t814 = extract<31:24>(v13690)
  t815 = extract<23:16>(v13690)
  t816 = extract<15:8>(v13690)
  t817 = (extract<31:0>(v13963) & 0x3d474a3a)
  t818 = (v13937 - v13930)
  t819 = (extract<31:0>(v13995) | v13970)
  t820 = (v13930 - v13923)
  t821 = extract<63:56>(v14028)
  t822 = extract<55:48>(v14028)
  t823 = extract<47:40>(v14028)
  t824 = extract<39:32>(v14028)
  t825 = extract<31:24>(v14028)
  t826 = extract<23:16>(v14028)
  t827 = extract<15:8>(v14028)
  t828 = extract<63:56>(v13072)
  t829 = extract<55:48>(v13072)
  t830 = extract<47:40>(v13072)
  t831 = extract<39:32>(v13072)
  t832 = extract<31:24>(v13072)
  t833 = extract<23:16>(v13072)
  t834 = extract<15:8>(v13072)
  t835 = extract<63:56>(v13533)
  t836 = extract<55:48>(v13533)
  t837 = extract<47:40>(v13533)
  t838 = extract<39:32>(v13533)
  t839 = extract<31:24>(v13533)
  t840 = extract<23:16>(v13533)
  t841 = extract<15:8>(v13533)
  t842 = extract<63:56>(v13598)
  t843 = extract<55:48>(v13598)
  t844 = extract<47:40>(v13598)
  t845 = extract<39:32>(v13598)
  t846 = extract<31:24>(v13541)
  t847 = extract<23:16>(v13541)
  t848 = extract<15:8>(v13541)
  t849 = extract<63:56>(v14113)
  t850 = extract<55:48>(v14113)
  t851 = extract<47:40>(v14113)
  t852 = extract<39:32>(v14113)
  t853 = extract<31:24>(v14113)
  t854 = extract<23:16>(v14113)
  t855 = extract<15:8>(v14113)
  t856 = (extract<31:0>(v13956) + zext<?>(v14007))
  t857 = (v14167 - v13997)
  t858 = (v14176 + 0x1ea3a51d)
  t859 = extract<63:56>(v14308)
  t860 = extract<55:48>(v14308)
  t861 = extract<47:40>(v14308)
  t862 = extract<39:32>(v14308)
  t863 = extract<31:24>(v14308)
  t864 = extract<23:16>(v14308)
  t865 = extract<15:8>(v14308)
  t866 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v14317, v14318, v14319, v14320, v14321, v14322, v14323, v14324)
  t867 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t868 = concat(v14116, v14117, v14118, v14119, v14120, v14121, v14122, v14123, v14103, v14104, v14105, v14106, v14107, v14108, v14109, v14110)
  t869 = concat(v14092, v14093, v14094, v14095, v14096, v14097, v14098, v14099, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t870 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v14042, v14043, v14044, v14045, v14046, v14047, v14048, v14049)
  t871 = concat(v14031, v14032, v14033, v14034, v14035, v14036, v14037, v14038, v14018, v14019, v14020, v14021, v14022, v14023, v14024, v14025)
  t872 = extract<63:56>(v14715)
  t873 = extract<55:48>(v14715)
  t874 = extract<47:40>(v14715)
  t875 = extract<39:32>(v14715)
  t876 = extract<31:24>(v14715)
  t877 = extract<23:16>(v14715)
  t878 = extract<15:8>(v14715)
  t879 = extract<31:0>(v15652)
  t880 = (v15656 & 0x3fffff)
  t881 = (v15667 & 0x3fffff)
  t882 = extract<63:56>(v15652)
  t883 = extract<55:48>(v15652)
  t884 = extract<47:40>(v15652)
  t885 = extract<39:32>(v15652)
  t886 = extract<31:24>(v15652)
  t887 = extract<23:16>(v15652)
  t888 = extract<15:8>(v15652)
  t889 = extract<31:0>(v15702)
  t890 = (v15709 & 0x3fffff)
  t891 = (v15747 & 0x3fffff)
  t892 = extract<31:0>(v15789)
  t893 = extract<63:56>(v15876)
  t894 = extract<55:48>(v15876)
  t895 = extract<47:40>(v15876)
  t896 = extract<39:32>(v15876)
  t897 = extract<31:24>(v15876)
  t898 = extract<23:16>(v15876)
  t899 = extract<15:8>(v15876)
  t900 = extract<63:56>(v15974)
  t901 = extract<55:48>(v15974)
  t902 = extract<47:40>(v15974)
  t903 = extract<39:32>(v15974)
  t904 = extract<31:24>(v15974)
  t905 = extract<23:16>(v15974)
  t906 = extract<15:8>(v15974)
  t907 = extract<7:0>(v15974)
  t908 = zext<?>(v15987)
  t909 = extract<63:56>(v16196)
  t910 = extract<55:48>(v16196)
  t911 = extract<47:40>(v16196)
  t912 = extract<39:32>(v16196)
  t913 = extract<31:24>(v16196)
  t914 = extract<23:16>(v16196)
  t915 = extract<15:8>(v16196)
  t916 = (v16299 - v16306)
  t917 = (extract<31:0>(v16318) & extract<31:0>(v16246))
  t918 = extract<63:56>(v16321)
  t919 = extract<55:48>(v16321)
  t920 = extract<47:40>(v16321)
  t921 = extract<39:32>(v16321)
  t922 = extract<31:24>(v16320)
  t923 = extract<23:16>(v16320)
  t924 = extract<15:8>(v16320)
  t925 = extract<63:56>(v16435)
  t926 = extract<55:48>(v16435)
  t927 = extract<47:40>(v16435)
  t928 = extract<39:32>(v16435)
  t929 = extract<31:24>(v16435)
  t930 = extract<23:16>(v16435)
  t931 = extract<15:8>(v16435)
  t932 = extract<63:56>(v16454)
  t933 = extract<55:48>(v16454)
  t934 = extract<47:40>(v16454)
  t935 = extract<39:32>(v16454)
  t936 = extract<31:24>(v16454)
  t937 = extract<23:16>(v16454)
  t938 = extract<15:8>(v16454)
  t939 = extract<63:56>(v16481)
  t940 = extract<55:48>(v16481)
  t941 = extract<47:40>(v16481)
  t942 = extract<39:32>(v16481)
  t943 = extract<31:24>(v16481)
  t944 = extract<23:16>(v16481)
  t945 = extract<15:8>(v16481)
  t946 = extract<63:56>(v16994)
  t947 = extract<55:48>(v16994)
  t948 = extract<47:40>(v16994)
  t949 = extract<39:32>(v16994)
  t950 = extract<31:24>(v16994)
  t951 = extract<23:16>(v16994)
  t952 = extract<15:8>(v16994)
  t953 = extract<63:56>(v17340)
  t954 = extract<55:48>(v17340)
  t955 = extract<47:40>(v17340)
  t956 = extract<39:32>(v17340)
  t957 = extract<31:24>(v17340)
  t958 = extract<23:16>(v17340)
  t959 = extract<15:8>(v17340)
  t960 = extract<63:56>(v17420)
  t961 = extract<55:48>(v17420)
  t962 = extract<47:40>(v17420)
  t963 = extract<39:32>(v17420)
  t964 = extract<31:24>(v17420)
  t965 = extract<23:16>(v17420)
  t966 = extract<15:8>(v17420)
  t967 = extract<63:56>(v17460)
  t968 = extract<55:48>(v17460)
  t969 = extract<47:40>(v17460)
  t970 = extract<39:32>(v17460)
  t971 = extract<31:24>(v17460)
  t972 = extract<23:16>(v17460)
  t973 = extract<15:8>(v17460)
  t974 = (extract<31:0>(v17536) & 0x1)
  t975 = extract<63:56>(v17539)
  t976 = extract<55:48>(v17539)
  t977 = extract<47:40>(v17539)
  t978 = extract<39:32>(v17539)
  t979 = extract<31:24>(v17538)
  t980 = extract<23:16>(v17538)
  t981 = extract<15:8>(v17538)
  t982 = extract<63:56>(v18217)
  t983 = extract<55:48>(v18217)
  t984 = extract<47:40>(v18217)
  t985 = extract<39:32>(v18217)
  t986 = extract<31:24>(v18217)
  t987 = extract<23:16>(v18217)
  t988 = extract<15:8>(v18217)
  t989 = extract<63:56>(v18824)
  t990 = extract<55:48>(v18824)
  t991 = extract<47:40>(v18824)
  t992 = extract<39:32>(v18824)
  t993 = extract<31:24>(v18824)
  t994 = extract<23:16>(v18824)
  t995 = extract<15:8>(v18824)
  t996 = extract<63:56>(v18877)
  t997 = extract<55:48>(v18877)
  t998 = extract<47:40>(v18877)
  t999 = extract<39:32>(v18877)
  t1000 = extract<31:24>(v18877)
  t1001 = extract<23:16>(v18877)
  t1002 = extract<15:8>(v18877)
  t1003 = (v19065 - v19058)
  t1004 = (extract<31:0>(v18950) * 0x9565cd)
  t1005 = (extract<31:0>(v18923) * 0xff96d3)
  t1006 = (v19094 + v19089)
  t1007 = (extract<31:0>(v19108) + v19099)
  t1008 = (extract<31:0>(v19131) * 0x369afb)
  t1009 = (v19138 + extract<31:0>(v19124))
  t1010 = (v19143 + v19115)
  t1011 = (v18983 - v19007)
  t1012 = (v19014 - v19007)
  t1013 = ((extract<31:0>(v19185) + v19152) + zext<?>(v19189))
  t1014 = extract<63:56>(v19208)
  t1015 = extract<55:48>(v19208)
  t1016 = extract<47:40>(v19208)
  t1017 = extract<39:32>(v19208)
  t1018 = extract<31:24>(v19208)
  t1019 = extract<23:16>(v19208)
  t1020 = extract<15:8>(v19208)
  t1021 = (v19195 << 0xd)
  t1022 = (extract<31:0>(v19233) | v19242)
  t1023 = (v19250 & 0xe2c2896)
  t1024 = (v19258 | extract<31:0>(v19087))
  t1025 = (v19195 << 0xc)
  t1026 = (v19058 - v19282)
  t1027 = ((extract<31:0>(v19163) + v19274) + zext<?>(v19286))
  t1028 = (v19309 - v19266)
  t1029 = (v19335 + 0x716144b)
  t1030 = extract<63:56>(v19613)
  t1031 = extract<55:48>(v19613)
  t1032 = extract<47:40>(v19613)
  t1033 = extract<39:32>(v19613)
  t1034 = extract<31:24>(v19613)
  t1035 = extract<23:16>(v19613)
  t1036 = extract<15:8>(v19613)
  t1037 = extract<63:56>(v18907)
  t1038 = extract<55:48>(v18907)
  t1039 = extract<47:40>(v18907)
  t1040 = extract<39:32>(v18907)
  t1041 = extract<31:24>(v18907)
  t1042 = extract<23:16>(v18907)
  t1043 = extract<15:8>(v18907)
  t1044 = extract<63:56>(v19431)
  t1045 = extract<55:48>(v19431)
  t1046 = extract<47:40>(v19431)
  t1047 = extract<39:32>(v19431)
  t1048 = extract<31:24>(v19431)
  t1049 = extract<23:16>(v19431)
  t1050 = extract<15:8>(v19431)
  t1051 = extract<63:56>(v19575)
  t1052 = extract<55:48>(v19575)
  t1053 = extract<47:40>(v19575)
  t1054 = extract<39:32>(v19575)
  t1055 = extract<31:24>(v19575)
  t1056 = extract<23:16>(v19575)
  t1057 = extract<15:8>(v19575)
  t1058 = extract<63:56>(v19562)
  t1059 = extract<55:48>(v19562)
  t1060 = extract<47:40>(v19562)
  t1061 = extract<39:32>(v19562)
  t1062 = extract<31:24>(v19562)
  t1063 = extract<23:16>(v19562)
  t1064 = extract<15:8>(v19562)
  t1065 = (((v19609 == 0) ? 0x1 : 0x0) & 0xfe)
  t1066 = zext<?>(v19697)
  t1067 = extract<63:56>(v19712)
  t1068 = extract<55:48>(v19712)
  t1069 = extract<47:40>(v19712)
  t1070 = extract<39:32>(v19712)
  t1071 = extract<31:24>(v19712)
  t1072 = extract<23:16>(v19712)
  t1073 = extract<15:8>(v19712)
  t1074 = extract<63:56>(v19797)
  t1075 = extract<55:48>(v19797)
  t1076 = extract<47:40>(v19797)
  t1077 = extract<39:32>(v19797)
  t1078 = extract<31:24>(v19797)
  t1079 = extract<23:16>(v19797)
  t1080 = extract<15:8>(v19797)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ffc52d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a0c2b5: mov rbp, rsp
    rbp = v2770;

    // 0x140a0c2bf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a0c2ca: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140a0c2d2: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x140a0c2f9: mov rdi, rdx
    rdi = v2835;

    // 0x140a0c30e: mov rbx, rdx
    rbx = v2856;

    // 0x140a0c322: mov rdx, rcx
    rdx = v2807;

    // 0x140a0c32e: mov r13, rdi
    r13 = v2837;

    // 0x140a0c33f: mov rdi, rcx
    rdi = v2913;

    // 0x140a0c352: imul r8, rax
    r8 = v2933;

    // 0x140a0c376: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140a0c37f: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140a0c390: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140a0c39c: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140a0c3ab: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140a0c3ba: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140a0c3c9: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140a0c3d8: mov r14, qword ptr [r12 + 0xf8]
    r14 = v2053;

    // 0x140a0c3e0: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x140a0c3ef: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140a0c3fe: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140a0c40a: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140a0c434: mov rdi, rcx
    rdi = v2913;

    // 0x140a0c447: imul r8, rax
    r8 = v3161;

    // 0x140a0c45b: mov rsi, qword ptr [rdi + rsi]
    rsi = v2972;

    // 0x140a0c473: mov rdi, rcx
    rdi = v2913;

    // 0x140a0c486: imul r8, rax
    r8 = v3225;

    // 0x140a0c49a: mov rsi, qword ptr [rdi + rsi]
    rsi = v2972;

    // 0x140a0c4b2: mov rdi, rcx
    rdi = v2913;

    // 0x140a0c4c5: imul r8, rax
    r8 = v3289;

    // 0x140a0c4d9: mov rsi, qword ptr [rdi + rsi]
    rsi = v2972;

    // 0x140a0c4f1: mov rdi, rcx
    rdi = v2913;

    // 0x140a0c504: imul r8, rax
    r8 = v3353;

    // 0x140a0c518: mov rsi, qword ptr [rdi + rsi]
    rsi = v2972;

    // 0x140a0c530: mov rdi, rcx
    rdi = v2913;

    // 0x140a0c543: imul r8, rax
    r8 = v3417;

    // 0x140a0c56a: imul r8, rax
    r8 = v3464;

    // 0x140a0c59c: mov r15, rax
    r15 = v3539;

    // 0x140a0c5df: imul rsi, r14
    rsi = t1;

    // 0x140a0c5ed: add rsi, qword ptr [rcx + rdi]
    rsi = t2;

    // 0x140a0c5f8: mov rax, r9
    rax = v2805;

    // 0x140a0c602: mov r11, r9
    r11 = v2805;

    // 0x140a0c616: mov r9, rdx
    r9 = v2881;

    // 0x140a0c640: sub rcx, rsi
    rcx = v3690;

    // 0x140a0c654: add rdi, rsi
    rdi = v3677;

    // 0x140a0c657: lea rcx, [rdi + rbp]
    rcx = v2782;

    // 0x140a0c666: mov rdi, qword ptr [rdi + rcx]
    rdi = v2972;

    // 0x140a0c67b: mov rbx, r14
    rbx = v3073;

    // 0x140a0c685: mov rcx, r14
    rcx = v3073;

    // 0x140a0c688: and rcx, rdx
    rcx = t3;

    // 0x140a0c68b: lea rsi, [rdi + r14]
    rsi = t4;

    // 0x140a0c68f: and rsi, rdx
    rsi = t5;

    // 0x140a0c696: shr rbx, 0x26
    rbx = t6;

    // 0x140a0c69d: adc ebx, edi
    rbx = t7;

    // 0x140a0c69f: shl rbx, 0x26
    rbx = t8;

    // 0x140a0c6a3: or rbx, rsi
    rbx = t9;

    // 0x140a0c6e7: mov r15, r8
    r15 = v3911;

    // 0x140a0c6ea: xor r15, r14
    r15 = v3913;

    // 0x140a0c6f1: mov rcx, r15
    rcx = v3924;

    // 0x140a0c6f8: mov rdi, r15
    rdi = v3924;

    // 0x140a0c716: mov r13, r8
    r13 = v3911;

    // 0x140a0c719: xor r13, r12
    r13 = v3971;

    // 0x140a0c720: mov rcx, r13
    rcx = v3982;

    // 0x140a0c727: mov r15, r13
    r15 = v3982;

    // 0x140a0c749: mov r12, r8
    r12 = v3911;

    // 0x140a0c750: xor r12, r14
    r12 = v4033;

    // 0x140a0c757: mov rcx, r12
    rcx = v4055;

    // 0x140a0c75e: mov r13, r12
    r13 = v4055;

    // 0x140a0c790: mov r14, qword ptr [rbp - 0x58]
    r14 = v3509;

    // 0x140a0c794: mov r10, qword ptr [rbp - 0x10]
    r10 = v2856;

    // 0x140a0c798: or r14, r10
    r14 = v4131;

    // 0x140a0c79f: mov r13, rsi
    r13 = v4142;

    // 0x140a0c7a2: sub r13, rbx
    r13 = t10;

    // 0x140a0c7a5: imul r13, r14
    r13 = v4146;

    // 0x140a0c7d0: xor r8, r9
    r8 = v4201;

    // 0x140a0c7d7: mov rcx, r8
    rcx = v4210;

    // 0x140a0c7de: mov rsi, r8
    rsi = v4210;

    // 0x140a0c80f: mov r9, qword ptr [rbp - 0x28]
    r9 = v3892;

    // 0x140a0c817: mov rsi, rax
    rsi = v4275;

    // 0x140a0c81e: add r9, r15
    r9 = v4177;

    // 0x140a0c82b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3650;

    // 0x140a0c83f: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3539;

    // 0x140a0c84a: sub r11, r9
    r11 = v3640;

    // 0x140a0c864: add r9, rdi
    r9 = v4369;

    // 0x140a0c86b: add r9, rcx
    r9 = v4371;

    // 0x140a0c86e: sub rax, rcx
    rax = v4361;

    // 0x140a0c88b: mov r8, qword ptr [rbp - 0x30]
    r8 = v3843;

    // 0x140a0c8a3: mov rax, rdi
    rax = v4369;

    // 0x140a0c8b0: sub rax, rcx
    rax = v4446;

    // 0x140a0c8b3: imul rax, r14
    rax = v4454;

    // 0x140a0c8b7: mov rdi, rax
    rdi = v4462;

    // 0x140a0c8ca: add rsi, rcx
    rsi = v4444;

    // 0x140a0c8cd: sub rax, rcx
    rax = v4477;

    // 0x140a0c928: mov rdx, rcx
    rdx = v4584;

    // 0x140a0c935: mov r10, qword ptr [rbp - 0x60]
    r10 = v3006;

    // 0x140a0c939: mov rdi, r10
    rdi = v4596;

    // 0x140a0c943: mov rcx, rdi
    rcx = v4607;

    // 0x140a0c94a: mov rbx, rdi
    rbx = v4607;

    // 0x140a0c954: mov r8, qword ptr [rbp - 0x20]
    r8 = v2837;

    // 0x140a0c95c: add rdx, rsi
    rdx = v4592;

    // 0x140a0c977: mov rsi, r10
    rsi = v4596;

    // 0x140a0c981: mov rcx, rsi
    rcx = v4683;

    // 0x140a0c988: mov r11, rsi
    r11 = v4683;

    // 0x140a0c9a6: mov rsi, r10
    rsi = v4596;

    // 0x140a0c9a9: mov rdx, r10
    rdx = v4596;

    // 0x140a0c9b3: mov rcx, rsi
    rcx = v4743;

    // 0x140a0c9ba: mov r14, rsi
    r14 = v4743;

    // 0x140a0c9e5: mov rsi, rdx
    rsi = v4734;

    // 0x140a0c9ef: mov rcx, rsi
    rcx = v4811;

    // 0x140a0c9f6: mov rdi, rsi
    rdi = v4811;

    // 0x140a0ca45: mov rsi, rdx
    rsi = v4734;

    // 0x140a0ca4f: mov rcx, rsi
    rcx = v4922;

    // 0x140a0ca56: mov rdi, rsi
    rdi = v4922;

    // 0x140a0ca8c: mov rsi, r11
    rsi = v4986;

    // 0x140a0ca96: mov rcx, rsi
    rcx = v5001;

    // 0x140a0ca9d: mov r8, rsi
    r8 = v5001;

    // 0x140a0cabf: mov rsi, r11
    rsi = v4986;

    // 0x140a0cac9: mov rcx, rsi
    rcx = v5063;

    // 0x140a0cad0: mov r10, rsi
    r10 = v5063;

    // 0x140a0caee: mov rsi, r11
    rsi = v4986;

    // 0x140a0caf8: mov rcx, rsi
    rcx = v5121;

    // 0x140a0caff: mov rdi, rsi
    rdi = v5121;

    // 0x140a0cb43: mov rsi, r11
    rsi = v4986;

    // 0x140a0cb4d: mov rcx, rsi
    rcx = v5217;

    // 0x140a0cb54: mov rdi, rsi
    rdi = v5217;

    // 0x140a0cb8a: mov r15, rax
    r15 = v5307;

    // 0x140a0cb91: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4275;

    // 0x140a0cba6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3911;

    // 0x140a0cbaa: xor rsi, rax
    rsi = v5347;

    // 0x140a0cbb1: mov rcx, rsi
    rcx = v5358;

    // 0x140a0cbb8: mov r8, rsi
    r8 = v5358;

    // 0x140a0cbd7: mov r9, r11
    r9 = v4986;

    // 0x140a0cbe1: mov rcx, r9
    rcx = v5416;

    // 0x140a0cbe8: mov rsi, r9
    rsi = v5416;

    // 0x140a0cc10: mov r9, r11
    r9 = v4986;

    // 0x140a0cc1a: mov rcx, r9
    rcx = v5477;

    // 0x140a0cc21: mov rdi, r9
    rdi = v5477;

    // 0x140a0cc42: mov rbx, rcx
    rbx = v5526;

    // 0x140a0cc56: mov r8, r11
    r8 = v4986;

    // 0x140a0cc59: mov r10, r11
    r10 = v4986;

    // 0x140a0cc63: mov rcx, r8
    rcx = v5559;

    // 0x140a0cc6a: mov r9, r8
    r9 = v5559;

    // 0x140a0cc8b: mov r8, rcx
    r8 = v5608;

    // 0x140a0cc9c: mov r11, r14
    r11 = v5037;

    // 0x140a0ccb3: sub r12, r14
    r12 = v5660;

    // 0x140a0ccba: sub r11, r12
    r11 = v5641;

    // 0x140a0ccbd: mov rcx, rax
    rcx = v5447;

    // 0x140a0ccc0: add rcx, r11
    rcx = v5682;

    // 0x140a0cccb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3650;

    // 0x140a0ccd1: mov r14, qword ptr [rbp - 0x10]
    r14 = v2856;

    // 0x140a0ccdc: sub r11, rcx
    r11 = v5674;

    // 0x140a0cce9: add rsi, r11
    rsi = v5739;

    // 0x140a0ccf0: mov rcx, rbx
    rcx = v5533;

    // 0x140a0cd03: mov r9, r10
    r9 = v5550;

    // 0x140a0cd06: mov r15, r10
    r15 = v5550;

    // 0x140a0cd14: mov rcx, r9
    rcx = v5788;

    // 0x140a0cd1b: mov r10, r9
    r10 = v5788;

    // 0x140a0cd4b: mov r10, rcx
    r10 = v5869;

    // 0x140a0cd58: mov r9, r15
    r9 = v5768;

    // 0x140a0cd62: mov rcx, r9
    rcx = v5884;

    // 0x140a0cd69: mov rbx, r9
    rbx = v5884;

    // 0x140a0cd8f: lea rcx, [r11 + rbx]
    rcx = v5944;

    // 0x140a0cd93: sub rcx, rsi
    rcx = v5962;

    // 0x140a0cdaf: sub r11, rax
    r11 = v5731;

    // 0x140a0cdbc: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3060;

    // 0x140a0cdc3: mov r14, r13
    r14 = v6009;

    // 0x140a0cdc6: xor r14, rbx
    r14 = v6007;

    // 0x140a0cdcd: mov rcx, r14
    rcx = v6020;

    // 0x140a0cdd4: mov r10, r14
    r10 = v6020;

    // 0x140a0cde8: add r9, r11
    r9 = v6049;

    // 0x140a0cdfc: mov r14, r13
    r14 = v6009;

    // 0x140a0cdff: xor r14, rbx
    r14 = v6070;

    // 0x140a0ce06: mov rcx, r14
    rcx = v6081;

    // 0x140a0ce0d: mov r11, r14
    r11 = v6081;

    // 0x140a0ce2b: mov r14, r13
    r14 = v6009;

    // 0x140a0ce2e: xor r14, rbx
    r14 = v6128;

    // 0x140a0ce35: mov rcx, r14
    rcx = v6139;

    // 0x140a0ce3c: mov r15, r14
    r15 = v6139;

    // 0x140a0ce6c: mov rax, qword ptr [rbp - 0x20]
    rax = v2837;

    // 0x140a0ce8d: mov r14, r13
    r14 = v6009;

    // 0x140a0ce90: xor r14, r10
    r14 = v6241;

    // 0x140a0ce97: mov rcx, r14
    rcx = v6252;

    // 0x140a0ce9e: mov r15, r14
    r15 = v6252;

    // 0x140a0cea8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4501;

    // 0x140a0ceaf: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4642;

    // 0x140a0ceb6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4880;

    // 0x140a0cef4: mov r10, r13
    r10 = v6009;

    // 0x140a0cef7: xor r10, rdx
    r10 = v6346;

    // 0x140a0cefe: mov rcx, r10
    rcx = v6357;

    // 0x140a0cf05: mov rbx, r10
    rbx = v6357;

    // 0x140a0cf19: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5037;

    // 0x140a0cf20: sub rbx, r10
    rbx = v6397;

    // 0x140a0cf2a: mov rax, qword ptr [rbp - 0x80]
    rax = v5692;

    // 0x140a0cf2e: mov rdx, rbx
    rdx = v6406;

    // 0x140a0cf31: sub rdx, r12
    rdx = v6427;

    // 0x140a0cf34: sub rdx, rax
    rdx = v6429;

    // 0x140a0cf37: sub rdx, rsi
    rdx = v6437;

    // 0x140a0cf3a: sub rdx, r8
    rdx = v6445;

    // 0x140a0cf3d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2792;

    // 0x140a0cf44: add rcx, r10
    rcx = v6461;

    // 0x140a0cf4e: add r12, rcx
    r12 = v6463;

    // 0x140a0cf51: add r12, rax
    r12 = v6482;

    // 0x140a0cf54: add r12, qword ptr [rbp - 0x78]
    r12 = v6490;

    // 0x140a0cf58: sub rdx, r9
    rdx = v6453;

    // 0x140a0cf5b: add r12, r9
    r12 = v6498;

    // 0x140a0cf6f: add r12, rdx
    r12 = v6514;

    // 0x140a0cf79: mov r14, qword ptr [rbp - 0x68]
    r14 = v3101;

    // 0x140a0cf7d: mov rax, r14
    rax = v6555;

    // 0x140a0cf80: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3021;

    // 0x140a0cf87: and rax, r12
    rax = t11;

    // 0x140a0cf8a: add rax, rax
    rax = t12;

    // 0x140a0cf8d: lea rcx, [r14 + r12]
    rcx = t13;

    // 0x140a0cf91: mov rdx, rcx
    rdx = v6576;

    // 0x140a0cf94: sub rcx, rax
    rcx = t14;

    // 0x140a0cf97: mov rsi, r14
    rsi = v6555;

    // 0x140a0cf9a: mov r9, r14
    r9 = v6555;

    // 0x140a0cf9d: shr rsi, 0x25
    rsi = t15;

    // 0x140a0cfa1: mov rax, r12
    rax = v6559;

    // 0x140a0cfa4: shr rax, 0x25
    rax = t16;

    // 0x140a0cfa8: and esi, eax
    rsi = t17;

    // 0x140a0cfaa: mov r11, qword ptr [rbp - 0x28]
    r11 = v5307;

    // 0x140a0cfae: mov rdi, r11
    rdi = v6616;

    // 0x140a0cfb1: mov r10, qword ptr [rbp - 0x48]
    r10 = v2980;

    // 0x140a0cfc7: mov r8, r12
    r8 = v6559;

    // 0x140a0cfd4: and r8, rbx
    r8 = t18;

    // 0x140a0cfd7: and rdx, rbx
    rdx = t19;

    // 0x140a0cfda: shr r9, 0x26
    r9 = t20;

    // 0x140a0cfde: mov rax, r12
    rax = v6559;

    // 0x140a0cfe1: shr rax, 0x26
    rax = t21;

    // 0x140a0cfe8: adc eax, r9d
    rax = t22;

    // 0x140a0cfeb: and rcx, rbx
    rcx = t23;

    // 0x140a0cff1: sbb eax, esi
    rax = t24;

    // 0x140a0d001: shl rax, 0x26
    rax = t25;

    // 0x140a0d005: add rax, rcx
    rax = t26;

    // 0x140a0d008: mov rcx, rdx
    rcx = v6709;

    // 0x140a0d00b: sub rcx, r10
    rcx = t27;

    // 0x140a0d00e: add r14, r10
    r14 = v6620;

    // 0x140a0d011: add rax, rcx
    rax = t28;

    // 0x140a0d014: mov r12, qword ptr [rbp - 0x40]
    r12 = v5329;

    // 0x140a0d01c: sub rdx, rax
    rdx = v6709;

    // 0x140a0d01f: add rcx, qword ptr [rbp - 0x30]
    rcx = t29;

    // 0x140a0d023: sub rcx, rax
    rcx = v6768;

    // 0x140a0d026: add r14, rax
    r14 = v6738;

    // 0x140a0d029: mov rax, qword ptr [rbp - 0x18]
    rax = v5713;

    // 0x140a0d02d: or rax, qword ptr [rbp - 0x50]
    rax = v5915;

    // 0x140a0d039: sub rcx, rdx
    rcx = v6776;

    // 0x140a0d03c: add r14, rdx
    r14 = v6784;

    // 0x140a0d03f: mov rax, r15
    rax = v6339;

    // 0x140a0d046: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6215;

    // 0x140a0d04a: or rax, rbx
    rax = v6845;

    // 0x140a0d055: add r14, rcx
    r14 = v6824;

    // 0x140a0d066: mov rax, qword ptr [rbp - 0x140]
    rax = v2993;

    // 0x140a0d06d: mov rcx, rax
    rcx = v6890;

    // 0x140a0d070: imul rcx, rdx
    rcx = t30;

    // 0x140a0d074: mov rsi, r11
    rsi = v6616;

    // 0x140a0d077: or rsi, r12
    rsi = v6754;

    // 0x140a0d07e: mov r14, r12
    r14 = v6754;

    // 0x140a0d085: mov r11, rax
    r11 = v6890;

    // 0x140a0d09a: add rax, rcx
    rax = v6894;

    // 0x140a0d0af: imul rdi, r11
    rdi = t31;

    // 0x140a0d0b3: imul r11, r9
    r11 = t32;

    // 0x140a0d0d2: mov r8, qword ptr [rbp - 0x38]
    r8 = v3650;

    // 0x140a0d0dc: add rdi, rcx
    rdi = v6950;

    // 0x140a0d0df: add r11, rcx
    r11 = v6954;

    // 0x140a0d0eb: mov r12, r13
    r12 = v6979;

    // 0x140a0d0ee: shr r12, cl
    r12 = v7020;

    // 0x140a0d0f1: lea rcx, [r11 + r12]
    rcx = t33;

    // 0x140a0d0f9: add r12, r11
    r12 = t34;

    // 0x140a0d0fc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6794;

    // 0x140a0d104: add rax, rdi
    rax = v6934;

    // 0x140a0d107: sub rcx, rdi
    rcx = v7029;

    // 0x140a0d10a: sub r12, rdi
    r12 = v7035;

    // 0x140a0d111: add rax, rcx
    rax = v7049;

    // 0x140a0d114: sub r12, rcx
    r12 = v7065;

    // 0x140a0d11b: add r12, rax
    r12 = v7077;

    // 0x140a0d12c: mov r9, qword ptr [rbp - 0x60]
    r9 = v3006;

    // 0x140a0d141: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5193;

    // 0x140a0d14a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3509;

    // 0x140a0d14e: or rbx, r14
    rbx = v7141;

    // 0x140a0d151: or rbx, rdi
    rbx = v7143;

    // 0x140a0d154: mov rdx, rbx
    rdx = v7150;

    // 0x140a0d157: imul rdx, r9
    rdx = v7109;

    // 0x140a0d15b: mov rdi, rdx
    rdi = v7159;

    // 0x140a0d177: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3575;

    // 0x140a0d184: mov rax, r9
    rax = v7197;

    // 0x140a0d18b: add rdi, rcx
    rdi = v7171;

    // 0x140a0d18e: sub rax, rcx
    rax = v7205;

    // 0x140a0d191: mov r10, qword ptr [rbp - 0x48]
    r10 = v6847;

    // 0x140a0d199: add rax, rdi
    rax = v7211;

    // 0x140a0d1a0: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5851;

    // 0x140a0d1b3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3008;

    // 0x140a0d1ba: mov r9, qword ptr [rbp - 0x130]
    r9 = v3750;

    // 0x140a0d1c1: sub rdi, r9
    rdi = t35;

    // 0x140a0d1db: or r11, r10
    r11 = v7309;

    // 0x140a0d1de: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3021;

    // 0x140a0d1e5: mov rax, qword ptr [rbp - 0x148]
    rax = v3383;

    // 0x140a0d1ec: sub rcx, rax
    rcx = t36;

    // 0x140a0d1ef: imul rcx, r11
    rcx = v7322;

    // 0x140a0d1f3: add rcx, rax
    rcx = t37;

    // 0x140a0d1fa: mov rax, rdi
    rax = v7269;

    // 0x140a0d1fd: imul rax, r11
    rax = v7353;

    // 0x140a0d201: add rax, r9
    rax = t38;

    // 0x140a0d20b: mov rcx, r9
    rcx = v7267;

    // 0x140a0d218: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3047;

    // 0x140a0d21f: mov rdx, rdi
    rdx = v7382;

    // 0x140a0d222: imul rdx, rax
    rdx = t39;

    // 0x140a0d226: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3060;

    // 0x140a0d22d: sub rcx, r14
    rcx = v7378;

    // 0x140a0d230: mov r8, qword ptr [rbp - 0x78]
    r8 = v6900;

    // 0x140a0d23c: mov r15, rdi
    r15 = v7382;

    // 0x140a0d251: add r9, rdx
    r9 = v7386;

    // 0x140a0d266: mov r8, r15
    r8 = v7410;

    // 0x140a0d269: imul r10, r15
    r10 = t40;

    // 0x140a0d26d: imul r8, rdi
    r8 = t41;

    // 0x140a0d271: mov r15, r8
    r15 = v7442;

    // 0x140a0d292: add r10, rdx
    r10 = v7438;

    // 0x140a0d295: add r15, rdx
    r15 = v7446;

    // 0x140a0d298: lea rdx, [r15 + r8]
    rdx = t42;

    // 0x140a0d2a0: add r8, r15
    r8 = t43;

    // 0x140a0d2a3: mov r13, rsi
    r13 = v7043;

    // 0x140a0d2aa: add r9, r10
    r9 = v7420;

    // 0x140a0d2ad: sub rdx, r10
    rdx = v7490;

    // 0x140a0d2b0: sub r8, r10
    r8 = v7496;

    // 0x140a0d2b8: add r9, rdx
    r9 = v7510;

    // 0x140a0d2bb: sub r8, rdx
    r8 = v7526;

    // 0x140a0d2c3: add r8, r9
    r8 = v7538;

    // 0x140a0d2c6: mov r15, qword ptr [rbp - 0x68]
    r15 = v3101;

    // 0x140a0d2ca: mov esi, r15d
    rsi = t44;

    // 0x140a0d2cd: mov rax, r14
    rax = v7390;

    // 0x140a0d2d0: sub rsi, r14
    rsi = v7569;

    // 0x140a0d2d3: sub rsi, rcx
    rsi = v7573;

    // 0x140a0d2da: add rsi, rcx
    rsi = v7402;

    // 0x140a0d2dd: add rax, rsi
    rax = v7593;

    // 0x140a0d2e3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6847;

    // 0x140a0d2eb: add rsi, rax
    rsi = v7601;

    // 0x140a0d2fc: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3073;

    // 0x140a0d303: imul rdx, r10
    rdx = t45;

    // 0x140a0d307: imul rbx, r10
    rbx = v7635;

    // 0x140a0d30b: mov rdi, rbx
    rdi = v7641;

    // 0x140a0d318: imul rdi, r9
    rdi = t46;

    // 0x140a0d31c: add rdi, rdx
    rdi = t47;

    // 0x140a0d31f: imul rbx, rax
    rbx = t48;

    // 0x140a0d323: mov rax, r10
    rax = v7635;

    // 0x140a0d326: imul rax, r9
    rax = t49;

    // 0x140a0d32a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3604;

    // 0x140a0d331: add rdx, rbx
    rdx = t50;

    // 0x140a0d334: add rax, rbx
    rax = t51;

    // 0x140a0d33b: mov rbx, r13
    rbx = v7504;

    // 0x140a0d33e: add rdi, rdx
    rdi = v7653;

    // 0x140a0d341: sub rax, rdx
    rax = v7681;

    // 0x140a0d348: add rax, rdi
    rax = v7695;

    // 0x140a0d352: mov rax, qword ptr [rbp - 0xc0]
    rax = v3075;

    // 0x140a0d359: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3255;

    // 0x140a0d360: sub rax, rdx
    rax = t52;

    // 0x140a0d363: imul rax, r11
    rax = v7738;

    // 0x140a0d367: add rax, rdx
    rax = t53;

    // 0x140a0d371: mov rax, qword ptr [rbp - 0xc8]
    rax = v3088;

    // 0x140a0d378: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3191;

    // 0x140a0d37f: sub rax, rdx
    rax = t54;

    // 0x140a0d382: imul rax, r11
    rax = v7773;

    // 0x140a0d386: add rax, rdx
    rax = t55;

    // 0x140a0d390: mov rax, r15
    rax = v7566;

    // 0x140a0d393: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3319;

    // 0x140a0d39a: sub rax, rdx
    rax = t56;

    // 0x140a0d39d: imul rax, r11
    rax = v7808;

    // 0x140a0d3a1: add rax, rdx
    rax = t57;

    // 0x140a0d3a8: mov rax, qword ptr [rbp - 0x28]
    rax = v5307;

    // 0x140a0d3ac: mov r15, qword ptr [rbp - 0x180]
    r15 = v3114;

    // 0x140a0d3db: imul r10, r15
    r10 = t58;

    // 0x140a0d3df: add r10, r11
    r10 = v7863;

    // 0x140a0d3e2: mov rax, qword ptr [rbp - 0x30]
    rax = v5550;

    // 0x140a0d3e6: lea r14, [r10 + rax]
    r14 = t59;

    // 0x140a0d3f9: imul rax, r15
    rax = t60;

    // 0x140a0d3fd: sub r11, r14
    r11 = v7859;

    // 0x140a0d400: add r11, rax
    r11 = v7885;

    // 0x140a0d40d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3021;

    // 0x140a0d414: mov rax, rcx
    rax = v7907;

    // 0x140a0d417: and rax, r13
    rax = t61;

    // 0x140a0d41a: add rax, rax
    rax = t62;

    // 0x140a0d41d: add r13, rcx
    r13 = t63;

    // 0x140a0d420: mov rdx, r13
    rdx = v7926;

    // 0x140a0d423: sub r13, rax
    r13 = t64;

    // 0x140a0d430: mov r9, rcx
    r9 = v7907;

    // 0x140a0d433: and r9, rax
    r9 = t65;

    // 0x140a0d436: and rdx, rax
    rdx = t66;

    // 0x140a0d439: and r13, rax
    r13 = t67;

    // 0x140a0d446: imul r15, rax
    r15 = t68;

    // 0x140a0d44e: mov rax, rcx
    rax = v7907;

    // 0x140a0d451: shr rax, 0x22
    rax = t69;

    // 0x140a0d455: shr rcx, 0x21
    rcx = t70;

    // 0x140a0d459: and ecx, 0x3d474a3a
    rcx = t71;

    // 0x140a0d45f: mov rbx, rcx
    rbx = v7996;

    // 0x140a0d467: seta cl
    rcx = t72;

    // 0x140a0d46a: or ecx, ebx
    rcx = t73;

    // 0x140a0d46f: mov rdx, qword ptr [rbp - 0x158]
    rdx = v2673;

    // 0x140a0d476: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6536;

    // 0x140a0d480: mov r9, qword ptr [rbp - 0x80]
    r9 = v6869;

    // 0x140a0d48c: mov r9, qword ptr [rbp - 0x60]
    r9 = v7233;

    // 0x140a0d494: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7359;

    // 0x140a0d49f: mov r9, qword ptr [rbp - 0x58]
    r9 = v7334;

    // 0x140a0d4b8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7715;

    // 0x140a0d4c6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7750;

    // 0x140a0d4d4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7785;

    // 0x140a0d4e2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7820;

    // 0x140a0d4ed: mov r12, rdx
    r12 = v8038;

    // 0x140a0d4f0: adc eax, 0
    rax = t74;

    // 0x140a0d4f3: sub eax, ecx
    rax = t75;

    // 0x140a0d4f5: add eax, 0x1ea3a51d
    rax = t76;

    // 0x140a0d4fa: shl rax, 0x22
    rax = t77;

    // 0x140a0d4fe: or rax, r13
    rax = t78;

    // 0x140a0d501: lea rdx, [r10 + rax]
    rdx = t79;

    // 0x140a0d50f: imul rax, rcx
    rax = t80;

    // 0x140a0d513: add rax, r10
    rax = t81;

    // 0x140a0d516: add rdi, r15
    rdi = v7971;

    // 0x140a0d519: sub rdx, r14
    rdx = v8233;

    // 0x140a0d51c: sub rax, r14
    rax = v8241;

    // 0x140a0d51f: add rdi, r14
    rdi = v8249;

    // 0x140a0d522: sub rdx, r11
    rdx = v8257;

    // 0x140a0d525: sub rax, r11
    rax = v8265;

    // 0x140a0d528: add rdi, r11
    rdi = v8273;

    // 0x140a0d52b: mov r11, qword ptr [rbp - 0x10]
    r11 = v6215;

    // 0x140a0d533: sub rax, rdx
    rax = v8289;

    // 0x140a0d536: add rdi, rdx
    rdi = v8297;

    // 0x140a0d539: mov r10, qword ptr [rbp - 0x20]
    r10 = v6339;

    // 0x140a0d541: add rdi, rax
    rdi = v8319;

    // 0x140a0d556: sub rax, qword ptr [rbp - 0xd0]
    rax = v8352;

    // 0x140a0d55d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2792;

    // 0x140a0d564: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5641;

    // 0x140a0d572: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5307;

    // 0x140a0d57a: sub rcx, rax
    rcx = v8374;

    // 0x140a0d57d: mov rdi, rcx
    rdi = v8388;

    // 0x140a0d58d: mov r14, qword ptr [rbp - 0x18]
    r14 = v6794;

    // 0x140a0d595: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6406;

    // 0x140a0d59c: sub rdi, rax
    rdi = v8414;

    // 0x140a0d59f: sub rdi, rcx
    rdi = v8416;

    // 0x140a0d5af: add rax, qword ptr [rbp - 0x90]
    rax = v6463;

    // 0x140a0d5b6: add rax, rcx
    rax = v8442;

    // 0x140a0d5ca: add rcx, rdi
    rcx = v8460;

    // 0x140a0d60e: mov rcx, rdx
    rcx = v8362;

    // 0x140a0d611: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3034;

    // 0x140a0d61b: add rcx, rax
    rcx = v8539;

    // 0x140a0d61e: mov rax, rcx
    rax = v8547;

    // 0x140a0d669: add rdx, r9
    rdx = v8606;

    // 0x140a0d671: sub r9, rdx
    r9 = v8602;

    // 0x140a0d67e: add rsi, r9
    rsi = v8628;

    // 0x140a0d685: sub r9, rsi
    r9 = v8620;

    // 0x140a0d692: add rdi, r9
    rdi = v8650;

    // 0x140a0d699: sub r9, rdi
    r9 = v8642;

    // 0x140a0d6a0: add rax, r8
    rax = v8537;

    // 0x140a0d6a3: add rax, rdx
    rax = v8676;

    // 0x140a0d6a6: add rax, rsi
    rax = v8684;

    // 0x140a0d6a9: add rax, rdi
    rax = v8692;

    // 0x140a0d6ac: add rax, r9
    rax = v8700;

    // 0x140a0d6bc: pop rbp
    rbp = v2057;

    // 0x140a0c2b5: mov rbp, rsp
    rbp = v8745;

    // 0x140a0c2bf: mov rax, qword ptr [r12]
    rax = v8040;

    // 0x140a0c2ca: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140a0c2d2: mov rcx, qword ptr [r12 + 0x198]
    rcx = v8472;

    // 0x140a0c2f9: mov rdi, rdx
    rdi = v8810;

    // 0x140a0c30e: mov rbx, rdx
    rbx = v8831;

    // 0x140a0c322: mov rdx, rcx
    rdx = v8782;

    // 0x140a0c32e: mov r13, rdi
    r13 = v8812;

    // 0x140a0c33f: mov rdi, rcx
    rdi = v8888;

    // 0x140a0c359: add rsi, r8
    rsi = v8920;

    // 0x140a0c376: mov rdi, qword ptr [r12 + 8]
    rdi = v8053;

    // 0x140a0c37f: mov rdi, qword ptr [r12 + 0x30]
    rdi = v7097;

    // 0x140a0c38b: mov r10, qword ptr [r12 + 0x48]
    r10 = v8077;

    // 0x140a0c390: mov rdi, qword ptr [r12 + 0x50]
    rdi = v8090;

    // 0x140a0c39c: mov rdi, qword ptr [r12 + 0x88]
    rdi = v8103;

    // 0x140a0c3ab: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140a0c3ba: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v7558;

    // 0x140a0c3c9: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v7623;

    // 0x140a0c3d8: mov r14, qword ptr [r12 + 0xf8]
    r14 = v8138;

    // 0x140a0c3e0: mov rdi, qword ptr [r12 + 0x120]
    rdi = v8151;

    // 0x140a0c3ef: mov rdi, qword ptr [r12 + 0x150]
    rdi = v8164;

    // 0x140a0c3fe: mov rdi, qword ptr [r12 + 0x158]
    rdi = v8177;

    // 0x140a0c40a: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8333;

    // 0x140a0c434: mov rdi, rcx
    rdi = v8888;

    // 0x140a0c44e: add rsi, r8
    rsi = v9148;

    // 0x140a0c473: mov rdi, rcx
    rdi = v8888;

    // 0x140a0c48d: add rsi, r8
    rsi = v9212;

    // 0x140a0c4b2: mov rdi, rcx
    rdi = v8888;

    // 0x140a0c4cc: add rsi, r8
    rsi = v9276;

    // 0x140a0c4f1: mov rdi, rcx
    rdi = v8888;

    // 0x140a0c50b: add rsi, r8
    rsi = v9340;

    // 0x140a0c530: mov rdi, rcx
    rdi = v8888;

    // 0x140a0c54a: add rsi, r8
    rsi = v9404;

    // 0x140a0c571: add rdi, r8
    rdi = v9451;

    // 0x140a0c59c: mov r15, rax
    r15 = v9514;

    // 0x140a0c5c6: add r8, qword ptr [rcx + rsi]
    r8 = v9533;

    // 0x140a0c5df: imul rsi, r14
    rsi = t82;

    // 0x140a0c5ed: add rsi, qword ptr [rcx + rdi]
    rsi = v9573;

    // 0x140a0c5f8: mov rax, r9
    rax = v8780;

    // 0x140a0c602: mov r11, r9
    r11 = v8780;

    // 0x140a0c616: mov r9, rdx
    r9 = v8856;

    // 0x140a0c62c: imul rsi, r15
    rsi = v9644;

    // 0x140a0c650: imul rdi, rbx
    rdi = v9683;

    // 0x140a0c67b: mov rbx, r14
    rbx = v9048;

    // 0x140a0c685: mov rcx, r14
    rcx = v9048;

    // 0x140a0c688: and rcx, rdx
    rcx = t83;

    // 0x140a0c68b: lea rsi, [rdi + r14]
    rsi = v9048;

    // 0x140a0c68f: and rsi, rdx
    rsi = t84;

    // 0x140a0c696: shr rbx, 0x26
    rbx = t85;

    // 0x140a0c69d: adc ebx, edi
    rbx = t86;

    // 0x140a0c69f: shl rbx, 0x26
    rbx = t87;

    // 0x140a0c6a3: or rbx, rsi
    rbx = t88;

    // 0x140a0c6e7: mov r15, r8
    r15 = v9886;

    // 0x140a0c6ea: xor r15, r14
    r15 = v9888;

    // 0x140a0c6f1: mov rcx, r15
    rcx = v9899;

    // 0x140a0c6f8: mov rdi, r15
    rdi = v9899;

    // 0x140a0c716: mov r13, r8
    r13 = v9886;

    // 0x140a0c719: xor r13, r12
    r13 = v9946;

    // 0x140a0c720: mov rcx, r13
    rcx = v9957;

    // 0x140a0c727: mov r15, r13
    r15 = v9957;

    // 0x140a0c749: mov r12, r8
    r12 = v9886;

    // 0x140a0c750: xor r12, r14
    r12 = v10008;

    // 0x140a0c757: mov rcx, r12
    rcx = v10030;

    // 0x140a0c75e: mov r13, r12
    r13 = v10030;

    // 0x140a0c790: mov r14, qword ptr [rbp - 0x58]
    r14 = v9484;

    // 0x140a0c794: mov r10, qword ptr [rbp - 0x10]
    r10 = v8831;

    // 0x140a0c798: or r14, r10
    r14 = v10108;

    // 0x140a0c79f: mov r13, rsi
    r13 = v10117;

    // 0x140a0c7a2: sub r13, rbx
    r13 = t89;

    // 0x140a0c7a5: imul r13, r14
    r13 = v10121;

    // 0x140a0c7d0: xor r8, r9
    r8 = v10176;

    // 0x140a0c7d7: mov rcx, r8
    rcx = v10185;

    // 0x140a0c7de: mov rsi, r8
    rsi = v10185;

    // 0x140a0c80f: mov r9, qword ptr [rbp - 0x28]
    r9 = v9867;

    // 0x140a0c817: mov rsi, rax
    rsi = v10250;

    // 0x140a0c81e: add r9, r15
    r9 = v10152;

    // 0x140a0c82b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9625;

    // 0x140a0c83f: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9514;

    // 0x140a0c846: imul r9, r13
    r9 = v10276;

    // 0x140a0c867: imul rcx, r10
    rcx = v10319;

    // 0x140a0c88b: mov r8, qword ptr [rbp - 0x30]
    r8 = v9818;

    // 0x140a0c8a3: mov rax, rdi
    rax = v10344;

    // 0x140a0c8b0: sub rax, rcx
    rax = v10421;

    // 0x140a0c8b3: imul rax, r14
    rax = v10429;

    // 0x140a0c8b7: mov rdi, rax
    rdi = v10437;

    // 0x140a0c8ca: add rsi, rcx
    rsi = v10419;

    // 0x140a0c8cd: sub rax, rcx
    rax = v10452;

    // 0x140a0c928: mov rdx, rcx
    rdx = v10559;

    // 0x140a0c935: mov r10, qword ptr [rbp - 0x60]
    r10 = v8981;

    // 0x140a0c939: mov rdi, r10
    rdi = v10571;

    // 0x140a0c943: mov rcx, rdi
    rcx = v10582;

    // 0x140a0c94a: mov rbx, rdi
    rbx = v10582;

    // 0x140a0c954: mov r8, qword ptr [rbp - 0x20]
    r8 = v8812;

    // 0x140a0c95c: add rdx, rsi
    rdx = v10567;

    // 0x140a0c977: mov rsi, r10
    rsi = v10571;

    // 0x140a0c981: mov rcx, rsi
    rcx = v10658;

    // 0x140a0c988: mov r11, rsi
    r11 = v10658;

    // 0x140a0c9a6: mov rsi, r10
    rsi = v10571;

    // 0x140a0c9a9: mov rdx, r10
    rdx = v10571;

    // 0x140a0c9b3: mov rcx, rsi
    rcx = v10718;

    // 0x140a0c9ba: mov r14, rsi
    r14 = v10718;

    // 0x140a0c9e5: mov rsi, rdx
    rsi = v10709;

    // 0x140a0c9ef: mov rcx, rsi
    rcx = v10786;

    // 0x140a0c9f6: mov rdi, rsi
    rdi = v10786;

    // 0x140a0ca45: mov rsi, rdx
    rsi = v10709;

    // 0x140a0ca4f: mov rcx, rsi
    rcx = v10897;

    // 0x140a0ca56: mov rdi, rsi
    rdi = v10897;

    // 0x140a0ca8c: mov rsi, r11
    rsi = v10961;

    // 0x140a0ca8f: xor rsi, rax
    rsi = v10965;

    // 0x140a0ca96: mov rcx, rsi
    rcx = v10976;

    // 0x140a0ca9d: mov r8, rsi
    r8 = v10976;

    // 0x140a0cabf: mov rsi, r11
    rsi = v10961;

    // 0x140a0cac2: xor rsi, rax
    rsi = v11027;

    // 0x140a0cac9: mov rcx, rsi
    rcx = v11038;

    // 0x140a0cad0: mov r10, rsi
    r10 = v11038;

    // 0x140a0caee: mov rsi, r11
    rsi = v10961;

    // 0x140a0caf1: xor rsi, rax
    rsi = v11085;

    // 0x140a0caf8: mov rcx, rsi
    rcx = v11096;

    // 0x140a0caff: mov rdi, rsi
    rdi = v11096;

    // 0x140a0cb43: mov rsi, r11
    rsi = v10961;

    // 0x140a0cb46: xor rsi, rax
    rsi = v11181;

    // 0x140a0cb4d: mov rcx, rsi
    rcx = v11192;

    // 0x140a0cb54: mov rdi, rsi
    rdi = v11192;

    // 0x140a0cb8a: mov r15, rax
    r15 = v11282;

    // 0x140a0cb91: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10250;

    // 0x140a0cba6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9886;

    // 0x140a0cbaa: xor rsi, rax
    rsi = v11322;

    // 0x140a0cbb1: mov rcx, rsi
    rcx = v11333;

    // 0x140a0cbb8: mov r8, rsi
    r8 = v11333;

    // 0x140a0cbd7: mov r9, r11
    r9 = v10961;

    // 0x140a0cbda: xor r9, rdi
    r9 = v11380;

    // 0x140a0cbe1: mov rcx, r9
    rcx = v11391;

    // 0x140a0cbe8: mov rsi, r9
    rsi = v11391;

    // 0x140a0cc10: mov r9, r11
    r9 = v10961;

    // 0x140a0cc13: xor r9, r8
    r9 = v11441;

    // 0x140a0cc1a: mov rcx, r9
    rcx = v11452;

    // 0x140a0cc21: mov rdi, r9
    rdi = v11452;

    // 0x140a0cc28: shr rdi, cl
    rdi = v11467;

    // 0x140a0cc42: mov rbx, rcx
    rbx = v11501;

    // 0x140a0cc56: mov r8, r11
    r8 = v10961;

    // 0x140a0cc59: mov r10, r11
    r10 = v10961;

    // 0x140a0cc5c: xor r8, rsi
    r8 = v11521;

    // 0x140a0cc63: mov rcx, r8
    rcx = v11534;

    // 0x140a0cc6a: mov r9, r8
    r9 = v11534;

    // 0x140a0cc71: shr r9, cl
    r9 = v11549;

    // 0x140a0cc8b: mov r8, rcx
    r8 = v11583;

    // 0x140a0cc9c: mov r11, r14
    r11 = v11012;

    // 0x140a0ccb3: sub r12, r14
    r12 = v11635;

    // 0x140a0ccb6: imul r12, r15
    r12 = v11637;

    // 0x140a0ccbd: mov rcx, rax
    rcx = v11422;

    // 0x140a0cccb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9625;

    // 0x140a0ccd1: mov r14, qword ptr [rbp - 0x10]
    r14 = v8831;

    // 0x140a0ccdc: sub r11, rcx
    r11 = v11649;

    // 0x140a0ccec: imul rsi, rax
    rsi = v11716;

    // 0x140a0ccf0: mov rcx, rbx
    rcx = v11508;

    // 0x140a0cd03: mov r9, r10
    r9 = v11525;

    // 0x140a0cd06: mov r15, r10
    r15 = v11525;

    // 0x140a0cd0d: xor r9, r8
    r9 = v11739;

    // 0x140a0cd14: mov rcx, r9
    rcx = v11763;

    // 0x140a0cd1b: mov r10, r9
    r10 = v11763;

    // 0x140a0cd4b: mov r10, rcx
    r10 = v11844;

    // 0x140a0cd58: mov r9, r15
    r9 = v11743;

    // 0x140a0cd5b: xor r9, r8
    r9 = v11848;

    // 0x140a0cd62: mov rcx, r9
    rcx = v11859;

    // 0x140a0cd69: mov rbx, r9
    rbx = v11859;

    // 0x140a0cd70: shr rbx, cl
    rbx = v11874;

    // 0x140a0cda7: lea rax, [rsi + r8]
    rax = v11724;

    // 0x140a0cdbc: mov r13, qword ptr [rbp - 0xd8]
    r13 = v9035;

    // 0x140a0cdc3: mov r14, r13
    r14 = v11984;

    // 0x140a0cdc6: xor r14, rbx
    r14 = v11982;

    // 0x140a0cdcd: mov rcx, r14
    rcx = v11995;

    // 0x140a0cdd4: mov r10, r14
    r10 = v11995;

    // 0x140a0cdfc: mov r14, r13
    r14 = v11984;

    // 0x140a0cdff: xor r14, rbx
    r14 = v12045;

    // 0x140a0ce06: mov rcx, r14
    rcx = v12056;

    // 0x140a0ce0d: mov r11, r14
    r11 = v12056;

    // 0x140a0ce2b: mov r14, r13
    r14 = v11984;

    // 0x140a0ce2e: xor r14, rbx
    r14 = v12103;

    // 0x140a0ce35: mov rcx, r14
    rcx = v12114;

    // 0x140a0ce3c: mov r15, r14
    r15 = v12114;

    // 0x140a0ce6c: mov rax, qword ptr [rbp - 0x20]
    rax = v8812;

    // 0x140a0ce8d: mov r14, r13
    r14 = v11984;

    // 0x140a0ce90: xor r14, r10
    r14 = v12216;

    // 0x140a0ce97: mov rcx, r14
    rcx = v12227;

    // 0x140a0ce9e: mov r15, r14
    r15 = v12227;

    // 0x140a0cea8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10476;

    // 0x140a0ceaf: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10617;

    // 0x140a0ceb6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10855;

    // 0x140a0cef4: mov r10, r13
    r10 = v11984;

    // 0x140a0cef7: xor r10, rdx
    r10 = v12321;

    // 0x140a0cefe: mov rcx, r10
    rcx = v12332;

    // 0x140a0cf05: mov rbx, r10
    rbx = v12332;

    // 0x140a0cf19: mov r10, qword ptr [rbp - 0xd0]
    r10 = v11012;

    // 0x140a0cf20: sub rbx, r10
    rbx = v12372;

    // 0x140a0cf2a: mov rax, qword ptr [rbp - 0x80]
    rax = v11667;

    // 0x140a0cf2e: mov rdx, rbx
    rdx = v12381;

    // 0x140a0cf34: sub rdx, rax
    rdx = v12404;

    // 0x140a0cf3a: sub rdx, r8
    rdx = v12420;

    // 0x140a0cf3d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8767;

    // 0x140a0cf44: add rcx, r10
    rcx = v12436;

    // 0x140a0cf51: add r12, rax
    r12 = v12457;

    // 0x140a0cf58: sub rdx, r9
    rdx = v12428;

    // 0x140a0cf5b: add r12, r9
    r12 = v12473;

    // 0x140a0cf6f: add r12, rdx
    r12 = v12489;

    // 0x140a0cf79: mov r14, qword ptr [rbp - 0x68]
    r14 = v9076;

    // 0x140a0cf7d: mov rax, r14
    rax = v12530;

    // 0x140a0cf80: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8996;

    // 0x140a0cf87: and rax, r12
    rax = t90;

    // 0x140a0cf8a: add rax, rax
    rax = t91;

    // 0x140a0cf8d: lea rcx, [r14 + r12]
    rcx = t92;

    // 0x140a0cf91: mov rdx, rcx
    rdx = v12551;

    // 0x140a0cf94: sub rcx, rax
    rcx = t93;

    // 0x140a0cf97: mov rsi, r14
    rsi = v12530;

    // 0x140a0cf9a: mov r9, r14
    r9 = v12530;

    // 0x140a0cf9d: shr rsi, 0x25
    rsi = t94;

    // 0x140a0cfa1: mov rax, r12
    rax = v12534;

    // 0x140a0cfa4: shr rax, 0x25
    rax = t95;

    // 0x140a0cfa8: and esi, eax
    rsi = t96;

    // 0x140a0cfaa: mov r11, qword ptr [rbp - 0x28]
    r11 = v11282;

    // 0x140a0cfae: mov rdi, r11
    rdi = v12591;

    // 0x140a0cfb1: mov r10, qword ptr [rbp - 0x48]
    r10 = v8955;

    // 0x140a0cfb5: imul rdi, r10
    rdi = v12595;

    // 0x140a0cfc3: imul r14, rdi
    r14 = t97;

    // 0x140a0cfc7: mov r8, r12
    r8 = v12534;

    // 0x140a0cfd4: and r8, rbx
    r8 = t98;

    // 0x140a0cfd7: and rdx, rbx
    rdx = t99;

    // 0x140a0cfda: shr r9, 0x26
    r9 = t100;

    // 0x140a0cfde: mov rax, r12
    rax = v12534;

    // 0x140a0cfe1: shr rax, 0x26
    rax = t101;

    // 0x140a0cfe8: adc eax, r9d
    rax = t102;

    // 0x140a0cfeb: and rcx, rbx
    rcx = t103;

    // 0x140a0cff1: sbb eax, esi
    rax = t104;

    // 0x140a0cffd: imul rdx, rdi
    rdx = t105;

    // 0x140a0d001: shl rax, 0x26
    rax = t106;

    // 0x140a0d005: add rax, rcx
    rax = t107;

    // 0x140a0d008: mov rcx, rdx
    rcx = v12684;

    // 0x140a0d00b: sub rcx, r10
    rcx = t108;

    // 0x140a0d00e: add r14, r10
    r14 = t109;

    // 0x140a0d011: add rax, rcx
    rax = t110;

    // 0x140a0d014: mov r12, qword ptr [rbp - 0x40]
    r12 = v11304;

    // 0x140a0d01c: sub rdx, rax
    rdx = v12684;

    // 0x140a0d01f: add rcx, qword ptr [rbp - 0x30]
    rcx = v12705;

    // 0x140a0d023: sub rcx, rax
    rcx = v12743;

    // 0x140a0d026: add r14, rax
    r14 = v12713;

    // 0x140a0d029: mov rax, qword ptr [rbp - 0x18]
    rax = v11688;

    // 0x140a0d02d: or rax, qword ptr [rbp - 0x50]
    rax = v12767;

    // 0x140a0d035: imul rdx, rax
    rdx = v12735;

    // 0x140a0d039: sub rcx, rdx
    rcx = t111;

    // 0x140a0d03c: add r14, rdx
    r14 = t112;

    // 0x140a0d03f: mov rax, r15
    rax = v12314;

    // 0x140a0d046: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12190;

    // 0x140a0d04a: or rax, rbx
    rax = v12820;

    // 0x140a0d055: add r14, rcx
    r14 = v12799;

    // 0x140a0d066: mov rax, qword ptr [rbp - 0x140]
    rax = v8968;

    // 0x140a0d06d: mov rcx, rax
    rcx = v12865;

    // 0x140a0d070: imul rcx, rdx
    rcx = t113;

    // 0x140a0d074: mov rsi, r11
    rsi = v12591;

    // 0x140a0d077: or rsi, r12
    rsi = v12873;

    // 0x140a0d07e: mov r14, r12
    r14 = v12729;

    // 0x140a0d081: imul rsi, rax
    rsi = v12865;

    // 0x140a0d085: mov r11, rax
    r11 = v12865;

    // 0x140a0d096: imul rax, rsi
    rax = t114;

    // 0x140a0d09a: add rax, rcx
    rax = t115;

    // 0x140a0d0a1: imul rcx, rsi
    rcx = t116;

    // 0x140a0d0af: imul rdi, r11
    rdi = t117;

    // 0x140a0d0b3: imul r11, r9
    r11 = t118;

    // 0x140a0d0d2: mov r8, qword ptr [rbp - 0x38]
    r8 = v9625;

    // 0x140a0d0dc: add rdi, rcx
    rdi = t119;

    // 0x140a0d0df: add r11, rcx
    r11 = t120;

    // 0x140a0d0eb: mov r12, r13
    r12 = v12954;

    // 0x140a0d0f1: lea rcx, [r11 + r12]
    rcx = t121;

    // 0x140a0d0f9: add r12, r11
    r12 = t122;

    // 0x140a0d0fc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12769;

    // 0x140a0d100: imul rdi, rsi
    rdi = v12962;

    // 0x140a0d104: add rax, rdi
    rax = t123;

    // 0x140a0d107: sub rcx, rdi
    rcx = t124;

    // 0x140a0d10a: sub r12, rdi
    r12 = t125;

    // 0x140a0d111: add rax, rcx
    rax = v13024;

    // 0x140a0d114: sub r12, rcx
    r12 = v13040;

    // 0x140a0d11b: add r12, rax
    r12 = v13052;

    // 0x140a0d12c: mov r9, qword ptr [rbp - 0x60]
    r9 = v8981;

    // 0x140a0d141: mov rdi, qword ptr [rbp - 0x118]
    rdi = v11168;

    // 0x140a0d14a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9484;

    // 0x140a0d14e: or rbx, r14
    rbx = v12893;

    // 0x140a0d151: or rbx, rdi
    rbx = v13109;

    // 0x140a0d154: mov rdx, rbx
    rdx = v13125;

    // 0x140a0d15b: mov rdi, rdx
    rdi = v13134;

    // 0x140a0d16c: add rdi, rcx
    rdi = v13086;

    // 0x140a0d177: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9550;

    // 0x140a0d17e: add rcx, rdx
    rcx = v13162;

    // 0x140a0d181: add r9, rdx
    r9 = v13158;

    // 0x140a0d184: mov rax, r9
    rax = v13172;

    // 0x140a0d187: imul rcx, rsi
    rcx = v13164;

    // 0x140a0d191: mov r10, qword ptr [rbp - 0x48]
    r10 = v12822;

    // 0x140a0d199: add rax, rdi
    rax = v13186;

    // 0x140a0d1a0: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11826;

    // 0x140a0d1b3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v8983;

    // 0x140a0d1ba: mov r9, qword ptr [rbp - 0x130]
    r9 = v9725;

    // 0x140a0d1c1: sub rdi, r9
    rdi = v13240;

    // 0x140a0d1db: or r11, r10
    r11 = v13202;

    // 0x140a0d1de: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8996;

    // 0x140a0d1e5: mov rax, qword ptr [rbp - 0x148]
    rax = v9358;

    // 0x140a0d1ec: sub rcx, rax
    rcx = v13293;

    // 0x140a0d1f3: add rcx, rax
    rcx = v13295;

    // 0x140a0d1fa: mov rax, rdi
    rax = v13244;

    // 0x140a0d201: add rax, r9
    rax = v13242;

    // 0x140a0d20b: mov rcx, r9
    rcx = v13242;

    // 0x140a0d218: mov rdi, qword ptr [rbp - 0x160]
    rdi = v9022;

    // 0x140a0d21f: mov rdx, rdi
    rdx = v13357;

    // 0x140a0d222: imul rdx, rax
    rdx = t126;

    // 0x140a0d226: mov r14, qword ptr [rbp - 0xd8]
    r14 = v9035;

    // 0x140a0d22d: sub rcx, r14
    rcx = v13353;

    // 0x140a0d230: mov r8, qword ptr [rbp - 0x78]
    r8 = v12875;

    // 0x140a0d238: imul r8, rdi
    r8 = v13357;

    // 0x140a0d23c: mov r15, rdi
    r15 = v13357;

    // 0x140a0d24d: imul r9, r8
    r9 = t127;

    // 0x140a0d251: add r9, rdx
    r9 = t128;

    // 0x140a0d258: imul rdx, r8
    rdx = t129;

    // 0x140a0d266: mov r8, r15
    r8 = v13385;

    // 0x140a0d269: imul r10, r15
    r10 = t130;

    // 0x140a0d26d: imul r8, rdi
    r8 = t131;

    // 0x140a0d271: mov r15, r8
    r15 = v13417;

    // 0x140a0d292: add r10, rdx
    r10 = t132;

    // 0x140a0d295: add r15, rdx
    r15 = t133;

    // 0x140a0d298: lea rdx, [r15 + r8]
    rdx = t134;

    // 0x140a0d2a0: add r8, r15
    r8 = t135;

    // 0x140a0d2a3: mov r13, rsi
    r13 = v13018;

    // 0x140a0d2a6: imul r10, rsi
    r10 = v13449;

    // 0x140a0d2aa: add r9, r10
    r9 = t136;

    // 0x140a0d2ad: sub rdx, r10
    rdx = t137;

    // 0x140a0d2b0: sub r8, r10
    r8 = t138;

    // 0x140a0d2b8: add r9, rdx
    r9 = v13485;

    // 0x140a0d2bb: sub r8, rdx
    r8 = v13501;

    // 0x140a0d2c3: add r8, r9
    r8 = v13513;

    // 0x140a0d2c6: mov r15, qword ptr [rbp - 0x68]
    r15 = v9076;

    // 0x140a0d2ca: mov esi, r15d
    rsi = t139;

    // 0x140a0d2cd: mov rax, r14
    rax = v13365;

    // 0x140a0d2d0: sub rsi, r14
    rsi = v13544;

    // 0x140a0d2d3: sub rsi, rcx
    rsi = v13548;

    // 0x140a0d2d6: imul rsi, r13
    rsi = v13556;

    // 0x140a0d2da: add rsi, rcx
    rsi = v13564;

    // 0x140a0d2dd: add rax, rsi
    rax = v13568;

    // 0x140a0d2e0: neg rsi
    rsi = t140;

    // 0x140a0d2e3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12822;

    // 0x140a0d2eb: add rsi, rax
    rsi = v13576;

    // 0x140a0d2fc: mov r10, qword ptr [rbp - 0xb0]
    r10 = v9048;

    // 0x140a0d303: imul rdx, r10
    rdx = t141;

    // 0x140a0d30b: mov rdi, rbx
    rdi = v13616;

    // 0x140a0d31c: add rdi, rdx
    rdi = v13612;

    // 0x140a0d323: mov rax, r10
    rax = v13610;

    // 0x140a0d326: imul rax, r9
    rax = t142;

    // 0x140a0d32a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9579;

    // 0x140a0d331: add rdx, rbx
    rdx = v13646;

    // 0x140a0d334: add rax, rbx
    rax = v13642;

    // 0x140a0d337: imul rdx, r13
    rdx = v13648;

    // 0x140a0d33b: mov rbx, r13
    rbx = v13479;

    // 0x140a0d33e: add rdi, rdx
    rdi = t143;

    // 0x140a0d341: sub rax, rdx
    rax = t144;

    // 0x140a0d348: add rax, rdi
    rax = v13670;

    // 0x140a0d352: mov rax, qword ptr [rbp - 0xc0]
    rax = v9050;

    // 0x140a0d359: mov rdx, qword ptr [rbp - 0x170]
    rdx = v9230;

    // 0x140a0d360: sub rax, rdx
    rax = v13709;

    // 0x140a0d367: add rax, rdx
    rax = v13711;

    // 0x140a0d371: mov rax, qword ptr [rbp - 0xc8]
    rax = v9063;

    // 0x140a0d378: mov rdx, qword ptr [rbp - 0x178]
    rdx = v9166;

    // 0x140a0d37f: sub rax, rdx
    rax = v13744;

    // 0x140a0d386: add rax, rdx
    rax = v13746;

    // 0x140a0d390: mov rax, r15
    rax = v13541;

    // 0x140a0d393: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9294;

    // 0x140a0d39a: sub rax, rdx
    rax = v13779;

    // 0x140a0d3a1: add rax, rdx
    rax = v13781;

    // 0x140a0d3a8: mov rax, qword ptr [rbp - 0x28]
    rax = v11282;

    // 0x140a0d3ac: mov r15, qword ptr [rbp - 0x180]
    r15 = v9089;

    // 0x140a0d3b3: imul rax, r15
    rax = v13816;

    // 0x140a0d3c5: imul rdi, rax
    rdi = t145;

    // 0x140a0d3d7: imul r11, rax
    r11 = t146;

    // 0x140a0d3db: imul r10, r15
    r10 = t147;

    // 0x140a0d3df: add r10, r11
    r10 = t148;

    // 0x140a0d3e2: mov rax, qword ptr [rbp - 0x30]
    rax = v11525;

    // 0x140a0d3e6: lea r14, [r10 + rax]
    r14 = v13842;

    // 0x140a0d3f9: imul rax, r15
    rax = t149;

    // 0x140a0d3fd: sub r11, r14
    r11 = v13834;

    // 0x140a0d400: add r11, rax
    r11 = t150;

    // 0x140a0d40d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8996;

    // 0x140a0d414: mov rax, rcx
    rax = v13882;

    // 0x140a0d417: and rax, r13
    rax = t151;

    // 0x140a0d41a: add rax, rax
    rax = t152;

    // 0x140a0d41d: add r13, rcx
    r13 = t153;

    // 0x140a0d420: mov rdx, r13
    rdx = v13901;

    // 0x140a0d423: sub r13, rax
    r13 = t154;

    // 0x140a0d430: mov r9, rcx
    r9 = v13882;

    // 0x140a0d433: and r9, rax
    r9 = t155;

    // 0x140a0d436: and rdx, rax
    rdx = t156;

    // 0x140a0d439: and r13, rax
    r13 = t157;

    // 0x140a0d446: imul r15, rax
    r15 = t158;

    // 0x140a0d44a: imul r11, rbx
    r11 = v13872;

    // 0x140a0d44e: mov rax, rcx
    rax = v13882;

    // 0x140a0d451: shr rax, 0x22
    rax = t159;

    // 0x140a0d455: shr rcx, 0x21
    rcx = t160;

    // 0x140a0d459: and ecx, 0x3d474a3a
    rcx = t161;

    // 0x140a0d45f: mov rbx, rcx
    rbx = v13971;

    // 0x140a0d467: seta cl
    rcx = t162;

    // 0x140a0d46a: or ecx, ebx
    rcx = t163;

    // 0x140a0d46f: mov rdx, qword ptr [rbp - 0x158]
    rdx = v8190;

    // 0x140a0d476: mov rbx, qword ptr [rbp - 0x88]
    rbx = v12511;

    // 0x140a0d480: mov r9, qword ptr [rbp - 0x80]
    r9 = v12844;

    // 0x140a0d48c: mov r9, qword ptr [rbp - 0x60]
    r9 = v13208;

    // 0x140a0d494: mov r9, qword ptr [rbp - 0xb8]
    r9 = v13334;

    // 0x140a0d49f: mov r9, qword ptr [rbp - 0x58]
    r9 = v13309;

    // 0x140a0d4b8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v13690;

    // 0x140a0d4c6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v13725;

    // 0x140a0d4d4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v13760;

    // 0x140a0d4e2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v13795;

    // 0x140a0d4ed: mov r12, rdx
    r12 = v14013;

    // 0x140a0d4f0: adc eax, 0
    rax = t164;

    // 0x140a0d4f3: sub eax, ecx
    rax = t165;

    // 0x140a0d4f5: add eax, 0x1ea3a51d
    rax = t166;

    // 0x140a0d4fa: shl rax, 0x22
    rax = t167;

    // 0x140a0d4fe: or rax, r13
    rax = t168;

    // 0x140a0d501: lea rdx, [r10 + rax]
    rdx = t169;

    // 0x140a0d50f: imul rax, rcx
    rax = t170;

    // 0x140a0d513: add rax, r10
    rax = t171;

    // 0x140a0d516: add rdi, r15
    rdi = t172;

    // 0x140a0d519: sub rdx, r14
    rdx = v14208;

    // 0x140a0d51c: sub rax, r14
    rax = v14216;

    // 0x140a0d51f: add rdi, r14
    rdi = v14224;

    // 0x140a0d522: sub rdx, r11
    rdx = t173;

    // 0x140a0d525: sub rax, r11
    rax = t174;

    // 0x140a0d528: add rdi, r11
    rdi = t175;

    // 0x140a0d52b: mov r11, qword ptr [rbp - 0x10]
    r11 = v12190;

    // 0x140a0d533: sub rax, rdx
    rax = v14264;

    // 0x140a0d536: add rdi, rdx
    rdi = v14272;

    // 0x140a0d539: mov r10, qword ptr [rbp - 0x20]
    r10 = v12314;

    // 0x140a0d541: add rdi, rax
    rdi = v14294;

    // 0x140a0d556: sub rax, qword ptr [rbp - 0xd0]
    rax = v14327;

    // 0x140a0d55d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8767;

    // 0x140a0d564: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11616;

    // 0x140a0d56e: add rcx, qword ptr [rbp - 0x30]
    rcx = v14341;

    // 0x140a0d572: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11282;

    // 0x140a0d576: imul rax, rsi
    rax = v14329;

    // 0x140a0d57d: mov rdi, rcx
    rdi = v14363;

    // 0x140a0d58d: mov r14, qword ptr [rbp - 0x18]
    r14 = v12769;

    // 0x140a0d591: imul rcx, r14
    rcx = v14375;

    // 0x140a0d595: mov rdi, qword ptr [rbp - 0x98]
    rdi = v12381;

    // 0x140a0d5ca: add rcx, rdi
    rcx = v14443;

    // 0x140a0d60e: mov rcx, rdx
    rcx = v14337;

    // 0x140a0d611: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9009;

    // 0x140a0d61b: add rcx, rax
    rcx = v14514;

    // 0x140a0d61e: mov rax, rcx
    rax = v14522;

    // 0x140a0d646: imul rax, rsi
    rax = v14561;

    // 0x140a0d65b: imul r9, rsi
    r9 = v14569;

    // 0x140a0d671: sub r9, rdx
    r9 = v14577;

    // 0x140a0d681: imul rsi, r14
    rsi = v14605;

    // 0x140a0d699: sub r9, rdi
    r9 = v14617;

    // 0x140a0d6a3: add rax, rdx
    rax = v14651;

    // 0x140a0d6a9: add rax, rdi
    rax = v14667;

    // 0x140a0d6ac: add rax, r9
    rax = v14675;

    // 0x140a0d6bc: pop rbp
    rbp = v8740;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14477;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14542;

    // 0x14038d65a: mov rsp, r12
    rsp = v14165;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t176;
    zmm0 = t177;
    zmm0 = t178;
    zmm0 = t179;
    zmm0 = t180;
    zmm0 = t181;

    // 0x14038d691: mov r12, rsp
    r12 = v15523;

    // 0x1429e621b: mov rbp, rsp
    rbp = v15615;

    // 0x1429e6239: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1429e6246: mov esi, ecx
    rsi = t182;

    // 0x1429e6248: and esi, ebx
    rsi = t183;

    // 0x1429e624a: lea r11d, [r14 + rcx]
    r11 = t184;

    // 0x1429e624e: and r11d, ebx
    r11 = t185;

    // 0x1429e6251: mov rax, r14
    rax = v15637;

    // 0x1429e6258: mov rdi, rcx
    rdi = v15652;

    // 0x1429e625b: mov r9, rcx
    r9 = v15652;

    // 0x1429e6265: shr rdi, 0x16
    rdi = t186;

    // 0x1429e6269: mov edx, edi
    rdx = t187;

    // 0x1429e626b: and edx, ebx
    rdx = t188;

    // 0x1429e6275: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v15576;

    // 0x1429e627f: add edi, eax
    rdi = t189;

    // 0x1429e6281: mov esi, edi
    rsi = t189;

    // 0x1429e6283: and esi, ebx
    rsi = t190;

    // 0x1429e6285: shl rdi, 0x16
    rdi = t191;

    // 0x1429e6289: or r11, rdi
    r11 = t192;

    // 0x1429e628c: mov rdi, r14
    rdi = v15637;

    // 0x1429e6293: shr r9, 0x2c
    r9 = t193;

    // 0x1429e6297: add r9d, edi
    r9 = t194;

    // 0x1429e62b0: add edx, r9d
    rdx = t194;

    // 0x1429e62b3: shl rdx, 0x2c
    rdx = t195;

    // 0x1429e62c1: and r11, rax
    r11 = t196;

    // 0x1429e62c4: or r11, rdx
    r11 = t197;

    // 0x1429e62c7: mov r15, r11
    r15 = v15876;

    // 0x1429e630f: mov rdi, r10
    rdi = v15639;

    // 0x1429e6318: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v14113;

    // 0x1429e6327: movzx edx, cl
    rdx = t198;

    // 0x1429e6334: mov r11, rdx
    r11 = v15989;

    // 0x1429e6337: xor r11, r9
    r11 = t199;

    // 0x1429e633a: imul r11, r9
    r11 = t200;

    // 0x1429e633e: mov rcx, r11
    rcx = v16002;

    // 0x1429e6341: shr rcx, 0x3c
    rcx = t201;

    // 0x1429e6345: mov r10, r11
    r10 = v16002;

    // 0x1429e6348: shr r10, 0x20
    r10 = t202;

    // 0x1429e634c: shr r10, cl
    r10 = t203;

    // 0x1429e635c: xor r10, r11
    r10 = t204;

    // 0x1429e635f: imul r10, r9
    r10 = t205;

    // 0x1429e636d: mov r11, rdx
    r11 = v15989;

    // 0x1429e6370: xor r11, r9
    r11 = t206;

    // 0x1429e6373: imul r11, r9
    r11 = t207;

    // 0x1429e6377: mov rcx, r11
    rcx = v16063;

    // 0x1429e637a: shr rcx, 0x3c
    rcx = t208;

    // 0x1429e637e: mov rsi, r11
    rsi = v16063;

    // 0x1429e6381: shr rsi, 0x20
    rsi = t209;

    // 0x1429e6385: shr rsi, cl
    rsi = t210;

    // 0x1429e6388: xor rsi, r11
    rsi = t211;

    // 0x1429e638b: imul rsi, r9
    rsi = t212;

    // 0x1429e638f: xor r10, rsi
    r10 = t213;

    // 0x1429e639c: xor r9, r10
    r9 = t214;

    // 0x1429e63a9: mov r11, rdx
    r11 = v15989;

    // 0x1429e63ac: xor r11, r10
    r11 = t215;

    // 0x1429e63af: imul r11, r10
    r11 = t216;

    // 0x1429e63b3: mov rcx, r11
    rcx = v16130;

    // 0x1429e63b6: shr rcx, 0x3c
    rcx = t217;

    // 0x1429e63ba: mov rbx, r11
    rbx = v16130;

    // 0x1429e63bd: shr rbx, 0x20
    rbx = t218;

    // 0x1429e63c1: shr rbx, cl
    rbx = t219;

    // 0x1429e63c4: xor rbx, r11
    rbx = t220;

    // 0x1429e63c7: imul rbx, r10
    rbx = t221;

    // 0x1429e63cb: xor rbx, rsi
    rbx = t222;

    // 0x1429e63d8: xor rcx, rbx
    rcx = t223;

    // 0x1429e63e2: sub r10, r15
    r10 = t224;

    // 0x1429e63e5: imul r10, r8
    r10 = v16188;

    // 0x1429e63fe: or rcx, r9
    rcx = t225;

    // 0x1429e6401: sete bl
    rbx = t226;

    // 0x1429e640e: mov r10, rdx
    r10 = v15989;

    // 0x1429e6411: xor r10, r9
    r10 = t227;

    // 0x1429e6414: imul r10, r9
    r10 = t228;

    // 0x1429e6418: mov rcx, r10
    rcx = v16259;

    // 0x1429e641b: shr rcx, 0x3c
    rcx = t229;

    // 0x1429e641f: mov r11, r10
    r11 = v16259;

    // 0x1429e6422: shr r11, 0x20
    r11 = t230;

    // 0x1429e6426: shr r11, cl
    r11 = t231;

    // 0x1429e6429: xor r11, r10
    r11 = t232;

    // 0x1429e642c: imul r11, r9
    r11 = t233;

    // 0x1429e6430: xor r11, rsi
    r11 = t234;

    // 0x1429e6445: sete cl
    rcx = t235;

    // 0x1429e6448: and ecx, ebx
    rcx = t236;

    // 0x1429e644a: mov r10, rcx
    r10 = v16321;

    // 0x1429e647e: imul rcx, r10
    rcx = t237;

    // 0x1429e6482: sub r9, rcx
    r9 = t238;

    // 0x1429e648f: add rdi, r9
    rdi = t239;

    // 0x1429e6492: imul rax, r10
    rax = t240;

    // 0x1429e64a7: mov rbx, r10
    rbx = v16415;

    // 0x1429e64aa: mov r11, r10
    r11 = v16415;

    // 0x1429e64ad: sub rbx, rax
    rbx = t241;

    // 0x1429e64b0: add rax, r9
    rax = t242;

    // 0x1429e64ba: imul rbx, r8
    rbx = v16427;

    // 0x1429e64c5: add r9, rcx
    r9 = t243;

    // 0x1429e64c8: imul rdi, r8
    rdi = v16399;

    // 0x1429e64cc: add r9, rdi
    r9 = t244;

    // 0x1429e64fd: sub r11, rcx
    r11 = t245;

    // 0x1429e6500: sub r11, rdi
    r11 = t246;

    // 0x1429e6503: mov rax, r11
    rax = v16552;

    // 0x1429e654f: imul r9, r8
    r9 = v16590;

    // 0x1429e6567: xor rdx, r9
    rdx = t247;

    // 0x1429e656a: imul rdx, r9
    rdx = t248;

    // 0x1429e656e: mov rcx, rdx
    rcx = v16661;

    // 0x1429e6571: shr rcx, 0x3c
    rcx = t249;

    // 0x1429e6575: mov rdi, rdx
    rdi = v16661;

    // 0x1429e6578: shr rdi, 0x20
    rdi = t250;

    // 0x1429e657c: shr rdi, cl
    rdi = t251;

    // 0x1429e657f: xor rdi, rdx
    rdi = t252;

    // 0x1429e6582: imul rdi, r9
    rdi = t253;

    // 0x1429e6586: xor rdi, rsi
    rdi = t254;

    // 0x1429e659b: mov rbx, r9
    rbx = v16708;

    // 0x1429e659e: xor rbx, r11
    rbx = v16710;

    // 0x1429e65a5: mov rcx, rbx
    rcx = v16721;

    // 0x1429e65ac: mov rdx, rbx
    rdx = v16721;

    // 0x1429e65c0: add rsi, rdi
    rsi = t255;

    // 0x1429e65d4: mov r11, r9
    r11 = v16708;

    // 0x1429e65d7: xor r11, rdi
    r11 = v16771;

    // 0x1429e65de: mov rcx, r11
    rcx = v16782;

    // 0x1429e65e5: mov rbx, r11
    rbx = v16782;

    // 0x1429e6610: mov r15, r9
    r15 = v16708;

    // 0x1429e6613: xor r15, rbx
    r15 = v16838;

    // 0x1429e661a: mov rcx, r15
    rcx = v16849;

    // 0x1429e6621: mov r11, r15
    r11 = v16849;

    // 0x1429e663f: mov r15, r9
    r15 = v16708;

    // 0x1429e6642: xor r15, rbx
    r15 = v16896;

    // 0x1429e6649: mov rcx, r15
    rcx = v16907;

    // 0x1429e6650: mov r10, r12
    r10 = v15532;

    // 0x1429e6657: mov r12, r15
    r12 = v16907;

    // 0x1429e665e: shr r12, cl
    r12 = v16935;

    // 0x1429e6688: mov r12, qword ptr [rbp - 0x10]
    r12 = v16531;

    // 0x1429e668c: imul rax, r12
    rax = v16560;

    // 0x1429e6697: imul rsi, qword ptr [rbp - 0x48]
    rsi = t256;

    // 0x1429e66b8: sub rbx, rsi
    rbx = t257;

    // 0x1429e66bb: imul rbx, rax
    rbx = v17048;

    // 0x1429e66cd: mov r8, rax
    r8 = v17071;

    // 0x1429e66de: mov rdi, r9
    rdi = v16708;

    // 0x1429e66e1: xor rdi, rax
    rdi = v17091;

    // 0x1429e66e8: mov rcx, rdi
    rcx = v17102;

    // 0x1429e66ef: mov r11, rdi
    r11 = v17102;

    // 0x1429e6703: add rbx, rsi
    rbx = t258;

    // 0x1429e6706: sub r11, rbx
    r11 = t259;

    // 0x1429e6713: add rdi, r11
    rdi = t260;

    // 0x1429e6716: mov r11, qword ptr [r10 + 8]
    r11 = v14028;

    // 0x1429e6724: mov rsi, r11
    rsi = v17175;

    // 0x1429e6727: xor rsi, rdx
    rsi = t261;

    // 0x1429e672a: imul rsi, rdx
    rsi = t262;

    // 0x1429e672e: mov rcx, rsi
    rcx = v17188;

    // 0x1429e6731: shr rcx, 0x3c
    rcx = t263;

    // 0x1429e6735: mov rax, rsi
    rax = v17188;

    // 0x1429e6738: shr rax, 0x20
    rax = t264;

    // 0x1429e673c: shr rax, cl
    rax = t265;

    // 0x1429e6743: add rdi, rbx
    rdi = v17149;

    // 0x1429e6746: xor rax, rsi
    rax = t266;

    // 0x1429e6749: imul rax, rdx
    rax = t267;

    // 0x1429e6757: mov rbx, r11
    rbx = v17175;

    // 0x1429e675a: xor rbx, rdx
    rbx = t268;

    // 0x1429e675d: imul rbx, rdx
    rbx = t269;

    // 0x1429e6761: mov rcx, rbx
    rcx = v17251;

    // 0x1429e6764: shr rcx, 0x3c
    rcx = t270;

    // 0x1429e6768: mov rsi, rbx
    rsi = v17251;

    // 0x1429e676b: shr rsi, 0x20
    rsi = t271;

    // 0x1429e676f: shr rsi, cl
    rsi = t272;

    // 0x1429e6772: xor rsi, rbx
    rsi = t273;

    // 0x1429e6775: imul rsi, rdx
    rsi = t274;

    // 0x1429e6779: xor rsi, rax
    rsi = t275;

    // 0x1429e6786: mov r15, r11
    r15 = v17175;

    // 0x1429e6789: xor r15, rbx
    r15 = t276;

    // 0x1429e678c: imul r15, rbx
    r15 = t277;

    // 0x1429e6790: mov rcx, r15
    rcx = v17309;

    // 0x1429e6793: shr rcx, 0x3c
    rcx = t278;

    // 0x1429e6797: mov rdx, r15
    rdx = v17309;

    // 0x1429e679a: shr rdx, 0x20
    rdx = t279;

    // 0x1429e679e: shr rdx, cl
    rdx = t280;

    // 0x1429e67ab: xor rcx, rsi
    rcx = t281;

    // 0x1429e67ae: mov r8, rcx
    r8 = v17340;

    // 0x1429e67b8: xor rdx, r15
    rdx = t282;

    // 0x1429e67bb: imul rdx, rbx
    rdx = t283;

    // 0x1429e67bf: xor rdx, rax
    rdx = t284;

    // 0x1429e67cc: mov rbx, r11
    rbx = v17175;

    // 0x1429e67cf: xor rbx, rsi
    rbx = t285;

    // 0x1429e67d2: imul rbx, rsi
    rbx = t286;

    // 0x1429e67d6: mov rcx, rbx
    rcx = v17389;

    // 0x1429e67d9: shr rcx, 0x3c
    rcx = t287;

    // 0x1429e67dd: mov r15, rbx
    r15 = v17389;

    // 0x1429e67e0: shr r15, 0x20
    r15 = t288;

    // 0x1429e67e4: shr r15, cl
    r15 = t289;

    // 0x1429e67f1: xor rcx, rdx
    rcx = t290;

    // 0x1429e67f4: mov rdx, rcx
    rdx = v17420;

    // 0x1429e67fe: xor r15, rbx
    r15 = t291;

    // 0x1429e6801: imul r15, rsi
    r15 = t292;

    // 0x1429e6805: xor r15, rax
    r15 = t293;

    // 0x1429e6812: xor rcx, r15
    rcx = t294;

    // 0x1429e6815: mov rbx, rcx
    rbx = v17460;

    // 0x1429e681f: mov r10, r12
    r10 = v16992;

    // 0x1429e6832: sub rsi, rdi
    rsi = t295;

    // 0x1429e683c: imul rsi, rcx
    rsi = v17493;

    // 0x1429e6840: mov rcx, rdx
    rcx = v17427;

    // 0x1429e6843: or rcx, r8
    rcx = t296;

    // 0x1429e6846: or rcx, rbx
    rcx = t297;

    // 0x1429e684e: sete cl
    rcx = t298;

    // 0x1429e6851: and ecx, r10d
    rcx = t299;

    // 0x1429e6854: mov r8, rcx
    r8 = v17539;

    // 0x1429e6865: mov r10, r11
    r10 = v17175;

    // 0x1429e6868: xor r10, rdx
    r10 = t300;

    // 0x1429e686b: imul r10, rdx
    r10 = t301;

    // 0x1429e686f: mov rcx, r10
    rcx = v17570;

    // 0x1429e6872: shr rcx, 0x3c
    rcx = t302;

    // 0x1429e6876: mov rbx, r10
    rbx = v17570;

    // 0x1429e6879: shr rbx, 0x20
    rbx = t303;

    // 0x1429e687d: shr rbx, cl
    rbx = t304;

    // 0x1429e6880: xor rbx, r10
    rbx = t305;

    // 0x1429e6883: imul rbx, rdx
    rbx = t306;

    // 0x1429e6887: xor rbx, rax
    rbx = t307;

    // 0x1429e688a: sub rbx, rdi
    rbx = t308;

    // 0x1429e688d: sub rbx, rsi
    rbx = t309;

    // 0x1429e689a: add rdx, rbx
    rdx = t310;

    // 0x1429e689d: imul rdx, r8
    rdx = t311;

    // 0x1429e68ad: mov r8, r13
    r8 = v15737;

    // 0x1429e68e1: mov r15, r14
    r15 = v15637;

    // 0x1429e68e4: xor r15, r10
    r15 = v17720;

    // 0x1429e68eb: mov rcx, r15
    rcx = v17731;

    // 0x1429e68f2: mov rbx, r15
    rbx = v17731;

    // 0x1429e68f9: shr rbx, cl
    rbx = v17746;

    // 0x1429e6906: mov r13, r14
    r13 = v15637;

    // 0x1429e6909: xor r13, r12
    r13 = v17760;

    // 0x1429e6910: mov rcx, r13
    rcx = v17771;

    // 0x1429e6917: mov rax, r13
    rax = v17771;

    // 0x1429e6949: mov r15, r14
    r15 = v15637;

    // 0x1429e694c: xor r15, rbx
    r15 = v17838;

    // 0x1429e6953: mov rcx, r15
    rcx = v17849;

    // 0x1429e695a: mov r12, r15
    r12 = v17849;

    // 0x1429e6985: mov r12, r14
    r12 = v15637;

    // 0x1429e6988: xor r12, rbx
    r12 = v17905;

    // 0x1429e698f: mov rcx, r12
    rcx = v17916;

    // 0x1429e6996: mov r13, r12
    r13 = v17916;

    // 0x1429e69bd: mov r8, qword ptr [rbp - 0x10]
    r8 = v17707;

    // 0x1429e69c4: lea r10, [rsi + rdx]
    r10 = t312;

    // 0x1429e69c8: add r10, rdi
    r10 = t313;

    // 0x1429e69d5: sub rbx, r10
    rbx = t314;

    // 0x1429e69f8: xor r14, r15
    r14 = v18043;

    // 0x1429e69ff: mov rcx, r14
    rcx = v18052;

    // 0x1429e6a06: mov r13, r14
    r13 = v18052;

    // 0x1429e6a0d: shr r13, cl
    r13 = v18067;

    // 0x1429e6a28: mov rax, r13
    rax = v18110;

    // 0x1429e6a2b: sub rax, rdi
    rax = t315;

    // 0x1429e6a2e: sub rax, rsi
    rax = t316;

    // 0x1429e6a31: sub rax, rdx
    rax = t317;

    // 0x1429e6a34: sub rax, rbx
    rax = v18146;

    // 0x1429e6a41: add rcx, rax
    rcx = t318;

    // 0x1429e6a44: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15532;

    // 0x1429e6a48: mov rax, qword ptr [rdx]
    rax = v15555;

    // 0x1429e6a4f: add r10, rax
    r10 = t319;

    // 0x1429e6a52: add r10, rbx
    r10 = v18187;

    // 0x1429e6a5f: add rax, r10
    rax = t320;

    // 0x1429e6a66: add rax, rcx
    rax = v18205;

    // 0x1429e6a83: mov rsi, r9
    rsi = v16708;

    // 0x1429e6a8a: mov rcx, rax
    rcx = v18236;

    // 0x1429e6aa0: mov r12, rax
    r12 = v18236;

    // 0x1429e6ab3: mov r8, r9
    r8 = v16708;

    // 0x1429e6ae2: or rdx, r12
    rdx = v18428;

    // 0x1429e6ae5: mov rdi, rax
    rdi = v18236;

    // 0x1429e6aec: mov r12, r9
    r12 = v16708;

    // 0x1429e6af6: mov r12, r9
    r12 = v16708;

    // 0x1429e6b5e: sub rdx, r11
    rdx = t321;

    // 0x1429e6b61: add rdx, rdi
    rdx = v18649;

    // 0x1429e6b6c: add rax, rax
    rax = v18667;

    // 0x1429e6b79: lea r8, [r9 + rcx]
    r8 = v18682;

    // 0x1429e6b7d: mov rsi, r8
    rsi = v18684;

    // 0x1429e6b80: sub r8, rax
    r8 = v18684;

    // 0x1429e6b83: imul rdx, qword ptr [rbp - 0x48]
    rdx = t322;

    // 0x1429e6b95: mov rax, r9
    rax = v16708;

    // 0x1429e6bbf: sub r8, r11
    r8 = t323;

    // 0x1429e6bc2: add r8, rax
    r8 = t324;

    // 0x1429e6bc5: sub r8, rdx
    r8 = t325;

    // 0x1429e6bc8: imul r8, qword ptr [rbp - 0x58]
    r8 = v18802;

    // 0x1429e6bcd: add r8, rdx
    r8 = t326;

    // 0x1429e6bd0: mov rax, qword ptr [rbp - 0x20]
    rax = v17539;

    // 0x1429e6bd4: or rax, qword ptr [rbp - 0x18]
    rax = t327;

    // 0x1429e6bdc: add r11, r8
    r11 = t328;

    // 0x1429e6bdf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v18010;

    // 0x1429e6be3: or rcx, qword ptr [rbp - 0x10]
    rcx = v18081;

    // 0x1429e6beb: or rax, rcx
    rax = v18824;

    // 0x1429e6bee: or rax, qword ptr [rbp - 0x40]
    rax = v18870;

    // 0x1429e6bf6: neg r8
    r8 = t329;

    // 0x1429e6bf9: imul r8, rax
    r8 = t330;

    // 0x1429e6bfd: add r8, r11
    r8 = t331;

    // 0x1429e6c00: mov r13, qword ptr [rbp - 0x38]
    r13 = v15532;

    // 0x1429e6c04: mov r15, qword ptr [r13 + 0xf0]
    r15 = t332;

    // 0x1429e6c10: mov r10, r15
    r10 = v18917;

    // 0x1429e6c13: and r10, rax
    r10 = t333;

    // 0x1429e6c16: mov r14, r15
    r14 = v18917;

    // 0x1429e6c1d: shr r14, 0x18
    r14 = t334;

    // 0x1429e6c21: and r14, rax
    r14 = t335;

    // 0x1429e6c24: imul r9, r14, 0x369afb
    r9 = t336;

    // 0x1429e6c2b: mov rcx, r9
    rcx = v18957;

    // 0x1429e6c2e: shl rcx, 0x18
    rcx = t337;

    // 0x1429e6c32: imul rax, r10, 0x9565cd
    rax = t338;

    // 0x1429e6c39: mov rdi, rax
    rdi = v18970;

    // 0x1429e6c3c: shl rdi, 0x18
    rdi = t339;

    // 0x1429e6c40: imul r12, r10, 0x369afb
    r12 = t340;

    // 0x1429e6c47: add rdi, r12
    rdi = t341;

    // 0x1429e6c4a: mov rdx, rdi
    rdx = v18987;

    // 0x1429e6c4d: add rdi, rcx
    rdi = t342;

    // 0x1429e6c5a: and rdx, rcx
    rdx = t343;

    // 0x1429e6c5d: and rcx, rdi
    rcx = t344;

    // 0x1429e6c6a: mov r11, rdi
    r11 = v18997;

    // 0x1429e6c6d: and r11, rsi
    r11 = t345;

    // 0x1429e6c70: add r11, r11
    r11 = t346;

    // 0x1429e6c73: add rdi, rsi
    rdi = t347;

    // 0x1429e6c76: mov rsi, rdi
    rsi = v19040;

    // 0x1429e6c79: sub rdi, r11
    rdi = t348;

    // 0x1429e6c7c: and rsi, rbx
    rsi = t349;

    // 0x1429e6c7f: and rdi, rbx
    rdi = t350;

    // 0x1429e6c87: seta bl
    rbx = t351;

    // 0x1429e6c8a: imul r11d, r14d, 0x9565cd
    r11 = t352;

    // 0x1429e6c91: imul r10d, r10d, 0xff96d3
    r10 = t353;

    // 0x1429e6c98: add r10d, r11d
    r10 = t354;

    // 0x1429e6c9b: shr rax, 0x18
    rax = t355;

    // 0x1429e6c9f: add eax, r10d
    rax = t356;

    // 0x1429e6ca2: shr r9, 0x18
    r9 = t357;

    // 0x1429e6ca6: shr r15, 0x30
    r15 = t358;

    // 0x1429e6caa: imul r10d, r15d, 0x369afb
    r10 = t359;

    // 0x1429e6cb1: add r10d, r9d
    r10 = t360;

    // 0x1429e6cb4: add r10d, eax
    r10 = t361;

    // 0x1429e6cb7: mov rax, rcx
    rax = v19014;

    // 0x1429e6cba: shr rax, 0x24
    rax = t362;

    // 0x1429e6cc4: seta r11b
    r11 = t363;

    // 0x1429e6ccb: adc r11d, r10d
    r11 = t364;

    // 0x1429e6cce: mov r10, qword ptr [r13 + 0x30]
    r10 = v13072;

    // 0x1429e6cd6: mov r9, qword ptr [r13 + 0x170]
    r9 = v14308;

    // 0x1429e6ce8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15876;

    // 0x1429e6cec: mov r15, qword ptr [rbp - 0xd8]
    r15 = v16196;

    // 0x1429e6cf3: mov r12b, byte ptr [rbp - 2]
    r12 = t365;

    // 0x1429e6cfb: shr rcx, 0x23
    rcx = t366;

    // 0x1429e6cff: mov r15d, r11d
    r15 = t364;

    // 0x1429e6d02: shl r11d, 0xd
    r11 = t367;

    // 0x1429e6d06: or ecx, r11d
    rcx = t368;

    // 0x1429e6d09: and ecx, 0xe2c2896
    rcx = t369;

    // 0x1429e6d0f: or ecx, ebx
    rcx = t370;

    // 0x1429e6d11: shl r15d, 0xc
    r15 = t371;

    // 0x1429e6d22: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v16435;

    // 0x1429e6d29: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v16454;

    // 0x1429e6d38: adc eax, r15d
    rax = t372;

    // 0x1429e6d3b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v16481;

    // 0x1429e6d42: mov r11, qword ptr [rbp - 0xb8]
    r11 = v16633;

    // 0x1429e6d49: mov r9, qword ptr [rbp - 0xb0]
    r9 = v16994;

    // 0x1429e6d54: sub eax, ecx
    rax = t373;

    // 0x1429e6d56: add eax, 0x716144b
    rax = t374;

    // 0x1429e6d5b: shl rax, 0x24
    rax = t375;

    // 0x1429e6d5f: or rax, rdi
    rax = t376;

    // 0x1429e6d6d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v15913;

    // 0x1429e6d74: or rsi, rcx
    rsi = v19371;

    // 0x1429e6d77: or rsi, qword ptr [rbp - 0x30]
    rsi = v18010;

    // 0x1429e6d7b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18081;

    // 0x1429e6d7f: or rsi, rdx
    rsi = v19394;

    // 0x1429e6d82: or rsi, qword ptr [rbp - 0x20]
    rsi = v18824;

    // 0x1429e6d86: or rsi, qword ptr [rbp - 0x40]
    rsi = v19403;

    // 0x1429e6d8a: sub r10, rax
    r10 = t377;

    // 0x1429e6d8d: imul r10, rsi
    r10 = t378;

    // 0x1429e6d91: mov rdi, rsi
    rdi = v19410;

    // 0x1429e6d94: add r10, rax
    r10 = t379;

    // 0x1429e6dbc: imul rax, rdi
    rax = t380;

    // 0x1429e6dcd: mov rsi, qword ptr [rbp - 0x90]
    rsi = v17666;

    // 0x1429e6dd4: or rsi, rcx
    rsi = v19488;

    // 0x1429e6dd7: or rsi, rdx
    rsi = v19490;

    // 0x1429e6dda: mov rcx, rsi
    rcx = v19497;

    // 0x1429e6de7: imul rsi, rcx
    rsi = v19506;

    // 0x1429e6df8: imul rcx, qword ptr [rbp - 0x60]
    rcx = v18917;

    // 0x1429e6dfd: mov r9, qword ptr [rbp - 0x58]
    r9 = v17028;

    // 0x1429e6e01: mov rsi, r9
    rsi = v19526;

    // 0x1429e6e04: mov rbx, qword ptr [rbp - 0x48]
    rbx = v16321;

    // 0x1429e6e08: or rsi, rbx
    rsi = t381;

    // 0x1429e6e0b: or rsi, qword ptr [rbp - 0x18]
    rsi = t382;

    // 0x1429e6e19: imul rdi, rsi
    rdi = t383;

    // 0x1429e6e27: add rsi, rdi
    rsi = t384;

    // 0x1429e6e2a: imul rsi, qword ptr [rbp - 0xf8]
    rsi = t385;

    // 0x1429e6e32: mov r12, qword ptr [rbp - 0x98]
    r12 = v17460;

    // 0x1429e6e39: or r12, qword ptr [rbp - 0xa0]
    r12 = t386;

    // 0x1429e6e40: add rax, r15
    rax = t387;

    // 0x1429e6e43: mov rdi, qword ptr [rbp - 0x100]
    rdi = v15652;

    // 0x1429e6e4a: mov rdx, r13
    rdx = v19221;

    // 0x1429e6e4d: sub rdi, r13
    rdi = v19583;

    // 0x1429e6e57: or r12, qword ptr [rbp - 0xa8]
    r12 = t388;

    // 0x1429e6e5e: mov r12, qword ptr [rbp - 0x38]
    r12 = v15532;

    // 0x1429e6e62: mov r13, qword ptr [rbp - 0x50]
    r13 = v18217;

    // 0x1429e6e89: setne al
    rax = t389;

    // 0x1429e6e8c: or al, r14b
    rax = t389;

    // 0x1429e6e8f: and al, r11b
    rax = t390;

    // 0x1429e6e92: movzx eax, al
    rax = t391;

    // 0x1429e6e95: or rax, qword ptr [rbp - 0x70]
    rax = v19699;

    // 0x1429e6e99: imul rax, rdi
    rax = t392;

    // 0x1429e6e9d: add rax, rdx
    rax = v19708;

    // 0x1429e6ea8: mov rax, qword ptr [rbp - 0x68]
    rax = v19208;

    // 0x1429e6eac: mov rcx, qword ptr [rbp - 0x28]
    rcx = v19296;

    // 0x1429e6eb0: sub rcx, rax
    rcx = t393;

    // 0x1429e6eb3: imul rcx, rbx
    rcx = t394;

    // 0x1429e6eb7: sub r15, rax
    r15 = t395;

    // 0x1429e6eba: sub r15, rcx
    r15 = t396;

    // 0x1429e6ebd: mov rdi, r9
    rdi = v19526;

    // 0x1429e6ec0: imul r15, r9
    r15 = v19755;

    // 0x1429e6ec4: add r15, rcx
    r15 = t397;

    // 0x1429e6ec7: add rax, r15
    rax = t398;

    // 0x1429e6eca: neg r15
    r15 = t399;

    // 0x1429e6ecd: imul r15, qword ptr [rbp - 0x18]
    r15 = t400;

    // 0x1429e6ed2: add r15, rax
    r15 = t401;

    // 0x1429e6ee7: mov r9, qword ptr [rbp - 0x30]
    r9 = v18010;

    // 0x1429e6ef9: add rcx, rax
    rcx = v19824;

    // 0x1429e6f11: add rax, qword ptr [rbp - 0x80]
    rax = v18174;

    // 0x1429e6f22: mov r10, qword ptr [rbp - 0x10]
    r10 = v18081;

    // 0x1429e6f2a: add rdx, rcx
    rdx = v19858;

    // 0x1429e6f3f: imul rax, rbx
    rax = t402;

    // 0x1429e6f4d: imul rdx, rbx
    rdx = t403;

    // 0x1429e6f5b: add rcx, rdx
    rcx = t404;

    // 0x1429e6f5e: imul rcx, rdi
    rcx = v19905;

    // 0x1429e6f62: sub rdx, rcx
    rdx = t405;

    // 0x1429e6f6f: add rsi, rdx
    rsi = t406;

    // 0x1429e6f77: sub rdx, rsi
    rdx = v19917;

    // 0x1429e6f84: add rdi, rdx
    rdi = t407;

    // 0x1429e6f87: imul rdi, qword ptr [rbp - 0x20]
    rdi = t408;

    // 0x1429e6f8c: sub rdx, rdi
    rdx = t409;

    // 0x1429e6f99: add r8, rdx
    r8 = t410;

    // 0x1429e6fa0: sub rdx, r8
    rdx = v19961;

    // 0x1429e6fad: add r9, rdx
    r9 = t411;

    // 0x1429e6fb4: add rax, qword ptr [rbp - 0xe0]
    rax = t412;

    // 0x1429e6fbb: add rax, rcx
    rax = t413;

    // 0x1429e6fbe: add rax, rsi
    rax = v20013;

    // 0x1429e6fc1: add rax, rdi
    rax = t414;

    // 0x1429e6fc4: add rax, r8
    rax = v20029;

    // 0x1429e6fc7: add rax, r9
    rax = v20037;

    // 0x1429e6fd4: add rcx, rax
    rcx = t415;

    // 0x1429e6fd7: add rcx, qword ptr [rbp - 0x50]
    rcx = t416;

    // 0x1429e6fe2: pop rbp
    rbp = v14715;

    // 0x14041277d: mov rsp, r12
    rsp = v19611;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18907;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19431;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v19575;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13533;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19522;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v19562;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v19712;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19797;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041278d: ret
    rsp = 0x7fff001ff180;

    // 0x14041cd7d: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x14041cd82;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t417;
    *(uint8_t*)0x7fff001fee4e = t418;
    *(uint8_t*)0x7fff001fee4d = t419;
    *(uint8_t*)0x7fff001fee4c = t420;
    *(uint8_t*)0x7fff001fee4b = t421;
    *(uint8_t*)0x7fff001fee4a = t422;
    *(uint8_t*)0x7fff001fee49 = t423;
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
    *(uint8_t*)0x7fff001fee77 = t424;
    *(uint8_t*)0x7fff001fee76 = t425;
    *(uint8_t*)0x7fff001fee75 = t426;
    *(uint8_t*)0x7fff001fee74 = t427;
    *(uint8_t*)0x7fff001fee73 = t428;
    *(uint8_t*)0x7fff001fee72 = t429;
    *(uint8_t*)0x7fff001fee71 = t430;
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
    *(uint8_t*)0x7fff001fee97 = t431;
    *(uint8_t*)0x7fff001fee96 = t432;
    *(uint8_t*)0x7fff001fee95 = t433;
    *(uint8_t*)0x7fff001fee94 = t434;
    *(uint8_t*)0x7fff001fee93 = t435;
    *(uint8_t*)0x7fff001fee92 = t436;
    *(uint8_t*)0x7fff001fee91 = t437;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t438;
    *(uint8_t*)0x7fff001feece = t439;
    *(uint8_t*)0x7fff001feecd = t440;
    *(uint8_t*)0x7fff001feecc = t441;
    *(uint8_t*)0x7fff001feecb = t442;
    *(uint8_t*)0x7fff001feeca = t443;
    *(uint8_t*)0x7fff001feec9 = t444;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t445;
    *(uint8_t*)0x7fff001fee26 = t446;
    *(uint8_t*)0x7fff001fee25 = t447;
    *(uint8_t*)0x7fff001fee24 = t448;
    *(uint8_t*)0x7fff001fee23 = t449;
    *(uint8_t*)0x7fff001fee22 = t450;
    *(uint8_t*)0x7fff001fee21 = t451;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t452;
    *(uint8_t*)0x7fff001fef2e = t453;
    *(uint8_t*)0x7fff001fef2d = t454;
    *(uint8_t*)0x7fff001fef2c = t455;
    *(uint8_t*)0x7fff001fef2b = t456;
    *(uint8_t*)0x7fff001fef2a = t457;
    *(uint8_t*)0x7fff001fef29 = t458;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t459;
    *(uint8_t*)0x7fff001fef3e = t460;
    *(uint8_t*)0x7fff001fef3d = t461;
    *(uint8_t*)0x7fff001fef3c = t462;
    *(uint8_t*)0x7fff001fef3b = t463;
    *(uint8_t*)0x7fff001fef3a = t464;
    *(uint8_t*)0x7fff001fef39 = t465;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t466;
    *(uint8_t*)0x7fff001fef46 = t467;
    *(uint8_t*)0x7fff001fef45 = t468;
    *(uint8_t*)0x7fff001fef44 = t469;
    *(uint8_t*)0x7fff001fef43 = t470;
    *(uint8_t*)0x7fff001fef42 = t471;
    *(uint8_t*)0x7fff001fef41 = t472;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t473;
    *(uint8_t*)0x7fff001fef66 = t474;
    *(uint8_t*)0x7fff001fef65 = t475;
    *(uint8_t*)0x7fff001fef64 = t476;
    *(uint8_t*)0x7fff001fef63 = t477;
    *(uint8_t*)0x7fff001fef62 = t478;
    *(uint8_t*)0x7fff001fef61 = t479;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t480;
    *(uint8_t*)0x7fff001fef96 = t481;
    *(uint8_t*)0x7fff001fef95 = t482;
    *(uint8_t*)0x7fff001fef94 = t483;
    *(uint8_t*)0x7fff001fef93 = t484;
    *(uint8_t*)0x7fff001fef92 = t485;
    *(uint8_t*)0x7fff001fef91 = t486;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t487;
    *(uint8_t*)0x7fff001fef9e = t488;
    *(uint8_t*)0x7fff001fef9d = t489;
    *(uint8_t*)0x7fff001fef9c = t490;
    *(uint8_t*)0x7fff001fef9b = t491;
    *(uint8_t*)0x7fff001fef9a = t492;
    *(uint8_t*)0x7fff001fef99 = t493;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14041cd8c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ffc53e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ffc54f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a0c2b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t473;
    *(uint8_t*)0x7fff001fee36 = t474;
    *(uint8_t*)0x7fff001fee35 = t475;
    *(uint8_t*)0x7fff001fee34 = t476;
    *(uint8_t*)0x7fff001fee33 = t477;
    *(uint8_t*)0x7fff001fee32 = t478;
    *(uint8_t*)0x7fff001fee31 = t479;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a0c2c3: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x140a0c2f3: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x87da98602d9b504e;

    // 0x140a0c308: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xad663c0bf50c088c;

    // 0x140a0c311: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x140a0c31f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xad663c0bf50c088b;

    // 0x140a0c331: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x140a0c37b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t501;
    *(uint8_t*)0x7fff001fedee = t502;
    *(uint8_t*)0x7fff001feded = t503;
    *(uint8_t*)0x7fff001fedec = t504;
    *(uint8_t*)0x7fff001fedeb = t505;
    *(uint8_t*)0x7fff001fedea = t506;
    *(uint8_t*)0x7fff001fede9 = t507;
    *(uint64_t*)0x7fff001fede8 = v2980;

    // 0x140a0c384: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t508;
    *(uint8_t*)0x7fff001fecf6 = t509;
    *(uint8_t*)0x7fff001fecf5 = t510;
    *(uint8_t*)0x7fff001fecf4 = t511;
    *(uint8_t*)0x7fff001fecf3 = t512;
    *(uint8_t*)0x7fff001fecf2 = t513;
    *(uint8_t*)0x7fff001fecf1 = t514;
    *(uint64_t*)0x7fff001fecf0 = v2993;

    // 0x140a0c395: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t515;
    *(uint8_t*)0x7fff001fed7e = t516;
    *(uint8_t*)0x7fff001fed7d = t517;
    *(uint8_t*)0x7fff001fed7c = t518;
    *(uint8_t*)0x7fff001fed7b = t519;
    *(uint8_t*)0x7fff001fed7a = t520;
    *(uint8_t*)0x7fff001fed79 = t521;
    *(uint64_t*)0x7fff001fed78 = v3008;

    // 0x140a0c3a4: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t522;
    *(uint8_t*)0x7fff001fed8e = t523;
    *(uint8_t*)0x7fff001fed8d = t524;
    *(uint8_t*)0x7fff001fed8c = t525;
    *(uint8_t*)0x7fff001fed8b = t526;
    *(uint8_t*)0x7fff001fed8a = t527;
    *(uint8_t*)0x7fff001fed89 = t528;
    *(uint64_t*)0x7fff001fed88 = v3021;

    // 0x140a0c3b3: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3034;

    // 0x140a0c3c2: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t529;
    *(uint8_t*)0x7fff001fecd6 = t530;
    *(uint8_t*)0x7fff001fecd5 = t531;
    *(uint8_t*)0x7fff001fecd4 = t532;
    *(uint8_t*)0x7fff001fecd3 = t533;
    *(uint8_t*)0x7fff001fecd2 = t534;
    *(uint8_t*)0x7fff001fecd1 = t535;
    *(uint64_t*)0x7fff001fecd0 = v3047;

    // 0x140a0c3d1: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v3060;

    // 0x140a0c3e8: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t536;
    *(uint8_t*)0x7fff001fed76 = t537;
    *(uint8_t*)0x7fff001fed75 = t538;
    *(uint8_t*)0x7fff001fed74 = t539;
    *(uint8_t*)0x7fff001fed73 = t540;
    *(uint8_t*)0x7fff001fed72 = t541;
    *(uint8_t*)0x7fff001fed71 = t542;
    *(uint64_t*)0x7fff001fed70 = v3075;

    // 0x140a0c3f7: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t543;
    *(uint8_t*)0x7fff001fed6e = t544;
    *(uint8_t*)0x7fff001fed6d = t545;
    *(uint8_t*)0x7fff001fed6c = t546;
    *(uint8_t*)0x7fff001fed6b = t547;
    *(uint8_t*)0x7fff001fed6a = t548;
    *(uint8_t*)0x7fff001fed69 = t549;
    *(uint64_t*)0x7fff001fed68 = v3088;

    // 0x140a0c406: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t550;
    *(uint8_t*)0x7fff001fedce = t551;
    *(uint8_t*)0x7fff001fedcd = t552;
    *(uint8_t*)0x7fff001fedcc = t553;
    *(uint8_t*)0x7fff001fedcb = t554;
    *(uint8_t*)0x7fff001fedca = t555;
    *(uint8_t*)0x7fff001fedc9 = t556;
    *(uint64_t*)0x7fff001fedc8 = v3101;

    // 0x140a0c412: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t557;
    *(uint8_t*)0x7fff001fecb6 = t558;
    *(uint8_t*)0x7fff001fecb5 = t559;
    *(uint8_t*)0x7fff001fecb4 = t560;
    *(uint8_t*)0x7fff001fecb3 = t561;
    *(uint8_t*)0x7fff001fecb2 = t562;
    *(uint8_t*)0x7fff001fecb1 = t563;
    *(uint64_t*)0x7fff001fecb0 = v3114;

    // 0x140a0c423: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fedc0 = v2972;

    // 0x140a0c45f: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v3191;

    // 0x140a0c49e: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v3255;

    // 0x140a0c4dd: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v3319;

    // 0x140a0c51c: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v3383;

    // 0x140a0c580: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdef0a981c544fe0b;

    // 0x140a0c586: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3509;

    // 0x140a0c596: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xdef0a981c544fe0c;

    // 0x140a0c59f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3539;

    // 0x140a0c5b8: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3006;

    // 0x140a0c5ca: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v3575;

    // 0x140a0c5f1: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t564;
    *(uint8_t*)0x7fff001fece6 = t565;
    *(uint8_t*)0x7fff001fece5 = t566;
    *(uint8_t*)0x7fff001fece4 = t567;
    *(uint8_t*)0x7fff001fece3 = t568;
    *(uint8_t*)0x7fff001fece2 = t569;
    *(uint8_t*)0x7fff001fece1 = t570;
    *(uint64_t*)0x7fff001fece0 = v3604;

    // 0x140a0c5fb: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x140a0c66a: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3750;

    // 0x140a0c67e: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t571;
    *(uint8_t*)0x7fff001fed86 = t572;
    *(uint8_t*)0x7fff001fed85 = t573;
    *(uint8_t*)0x7fff001fed84 = t574;
    *(uint8_t*)0x7fff001fed83 = t575;
    *(uint8_t*)0x7fff001fed82 = t576;
    *(uint8_t*)0x7fff001fed81 = t577;
    *(uint64_t*)0x7fff001fed80 = v3073;

    // 0x140a0c69a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t578;

    // 0x140a0c69d: adc ebx, edi
    *(bytes<0>*)<sym> = t579;

    // 0x140a0c6b0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3843;

    // 0x140a0c6c1: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3650;

    // 0x140a0c6d5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3892;

    // 0x140a0c705: mov qword ptr [rbp - 0x158], r12
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x140a0c74c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3911;

    // 0x140a0c77f: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4011;

    // 0x140a0c801: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x54ae371678bb8c0a;

    // 0x140a0c81a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4275;

    // 0x140a0c8d3: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4501;

    // 0x140a0c95f: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4642;

    // 0x140a0ca2c: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v4880;

    // 0x140a0ca77: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8fc47693b0f98f36;

    // 0x140a0cb32: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5193;

    // 0x140a0cb78: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5273;

    // 0x140a0cb8d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5307;

    // 0x140a0cb98: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5329;

    // 0x140a0cc45: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5526;

    // 0x140a0cc8e: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5608;

    // 0x140a0cc95: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v5037;

    // 0x140a0cca2: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5641;

    // 0x140a0ccc7: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5692;

    // 0x140a0ccd8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5713;

    // 0x140a0cd09: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5550;

    // 0x140a0cd41: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v5851;

    // 0x140a0cd7a: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5915;

    // 0x140a0cd88: mov qword ptr [rbp - 0x120], rbx
    *(uint64_t*)0x7fff001fed10 = v5944;

    // 0x140a0cdab: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5986;

    // 0x140a0ce75: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6215;

    // 0x140a0cebd: mov qword ptr [rdi + rcx], rdx
    *(uint64_t*)0x7fff001fedc0 = v6283;

    // 0x140a0ced7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x75ffa6012628a336;

    // 0x140a0cf23: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v6406;

    // 0x140a0cf47: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v6463;

    // 0x140a0cf72: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v6536;

    // 0x140a0cfa8: and esi, eax
    *(bytes<0>*)<sym> = t580;

    // 0x140a0cfe5: cmp rdx, r8
    *(bytes<0>*)<sym> = t581;

    // 0x140a0cfe8: adc eax, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x140a0cfee: cmp rdx, rcx
    *(bytes<0>*)<sym> = t583;

    // 0x140a0cff1: sbb eax, esi
    *(bytes<0>*)<sym> = t584;

    // 0x140a0d031: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6794;

    // 0x140a0d042: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v6339;

    // 0x140a0d04d: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6847;

    // 0x140a0d058: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t585;
    *(uint8_t*)0x7fff001fedb6 = t586;
    *(uint8_t*)0x7fff001fedb5 = t587;
    *(uint8_t*)0x7fff001fedb4 = t588;
    *(uint8_t*)0x7fff001fedb3 = t589;
    *(uint8_t*)0x7fff001fedb2 = t590;
    *(uint8_t*)0x7fff001fedb1 = t591;
    *(uint64_t*)0x7fff001fedb0 = v6869;

    // 0x140a0d07a: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v6900;

    // 0x140a0d136: cmp qword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = v5273;

    // 0x140a0d19c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7233;

    // 0x140a0d1f6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t592;
    *(uint8_t*)0x7fff001fedde = t593;
    *(uint8_t*)0x7fff001feddd = t594;
    *(uint8_t*)0x7fff001feddc = t595;
    *(uint8_t*)0x7fff001feddb = t596;
    *(uint8_t*)0x7fff001fedda = t597;
    *(uint8_t*)0x7fff001fedd9 = t598;
    *(uint64_t*)0x7fff001fedd8 = v7334;

    // 0x140a0d204: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t599;
    *(uint8_t*)0x7fff001fed7e = t600;
    *(uint8_t*)0x7fff001fed7d = t601;
    *(uint8_t*)0x7fff001fed7c = t602;
    *(uint8_t*)0x7fff001fed7b = t603;
    *(uint8_t*)0x7fff001fed7a = t604;
    *(uint8_t*)0x7fff001fed79 = t605;
    *(uint64_t*)0x7fff001fed78 = v7359;

    // 0x140a0d2ca: mov esi, r15d
    *(bytes<0>*)<sym> = t606;

    // 0x140a0d34b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t607;
    *(uint8_t*)0x7fff001fed86 = t608;
    *(uint8_t*)0x7fff001fed85 = t609;
    *(uint8_t*)0x7fff001fed84 = t610;
    *(uint8_t*)0x7fff001fed83 = t611;
    *(uint8_t*)0x7fff001fed82 = t612;
    *(uint8_t*)0x7fff001fed81 = t613;
    *(uint64_t*)0x7fff001fed80 = v7715;

    // 0x140a0d36a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t614;
    *(uint8_t*)0x7fff001fed76 = t615;
    *(uint8_t*)0x7fff001fed75 = t616;
    *(uint8_t*)0x7fff001fed74 = t617;
    *(uint8_t*)0x7fff001fed73 = t618;
    *(uint8_t*)0x7fff001fed72 = t619;
    *(uint8_t*)0x7fff001fed71 = t620;
    *(uint64_t*)0x7fff001fed70 = v7750;

    // 0x140a0d389: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t621;
    *(uint8_t*)0x7fff001fed6e = t622;
    *(uint8_t*)0x7fff001fed6d = t623;
    *(uint8_t*)0x7fff001fed6c = t624;
    *(uint8_t*)0x7fff001fed6b = t625;
    *(uint8_t*)0x7fff001fed6a = t626;
    *(uint8_t*)0x7fff001fed69 = t627;
    *(uint64_t*)0x7fff001fed68 = v7785;

    // 0x140a0d3a4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t628;
    *(uint8_t*)0x7fff001fedce = t629;
    *(uint8_t*)0x7fff001fedcd = t630;
    *(uint8_t*)0x7fff001fedcc = t631;
    *(uint8_t*)0x7fff001fedcb = t632;
    *(uint8_t*)0x7fff001fedca = t633;
    *(uint8_t*)0x7fff001fedc9 = t634;
    *(uint64_t*)0x7fff001fedc8 = v7820;

    // 0x140a0d459: and ecx, 0x3d474a3a
    *(bytes<0>*)<sym> = t635;

    // 0x140a0d464: cmp r13, rdx
    *(bytes<0>*)<sym> = t636;

    // 0x140a0d46a: or ecx, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x140a0d46c: cmp rdx, r9
    *(bytes<0>*)<sym> = t638;

    // 0x140a0d47d: mov qword ptr [rdx], rbx
    *(uint64_t*)0x7fff001fee40 = v8040;

    // 0x140a0d484: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t639;
    *(uint8_t*)0x7fff001fee4e = t640;
    *(uint8_t*)0x7fff001fee4d = t641;
    *(uint8_t*)0x7fff001fee4c = t642;
    *(uint8_t*)0x7fff001fee4b = t643;
    *(uint8_t*)0x7fff001fee4a = t644;
    *(uint8_t*)0x7fff001fee49 = t645;
    *(uint64_t*)0x7fff001fee48 = v8053;

    // 0x140a0d488: mov qword ptr [rdx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t646;
    *(uint8_t*)0x7fff001fee76 = t647;
    *(uint8_t*)0x7fff001fee75 = t648;
    *(uint8_t*)0x7fff001fee74 = t649;
    *(uint8_t*)0x7fff001fee73 = t650;
    *(uint8_t*)0x7fff001fee72 = t651;
    *(uint8_t*)0x7fff001fee71 = t652;
    *(uint64_t*)0x7fff001fee70 = v7097;

    // 0x140a0d490: mov qword ptr [rdx + 0x48], r9
    *(uint64_t*)0x7fff001fee88 = v8077;

    // 0x140a0d49b: mov qword ptr [rdx + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t653;
    *(uint8_t*)0x7fff001fee96 = t654;
    *(uint8_t*)0x7fff001fee95 = t655;
    *(uint8_t*)0x7fff001fee94 = t656;
    *(uint8_t*)0x7fff001fee93 = t657;
    *(uint8_t*)0x7fff001fee92 = t658;
    *(uint8_t*)0x7fff001fee91 = t659;
    *(uint64_t*)0x7fff001fee90 = v8090;

    // 0x140a0d4a3: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t660;
    *(uint8_t*)0x7fff001feece = t661;
    *(uint8_t*)0x7fff001feecd = t662;
    *(uint8_t*)0x7fff001feecc = t663;
    *(uint8_t*)0x7fff001feecb = t664;
    *(uint8_t*)0x7fff001feeca = t665;
    *(uint8_t*)0x7fff001feec9 = t666;
    *(uint64_t*)0x7fff001feec8 = v8103;

    // 0x140a0d4aa: mov qword ptr [rdx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t667;
    *(uint8_t*)0x7fff001fef2e = t668;
    *(uint8_t*)0x7fff001fef2d = t669;
    *(uint8_t*)0x7fff001fef2c = t670;
    *(uint8_t*)0x7fff001fef2b = t671;
    *(uint8_t*)0x7fff001fef2a = t672;
    *(uint8_t*)0x7fff001fef29 = t673;
    *(uint64_t*)0x7fff001fef28 = v7558;

    // 0x140a0d4b1: mov qword ptr [rdx + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v7623;

    // 0x140a0d4bf: mov qword ptr [rdx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t674;
    *(uint8_t*)0x7fff001fef3e = t675;
    *(uint8_t*)0x7fff001fef3d = t676;
    *(uint8_t*)0x7fff001fef3c = t677;
    *(uint8_t*)0x7fff001fef3b = t678;
    *(uint8_t*)0x7fff001fef3a = t679;
    *(uint8_t*)0x7fff001fef39 = t680;
    *(uint64_t*)0x7fff001fef38 = v8138;

    // 0x140a0d4cd: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t681;
    *(uint8_t*)0x7fff001fef66 = t682;
    *(uint8_t*)0x7fff001fef65 = t683;
    *(uint8_t*)0x7fff001fef64 = t684;
    *(uint8_t*)0x7fff001fef63 = t685;
    *(uint8_t*)0x7fff001fef62 = t686;
    *(uint8_t*)0x7fff001fef61 = t687;
    *(uint64_t*)0x7fff001fef60 = v8151;

    // 0x140a0d4db: mov qword ptr [rdx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t688;
    *(uint8_t*)0x7fff001fef96 = t689;
    *(uint8_t*)0x7fff001fef95 = t690;
    *(uint8_t*)0x7fff001fef94 = t691;
    *(uint8_t*)0x7fff001fef93 = t692;
    *(uint8_t*)0x7fff001fef92 = t693;
    *(uint8_t*)0x7fff001fef91 = t694;
    *(uint64_t*)0x7fff001fef90 = v8164;

    // 0x140a0d4e6: mov qword ptr [rdx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t695;
    *(uint8_t*)0x7fff001fef9e = t696;
    *(uint8_t*)0x7fff001fef9d = t697;
    *(uint8_t*)0x7fff001fef9c = t698;
    *(uint8_t*)0x7fff001fef9b = t699;
    *(uint8_t*)0x7fff001fef9a = t700;
    *(uint8_t*)0x7fff001fef99 = t701;
    *(uint64_t*)0x7fff001fef98 = v8177;

    // 0x140a0d4f0: adc eax, 0
    *(bytes<0>*)<sym> = t702;

    // 0x140a0d4f3: sub eax, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x140a0d4f5: add eax, 0x1ea3a51d
    *(bytes<0>*)<sym> = t704;

    // 0x140a0d544: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v8333;

    // 0x140a0d5cd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8472;

    // 0x140a0d5f0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8502;

    // 0x140a0d634: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8567;

    // 0x140a0c2b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t712;
    *(uint8_t*)0x7fff001fee36 = t713;
    *(uint8_t*)0x7fff001fee35 = t714;
    *(uint8_t*)0x7fff001fee34 = t715;
    *(uint8_t*)0x7fff001fee33 = t716;
    *(uint8_t*)0x7fff001fee32 = t717;
    *(uint8_t*)0x7fff001fee31 = t718;
    *(uint64_t*)0x7fff001fee30 = v8740;

    // 0x140a0c2c3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xe5;
    *(uint8_t*)0x7fff001fed4e = 0x87;
    *(uint8_t*)0x7fff001fed4d = 0x9f;
    *(uint8_t*)0x7fff001fed4c = 0xfe;
    *(uint8_t*)0x7fff001fed4b = 0x95;
    *(uint8_t*)0x7fff001fed4a = 0xb3;
    *(uint8_t*)0x7fff001fed49 = 0xc1;
    *(uint64_t*)0x7fff001fed48 = v8767;

    // 0x140a0c2f3: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xffed7e34dd101b46;

    // 0x140a0c308: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x257921e0a480d384;

    // 0x140a0c311: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8831;

    // 0x140a0c31f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x257921e0a480d383;

    // 0x140a0c328: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140a0c331: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8812;

    // 0x140a0c37b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t719;
    *(uint8_t*)0x7fff001fedee = t720;
    *(uint8_t*)0x7fff001feded = t721;
    *(uint8_t*)0x7fff001fedec = t722;
    *(uint8_t*)0x7fff001fedeb = t723;
    *(uint8_t*)0x7fff001fedea = t724;
    *(uint8_t*)0x7fff001fede9 = t725;
    *(uint64_t*)0x7fff001fede8 = v8955;

    // 0x140a0c384: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t726;
    *(uint8_t*)0x7fff001fecf6 = t727;
    *(uint8_t*)0x7fff001fecf5 = t728;
    *(uint8_t*)0x7fff001fecf4 = t729;
    *(uint8_t*)0x7fff001fecf3 = t730;
    *(uint8_t*)0x7fff001fecf2 = t731;
    *(uint8_t*)0x7fff001fecf1 = t732;
    *(uint64_t*)0x7fff001fecf0 = v8968;

    // 0x140a0c395: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t733;
    *(uint8_t*)0x7fff001fed7e = t734;
    *(uint8_t*)0x7fff001fed7d = t735;
    *(uint8_t*)0x7fff001fed7c = t736;
    *(uint8_t*)0x7fff001fed7b = t737;
    *(uint8_t*)0x7fff001fed7a = t738;
    *(uint8_t*)0x7fff001fed79 = t739;
    *(uint64_t*)0x7fff001fed78 = v8983;

    // 0x140a0c3a4: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t740;
    *(uint8_t*)0x7fff001fed8e = t741;
    *(uint8_t*)0x7fff001fed8d = t742;
    *(uint8_t*)0x7fff001fed8c = t743;
    *(uint8_t*)0x7fff001fed8b = t744;
    *(uint8_t*)0x7fff001fed8a = t745;
    *(uint8_t*)0x7fff001fed89 = t746;
    *(uint64_t*)0x7fff001fed88 = v8996;

    // 0x140a0c3b3: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v9009;

    // 0x140a0c3c2: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t747;
    *(uint8_t*)0x7fff001fecd6 = t748;
    *(uint8_t*)0x7fff001fecd5 = t749;
    *(uint8_t*)0x7fff001fecd4 = t750;
    *(uint8_t*)0x7fff001fecd3 = t751;
    *(uint8_t*)0x7fff001fecd2 = t752;
    *(uint8_t*)0x7fff001fecd1 = t753;
    *(uint64_t*)0x7fff001fecd0 = v9022;

    // 0x140a0c3d1: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9035;

    // 0x140a0c3e8: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t754;
    *(uint8_t*)0x7fff001fed76 = t755;
    *(uint8_t*)0x7fff001fed75 = t756;
    *(uint8_t*)0x7fff001fed74 = t757;
    *(uint8_t*)0x7fff001fed73 = t758;
    *(uint8_t*)0x7fff001fed72 = t759;
    *(uint8_t*)0x7fff001fed71 = t760;
    *(uint64_t*)0x7fff001fed70 = v9050;

    // 0x140a0c3f7: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t761;
    *(uint8_t*)0x7fff001fed6e = t762;
    *(uint8_t*)0x7fff001fed6d = t763;
    *(uint8_t*)0x7fff001fed6c = t764;
    *(uint8_t*)0x7fff001fed6b = t765;
    *(uint8_t*)0x7fff001fed6a = t766;
    *(uint8_t*)0x7fff001fed69 = t767;
    *(uint64_t*)0x7fff001fed68 = v9063;

    // 0x140a0c406: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t768;
    *(uint8_t*)0x7fff001fedce = t769;
    *(uint8_t*)0x7fff001fedcd = t770;
    *(uint8_t*)0x7fff001fedcc = t771;
    *(uint8_t*)0x7fff001fedcb = t772;
    *(uint8_t*)0x7fff001fedca = t773;
    *(uint8_t*)0x7fff001fedc9 = t774;
    *(uint64_t*)0x7fff001fedc8 = v9076;

    // 0x140a0c412: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t775;
    *(uint8_t*)0x7fff001fecb6 = t776;
    *(uint8_t*)0x7fff001fecb5 = t777;
    *(uint8_t*)0x7fff001fecb4 = t778;
    *(uint8_t*)0x7fff001fecb3 = t779;
    *(uint8_t*)0x7fff001fecb2 = t780;
    *(uint8_t*)0x7fff001fecb1 = t781;
    *(uint64_t*)0x7fff001fecb0 = v9089;

    // 0x140a0c423: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001ff130 = v8947;

    // 0x140a0c45f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9166;

    // 0x140a0c49e: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9230;

    // 0x140a0c4dd: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9294;

    // 0x140a0c51c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9358;

    // 0x140a0c580: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x57038f5674b9c903;

    // 0x140a0c586: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9484;

    // 0x140a0c596: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x57038f5674b9c904;

    // 0x140a0c59f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9514;

    // 0x140a0c5b8: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v8981;

    // 0x140a0c5ca: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x56;
    *(uint8_t*)0x7fff001fecfe = 0x83;
    *(uint8_t*)0x7fff001fecfd = 0xa8;
    *(uint8_t*)0x7fff001fecfc = 0x30;
    *(uint8_t*)0x7fff001fecfb = 0xc9;
    *(uint8_t*)0x7fff001fecfa = 0x40;
    *(uint8_t*)0x7fff001fecf9 = 0xe4;
    *(uint64_t*)0x7fff001fecf8 = v9550;

    // 0x140a0c5f1: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t782;
    *(uint8_t*)0x7fff001fece6 = t783;
    *(uint8_t*)0x7fff001fece5 = t784;
    *(uint8_t*)0x7fff001fece4 = t785;
    *(uint8_t*)0x7fff001fece3 = t786;
    *(uint8_t*)0x7fff001fece2 = t787;
    *(uint8_t*)0x7fff001fece1 = t788;
    *(uint64_t*)0x7fff001fece0 = v9579;

    // 0x140a0c5fb: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v8780;

    // 0x140a0c66a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9725;

    // 0x140a0c67e: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t789;
    *(uint8_t*)0x7fff001fed86 = t790;
    *(uint8_t*)0x7fff001fed85 = t791;
    *(uint8_t*)0x7fff001fed84 = t792;
    *(uint8_t*)0x7fff001fed83 = t793;
    *(uint8_t*)0x7fff001fed82 = t794;
    *(uint8_t*)0x7fff001fed81 = t795;
    *(uint64_t*)0x7fff001fed80 = v9048;

    // 0x140a0c69a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a0c69d: adc ebx, edi
    *(bytes<0>*)<sym> = t796;

    // 0x140a0c6b0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9818;

    // 0x140a0c6c1: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x94;
    *(uint8_t*)0x7fff001fedfe = 0x73;
    *(uint8_t*)0x7fff001fedfd = 0xa7;
    *(uint8_t*)0x7fff001fedfc = 0x90;
    *(uint8_t*)0x7fff001fedfb = 0x37;
    *(uint8_t*)0x7fff001fedfa = 0xcc;
    *(uint8_t*)0x7fff001fedf9 = 0xe8;
    *(uint64_t*)0x7fff001fedf8 = v9625;

    // 0x140a0c6d5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9867;

    // 0x140a0c705: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v8190;

    // 0x140a0c74c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v9886;

    // 0x140a0c77f: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v9986;

    // 0x140a0c801: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x54ae371678bb8c0a;

    // 0x140a0c81a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10250;

    // 0x140a0c8d3: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v10476;

    // 0x140a0c95f: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v10617;

    // 0x140a0ca2c: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v10855;

    // 0x140a0ca77: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8fc47693b0f98f36;

    // 0x140a0cb32: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11168;

    // 0x140a0cb78: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xf7;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xbd;
    *(uint8_t*)0x7fff001fed24 = 0xda;
    *(uint8_t*)0x7fff001fed23 = 0xb7;
    *(uint8_t*)0x7fff001fed22 = 0x5e;
    *(uint8_t*)0x7fff001fed21 = 0x9b;
    *(uint64_t*)0x7fff001fed20 = v11248;

    // 0x140a0cb8d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11282;

    // 0x140a0cb98: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11304;

    // 0x140a0cc45: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xca;
    *(uint8_t*)0x7fff001fed36 = 0x20;
    *(uint8_t*)0x7fff001fed35 = 0x91;
    *(uint8_t*)0x7fff001fed34 = 0x22;
    *(uint8_t*)0x7fff001fed33 = 0xd;
    *(uint8_t*)0x7fff001fed32 = 0x5a;
    *(uint8_t*)0x7fff001fed31 = 0xbf;
    *(uint64_t*)0x7fff001fed30 = v11501;

    // 0x140a0cc8e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x55;
    *(uint8_t*)0x7fff001fed2e = 0x7c;
    *(uint8_t*)0x7fff001fed2d = 0x32;
    *(uint8_t*)0x7fff001fed2c = 0x7d;
    *(uint8_t*)0x7fff001fed2b = 0xf2;
    *(uint8_t*)0x7fff001fed2a = 0x60;
    *(uint8_t*)0x7fff001fed29 = 0x20;
    *(uint64_t*)0x7fff001fed28 = v11583;

    // 0x140a0cc95: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11012;

    // 0x140a0cca2: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11616;

    // 0x140a0ccc7: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v11667;

    // 0x140a0ccd8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11688;

    // 0x140a0cd09: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11525;

    // 0x140a0cd41: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x8c;
    *(uint8_t*)0x7fff001fed3e = 0x30;
    *(uint8_t*)0x7fff001fed3d = 0x66;
    *(uint8_t*)0x7fff001fed3c = 0x36;
    *(uint8_t*)0x7fff001fed3b = 0x8e;
    *(uint8_t*)0x7fff001fed3a = 0x43;
    *(uint8_t*)0x7fff001fed39 = 0xf5;
    *(uint64_t*)0x7fff001fed38 = v11826;

    // 0x140a0cd7a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11890;

    // 0x140a0cd88: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0xf6;
    *(uint8_t*)0x7fff001fed16 = 0x23;
    *(uint8_t*)0x7fff001fed15 = 0x65;
    *(uint8_t*)0x7fff001fed14 = 0xc;
    *(uint8_t*)0x7fff001fed13 = 0x3;
    *(uint8_t*)0x7fff001fed12 = 0xaa;
    *(uint8_t*)0x7fff001fed11 = 0x50;
    *(uint64_t*)0x7fff001fed10 = v11919;

    // 0x140a0cdab: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v11961;

    // 0x140a0ce75: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12190;

    // 0x140a0cebd: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xb8;
    *(uint8_t*)0x7fff001fedc6 = 0x7b;
    *(uint8_t*)0x7fff001fedc5 = 0xd1;
    *(uint8_t*)0x7fff001fedc4 = 0x9c;
    *(uint8_t*)0x7fff001fedc3 = 0x35;
    *(uint8_t*)0x7fff001fedc2 = 0x73;
    *(uint8_t*)0x7fff001fedc1 = 0xcf;
    *(uint64_t*)0x7fff001fedc0 = v12258;

    // 0x140a0ced7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x75ffa6012628a336;

    // 0x140a0cf23: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0xcc;
    *(uint8_t*)0x7fff001fed9e = 0x38;
    *(uint8_t*)0x7fff001fed9d = 0x1e;
    *(uint8_t*)0x7fff001fed9c = 0xf4;
    *(uint8_t*)0x7fff001fed9b = 0x16;
    *(uint8_t*)0x7fff001fed9a = 0x8e;
    *(uint8_t*)0x7fff001fed99 = 0x85;
    *(uint64_t*)0x7fff001fed98 = v12381;

    // 0x140a0cf47: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xe5;
    *(uint8_t*)0x7fff001feda6 = 0x87;
    *(uint8_t*)0x7fff001feda5 = 0x9f;
    *(uint8_t*)0x7fff001feda4 = 0xfe;
    *(uint8_t*)0x7fff001feda3 = 0x95;
    *(uint8_t*)0x7fff001feda2 = 0xb3;
    *(uint8_t*)0x7fff001feda1 = 0xc1;
    *(uint64_t*)0x7fff001feda0 = v12438;

    // 0x140a0cf72: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x8b;
    *(uint8_t*)0x7fff001fedae = 0x72;
    *(uint8_t*)0x7fff001fedad = 0xea;
    *(uint8_t*)0x7fff001fedac = 0x22;
    *(uint8_t*)0x7fff001fedab = 0xef;
    *(uint8_t*)0x7fff001fedaa = 0x46;
    *(uint8_t*)0x7fff001feda9 = 0x59;
    *(uint64_t*)0x7fff001feda8 = v12511;

    // 0x140a0cfa8: and esi, eax
    *(bytes<0>*)<sym> = t797;

    // 0x140a0cfe5: cmp rdx, r8
    *(bytes<0>*)<sym> = t798;

    // 0x140a0cfe8: adc eax, r9d
    *(bytes<0>*)<sym> = t799;

    // 0x140a0cfee: cmp rdx, rcx
    *(bytes<0>*)<sym> = t800;

    // 0x140a0cff1: sbb eax, esi
    *(bytes<0>*)<sym> = t801;

    // 0x140a0d031: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12769;

    // 0x140a0d042: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12314;

    // 0x140a0d04d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12822;

    // 0x140a0d058: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t802;
    *(uint8_t*)0x7fff001fedb6 = t803;
    *(uint8_t*)0x7fff001fedb5 = t804;
    *(uint8_t*)0x7fff001fedb4 = t805;
    *(uint8_t*)0x7fff001fedb3 = t806;
    *(uint8_t*)0x7fff001fedb2 = t807;
    *(uint8_t*)0x7fff001fedb1 = t808;
    *(uint64_t*)0x7fff001fedb0 = v12844;

    // 0x140a0d07a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12875;

    // 0x140a0d136: cmp qword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = v11248;

    // 0x140a0d19c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13208;

    // 0x140a0d1f6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13309;

    // 0x140a0d204: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13334;

    // 0x140a0d2ca: mov esi, r15d
    *(bytes<0>*)<sym> = t809;

    // 0x140a0d34b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t810;
    *(uint8_t*)0x7fff001fed86 = t811;
    *(uint8_t*)0x7fff001fed85 = t812;
    *(uint8_t*)0x7fff001fed84 = t813;
    *(uint8_t*)0x7fff001fed83 = t814;
    *(uint8_t*)0x7fff001fed82 = t815;
    *(uint8_t*)0x7fff001fed81 = t816;
    *(uint64_t*)0x7fff001fed80 = v13690;

    // 0x140a0d36a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13725;

    // 0x140a0d389: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13760;

    // 0x140a0d3a4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13795;

    // 0x140a0d459: and ecx, 0x3d474a3a
    *(bytes<0>*)<sym> = t817;

    // 0x140a0d464: cmp r13, rdx
    *(bytes<0>*)<sym> = t818;

    // 0x140a0d46a: or ecx, ebx
    *(bytes<0>*)<sym> = t819;

    // 0x140a0d46c: cmp rdx, r9
    *(bytes<0>*)<sym> = t820;

    // 0x140a0d47d: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = 0x8b;
    *(uint8_t*)0x7fff001fee46 = 0x72;
    *(uint8_t*)0x7fff001fee45 = 0xea;
    *(uint8_t*)0x7fff001fee44 = 0x22;
    *(uint8_t*)0x7fff001fee43 = 0xef;
    *(uint8_t*)0x7fff001fee42 = 0x46;
    *(uint8_t*)0x7fff001fee41 = 0x59;
    *(uint64_t*)0x7fff001fee40 = v14015;

    // 0x140a0d484: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t821;
    *(uint8_t*)0x7fff001fee4e = t822;
    *(uint8_t*)0x7fff001fee4d = t823;
    *(uint8_t*)0x7fff001fee4c = t824;
    *(uint8_t*)0x7fff001fee4b = t825;
    *(uint8_t*)0x7fff001fee4a = t826;
    *(uint8_t*)0x7fff001fee49 = t827;
    *(uint64_t*)0x7fff001fee48 = v14028;

    // 0x140a0d488: mov qword ptr [rdx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t828;
    *(uint8_t*)0x7fff001fee76 = t829;
    *(uint8_t*)0x7fff001fee75 = t830;
    *(uint8_t*)0x7fff001fee74 = t831;
    *(uint8_t*)0x7fff001fee73 = t832;
    *(uint8_t*)0x7fff001fee72 = t833;
    *(uint8_t*)0x7fff001fee71 = t834;
    *(uint64_t*)0x7fff001fee70 = v13072;

    // 0x140a0d490: mov qword ptr [rdx + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v14052;

    // 0x140a0d49b: mov qword ptr [rdx + 0x50], r9
    *(uint64_t*)0x7fff001fee90 = v14065;

    // 0x140a0d4a3: mov qword ptr [rdx + 0x88], r9
    *(uint64_t*)0x7fff001feec8 = v14078;

    // 0x140a0d4aa: mov qword ptr [rdx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t835;
    *(uint8_t*)0x7fff001fef2e = t836;
    *(uint8_t*)0x7fff001fef2d = t837;
    *(uint8_t*)0x7fff001fef2c = t838;
    *(uint8_t*)0x7fff001fef2b = t839;
    *(uint8_t*)0x7fff001fef2a = t840;
    *(uint8_t*)0x7fff001fef29 = t841;
    *(uint64_t*)0x7fff001fef28 = v13533;

    // 0x140a0d4b1: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t842;
    *(uint8_t*)0x7fff001fef36 = t843;
    *(uint8_t*)0x7fff001fef35 = t844;
    *(uint8_t*)0x7fff001fef34 = t845;
    *(uint8_t*)0x7fff001fef33 = t846;
    *(uint8_t*)0x7fff001fef32 = t847;
    *(uint8_t*)0x7fff001fef31 = t848;
    *(uint64_t*)0x7fff001fef30 = v13598;

    // 0x140a0d4bf: mov qword ptr [rdx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t849;
    *(uint8_t*)0x7fff001fef3e = t850;
    *(uint8_t*)0x7fff001fef3d = t851;
    *(uint8_t*)0x7fff001fef3c = t852;
    *(uint8_t*)0x7fff001fef3b = t853;
    *(uint8_t*)0x7fff001fef3a = t854;
    *(uint8_t*)0x7fff001fef39 = t855;
    *(uint64_t*)0x7fff001fef38 = v14113;

    // 0x140a0d4cd: mov qword ptr [rdx + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v14126;

    // 0x140a0d4db: mov qword ptr [rdx + 0x150], rsi
    *(uint64_t*)0x7fff001fef90 = v14139;

    // 0x140a0d4e6: mov qword ptr [rdx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v14152;

    // 0x140a0d4f0: adc eax, 0
    *(bytes<0>*)<sym> = t856;

    // 0x140a0d4f3: sub eax, ecx
    *(bytes<0>*)<sym> = t857;

    // 0x140a0d4f5: add eax, 0x1ea3a51d
    *(bytes<0>*)<sym> = t858;

    // 0x140a0d544: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t859;
    *(uint8_t*)0x7fff001fefb6 = t860;
    *(uint8_t*)0x7fff001fefb5 = t861;
    *(uint8_t*)0x7fff001fefb4 = t862;
    *(uint8_t*)0x7fff001fefb3 = t863;
    *(uint8_t*)0x7fff001fefb2 = t864;
    *(uint8_t*)0x7fff001fefb1 = t865;
    *(uint64_t*)0x7fff001fefb0 = v14308;

    // 0x140a0d5cd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14447;

    // 0x140a0d5f0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14477;

    // 0x140a0d634: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14542;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v14719;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t866;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff137 = v2644;
    *(uint8_t*)0x7fff001ff136 = v2645;
    *(uint8_t*)0x7fff001ff135 = v2646;
    *(uint8_t*)0x7fff001ff134 = v2647;
    *(uint8_t*)0x7fff001ff133 = v2648;
    *(uint8_t*)0x7fff001ff132 = v2649;
    *(uint8_t*)0x7fff001ff131 = v2650;
    *(uint8_t*)0x7fff001ff12f = v14317;
    *(uint8_t*)0x7fff001ff12e = v14318;
    *(uint8_t*)0x7fff001ff12d = v14319;
    *(uint8_t*)0x7fff001ff12c = v14320;
    *(uint8_t*)0x7fff001ff12b = v14321;
    *(uint8_t*)0x7fff001ff12a = v14322;
    *(uint8_t*)0x7fff001ff129 = v14323;
    *(uint128_t*)0x7fff001ff128 = v14805;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t867;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0c7 = v2494;
    *(uint8_t*)0x7fff001ff0c6 = v2495;
    *(uint8_t*)0x7fff001ff0c5 = v2496;
    *(uint8_t*)0x7fff001ff0c4 = v2497;
    *(uint8_t*)0x7fff001ff0c3 = v2498;
    *(uint8_t*)0x7fff001ff0c2 = v2499;
    *(uint8_t*)0x7fff001ff0c1 = v2500;
    *(uint8_t*)0x7fff001ff0c0 = v2501;
    *(uint8_t*)0x7fff001ff0bf = v2483;
    *(uint8_t*)0x7fff001ff0be = v2484;
    *(uint8_t*)0x7fff001ff0bd = v2485;
    *(uint8_t*)0x7fff001ff0bc = v2486;
    *(uint8_t*)0x7fff001ff0bb = v2487;
    *(uint8_t*)0x7fff001ff0ba = v2488;
    *(uint8_t*)0x7fff001ff0b9 = v2489;
    *(uint128_t*)0x7fff001ff0b8 = v15016;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t868;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v14116;
    *(uint8_t*)0x7fff001ff0b6 = v14117;
    *(uint8_t*)0x7fff001ff0b5 = v14118;
    *(uint8_t*)0x7fff001ff0b4 = v14119;
    *(uint8_t*)0x7fff001ff0b3 = v14120;
    *(uint8_t*)0x7fff001ff0b2 = v14121;
    *(uint8_t*)0x7fff001ff0b1 = v14122;
    *(uint8_t*)0x7fff001ff0af = v14103;
    *(uint8_t*)0x7fff001ff0ae = v14104;
    *(uint8_t*)0x7fff001ff0ad = v14105;
    *(uint8_t*)0x7fff001ff0ac = v14106;
    *(uint8_t*)0x7fff001ff0ab = v14107;
    *(uint8_t*)0x7fff001ff0aa = v14108;
    *(uint8_t*)0x7fff001ff0a9 = v14109;
    *(uint128_t*)0x7fff001ff0a8 = v15047;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t869;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v14092;
    *(uint8_t*)0x7fff001ff0a6 = v14093;
    *(uint8_t*)0x7fff001ff0a5 = v14094;
    *(uint8_t*)0x7fff001ff0a4 = v14095;
    *(uint8_t*)0x7fff001ff0a3 = v14096;
    *(uint8_t*)0x7fff001ff0a2 = v14097;
    *(uint8_t*)0x7fff001ff0a1 = v14098;
    *(uint8_t*)0x7fff001ff0a0 = v14099;
    *(uint8_t*)0x7fff001ff09f = v2431;
    *(uint8_t*)0x7fff001ff09e = v2432;
    *(uint8_t*)0x7fff001ff09d = v2433;
    *(uint8_t*)0x7fff001ff09c = v2434;
    *(uint8_t*)0x7fff001ff09b = v2435;
    *(uint8_t*)0x7fff001ff09a = v2436;
    *(uint8_t*)0x7fff001ff099 = v2437;
    *(uint128_t*)0x7fff001ff098 = v15078;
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
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x1;
    *(uint8_t*)0x7fff001ff07b = 0x40;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x3d;
    *(uint128_t*)0x7fff001ff078 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x7f;
    *(uint8_t*)0x7fff001ff064 = 0xff;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x1f;
    *(uint8_t*)0x7fff001ff061 = 0xf0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001ff048 = 0x2;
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
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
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
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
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
    *(bytes<0>*)<sym> = t870;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2143;
    *(uint8_t*)0x7fff001feff6 = v2144;
    *(uint8_t*)0x7fff001feff5 = v2145;
    *(uint8_t*)0x7fff001feff4 = v2146;
    *(uint8_t*)0x7fff001feff3 = v2147;
    *(uint8_t*)0x7fff001feff2 = v2148;
    *(uint8_t*)0x7fff001feff1 = v2149;
    *(uint8_t*)0x7fff001feff0 = v2150;
    *(uint8_t*)0x7fff001fefef = v14042;
    *(uint8_t*)0x7fff001fefee = v14043;
    *(uint8_t*)0x7fff001fefed = v14044;
    *(uint8_t*)0x7fff001fefec = v14045;
    *(uint8_t*)0x7fff001fefeb = v14046;
    *(uint8_t*)0x7fff001fefea = v14047;
    *(uint8_t*)0x7fff001fefe9 = v14048;
    *(uint128_t*)0x7fff001fefe8 = v15409;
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
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t871;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v14031;
    *(uint8_t*)0x7fff001fefc6 = v14032;
    *(uint8_t*)0x7fff001fefc5 = v14033;
    *(uint8_t*)0x7fff001fefc4 = v14034;
    *(uint8_t*)0x7fff001fefc3 = v14035;
    *(uint8_t*)0x7fff001fefc2 = v14036;
    *(uint8_t*)0x7fff001fefc1 = v14037;
    *(uint8_t*)0x7fff001fefbf = v14018;
    *(uint8_t*)0x7fff001fefbe = v14019;
    *(uint8_t*)0x7fff001fefbd = v14020;
    *(uint8_t*)0x7fff001fefbc = v14021;
    *(uint8_t*)0x7fff001fefbb = v14022;
    *(uint8_t*)0x7fff001fefba = v14023;
    *(uint8_t*)0x7fff001fefb9 = v14024;
    *(uint128_t*)0x7fff001fefb8 = v15500;

    // 0x1415fc706: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fefb8 = v15555;

    // 0x1415fc717: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff15f = 0xcf;
    *(uint8_t*)0x7fff001ff15e = 0xe8;
    *(uint8_t*)0x7fff001ff15d = 0x55;
    *(uint8_t*)0x7fff001ff15c = 0x45;
    *(uint8_t*)0x7fff001ff15b = 0x26;
    *(uint8_t*)0x7fff001ff15a = 0x40;
    *(uint8_t*)0x7fff001ff159 = 0xf;
    *(uint64_t*)0x7fff001ff158 = v15576;

    // 0x1429e621a: push rbp
    *(uint8_t*)0x7fff001fefa7 = t872;
    *(uint8_t*)0x7fff001fefa6 = t873;
    *(uint8_t*)0x7fff001fefa5 = t874;
    *(uint8_t*)0x7fff001fefa4 = t875;
    *(uint8_t*)0x7fff001fefa3 = t876;
    *(uint8_t*)0x7fff001fefa2 = t877;
    *(uint8_t*)0x7fff001fefa1 = t878;
    *(uint64_t*)0x7fff001fefa0 = v14715;

    // 0x1429e6232: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v15639;

    // 0x1429e6246: mov esi, ecx
    *(bytes<0>*)<sym> = t879;

    // 0x1429e6248: and esi, ebx
    *(bytes<0>*)<sym> = t880;

    // 0x1429e624a: lea r11d, [r14 + rcx]
    *(bytes<0>*)<sym> = t879;

    // 0x1429e624e: and r11d, ebx
    *(bytes<0>*)<sym> = t881;

    // 0x1429e625e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001feea7 = t882;
    *(uint8_t*)0x7fff001feea6 = t883;
    *(uint8_t*)0x7fff001feea5 = t884;
    *(uint8_t*)0x7fff001feea4 = t885;
    *(uint8_t*)0x7fff001feea3 = t886;
    *(uint8_t*)0x7fff001feea2 = t887;
    *(uint8_t*)0x7fff001feea1 = t888;
    *(uint64_t*)0x7fff001feea0 = v15652;

    // 0x1429e6269: mov edx, edi
    *(bytes<0>*)<sym> = t889;

    // 0x1429e626b: and edx, ebx
    *(bytes<0>*)<sym> = t890;

    // 0x1429e626f: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e627f: add edi, eax
    *(bytes<0>*)<sym> = t889;

    // 0x1429e6283: and esi, ebx
    *(bytes<0>*)<sym> = t891;

    // 0x1429e6297: add r9d, edi
    *(bytes<0>*)<sym> = t892;

    // 0x1429e629c: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e62a4: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e62ca: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fef7f = t893;
    *(uint8_t*)0x7fff001fef7e = t894;
    *(uint8_t*)0x7fff001fef7d = t895;
    *(uint8_t*)0x7fff001fef7c = t896;
    *(uint8_t*)0x7fff001fef7b = t897;
    *(uint8_t*)0x7fff001fef7a = t898;
    *(uint8_t*)0x7fff001fef79 = t899;
    *(uint64_t*)0x7fff001fef78 = v15876;

    // 0x1429e62da: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7fa85620bcf7c14b;

    // 0x1429e62e0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v15913;

    // 0x1429e62f4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7fa85620bcf7c14c;

    // 0x1429e6320: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001feeaf = t900;
    *(uint8_t*)0x7fff001feeae = t901;
    *(uint8_t*)0x7fff001feead = t902;
    *(uint8_t*)0x7fff001feeac = t903;
    *(uint8_t*)0x7fff001feeab = t904;
    *(uint8_t*)0x7fff001feeaa = t905;
    *(uint8_t*)0x7fff001feea9 = t906;
    *(uint64_t*)0x7fff001feea8 = v15974;

    // 0x1429e6327: movzx edx, cl
    *(bytes<0>*)<sym> = t907;
    *(bytes<0>*)<sym> = t908;

    // 0x1429e63e9: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001feecf = t909;
    *(uint8_t*)0x7fff001feece = t910;
    *(uint8_t*)0x7fff001feecd = t911;
    *(uint8_t*)0x7fff001feecc = t912;
    *(uint8_t*)0x7fff001feecb = t913;
    *(uint8_t*)0x7fff001feeca = t914;
    *(uint8_t*)0x7fff001feec9 = t915;
    *(uint64_t*)0x7fff001feec8 = v16196;

    // 0x1429e63f9: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fef9e = 0xe4;

    // 0x1429e643d: cmp r11, rcx
    *(bytes<0>*)<sym> = t916;

    // 0x1429e6448: and ecx, ebx
    *(bytes<0>*)<sym> = t917;

    // 0x1429e644d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fef5f = t918;
    *(uint8_t*)0x7fff001fef5e = t919;
    *(uint8_t*)0x7fff001fef5d = t920;
    *(uint8_t*)0x7fff001fef5c = t921;
    *(uint8_t*)0x7fff001fef5b = t922;
    *(uint8_t*)0x7fff001fef5a = t923;
    *(uint8_t*)0x7fff001fef59 = t924;
    *(uint64_t*)0x7fff001fef58 = v16321;

    // 0x1429e64b3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001feed7 = t925;
    *(uint8_t*)0x7fff001feed6 = t926;
    *(uint8_t*)0x7fff001feed5 = t927;
    *(uint8_t*)0x7fff001feed4 = t928;
    *(uint8_t*)0x7fff001feed3 = t929;
    *(uint8_t*)0x7fff001feed2 = t930;
    *(uint8_t*)0x7fff001feed1 = t931;
    *(uint64_t*)0x7fff001feed0 = v16435;

    // 0x1429e64be: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001feedf = t932;
    *(uint8_t*)0x7fff001feede = t933;
    *(uint8_t*)0x7fff001feedd = t934;
    *(uint8_t*)0x7fff001feedc = t935;
    *(uint8_t*)0x7fff001feedb = t936;
    *(uint8_t*)0x7fff001feeda = t937;
    *(uint8_t*)0x7fff001feed9 = t938;
    *(uint64_t*)0x7fff001feed8 = v16454;

    // 0x1429e64cf: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001feee7 = t939;
    *(uint8_t*)0x7fff001feee6 = t940;
    *(uint8_t*)0x7fff001feee5 = t941;
    *(uint8_t*)0x7fff001feee4 = t942;
    *(uint8_t*)0x7fff001feee3 = t943;
    *(uint8_t*)0x7fff001feee2 = t944;
    *(uint8_t*)0x7fff001feee1 = t945;
    *(uint64_t*)0x7fff001feee0 = v16481;

    // 0x1429e64e0: cmp r13, r9
    *(bytes<0>*)<sym> = 0xe934ffa25abc579;

    // 0x1429e64e3: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fef9d = 0x0;

    // 0x1429e64f3: cmp r13, r9
    *(bytes<0>*)<sym> = 0xe934ffa25abc57a;

    // 0x1429e64f9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fef90 = v16531;

    // 0x1429e6538: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x40;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x3d;
    *(uint64_t*)0x7fff001feec0 = v16598;

    // 0x1429e6556: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001feeef = 0x4a;
    *(uint8_t*)0x7fff001feeee = 0x2f;
    *(uint8_t*)0x7fff001feeed = 0xca;
    *(uint8_t*)0x7fff001feeec = 0x84;
    *(uint8_t*)0x7fff001feeeb = 0xbd;
    *(uint8_t*)0x7fff001feeea = 0x55;
    *(uint8_t*)0x7fff001feee9 = 0xca;
    *(uint64_t*)0x7fff001feee8 = v16633;

    // 0x1429e6653: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x7f;
    *(uint8_t*)0x7fff001fef6c = 0xff;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x1f;
    *(uint8_t*)0x7fff001fef69 = 0xef;
    *(uint64_t*)0x7fff001fef68 = v15532;

    // 0x1429e6690: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = t946;
    *(uint8_t*)0x7fff001feef6 = t947;
    *(uint8_t*)0x7fff001feef5 = t948;
    *(uint8_t*)0x7fff001feef4 = t949;
    *(uint8_t*)0x7fff001feef3 = t950;
    *(uint8_t*)0x7fff001feef2 = t951;
    *(uint8_t*)0x7fff001feef1 = t952;
    *(uint64_t*)0x7fff001feef0 = v16994;

    // 0x1429e66a1: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fef9f = 0xfe;

    // 0x1429e66aa: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v17028;

    // 0x1429e66d0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v17071;

    // 0x1429e67b1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fef07 = t953;
    *(uint8_t*)0x7fff001fef06 = t954;
    *(uint8_t*)0x7fff001fef05 = t955;
    *(uint8_t*)0x7fff001fef04 = t956;
    *(uint8_t*)0x7fff001fef03 = t957;
    *(uint8_t*)0x7fff001fef02 = t958;
    *(uint8_t*)0x7fff001fef01 = t959;
    *(uint64_t*)0x7fff001fef00 = v17340;

    // 0x1429e67f7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001feeff = t960;
    *(uint8_t*)0x7fff001feefe = t961;
    *(uint8_t*)0x7fff001feefd = t962;
    *(uint8_t*)0x7fff001feefc = t963;
    *(uint8_t*)0x7fff001feefb = t964;
    *(uint8_t*)0x7fff001feefa = t965;
    *(uint8_t*)0x7fff001feef9 = t966;
    *(uint64_t*)0x7fff001feef8 = v17420;

    // 0x1429e6818: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fef0f = t967;
    *(uint8_t*)0x7fff001fef0e = t968;
    *(uint8_t*)0x7fff001fef0d = t969;
    *(uint8_t*)0x7fff001fef0c = t970;
    *(uint8_t*)0x7fff001fef0b = t971;
    *(uint8_t*)0x7fff001fef0a = t972;
    *(uint8_t*)0x7fff001fef09 = t973;
    *(uint64_t*)0x7fff001fef08 = v17460;

    // 0x1429e6838: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fef88 = v17501;

    // 0x1429e6851: and ecx, r10d
    *(bytes<0>*)<sym> = t974;

    // 0x1429e6857: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fef87 = t975;
    *(uint8_t*)0x7fff001fef86 = t976;
    *(uint8_t*)0x7fff001fef85 = t977;
    *(uint8_t*)0x7fff001fef84 = t978;
    *(uint8_t*)0x7fff001fef83 = t979;
    *(uint8_t*)0x7fff001fef82 = t980;
    *(uint8_t*)0x7fff001fef81 = t981;
    *(uint64_t*)0x7fff001fef80 = v17539;

    // 0x1429e68b0: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdab988d247b09781;

    // 0x1429e68b6: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v17666;

    // 0x1429e68c9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdab988d247b09782;

    // 0x1429e68cc: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fef2f = 0xcf;
    *(uint8_t*)0x7fff001fef2e = 0xe8;
    *(uint8_t*)0x7fff001fef2d = 0x55;
    *(uint8_t*)0x7fff001fef2c = 0x45;
    *(uint8_t*)0x7fff001fef2b = 0x26;
    *(uint8_t*)0x7fff001fef2a = 0x40;
    *(uint8_t*)0x7fff001fef29 = 0xf;
    *(uint64_t*)0x7fff001fef28 = v15737;

    // 0x1429e68d3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fef90 = v17707;

    // 0x1429e69dc: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v18010;

    // 0x1429e6a13: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v18081;

    // 0x1429e6a21: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fef1f = 0x56;
    *(uint8_t*)0x7fff001fef1e = 0x84;
    *(uint8_t*)0x7fff001fef1d = 0xc3;
    *(uint8_t*)0x7fff001fef1c = 0xad;
    *(uint8_t*)0x7fff001fef1b = 0x85;
    *(uint8_t*)0x7fff001fef1a = 0xd8;
    *(uint8_t*)0x7fff001fef19 = 0x93;
    *(uint64_t*)0x7fff001fef18 = v18110;

    // 0x1429e6a4b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fef27 = 0x92;
    *(uint8_t*)0x7fff001fef26 = 0x95;
    *(uint8_t*)0x7fff001fef25 = 0x5e;
    *(uint8_t*)0x7fff001fef24 = 0xd9;
    *(uint8_t*)0x7fff001fef23 = 0xdb;
    *(uint8_t*)0x7fff001fef22 = 0x2b;
    *(uint8_t*)0x7fff001fef21 = 0x3b;
    *(uint64_t*)0x7fff001fef20 = v18174;

    // 0x1429e6a69: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fef57 = t982;
    *(uint8_t*)0x7fff001fef56 = t983;
    *(uint8_t*)0x7fff001fef55 = t984;
    *(uint8_t*)0x7fff001fef54 = t985;
    *(uint8_t*)0x7fff001fef53 = t986;
    *(uint8_t*)0x7fff001fef52 = t987;
    *(uint8_t*)0x7fff001fef51 = t988;
    *(uint64_t*)0x7fff001fef50 = v18217;

    // 0x1429e6abf: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e6ac6: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e6b04: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e6b11: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e6b24: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e6b31: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e6ba7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e6bb0: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e6bd8: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fef87 = t989;
    *(uint8_t*)0x7fff001fef86 = t990;
    *(uint8_t*)0x7fff001fef85 = t991;
    *(uint8_t*)0x7fff001fef84 = t992;
    *(uint8_t*)0x7fff001fef83 = t993;
    *(uint8_t*)0x7fff001fef82 = t994;
    *(uint8_t*)0x7fff001fef81 = t995;
    *(uint64_t*)0x7fff001fef80 = v18824;

    // 0x1429e6be7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18852;

    // 0x1429e6bf2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fef8f = t996;
    *(uint8_t*)0x7fff001fef8e = t997;
    *(uint8_t*)0x7fff001fef8d = t998;
    *(uint8_t*)0x7fff001fef8c = t999;
    *(uint8_t*)0x7fff001fef8b = t1000;
    *(uint8_t*)0x7fff001fef8a = t1001;
    *(uint8_t*)0x7fff001fef89 = t1002;
    *(uint64_t*)0x7fff001fef88 = v18877;

    // 0x1429e6c19: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fef47 = v15059;
    *(uint8_t*)0x7fff001fef46 = v15060;
    *(uint8_t*)0x7fff001fef45 = v15061;
    *(uint8_t*)0x7fff001fef44 = v15062;
    *(uint8_t*)0x7fff001fef43 = v15063;
    *(uint8_t*)0x7fff001fef42 = v15064;
    *(uint8_t*)0x7fff001fef41 = v15065;
    *(uint64_t*)0x7fff001fef40 = v18917;

    // 0x1429e6c84: cmp rdi, rsi
    *(bytes<0>*)<sym> = t1003;

    // 0x1429e6c8a: imul r11d, r14d, 0x9565cd
    *(bytes<0>*)<sym> = t1004;

    // 0x1429e6c91: imul r10d, r10d, 0xff96d3
    *(bytes<0>*)<sym> = t1005;

    // 0x1429e6c98: add r10d, r11d
    *(bytes<0>*)<sym> = t1006;

    // 0x1429e6c9f: add eax, r10d
    *(bytes<0>*)<sym> = t1007;

    // 0x1429e6caa: imul r10d, r15d, 0x369afb
    *(bytes<0>*)<sym> = t1008;

    // 0x1429e6cb1: add r10d, r9d
    *(bytes<0>*)<sym> = t1009;

    // 0x1429e6cb4: add r10d, eax
    *(bytes<0>*)<sym> = t1010;

    // 0x1429e6cc1: cmp r12, rdx
    *(bytes<0>*)<sym> = t1011;

    // 0x1429e6cc8: cmp rcx, rdx
    *(bytes<0>*)<sym> = t1012;

    // 0x1429e6ccb: adc r11d, r10d
    *(bytes<0>*)<sym> = t1013;

    // 0x1429e6cdd: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fef3f = t1014;
    *(uint8_t*)0x7fff001fef3e = t1015;
    *(uint8_t*)0x7fff001fef3d = t1016;
    *(uint8_t*)0x7fff001fef3c = t1017;
    *(uint8_t*)0x7fff001fef3b = t1018;
    *(uint8_t*)0x7fff001fef3a = t1019;
    *(uint8_t*)0x7fff001fef39 = t1020;
    *(uint64_t*)0x7fff001fef38 = v19208;

    // 0x1429e6d02: shl r11d, 0xd
    *(bytes<0>*)<sym> = t1021;

    // 0x1429e6d06: or ecx, r11d
    *(bytes<0>*)<sym> = t1022;

    // 0x1429e6d09: and ecx, 0xe2c2896
    *(bytes<0>*)<sym> = t1023;

    // 0x1429e6d0f: or ecx, ebx
    *(bytes<0>*)<sym> = t1024;

    // 0x1429e6d11: shl r15d, 0xc
    *(bytes<0>*)<sym> = t1025;

    // 0x1429e6d1f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t1026;

    // 0x1429e6d34: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v19296;

    // 0x1429e6d38: adc eax, r15d
    *(bytes<0>*)<sym> = t1027;

    // 0x1429e6d50: mov qword ptr [r9 + rsi], r11
    *(uint8_t*)0x7fff001fee97 = 0x4a;
    *(uint8_t*)0x7fff001fee96 = 0x2f;
    *(uint8_t*)0x7fff001fee95 = 0xca;
    *(uint8_t*)0x7fff001fee94 = 0x84;
    *(uint8_t*)0x7fff001fee93 = 0xbd;
    *(uint8_t*)0x7fff001fee92 = 0x55;
    *(uint8_t*)0x7fff001fee91 = 0xca;
    *(uint64_t*)0x7fff001fee90 = v19320;

    // 0x1429e6d54: sub eax, ecx
    *(bytes<0>*)<sym> = t1028;

    // 0x1429e6d56: add eax, 0x716144b
    *(bytes<0>*)<sym> = t1029;

    // 0x1429e6e66: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fefbf = t1030;
    *(uint8_t*)0x7fff001fefbe = t1031;
    *(uint8_t*)0x7fff001fefbd = t1032;
    *(uint8_t*)0x7fff001fefbc = t1033;
    *(uint8_t*)0x7fff001fefbb = t1034;
    *(uint8_t*)0x7fff001fefba = t1035;
    *(uint8_t*)0x7fff001fefb9 = t1036;
    *(uint64_t*)0x7fff001fefb8 = v19613;

    // 0x1429e6e6a: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fefc7 = t1037;
    *(uint8_t*)0x7fff001fefc6 = t1038;
    *(uint8_t*)0x7fff001fefc5 = t1039;
    *(uint8_t*)0x7fff001fefc4 = t1040;
    *(uint8_t*)0x7fff001fefc3 = t1041;
    *(uint8_t*)0x7fff001fefc2 = t1042;
    *(uint8_t*)0x7fff001fefc1 = t1043;
    *(uint64_t*)0x7fff001fefc0 = v18907;

    // 0x1429e6e6f: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fefef = t1044;
    *(uint8_t*)0x7fff001fefee = t1045;
    *(uint8_t*)0x7fff001fefed = t1046;
    *(uint8_t*)0x7fff001fefec = t1047;
    *(uint8_t*)0x7fff001fefeb = t1048;
    *(uint8_t*)0x7fff001fefea = t1049;
    *(uint8_t*)0x7fff001fefe9 = t1050;
    *(uint64_t*)0x7fff001fefe8 = v19431;

    // 0x1429e6e74: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001ff00f = t1051;
    *(uint8_t*)0x7fff001ff00e = t1052;
    *(uint8_t*)0x7fff001ff00d = t1053;
    *(uint8_t*)0x7fff001ff00c = t1054;
    *(uint8_t*)0x7fff001ff00b = t1055;
    *(uint8_t*)0x7fff001ff00a = t1056;
    *(uint8_t*)0x7fff001ff009 = t1057;
    *(uint64_t*)0x7fff001ff008 = v19575;

    // 0x1429e6e79: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001ff0af = v15059;
    *(uint8_t*)0x7fff001ff0ae = v15060;
    *(uint8_t*)0x7fff001ff0ad = v15061;
    *(uint8_t*)0x7fff001ff0ac = v15062;
    *(uint8_t*)0x7fff001ff0ab = v15063;
    *(uint8_t*)0x7fff001ff0aa = v15064;
    *(uint8_t*)0x7fff001ff0a9 = v15065;
    *(uint64_t*)0x7fff001ff0a8 = v19522;

    // 0x1429e6e81: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001ff0b7 = t1058;
    *(uint8_t*)0x7fff001ff0b6 = t1059;
    *(uint8_t*)0x7fff001ff0b5 = t1060;
    *(uint8_t*)0x7fff001ff0b4 = t1061;
    *(uint8_t*)0x7fff001ff0b3 = t1062;
    *(uint8_t*)0x7fff001ff0b2 = t1063;
    *(uint8_t*)0x7fff001ff0b1 = t1064;
    *(uint64_t*)0x7fff001ff0b0 = v19562;

    // 0x1429e6e92: movzx eax, al
    *(bytes<0>*)<sym> = t1065;
    *(bytes<0>*)<sym> = t1066;

    // 0x1429e6ea0: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001ff0bf = t1067;
    *(uint8_t*)0x7fff001ff0be = t1068;
    *(uint8_t*)0x7fff001ff0bd = t1069;
    *(uint8_t*)0x7fff001ff0bc = t1070;
    *(uint8_t*)0x7fff001ff0bb = t1071;
    *(uint8_t*)0x7fff001ff0ba = t1072;
    *(uint8_t*)0x7fff001ff0b9 = t1073;
    *(uint64_t*)0x7fff001ff0b8 = v19712;

    // 0x1429e6ed5: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001ff12f = t1074;
    *(uint8_t*)0x7fff001ff12e = t1075;
    *(uint8_t*)0x7fff001ff12d = t1076;
    *(uint8_t*)0x7fff001ff12c = t1077;
    *(uint8_t*)0x7fff001ff12b = t1078;
    *(uint8_t*)0x7fff001ff12a = t1079;
    *(uint8_t*)0x7fff001ff129 = t1080;
    *(uint64_t*)0x7fff001ff128 = v19797;

    // 0x1429e6f2d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff157 = 0xaa;
    *(uint8_t*)0x7fff001ff156 = 0xeb;
    *(uint8_t*)0x7fff001ff155 = 0xae;
    *(uint8_t*)0x7fff001ff154 = 0x79;
    *(uint8_t*)0x7fff001ff153 = 0xb3;
    *(uint8_t*)0x7fff001ff152 = 0x33;
    *(uint8_t*)0x7fff001ff151 = 0xb9;
    *(uint64_t*)0x7fff001ff150 = v19872;

    // 0x140412780: call 0x14038d18e
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x40;
    *(uint8_t*)0x7fff001fefb2 = 0x41;
    *(uint8_t*)0x7fff001fefb1 = 0x27;
    *(uint64_t*)0x7fff001fefb0 = 0x140412785;
```
