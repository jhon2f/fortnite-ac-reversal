# Devirtualized pseudocode — chain adll_182225072

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182225072` |
| seed | `0x40af2f8dd14999c` |
| insns_emulated | `1053` |
| expected_insns | `962` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 935 |
| raw mem_writes | 1231 |
| stmts after lifting | 2166 |
| constant-only writes before fold | 1215 |
| constant-only writes after fold  | 1215 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 614 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x33df95a7f1ecca05
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2820 - v2805)
    t2 = (v3106 + v2059)
    t3 = (v3744 ^ v3742)
    t4 = (v3746 * v3742)
    t5 = (v3757 >> 0x3c)
    t6 = (v3766 >> 0x20)
    t7 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
    t8 = (v3775 ^ v3753)
    t9 = (v3791 ^ v3789)
   t10 = (v3793 * v3789)
   t11 = (v3804 >> 0x3c)
   t12 = (v3813 >> 0x20)
   t13 = (v3815 >> (zext<64>(extract<7:0>(v3806)) & 0x3f))
   t14 = (v3782 * v3742)
   t15 = (v3822 ^ v3800)
   t16 = (v3833 * v3789)
   t17 = (v3840 ^ v3829)
   t18 = (v3853 ^ v3851)
   t19 = (v3866 * v3851)
   t20 = (v3877 >> 0x3c)
   t21 = (v3886 >> 0x20)
   t22 = (v3888 >> (zext<64>(extract<7:0>(v3879)) & 0x3f))
   t23 = (v3902 ^ v3844)
   t24 = (v3895 ^ v3873)
   t25 = (v3911 * v3851)
   t26 = (v3918 ^ v3829)
   t27 = (v3940 ^ v3922)
   t28 = (v3942 | v3904)
   t29 = concat(extract<63:8>(v3960), ((v3965 == 1) ? 0x1 : 0x0))
   t30 = (v3740 ^ v3969)
   t31 = (v3971 * v3969)
   t32 = (v3982 >> 0x3c)
   t33 = (v3991 >> 0x20)
   t34 = (v3993 >> (zext<64>(extract<7:0>(v3984)) & 0x3f))
   t35 = (v4000 ^ v3978)
   t36 = (v4007 * v3969)
   t37 = concat(extract<63:8>(v3960), 0x0)
   t38 = (v4014 ^ v3829)
   t39 = concat(0x0, ((v4042 == 1) ? 0x1 : 0x0))
   t40 = (v4709 - v4213)
   t41 = (v4931 - v3115)
   t42 = (v4946 + v4938)
   t43 = (v5239 - v5241)
   t44 = (v5243 - v5270)
   t45 = (v5287 + v5285)
   t46 = (v5270 + v5241)
   t47 = (v5505 ^ v5501)
   t48 = (v5507 * v5501)
   t49 = (v5518 >> 0x3c)
   t50 = (v5527 >> 0x20)
   t51 = (v5529 >> (zext<64>(extract<7:0>(v5520)) & 0x3f))
   t52 = (v5536 ^ v5514)
   t53 = (v5552 ^ v5550)
   t54 = (v5556 * v5550)
   t55 = (v5567 >> 0x3c)
   t56 = (v5576 >> 0x20)
   t57 = (v5578 >> (zext<64>(extract<7:0>(v5569)) & 0x3f))
   t58 = (v5543 * v5501)
   t59 = (v5585 ^ v5563)
   t60 = (v5596 * v5550)
   t61 = (v5609 ^ v5607)
   t62 = (v5611 * v5607)
   t63 = (v5622 >> 0x3c)
   t64 = (v5631 >> 0x20)
   t65 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
   t66 = (v5640 ^ v5618)
   t67 = (v5647 * v5607)
   t68 = (v5658 + v3115)
   t69 = (v5603 ^ v5592)
   t70 = (v5705 + v5687)
   t71 = (v5654 ^ v5592)
   t72 = (v5722 ^ v5715)
   t73 = concat(0x0, ((v5736 == 0) ? 0x1 : 0x0))
   t74 = (v5749 ^ v5747)
   t75 = (v5751 * v5747)
   t76 = (v5762 >> 0x3c)
   t77 = (v5771 >> 0x20)
   t78 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
   t79 = (v5780 ^ v5758)
   t80 = (v5800 * v5747)
   t81 = (v5807 ^ v5592)
   t82 = (v5818 ^ v5811)
   t83 = concat(0x0, ((v5832 == 0) ? 0x1 : 0x0))
   t84 = (v5827 | v5731)
   t85 = concat(0x0, ((v5848 == 1) ? 0x1 : 0x0))
   t86 = (v5854 ^ v5852)
   t87 = (v5856 * v5852)
   t88 = (v5867 >> 0x3c)
   t89 = (v5876 >> 0x20)
   t90 = (v5878 >> (zext<64>(extract<7:0>(v5869)) & 0x3f))
   t91 = (v5885 ^ v5863)
   t92 = (v5905 * v5852)
   t93 = (v5912 ^ v5592)
   t94 = concat(0x0, ((v5938 == 0) ? 0x1 : 0x0))
   t95 = concat(0x0, ((v5938 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v5946)
   t97 = (v5707 * v5947)
   t98 = (v6000 - v5974)
   t99 = (v6160 - v6152)
  t100 = (v6170 + v6162)
  t101 = (v6250 - v6224)
  t102 = (v6243 - v6224)
  t103 = (v5554 ^ v6282)
  t104 = (v6284 * v6282)
  t105 = (v6295 >> 0x3c)
  t106 = (v6304 >> 0x20)
  t107 = (v6306 >> (zext<64>(extract<7:0>(v6297)) & 0x3f))
  t108 = (v6320 + v6274)
  t109 = (v6313 ^ v6291)
  t110 = (v6330 * v6282)
  t111 = (v6337 ^ v3829)
  t112 = (v6341 - v6224)
  t113 = (v6399 - v6367)
  t114 = (v6421 + v6413)
  t115 = (v6367 + v4200)
  t116 = (v6447 + v6439)
  t117 = zext<?>(v6563)
  t118 = zext<?>(v6573)
  t119 = zext<?>(v6581)
  t120 = zext<?>(v6616)
  t121 = (v6624 - v6626)
  t122 = (v6654 * v6628)
  t123 = (v6661 + v6626)
  t124 = (v6684 * v6686)
  t125 = (v6692 * v6700)
  t126 = (v6714 - v6706)
  t127 = (v6688 - v6706)
  t128 = (v6760 * v6700)
  t129 = (v6766 + v6762)
  t130 = (v6799 + v6791)
  t131 = (v6832 + v6824)
  t132 = (v6867 + v6859)
  t133 = -(v6898)
  t134 = (v6982 - v6984)
  t135 = (v6986 + v6994)
  t136 = (v6996 * v6700)
  t137 = (v6984 + v7000)
  t138 = -(v7004)
  t139 = (v7014 + v6980)
  t140 = (v7030 * v6994)
  t141 = (v7032 + v6986)
  t142 = (v7036 - v7000)
  t143 = (v7052 - v7000)
  t144 = (v7000 + v5660)
  t145 = (v7185 - v7187)
  t146 = (v7197 * v6998)
  t147 = (v7205 - v7187)
  t148 = (v7187 + v7199)
  t149 = (v7207 - v7199)
  t150 = (v7189 - v7237)
  t151 = -(v7265)
  t152 = (v7342 * v7203)
  t153 = (v7350 * v7377)
  t154 = -(v7385)
  t155 = (v7389 - v7365)
  t156 = (v7397 + v7375)
  t157 = (v7419 - v7385)
  t158 = (v7439 - v7385)
  t159 = (v7385 + v4742)
  t160 = (v7512 - v7510)
  t161 = (v7522 + v7514)
  t162 = (v7536 - v7510)
  t163 = (v7554 + v7546)
  t164 = (v7510 + v4200)
  t165 = (v7580 + v7572)
  t166 = (v7623 + v7615)
  t167 = (v7645 + v7637)
  t168 = (v7346 + v4306)
  t169 = (v7715 + v7707)
  t170 = (v7717 + v6461)
  t171 = (v7879 * v7877)
  t172 = (v7885 >> 0x20)
  t173 = (v7894 >> 0x3c)
  t174 = (v7887 >> (zext<64>(extract<7:0>(v7896)) & 0x3f))
  t175 = (v7903 ^ v7881)
  t176 = (v7910 * v7877)
  t177 = (v7917 ^ v7769)
  t178 = (v7928 * v7921)
  t179 = (v7934 ^ v7930)
  t180 = (v7921 * v7951)
  t181 = (v7957 ^ v7953)
  t182 = (v7976 * v7875)
  t183 = extract<127:64>((zext<?>(v7976) * zext<?>(v7875)))
  t184 = extract<63:0>(bvudiv(concat(v7979, v7978), zext<?>(v7779)))
  t185 = extract<63:0>(bvurem(concat(v7979, v7978), zext<?>(v7779)))
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2055)
  t194 = extract<55:48>(v2055)
  t195 = extract<47:40>(v2055)
  t196 = extract<39:32>(v2055)
  t197 = extract<31:24>(v2055)
  t198 = extract<23:16>(v2055)
  t199 = extract<15:8>(v2055)
  t200 = extract<63:56>(v2049)
  t201 = extract<55:48>(v2049)
  t202 = extract<47:40>(v2049)
  t203 = extract<39:32>(v2049)
  t204 = extract<31:24>(v2049)
  t205 = extract<23:16>(v2049)
  t206 = extract<15:8>(v2049)
  t207 = extract<63:56>(v2053)
  t208 = extract<55:48>(v2053)
  t209 = extract<47:40>(v2053)
  t210 = extract<39:32>(v2053)
  t211 = extract<31:24>(v2053)
  t212 = extract<23:16>(v2053)
  t213 = extract<15:8>(v2053)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2057)
  t243 = extract<55:48>(v2057)
  t244 = extract<47:40>(v2057)
  t245 = extract<39:32>(v2057)
  t246 = extract<31:24>(v2057)
  t247 = extract<23:16>(v2057)
  t248 = extract<15:8>(v2057)
  t249 = extract<63:56>(v2048)
  t250 = extract<55:48>(v2048)
  t251 = extract<47:40>(v2048)
  t252 = extract<39:32>(v2048)
  t253 = extract<31:24>(v2048)
  t254 = extract<23:16>(v2048)
  t255 = extract<15:8>(v2048)
  t256 = extract<63:56>(v2051)
  t257 = extract<55:48>(v2051)
  t258 = extract<47:40>(v2051)
  t259 = extract<39:32>(v2051)
  t260 = extract<31:24>(v2051)
  t261 = extract<23:16>(v2051)
  t262 = extract<15:8>(v2051)
  t263 = extract<63:56>(v2805)
  t264 = extract<55:48>(v2805)
  t265 = extract<47:40>(v2805)
  t266 = extract<39:32>(v2805)
  t267 = extract<31:24>(v2805)
  t268 = extract<23:16>(v2805)
  t269 = extract<15:8>(v2805)
  t270 = extract<63:56>(v3115)
  t271 = extract<55:48>(v3115)
  t272 = extract<47:40>(v3115)
  t273 = extract<39:32>(v3115)
  t274 = extract<31:24>(v3115)
  t275 = extract<23:16>(v3115)
  t276 = extract<15:8>(v3115)
  t277 = extract<63:56>(v3740)
  t278 = extract<55:48>(v3740)
  t279 = extract<47:40>(v3740)
  t280 = extract<39:32>(v3740)
  t281 = extract<31:24>(v3740)
  t282 = extract<23:16>(v3740)
  t283 = extract<15:8>(v3740)
  t284 = extract<63:56>(v3829)
  t285 = extract<55:48>(v3829)
  t286 = extract<47:40>(v3829)
  t287 = extract<39:32>(v3829)
  t288 = extract<31:24>(v3829)
  t289 = extract<23:16>(v3829)
  t290 = extract<15:8>(v3829)
  t291 = (v4027 - v4034)
  t292 = extract<63:56>(v4215)
  t293 = extract<55:48>(v4215)
  t294 = extract<47:40>(v4215)
  t295 = extract<39:32>(v4215)
  t296 = extract<31:24>(v4215)
  t297 = extract<23:16>(v4215)
  t298 = extract<15:8>(v4215)
  t299 = extract<63:56>(v4228)
  t300 = extract<55:48>(v4228)
  t301 = extract<47:40>(v4228)
  t302 = extract<39:32>(v4228)
  t303 = extract<31:24>(v4228)
  t304 = extract<23:16>(v4228)
  t305 = extract<15:8>(v4228)
  t306 = extract<63:56>(v4241)
  t307 = extract<55:48>(v4241)
  t308 = extract<47:40>(v4241)
  t309 = extract<39:32>(v4241)
  t310 = extract<31:24>(v4241)
  t311 = extract<23:16>(v4241)
  t312 = extract<15:8>(v4241)
  t313 = extract<63:56>(v4254)
  t314 = extract<55:48>(v4254)
  t315 = extract<47:40>(v4254)
  t316 = extract<39:32>(v4254)
  t317 = extract<31:24>(v4254)
  t318 = extract<23:16>(v4254)
  t319 = extract<15:8>(v4254)
  t320 = extract<63:56>(v4267)
  t321 = extract<55:48>(v4267)
  t322 = extract<47:40>(v4267)
  t323 = extract<39:32>(v4267)
  t324 = extract<31:24>(v4267)
  t325 = extract<23:16>(v4267)
  t326 = extract<15:8>(v4267)
  t327 = extract<63:56>(v4280)
  t328 = extract<55:48>(v4280)
  t329 = extract<47:40>(v4280)
  t330 = extract<39:32>(v4280)
  t331 = extract<31:24>(v4280)
  t332 = extract<23:16>(v4280)
  t333 = extract<15:8>(v4280)
  t334 = extract<63:56>(v4293)
  t335 = extract<55:48>(v4293)
  t336 = extract<47:40>(v4293)
  t337 = extract<39:32>(v4293)
  t338 = extract<31:24>(v4293)
  t339 = extract<23:16>(v4293)
  t340 = extract<15:8>(v4293)
  t341 = extract<63:56>(v4213)
  t342 = extract<55:48>(v4213)
  t343 = extract<47:40>(v4213)
  t344 = extract<39:32>(v4213)
  t345 = extract<31:24>(v4213)
  t346 = extract<23:16>(v4213)
  t347 = extract<15:8>(v4213)
  t348 = extract<63:56>(v4948)
  t349 = extract<55:48>(v4948)
  t350 = extract<47:40>(v4948)
  t351 = extract<39:32>(v4948)
  t352 = extract<31:24>(v4948)
  t353 = extract<23:16>(v4948)
  t354 = extract<15:8>(v4948)
  t355 = extract<63:56>(v5660)
  t356 = extract<55:48>(v5660)
  t357 = extract<47:40>(v5660)
  t358 = extract<39:32>(v5660)
  t359 = extract<31:24>(v5660)
  t360 = extract<23:16>(v5660)
  t361 = extract<15:8>(v5660)
  t362 = extract<63:56>(v5687)
  t363 = extract<55:48>(v5687)
  t364 = extract<47:40>(v5687)
  t365 = extract<39:32>(v5687)
  t366 = extract<31:24>(v5687)
  t367 = extract<23:16>(v5687)
  t368 = extract<15:8>(v5687)
  t369 = ((v5736 == 0) ? 0x1 : 0x0)
  t370 = extract<31:0>(v5738)
  t371 = extract<63:56>(v5679)
  t372 = extract<55:48>(v5679)
  t373 = extract<47:40>(v5679)
  t374 = extract<39:32>(v5679)
  t375 = extract<31:24>(v5679)
  t376 = extract<23:16>(v5679)
  t377 = extract<15:8>(v5679)
  t378 = (v5916 - v5923)
  t379 = (extract<31:0>(v5944) & extract<31:0>(v5850))
  t380 = extract<63:56>(v5947)
  t381 = extract<55:48>(v5947)
  t382 = extract<47:40>(v5947)
  t383 = extract<39:32>(v5947)
  t384 = extract<31:24>(v5946)
  t385 = extract<23:16>(v5946)
  t386 = extract<15:8>(v5946)
  t387 = extract<63:56>(v6341)
  t388 = extract<55:48>(v6341)
  t389 = extract<47:40>(v6341)
  t390 = extract<39:32>(v6341)
  t391 = extract<31:24>(v6341)
  t392 = extract<23:16>(v6341)
  t393 = extract<15:8>(v6341)
  t394 = extract<63:56>(v6461)
  t395 = extract<55:48>(v6461)
  t396 = extract<47:40>(v6461)
  t397 = extract<39:32>(v6461)
  t398 = extract<31:24>(v6461)
  t399 = extract<23:16>(v6461)
  t400 = extract<15:8>(v6461)
  t401 = extract<63:56>(v6469)
  t402 = extract<55:48>(v6469)
  t403 = extract<47:40>(v6469)
  t404 = extract<39:32>(v6469)
  t405 = extract<31:24>(v6469)
  t406 = extract<23:16>(v6469)
  t407 = extract<15:8>(v6469)
  t408 = extract<63:56>(v6500)
  t409 = extract<55:48>(v6500)
  t410 = extract<47:40>(v6500)
  t411 = extract<39:32>(v6500)
  t412 = extract<31:24>(v6500)
  t413 = extract<23:16>(v6500)
  t414 = extract<15:8>(v6500)
  t415 = extract<63:56>(v6546)
  t416 = extract<55:48>(v6546)
  t417 = extract<47:40>(v6546)
  t418 = extract<39:32>(v6546)
  t419 = extract<31:24>(v6546)
  t420 = extract<23:16>(v6546)
  t421 = extract<15:8>(v6546)
  t422 = (extract<31:0>(v5834) | extract<31:0>(v5738))
  t423 = extract<31:0>(v5940)
  t424 = (v6563 | v6573)
  t425 = (0x1 & v6581)
  t426 = extract<63:56>(v6665)
  t427 = extract<55:48>(v6665)
  t428 = extract<47:40>(v6665)
  t429 = extract<39:32>(v6665)
  t430 = extract<31:24>(v6665)
  t431 = extract<23:16>(v6665)
  t432 = extract<15:8>(v6665)
  t433 = extract<63:56>(v6946)
  t434 = extract<55:48>(v6946)
  t435 = extract<47:40>(v6946)
  t436 = extract<39:32>(v6946)
  t437 = extract<31:24>(v6946)
  t438 = extract<23:16>(v6946)
  t439 = extract<15:8>(v6946)
  t440 = extract<63:56>(v7164)
  t441 = extract<55:48>(v7164)
  t442 = extract<47:40>(v7164)
  t443 = extract<39:32>(v7164)
  t444 = extract<31:24>(v7164)
  t445 = extract<23:16>(v7164)
  t446 = extract<15:8>(v7164)
  t447 = extract<63:56>(v7323)
  t448 = extract<55:48>(v7323)
  t449 = extract<47:40>(v7323)
  t450 = extract<39:32>(v7323)
  t451 = extract<31:24>(v7323)
  t452 = extract<23:16>(v7323)
  t453 = extract<15:8>(v7323)
  t454 = extract<63:56>(v7491)
  t455 = extract<55:48>(v7491)
  t456 = extract<47:40>(v7491)
  t457 = extract<39:32>(v7491)
  t458 = extract<31:24>(v7491)
  t459 = extract<23:16>(v7491)
  t460 = extract<15:8>(v7491)
  t461 = extract<63:56>(v7596)
  t462 = extract<55:48>(v7596)
  t463 = extract<47:40>(v7596)
  t464 = extract<39:32>(v7596)
  t465 = extract<31:24>(v7596)
  t466 = extract<23:16>(v7596)
  t467 = extract<15:8>(v7596)
  t468 = extract<63:56>(v7805)
  t469 = extract<55:48>(v7805)
  t470 = extract<47:40>(v7805)
  t471 = extract<39:32>(v7805)
  t472 = extract<31:24>(v7805)
  t473 = extract<23:16>(v7805)
  t474 = extract<15:8>(v7805)
  t475 = extract<63:56>(v7795)
  t476 = extract<55:48>(v7795)
  t477 = extract<47:40>(v7795)
  t478 = extract<39:32>(v7795)
  t479 = extract<31:24>(v7795)
  t480 = extract<23:16>(v7795)
  t481 = extract<15:8>(v7795)
  t482 = extract<63:56>(v7761)
  t483 = extract<55:48>(v7761)
  t484 = extract<47:40>(v7761)
  t485 = extract<39:32>(v7761)
  t486 = extract<31:24>(v7761)
  t487 = extract<23:16>(v7761)
  t488 = extract<15:8>(v7761)
  t489 = (v7817 & v7936)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822f116f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18227c95b: mov rbp, rsp
    rbp = v2770;

    // 0x18227c96e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x18227c977: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18227c986: sub rax, rcx
    rax = t1;

    // 0x18227c989: mov rsi, rax
    rsi = v2822;

    // 0x18227c9cc: mov r8, rcx
    r8 = v2909;

    // 0x18227ca05: mov rdi, r15
    rdi = v2803;

    // 0x18227ca0f: mov rcx, rdi
    rcx = v2973;

    // 0x18227ca16: mov rdx, rdi
    rdx = v2973;

    // 0x18227ca2a: mov r11, r15
    r11 = v2803;

    // 0x18227ca34: mov rcx, r11
    rcx = v3013;

    // 0x18227ca3b: mov rbx, r11
    rbx = v3013;

    // 0x18227ca56: or r14, r10
    r14 = v2849;

    // 0x18227ca72: mov r10, qword ptr [rbp - 0x70]
    r10 = v2673;

    // 0x18227ca76: add rax, qword ptr [r10 + 0xd8]
    rax = t2;

    // 0x18227caaf: mov rdi, r15
    rdi = v2803;

    // 0x18227cab9: mov rcx, rdi
    rcx = v3203;

    // 0x18227cac0: mov r9, rdi
    r9 = v3203;

    // 0x18227cafc: mov rdi, r15
    rdi = v2803;

    // 0x18227cb06: mov rcx, rdi
    rcx = v3312;

    // 0x18227cb0d: mov r9, rdi
    r9 = v3312;

    // 0x18227cb14: shr r9, cl
    r9 = v3327;

    // 0x18227cb41: mov rax, qword ptr [r10 + 0x188]
    rax = v2598;

    // 0x18227cb52: mov r9, rax
    r9 = v3399;

    // 0x18227cb55: mov r15, rax
    r15 = v3399;

    // 0x18227cb58: xor r9, rdi
    r9 = v3401;

    // 0x18227cb5f: mov rcx, r9
    rcx = v3414;

    // 0x18227cb66: mov rax, r9
    rax = v3414;

    // 0x18227cb7a: mov rdx, r15
    rdx = v3405;

    // 0x18227cb7d: xor rdx, r11
    rdx = v3443;

    // 0x18227cb84: mov rcx, rdx
    rcx = v3454;

    // 0x18227cb8b: mov rbx, rdx
    rbx = v3454;

    // 0x18227cb92: shr rbx, cl
    rbx = v3469;

    // 0x18227cbbd: mov r9, r15
    r9 = v3405;

    // 0x18227cbc4: xor r9, rax
    r9 = v3521;

    // 0x18227cbcb: mov rcx, r9
    rcx = v3543;

    // 0x18227cbd2: mov r11, r9
    r11 = v3543;

    // 0x18227cbe6: mov rax, rbx
    rax = v3501;

    // 0x18227cc17: mov r9, r15
    r9 = v3405;

    // 0x18227cc1a: xor r9, rdi
    r9 = v3641;

    // 0x18227cc21: mov rcx, r9
    rcx = v3652;

    // 0x18227cc28: mov r11, r9
    r11 = v3652;

    // 0x18227cc63: mov rsi, qword ptr [r10 + 0x130]
    rsi = v2057;

    // 0x18227cc74: mov r9, rsi
    r9 = v3740;

    // 0x18227cc77: xor r9, rdi
    r9 = t3;

    // 0x18227cc7a: imul r9, rdi
    r9 = t4;

    // 0x18227cc7e: mov rcx, r9
    rcx = v3753;

    // 0x18227cc81: shr rcx, 0x3c
    rcx = t5;

    // 0x18227cc85: mov rdx, r9
    rdx = v3753;

    // 0x18227cc88: shr rdx, 0x20
    rdx = t6;

    // 0x18227cc8c: shr rdx, cl
    rdx = t7;

    // 0x18227cc8f: xor rdx, r9
    rdx = t8;

    // 0x18227cc9c: mov rbx, rsi
    rbx = v3740;

    // 0x18227cc9f: xor rbx, r11
    rbx = t9;

    // 0x18227cca2: imul rbx, r11
    rbx = t10;

    // 0x18227cca6: mov rcx, rbx
    rcx = v3800;

    // 0x18227cca9: shr rcx, 0x3c
    rcx = t11;

    // 0x18227ccad: mov r9, rbx
    r9 = v3800;

    // 0x18227ccb0: shr r9, 0x20
    r9 = t12;

    // 0x18227ccb4: shr r9, cl
    r9 = t13;

    // 0x18227ccb7: imul rdx, rdi
    rdx = t14;

    // 0x18227ccbb: xor r9, rbx
    r9 = t15;

    // 0x18227ccbe: imul r9, r11
    r9 = t16;

    // 0x18227ccc2: xor r9, rdx
    r9 = t17;

    // 0x18227cccf: mov r11, rsi
    r11 = v3740;

    // 0x18227ccd9: xor r11, rdi
    r11 = t18;

    // 0x18227ccdc: imul r11, rdi
    r11 = t19;

    // 0x18227cce0: mov rcx, r11
    rcx = v3873;

    // 0x18227cce3: shr rcx, 0x3c
    rcx = t20;

    // 0x18227cce7: mov rbx, r11
    rbx = v3873;

    // 0x18227ccea: shr rbx, 0x20
    rbx = t21;

    // 0x18227ccee: shr rbx, cl
    rbx = t22;

    // 0x18227ccfb: xor rcx, r9
    rcx = t23;

    // 0x18227ccfe: xor rbx, r11
    rbx = t24;

    // 0x18227cd01: imul rbx, rdi
    rbx = t25;

    // 0x18227cd05: xor rbx, rdx
    rbx = t26;

    // 0x18227cd19: xor rdi, rbx
    rdi = t27;

    // 0x18227cd1f: mov rax, qword ptr [rbp - 0x48]
    rax = v2849;

    // 0x18227cd25: or rdi, rcx
    rdi = t28;

    // 0x18227cd28: sete dil
    rdi = t29;

    // 0x18227cd36: xor rsi, r9
    rsi = t30;

    // 0x18227cd39: imul rsi, r9
    rsi = t31;

    // 0x18227cd3d: mov rcx, rsi
    rcx = v3978;

    // 0x18227cd40: shr rcx, 0x3c
    rcx = t32;

    // 0x18227cd44: mov r15, rsi
    r15 = v3978;

    // 0x18227cd47: shr r15, 0x20
    r15 = t33;

    // 0x18227cd4b: shr r15, cl
    r15 = t34;

    // 0x18227cd4e: xor r15, rsi
    r15 = t35;

    // 0x18227cd51: imul r15, r9
    r15 = t36;

    // 0x18227cd55: and dil, al
    rdi = t37;

    // 0x18227cd58: mov rsi, rax
    rsi = v3951;

    // 0x18227cd5b: xor r15, rdx
    r15 = t38;

    // 0x18227cd71: sete r9b
    r9 = t39;

    // 0x18227cd83: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3168;

    // 0x18227cd8e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3288;

    // 0x18227cd9f: or r9, rcx
    r9 = v4086;

    // 0x18227cda9: or rdx, qword ptr [rbp - 0x18]
    rdx = v4079;

    // 0x18227cdb8: or rdx, rax
    rdx = v4117;

    // 0x18227cdbb: or rdx, r9
    rdx = v4137;

    // 0x18227cdbe: or rdx, r14
    rdx = v4144;

    // 0x18227cdd2: imul rax, rdx
    rax = v4169;

    // 0x18227cdf2: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x18227cdfc: mov r14, qword ptr [r10 + 8]
    r14 = v2056;

    // 0x18227ce00: mov rax, qword ptr [r10 + 0x28]
    rax = v2055;

    // 0x18227ce0b: mov rax, qword ptr [r10 + 0x30]
    rax = v2049;

    // 0x18227ce16: mov rax, qword ptr [r10 + 0x38]
    rax = v2053;

    // 0x18227ce1e: mov rax, qword ptr [r10 + 0x68]
    rax = v2050;

    // 0x18227ce29: mov rax, qword ptr [r10 + 0x118]
    rax = v2058;

    // 0x18227ce37: mov rax, qword ptr [r10 + 0x160]
    rax = v2048;

    // 0x18227ce45: mov rax, qword ptr [r10 + 0x168]
    rax = v2051;

    // 0x18227ce53: mov r15, qword ptr [r10 + 0x190]
    r15 = v2652;

    // 0x18227ce5a: mov rax, qword ptr [rbp - 0x30]
    rax = v2805;

    // 0x18227ce5e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3089;

    // 0x18227ce70: mov rdx, r8
    rdx = v4312;

    // 0x18227ce7d: mov rcx, r8
    rcx = v4312;

    // 0x18227ce8e: or rcx, rdi
    rcx = v4327;

    // 0x18227ce9b: mov rdx, rax
    rdx = v4375;

    // 0x18227ceae: mov rdi, r8
    rdi = v4312;

    // 0x18227cec0: mov r11, rdi
    r11 = v4424;

    // 0x18227cec7: or r9, r11
    r9 = v4391;

    // 0x18227cef5: add rdi, r11
    rdi = v4495;

    // 0x18227cef8: add rcx, rdx
    rcx = v4366;

    // 0x18227cefb: sub rdi, rdx
    rdi = v4510;

    // 0x18227cefe: sub rax, rdx
    rax = v4375;

    // 0x18227cf05: add rcx, rdi
    rcx = v4518;

    // 0x18227cf08: sub rax, rdi
    rax = v4534;

    // 0x18227cf15: mov r10, qword ptr [rbp - 0x40]
    r10 = v2818;

    // 0x18227cf4d: add rdi, r8
    rdi = v4610;

    // 0x18227cf50: mov r12, rsi
    r12 = v4025;

    // 0x18227cf78: mov rdi, rcx
    rdi = v4649;

    // 0x18227cf9d: mov rax, r8
    rax = v4707;

    // 0x18227cfa7: sub rax, r14
    rax = t40;

    // 0x18227cfaa: mov rsi, qword ptr [rbp - 8]
    rsi = v3071;

    // 0x18227cfc7: add rcx, rdx
    rcx = v4742;

    // 0x18227cfdb: mov rcx, r8
    rcx = v4707;

    // 0x18227cfe1: mov rdx, rcx
    rdx = v4791;

    // 0x18227cff4: mov rdx, rax
    rdx = v4811;

    // 0x18227cff7: mov r11, qword ptr [rbp - 0x10]
    r11 = v2909;

    // 0x18227d00f: sub r8, rdx
    r8 = v4836;

    // 0x18227d01f: sub rax, rdx
    rax = v4811;

    // 0x18227d02c: add rdi, rdx
    rdi = v4870;

    // 0x18227d033: sub rax, r9
    rax = v4862;

    // 0x18227d036: add rdi, r9
    rdi = v4889;

    // 0x18227d03d: add rdi, rax
    rdi = v4909;

    // 0x18227d04d: sub rax, qword ptr [rbp - 0x78]
    rax = t41;

    // 0x18227d05b: add rdx, rax
    rdx = t42;

    // 0x18227d090: add r14, rax
    r14 = v4969;

    // 0x18227d0c4: sub rax, rdx
    rax = v5055;

    // 0x18227d0d7: add r14, rdx
    r14 = v5081;

    // 0x18227d0de: add r14, r9
    r14 = v5089;

    // 0x18227d0ee: mov r9, qword ptr [rbp - 0x80]
    r9 = v3405;

    // 0x18227d102: mov r9, rax
    r9 = v5130;

    // 0x18227d109: mov r15, r11
    r15 = v4821;

    // 0x18227d11c: sub r11, r9
    r11 = v5155;

    // 0x18227d12c: sub rax, r9
    rax = v5130;

    // 0x18227d12f: add r9, rdx
    r9 = v5111;

    // 0x18227d136: sub rax, rbx
    rax = v5181;

    // 0x18227d139: add r9, rbx
    r9 = v5189;

    // 0x18227d14d: add r11, rax
    r11 = v5219;

    // 0x18227d157: mov r8, qword ptr [rbp - 0x20]
    r8 = v4241;

    // 0x18227d15b: sub rax, r8
    rax = t43;

    // 0x18227d170: mov rsi, r10
    rsi = v4564;

    // 0x18227d176: sub rax, r9
    rax = t44;

    // 0x18227d179: mov rdx, rax
    rdx = v5277;

    // 0x18227d186: add rax, rdx
    rax = t45;

    // 0x18227d189: mov rdx, rax
    rdx = v5289;

    // 0x18227d1a0: sub r10, rdx
    r10 = v5312;

    // 0x18227d1b0: sub rax, rdx
    rax = v5289;

    // 0x18227d1b3: add r9, r8
    r9 = t46;

    // 0x18227d1b6: add r9, rdx
    r9 = v5346;

    // 0x18227d1bd: sub rax, rbx
    rax = v5338;

    // 0x18227d1c0: add r9, rbx
    r9 = v5354;

    // 0x18227d1c7: add r9, rax
    r9 = v5374;

    // 0x18227d1e7: mov r15, qword ptr [rbp - 0x30]
    r15 = v4948;

    // 0x18227d1ef: or r13, qword ptr [rbp - 0x18]
    r13 = v2879;

    // 0x18227d1f3: imul rax, r13
    rax = v5413;

    // 0x18227d225: add r8, rsi
    r8 = v5485;

    // 0x18227d232: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3740;

    // 0x18227d239: mov r10, rdx
    r10 = v5503;

    // 0x18227d23c: xor r10, rax
    r10 = t47;

    // 0x18227d23f: imul r10, rax
    r10 = t48;

    // 0x18227d243: mov rcx, r10
    rcx = v5514;

    // 0x18227d246: shr rcx, 0x3c
    rcx = t49;

    // 0x18227d24a: mov rsi, r10
    rsi = v5514;

    // 0x18227d24d: shr rsi, 0x20
    rsi = t50;

    // 0x18227d251: shr rsi, cl
    rsi = t51;

    // 0x18227d254: xor rsi, r10
    rsi = t52;

    // 0x18227d261: mov r13, rdx
    r13 = v5503;

    // 0x18227d264: mov r10, rdx
    r10 = v5503;

    // 0x18227d267: xor r13, rbx
    r13 = t53;

    // 0x18227d26a: imul r13, rbx
    r13 = t54;

    // 0x18227d26e: mov rcx, r13
    rcx = v5563;

    // 0x18227d271: shr rcx, 0x3c
    rcx = t55;

    // 0x18227d275: mov rdx, r13
    rdx = v5563;

    // 0x18227d278: shr rdx, 0x20
    rdx = t56;

    // 0x18227d27c: shr rdx, cl
    rdx = t57;

    // 0x18227d27f: imul rsi, rax
    rsi = t58;

    // 0x18227d283: xor rdx, r13
    rdx = t59;

    // 0x18227d286: imul rdx, rbx
    rdx = t60;

    // 0x18227d294: mov r13, r10
    r13 = v5554;

    // 0x18227d297: xor r13, rax
    r13 = t61;

    // 0x18227d29a: imul r13, rax
    r13 = t62;

    // 0x18227d29e: mov rcx, r13
    rcx = v5618;

    // 0x18227d2a1: shr rcx, 0x3c
    rcx = t63;

    // 0x18227d2a5: mov rbx, r13
    rbx = v5618;

    // 0x18227d2a8: shr rbx, 0x20
    rbx = t64;

    // 0x18227d2ac: shr rbx, cl
    rbx = t65;

    // 0x18227d2af: xor rbx, r13
    rbx = t66;

    // 0x18227d2b2: imul rbx, rax
    rbx = t67;

    // 0x18227d2c0: add rax, qword ptr [rbp - 0x78]
    rax = t68;

    // 0x18227d2cb: add r15, rax
    r15 = v5660;

    // 0x18227d2ce: xor rdx, rsi
    rdx = t69;

    // 0x18227d2df: add r13, rdx
    r13 = t70;

    // 0x18227d2e2: xor rbx, rsi
    rbx = t71;

    // 0x18227d2f1: xor rdx, rbx
    rdx = t72;

    // 0x18227d2f4: setne al
    rax = t73;

    // 0x18227d307: mov rax, r10
    rax = v5554;

    // 0x18227d30a: xor rax, rbx
    rax = t74;

    // 0x18227d30d: imul rax, rbx
    rax = t75;

    // 0x18227d311: mov rcx, rax
    rcx = v5758;

    // 0x18227d314: shr rcx, 0x3c
    rcx = t76;

    // 0x18227d318: mov r12, rax
    r12 = v5758;

    // 0x18227d31b: shr r12, 0x20
    r12 = t77;

    // 0x18227d31f: shr r12, cl
    r12 = t78;

    // 0x18227d330: xor r12, rax
    r12 = t79;

    // 0x18227d333: imul r12, rbx
    r12 = t80;

    // 0x18227d337: xor r12, rsi
    r12 = t81;

    // 0x18227d346: xor rax, r12
    rax = t82;

    // 0x18227d349: setne bl
    rbx = t83;

    // 0x18227d34e: or rax, rdx
    rax = t84;

    // 0x18227d351: sete dil
    rdi = t85;

    // 0x18227d35f: mov rdx, r10
    rdx = v5554;

    // 0x18227d362: xor rdx, rax
    rdx = t86;

    // 0x18227d365: imul rdx, rax
    rdx = t87;

    // 0x18227d369: mov rcx, rdx
    rcx = v5863;

    // 0x18227d36c: shr rcx, 0x3c
    rcx = t88;

    // 0x18227d370: mov r15, rdx
    r15 = v5863;

    // 0x18227d373: shr r15, 0x20
    r15 = t89;

    // 0x18227d377: shr r15, cl
    r15 = t90;

    // 0x18227d388: xor r15, rdx
    r15 = t91;

    // 0x18227d38b: imul r15, rax
    r15 = t92;

    // 0x18227d38f: xor r15, rsi
    r15 = t93;

    // 0x18227d3a2: setne r11b
    r11 = t94;

    // 0x18227d3ab: sete al
    rax = t95;

    // 0x18227d3ae: and eax, edi
    rax = t96;

    // 0x18227d3b7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3270;

    // 0x18227d3bf: imul r13, rax
    r13 = t97;

    // 0x18227d3c3: mov rax, qword ptr [rbp - 0x40]
    rax = v2818;

    // 0x18227d3c7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2909;

    // 0x18227d3db: sub rsi, r13
    rsi = t98;

    // 0x18227d3e9: mov rax, qword ptr [rbp - 8]
    rax = v5251;

    // 0x18227d3ed: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4241;

    // 0x18227d3f1: mov rax, qword ptr [rax + rdx]
    rax = v4761;

    // 0x18227d423: mov r14, rax
    r14 = v6061;

    // 0x18227d434: mov r8, qword ptr [rbp - 0x138]
    r8 = v2803;

    // 0x18227d43b: mov rdx, r8
    rdx = v6083;

    // 0x18227d445: mov rcx, rdx
    rcx = v6094;

    // 0x18227d44c: mov r9, rdx
    r9 = v6094;

    // 0x18227d465: add rsi, r13
    rsi = v5974;

    // 0x18227d468: mov rcx, r9
    rcx = v6134;

    // 0x18227d46b: sub rcx, rsi
    rcx = t99;

    // 0x18227d478: add rax, rcx
    rax = t100;

    // 0x18227d489: mov r9, qword ptr [rbp - 0x80]
    r9 = v3405;

    // 0x18227d48d: xor r9, rdx
    r9 = v6184;

    // 0x18227d494: mov rcx, r9
    rcx = v6195;

    // 0x18227d49b: mov r13, r9
    r13 = v6195;

    // 0x18227d4a5: add rax, rsi
    rax = v6152;

    // 0x18227d4c0: sub rsi, rax
    rsi = t101;

    // 0x18227d4c3: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4124;

    // 0x18227d4ce: sub r13, rax
    r13 = t102;

    // 0x18227d4d1: sub r13, rsi
    r13 = v6266;

    // 0x18227d4de: xor r10, rdx
    r10 = t103;

    // 0x18227d4e1: imul r10, rdx
    r10 = t104;

    // 0x18227d4e5: mov rcx, r10
    rcx = v6291;

    // 0x18227d4e8: shr rcx, 0x3c
    rcx = t105;

    // 0x18227d4ec: mov r14, r10
    r14 = v6291;

    // 0x18227d4ef: shr r14, 0x20
    r14 = t106;

    // 0x18227d4f3: shr r14, cl
    r14 = t107;

    // 0x18227d500: add rcx, r13
    rcx = t108;

    // 0x18227d503: xor r14, r10
    r14 = t109;

    // 0x18227d506: imul r14, rdx
    r14 = t110;

    // 0x18227d50a: xor r14, qword ptr [rbp - 0x100]
    r14 = t111;

    // 0x18227d515: mov r12, qword ptr [rbp - 0x98]
    r12 = v3722;

    // 0x18227d524: add rdx, rax
    rdx = v6224;

    // 0x18227d527: sub r14, rax
    r14 = t112;

    // 0x18227d52a: sub r14, rsi
    r14 = v6375;

    // 0x18227d52d: sub r14, rcx
    r14 = v6383;

    // 0x18227d53a: sub rax, rdx
    rax = t113;

    // 0x18227d545: sub r14, rax
    r14 = v6391;

    // 0x18227d552: add rcx, r14
    rcx = t114;

    // 0x18227d555: add rdx, qword ptr [rbp - 0xb8]
    rdx = t115;

    // 0x18227d55c: add rdx, rax
    rdx = v6431;

    // 0x18227d569: add rax, rdx
    rax = t116;

    // 0x18227d574: add rax, rcx
    rax = v6449;

    // 0x18227d577: mov rsi, rax
    rsi = v6461;

    // 0x18227d588: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4151;

    // 0x18227d58f: imul rax, rdx
    rax = v6482;

    // 0x18227d5a0: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v4213;

    // 0x18227d5a8: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x18227d5b3: mov rsi, rax
    rsi = v6504;

    // 0x18227d5c0: imul rax, rdx
    rax = v6530;

    // 0x18227d5d1: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v4215;

    // 0x18227d5dd: mov r14, rsi
    r14 = v6528;

    // 0x18227d5e0: or ebx, dword ptr [rbp - 0x8c]
    rbx = t117;

    // 0x18227d5e6: mov r10, qword ptr [rbp - 0x40]
    r10 = v5982;

    // 0x18227d5ea: or r11d, r10d
    r11 = t118;

    // 0x18227d5ed: or ebx, r11d
    rbx = t119;

    // 0x18227d5f0: mov rax, qword ptr [rbp - 0x38]
    rax = v3168;

    // 0x18227d5fa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3288;

    // 0x18227d606: and eax, ebx
    rax = t120;

    // 0x18227d608: mov rcx, r8
    rcx = v6083;

    // 0x18227d60b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4228;

    // 0x18227d612: sub rcx, rdx
    rcx = t121;

    // 0x18227d615: or rax, r9
    rax = v6617;

    // 0x18227d618: mov rsi, r9
    rsi = v6260;

    // 0x18227d61b: mov r8, qword ptr [rbp - 0x110]
    r8 = v4099;

    // 0x18227d622: or rax, r8
    rax = v6636;

    // 0x18227d625: or rax, r12
    rax = v6647;

    // 0x18227d628: imul rax, rcx
    rax = t122;

    // 0x18227d62c: add rax, rdx
    rax = t123;

    // 0x18227d63d: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4254;

    // 0x18227d644: imul r11, rdx
    r11 = t124;

    // 0x18227d648: sub rdx, r15
    rdx = v6686;

    // 0x18227d64b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5947;

    // 0x18227d652: imul rdx, r9
    rdx = t125;

    // 0x18227d656: add r15, rdx
    r15 = v6702;

    // 0x18227d659: mov r14, qword ptr [rbp - 0x120]
    r14 = v4267;

    // 0x18227d660: sub r14, r15
    r14 = t126;

    // 0x18227d663: mov rax, r14
    rax = v6716;

    // 0x18227d66a: sub r11, r15
    r11 = t127;

    // 0x18227d66d: sub r11, rax
    r11 = v6730;

    // 0x18227d670: mov rcx, qword ptr [rbp - 8]
    rcx = v6061;

    // 0x18227d678: add r11, rax
    r11 = v6726;

    // 0x18227d685: imul r12, r9
    r12 = t128;

    // 0x18227d693: add rax, r12
    rax = t129;

    // 0x18227d69e: sub r12, rax
    r12 = v6762;

    // 0x18227d6ab: add rax, r12
    rax = t130;

    // 0x18227d6b6: sub r12, rax
    r12 = v6791;

    // 0x18227d6c3: add rax, r12
    rax = t131;

    // 0x18227d6c6: mov rcx, rsi
    rcx = v6643;

    // 0x18227d6d1: sub r12, rax
    r12 = v6824;

    // 0x18227d6de: add rbx, r12
    rbx = t132;

    // 0x18227d6e1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3722;

    // 0x18227d6ec: or rsi, rcx
    rsi = v6842;

    // 0x18227d6ef: add r15, r11
    r15 = v6706;

    // 0x18227d6f2: add rdx, r11
    rdx = v6702;

    // 0x18227d6f5: sub r14, r11
    r14 = v6716;

    // 0x18227d6f8: neg rdx
    rdx = t133;

    // 0x18227d6ff: add r15, rdx
    r15 = v6890;

    // 0x18227d702: sub r14, rdx
    r14 = v6906;

    // 0x18227d709: add r14, r15
    r14 = v6926;

    // 0x18227d70c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2673;

    // 0x18227d714: mov rax, qword ptr [rbp - 0x158]
    rax = v4185;

    // 0x18227d72c: mov r11, rdx
    r11 = v6980;

    // 0x18227d72f: mov r15, qword ptr [rbp - 0x78]
    r15 = v3115;

    // 0x18227d733: sub r11, r15
    r11 = t134;

    // 0x18227d736: mov rax, qword ptr [rbp - 0x150]
    rax = v4280;

    // 0x18227d73d: lea r14, [r11 + rax]
    r14 = t135;

    // 0x18227d741: mov rcx, r9
    rcx = v6700;

    // 0x18227d744: imul r14, r9
    r14 = t136;

    // 0x18227d748: add r15, r14
    r15 = t137;

    // 0x18227d74b: mov r13, qword ptr [rbp - 0x50]
    r13 = v6044;

    // 0x18227d74f: sub r13, r15
    r13 = t138;

    // 0x18227d752: add r13, rdx
    r13 = t139;

    // 0x18227d75f: imul rdx, rax
    rdx = t140;

    // 0x18227d763: add rdx, r11
    rdx = t141;

    // 0x18227d766: sub rdx, r14
    rdx = t142;

    // 0x18227d769: mov rax, qword ptr [rbp - 0x30]
    rax = v4948;

    // 0x18227d76d: sub rax, r14
    rax = t143;

    // 0x18227d770: add r14, qword ptr [rbp - 0xe8]
    r14 = t144;

    // 0x18227d777: mov r11, r13
    r11 = v7022;

    // 0x18227d77e: sub rdx, r11
    rdx = v7044;

    // 0x18227d781: sub rax, r11
    rax = v7054;

    // 0x18227d784: sub r13, r11
    r13 = v7022;

    // 0x18227d787: add r14, r11
    r14 = v7062;

    // 0x18227d78a: mov r9, qword ptr [rbp - 8]
    r9 = v6061;

    // 0x18227d792: sub rax, rdx
    rax = v7084;

    // 0x18227d795: sub r13, rdx
    r13 = v7092;

    // 0x18227d798: add r14, rdx
    r14 = v7100;

    // 0x18227d79f: sub r13, rax
    r13 = v7122;

    // 0x18227d7a2: add r14, rax
    r14 = v7130;

    // 0x18227d7a5: mov r15, r8
    r15 = v6645;

    // 0x18227d7ac: add r14, r13
    r14 = v7150;

    // 0x18227d7b6: mov r13, rdi
    r13 = v6954;

    // 0x18227d7b9: mov r8, qword ptr [rbp - 0x160]
    r8 = v4293;

    // 0x18227d7c0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6025;

    // 0x18227d7c4: sub r8, rdi
    r8 = t145;

    // 0x18227d7c7: mov rdx, r8
    rdx = v7189;

    // 0x18227d7ca: imul rdx, rcx
    rdx = t146;

    // 0x18227d7ce: mov rax, rcx
    rax = v6998;

    // 0x18227d7d1: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4215;

    // 0x18227d7d8: sub r14, rdi
    r14 = t147;

    // 0x18227d7db: add rdi, rdx
    rdi = t148;

    // 0x18227d7de: sub r14, rdx
    r14 = t149;

    // 0x18227d7e1: mov r11, r14
    r11 = v7223;

    // 0x18227d7e8: add rdx, r11
    rdx = v7199;

    // 0x18227d7eb: sub r8, rdx
    r8 = t150;

    // 0x18227d7f2: add r11, r8
    r11 = v7253;

    // 0x18227d7f5: add r8, rdx
    r8 = v7237;

    // 0x18227d7f8: add rdi, r11
    rdi = v7215;

    // 0x18227d7fb: sub r14, r11
    r14 = v7223;

    // 0x18227d7fe: neg r8
    r8 = t151;

    // 0x18227d805: add rdi, r8
    rdi = v7273;

    // 0x18227d808: sub r14, r8
    r14 = v7281;

    // 0x18227d80f: mov r8, r15
    r8 = v7158;

    // 0x18227d812: add r14, rdi
    r14 = v7301;

    // 0x18227d826: mov rdi, rcx
    rdi = v6998;

    // 0x18227d829: imul rdx, rax
    rdx = t152;

    // 0x18227d82d: or rdi, r10
    rdi = v7344;

    // 0x18227d83a: mov r14, qword ptr [rbp - 0x80]
    r14 = v3405;

    // 0x18227d842: mov rax, qword ptr [rbp - 0x140]
    rax = v4649;

    // 0x18227d859: imul rdi, r14
    rdi = t153;

    // 0x18227d85d: sub r11, rdi
    r11 = t154;

    // 0x18227d860: sub r11, rax
    r11 = t155;

    // 0x18227d863: add r11, r15
    r11 = t156;

    // 0x18227d86a: mov rax, qword ptr [rbp - 0x148]
    rax = v4688;

    // 0x18227d871: sub rax, r11
    rax = v7417;

    // 0x18227d874: sub rax, rdi
    rax = t157;

    // 0x18227d87b: sub r14, r11
    r14 = v7377;

    // 0x18227d87e: sub r14, rdi
    r14 = t158;

    // 0x18227d881: sub r14, rax
    r14 = v7447;

    // 0x18227d888: add rdi, qword ptr [rbp - 0x68]
    rdi = t159;

    // 0x18227d88c: add rdi, r11
    rdi = v7467;

    // 0x18227d88f: add rdi, rax
    rdi = v7475;

    // 0x18227d892: add rdi, r14
    rdi = v7483;

    // 0x18227d89c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5687;

    // 0x18227d8a0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6134;

    // 0x18227d8a4: sub rsi, rcx
    rsi = t160;

    // 0x18227d8b1: add rax, rsi
    rax = t161;

    // 0x18227d8b8: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6341;

    // 0x18227d8bc: sub rsi, rcx
    rsi = t162;

    // 0x18227d8bf: sub rsi, rax
    rsi = v7538;

    // 0x18227d8cc: add rdi, rsi
    rdi = t163;

    // 0x18227d8cf: add rcx, qword ptr [rbp - 0xb8]
    rcx = t164;

    // 0x18227d8d6: add rcx, rax
    rcx = v7564;

    // 0x18227d8e3: add rax, rcx
    rax = t165;

    // 0x18227d8e6: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4050;

    // 0x18227d8f1: add rax, rdi
    rax = v7582;

    // 0x18227d8fb: sub r12, rbx
    r12 = v6859;

    // 0x18227d908: add rax, r12
    rax = t166;

    // 0x18227d913: sub r12, rax
    r12 = v7615;

    // 0x18227d920: add rdi, r12
    rdi = t167;

    // 0x18227d927: add rdx, qword ptr [rbp - 0xa0]
    rdx = t168;

    // 0x18227d92e: add rdx, qword ptr [rbp - 0x18]
    rdx = v7659;

    // 0x18227d932: add rdx, qword ptr [rbp - 0x38]
    rdx = v7667;

    // 0x18227d936: add rdx, qword ptr [rbp - 0x28]
    rdx = v7675;

    // 0x18227d93a: add rdx, rbx
    rdx = v7683;

    // 0x18227d93d: add rdx, rax
    rdx = v7691;

    // 0x18227d940: add rdx, rdi
    rdx = v7699;

    // 0x18227d94d: add rax, rdx
    rax = t169;

    // 0x18227d950: add rax, qword ptr [rbp - 0x60]
    rax = t170;

    // 0x18227d954: mov r12, r13
    r12 = v7183;

    // 0x18227d95e: pop rbp
    rbp = v2057;

    // 0x182220ebf: mov rsp, r12
    rsp = v7733;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6500;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v6546;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6665;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6946;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a29b: mov r11, qword ptr [rsp + 0x118]
    r11 = v6967;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7164;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7323;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7491;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7815;

    // 0x18005c632: mov rsi, rdx
    rsi = v7769;

    // 0x18005c635: imul rsi, r11
    rsi = t171;

    // 0x18005c639: mov rax, rsi
    rax = v7881;

    // 0x18005c63c: shr rax, 0x20
    rax = t172;

    // 0x18005c640: mov rcx, rsi
    rcx = v7881;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t173;

    // 0x18005c647: shr rax, cl
    rax = t174;

    // 0x18005c64a: xor rax, rsi
    rax = t175;

    // 0x18005c64d: imul rax, r11
    rax = t176;

    // 0x18005c651: xor rax, rdx
    rax = t177;

    // 0x18005c65e: imul rdx, rax
    rdx = t178;

    // 0x18005c66c: xor rcx, rdx
    rcx = t179;

    // 0x18005c67e: imul rax, rdx
    rax = t180;

    // 0x18005c68c: xor rsi, rax
    rsi = t181;

    // 0x18005c68f: mov r11, rcx
    r11 = v7936;

    // 0x18005c697: mov rax, r11
    rax = v7966;

    // 0x18005c69a: mul r10
    rax = t182;
    rdx = t183;

    // 0x18005c69d: div r8
    rax = t184;
    rdx = t185;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t193;
    *(uint8_t*)0x7fff001fee6e = t194;
    *(uint8_t*)0x7fff001fee6d = t195;
    *(uint8_t*)0x7fff001fee6c = t196;
    *(uint8_t*)0x7fff001fee6b = t197;
    *(uint8_t*)0x7fff001fee6a = t198;
    *(uint8_t*)0x7fff001fee69 = t199;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t207;
    *(uint8_t*)0x7fff001fee7e = t208;
    *(uint8_t*)0x7fff001fee7d = t209;
    *(uint8_t*)0x7fff001fee7c = t210;
    *(uint8_t*)0x7fff001fee7b = t211;
    *(uint8_t*)0x7fff001fee7a = t212;
    *(uint8_t*)0x7fff001fee79 = t213;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t221;
    *(uint8_t*)0x7fff001feeae = t222;
    *(uint8_t*)0x7fff001feead = t223;
    *(uint8_t*)0x7fff001feeac = t224;
    *(uint8_t*)0x7fff001feeab = t225;
    *(uint8_t*)0x7fff001feeaa = t226;
    *(uint8_t*)0x7fff001feea9 = t227;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t228;
    *(uint8_t*)0x7fff001fef1e = t229;
    *(uint8_t*)0x7fff001fef1d = t230;
    *(uint8_t*)0x7fff001fef1c = t231;
    *(uint8_t*)0x7fff001fef1b = t232;
    *(uint8_t*)0x7fff001fef1a = t233;
    *(uint8_t*)0x7fff001fef19 = t234;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t235;
    *(uint8_t*)0x7fff001fef5e = t236;
    *(uint8_t*)0x7fff001fef5d = t237;
    *(uint8_t*)0x7fff001fef5c = t238;
    *(uint8_t*)0x7fff001fef5b = t239;
    *(uint8_t*)0x7fff001fef5a = t240;
    *(uint8_t*)0x7fff001fef59 = t241;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t242;
    *(uint8_t*)0x7fff001fef76 = t243;
    *(uint8_t*)0x7fff001fef75 = t244;
    *(uint8_t*)0x7fff001fef74 = t245;
    *(uint8_t*)0x7fff001fef73 = t246;
    *(uint8_t*)0x7fff001fef72 = t247;
    *(uint8_t*)0x7fff001fef71 = t248;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t249;
    *(uint8_t*)0x7fff001fefa6 = t250;
    *(uint8_t*)0x7fff001fefa5 = t251;
    *(uint8_t*)0x7fff001fefa4 = t252;
    *(uint8_t*)0x7fff001fefa3 = t253;
    *(uint8_t*)0x7fff001fefa2 = t254;
    *(uint8_t*)0x7fff001fefa1 = t255;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t256;
    *(uint8_t*)0x7fff001fefae = t257;
    *(uint8_t*)0x7fff001fefad = t258;
    *(uint8_t*)0x7fff001fefac = t259;
    *(uint8_t*)0x7fff001fefab = t260;
    *(uint8_t*)0x7fff001fefaa = t261;
    *(uint8_t*)0x7fff001fefa9 = t262;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182225089: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822f1180: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822f1191: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18227c95a: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18227c965: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x18227c973: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t263;
    *(uint8_t*)0x7fff001fee06 = t264;
    *(uint8_t*)0x7fff001fee05 = t265;
    *(uint8_t*)0x7fff001fee04 = t266;
    *(uint8_t*)0x7fff001fee03 = t267;
    *(uint8_t*)0x7fff001fee02 = t268;
    *(uint8_t*)0x7fff001fee01 = t269;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x18227c999: cmp r12, rax
    *(bytes<0>*)<sym> = 0x603e3e8378472310;

    // 0x18227c9a0: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2849;

    // 0x18227c9b0: cmp r12, rax
    *(bytes<0>*)<sym> = 0xecea8b6457678e8b;

    // 0x18227c9b6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2879;

    // 0x18227c9c6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xecea8b6457678e8c;

    // 0x18227c9cf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2909;

    // 0x18227c9e0: cmp r12, rax
    *(bytes<0>*)<sym> = 0x687696f4a7053db2;

    // 0x18227c9f4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x687696f4a7053db1;

    // 0x18227ca59: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3071;

    // 0x18227ca61: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3089;

    // 0x18227ca7d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t270;
    *(uint8_t*)0x7fff001fedbe = t271;
    *(uint8_t*)0x7fff001fedbd = t272;
    *(uint8_t*)0x7fff001fedbc = t273;
    *(uint8_t*)0x7fff001fedbb = t274;
    *(uint8_t*)0x7fff001fedba = t275;
    *(uint8_t*)0x7fff001fedb9 = t276;
    *(uint64_t*)0x7fff001fedb8 = v3115;

    // 0x18227ca93: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3150;

    // 0x18227ca9a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3168;

    // 0x18227caa8: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v2803;

    // 0x18227cad4: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3049;

    // 0x18227cae7: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3270;

    // 0x18227caee: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3288;

    // 0x18227cb30: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x8d;
    *(uint8_t*)0x7fff001fed06 = 0x14;
    *(uint8_t*)0x7fff001fed05 = 0x5e;
    *(uint8_t*)0x7fff001fed04 = 0xd4;
    *(uint8_t*)0x7fff001fed03 = 0x5e;
    *(uint8_t*)0x7fff001fed02 = 0xd1;
    *(uint8_t*)0x7fff001fed01 = 0xfd;
    *(uint64_t*)0x7fff001fed00 = v3368;

    // 0x18227cb3a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3386;

    // 0x18227cbc0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3405;

    // 0x18227cbe9: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x2f;
    *(uint8_t*)0x7fff001fed0e = 0xdf;
    *(uint8_t*)0x7fff001fed0d = 0xd7;
    *(uint8_t*)0x7fff001fed0c = 0x83;
    *(uint8_t*)0x7fff001fed0b = 0xf6;
    *(uint8_t*)0x7fff001fed0a = 0x89;
    *(uint8_t*)0x7fff001fed09 = 0x43;
    *(uint64_t*)0x7fff001fed08 = v3501;

    // 0x18227cc00: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x18227cc49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfdb3e5f37bcfb71a;

    // 0x18227cc5c: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3722;

    // 0x18227ccd2: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t277;
    *(uint8_t*)0x7fff001fed5e = t278;
    *(uint8_t*)0x7fff001fed5d = t279;
    *(uint8_t*)0x7fff001fed5c = t280;
    *(uint8_t*)0x7fff001fed5b = t281;
    *(uint8_t*)0x7fff001fed5a = t282;
    *(uint8_t*)0x7fff001fed59 = t283;
    *(uint64_t*)0x7fff001fed58 = v3740;

    // 0x18227cd08: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t284;
    *(uint8_t*)0x7fff001fed36 = t285;
    *(uint8_t*)0x7fff001fed35 = t286;
    *(uint8_t*)0x7fff001fed34 = t287;
    *(uint8_t*)0x7fff001fed33 = t288;
    *(uint8_t*)0x7fff001fed32 = t289;
    *(uint8_t*)0x7fff001fed31 = t290;
    *(uint64_t*)0x7fff001fed30 = v3829;

    // 0x18227cd68: cmp r15, rcx
    *(bytes<0>*)<sym> = t291;

    // 0x18227cd7c: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4050;

    // 0x18227cd98: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4086;

    // 0x18227cda2: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4099;

    // 0x18227cdb1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4124;

    // 0x18227cdc1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4151;

    // 0x18227cdeb: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4185;

    // 0x18227cdf5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xdc;
    *(uint8_t*)0x7fff001fed7e = 0xf3;
    *(uint8_t*)0x7fff001fed7d = 0xf8;
    *(uint8_t*)0x7fff001fed7c = 0xa6;
    *(uint8_t*)0x7fff001fed7b = 0xa5;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xad;
    *(uint64_t*)0x7fff001fed78 = v4200;

    // 0x18227ce04: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t292;
    *(uint8_t*)0x7fff001fed86 = t293;
    *(uint8_t*)0x7fff001fed85 = t294;
    *(uint8_t*)0x7fff001fed84 = t295;
    *(uint8_t*)0x7fff001fed83 = t296;
    *(uint8_t*)0x7fff001fed82 = t297;
    *(uint8_t*)0x7fff001fed81 = t298;
    *(uint64_t*)0x7fff001fed80 = v4215;

    // 0x18227ce0f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t299;
    *(uint8_t*)0x7fff001fed2e = t300;
    *(uint8_t*)0x7fff001fed2d = t301;
    *(uint8_t*)0x7fff001fed2c = t302;
    *(uint8_t*)0x7fff001fed2b = t303;
    *(uint8_t*)0x7fff001fed2a = t304;
    *(uint8_t*)0x7fff001fed29 = t305;
    *(uint64_t*)0x7fff001fed28 = v4228;

    // 0x18227ce1a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t306;
    *(uint8_t*)0x7fff001fee16 = t307;
    *(uint8_t*)0x7fff001fee15 = t308;
    *(uint8_t*)0x7fff001fee14 = t309;
    *(uint8_t*)0x7fff001fee13 = t310;
    *(uint8_t*)0x7fff001fee12 = t311;
    *(uint8_t*)0x7fff001fee11 = t312;
    *(uint64_t*)0x7fff001fee10 = v4241;

    // 0x18227ce22: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t313;
    *(uint8_t*)0x7fff001fed1e = t314;
    *(uint8_t*)0x7fff001fed1d = t315;
    *(uint8_t*)0x7fff001fed1c = t316;
    *(uint8_t*)0x7fff001fed1b = t317;
    *(uint8_t*)0x7fff001fed1a = t318;
    *(uint8_t*)0x7fff001fed19 = t319;
    *(uint64_t*)0x7fff001fed18 = v4254;

    // 0x18227ce30: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t320;
    *(uint8_t*)0x7fff001fed16 = t321;
    *(uint8_t*)0x7fff001fed15 = t322;
    *(uint8_t*)0x7fff001fed14 = t323;
    *(uint8_t*)0x7fff001fed13 = t324;
    *(uint8_t*)0x7fff001fed12 = t325;
    *(uint8_t*)0x7fff001fed11 = t326;
    *(uint64_t*)0x7fff001fed10 = v4267;

    // 0x18227ce3e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t327;
    *(uint8_t*)0x7fff001fece6 = t328;
    *(uint8_t*)0x7fff001fece5 = t329;
    *(uint8_t*)0x7fff001fece4 = t330;
    *(uint8_t*)0x7fff001fece3 = t331;
    *(uint8_t*)0x7fff001fece2 = t332;
    *(uint8_t*)0x7fff001fece1 = t333;
    *(uint64_t*)0x7fff001fece0 = v4280;

    // 0x18227ce4c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t334;
    *(uint8_t*)0x7fff001fecd6 = t335;
    *(uint8_t*)0x7fff001fecd5 = t336;
    *(uint8_t*)0x7fff001fecd4 = t337;
    *(uint8_t*)0x7fff001fecd3 = t338;
    *(uint8_t*)0x7fff001fecd2 = t339;
    *(uint8_t*)0x7fff001fecd1 = t340;
    *(uint64_t*)0x7fff001fecd0 = v4293;

    // 0x18227ce84: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4327;

    // 0x18227ceb7: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18227ced1: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18227cf57: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3b;
    *(uint64_t*)0x18 = v4622;

    // 0x18227cf7b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xd9;
    *(uint8_t*)0x7fff001fecf6 = 0x21;
    *(uint8_t*)0x7fff001fecf5 = 0x9a;
    *(uint8_t*)0x7fff001fecf4 = 0x5e;
    *(uint8_t*)0x7fff001fecf3 = 0xed;
    *(uint8_t*)0x7fff001fecf2 = 0xec;
    *(uint8_t*)0x7fff001fecf1 = 0x57;
    *(uint64_t*)0x7fff001fecf0 = v4649;

    // 0x18227cf8f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x2e;
    *(uint8_t*)0x7fff001fecee = 0x15;
    *(uint8_t*)0x7fff001feced = 0x2b;
    *(uint8_t*)0x7fff001fecec = 0x20;
    *(uint8_t*)0x7fff001feceb = 0x3c;
    *(uint8_t*)0x7fff001fecea = 0x9f;
    *(uint8_t*)0x7fff001fece9 = 0x62;
    *(uint64_t*)0x7fff001fece8 = v4688;

    // 0x18227cfa0: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t341;
    *(uint8_t*)0x7fff001fed56 = t342;
    *(uint8_t*)0x7fff001fed55 = t343;
    *(uint8_t*)0x7fff001fed54 = t344;
    *(uint8_t*)0x7fff001fed53 = t345;
    *(uint8_t*)0x7fff001fed52 = t346;
    *(uint8_t*)0x7fff001fed51 = t347;
    *(uint64_t*)0x7fff001fed50 = v4213;

    // 0x18227cfc3: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x43;
    *(uint8_t*)0x7fff001fedce = 0x6;
    *(uint8_t*)0x7fff001fedcd = 0x50;
    *(uint8_t*)0x7fff001fedcc = 0x15;
    *(uint8_t*)0x7fff001fedcb = 0xe7;
    *(uint8_t*)0x7fff001fedca = 0x5e;
    *(uint8_t*)0x7fff001fedc9 = 0x13;
    *(uint64_t*)0x7fff001fedc8 = v4742;

    // 0x18227cfca: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x7 = 0x43;
    *(uint8_t*)0x6 = 0x6;
    *(uint8_t*)0x5 = 0x50;
    *(uint8_t*)0x4 = 0x15;
    *(uint8_t*)0x3 = 0xe7;
    *(uint8_t*)0x2 = 0x5e;
    *(uint8_t*)0x1 = 0x13;
    *(uint64_t*)0x0 = v4761;

    // 0x18227d025: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xbd;
    *(uint64_t*)0x7fff001fed90 = v4306;

    // 0x18227d05e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t348;
    *(uint8_t*)0x7fff001fee06 = t349;
    *(uint8_t*)0x7fff001fee05 = t350;
    *(uint8_t*)0x7fff001fee04 = t351;
    *(uint8_t*)0x7fff001fee03 = t352;
    *(uint8_t*)0x7fff001fee02 = t353;
    *(uint8_t*)0x7fff001fee01 = t354;
    *(uint64_t*)0x7fff001fee00 = v4948;

    // 0x18227d162: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5251;

    // 0x18227d2c4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t355;
    *(uint8_t*)0x7fff001fed4e = t356;
    *(uint8_t*)0x7fff001fed4d = t357;
    *(uint8_t*)0x7fff001fed4c = t358;
    *(uint8_t*)0x7fff001fed4b = t359;
    *(uint8_t*)0x7fff001fed4a = t360;
    *(uint8_t*)0x7fff001fed49 = t361;
    *(uint64_t*)0x7fff001fed48 = v5660;

    // 0x18227d2d1: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t362;
    *(uint8_t*)0x7fff001fedee = t363;
    *(uint8_t*)0x7fff001feded = t364;
    *(uint8_t*)0x7fff001fedec = t365;
    *(uint8_t*)0x7fff001fedeb = t366;
    *(uint8_t*)0x7fff001fedea = t367;
    *(uint8_t*)0x7fff001fede9 = t368;
    *(uint64_t*)0x7fff001fede8 = v5687;

    // 0x18227d2f7: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t369;
    *(uint32_t*)0x7fff001feda4 = t370;

    // 0x18227d32c: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x1821d3b97 = t371;
    *(uint8_t*)0x1821d3b96 = t372;
    *(uint8_t*)0x1821d3b95 = t373;
    *(uint8_t*)0x1821d3b94 = t374;
    *(uint8_t*)0x1821d3b93 = t375;
    *(uint8_t*)0x1821d3b92 = t376;
    *(uint8_t*)0x1821d3b91 = t377;
    *(uint64_t*)0x1821d3b90 = v5679;

    // 0x18227d384: mov qword ptr [rcx + r14], r11
    *(uint8_t*)0x1821d3b9f = 0x0;
    *(uint8_t*)0x1821d3b9e = 0x0;
    *(uint8_t*)0x1821d3b9d = 0x0;
    *(uint8_t*)0x1821d3b9c = 0x0;
    *(uint8_t*)0x1821d3b9b = 0x5b;
    *(uint8_t*)0x1821d3b9a = 0x34;
    *(uint8_t*)0x1821d3b99 = 0x3e;
    *(uint64_t*)0x1821d3b98 = v5231;

    // 0x18227d39f: cmp r15, rax
    *(bytes<0>*)<sym> = t378;

    // 0x18227d3ae: and eax, edi
    *(bytes<0>*)<sym> = t379;

    // 0x18227d3b0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t380;
    *(uint8_t*)0x7fff001fed66 = t381;
    *(uint8_t*)0x7fff001fed65 = t382;
    *(uint8_t*)0x7fff001fed64 = t383;
    *(uint8_t*)0x7fff001fed63 = t384;
    *(uint8_t*)0x7fff001fed62 = t385;
    *(uint8_t*)0x7fff001fed61 = t386;
    *(uint64_t*)0x7fff001fed60 = v5947;

    // 0x18227d3cd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5982;

    // 0x18227d3f5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x43;
    *(uint8_t*)0x7fff001fee16 = 0x6;
    *(uint8_t*)0x7fff001fee15 = 0x50;
    *(uint8_t*)0x7fff001fee14 = 0x15;
    *(uint8_t*)0x7fff001fee13 = 0xe7;
    *(uint8_t*)0x7fff001fee12 = 0x5e;
    *(uint8_t*)0x7fff001fee11 = 0x13;
    *(uint64_t*)0x7fff001fee10 = v6025;

    // 0x18227d415: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6044;

    // 0x18227d426: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6061;

    // 0x18227d461: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x31;
    *(uint8_t*)0x7fff001fee26 = 0x2b;
    *(uint8_t*)0x7fff001fee25 = 0x2e;
    *(uint8_t*)0x7fff001fee24 = 0x48;
    *(uint8_t*)0x7fff001fee23 = 0x37;
    *(uint8_t*)0x7fff001fee22 = 0xdc;
    *(uint8_t*)0x7fff001fee21 = 0xd8;
    *(uint64_t*)0x7fff001fee20 = v6134;

    // 0x18227d511: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t387;
    *(uint8_t*)0x7fff001fedde = t388;
    *(uint8_t*)0x7fff001feddd = t389;
    *(uint8_t*)0x7fff001feddc = t390;
    *(uint8_t*)0x7fff001feddb = t391;
    *(uint8_t*)0x7fff001fedda = t392;
    *(uint8_t*)0x7fff001fedd9 = t393;
    *(uint64_t*)0x7fff001fedd8 = v6341;

    // 0x18227d57a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t394;
    *(uint8_t*)0x7fff001fedd6 = t395;
    *(uint8_t*)0x7fff001fedd5 = t396;
    *(uint8_t*)0x7fff001fedd4 = t397;
    *(uint8_t*)0x7fff001fedd3 = t398;
    *(uint8_t*)0x7fff001fedd2 = t399;
    *(uint8_t*)0x7fff001fedd1 = t400;
    *(uint64_t*)0x7fff001fedd0 = v6461;

    // 0x18227d5ac: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t401;
    *(uint8_t*)0x7fff001fee46 = t402;
    *(uint8_t*)0x7fff001fee45 = t403;
    *(uint8_t*)0x7fff001fee44 = t404;
    *(uint8_t*)0x7fff001fee43 = t405;
    *(uint8_t*)0x7fff001fee42 = t406;
    *(uint8_t*)0x7fff001fee41 = t407;
    *(uint64_t*)0x7fff001fee40 = v6469;

    // 0x18227d5af: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
    *(uint64_t*)0x7fff001fee48 = v6500;

    // 0x18227d5d9: mov qword ptr [rsi + 0x28], rcx
    *(uint8_t*)0x7fff001fee6f = t415;
    *(uint8_t*)0x7fff001fee6e = t416;
    *(uint8_t*)0x7fff001fee6d = t417;
    *(uint8_t*)0x7fff001fee6c = t418;
    *(uint8_t*)0x7fff001fee6b = t419;
    *(uint8_t*)0x7fff001fee6a = t420;
    *(uint8_t*)0x7fff001fee69 = t421;
    *(uint64_t*)0x7fff001fee68 = v6546;

    // 0x18227d5e0: or ebx, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t422;

    // 0x18227d5ea: or r11d, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x18227d5ed: or ebx, r11d
    *(bytes<0>*)<sym> = t424;

    // 0x18227d606: and eax, ebx
    *(bytes<0>*)<sym> = t425;

    // 0x18227d62f: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t426;
    *(uint8_t*)0x7fff001fee76 = t427;
    *(uint8_t*)0x7fff001fee75 = t428;
    *(uint8_t*)0x7fff001fee74 = t429;
    *(uint8_t*)0x7fff001fee73 = t430;
    *(uint8_t*)0x7fff001fee72 = t431;
    *(uint8_t*)0x7fff001fee71 = t432;
    *(uint64_t*)0x7fff001fee70 = v6665;

    // 0x18227d69a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6776;

    // 0x18227d6b2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6809;

    // 0x18227d6cd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6844;

    // 0x18227d710: mov qword ptr [rdi + 0x68], r14
    *(uint8_t*)0x7fff001feeaf = t433;
    *(uint8_t*)0x7fff001feeae = t434;
    *(uint8_t*)0x7fff001feead = t435;
    *(uint8_t*)0x7fff001feeac = t436;
    *(uint8_t*)0x7fff001feeab = t437;
    *(uint8_t*)0x7fff001feeaa = t438;
    *(uint8_t*)0x7fff001feea9 = t439;
    *(uint64_t*)0x7fff001feea8 = v6946;

    // 0x18227d71b: mov qword ptr [rdi + 0x110], rax
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v6967;

    // 0x18227d7af: mov qword ptr [rdi + 0x160], r14
    *(uint8_t*)0x7fff001fefa7 = t440;
    *(uint8_t*)0x7fff001fefa6 = t441;
    *(uint8_t*)0x7fff001fefa5 = t442;
    *(uint8_t*)0x7fff001fefa4 = t443;
    *(uint8_t*)0x7fff001fefa3 = t444;
    *(uint8_t*)0x7fff001fefa2 = t445;
    *(uint8_t*)0x7fff001fefa1 = t446;
    *(uint64_t*)0x7fff001fefa0 = v7164;

    // 0x18227d815: mov qword ptr [r13 + 0x168], r14
    *(uint8_t*)0x7fff001fefaf = t447;
    *(uint8_t*)0x7fff001fefae = t448;
    *(uint8_t*)0x7fff001fefad = t449;
    *(uint8_t*)0x7fff001fefac = t450;
    *(uint8_t*)0x7fff001fefab = t451;
    *(uint8_t*)0x7fff001fefaa = t452;
    *(uint8_t*)0x7fff001fefa9 = t453;
    *(uint64_t*)0x7fff001fefa8 = v7323;

    // 0x18227d895: mov qword ptr [r13 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = t454;
    *(uint8_t*)0x7fff001fefce = t455;
    *(uint8_t*)0x7fff001fefcd = t456;
    *(uint8_t*)0x7fff001fefcc = t457;
    *(uint8_t*)0x7fff001fefcb = t458;
    *(uint8_t*)0x7fff001fefca = t459;
    *(uint8_t*)0x7fff001fefc9 = t460;
    *(uint64_t*)0x7fff001fefc8 = v7491;

    // 0x18227d8f4: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t461;
    *(uint8_t*)0x7fff001fefde = t462;
    *(uint8_t*)0x7fff001fefdd = t463;
    *(uint8_t*)0x7fff001fefdc = t464;
    *(uint8_t*)0x7fff001fefdb = t465;
    *(uint8_t*)0x7fff001fefda = t466;
    *(uint8_t*)0x7fff001fefd9 = t467;
    *(uint64_t*)0x7fff001fefd8 = v7596;

    // 0x182220ec2: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0xe;
    *(uint64_t*)0x7fff001fee38 = 0x182220ec7;

    // 0x182220ecf: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x182220ed4;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t468;
    *(uint8_t*)0x7fff001feff6 = t469;
    *(uint8_t*)0x7fff001feff5 = t470;
    *(uint8_t*)0x7fff001feff4 = t471;
    *(uint8_t*)0x7fff001feff3 = t472;
    *(uint8_t*)0x7fff001feff2 = t473;
    *(uint8_t*)0x7fff001feff1 = t474;
    *(uint64_t*)0x7fff001feff0 = v7805;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t475;
    *(uint8_t*)0x7fff001fefee = t476;
    *(uint8_t*)0x7fff001fefed = t477;
    *(uint8_t*)0x7fff001fefec = t478;
    *(uint8_t*)0x7fff001fefeb = t479;
    *(uint8_t*)0x7fff001fefea = t480;
    *(uint8_t*)0x7fff001fefe9 = t481;
    *(uint64_t*)0x7fff001fefe8 = v7795;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t482;
    *(uint8_t*)0x7fff001fefe6 = t483;
    *(uint8_t*)0x7fff001fefe5 = t484;
    *(uint8_t*)0x7fff001fefe4 = t485;
    *(uint8_t*)0x7fff001fefe3 = t486;
    *(uint8_t*)0x7fff001fefe2 = t487;
    *(uint8_t*)0x7fff001fefe1 = t488;
    *(uint64_t*)0x7fff001fefe0 = v7761;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7817;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t489;
```
