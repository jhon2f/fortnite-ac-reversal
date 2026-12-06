# Devirtualized pseudocode — chain driver_1404296de

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404296de` |
| seed | `0x4cfc3ec541049793` |
| insns_emulated | `4000` |
| expected_insns | `1910` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1798 |
| raw mem_writes | 5744 |
| stmts after lifting | 3640 |
| constant-only writes before fold | 2004 |
| constant-only writes after fold  | 2004 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 1238 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.81 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x698
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255a2
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2799)
    t3 = zext<?>(v2809)
    t4 = zext<?>(v2812)
    t5 = (v2820 >> 0x1b)
    t6 = zext<?>(v2840)
    t7 = zext<?>(v2843)
    t8 = zext<?>(v2870)
    t9 = zext<?>(v2873)
   t10 = zext<?>(v2897)
   t11 = (v2874 << 0x1b)
   t12 = (v2813 | v2905)
   t13 = (v2919 >> 0x36)
   t14 = zext<?>(v2956)
   t15 = concat(extract<63:16>(v2957), (extract<15:0>(v2932) + zext<?>(v2941)))
   t16 = zext<?>(v2979)
   t17 = (v2980 << 0x36)
   t18 = (v2912 & v2989)
   t19 = (v2991 | v2982)
   t20 = (v3248 - v3042)
   t21 = (v3487 - v3042)
   t22 = (v3502 - v3363)
   t23 = (v3363 + v3042)
   t24 = zext<?>(v3734)
   t25 = zext<?>(v3739)
   t26 = zext<?>(v3757)
   t27 = (v3758 << 0x1b)
   t28 = (v3740 | v3768)
   t29 = zext<?>(v3782)
   t30 = zext<?>(v3800)
   t31 = concat(extract<63:16>(v3801), (extract<15:0>(v2932) + zext<?>(v3794)))
   t32 = zext<?>(v3812)
   t33 = (v3813 << 0x36)
   t34 = (v3775 & v3822)
   t35 = (v3824 | v3815)
   t36 = (v3851 - v3831)
   t37 = (v3865 - v3831)
   t38 = (v3867 - v3861)
   t39 = (v3861 + v3831)
   t40 = zext<?>(v4779)
   t41 = zext<?>(v4784)
   t42 = zext<?>(v4802)
   t43 = zext<?>(v4805)
   t44 = (v4806 << 0x1b)
   t45 = (v4785 | v4816)
   t46 = zext<?>(v4830)
   t47 = zext<?>(v4848)
   t48 = concat(extract<63:16>(v4849), (extract<15:0>(v4846) + zext<?>(v4840)))
   t49 = zext<?>(v4862)
   t50 = (v4863 << 0x36)
   t51 = (v4823 & v4872)
   t52 = (v4874 - v4754)
   t53 = (v4881 + v4865)
   t54 = (v4897 + v4758)
   t55 = (v4913 - v4718)
   t56 = (v4938 + v4915)
   t57 = (v4945 - v4909)
   t58 = (v4961 + v4953)
   t59 = (v4909 + v4718)
   t60 = zext<?>(v5046)
   t61 = zext<?>(v5051)
   t62 = concat(0x0, ((v5068 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5076)
   t64 = (v5079 << 0x1b)
   t65 = (v5052 | v5081)
   t66 = concat(0x0, ((v5107 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v5111)
   t68 = zext<?>(v5119)
   t69 = (v5120 << 0x36)
   t70 = (v5088 & v5135)
   t71 = (v5137 | v5128)
   t72 = (v5151 - v4718)
   t73 = (v5161 - v5144)
   t74 = (v5813 - v5144)
   t75 = (v5153 + v5809)
   t76 = (v5815 - v5809)
   t77 = (v5841 + v5823)
   t78 = (v5861 + v4915)
   t79 = (v5868 - v5853)
   t80 = (v5884 + v5876)
   t81 = (v5937 - v5931)
   t82 = (v5963 + v5953)
   t83 = (v5853 + v5975)
   t84 = zext<?>(v6004)
   t85 = zext<?>(v6009)
   t86 = concat(0x0, ((v6026 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v6036)
   t88 = (v6039 << 0x1b)
   t89 = (v6010 | v6041)
   t90 = concat(0x0, ((v6067 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v6071)
   t92 = zext<?>(v6081)
   t93 = (v6082 << 0x36)
   t94 = (v6048 & v6097)
   t95 = (v6099 | v6090)
   t96 = (v6124 - v6106)
   t97 = (v6138 - v6106)
   t98 = (v6106 + v6134)
   t99 = (v6140 - v6134)
  t100 = zext<?>(v6282)
  t101 = zext<?>(v6287)
  t102 = zext<?>(v6305)
  t103 = zext<?>(v6308)
  t104 = (v6309 << 0x1b)
  t105 = (v6288 | v6319)
  t106 = zext<?>(v6333)
  t107 = zext<?>(v6355)
  t108 = concat(extract<63:16>(v6356), (extract<15:0>(v6353) + zext<?>(v6347)))
  t109 = zext<?>(v6367)
  t110 = (v6368 << 0x36)
  t111 = (v6326 & v6377)
  t112 = (v6379 | v6370)
  t113 = (v6393 - v6386)
  t114 = (v6409 - v6386)
  t115 = (v6386 + v6403)
  t116 = (v6411 - v6403)
  t117 = zext<?>(v6450)
  t118 = zext<?>(v6453)
  t119 = concat(0x0, ((v6470 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v6478)
  t121 = (v6483 << 0x1b)
  t122 = (v6454 | v6485)
  t123 = concat(0x0, ((v6511 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6515)
  t125 = zext<?>(v6523)
  t126 = (v6524 << 0x36)
  t127 = (v6492 & v6377)
  t128 = (v6543 | v6534)
  t129 = (v6557 - v6550)
  t130 = zext<?>(v6577)
  t131 = zext<?>(v6580)
  t132 = zext<?>(v6596)
  t133 = zext<?>(v6599)
  t134 = (v6600 << 0x1b)
  t135 = (v6581 | v6610)
  t136 = zext<?>(v6624)
  t137 = zext<?>(v6640)
  t138 = concat(extract<63:16>(v6641), (extract<15:0>(v6532) + zext<?>(v6634)))
  t139 = zext<?>(v6652)
  t140 = (v6653 << 0x36)
  t141 = (v6617 & v6541)
  t142 = (v6662 - v6669)
  t143 = (v6671 + v6655)
  t144 = (v7067 + v4915)
  t145 = (v7082 + v7074)
  t146 = (v7107 - v7007)
  t147 = zext<?>(v7513)
  t148 = zext<?>(v7520)
  t149 = zext<?>(v7530)
  t150 = zext<?>(v7538)
  t151 = zext<?>(v7541)
  t152 = zext<?>(v7549)
  t153 = zext<?>(v7558)
  t154 = zext<?>(v7561)
  t155 = zext<?>(v7570)
  t156 = concat(0x0, (((~(v7589) & ~(v7593)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, (((~(v7619) & ~(v7623)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v7627)
  t159 = zext<?>(v7630)
  t160 = (v7639 << 0x1b)
  t161 = (v7571 | v7641)
  t162 = zext<?>(v7665)
  t163 = zext<?>(v7687)
  t164 = zext<?>(v7704)
  t165 = zext<?>(v7712)
  t166 = concat(0x0, (((~(v7730) & ~(v7734)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7745)
  t168 = zext<?>(v7748)
  t169 = concat(0x0, ((v7755 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7759)
  t171 = zext<?>(v7767)
  t172 = concat(extract<63:16>(v7768), (extract<15:0>(v7767) - zext<?>(v7777)))
  t173 = zext<?>(v7791)
  t174 = (v7792 << 0x36)
  t175 = (v7648 & v7807)
  t176 = (v7809 | v7800)
  t177 = (v9816 ^ v9812)
  t178 = (v9818 * v9812)
  t179 = (v9829 >> 0x3c)
  t180 = (v9838 >> 0x20)
  t181 = (v9840 >> (zext<64>(extract<7:0>(v9831)) & 0x3f))
  t182 = (v9856 ^ v9854)
  t183 = (v9858 * v9854)
  t184 = (v9869 >> 0x3c)
  t185 = (v9878 >> 0x20)
  t186 = (v9880 >> (zext<64>(extract<7:0>(v9871)) & 0x3f))
  t187 = (v9847 ^ v9825)
  t188 = (v9894 * v9812)
  t189 = (v9887 ^ v9865)
  t190 = (v9905 * v9854)
  t191 = (v9912 ^ v9901)
  t192 = concat(0x0, ((v9996 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v10000)
  t194 = (v10010 ^ v10008)
  t195 = (v10012 * v10008)
  t196 = (v10023 >> 0x3c)
  t197 = (v10032 >> 0x20)
  t198 = (v10034 >> (zext<64>(extract<7:0>(v10025)) & 0x3f))
  t199 = (v10041 ^ v10019)
  t200 = (v10048 * v10008)
  t201 = (v10055 ^ v9901)
  t202 = concat(0x0, ((v10081 == 1) ? 0x1 : 0x0))
  t203 = (v10121 ^ v10119)
  t204 = (v10123 * v10119)
  t205 = (v10134 >> 0x3c)
  t206 = (v10143 >> 0x20)
  t207 = (v10145 >> (zext<64>(extract<7:0>(v10136)) & 0x3f))
  t208 = (v10152 ^ v10130)
  t209 = (v10191 * v10119)
  t210 = (v10198 ^ v9901)
  t211 = concat(0x0, ((v10224 == 1) ? 0x1 : 0x0))
  t212 = (v9814 ^ v10228)
  t213 = (v10230 * v10228)
  t214 = (v10241 >> 0x3c)
  t215 = (v10250 >> 0x20)
  t216 = (v10252 >> (zext<64>(extract<7:0>(v10243)) & 0x3f))
  t217 = zext<?>(v10266)
  t218 = zext<?>(v10274)
  t219 = (v10259 ^ v10237)
  t220 = (v10282 * v10228)
  t221 = (v10289 ^ v9901)
  t222 = (v10300 - v8617)
  t223 = (v10356 - v9970)
  t224 = (v10372 + v10364)
  t225 = (v10374 * v10275)
  t226 = (v10400 + v10408)
  t227 = (v10788 - v10795)
  t228 = (v10797 + v10779)
  t229 = -(v10795)
  t230 = (v10913 + v10937)
  t231 = -(v10937)
  t232 = (v10953 * v10412)
  t233 = (v10961 + v10945)
  t234 = zext<?>(v10975)
  t235 = zext<?>(v10978)
  t236 = zext<?>(v10996)
  t237 = zext<?>(v11005)
  t238 = (v10997 << 0x1b)
  t239 = (v10979 | v11013)
  t240 = zext<?>(v11039)
  t241 = concat(extract<63:16>(v11040), (extract<15:0>(v11037) + zext<?>(v11031)))
  t242 = zext<?>(v11068)
  t243 = (v11069 << 0x36)
  t244 = (v11020 & v11078)
  t245 = (v11080 - v11087)
  t246 = (v11089 + v11071)
  t247 = (v11122 - v11087)
  t248 = (v11087 + v11144)
  t249 = -(v11144)
  t250 = (v11160 * v10412)
  t251 = (v11179 + v11152)
  t252 = (v11204 + v10973)
  t253 = (v11219 - v11211)
  t254 = (v11229 + v11221)
  t255 = (v11259 * v11231)
  t256 = (v11270 + v11211)
  t257 = (v11272 + v11266)
  t258 = (v11299 << 0x1b)
  t259 = (v11308 | v11301)
  t260 = concat(extract<63:16>(v11342), (extract<15:0>(v11342) + zext<?>(v11336)))
  t261 = (v11310 & v11078)
  t262 = zext<?>(v11360)
  t263 = (v11361 << 0x36)
  t264 = (v11352 | v11363)
  t265 = zext<?>(v11383)
  t266 = zext<?>(v11391)
  t267 = (v11370 >> 0x8)
  t268 = (v11406 - v3654)
  t269 = zext<?>(v11427)
  t270 = zext<?>(v11430)
  t271 = zext<?>(v11438)
  t272 = (v11453 >> 0x18)
  t273 = zext<?>(v11464)
  t274 = zext<?>(v11467)
  t275 = zext<?>(v11486)
  t276 = zext<?>(v11489)
  t277 = concat(0x0, (((~(v11523) & ~(v11527)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v11541)
  t279 = zext<?>(v11557)
  t280 = zext<?>(v11566)
  t281 = (v11558 << 0x18)
  t282 = (v11455 >> 0x30)
  t283 = zext<?>(v11606)
  t284 = concat(0x0, (((~(v11678) & ~(v11682)) == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v11686)
  t286 = zext<?>(v11695)
  t287 = concat(0x0, ((v11716 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v11720)
  t289 = zext<?>(v11728)
  t290 = zext<?>(v11736)
  t291 = zext<?>(v11745)
  t292 = zext<?>(v11762)
  t293 = (v11771 & v11581)
  t294 = (v11763 << 0x30)
  t295 = (v11773 - v11787)
  t296 = (v11789 + v11780)
  t297 = (v11787 + v11819)
  t298 = -(v11819)
  t299 = (v11835 * v11843)
  t300 = (v11845 + v11827)
  t301 = (v12088 * v11843)
  t302 = (v12096 + v12080)
  t303 = -(v12119)
  t304 = (v12129 | v11813)
  t305 = (v12216 | v12131)
  t306 = (v12223 * v12121)
  t307 = (v12230 + v12119)
  t308 = -(v12242)
  t309 = (v12242 + v12280)
  t310 = -(v12280)
  t311 = (v12296 * v10412)
  t312 = (v12304 + v12288)
  t313 = concat(extract<63:8>(v12234), 0x1)
  t314 = (v12710 * v10412)
  t315 = (v12778 + v12718)
  t316 = (v12794 + v12786)
  t317 = (v12796 + v10414)
  t318 = (v12978 * v12976)
  t319 = (v12984 >> 0x20)
  t320 = (v12993 >> 0x3c)
  t321 = (v12986 >> (zext<64>(extract<7:0>(v12995)) & 0x3f))
  t322 = (v13002 ^ v12980)
  t323 = (v13011 * v12976)
  t324 = (v13018 ^ v12972)
  t325 = (v12974 << 0x30)
  t326 = (v13029 | v12868)
  t327 = (v13043 * v13022)
  t328 = -(v13045)
  t329 = (v13061 * v13022)
  t330 = (v13067 ^ v12972)
  t331 = (v13069 ^ v13063)
  t332 = (v13083 * v13022)
  t333 = (v13089 - v13085)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2050)
  t342 = extract<55:48>(v2050)
  t343 = extract<47:40>(v2050)
  t344 = extract<39:32>(v2050)
  t345 = extract<31:24>(v2050)
  t346 = extract<23:16>(v2050)
  t347 = extract<15:8>(v2050)
  t348 = extract<63:56>(v2054)
  t349 = extract<55:48>(v2054)
  t350 = extract<47:40>(v2054)
  t351 = extract<39:32>(v2054)
  t352 = extract<31:24>(v2054)
  t353 = extract<23:16>(v2054)
  t354 = extract<15:8>(v2054)
  t355 = extract<63:56>(v2058)
  t356 = extract<55:48>(v2058)
  t357 = extract<47:40>(v2058)
  t358 = extract<39:32>(v2058)
  t359 = extract<31:24>(v2058)
  t360 = extract<23:16>(v2058)
  t361 = extract<15:8>(v2058)
  t362 = extract<63:56>(v2056)
  t363 = extract<55:48>(v2056)
  t364 = extract<47:40>(v2056)
  t365 = extract<39:32>(v2056)
  t366 = extract<31:24>(v2056)
  t367 = extract<23:16>(v2056)
  t368 = extract<15:8>(v2056)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2053)
  t377 = extract<55:48>(v2053)
  t378 = extract<47:40>(v2053)
  t379 = extract<39:32>(v2053)
  t380 = extract<31:24>(v2053)
  t381 = extract<23:16>(v2053)
  t382 = extract<15:8>(v2053)
  t383 = extract<63:56>(v2055)
  t384 = extract<55:48>(v2055)
  t385 = extract<47:40>(v2055)
  t386 = extract<39:32>(v2055)
  t387 = extract<31:24>(v2055)
  t388 = extract<23:16>(v2055)
  t389 = extract<15:8>(v2055)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2403)
  t398 = extract<55:48>(v2403)
  t399 = extract<47:40>(v2403)
  t400 = extract<39:32>(v2403)
  t401 = extract<31:24>(v2403)
  t402 = extract<23:16>(v2403)
  t403 = extract<15:8>(v2403)
  t404 = extract<63:56>(v2059)
  t405 = extract<55:48>(v2059)
  t406 = extract<47:40>(v2059)
  t407 = extract<39:32>(v2059)
  t408 = extract<31:24>(v2059)
  t409 = extract<23:16>(v2059)
  t410 = extract<15:8>(v2059)
  t411 = extract<63:56>(v2049)
  t412 = extract<55:48>(v2049)
  t413 = extract<47:40>(v2049)
  t414 = extract<39:32>(v2049)
  t415 = extract<31:24>(v2049)
  t416 = extract<23:16>(v2049)
  t417 = extract<15:8>(v2049)
  t418 = extract<31:0>(v2792)
  t419 = (v2796 & 0x7ffffff)
  t420 = extract<31:0>((0x4f0 + v2792))
  t421 = (v2809 & 0x7ffffff)
  t422 = extract<63:56>(v2822)
  t423 = extract<55:48>(v2822)
  t424 = extract<47:40>(v2822)
  t425 = extract<39:32>(v2822)
  t426 = extract<31:24>(v2822)
  t427 = extract<23:16>(v2822)
  t428 = extract<15:8>(v2822)
  t429 = extract<31:0>(v2822)
  t430 = (v2840 & 0x7ffffff)
  t431 = (v2812 - v2799)
  t432 = extract<31:24>(v2799)
  t433 = extract<23:16>(v2799)
  t434 = extract<15:8>(v2799)
  t435 = (v2870 + zext<?>(v2855))
  t436 = (v2873 & 0x7ffffff)
  t437 = extract<63:56>(v2792)
  t438 = extract<55:48>(v2792)
  t439 = extract<47:40>(v2792)
  t440 = extract<39:32>(v2792)
  t441 = extract<31:24>(v2792)
  t442 = extract<23:16>(v2792)
  t443 = extract<15:8>(v2792)
  t444 = (v2897 - v2843)
  t445 = extract<31:24>(v2843)
  t446 = extract<23:16>(v2843)
  t447 = extract<15:8>(v2843)
  t448 = extract<7:0>(v2843)
  t449 = extract<31:0>(v2932)
  t450 = extract<63:56>(v2932)
  t451 = extract<55:48>(v2932)
  t452 = extract<47:40>(v2932)
  t453 = extract<39:32>(v2932)
  t454 = extract<31:24>(v2932)
  t455 = extract<23:16>(v2932)
  t456 = extract<15:8>(v2932)
  t457 = (extract<15:0>(v2932) + zext<?>(v2941))
  t458 = zext<?>(v2978)
  t459 = extract<63:56>(v3042)
  t460 = extract<55:48>(v3042)
  t461 = extract<47:40>(v3042)
  t462 = extract<39:32>(v3042)
  t463 = extract<31:24>(v3042)
  t464 = extract<23:16>(v3042)
  t465 = extract<15:8>(v3042)
  t466 = extract<63:56>(v3576)
  t467 = extract<55:48>(v3576)
  t468 = extract<47:40>(v3576)
  t469 = extract<39:32>(v3576)
  t470 = extract<31:24>(v3576)
  t471 = extract<23:16>(v3576)
  t472 = extract<15:8>(v3576)
  t473 = extract<63:56>(v3589)
  t474 = extract<55:48>(v3589)
  t475 = extract<47:40>(v3589)
  t476 = extract<39:32>(v3589)
  t477 = extract<31:24>(v3589)
  t478 = extract<23:16>(v3589)
  t479 = extract<15:8>(v3589)
  t480 = extract<63:56>(v3615)
  t481 = extract<55:48>(v3615)
  t482 = extract<47:40>(v3615)
  t483 = extract<39:32>(v3615)
  t484 = extract<31:24>(v3615)
  t485 = extract<23:16>(v3615)
  t486 = extract<15:8>(v3615)
  t487 = extract<63:56>(v3654)
  t488 = extract<55:48>(v3654)
  t489 = extract<47:40>(v3654)
  t490 = extract<39:32>(v3654)
  t491 = extract<31:24>(v3654)
  t492 = extract<23:16>(v3654)
  t493 = extract<15:8>(v3654)
  t494 = extract<63:56>(v3667)
  t495 = extract<55:48>(v3667)
  t496 = extract<47:40>(v3667)
  t497 = extract<39:32>(v3667)
  t498 = extract<31:24>(v3667)
  t499 = extract<23:16>(v3667)
  t500 = extract<15:8>(v3667)
  t501 = extract<63:56>(v3680)
  t502 = extract<55:48>(v3680)
  t503 = extract<47:40>(v3680)
  t504 = extract<39:32>(v3680)
  t505 = extract<31:24>(v3680)
  t506 = extract<23:16>(v3680)
  t507 = extract<15:8>(v3680)
  t508 = extract<63:56>(v3706)
  t509 = extract<55:48>(v3706)
  t510 = extract<47:40>(v3706)
  t511 = extract<39:32>(v3706)
  t512 = extract<31:24>(v3706)
  t513 = extract<23:16>(v3706)
  t514 = extract<15:8>(v3706)
  t515 = extract<63:56>(v3719)
  t516 = extract<55:48>(v3719)
  t517 = extract<47:40>(v3719)
  t518 = extract<39:32>(v3719)
  t519 = extract<31:24>(v3719)
  t520 = extract<23:16>(v3719)
  t521 = extract<15:8>(v3719)
  t522 = extract<31:0>((0x510 + v2792))
  t523 = (v3734 & 0x7ffffff)
  t524 = (v3739 - v2799)
  t525 = (extract<31:0>(v3755) + zext<?>(v3749))
  t526 = (v3757 & 0x7ffffff)
  t527 = (v3782 - v2843)
  t528 = (extract<15:0>(v2932) + zext<?>(v3794))
  t529 = zext<?>(v3811)
  t530 = extract<63:56>(v3831)
  t531 = extract<55:48>(v3831)
  t532 = extract<47:40>(v3831)
  t533 = extract<39:32>(v3831)
  t534 = extract<31:24>(v3831)
  t535 = extract<23:16>(v3831)
  t536 = extract<15:8>(v3831)
  t537 = extract<31:0>((0x508 + v4777))
  t538 = (v4779 & 0x7ffffff)
  t539 = (v4784 - v2799)
  t540 = extract<31:0>(v4800)
  t541 = (v4802 + zext<?>(v4794))
  t542 = (v4805 & 0x7ffffff)
  t543 = (v4830 - v2843)
  t544 = extract<31:0>(v4846)
  t545 = (extract<15:0>(v4846) + zext<?>(v4840))
  t546 = zext<?>(v4861)
  t547 = extract<63:56>(v4915)
  t548 = extract<55:48>(v4915)
  t549 = extract<47:40>(v4915)
  t550 = extract<39:32>(v4915)
  t551 = extract<31:24>(v4915)
  t552 = extract<23:16>(v4915)
  t553 = extract<15:8>(v4915)
  t554 = extract<31:0>((v4777 + v5044))
  t555 = (v5046 & 0x7ffffff)
  t556 = (v5051 - 0x3e0)
  t557 = extract<31:0>((v5074 + v4800))
  t558 = (v5076 & 0x7ffffff)
  t559 = (extract<31:0>(v5109) & extract<31:0>(v5074))
  t560 = (v5111 + extract<31:0>(v4846))
  t561 = extract<63:56>(v5163)
  t562 = extract<55:48>(v5163)
  t563 = extract<47:40>(v5163)
  t564 = extract<39:32>(v5163)
  t565 = extract<31:24>(v5163)
  t566 = extract<23:16>(v5163)
  t567 = extract<15:8>(v5163)
  t568 = extract<63:56>(v5967)
  t569 = extract<55:48>(v5967)
  t570 = extract<47:40>(v5967)
  t571 = extract<39:32>(v5967)
  t572 = extract<31:24>(v5967)
  t573 = extract<23:16>(v5967)
  t574 = extract<15:8>(v5967)
  t575 = extract<31:0>((v6002 + v6000))
  t576 = (v6004 & 0x7ffffff)
  t577 = (v6009 - 0x3d8)
  t578 = extract<31:0>((v6032 + v6034))
  t579 = (v6036 & 0x7ffffff)
  t580 = (extract<31:0>(v6069) & extract<31:0>(v6032))
  t581 = (v6071 + extract<31:0>(v6079))
  t582 = extract<31:0>((0x3da + v6002))
  t583 = (v6282 & 0x7ffffff)
  t584 = (v6287 - v2799)
  t585 = extract<31:0>(v6034)
  t586 = (v6305 + zext<?>(v6299))
  t587 = (v6308 & 0x7ffffff)
  t588 = (v6333 - v2843)
  t589 = extract<31:0>(v6353)
  t590 = (extract<15:0>(v6353) + zext<?>(v6347))
  t591 = zext<?>(v6366)
  t592 = extract<31:0>((v6002 + v6446))
  t593 = (v6450 & 0x7ffffff)
  t594 = (v6453 - 0xc0)
  t595 = extract<31:0>((v6476 + v6034))
  t596 = (v6478 & 0x7ffffff)
  t597 = (extract<31:0>(v6513) & extract<31:0>(v6476))
  t598 = (v6515 + extract<31:0>(v6353))
  t599 = extract<31:0>((0x4e8 + v6448))
  t600 = (v6577 & 0x7ffffff)
  t601 = (v6580 - v2799)
  t602 = extract<31:0>(v6481)
  t603 = (v6596 + zext<?>(v6590))
  t604 = (v6599 & 0x7ffffff)
  t605 = (v6624 - v2843)
  t606 = extract<31:0>(v6532)
  t607 = (extract<15:0>(v6532) + zext<?>(v6634))
  t608 = zext<?>(v6651)
  t609 = extract<31:24>(v7098)
  t610 = extract<23:16>(v7098)
  t611 = extract<15:8>(v7098)
  t612 = extract<7:0>(v7098)
  t613 = extract<31:0>(v7098)
  t614 = extract<31:0>((0x648 + v7511))
  t615 = (v7513 & 0x7ffffff)
  t616 = (v7513 | 0x3ffffff)
  t617 = extract<31:0>((0x4000647 + v7511))
  t618 = (v7538 & 0x7ffffff)
  t619 = -(v7530)
  t620 = extract<31:0>((v7511 + v7550))
  t621 = (v7558 + 0x4000647)
  t622 = (v7561 & 0x7ffffff)
  t623 = (v7520 - v7541)
  t624 = extract<63:56>(v7528)
  t625 = extract<55:48>(v7528)
  t626 = extract<47:40>(v7528)
  t627 = extract<39:32>(v7528)
  t628 = extract<31:24>(v7520)
  t629 = extract<23:16>(v7520)
  t630 = extract<15:8>(v7520)
  t631 = (v7570 - v7541)
  t632 = extract<31:0>(v7608)
  t633 = (v7627 - extract<31:0>(v7625))
  t634 = (v7520 - v2799)
  t635 = (extract<31:0>(v7663) + zext<?>(v7657))
  t636 = extract<63:56>(v7666)
  t637 = extract<55:48>(v7666)
  t638 = extract<47:40>(v7666)
  t639 = extract<39:32>(v7666)
  t640 = extract<31:24>(v7665)
  t641 = extract<23:16>(v7665)
  t642 = extract<15:8>(v7665)
  t643 = (v7665 & 0x7ffffff)
  t644 = extract<31:24>(v7687)
  t645 = extract<23:16>(v7687)
  t646 = extract<15:8>(v7687)
  t647 = extract<7:0>(v7687)
  t648 = (v7665 & 0x1f)
  t649 = (extract<31:0>(v7608) + v7704)
  t650 = (v7630 - v7712)
  t651 = extract<31:0>(v7625)
  t652 = (v7745 + v7704)
  t653 = (extract<31:0>(v7757) & extract<31:0>(v7625))
  t654 = (v7759 | extract<31:0>(v7736))
  t655 = (v7712 - v7704)
  t656 = -(extract<31:0>(v7783))
  t657 = extract<63:56>(v7816)
  t658 = extract<55:48>(v7816)
  t659 = extract<47:40>(v7816)
  t660 = extract<39:32>(v7816)
  t661 = extract<31:24>(v7816)
  t662 = extract<23:16>(v7816)
  t663 = extract<15:8>(v7816)
  t664 = (v9974 - v9981)
  t665 = (extract<31:0>(v9998) & 0x1)
  t666 = (v10059 - v10066)
  t667 = extract<63:56>(v10174)
  t668 = extract<55:48>(v10174)
  t669 = extract<47:40>(v10174)
  t670 = extract<39:32>(v10174)
  t671 = extract<31:24>(v10174)
  t672 = extract<23:16>(v10174)
  t673 = extract<15:8>(v10174)
  t674 = (v10202 - v10209)
  t675 = (extract<31:0>(v10226) & extract<31:0>(v10117))
  t676 = (v10266 & v10000)
  t677 = extract<63:56>(v10414)
  t678 = extract<55:48>(v10414)
  t679 = extract<47:40>(v10414)
  t680 = extract<39:32>(v10414)
  t681 = extract<31:24>(v10414)
  t682 = extract<23:16>(v10414)
  t683 = extract<15:8>(v10414)
  t684 = extract<31:0>((0x448 + v10973))
  t685 = (v10975 & 0x7ffffff)
  t686 = (v10978 - v2799)
  t687 = (extract<31:0>(v10994) + zext<?>(v10988))
  t688 = (0x7ffffff & v10996)
  t689 = (v11005 - v2843)
  t690 = extract<31:0>(v11037)
  t691 = (extract<15:0>(v11037) + zext<?>(v11031))
  t692 = zext<?>(v11067)
  t693 = extract<63:56>(v10412)
  t694 = extract<55:48>(v10412)
  t695 = extract<47:40>(v10412)
  t696 = extract<39:32>(v10412)
  t697 = extract<31:24>(v10274)
  t698 = extract<23:16>(v10274)
  t699 = extract<15:8>(v10274)
  t700 = extract<63:56>(v11183)
  t701 = extract<55:48>(v11183)
  t702 = extract<47:40>(v11183)
  t703 = extract<39:32>(v11183)
  t704 = extract<31:24>(v11183)
  t705 = extract<23:16>(v11183)
  t706 = extract<15:8>(v11183)
  t707 = extract<63:56>(v11280)
  t708 = extract<55:48>(v11280)
  t709 = extract<47:40>(v11280)
  t710 = extract<39:32>(v11280)
  t711 = extract<31:24>(v11280)
  t712 = extract<23:16>(v11280)
  t713 = extract<15:8>(v11280)
  t714 = (v7687 - v2843)
  t715 = (extract<15:0>(v11342) + zext<?>(v11336))
  t716 = zext<?>(v11359)
  t717 = extract<31:0>(v11381)
  t718 = (v11427 & 0xffffff)
  t719 = (v11391 & 0xffffff)
  t720 = extract<31:0>(v11457)
  t721 = (v11464 & 0xffffff)
  t722 = -(v11438)
  t723 = (v11486 & 0xffffff)
  t724 = -(extract<31:0>(v11529))
  t725 = (0xffffff & v11557)
  t726 = extract<31:0>(v11588)
  t727 = (v11566 - v11541)
  t728 = (v11489 + extract<31:0>(v11529))
  t729 = -(v11686)
  t730 = (v11695 & 0xffffff)
  t731 = (extract<31:0>(v11718) & extract<31:0>(v11529))
  t732 = (v11720 | extract<31:0>(v11684))
  t733 = (v11728 + v11606)
  t734 = (v11745 - v11736)
  t735 = extract<63:56>(v12348)
  t736 = extract<55:48>(v12348)
  t737 = extract<47:40>(v12348)
  t738 = extract<39:32>(v12348)
  t739 = extract<31:24>(v12348)
  t740 = extract<23:16>(v12348)
  t741 = extract<15:8>(v12348)
  t742 = extract<63:56>(v10965)
  t743 = extract<55:48>(v10965)
  t744 = extract<47:40>(v10965)
  t745 = extract<39:32>(v10965)
  t746 = extract<31:24>(v10965)
  t747 = extract<23:16>(v10965)
  t748 = extract<15:8>(v10965)
  t749 = extract<63:56>(v12372)
  t750 = extract<55:48>(v12372)
  t751 = extract<47:40>(v12372)
  t752 = extract<39:32>(v12372)
  t753 = extract<31:24>(v12372)
  t754 = extract<23:16>(v12372)
  t755 = extract<15:8>(v12372)
  t756 = extract<63:56>(v12385)
  t757 = extract<55:48>(v12385)
  t758 = extract<47:40>(v12385)
  t759 = extract<39:32>(v12385)
  t760 = extract<31:24>(v12385)
  t761 = extract<23:16>(v12385)
  t762 = extract<15:8>(v12385)
  t763 = extract<63:56>(v11849)
  t764 = extract<55:48>(v11849)
  t765 = extract<47:40>(v11849)
  t766 = extract<39:32>(v11849)
  t767 = extract<31:24>(v11849)
  t768 = extract<23:16>(v11849)
  t769 = extract<15:8>(v11849)
  t770 = extract<63:56>(v12100)
  t771 = extract<55:48>(v12100)
  t772 = extract<47:40>(v12100)
  t773 = extract<39:32>(v12100)
  t774 = extract<31:24>(v12100)
  t775 = extract<23:16>(v12100)
  t776 = extract<15:8>(v12100)
  t777 = extract<63:56>(v12234)
  t778 = extract<55:48>(v12234)
  t779 = extract<47:40>(v12234)
  t780 = extract<39:32>(v12234)
  t781 = extract<31:24>(v12234)
  t782 = extract<23:16>(v12234)
  t783 = extract<15:8>(v12234)
  t784 = extract<63:56>(v12316)
  t785 = extract<55:48>(v12316)
  t786 = extract<47:40>(v12316)
  t787 = extract<39:32>(v12316)
  t788 = extract<31:24>(v12316)
  t789 = extract<23:16>(v12316)
  t790 = extract<15:8>(v12316)
  t791 = extract<63:56>(v12850)
  t792 = extract<55:48>(v12850)
  t793 = extract<47:40>(v12850)
  t794 = extract<39:32>(v12850)
  t795 = extract<31:24>(v12850)
  t796 = extract<23:16>(v12850)
  t797 = extract<15:8>(v12850)
  t798 = extract<63:56>(v12858)
  t799 = extract<55:48>(v12858)
  t800 = extract<47:40>(v12858)
  t801 = extract<39:32>(v12858)
  t802 = extract<31:24>(v12858)
  t803 = extract<23:16>(v12858)
  t804 = extract<15:8>(v12858)
  t805 = extract<63:56>(v12890)
  t806 = extract<55:48>(v12890)
  t807 = extract<47:40>(v12890)
  t808 = extract<39:32>(v12890)
  t809 = extract<31:24>(v12890)
  t810 = extract<23:16>(v12890)
  t811 = extract<15:8>(v12890)
  t812 = extract<63:56>(v12888)
  t813 = extract<55:48>(v12888)
  t814 = extract<47:40>(v12888)
  t815 = extract<39:32>(v12888)
  t816 = extract<31:24>(v12888)
  t817 = extract<23:16>(v12888)
  t818 = extract<15:8>(v12888)
  t819 = extract<7:0>(v13036)
  t820 = (0x2 * extract<7:0>(v13036))
  t821 = (0x3 * extract<7:0>(v13036))
  t822 = (0x4 * extract<7:0>(v13036))
  t823 = (0x5 * extract<7:0>(v13036))
  t824 = (0x6 * extract<7:0>(v13036))
  t825 = (0x7 * extract<7:0>(v13036))
  t826 = (0x8 * extract<7:0>(v13036))
  t827 = (0x9 * extract<7:0>(v13036))
  t828 = (0xa * extract<7:0>(v13036))
  t829 = (0xb * extract<7:0>(v13036))
  t830 = (0xc * extract<7:0>(v13036))
  t831 = (0xd * extract<7:0>(v13036))
  t832 = (0xe * extract<7:0>(v13036))
  t833 = (0xf * extract<7:0>(v13036))
  t834 = (0x10 * extract<7:0>(v13036))
  t835 = (0x11 * extract<7:0>(v13036))
  t836 = (0x12 * extract<7:0>(v13036))
  t837 = (0x13 * extract<7:0>(v13036))
  t838 = (0x14 * extract<7:0>(v13036))
  t839 = (0x15 * extract<7:0>(v13036))
  t840 = (0x16 * extract<7:0>(v13036))
  t841 = (0x17 * extract<7:0>(v13036))
  t842 = (0x18 * extract<7:0>(v13036))
  t843 = (0x19 * extract<7:0>(v13036))
  t844 = (0x1a * extract<7:0>(v13036))
  t845 = (0x1b * extract<7:0>(v13036))
  t846 = (0x1c * extract<7:0>(v13036))
  t847 = (0x1d * extract<7:0>(v13036))
  t848 = (0x1e * extract<7:0>(v13036))
  t849 = (0x1f * extract<7:0>(v13036))
  t850 = (0x20 * extract<7:0>(v13036))
  t851 = (0x21 * extract<7:0>(v13036))
  t852 = (0x22 * extract<7:0>(v13036))
  t853 = (0x23 * extract<7:0>(v13036))
  t854 = (0x24 * extract<7:0>(v13036))
  t855 = (0x25 * extract<7:0>(v13036))
  t856 = (0x26 * extract<7:0>(v13036))
  t857 = (0x27 * extract<7:0>(v13036))
  t858 = (0x28 * extract<7:0>(v13036))
  t859 = (0x29 * extract<7:0>(v13036))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14146560d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c87b40: mov rbp, rsp
    rbp = v2770;

    // 0x141c87b4a: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141c87b57: mov ecx, r9d
    rcx = t1;

    // 0x141c87b5a: and ecx, edi
    rcx = t2;

    // 0x141c87b5c: mov esi, ecx
    rsi = t2;

    // 0x141c87b5e: lea ebx, [r9 + 0x4f0]
    rbx = t3;

    // 0x141c87b65: and ebx, edi
    rbx = t4;

    // 0x141c87b67: mov rcx, r9
    rcx = v2792;

    // 0x141c87b6a: shr rcx, 0x1b
    rcx = t5;

    // 0x141c87b72: mov eax, ecx
    rax = t6;

    // 0x141c87b74: and eax, edi
    rax = t7;

    // 0x141c87b76: mov edx, eax
    rdx = t7;

    // 0x141c87b7a: mov r15d, esi
    r15 = t2;

    // 0x141c87b80: mov eax, ecx
    rax = t8;

    // 0x141c87b82: adc eax, 0
    rax = t9;

    // 0x141c87b85: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141c87b94: mov ecx, eax
    rcx = t9;

    // 0x141c87b96: and ecx, edi
    rcx = t10;

    // 0x141c87b98: shl rax, 0x1b
    rax = t11;

    // 0x141c87b9c: or rbx, rax
    rbx = t12;

    // 0x141c87b9f: mov r14, r9
    r14 = v2792;

    // 0x141c87ba9: shr r14, 0x36
    r14 = t13;

    // 0x141c87baf: mov r13d, edx
    r13 = t7;

    // 0x141c87bb5: mov eax, r14d
    rax = t14;

    // 0x141c87bbf: adc ax, 0
    rax = t15;

    // 0x141c87bc3: movzx eax, ax
    rax = t16;

    // 0x141c87bc6: shl rax, 0x36
    rax = t17;

    // 0x141c87bd4: and rbx, rcx
    rbx = t18;

    // 0x141c87be5: mov rsi, rcx
    rsi = v2998;

    // 0x141c87be8: mov r8, rcx
    r8 = v2998;

    // 0x141c87beb: xor rsi, rdx
    rsi = v3000;

    // 0x141c87bf2: mov rcx, rsi
    rcx = v3013;

    // 0x141c87bf9: mov rdi, rsi
    rdi = v3013;

    // 0x141c87c03: or rbx, rax
    rbx = t19;

    // 0x141c87c17: mov rdx, r8
    rdx = v3004;

    // 0x141c87c1a: mov r10, r8
    r10 = v3004;

    // 0x141c87c1d: xor rdx, rax
    rdx = v3060;

    // 0x141c87c24: mov rcx, rdx
    rcx = v3073;

    // 0x141c87c2b: mov rsi, rdx
    rsi = v3073;

    // 0x141c87c3f: mov r8, rdi
    r8 = v3056;

    // 0x141c87c4f: mov rdi, rax
    rdi = v3124;

    // 0x141c87c63: mov rdx, r10
    rdx = v3064;

    // 0x141c87c66: mov r11, r10
    r11 = v3064;

    // 0x141c87c70: xor rdx, rax
    rdx = v3144;

    // 0x141c87c77: mov rcx, rdx
    rcx = v3168;

    // 0x141c87c7e: mov rsi, rdx
    rsi = v3168;

    // 0x141c87c92: mov r10, r8
    r10 = v3120;

    // 0x141c87cb1: sub rax, rbx
    rax = t20;

    // 0x141c87cb6: or rcx, rdi
    rcx = v3131;

    // 0x141c87cc6: mov rdi, r11
    rdi = v3148;

    // 0x141c87cc9: xor rdi, rsi
    rdi = v3274;

    // 0x141c87cd0: mov rcx, rdi
    rcx = v3285;

    // 0x141c87cd7: mov r8, rdi
    r8 = v3285;

    // 0x141c87d09: imul rax, rcx
    rax = v3250;

    // 0x141c87d0d: mov r8, rcx
    r8 = v3356;

    // 0x141c87d14: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141c87d44: mov rdi, rsi
    rdi = v3424;

    // 0x141c87d7c: mov rcx, rsi
    rcx = v3485;

    // 0x141c87d7f: mov r10, rsi
    r10 = v3485;

    // 0x141c87d86: sub rcx, rbx
    rcx = t21;

    // 0x141c87d89: sub rcx, rax
    rcx = t22;

    // 0x141c87d8c: add rax, rbx
    rax = t23;

    // 0x141c87d95: imul rcx, rdx
    rcx = v3510;

    // 0x141c87d99: mov rsi, rdx
    rsi = v3533;

    // 0x141c87da7: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141c87db2: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141c87dbe: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141c87dd6: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141c87de2: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141c87dee: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141c87dfd: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141c87e0c: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141c87e1b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141c87e36: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141c87e45: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141c87e58: lea edi, [r9 + 0x510]
    rdi = t24;

    // 0x141c87e64: and edi, ebx
    rdi = t25;

    // 0x141c87e69: mov rax, qword ptr [rbp - 0x40]
    rax = v2822;

    // 0x141c87e6d: adc eax, 0
    rax = t26;

    // 0x141c87e70: mov ecx, eax
    rcx = t26;

    // 0x141c87e72: shl rax, 0x1b
    rax = t27;

    // 0x141c87e76: or rdi, rax
    rdi = t28;

    // 0x141c87e79: and ecx, ebx
    rcx = t29;

    // 0x141c87e84: mov eax, r14d
    rax = t30;

    // 0x141c87e87: adc ax, 0
    rax = t31;

    // 0x141c87e8b: movzx eax, ax
    rax = t32;

    // 0x141c87e8e: shl rax, 0x36
    rax = t33;

    // 0x141c87e9c: and rdi, r9
    rdi = t34;

    // 0x141c87e9f: or rdi, rax
    rdi = t35;

    // 0x141c87ead: mov rax, rbx
    rax = v3849;

    // 0x141c87eb0: sub rax, rdi
    rax = t36;

    // 0x141c87eb3: imul rax, r8
    rax = v3853;

    // 0x141c87eb7: mov rcx, r10
    rcx = v3489;

    // 0x141c87eba: sub rcx, rdi
    rcx = t37;

    // 0x141c87ebd: sub rcx, rax
    rcx = t38;

    // 0x141c87ec0: add rax, rdi
    rax = t39;

    // 0x141c87ec3: imul rcx, rsi
    rcx = v3875;

    // 0x141c87ed2: mov rax, rcx
    rax = v3895;

    // 0x141c87ed5: mov rsi, rcx
    rsi = v3895;

    // 0x141c87edc: mov rcx, rdx
    rcx = v3732;

    // 0x141c87efa: mov r8, rdx
    r8 = v3732;

    // 0x141c87f07: mov r14, rcx
    r14 = v3998;

    // 0x141c87f14: mov r13, rsi
    r13 = v3918;

    // 0x141c87f17: mov rdi, rsi
    rdi = v3918;

    // 0x141c87f37: mov r10, r8
    r10 = v3989;

    // 0x141c87f98: mov rax, r8
    rax = v3989;

    // 0x141c87fbf: mov rax, r13
    rax = v4139;

    // 0x141c87fca: mov rcx, r10
    rcx = v4251;

    // 0x141c87fd4: or rdx, rcx
    rdx = v4347;

    // 0x141c87fe1: mov r15, rdx
    r15 = v4361;

    // 0x141c87fe4: xor r15, r9
    r15 = v4368;

    // 0x141c87feb: mov rcx, r15
    rcx = v4379;

    // 0x141c87ff2: mov r12, r15
    r12 = v4379;

    // 0x141c88006: mov rax, rdx
    rax = v4361;

    // 0x141c88009: xor rax, r8
    rax = v4408;

    // 0x141c88010: mov rcx, rax
    rcx = v4419;

    // 0x141c88017: mov rsi, rax
    rsi = v4419;

    // 0x141c88049: mov r9, rdx
    r9 = v4361;

    // 0x141c8804c: xor r9, r8
    r9 = v4486;

    // 0x141c88053: mov rcx, r9
    rcx = v4497;

    // 0x141c8805a: mov r15, r9
    r15 = v4497;

    // 0x141c8807b: or r8, rax
    r8 = v4479;

    // 0x141c88088: xor rdx, rax
    rdx = v4560;

    // 0x141c8808f: mov rcx, rdx
    rcx = v4569;

    // 0x141c88096: mov r9, rdx
    r9 = v4569;

    // 0x141c880b7: or rax, r8
    rax = v4553;

    // 0x141c880e0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3356;

    // 0x141c880ee: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3897;

    // 0x141c880f2: imul rsi, r15
    rsi = v4712;

    // 0x141c880fd: mov rcx, r14
    rcx = v4718;

    // 0x141c88100: mov rax, qword ptr [rbp - 0x138]
    rax = v3602;

    // 0x141c88110: mov r15, rsi
    r15 = v4740;

    // 0x141c88113: imul rcx, qword ptr [rbp - 0x50]
    rcx = v4732;

    // 0x141c8811c: mov r9, r12
    r9 = v4754;

    // 0x141c88129: mov r8, qword ptr [rbp - 0x90]
    r8 = v2792;

    // 0x141c88130: lea eax, [r8 + 0x508]
    rax = t40;

    // 0x141c8813c: and eax, ebx
    rax = t41;

    // 0x141c88141: mov r11, qword ptr [rbp - 0x40]
    r11 = v2822;

    // 0x141c88145: mov edx, r11d
    rdx = t42;

    // 0x141c88148: adc edx, 0
    rdx = t43;

    // 0x141c8814b: mov esi, edx
    rsi = t43;

    // 0x141c8814d: shl rdx, 0x1b
    rdx = t44;

    // 0x141c88151: or rax, rdx
    rax = t45;

    // 0x141c88154: and esi, ebx
    rsi = t46;

    // 0x141c88159: mov rbx, qword ptr [rbp - 0x108]
    rbx = v2932;

    // 0x141c88160: mov edx, ebx
    rdx = t47;

    // 0x141c88162: adc dx, 0
    rdx = t48;

    // 0x141c8816b: movzx ecx, dx
    rcx = t49;

    // 0x141c8816e: shl rcx, 0x36
    rcx = t50;

    // 0x141c8817c: and rax, rdx
    rax = t51;

    // 0x141c8817f: sub rax, r12
    rax = t52;

    // 0x141c88182: add rax, rcx
    rax = t53;

    // 0x141c88185: imul rax, rdi
    rax = v4889;

    // 0x141c88189: add rax, r9
    rax = t54;

    // 0x141c8818c: imul rax, qword ptr [rbp - 0x20]
    rax = v4901;

    // 0x141c88191: mov rdx, r8
    rdx = v4777;

    // 0x141c88194: sub rdx, r14
    rdx = t55;

    // 0x141c881a5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3380;

    // 0x141c881ac: add rcx, rdx
    rcx = t56;

    // 0x141c881af: sub rcx, rax
    rcx = t57;

    // 0x141c881bc: add rdx, rcx
    rdx = t58;

    // 0x141c881d5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3424;

    // 0x141c881e4: add rax, r14
    rax = t59;

    // 0x141c881e7: imul rdx, rdi
    rdx = v4963;

    // 0x141c881f3: lea r12d, [r8 + rax]
    r12 = t60;

    // 0x141c881fc: and r12d, edi
    r12 = t61;

    // 0x141c88204: setb cl
    rcx = t62;

    // 0x141c88207: lea eax, [rcx + r11]
    rax = t63;

    // 0x141c8820b: mov rdx, rax
    rdx = v5077;

    // 0x141c8820e: shl rdx, 0x1b
    rdx = t64;

    // 0x141c88212: or r12, rdx
    r12 = t65;

    // 0x141c8821c: sete dl
    rdx = t66;

    // 0x141c8821f: and edx, ecx
    rdx = t67;

    // 0x141c88221: add edx, ebx
    rdx = t68;

    // 0x141c88223: shl rdx, 0x36
    rdx = t69;

    // 0x141c88231: and r12, r8
    r12 = t70;

    // 0x141c88234: or r12, rdx
    r12 = t71;

    // 0x141c88237: mov r11, r12
    r11 = v5144;

    // 0x141c8823a: sub r11, r14
    r11 = t72;

    // 0x141c88241: sub rax, r12
    rax = t73;

    // 0x141c88294: mov r9, r15
    r9 = v4859;

    // 0x141c8829e: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3989;

    // 0x141c882b3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4095;

    // 0x141c882d7: or rax, r13
    rax = v5419;

    // 0x141c882e1: or rax, r10
    rax = v5433;

    // 0x141c882ec: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4259;

    // 0x141c88306: mov r8, rax
    r8 = v5447;

    // 0x141c88309: xor r8, rdi
    r8 = v5486;

    // 0x141c88310: mov rcx, r8
    rcx = v5497;

    // 0x141c88317: mov r9, r8
    r9 = v5497;

    // 0x141c88338: mov rdi, rax
    rdi = v5447;

    // 0x141c8833b: xor rdi, rsi
    rdi = v5551;

    // 0x141c88342: mov rcx, rdi
    rcx = v5562;

    // 0x141c88349: mov rbx, rdi
    rbx = v5562;

    // 0x141c88367: mov r8, rax
    r8 = v5447;

    // 0x141c8836a: xor r8, rdi
    r8 = v5609;

    // 0x141c88371: mov rcx, r8
    rcx = v5620;

    // 0x141c88378: mov rsi, r8
    rsi = v5620;

    // 0x141c883a3: xor rax, rdi
    rax = v5676;

    // 0x141c883aa: mov rcx, rax
    rcx = v5685;

    // 0x141c883b1: mov r8, rax
    r8 = v5685;

    // 0x141c883b8: shr r8, cl
    r8 = v5700;

    // 0x141c883c8: or rcx, r13
    rcx = v5651;

    // 0x141c883e2: or rax, rcx
    rax = v5723;

    // 0x141c883ec: mov rcx, r10
    rcx = v5468;

    // 0x141c883f9: mov rcx, rax
    rcx = v5798;

    // 0x141c883fc: or rcx, qword ptr [rbp - 0x118]
    rcx = v4679;

    // 0x141c88403: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v5163;

    // 0x141c8840b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3831;

    // 0x141c88412: sub r8, r12
    r8 = t74;

    // 0x141c88415: add r11, rcx
    r11 = t75;

    // 0x141c88418: sub r8, rcx
    r8 = t76;

    // 0x141c8841b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3356;

    // 0x141c8841f: imul r8, rdi
    r8 = v5831;

    // 0x141c88423: add r8, r11
    r8 = t77;

    // 0x141c88426: imul r8, qword ptr [rbp - 0x20]
    r8 = v5845;

    // 0x141c88435: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3380;

    // 0x141c8843c: add rdx, qword ptr [rbp - 0x30]
    rdx = t78;

    // 0x141c88440: sub rdx, r8
    rdx = t79;

    // 0x141c8844d: add rcx, rdx
    rcx = t80;

    // 0x141c88464: mov r9, r15
    r9 = v5350;

    // 0x141c88467: sub rdx, r15
    rdx = v5903;

    // 0x141c88477: imul rsi, rdi
    rsi = v5923;

    // 0x141c8847b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3680;

    // 0x141c8847f: sub rdx, r15
    rdx = v5935;

    // 0x141c88482: sub rdx, rsi
    rdx = t81;

    // 0x141c88485: add rsi, r15
    rsi = v5931;

    // 0x141c88488: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3424;

    // 0x141c8848c: imul rdx, rdi
    rdx = v5945;

    // 0x141c88490: add rdx, rsi
    rdx = t82;

    // 0x141c8849a: add r8, r11
    r8 = t83;

    // 0x141c8849d: imul rcx, rdi
    rcx = v5886;

    // 0x141c884aa: mov r10, qword ptr [rbp - 0x90]
    r10 = v2792;

    // 0x141c884b1: lea ecx, [r10 + rdx]
    rcx = t84;

    // 0x141c884ba: and ecx, esi
    rcx = t85;

    // 0x141c884c0: setb sil
    rsi = t86;

    // 0x141c884c4: mov r8, qword ptr [rbp - 0x40]
    r8 = v2822;

    // 0x141c884c8: lea edx, [rsi + r8]
    rdx = t87;

    // 0x141c884cc: mov rdi, rdx
    rdi = v6037;

    // 0x141c884cf: shl rdi, 0x1b
    rdi = t88;

    // 0x141c884d3: or rcx, rdi
    rcx = t89;

    // 0x141c884de: sete dil
    rdi = t90;

    // 0x141c884e2: and edi, esi
    rdi = t91;

    // 0x141c884e4: mov r14, qword ptr [rbp - 0x108]
    r14 = v2932;

    // 0x141c884eb: add edi, r14d
    rdi = t92;

    // 0x141c884ee: shl rdi, 0x36
    rdi = t93;

    // 0x141c884fc: and rcx, rdx
    rcx = t94;

    // 0x141c884ff: or rcx, rdi
    rcx = t95;

    // 0x141c88502: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4694;

    // 0x141c88509: or r15, rax
    r15 = v6113;

    // 0x141c88510: mov rax, r12
    rax = v6122;

    // 0x141c88513: sub rax, rcx
    rax = t96;

    // 0x141c88516: imul rax, r15
    rax = v6126;

    // 0x141c8851a: mov rdx, r11
    rdx = v5975;

    // 0x141c8851d: sub rdx, rcx
    rdx = t97;

    // 0x141c88520: add rcx, rax
    rcx = t98;

    // 0x141c88523: sub rdx, rax
    rdx = t99;

    // 0x141c8852b: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3918;

    // 0x141c8853b: mov r11, qword ptr [rbp - 0x50]
    r11 = v3533;

    // 0x141c8853f: imul rdx, r11
    rdx = v6156;

    // 0x141c8856f: lea ecx, [r10 + 0x3da]
    rcx = t100;

    // 0x141c8857b: and ecx, edi
    rcx = t101;

    // 0x141c8857d: mov r9d, dword ptr [rbp - 8]
    r9 = t2;

    // 0x141c88584: mov edx, r8d
    rdx = t102;

    // 0x141c88587: adc edx, 0
    rdx = t103;

    // 0x141c8858a: mov esi, edx
    rsi = t103;

    // 0x141c8858c: shl rdx, 0x1b
    rdx = t104;

    // 0x141c88590: or rcx, rdx
    rcx = t105;

    // 0x141c88593: and esi, edi
    rsi = t106;

    // 0x141c8859b: mov ebx, dword ptr [rbp - 0x48]
    rbx = t7;

    // 0x141c885a0: mov rdi, r14
    rdi = v6079;

    // 0x141c885a3: mov edx, edi
    rdx = t107;

    // 0x141c885a5: adc dx, 0
    rdx = t108;

    // 0x141c885a9: movzx edx, dx
    rdx = t109;

    // 0x141c885ac: shl rdx, 0x36
    rdx = t110;

    // 0x141c885ba: and rcx, r14
    rcx = t111;

    // 0x141c885bd: or rcx, rdx
    rcx = t112;

    // 0x141c885c0: mov rdx, r12
    rdx = v6122;

    // 0x141c885c3: sub rdx, rcx
    rdx = t113;

    // 0x141c885c6: imul rdx, r15
    rdx = v6395;

    // 0x141c885d1: mov rsi, r12
    rsi = v6407;

    // 0x141c885d4: sub rsi, rcx
    rsi = t114;

    // 0x141c885d7: add rcx, rdx
    rcx = t115;

    // 0x141c885da: sub rsi, rdx
    rsi = t116;

    // 0x141c885dd: imul rsi, r11
    rsi = v6427;

    // 0x141c885e1: mov r15, r11
    r15 = v6186;

    // 0x141c885ed: mov r11, r10
    r11 = v6002;

    // 0x141c885f0: lea eax, [r10 + rcx]
    rax = t117;

    // 0x141c885f4: and eax, r13d
    rax = t118;

    // 0x141c885fb: setb dl
    rdx = t119;

    // 0x141c885fe: lea ecx, [rdx + r8]
    rcx = t120;

    // 0x141c88602: mov r10, r8
    r10 = v6034;

    // 0x141c88605: mov rsi, rcx
    rsi = v6479;

    // 0x141c88608: shl rsi, 0x1b
    rsi = t121;

    // 0x141c8860c: or rax, rsi
    rax = t122;

    // 0x141c88617: sete sil
    rsi = t123;

    // 0x141c8861b: and esi, edx
    rsi = t124;

    // 0x141c8861d: add esi, edi
    rsi = t125;

    // 0x141c8861f: mov r8, rdi
    r8 = v6353;

    // 0x141c88622: shl rsi, 0x36
    rsi = t126;

    // 0x141c88626: mov rdi, r14
    rdi = v6377;

    // 0x141c88629: and rax, r14
    rax = t127;

    // 0x141c8862c: or rax, rsi
    rax = t128;

    // 0x141c8862f: mov rcx, r12
    rcx = v6407;

    // 0x141c88632: mov r14, r12
    r14 = v6407;

    // 0x141c88635: sub rcx, rax
    rcx = t129;

    // 0x141c88638: imul rcx, r15
    rcx = v6561;

    // 0x141c8863c: mov r12, r15
    r12 = v6439;

    // 0x141c88643: lea eax, [r11 + 0x4e8]
    rax = t130;

    // 0x141c8864a: and eax, r13d
    rax = t131;

    // 0x141c88650: mov ecx, r10d
    rcx = t132;

    // 0x141c88653: adc ecx, 0
    rcx = t133;

    // 0x141c88656: mov edx, ecx
    rdx = t133;

    // 0x141c88658: shl rcx, 0x1b
    rcx = t134;

    // 0x141c8865c: or rax, rcx
    rax = t135;

    // 0x141c8865f: and edx, r13d
    rdx = t136;

    // 0x141c88664: mov ecx, r8d
    rcx = t137;

    // 0x141c88667: adc cx, 0
    rcx = t138;

    // 0x141c8866b: movzx esi, cx
    rsi = t139;

    // 0x141c8866e: shl rsi, 0x36
    rsi = t140;

    // 0x141c88672: and rax, rdi
    rax = t141;

    // 0x141c88679: sub rax, r10
    rax = t142;

    // 0x141c88686: mov r8, r15
    r8 = v6575;

    // 0x141c88689: xor r8, rdi
    r8 = v6679;

    // 0x141c88690: mov rcx, r8
    rcx = v6690;

    // 0x141c88697: mov r13, r8
    r13 = v6690;

    // 0x141c886a1: add rax, rsi
    rax = t143;

    // 0x141c886b5: mov rdi, r15
    rdi = v6575;

    // 0x141c886b8: xor rdi, rsi
    rdi = v6738;

    // 0x141c886bf: mov rcx, rdi
    rcx = v6749;

    // 0x141c886c6: mov r8, rdi
    r8 = v6749;

    // 0x141c886f1: mov r8, r15
    r8 = v6575;

    // 0x141c886fb: xor r8, rsi
    r8 = v6805;

    // 0x141c88702: mov rcx, r8
    rcx = v6827;

    // 0x141c88709: mov r9, r8
    r9 = v6827;

    // 0x141c88744: mov r8, r15
    r8 = v6575;

    // 0x141c88747: xor r8, rdi
    r8 = v6910;

    // 0x141c8874e: mov rcx, r8
    rcx = v6921;

    // 0x141c88755: mov r9, r8
    r9 = v6921;

    // 0x141c8878e: mov rbx, r14
    rbx = v6559;

    // 0x141c88791: mov rcx, r14
    rcx = v6559;

    // 0x141c88794: mov r8, r10
    r8 = v6669;

    // 0x141c8879e: sub rcx, rax
    rcx = v7009;

    // 0x141c887a1: add rax, r10
    rax = v6669;

    // 0x141c887a4: imul rcx, r12
    rcx = v7028;

    // 0x141c887a8: mov r15, r12
    r15 = v6573;

    // 0x141c887c0: mov r10, qword ptr [rbp - 0x60]
    r10 = v3380;

    // 0x141c887c7: add rax, qword ptr [rbp - 0x30]
    rax = t144;

    // 0x141c887d5: add rcx, rax
    rcx = t145;

    // 0x141c887d8: mov r11, qword ptr [rbp - 0x18]
    r11 = v3424;

    // 0x141c887dc: imul rcx, r11
    rcx = v7084;

    // 0x141c887e0: mov rax, qword ptr [rbp - 0x70]
    rax = v3680;

    // 0x141c887e8: mov r12, qword ptr [rbp - 0x38]
    r12 = v3042;

    // 0x141c887ec: sub r12, r8
    r12 = t146;

    // 0x141c887ef: mov rsi, r8
    rsi = v7007;

    // 0x141c887f6: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4758;

    // 0x141c887fd: add r12, r8
    r12 = v7123;

    // 0x141c88800: mov r14, qword ptr [rbp - 0x20]
    r14 = v3456;

    // 0x141c88804: imul r12, r14
    r12 = v7125;

    // 0x141c88815: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3641;

    // 0x141c88832: mov rax, qword ptr [rbp - 0x58]
    rax = v3628;

    // 0x141c8885a: add rdi, r8
    rdi = v7123;

    // 0x141c8886d: mov rcx, rbx
    rcx = v7003;

    // 0x141c88877: imul rdi, r14
    rdi = v7225;

    // 0x141c88895: mov rdi, rcx
    rdi = v7304;

    // 0x141c888d2: mov r14, r9
    r14 = v6992;

    // 0x141c888d9: mov r9, qword ptr [rbp - 0x10]
    r9 = v7009;

    // 0x141c888dd: mov r12, r9
    r12 = v7374;

    // 0x141c888e0: sub r12, rsi
    r12 = v7376;

    // 0x141c888e3: imul r12, r15
    r12 = v7378;

    // 0x141c888f6: sub r9, rbx
    r9 = v7374;

    // 0x141c888f9: imul r9, r15
    r9 = v7416;

    // 0x141c88901: imul rdx, r11
    rdx = v7176;

    // 0x141c8890c: imul rdi, r11
    rdi = v7312;

    // 0x141c88917: mov r15, r11
    r15 = v7092;

    // 0x141c8891e: add rsi, r12
    rsi = v7471;

    // 0x141c88928: add rbx, r12
    rbx = v7471;

    // 0x141c88932: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2792;

    // 0x141c88939: lea ecx, [rsi + 0x648]
    rcx = t147;

    // 0x141c8893f: mov edi, ecx
    rdi = t147;

    // 0x141c88946: and edi, ebx
    rdi = t148;

    // 0x141c88948: mov r8, rdi
    r8 = v7521;

    // 0x141c8894b: or ecx, 0x3ffffff
    rcx = t149;

    // 0x141c88951: lea edi, [rsi + 0x4000647]
    rdi = t150;

    // 0x141c88957: and edi, ebx
    rdi = t151;

    // 0x141c88959: neg ecx
    rcx = t152;

    // 0x141c8895b: lea r11d, [rsi + rcx]
    r11 = t153;

    // 0x141c8895f: add r11d, 0x4000647
    r11 = t154;

    // 0x141c88966: and r11d, ebx
    r11 = t155;

    // 0x141c88973: mov r9, r8
    r9 = v7528;

    // 0x141c8897d: seta cl
    rcx = t156;

    // 0x141c88985: seta sil
    rsi = t157;

    // 0x141c88989: mov edi, ecx
    rdi = t158;

    // 0x141c8898b: sub edi, esi
    rdi = t159;

    // 0x141c8898d: mov r8, rdi
    r8 = v7631;

    // 0x141c88990: shl r8, 0x1b
    r8 = t160;

    // 0x141c88994: or r11, r8
    r11 = t161;

    // 0x141c8899b: mov r8, qword ptr [rbp - 0x40]
    r8 = v2822;

    // 0x141c8899f: adc r8d, 0
    r8 = t162;

    // 0x141c889aa: mov ebx, r8d
    rbx = t162;

    // 0x141c889ad: and ebx, edx
    rbx = t163;

    // 0x141c889b2: mov ebx, r8d
    rbx = t162;

    // 0x141c889b5: and ebx, 0x1f
    rbx = t164;

    // 0x141c889b8: add ecx, ebx
    rcx = t165;

    // 0x141c889bf: seta r8b
    r8 = t166;

    // 0x141c889c5: mov r9d, esi
    r9 = t167;

    // 0x141c889c8: add r9d, ebx
    r9 = t168;

    // 0x141c889cb: sete dil
    rdi = t169;

    // 0x141c889cf: and edi, esi
    rdi = t170;

    // 0x141c889d1: or edi, r8d
    rdi = t171;

    // 0x141c889d6: sbb di, 0
    rdi = t172;

    // 0x141c889da: neg edi
    rdi = t173;

    // 0x141c889dc: shl rdi, 0x36
    rdi = t174;

    // 0x141c889ea: and r11, rcx
    r11 = t175;

    // 0x141c889ed: or r11, rdi
    r11 = t176;

    // 0x141c88a1e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3628;

    // 0x141c88a39: add rcx, rax
    rcx = v7890;

    // 0x141c88a3c: mov r12, qword ptr [rbp - 0x20]
    r12 = v3456;

    // 0x141c88a40: imul rcx, r12
    rcx = v7902;

    // 0x141c88a6a: imul rsi, r15
    rsi = v7943;

    // 0x141c88aa2: imul rsi, r12
    rsi = v8018;

    // 0x141c88ab3: mov rdx, r10
    rdx = v7065;

    // 0x141c88ae0: imul rdi, r15
    rdi = v8059;

    // 0x141c88af8: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2882;

    // 0x141c88aff: mov r8, rsi
    r8 = v8118;

    // 0x141c88b02: xor r8, rax
    r8 = v8116;

    // 0x141c88b09: mov rcx, r8
    rcx = v8129;

    // 0x141c88b10: mov rdi, r8
    rdi = v8129;

    // 0x141c88b24: mov r10, rsi
    r10 = v8118;

    // 0x141c88b27: mov r11, rsi
    r11 = v8118;

    // 0x141c88b2a: xor r10, r9
    r10 = v8158;

    // 0x141c88b31: mov rcx, r10
    rcx = v8171;

    // 0x141c88b38: mov rsi, r10
    rsi = v8171;

    // 0x141c88b6a: mov r8, r11
    r8 = v8162;

    // 0x141c88b6d: xor r8, rdi
    r8 = v8239;

    // 0x141c88b74: mov rcx, r8
    rcx = v8250;

    // 0x141c88b7b: mov r9, r8
    r9 = v8250;

    // 0x141c88ba6: mov r9, r11
    r9 = v8162;

    // 0x141c88ba9: xor r9, rdi
    r9 = v8306;

    // 0x141c88bb0: mov rcx, r9
    rcx = v8317;

    // 0x141c88bb7: mov r10, r9
    r10 = v8317;

    // 0x141c88beb: mov r9, r11
    r9 = v8162;

    // 0x141c88bee: xor r9, r8
    r9 = v8389;

    // 0x141c88bf5: mov rcx, r9
    rcx = v8400;

    // 0x141c88bfc: mov r10, r9
    r10 = v8400;

    // 0x141c88c31: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4859;

    // 0x141c88c38: mov r8, r14
    r8 = v8470;

    // 0x141c88c3b: xor r8, rsi
    r8 = v8468;

    // 0x141c88c42: mov rcx, r8
    rcx = v8481;

    // 0x141c88c49: mov rdi, r8
    rdi = v8481;

    // 0x141c88c68: mov r8, r14
    r8 = v8470;

    // 0x141c88c6b: xor r8, rsi
    r8 = v8525;

    // 0x141c88c72: mov rcx, r8
    rcx = v8536;

    // 0x141c88c79: mov rax, r8
    rax = v8536;

    // 0x141c88ca0: sub rdx, rbx
    rdx = v8596;

    // 0x141c88caa: imul rdx, rcx
    rdx = v8598;

    // 0x141c88cdc: mov r8, r14
    r8 = v8470;

    // 0x141c88cdf: xor r8, rdi
    r8 = v8668;

    // 0x141c88ce6: mov rcx, r8
    rcx = v8679;

    // 0x141c88ced: mov r9, r8
    r9 = v8679;

    // 0x141c88d28: mov r9, r14
    r9 = v8470;

    // 0x141c88d2b: xor r9, r8
    r9 = v8762;

    // 0x141c88d32: mov rcx, r9
    rcx = v8773;

    // 0x141c88d39: mov r10, r9
    r10 = v8773;

    // 0x141c88d72: mov r9, r14
    r9 = v8470;

    // 0x141c88d75: xor r9, r8
    r9 = v8849;

    // 0x141c88d7c: mov rcx, r9
    rcx = v8860;

    // 0x141c88d83: mov r15, r9
    r15 = v8860;

    // 0x141c88d93: mov r14, r11
    r14 = v8896;

    // 0x141c88dab: lea r10, [rbx + rdx]
    r10 = v8617;

    // 0x141c88daf: mov rax, r15
    rax = v8927;

    // 0x141c88db5: mov r8, qword ptr [rbp - 0x88]
    r8 = v3064;

    // 0x141c88dbc: mov rsi, r8
    rsi = v8957;

    // 0x141c88dc3: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6575;

    // 0x141c88dca: or r8, rdi
    r8 = v8968;

    // 0x141c88dd7: xor rdi, r9
    rdi = v8977;

    // 0x141c88dde: mov rcx, rdi
    rcx = v8986;

    // 0x141c88de5: mov r11, rdi
    r11 = v8986;

    // 0x141c88e11: add r10, rcx
    r10 = v8945;

    // 0x141c88e24: mov r15, qword ptr [rbp - 0x28]
    r15 = v7368;

    // 0x141c88e2b: mov rcx, r15
    rcx = v9086;

    // 0x141c88e3d: add r10, rcx
    r10 = v9058;

    // 0x141c88e60: mov r11, r12
    r11 = v7910;

    // 0x141c88e67: mov r12, rdi
    r12 = v9163;

    // 0x141c88e6a: sub r14, rcx
    r14 = v9076;

    // 0x141c88e6d: sub r14, rdi
    r14 = v9169;

    // 0x141c88e7a: xor rsi, rax
    rsi = v9185;

    // 0x141c88e81: mov rcx, rsi
    rcx = v9194;

    // 0x141c88e88: mov rdi, rsi
    rdi = v9194;

    // 0x141c88eaf: mov rax, rdi
    rax = v9234;

    // 0x141c88eb5: sub rax, r12
    rax = v9276;

    // 0x141c88eb8: sub rax, r14
    rax = v9284;

    // 0x141c88ec8: mov r15, rcx
    r15 = v9302;

    // 0x141c88ed5: mov rsi, r8
    rsi = v8970;

    // 0x141c88ed8: xor rsi, rdx
    rsi = v9312;

    // 0x141c88edf: mov rcx, rsi
    rcx = v9323;

    // 0x141c88ee6: mov rax, rsi
    rax = v9323;

    // 0x141c88efd: mov r9, r8
    r9 = v8970;

    // 0x141c88f00: xor r9, rdi
    r9 = v9359;

    // 0x141c88f07: mov rcx, r9
    rcx = v9370;

    // 0x141c88f0e: mov rsi, r9
    rsi = v9370;

    // 0x141c88f30: mov rdi, r8
    rdi = v8970;

    // 0x141c88f33: xor rdi, rdx
    rdi = v9421;

    // 0x141c88f3a: mov rcx, rdi
    rcx = v9432;

    // 0x141c88f41: mov r9, rdi
    r9 = v9432;

    // 0x141c88f58: mov rsi, rcx
    rsi = v9463;

    // 0x141c88f80: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3356;

    // 0x141c88f8f: mov rcx, rsi
    rcx = v9470;

    // 0x141c88fa2: mov rdi, r8
    rdi = v8970;

    // 0x141c88fa5: xor rdi, rsi
    rdi = v9556;

    // 0x141c88fac: mov rcx, rdi
    rcx = v9567;

    // 0x141c88fb3: mov r9, rdi
    r9 = v9567;

    // 0x141c88fe3: mov r9, rcx
    r9 = v9648;

    // 0x141c88ff4: xor r8, rsi
    r8 = v9654;

    // 0x141c88ffb: mov rcx, r8
    rcx = v9663;

    // 0x141c89002: mov rdi, r8
    rdi = v9663;

    // 0x141c8900f: mov rbx, r9
    rbx = v9692;

    // 0x141c8902a: sub rdi, r12
    rdi = v9730;

    // 0x141c8902d: sub rdi, r14
    rdi = v9749;

    // 0x141c89030: mov r8, r15
    r8 = v9541;

    // 0x141c8903a: sub rdi, r15
    rdi = v9757;

    // 0x141c8904a: add r10, r12
    r10 = v9121;

    // 0x141c8904d: add r10, r14
    r10 = v9796;

    // 0x141c8905a: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v3706;

    // 0x141c89061: mov rsi, r12
    rsi = v9814;

    // 0x141c89064: xor rsi, rax
    rsi = t177;

    // 0x141c89067: imul rsi, rax
    rsi = t178;

    // 0x141c8906b: mov rcx, rsi
    rcx = v9825;

    // 0x141c8906e: shr rcx, 0x3c
    rcx = t179;

    // 0x141c89072: mov rdi, rsi
    rdi = v9825;

    // 0x141c89075: shr rdi, 0x20
    rdi = t180;

    // 0x141c89079: shr rdi, cl
    rdi = t181;

    // 0x141c89086: mov r11, r12
    r11 = v9814;

    // 0x141c89089: xor r11, rdx
    r11 = t182;

    // 0x141c8908c: imul r11, rdx
    r11 = t183;

    // 0x141c89090: mov rcx, r11
    rcx = v9865;

    // 0x141c89093: shr rcx, 0x3c
    rcx = t184;

    // 0x141c89097: mov r15, r11
    r15 = v9865;

    // 0x141c8909a: shr r15, 0x20
    r15 = t185;

    // 0x141c8909e: shr r15, cl
    r15 = t186;

    // 0x141c890a1: xor rdi, rsi
    rdi = t187;

    // 0x141c890a4: imul rdi, rax
    rdi = t188;

    // 0x141c890a8: xor r15, r11
    r15 = t189;

    // 0x141c890ab: imul r15, rdx
    r15 = t190;

    // 0x141c890b3: mov rax, qword ptr [rbp - 0x18]
    rax = v3424;

    // 0x141c890bc: add r10, r8
    r10 = v9804;

    // 0x141c890bf: add r10, r9
    r10 = v9931;

    // 0x141c890d6: imul r8, rcx
    r8 = v9949;

    // 0x141c890da: xor r15, rdi
    r15 = t191;

    // 0x141c890ec: sete sil
    rsi = t192;

    // 0x141c890f0: and esi, eax
    rsi = t193;

    // 0x141c890fc: mov r11, r12
    r11 = v9814;

    // 0x141c890ff: xor r11, rax
    r11 = t194;

    // 0x141c89102: imul r11, rax
    r11 = t195;

    // 0x141c89106: mov rcx, r11
    rcx = v10019;

    // 0x141c89109: shr rcx, 0x3c
    rcx = t196;

    // 0x141c8910d: mov r15, r11
    r15 = v10019;

    // 0x141c89110: shr r15, 0x20
    r15 = t197;

    // 0x141c89114: shr r15, cl
    r15 = t198;

    // 0x141c89117: xor r15, r11
    r15 = t199;

    // 0x141c8911a: imul r15, rax
    r15 = t200;

    // 0x141c8911e: xor r15, rdi
    r15 = t201;

    // 0x141c89130: mov rax, qword ptr [rbp - 0x38]
    rax = v7252;

    // 0x141c89134: mov rcx, qword ptr [rbp - 0x190]
    rcx = v7439;

    // 0x141c89143: mov rax, qword ptr [rbp - 0x1b8]
    rax = v7275;

    // 0x141c8914a: mov rcx, qword ptr [rbp - 0x198]
    rcx = v7454;

    // 0x141c89159: sete bl
    rbx = t202;

    // 0x141c89166: mov rdx, r12
    rdx = v9814;

    // 0x141c89169: xor rdx, r11
    rdx = t203;

    // 0x141c8916c: imul rdx, r11
    rdx = t204;

    // 0x141c89170: mov rcx, rdx
    rcx = v10130;

    // 0x141c89173: shr rcx, 0x3c
    rcx = t205;

    // 0x141c89177: mov rax, rdx
    rax = v10130;

    // 0x141c8917a: shr rax, 0x20
    rax = t206;

    // 0x141c8917e: shr rax, cl
    rax = t207;

    // 0x141c89181: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v7386;

    // 0x141c89188: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v7473;

    // 0x141c89193: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7816;

    // 0x141c89197: mov r15, qword ptr [rbp - 0x10]
    r15 = v7424;

    // 0x141c8919b: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v7492;

    // 0x141c891a6: xor rax, rdx
    rax = t208;

    // 0x141c891a9: imul rax, r11
    rax = t209;

    // 0x141c891ad: xor rax, rdi
    rax = t210;

    // 0x141c891c0: sete r15b
    r15 = t211;

    // 0x141c891ce: xor r12, rax
    r12 = t212;

    // 0x141c891d1: imul r12, rax
    r12 = t213;

    // 0x141c891d5: mov rcx, r12
    rcx = v10237;

    // 0x141c891d8: shr rcx, 0x3c
    rcx = t214;

    // 0x141c891dc: mov r11, r12
    r11 = v10237;

    // 0x141c891df: shr r11, 0x20
    r11 = t215;

    // 0x141c891e3: shr r11, cl
    r11 = t216;

    // 0x141c891e6: and r15d, ebx
    r15 = t217;

    // 0x141c891e9: and r15d, esi
    r15 = t218;

    // 0x141c891ec: xor r11, r12
    r11 = t219;

    // 0x141c891ef: imul r11, rax
    r11 = t220;

    // 0x141c891f3: xor r11, rdi
    r11 = t221;

    // 0x141c891f6: sub r11, qword ptr [rbp - 0x170]
    r11 = v10293;

    // 0x141c891fd: sub r11, qword ptr [rbp - 0x178]
    r11 = t222;

    // 0x141c89204: sub r11, qword ptr [rbp - 0x168]
    r11 = v10308;

    // 0x141c8920b: sub r11, qword ptr [rbp - 0x160]
    r11 = v10316;

    // 0x141c89212: sub r11, qword ptr [rbp - 0x158]
    r11 = v10324;

    // 0x141c89219: sub r11, r14
    r11 = v10332;

    // 0x141c8921c: sub r11, qword ptr [rbp - 0x150]
    r11 = v10340;

    // 0x141c89223: sub r11, r9
    r11 = v10348;

    // 0x141c89226: sub r11, r8
    r11 = t223;

    // 0x141c89233: add rax, r11
    rax = t224;

    // 0x141c8924d: imul rax, r15
    rax = t225;

    // 0x141c89251: mov r12, r15
    r12 = v10275;

    // 0x141c89254: add rcx, rax
    rcx = t226;

    // 0x141c89260: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10104;

    // 0x141c89281: mov rsi, rdi
    rsi = v10435;

    // 0x141c89288: mov rax, rdi
    rax = v10435;

    // 0x141c8928b: mov r10, rdi
    r10 = v10435;

    // 0x141c892d7: mov r8, r10
    r8 = v10501;

    // 0x141c89340: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v3576;

    // 0x141c89347: sub rdx, rsi
    rdx = t227;

    // 0x141c8934a: add rdx, r9
    rdx = t228;

    // 0x141c8934d: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3334;

    // 0x141c89354: or rax, qword ptr [rbp - 0x1e8]
    rax = v3230;

    // 0x141c8935b: or rax, qword ptr [rbp - 0x100]
    rax = v3124;

    // 0x141c8936a: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4679;

    // 0x141c8938b: mov r9, qword ptr [rbp - 0x60]
    r9 = v3380;

    // 0x141c89398: mov r15, qword ptr [rbp - 0x18]
    r15 = v10087;

    // 0x141c8939f: mov rax, rsi
    rax = v10795;

    // 0x141c893a2: sub r15, rsi
    r15 = t229;

    // 0x141c893a5: sub r15, rdx
    r15 = v10915;

    // 0x141c893a8: mov r14, qword ptr [rbp - 0x50]
    r14 = v9957;

    // 0x141c893ac: imul r15, r14
    r15 = v10923;

    // 0x141c893b0: add r15, rdx
    r15 = v10933;

    // 0x141c893b3: add rax, r15
    rax = t230;

    // 0x141c893b6: neg r15
    r15 = t231;

    // 0x141c893b9: imul r15, r12
    r15 = t232;

    // 0x141c893bd: add r15, rax
    r15 = t233;

    // 0x141c893c0: mov r10, qword ptr [rbp - 0x90]
    r10 = v2792;

    // 0x141c893c7: lea eax, [r10 + 0x448]
    rax = t234;

    // 0x141c893ce: and eax, r13d
    rax = t235;

    // 0x141c893d4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2822;

    // 0x141c893d8: adc ecx, 0
    rcx = t236;

    // 0x141c893db: and r13d, ecx
    r13 = t237;

    // 0x141c893de: shl rcx, 0x1b
    rcx = t238;

    // 0x141c893e2: or rax, rcx
    rax = t239;

    // 0x141c893e5: mov edi, dword ptr [rbp - 0x48]
    rdi = t7;

    // 0x141c893eb: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2932;

    // 0x141c893f2: mov ecx, esi
    rcx = t240;

    // 0x141c893f4: adc cx, 0
    rcx = t241;

    // 0x141c89402: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v7971;

    // 0x141c89409: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v8097;

    // 0x141c89414: movzx ecx, cx
    rcx = t242;

    // 0x141c89417: shl rcx, 0x36
    rcx = t243;

    // 0x141c89425: and rax, rbx
    rax = t244;

    // 0x141c89428: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3589;

    // 0x141c8942f: sub rax, rdx
    rax = t245;

    // 0x141c89432: add rax, rcx
    rax = t246;

    // 0x141c89435: mov r11, r8
    r11 = v10874;

    // 0x141c89443: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3667;

    // 0x141c8944a: sub rcx, rdx
    rcx = t247;

    // 0x141c8944d: sub rcx, rax
    rcx = v11124;

    // 0x141c89450: imul rcx, r14
    rcx = v11132;

    // 0x141c89454: add rcx, rax
    rcx = v11140;

    // 0x141c89457: add rdx, rcx
    rdx = t248;

    // 0x141c8945a: neg rcx
    rcx = t249;

    // 0x141c89461: imul rcx, r12
    rcx = t250;

    // 0x141c89465: add rcx, rdx
    rcx = t251;

    // 0x141c8947c: add rax, r10
    rax = t252;

    // 0x141c8947f: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3602;

    // 0x141c89486: sub rdx, rax
    rdx = t253;

    // 0x141c89493: add rcx, rdx
    rcx = t254;

    // 0x141c894a4: or rdx, r12
    rdx = v10412;

    // 0x141c894a7: imul rdx, rcx
    rdx = t255;

    // 0x141c894b5: add rcx, rax
    rcx = t256;

    // 0x141c894b8: add rcx, rdx
    rcx = t257;

    // 0x141c894bf: mov rax, qword ptr [rbp - 0xc0]
    rax = v7666;

    // 0x141c894c6: shl rax, 0x1b
    rax = t258;

    // 0x141c894ca: mov r12, qword ptr [rbp - 0xc8]
    r12 = v7528;

    // 0x141c894d1: or r12, rax
    r12 = t259;

    // 0x141c894e0: mov rax, rsi
    rax = v11037;

    // 0x141c894e3: adc ax, 0
    rax = t260;

    // 0x141c894e7: and r12, rbx
    r12 = t261;

    // 0x141c894ea: movzx eax, ax
    rax = t262;

    // 0x141c894ed: shl rax, 0x36
    rax = t263;

    // 0x141c894f1: or r12, rax
    r12 = t264;

    // 0x141c894f4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10087;

    // 0x141c894fa: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v3615;

    // 0x141c89501: or eax, r9d
    rax = t265;

    // 0x141c89504: lea r8d, [rdx + r9]
    r8 = t266;

    // 0x141c89508: mov rbx, rdx
    rbx = v11377;

    // 0x141c8950b: mov edx, r8d
    rdx = t266;

    // 0x141c89511: shr r12, cl
    r12 = t267;

    // 0x141c89514: sub r12, qword ptr [rbp - 0x140]
    r12 = t268;

    // 0x141c89524: mov esi, r9d
    rsi = t269;

    // 0x141c89527: and esi, edi
    rsi = t270;

    // 0x141c89529: and edx, edi
    rdx = t271;

    // 0x141c8952e: mov rcx, r9
    rcx = v11381;

    // 0x141c89531: mov r11, r9
    r11 = v11381;

    // 0x141c89534: shr rcx, 0x18
    rcx = t272;

    // 0x141c89538: mov r10d, ecx
    r10 = t273;

    // 0x141c8953b: and r10d, edi
    r10 = t274;

    // 0x141c8953e: mov r14, rbx
    r14 = v11394;

    // 0x141c89541: mov r13, rbx
    r13 = v11394;

    // 0x141c89548: lea r9d, [r14 + rcx]
    r9 = t275;

    // 0x141c8954c: or ecx, r14d
    rcx = t276;

    // 0x141c8955b: seta bl
    rbx = t277;

    // 0x141c8955e: add r9d, eax
    r9 = t275;

    // 0x141c89561: mov edx, r9d
    rdx = t275;

    // 0x141c89564: and edx, edi
    rdx = t278;

    // 0x141c89569: sub r9d, ebx
    r9 = t279;

    // 0x141c8956c: and edi, r9d
    rdi = t280;

    // 0x141c8956f: shl r9, 0x18
    r9 = t281;

    // 0x141c89573: or r8, r9
    r8 = v11574;

    // 0x141c89576: shr r11, 0x30
    r11 = t282;

    // 0x141c8957a: mov r9, r13
    r9 = v11477;

    // 0x141c89584: or esi, r11d
    rsi = t283;

    // 0x141c895ac: seta al
    rax = t284;

    // 0x141c895af: add ecx, ebx
    rcx = t285;

    // 0x141c895b1: neg ecx
    rcx = t286;

    // 0x141c895bb: sete dl
    rdx = t287;

    // 0x141c895be: and edx, ebx
    rdx = t288;

    // 0x141c895c0: or edx, eax
    rdx = t289;

    // 0x141c895c2: add edx, esi
    rdx = t290;

    // 0x141c895c4: add r9d, r11d
    r9 = t291;

    // 0x141c895c7: add r9d, r10d
    r9 = t291;

    // 0x141c895ca: sub r9d, edx
    r9 = t292;

    // 0x141c895d7: and rcx, r8
    rcx = t293;

    // 0x141c895da: shl r9, 0x30
    r9 = t294;

    // 0x141c895de: mov rax, qword ptr [rbp - 0x140]
    rax = v3654;

    // 0x141c895e5: sub rcx, rax
    rcx = t295;

    // 0x141c895e8: add rcx, r9
    rcx = t296;

    // 0x141c895eb: sub rcx, r12
    rcx = v11797;

    // 0x141c895ee: mov r13, qword ptr [rbp - 0x50]
    r13 = v9957;

    // 0x141c895f2: imul rcx, r13
    rcx = v11805;

    // 0x141c895f6: add rcx, r12
    rcx = v11815;

    // 0x141c895f9: add rax, rcx
    rax = t297;

    // 0x141c895fc: neg rcx
    rcx = t298;

    // 0x141c895ff: mov r11, qword ptr [rbp - 0x38]
    r11 = v10412;

    // 0x141c89603: imul rcx, r11
    rcx = t299;

    // 0x141c89607: add rcx, rax
    rcx = t300;

    // 0x141c8960a: mov r10, qword ptr [rbp - 0x128]
    r10 = v2882;

    // 0x141c89611: mov r14, qword ptr [rbp - 0x130]
    r14 = v3918;

    // 0x141c89618: sub r14, r10
    r14 = v11859;

    // 0x141c89620: add r10, r14
    r10 = v11869;

    // 0x141c89623: mov rbx, qword ptr [rbp - 0x18]
    rbx = v10087;

    // 0x141c89627: sub rbx, r10
    rbx = v11881;

    // 0x141c8962a: mov rax, qword ptr [rbp - 0x28]
    rax = v9086;

    // 0x141c89632: add r14, rax
    r14 = v11893;

    // 0x141c89638: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9143;

    // 0x141c89643: sub rbx, rax
    rbx = v11883;

    // 0x141c89646: sub rbx, rdx
    rbx = v11919;

    // 0x141c89649: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9252;

    // 0x141c89659: add rdi, r8
    rdi = v11943;

    // 0x141c8965c: sub r14, r8
    r14 = v11905;

    // 0x141c8965f: mov r8, r14
    r8 = v11953;

    // 0x141c89662: mov r12, qword ptr [rbp - 0x78]
    r12 = v9523;

    // 0x141c8966a: sub rbx, rsi
    rbx = v11927;

    // 0x141c8966d: sub rbx, r8
    rbx = v11969;

    // 0x141c8967e: sub r9, r10
    r9 = v11987;

    // 0x141c89681: sub r9, rax
    r9 = v11994;

    // 0x141c89684: sub r9, rdx
    r9 = v12002;

    // 0x141c89687: sub r9, rsi
    r9 = v12010;

    // 0x141c8968a: mov rax, qword ptr [rbp - 0x20]
    rax = v9692;

    // 0x141c89692: sub r9, r8
    r9 = v12018;

    // 0x141c89699: sub r9, rbx
    r9 = v12032;

    // 0x141c896a9: add rdi, rax
    rdi = v12040;

    // 0x141c896ac: sub r14, rax
    r14 = v11953;

    // 0x141c896af: imul rdx, r13
    rdx = v11813;

    // 0x141c896b3: add rdi, rdx
    rdi = v12076;

    // 0x141c896b9: imul r14, r11
    r14 = t301;

    // 0x141c896bd: add r14, rdi
    r14 = t302;

    // 0x141c896c0: mov rax, qword ptr [rbp - 0x180]
    rax = v9630;

    // 0x141c896ce: mov r8, qword ptr [rbp - 0x200]
    r8 = v3693;

    // 0x141c896d5: mov r9, qword ptr [rbp - 0x70]
    r9 = v7816;

    // 0x141c896d9: sub r8, r9
    r8 = t303;

    // 0x141c896dc: mov rdx, r11
    rdx = v11843;

    // 0x141c896df: or rdx, r13
    rdx = t304;

    // 0x141c896e2: mov r11, r13
    r11 = v11813;

    // 0x141c896f6: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6970;

    // 0x141c8970a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4679;

    // 0x141c89717: mov r10, qword ptr [rbp - 0x88]
    r10 = v9143;

    // 0x141c8972a: mov rbx, r12
    rbx = v11963;

    // 0x141c89732: or rax, rdx
    rax = t305;

    // 0x141c89735: imul rax, r8
    rax = t306;

    // 0x141c89739: add rax, r9
    rax = t307;

    // 0x141c8973c: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3719;

    // 0x141c89743: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7050;

    // 0x141c8974a: sub rsi, rdx
    rsi = t308;

    // 0x141c89755: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10104;

    // 0x141c89759: sub rdi, rdx
    rdi = t308;

    // 0x141c8975c: sub rdi, rsi
    rdi = v12260;

    // 0x141c8975f: imul rdi, r11
    rdi = v12268;

    // 0x141c89763: add rdi, rsi
    rdi = v12276;

    // 0x141c89766: add rdx, rdi
    rdx = t309;

    // 0x141c89769: neg rdi
    rdi = t310;

    // 0x141c8976c: imul rdi, qword ptr [rbp - 0x38]
    rdi = t311;

    // 0x141c89771: add rdi, rdx
    rdi = t312;

    // 0x141c89774: mov r8, rdi
    r8 = v12308;

    // 0x141c89777: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8829;

    // 0x141c8978f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3563;

    // 0x141c897a0: mov r12, qword ptr [rbp - 0x210]
    r12 = v2673;

    // 0x141c897a7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10414;

    // 0x141c897b4: mov rdi, qword ptr [rbp - 0x110]
    rdi = v11183;

    // 0x141c897c0: mov rdi, qword ptr [rbp - 0x40]
    rdi = v11280;

    // 0x141c897e9: setne al
    rax = t313;

    // 0x141c897ec: or al, r13b
    rax = t313;

    // 0x141c897f2: or rax, r10
    rax = v12451;

    // 0x141c897f5: imul rax, rdx
    rax = v12331;

    // 0x141c897f9: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9234;

    // 0x141c89806: mov rdx, rcx
    rdx = v12474;

    // 0x141c89827: add rdx, rcx
    rdx = v12496;

    // 0x141c8985f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8578;

    // 0x141c89866: imul r11, rsi
    r11 = v12558;

    // 0x141c8987c: sub r11, rcx
    r11 = v12568;

    // 0x141c89892: sub r11, rdi
    r11 = v12586;

    // 0x141c898a7: sub r11, r8
    r11 = v12602;

    // 0x141c898b3: imul rsi, rdx
    rsi = v12610;

    // 0x141c898b7: sub r11, r9
    r11 = v12618;

    // 0x141c898c1: sub r11, rdx
    r11 = v12636;

    // 0x141c898cc: sub r11, rax
    r11 = v12656;

    // 0x141c898dc: imul r10, qword ptr [rbp - 0x50]
    r10 = v12686;

    // 0x141c898e4: mov rbx, r11
    rbx = v12698;

    // 0x141c898f4: imul r11, qword ptr [rbp - 0x38]
    r11 = t314;

    // 0x141c89900: add rsi, rcx
    rsi = v12722;

    // 0x141c89903: add rsi, rdi
    rsi = v12730;

    // 0x141c89906: add rsi, r8
    rsi = v12738;

    // 0x141c89909: add rsi, r9
    rsi = v12746;

    // 0x141c8990c: add rsi, rdx
    rsi = v12754;

    // 0x141c8990f: add rsi, rax
    rsi = v12762;

    // 0x141c89915: add rsi, r11
    rsi = t315;

    // 0x141c89922: add rax, rsi
    rax = t316;

    // 0x141c89925: add rax, qword ptr [rbp - 0x10]
    rax = t317;

    // 0x141c89930: pop rbp
    rbp = v2057;

    // 0x1403e5c82: mov rsp, r12
    rsp = v12346;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10965;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12372;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12385;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11849;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12100;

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
    r10 = v12234;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12316;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12844;

    // 0x14014ff7b: mov rax, rcx
    rax = v12838;

    // 0x14014ff88: mov r10, rsi
    r10 = v12972;

    // 0x14014ff8b: imul r10, r8
    r10 = t318;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12980;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t319;

    // 0x14014ff96: mov rcx, r10
    rcx = v12980;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t320;

    // 0x14014ff9d: shr rbx, cl
    rbx = t321;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12894;

    // 0x14014ffa3: xor rbx, r10
    rbx = t322;

    // 0x14014ffa6: imul rbx, r8
    rbx = t323;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t324;

    // 0x14014ffad: shl rax, 0x30
    rax = t325;

    // 0x14014ffb1: or rax, r9
    rax = t326;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t327;

    // 0x14014ffc9: neg rcx
    rcx = t328;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t329;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t330;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t331;

    // 0x14014fff8: imul rdx, rbx
    rdx = t332;

    // 0x140150003: sub r9, rdx
    r9 = t333;

    // 0x140150006: mov rdx, rax
    rdx = v13036;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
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
    *(uint8_t*)0x7fff001fee77 = t341;
    *(uint8_t*)0x7fff001fee76 = t342;
    *(uint8_t*)0x7fff001fee75 = t343;
    *(uint8_t*)0x7fff001fee74 = t344;
    *(uint8_t*)0x7fff001fee73 = t345;
    *(uint8_t*)0x7fff001fee72 = t346;
    *(uint8_t*)0x7fff001fee71 = t347;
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
    *(uint8_t*)0x7fff001fee97 = t348;
    *(uint8_t*)0x7fff001fee96 = t349;
    *(uint8_t*)0x7fff001fee95 = t350;
    *(uint8_t*)0x7fff001fee94 = t351;
    *(uint8_t*)0x7fff001fee93 = t352;
    *(uint8_t*)0x7fff001fee92 = t353;
    *(uint8_t*)0x7fff001fee91 = t354;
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
    *(uint8_t*)0x7fff001feecf = t355;
    *(uint8_t*)0x7fff001feece = t356;
    *(uint8_t*)0x7fff001feecd = t357;
    *(uint8_t*)0x7fff001feecc = t358;
    *(uint8_t*)0x7fff001feecb = t359;
    *(uint8_t*)0x7fff001feeca = t360;
    *(uint8_t*)0x7fff001feec9 = t361;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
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

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t376;
    *(uint8_t*)0x7fff001fef3e = t377;
    *(uint8_t*)0x7fff001fef3d = t378;
    *(uint8_t*)0x7fff001fef3c = t379;
    *(uint8_t*)0x7fff001fef3b = t380;
    *(uint8_t*)0x7fff001fef3a = t381;
    *(uint8_t*)0x7fff001fef39 = t382;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t383;
    *(uint8_t*)0x7fff001fef46 = t384;
    *(uint8_t*)0x7fff001fef45 = t385;
    *(uint8_t*)0x7fff001fef44 = t386;
    *(uint8_t*)0x7fff001fef43 = t387;
    *(uint8_t*)0x7fff001fef42 = t388;
    *(uint8_t*)0x7fff001fef41 = t389;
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
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t397;
    *(uint8_t*)0x7fff001fef96 = t398;
    *(uint8_t*)0x7fff001fef95 = t399;
    *(uint8_t*)0x7fff001fef94 = t400;
    *(uint8_t*)0x7fff001fef93 = t401;
    *(uint8_t*)0x7fff001fef92 = t402;
    *(uint8_t*)0x7fff001fef91 = t403;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t404;
    *(uint8_t*)0x7fff001fef9e = t405;
    *(uint8_t*)0x7fff001fef9d = t406;
    *(uint8_t*)0x7fff001fef9c = t407;
    *(uint8_t*)0x7fff001fef9b = t408;
    *(uint8_t*)0x7fff001fef9a = t409;
    *(uint8_t*)0x7fff001fef99 = t410;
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
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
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

    // 0x1404296f5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14146561e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14146562f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c87b3f: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c87b57: mov ecx, r9d
    *(bytes<0>*)<sym> = t418;

    // 0x141c87b5a: and ecx, edi
    *(bytes<0>*)<sym> = t419;

    // 0x141c87b5e: lea ebx, [r9 + 0x4f0]
    *(bytes<0>*)<sym> = t420;

    // 0x141c87b65: and ebx, edi
    *(bytes<0>*)<sym> = t421;

    // 0x141c87b6e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t422;
    *(uint8_t*)0x7fff001fedf6 = t423;
    *(uint8_t*)0x7fff001fedf5 = t424;
    *(uint8_t*)0x7fff001fedf4 = t425;
    *(uint8_t*)0x7fff001fedf3 = t426;
    *(uint8_t*)0x7fff001fedf2 = t427;
    *(uint8_t*)0x7fff001fedf1 = t428;
    *(uint64_t*)0x7fff001fedf0 = v2822;

    // 0x141c87b72: mov eax, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x141c87b74: and eax, edi
    *(bytes<0>*)<sym> = t430;

    // 0x141c87b78: cmp ebx, esi
    *(bytes<0>*)<sym> = t431;

    // 0x141c87b7d: mov dword ptr [rbp - 8], esi
    *(uint8_t*)0x7fff001fee2b = t432;
    *(uint8_t*)0x7fff001fee2a = t433;
    *(uint8_t*)0x7fff001fee29 = t434;
    *(uint32_t*)0x7fff001fee28 = v2799;

    // 0x141c87b80: mov eax, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x141c87b82: adc eax, 0
    *(bytes<0>*)<sym> = t435;

    // 0x141c87b8d: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2882;

    // 0x141c87b96: and ecx, edi
    *(bytes<0>*)<sym> = t436;

    // 0x141c87ba2: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t437;
    *(uint8_t*)0x7fff001feda6 = t438;
    *(uint8_t*)0x7fff001feda5 = t439;
    *(uint8_t*)0x7fff001feda4 = t440;
    *(uint8_t*)0x7fff001feda3 = t441;
    *(uint8_t*)0x7fff001feda2 = t442;
    *(uint8_t*)0x7fff001feda1 = t443;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x141c87bad: cmp ecx, edx
    *(bytes<0>*)<sym> = t444;

    // 0x141c87bb2: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = t445;
    *(uint8_t*)0x7fff001fedea = t446;
    *(uint8_t*)0x7fff001fede9 = t447;
    *(uint8_t*)0x7fff001fede8 = t448;
    *(uint32_t*)0x7fff001fede8 = v2843;

    // 0x141c87bb5: mov eax, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x141c87bb8: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t450;
    *(uint8_t*)0x7fff001fed2e = t451;
    *(uint8_t*)0x7fff001fed2d = t452;
    *(uint8_t*)0x7fff001fed2c = t453;
    *(uint8_t*)0x7fff001fed2b = t454;
    *(uint8_t*)0x7fff001fed2a = t455;
    *(uint8_t*)0x7fff001fed29 = t456;
    *(uint64_t*)0x7fff001fed28 = v2932;

    // 0x141c87bc3: movzx eax, ax
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x141c87c52: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3124;

    // 0x141c87c69: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3064;

    // 0x141c87c95: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3120;

    // 0x141c87ca6: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3230;

    // 0x141c87cf8: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3334;

    // 0x141c87d10: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3356;

    // 0x141c87d1c: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xfd;
    *(uint8_t*)0x7fff001fedd6 = 0x9b;
    *(uint8_t*)0x7fff001fedd5 = 0xd6;
    *(uint8_t*)0x7fff001fedd4 = 0xfc;
    *(uint8_t*)0x7fff001fedd3 = 0x46;
    *(uint8_t*)0x7fff001fedd2 = 0x96;
    *(uint8_t*)0x7fff001fedd1 = 0x76;
    *(uint64_t*)0x7fff001fedd0 = v3380;

    // 0x141c87d2a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3350b712bfc1c023;

    // 0x141c87d2d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141c87d3d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3350b712bfc1c024;

    // 0x141c87d47: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3424;

    // 0x141c87d57: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbe00892560436c0c;

    // 0x141c87d5e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3456;

    // 0x141c87d6c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbe00892560436c0b;

    // 0x141c87d72: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141c87d82: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t459;
    *(uint8_t*)0x7fff001fedfe = t460;
    *(uint8_t*)0x7fff001fedfd = t461;
    *(uint8_t*)0x7fff001fedfc = t462;
    *(uint8_t*)0x7fff001fedfb = t463;
    *(uint8_t*)0x7fff001fedfa = t464;
    *(uint8_t*)0x7fff001fedf9 = t465;
    *(uint64_t*)0x7fff001fedf8 = v3042;

    // 0x141c87d9c: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3533;

    // 0x141c87da0: mov qword ptr [rbp - 0x210], r12
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xee;
    *(uint64_t*)0x7fff001fec20 = v2673;

    // 0x141c87dab: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0xcc;
    *(uint8_t*)0x7fff001fecee = 0x4f;
    *(uint8_t*)0x7fff001feced = 0xac;
    *(uint8_t*)0x7fff001fecec = 0xde;
    *(uint8_t*)0x7fff001feceb = 0xdd;
    *(uint8_t*)0x7fff001fecea = 0xde;
    *(uint8_t*)0x7fff001fece9 = 0xfc;
    *(uint64_t*)0x7fff001fece8 = v3563;

    // 0x141c87db7: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t466;
    *(uint8_t*)0x7fff001fec5e = t467;
    *(uint8_t*)0x7fff001fec5d = t468;
    *(uint8_t*)0x7fff001fec5c = t469;
    *(uint8_t*)0x7fff001fec5b = t470;
    *(uint8_t*)0x7fff001fec5a = t471;
    *(uint8_t*)0x7fff001fec59 = t472;
    *(uint64_t*)0x7fff001fec58 = v3576;

    // 0x141c87dc3: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t473;
    *(uint8_t*)0x7fff001fec46 = t474;
    *(uint8_t*)0x7fff001fec45 = t475;
    *(uint8_t*)0x7fff001fec44 = t476;
    *(uint8_t*)0x7fff001fec43 = t477;
    *(uint8_t*)0x7fff001fec42 = t478;
    *(uint8_t*)0x7fff001fec41 = t479;
    *(uint64_t*)0x7fff001fec40 = v3589;

    // 0x141c87dcf: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3602;

    // 0x141c87ddb: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t480;
    *(uint8_t*)0x7fff001fec3e = t481;
    *(uint8_t*)0x7fff001fec3d = t482;
    *(uint8_t*)0x7fff001fec3c = t483;
    *(uint8_t*)0x7fff001fec3b = t484;
    *(uint8_t*)0x7fff001fec3a = t485;
    *(uint8_t*)0x7fff001fec39 = t486;
    *(uint64_t*)0x7fff001fec38 = v3615;

    // 0x141c87dea: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3628;

    // 0x141c87df6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3641;

    // 0x141c87e05: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t487;
    *(uint8_t*)0x7fff001fecf6 = t488;
    *(uint8_t*)0x7fff001fecf5 = t489;
    *(uint8_t*)0x7fff001fecf4 = t490;
    *(uint8_t*)0x7fff001fecf3 = t491;
    *(uint8_t*)0x7fff001fecf2 = t492;
    *(uint8_t*)0x7fff001fecf1 = t493;
    *(uint64_t*)0x7fff001fecf0 = v3654;

    // 0x141c87e14: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t494;
    *(uint8_t*)0x7fff001fed26 = t495;
    *(uint8_t*)0x7fff001fed25 = t496;
    *(uint8_t*)0x7fff001fed24 = t497;
    *(uint8_t*)0x7fff001fed23 = t498;
    *(uint8_t*)0x7fff001fed22 = t499;
    *(uint8_t*)0x7fff001fed21 = t500;
    *(uint64_t*)0x7fff001fed20 = v3667;

    // 0x141c87e23: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t501;
    *(uint8_t*)0x7fff001fedc6 = t502;
    *(uint8_t*)0x7fff001fedc5 = t503;
    *(uint8_t*)0x7fff001fedc4 = t504;
    *(uint8_t*)0x7fff001fedc3 = t505;
    *(uint8_t*)0x7fff001fedc2 = t506;
    *(uint8_t*)0x7fff001fedc1 = t507;
    *(uint64_t*)0x7fff001fedc0 = v3680;

    // 0x141c87e2f: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3693;

    // 0x141c87e3e: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t508;
    *(uint8_t*)0x7fff001fec66 = t509;
    *(uint8_t*)0x7fff001fec65 = t510;
    *(uint8_t*)0x7fff001fec64 = t511;
    *(uint8_t*)0x7fff001fec63 = t512;
    *(uint8_t*)0x7fff001fec62 = t513;
    *(uint8_t*)0x7fff001fec61 = t514;
    *(uint64_t*)0x7fff001fec60 = v3706;

    // 0x141c87e4d: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t515;
    *(uint8_t*)0x7fff001fec2e = t516;
    *(uint8_t*)0x7fff001fec2d = t517;
    *(uint8_t*)0x7fff001fec2c = t518;
    *(uint8_t*)0x7fff001fec2b = t519;
    *(uint8_t*)0x7fff001fec2a = t520;
    *(uint8_t*)0x7fff001fec29 = t521;
    *(uint64_t*)0x7fff001fec28 = v3719;

    // 0x141c87e58: lea edi, [r9 + 0x510]
    *(bytes<0>*)<sym> = t522;

    // 0x141c87e64: and edi, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x141c87e66: cmp edi, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x141c87e6d: adc eax, 0
    *(bytes<0>*)<sym> = t525;

    // 0x141c87e79: and ecx, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x141c87e81: cmp ecx, r13d
    *(bytes<0>*)<sym> = t527;

    // 0x141c87e84: mov eax, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x141c87e8b: movzx eax, ax
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x141c87ea2: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t530;
    *(uint8_t*)0x7fff001fed3e = t531;
    *(uint8_t*)0x7fff001fed3d = t532;
    *(uint8_t*)0x7fff001fed3c = t533;
    *(uint8_t*)0x7fff001fed3b = t534;
    *(uint8_t*)0x7fff001fed3a = t535;
    *(uint8_t*)0x7fff001fed39 = t536;
    *(uint64_t*)0x7fff001fed38 = v3831;

    // 0x141c87ece: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3897;

    // 0x141c87ee3: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3929;

    // 0x141c87ef0: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141c87efd: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x141c87f05: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c87f0a: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3998;

    // 0x141c87f1a: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3918;

    // 0x141c87f2b: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c87f3a: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3989;

    // 0x141c87f45: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v4095;

    // 0x141c87f4e: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c87f73: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c87f84: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c87faf: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v4259;

    // 0x141c880d9: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4679;

    // 0x141c880e7: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v4694;

    // 0x141c88122: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v4758;

    // 0x141c88130: lea eax, [r8 + 0x508]
    *(bytes<0>*)<sym> = t537;

    // 0x141c8813c: and eax, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x141c8813e: cmp eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t539;

    // 0x141c88145: mov edx, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x141c88148: adc edx, 0
    *(bytes<0>*)<sym> = t541;

    // 0x141c88154: and esi, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x141c88156: cmp esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t543;

    // 0x141c88160: mov edx, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x141c8816b: movzx ecx, dx
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x141c88197: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t547;
    *(uint8_t*)0x7fff001fee06 = t548;
    *(uint8_t*)0x7fff001fee05 = t549;
    *(uint8_t*)0x7fff001fee04 = t550;
    *(uint8_t*)0x7fff001fee03 = t551;
    *(uint8_t*)0x7fff001fee02 = t552;
    *(uint8_t*)0x7fff001fee01 = t553;
    *(uint64_t*)0x7fff001fee00 = v4915;

    // 0x141c881eb: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x683 = 0x0;
    *(uint8_t*)0x682 = 0x0;
    *(uint8_t*)0x681 = 0x0;
    *(uint8_t*)0x680 = 0x1;
    *(uint32_t*)0x680 = 0x1;

    // 0x141c881f3: lea r12d, [r8 + rax]
    *(bytes<0>*)<sym> = t554;

    // 0x141c881fc: and r12d, edi
    *(bytes<0>*)<sym> = t555;

    // 0x141c88201: cmp r12d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x141c88207: lea eax, [rcx + r11]
    *(bytes<0>*)<sym> = t557;

    // 0x141c88217: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t558;

    // 0x141c8821f: and edx, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x141c88221: add edx, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x141c88244: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t561;
    *(uint8_t*)0x7fff001fed8e = t562;
    *(uint8_t*)0x7fff001fed8d = t563;
    *(uint8_t*)0x7fff001fed8c = t564;
    *(uint8_t*)0x7fff001fed8b = t565;
    *(uint8_t*)0x7fff001fed8a = t566;
    *(uint8_t*)0x7fff001fed89 = t567;
    *(uint64_t*)0x7fff001fed88 = v5163;

    // 0x141c8824d: test r15, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c8825d: cmp dword ptr [rbp - 0xc0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c88268: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c8827d: cmp dword ptr [rbp - 0x44], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c88297: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v4859;

    // 0x141c882ad: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c882bf: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c884a1: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x68f = t568;
    *(uint8_t*)0x68e = t569;
    *(uint8_t*)0x68d = t570;
    *(uint8_t*)0x68c = t571;
    *(uint8_t*)0x68b = t572;
    *(uint8_t*)0x68a = t573;
    *(uint8_t*)0x689 = t574;
    *(uint64_t*)0x688 = v5967;

    // 0x141c884b1: lea ecx, [r10 + rdx]
    *(bytes<0>*)<sym> = t575;

    // 0x141c884ba: and ecx, esi
    *(bytes<0>*)<sym> = t576;

    // 0x141c884be: cmp ecx, edx
    *(bytes<0>*)<sym> = t577;

    // 0x141c884c8: lea edx, [rsi + r8]
    *(bytes<0>*)<sym> = t578;

    // 0x141c884d8: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t579;

    // 0x141c884e2: and edi, esi
    *(bytes<0>*)<sym> = t580;

    // 0x141c884eb: add edi, r14d
    *(bytes<0>*)<sym> = t581;

    // 0x141c8854c: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c88554: test dword ptr [rbp - 0x10], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c8856f: lea ecx, [r10 + 0x3da]
    *(bytes<0>*)<sym> = t582;

    // 0x141c8857b: and ecx, edi
    *(bytes<0>*)<sym> = t583;

    // 0x141c88581: cmp ecx, r9d
    *(bytes<0>*)<sym> = t584;

    // 0x141c88584: mov edx, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x141c88587: adc edx, 0
    *(bytes<0>*)<sym> = t586;

    // 0x141c88593: and esi, edi
    *(bytes<0>*)<sym> = t587;

    // 0x141c8859e: cmp esi, ebx
    *(bytes<0>*)<sym> = t588;

    // 0x141c885a3: mov edx, edi
    *(bytes<0>*)<sym> = t589;

    // 0x141c885a9: movzx edx, dx
    *(bytes<0>*)<sym> = t590;
    *(bytes<0>*)<sym> = t591;

    // 0x141c885e4: mov word ptr [rsi + rcx], ax
    *(uint16_t*)0x7fff001fed10 = 0x0;

    // 0x141c885f0: lea eax, [r10 + rcx]
    *(bytes<0>*)<sym> = t592;

    // 0x141c885f4: and eax, r13d
    *(bytes<0>*)<sym> = t593;

    // 0x141c885f9: cmp eax, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x141c885fe: lea ecx, [rdx + r8]
    *(bytes<0>*)<sym> = t595;

    // 0x141c88611: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t596;

    // 0x141c8861b: and esi, edx
    *(bytes<0>*)<sym> = t597;

    // 0x141c8861d: add esi, edi
    *(bytes<0>*)<sym> = t598;

    // 0x141c88643: lea eax, [r11 + 0x4e8]
    *(bytes<0>*)<sym> = t599;

    // 0x141c8864a: and eax, r13d
    *(bytes<0>*)<sym> = t600;

    // 0x141c8864d: cmp eax, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x141c88650: mov ecx, r10d
    *(bytes<0>*)<sym> = t602;

    // 0x141c88653: adc ecx, 0
    *(bytes<0>*)<sym> = t603;

    // 0x141c8865f: and edx, r13d
    *(bytes<0>*)<sym> = t604;

    // 0x141c88662: cmp edx, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x141c88664: mov ecx, r8d
    *(bytes<0>*)<sym> = t606;

    // 0x141c8866b: movzx esi, cx
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x141c886f4: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v6575;

    // 0x141c8872f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0x3f;
    *(uint8_t*)0x7fff001fed3d = 0x2b;
    *(uint8_t*)0x7fff001fed3c = 0x5b;
    *(uint8_t*)0x7fff001fed3b = 0xf7;
    *(uint8_t*)0x7fff001fed3a = 0x7a;
    *(uint8_t*)0x7fff001fed39 = 0xb7;
    *(uint64_t*)0x7fff001fed38 = v6890;

    // 0x141c88776: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x10;
    *(uint8_t*)0x7fff001fed4e = 0x86;
    *(uint8_t*)0x7fff001fed4d = 0x34;
    *(uint8_t*)0x7fff001fed4c = 0xec;
    *(uint8_t*)0x7fff001fed4b = 0x3b;
    *(uint8_t*)0x7fff001fed4a = 0x36;
    *(uint8_t*)0x7fff001fed49 = 0x63;
    *(uint64_t*)0x7fff001fed48 = v6970;

    // 0x141c8879a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7009;

    // 0x141c887af: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7050;

    // 0x141c887e4: mov dword ptr [rcx + r14], eax
    *(uint8_t*)0x693 = t609;
    *(uint8_t*)0x692 = t610;
    *(uint8_t*)0x691 = t611;
    *(uint8_t*)0x690 = t612;
    *(uint32_t*)0x690 = t613;

    // 0x141c88873: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v7252;

    // 0x141c8887e: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xed;
    *(uint64_t*)0x7fff001fec78 = v7275;

    // 0x141c888e7: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0xff;
    *(uint8_t*)0x7fff001fec86 = 0xff;
    *(uint8_t*)0x7fff001fec85 = 0xff;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0xff;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xff;
    *(uint64_t*)0x7fff001fec80 = v7386;

    // 0x141c888f2: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v7368;

    // 0x141c888fd: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7424;

    // 0x141c88905: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0xff;
    *(uint8_t*)0x7fff001feca6 = 0xff;
    *(uint8_t*)0x7fff001feca5 = 0x80;
    *(uint8_t*)0x7fff001feca4 = 0x2;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x13;
    *(uint8_t*)0x7fff001feca1 = 0x8d;
    *(uint64_t*)0x7fff001feca0 = v7439;

    // 0x141c88910: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0x80;
    *(uint8_t*)0x7fff001fec9c = 0x2;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x13;
    *(uint8_t*)0x7fff001fec99 = 0x8e;
    *(uint64_t*)0x7fff001fec98 = v7454;

    // 0x141c88921: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xed;
    *(uint64_t*)0x7fff001fec90 = v7473;

    // 0x141c8892b: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xed;
    *(uint64_t*)0x7fff001fec88 = v7492;

    // 0x141c88939: lea ecx, [rsi + 0x648]
    *(bytes<0>*)<sym> = t614;

    // 0x141c88946: and edi, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x141c8894b: or ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t616;

    // 0x141c88951: lea edi, [rsi + 0x4000647]
    *(bytes<0>*)<sym> = t617;

    // 0x141c88957: and edi, ebx
    *(bytes<0>*)<sym> = t618;

    // 0x141c88959: neg ecx
    *(bytes<0>*)<sym> = t619;

    // 0x141c8895b: lea r11d, [rsi + rcx]
    *(bytes<0>*)<sym> = t620;

    // 0x141c8895f: add r11d, 0x4000647
    *(bytes<0>*)<sym> = t621;

    // 0x141c88966: and r11d, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x141c88970: cmp r8d, edi
    *(bytes<0>*)<sym> = t623;

    // 0x141c88976: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t624;
    *(uint8_t*)0x7fff001fed6e = t625;
    *(uint8_t*)0x7fff001fed6d = t626;
    *(uint8_t*)0x7fff001fed6c = t627;
    *(uint8_t*)0x7fff001fed6b = t628;
    *(uint8_t*)0x7fff001fed6a = t629;
    *(uint8_t*)0x7fff001fed69 = t630;
    *(uint64_t*)0x7fff001fed68 = v7528;

    // 0x141c88982: cmp r11d, edi
    *(bytes<0>*)<sym> = t631;

    // 0x141c88989: mov edi, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x141c8898b: sub edi, esi
    *(bytes<0>*)<sym> = t633;

    // 0x141c88997: cmp r9d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t634;

    // 0x141c8899f: adc r8d, 0
    *(bytes<0>*)<sym> = t635;

    // 0x141c889a3: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t636;
    *(uint8_t*)0x7fff001fed76 = t637;
    *(uint8_t*)0x7fff001fed75 = t638;
    *(uint8_t*)0x7fff001fed74 = t639;
    *(uint8_t*)0x7fff001fed73 = t640;
    *(uint8_t*)0x7fff001fed72 = t641;
    *(uint8_t*)0x7fff001fed71 = t642;
    *(uint64_t*)0x7fff001fed70 = v7666;

    // 0x141c889ad: and ebx, edx
    *(bytes<0>*)<sym> = t643;

    // 0x141c889af: mov dword ptr [rbp - 0x44], ebx
    *(uint8_t*)0x7fff001fedef = t644;
    *(uint8_t*)0x7fff001fedee = t645;
    *(uint8_t*)0x7fff001feded = t646;
    *(uint8_t*)0x7fff001fedec = t647;
    *(uint32_t*)0x7fff001fedec = v7687;

    // 0x141c889b5: and ebx, 0x1f
    *(bytes<0>*)<sym> = t648;

    // 0x141c889b8: add ecx, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x141c889bd: cmp edi, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x141c889c5: mov r9d, esi
    *(bytes<0>*)<sym> = t651;

    // 0x141c889c8: add r9d, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x141c889cf: and edi, esi
    *(bytes<0>*)<sym> = t653;

    // 0x141c889d1: or edi, r8d
    *(bytes<0>*)<sym> = t654;

    // 0x141c889d4: cmp ecx, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x141c889da: neg edi
    *(bytes<0>*)<sym> = t656;

    // 0x141c889f0: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t657;
    *(uint8_t*)0x7fff001fedc6 = t658;
    *(uint8_t*)0x7fff001fedc5 = t659;
    *(uint8_t*)0x7fff001fedc4 = t660;
    *(uint8_t*)0x7fff001fedc3 = t661;
    *(uint8_t*)0x7fff001fedc2 = t662;
    *(uint8_t*)0x7fff001fedc1 = t663;
    *(uint64_t*)0x7fff001fedc0 = v7816;

    // 0x141c88a71: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x17;
    *(uint8_t*)0x7fff001fec6e = 0xc5;
    *(uint8_t*)0x7fff001fec6d = 0xe2;
    *(uint8_t*)0x7fff001fec6c = 0x88;
    *(uint8_t*)0x7fff001fec6b = 0x1b;
    *(uint8_t*)0x7fff001fec6a = 0xf8;
    *(uint8_t*)0x7fff001fec69 = 0xd4;
    *(uint64_t*)0x7fff001fec68 = v7971;

    // 0x141c88ae7: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x40;
    *(uint8_t*)0x7fff001fec72 = 0x14;
    *(uint8_t*)0x7fff001fec71 = 0xff;
    *(uint64_t*)0x7fff001fec70 = v8097;

    // 0x141c88c1a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8420e04a603ba89e;

    // 0x141c88c8f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8578;

    // 0x141c88ca3: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8510;

    // 0x141c88cae: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0xe7;
    *(uint8_t*)0x7fff001fecbe = 0x56;
    *(uint8_t*)0x7fff001fecbd = 0xa;
    *(uint8_t*)0x7fff001fecbc = 0x80;
    *(uint8_t*)0x7fff001fecbb = 0x48;
    *(uint8_t*)0x7fff001fecba = 0x40;
    *(uint8_t*)0x7fff001fecb9 = 0x64;
    *(uint64_t*)0x7fff001fecb8 = v8617;

    // 0x141c88cc7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x12;
    *(uint8_t*)0x7fff001fed66 = 0x96;
    *(uint8_t*)0x7fff001fed65 = 0x92;
    *(uint8_t*)0x7fff001fed64 = 0xd9;
    *(uint8_t*)0x7fff001fed63 = 0x99;
    *(uint8_t*)0x7fff001fed62 = 0xf6;
    *(uint8_t*)0x7fff001fed61 = 0x52;
    *(uint64_t*)0x7fff001fed60 = v8648;

    // 0x141c88d13: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xc5;
    *(uint8_t*)0x7fff001fed7e = 0xee;
    *(uint8_t*)0x7fff001fed7d = 0x52;
    *(uint8_t*)0x7fff001fed7c = 0xba;
    *(uint8_t*)0x7fff001fed7b = 0xfc;
    *(uint8_t*)0x7fff001fed7a = 0xfd;
    *(uint8_t*)0x7fff001fed79 = 0x38;
    *(uint64_t*)0x7fff001fed78 = v8742;

    // 0x141c88d5d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x6b;
    *(uint8_t*)0x7fff001fed8e = 0x51;
    *(uint8_t*)0x7fff001fed8d = 0x34;
    *(uint8_t*)0x7fff001fed8c = 0xa5;
    *(uint8_t*)0x7fff001fed8b = 0x64;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xcb;
    *(uint64_t*)0x7fff001fed88 = v8829;

    // 0x141c88d96: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8896;

    // 0x141c88da4: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x11;
    *(uint8_t*)0x7fff001fed86 = 0xb5;
    *(uint8_t*)0x7fff001fed85 = 0x4;
    *(uint8_t*)0x7fff001fed84 = 0x76;
    *(uint8_t*)0x7fff001fed83 = 0xe5;
    *(uint8_t*)0x7fff001fed82 = 0xed;
    *(uint8_t*)0x7fff001fed81 = 0x5b;
    *(uint64_t*)0x7fff001fed80 = v8927;

    // 0x141c88e0a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9043;

    // 0x141c88e2e: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9086;

    // 0x141c88e36: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9106;

    // 0x141c88e59: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9143;

    // 0x141c88e9d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x5;
    *(uint8_t*)0x7fff001fed56 = 0x10;
    *(uint8_t*)0x7fff001fed55 = 0x47;
    *(uint8_t*)0x7fff001fed54 = 0x50;
    *(uint8_t*)0x7fff001fed53 = 0xe4;
    *(uint8_t*)0x7fff001fed52 = 0x56;
    *(uint8_t*)0x7fff001fed51 = 0xfd;
    *(uint64_t*)0x7fff001fed50 = v9234;

    // 0x141c88ea7: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9252;

    // 0x141c88f5b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x65;
    *(uint8_t*)0x7fff001fecae = 0x7b;
    *(uint8_t*)0x7fff001fecad = 0x76;
    *(uint8_t*)0x7fff001fecac = 0x4d;
    *(uint8_t*)0x7fff001fecab = 0xc8;
    *(uint8_t*)0x7fff001fecaa = 0x38;
    *(uint8_t*)0x7fff001feca9 = 0xcd;
    *(uint64_t*)0x7fff001feca8 = v9463;

    // 0x141c88f79: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x16;
    *(uint8_t*)0x7fff001fed96 = 0x77;
    *(uint8_t*)0x7fff001fed95 = 0xb6;
    *(uint8_t*)0x7fff001fed94 = 0xcd;
    *(uint8_t*)0x7fff001fed93 = 0x3b;
    *(uint8_t*)0x7fff001fed92 = 0x37;
    *(uint8_t*)0x7fff001fed91 = 0xaf;
    *(uint64_t*)0x7fff001fed90 = v9503;

    // 0x141c88f87: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9523;

    // 0x141c88fd9: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xd7;
    *(uint8_t*)0x7fff001fecb6 = 0x93;
    *(uint8_t*)0x7fff001fecb5 = 0xcb;
    *(uint8_t*)0x7fff001fecb4 = 0x17;
    *(uint8_t*)0x7fff001fecb3 = 0x52;
    *(uint8_t*)0x7fff001fecb2 = 0x11;
    *(uint8_t*)0x7fff001fecb1 = 0xda;
    *(uint64_t*)0x7fff001fecb0 = v9630;

    // 0x141c89012: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9692;

    // 0x141c89023: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9167;

    // 0x141c89033: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9541;

    // 0x141c890d2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9957;

    // 0x141c890e9: cmp r15, rcx
    *(bytes<0>*)<sym> = t664;

    // 0x141c890f0: and esi, eax
    *(bytes<0>*)<sym> = t665;

    // 0x141c8912d: cmp r15, rcx
    *(bytes<0>*)<sym> = t666;

    // 0x141c8913f: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10087;

    // 0x141c89155: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10104;

    // 0x141c8918f: mov qword ptr [rcx + r15], r13
    *(uint64_t*)0x7fff001fed10 = v10087;

    // 0x141c891a2: mov qword ptr [r15 + r13], rcx
    *(uint8_t*)0x7fff001fed17 = t667;
    *(uint8_t*)0x7fff001fed16 = t668;
    *(uint8_t*)0x7fff001fed15 = t669;
    *(uint8_t*)0x7fff001fed14 = t670;
    *(uint8_t*)0x7fff001fed13 = t671;
    *(uint8_t*)0x7fff001fed12 = t672;
    *(uint8_t*)0x7fff001fed11 = t673;
    *(uint64_t*)0x7fff001fed10 = v10174;

    // 0x141c891bd: cmp rax, rcx
    *(bytes<0>*)<sym> = t674;

    // 0x141c891e6: and r15d, ebx
    *(bytes<0>*)<sym> = t675;

    // 0x141c891e9: and r15d, esi
    *(bytes<0>*)<sym> = t676;

    // 0x141c89257: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t677;
    *(uint8_t*)0x7fff001fee26 = t678;
    *(uint8_t*)0x7fff001fee25 = t679;
    *(uint8_t*)0x7fff001fee24 = t680;
    *(uint8_t*)0x7fff001fee23 = t681;
    *(uint8_t*)0x7fff001fee22 = t682;
    *(uint8_t*)0x7fff001fee21 = t683;
    *(uint64_t*)0x7fff001fee20 = v10414;

    // 0x141c89299: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c892a1: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c892ec: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c892f6: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c89308: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c89315: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c893c7: lea eax, [r10 + 0x448]
    *(bytes<0>*)<sym> = t684;

    // 0x141c893ce: and eax, r13d
    *(bytes<0>*)<sym> = t685;

    // 0x141c893d1: cmp eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t686;

    // 0x141c893d8: adc ecx, 0
    *(bytes<0>*)<sym> = t687;

    // 0x141c893db: and r13d, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x141c893e8: cmp r13d, edi
    *(bytes<0>*)<sym> = t689;

    // 0x141c893f2: mov ecx, esi
    *(bytes<0>*)<sym> = t690;

    // 0x141c89410: mov qword ptr [rdx + r11], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11054;

    // 0x141c89414: movzx ecx, cx
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x141c89438: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10874;

    // 0x141c8945d: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t693;
    *(uint8_t*)0x7fff001fedfe = t694;
    *(uint8_t*)0x7fff001fedfd = t695;
    *(uint8_t*)0x7fff001fedfc = t696;
    *(uint8_t*)0x7fff001fedfb = t697;
    *(uint8_t*)0x7fff001fedfa = t698;
    *(uint8_t*)0x7fff001fedf9 = t699;
    *(uint64_t*)0x7fff001fedf8 = v10412;

    // 0x141c89468: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t700;
    *(uint8_t*)0x7fff001fed26 = t701;
    *(uint8_t*)0x7fff001fed25 = t702;
    *(uint8_t*)0x7fff001fed24 = t703;
    *(uint8_t*)0x7fff001fed23 = t704;
    *(uint8_t*)0x7fff001fed22 = t705;
    *(uint8_t*)0x7fff001fed21 = t706;
    *(uint64_t*)0x7fff001fed20 = v11183;

    // 0x141c894bb: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t707;
    *(uint8_t*)0x7fff001fedf6 = t708;
    *(uint8_t*)0x7fff001fedf5 = t709;
    *(uint8_t*)0x7fff001fedf4 = t710;
    *(uint8_t*)0x7fff001fedf3 = t711;
    *(uint8_t*)0x7fff001fedf2 = t712;
    *(uint8_t*)0x7fff001fedf1 = t713;
    *(uint64_t*)0x7fff001fedf0 = v11280;

    // 0x141c894dd: cmp dword ptr [rbp - 0x44], edi
    *(bytes<0>*)<sym> = t714;

    // 0x141c894ea: movzx eax, ax
    *(bytes<0>*)<sym> = t715;
    *(bytes<0>*)<sym> = t716;

    // 0x141c89501: or eax, r9d
    *(bytes<0>*)<sym> = t717;

    // 0x141c89504: lea r8d, [rdx + r9]
    *(bytes<0>*)<sym> = t717;

    // 0x141c89524: mov esi, r9d
    *(bytes<0>*)<sym> = t717;

    // 0x141c89527: and esi, edi
    *(bytes<0>*)<sym> = t718;

    // 0x141c89529: and edx, edi
    *(bytes<0>*)<sym> = t719;

    // 0x141c89538: mov r10d, ecx
    *(bytes<0>*)<sym> = t720;

    // 0x141c8953b: and r10d, edi
    *(bytes<0>*)<sym> = t721;

    // 0x141c89548: lea r9d, [r14 + rcx]
    *(bytes<0>*)<sym> = t720;

    // 0x141c8954c: or ecx, r14d
    *(bytes<0>*)<sym> = t720;

    // 0x141c89551: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c89558: cmp r8d, edx
    *(bytes<0>*)<sym> = t722;

    // 0x141c89564: and edx, edi
    *(bytes<0>*)<sym> = t723;

    // 0x141c89569: sub r9d, ebx
    *(bytes<0>*)<sym> = t724;

    // 0x141c8956c: and edi, r9d
    *(bytes<0>*)<sym> = t725;

    // 0x141c89584: or esi, r11d
    *(bytes<0>*)<sym> = t726;

    // 0x141c8958a: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c89597: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c895aa: cmp edi, edx
    *(bytes<0>*)<sym> = t727;

    // 0x141c895af: add ecx, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x141c895b1: neg ecx
    *(bytes<0>*)<sym> = t729;

    // 0x141c895b5: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t730;

    // 0x141c895be: and edx, ebx
    *(bytes<0>*)<sym> = t731;

    // 0x141c895c0: or edx, eax
    *(bytes<0>*)<sym> = t732;

    // 0x141c895c2: add edx, esi
    *(bytes<0>*)<sym> = t733;

    // 0x141c895c4: add r9d, r11d
    *(bytes<0>*)<sym> = t726;

    // 0x141c895ca: sub r9d, edx
    *(bytes<0>*)<sym> = t734;

    // 0x141c897ab: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t735;
    *(uint8_t*)0x7fff001fee46 = t736;
    *(uint8_t*)0x7fff001fee45 = t737;
    *(uint8_t*)0x7fff001fee44 = t738;
    *(uint8_t*)0x7fff001fee43 = t739;
    *(uint8_t*)0x7fff001fee42 = t740;
    *(uint8_t*)0x7fff001fee41 = t741;
    *(uint64_t*)0x7fff001fee40 = v12348;

    // 0x141c897af: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t742;
    *(uint8_t*)0x7fff001fee4e = t743;
    *(uint8_t*)0x7fff001fee4d = t744;
    *(uint8_t*)0x7fff001fee4c = t745;
    *(uint8_t*)0x7fff001fee4b = t746;
    *(uint8_t*)0x7fff001fee4a = t747;
    *(uint8_t*)0x7fff001fee49 = t748;
    *(uint64_t*)0x7fff001fee48 = v10965;

    // 0x141c897bb: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t749;
    *(uint8_t*)0x7fff001fee76 = t750;
    *(uint8_t*)0x7fff001fee75 = t751;
    *(uint8_t*)0x7fff001fee74 = t752;
    *(uint8_t*)0x7fff001fee73 = t753;
    *(uint8_t*)0x7fff001fee72 = t754;
    *(uint8_t*)0x7fff001fee71 = t755;
    *(uint64_t*)0x7fff001fee70 = v12372;

    // 0x141c897c4: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t756;
    *(uint8_t*)0x7fff001fee8e = t757;
    *(uint8_t*)0x7fff001fee8d = t758;
    *(uint8_t*)0x7fff001fee8c = t759;
    *(uint8_t*)0x7fff001fee8b = t760;
    *(uint8_t*)0x7fff001fee8a = t761;
    *(uint8_t*)0x7fff001fee89 = t762;
    *(uint64_t*)0x7fff001fee88 = v12385;

    // 0x141c897c9: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t763;
    *(uint8_t*)0x7fff001fef2e = t764;
    *(uint8_t*)0x7fff001fef2d = t765;
    *(uint8_t*)0x7fff001fef2c = t766;
    *(uint8_t*)0x7fff001fef2b = t767;
    *(uint8_t*)0x7fff001fef2a = t768;
    *(uint8_t*)0x7fff001fef29 = t769;
    *(uint64_t*)0x7fff001fef28 = v11849;

    // 0x141c897d1: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t770;
    *(uint8_t*)0x7fff001fef36 = t771;
    *(uint8_t*)0x7fff001fef35 = t772;
    *(uint8_t*)0x7fff001fef34 = t773;
    *(uint8_t*)0x7fff001fef33 = t774;
    *(uint8_t*)0x7fff001fef32 = t775;
    *(uint8_t*)0x7fff001fef31 = t776;
    *(uint64_t*)0x7fff001fef30 = v12100;

    // 0x141c897d9: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t777;
    *(uint8_t*)0x7fff001fef6e = t778;
    *(uint8_t*)0x7fff001fef6d = t779;
    *(uint8_t*)0x7fff001fef6c = t780;
    *(uint8_t*)0x7fff001fef6b = t781;
    *(uint8_t*)0x7fff001fef6a = t782;
    *(uint8_t*)0x7fff001fef69 = t783;
    *(uint64_t*)0x7fff001fef68 = v12234;

    // 0x141c897e1: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t784;
    *(uint8_t*)0x7fff001fefb6 = t785;
    *(uint8_t*)0x7fff001fefb5 = t786;
    *(uint8_t*)0x7fff001fefb4 = t787;
    *(uint8_t*)0x7fff001fefb3 = t788;
    *(uint8_t*)0x7fff001fefb2 = t789;
    *(uint8_t*)0x7fff001fefb1 = t790;
    *(uint64_t*)0x7fff001fefb0 = v12316;

    // 0x141c8982a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12508;

    // 0x141c89846: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12537;

    // 0x1403e5c85: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x1403e5c8a;

    // 0x1403e5c92: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x1403e5c96;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t791;
    *(uint8_t*)0x7fff001feff6 = t792;
    *(uint8_t*)0x7fff001feff5 = t793;
    *(uint8_t*)0x7fff001feff4 = t794;
    *(uint8_t*)0x7fff001feff3 = t795;
    *(uint8_t*)0x7fff001feff2 = t796;
    *(uint8_t*)0x7fff001feff1 = t797;
    *(uint64_t*)0x7fff001feff0 = v12850;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t798;
    *(uint8_t*)0x7fff001fefee = t799;
    *(uint8_t*)0x7fff001fefed = t800;
    *(uint8_t*)0x7fff001fefec = t801;
    *(uint8_t*)0x7fff001fefeb = t802;
    *(uint8_t*)0x7fff001fefea = t803;
    *(uint8_t*)0x7fff001fefe9 = t804;
    *(uint64_t*)0x7fff001fefe8 = v12858;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t805;
    *(uint8_t*)0x7fff001fefe6 = t806;
    *(uint8_t*)0x7fff001fefe5 = t807;
    *(uint8_t*)0x7fff001fefe4 = t808;
    *(uint8_t*)0x7fff001fefe3 = t809;
    *(uint8_t*)0x7fff001fefe2 = t810;
    *(uint8_t*)0x7fff001fefe1 = t811;
    *(uint64_t*)0x7fff001fefe0 = v12890;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t812;
    *(uint8_t*)0x7fff001fefde = t813;
    *(uint8_t*)0x7fff001fefdd = t814;
    *(uint8_t*)0x7fff001fefdc = t815;
    *(uint8_t*)0x7fff001fefdb = t816;
    *(uint8_t*)0x7fff001fefda = t817;
    *(uint8_t*)0x7fff001fefd9 = t818;
    *(uint64_t*)0x7fff001fefd8 = v12888;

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
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;
```
