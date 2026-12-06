# Devirtualized pseudocode — chain bdll_180392bd2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180392bd2` |
| seed | `0xede85d2d6e5ff152` |
| insns_emulated | `6520` |
| expected_insns | `3482` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd9b6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3304 |
| raw mem_writes | 8267 |
| stmts after lifting | 5799 |
| constant-only writes before fold | 3476 |
| constant-only writes after fold  | 3476 |
| byte-stores coalesced | 250 |
| stmts killed by DCE | 2846 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.94 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd9b8
```

## CSE common sub-expressions

```
    t1 = (v2899 * v2792)
    t2 = (v2905 * v2818)
    t3 = (v2901 - v2911)
    t4 = (v2913 + v2907)
    t5 = zext<?>(v2972)
    t6 = zext<?>(v2977)
    t7 = (v2987 >> 0x1f)
    t8 = concat(0x0, ((v3005 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3013)
   t10 = (v3022 << 0x1f)
   t11 = (v2978 | v3024)
   t12 = (v2831 >> 0x3e)
   t13 = concat(extract<63:8>(v2247), ((v3050 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((v3005 == 1) ? 0x1 : 0x0) & ((v3050 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, ((((v3005 == 1) ? 0x1 : 0x0) & ((v3050 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3038)))
   t16 = zext<?>(v3213)
   t17 = (v3214 << 0x3e)
   t18 = (v3031 & v3263)
   t19 = (v3265 | v3216)
   t20 = (v3448 - v2911)
   t21 = (v3555 - v3272)
   t22 = (v3567 + v3450)
   t23 = (v6680 ^ v6676)
   t24 = (v6682 * v6676)
   t25 = (v6693 >> 0x3c)
   t26 = (v6702 >> 0x20)
   t27 = (v6704 >> (zext<64>(extract<7:0>(v6695)) & 0x3f))
   t28 = (v6720 ^ v6718)
   t29 = (v6722 * v6718)
   t30 = (v6733 >> 0x3c)
   t31 = (v6742 >> 0x20)
   t32 = (v6744 >> (zext<64>(extract<7:0>(v6735)) & 0x3f))
   t33 = (v6711 ^ v6689)
   t34 = (v6758 * v6676)
   t35 = (v6751 ^ v6729)
   t36 = (v6769 * v6718)
   t37 = (v6765 ^ v6776)
   t38 = (v6811 ^ v6804)
   t39 = concat(0x0, ((v6825 == 0) ? 0x1 : 0x0))
   t40 = (v6859 ^ v6857)
   t41 = (v6861 * v6857)
   t42 = (v6872 >> 0x3c)
   t43 = (v6881 >> 0x20)
   t44 = (v6883 >> (zext<64>(extract<7:0>(v6874)) & 0x3f))
   t45 = (v6890 ^ v6868)
   t46 = (v6910 * v6857)
   t47 = (v6917 ^ v6776)
   t48 = (v6928 ^ v6921)
   t49 = concat(0x0, ((v6942 == 0) ? 0x1 : 0x0))
   t50 = (v6961 ^ v6957)
   t51 = (v6963 * v6957)
   t52 = (v6974 >> 0x3c)
   t53 = (v6983 >> 0x20)
   t54 = (v6985 >> (zext<64>(extract<7:0>(v6976)) & 0x3f))
   t55 = (v6992 ^ v6970)
   t56 = (v6999 * v6957)
   t57 = (v7006 ^ v6776)
   t58 = (v7017 ^ v7010)
   t59 = concat(0x0, ((v7031 == 0) ? 0x1 : 0x0))
   t60 = (v6937 | v6820)
   t61 = (v7035 | v7026)
   t62 = concat(0x0, ((v7054 == 1) ? 0x1 : 0x0))
   t63 = (v7060 ^ v7058)
   t64 = (v7062 * v7058)
   t65 = (v7073 >> 0x3c)
   t66 = (v7082 >> 0x20)
   t67 = (v7084 >> (zext<64>(extract<7:0>(v7075)) & 0x3f))
   t68 = (v7091 ^ v7069)
   t69 = (v7098 * v7058)
   t70 = (v7105 ^ v6776)
   t71 = (v7161 + v7153)
   t72 = (v7464 * v7438)
   t73 = (v7438 * v7450)
   t74 = (v7033 | v6844)
   t75 = (v7765 | v7758)
   t76 = (v7767 | v7776)
   t77 = -(v7890)
   t78 = (v8108 - v8106)
   t79 = (v8110 - v7879)
   t80 = (v8128 + v8126)
   t81 = (v8148 + v8156)
   t82 = (v8242 * v8244)
   t83 = (v8719 * v7783)
   t84 = (v8725 + v8721)
   t85 = (v8727 * v3171)
   t86 = (v9071 + v7109)
   t87 = zext<?>(v9460)
   t88 = (v9491 & v9489)
   t89 = (0x20 + v9483)
   t90 = (v9500 & v9489)
   t91 = (v9483 >> 0x24)
   t92 = zext<?>(v9524)
   t93 = (v9525 << 0x24)
   t94 = (v9573 | v9502)
   t95 = (v9758 - v9580)
   t96 = (v9869 - v9580)
   t97 = (v9580 + v9863)
   t98 = (v9871 - v9863)
   t99 = (v12915 ^ v12911)
  t100 = (v12917 * v12911)
  t101 = (v12928 >> 0x3c)
  t102 = (v12937 >> 0x20)
  t103 = (v12939 >> (zext<64>(extract<7:0>(v12930)) & 0x3f))
  t104 = (v12946 ^ v12924)
  t105 = (v12962 ^ v12960)
  t106 = (v12964 * v12960)
  t107 = (v12975 >> 0x3c)
  t108 = (v12984 >> 0x20)
  t109 = (v12986 >> (zext<64>(extract<7:0>(v12977)) & 0x3f))
  t110 = (v12953 * v12911)
  t111 = (v12993 ^ v12971)
  t112 = (v13004 * v12960)
  t113 = (v13000 ^ v13011)
  t114 = (v13024 ^ v13022)
  t115 = (v13026 * v13022)
  t116 = (v13037 >> 0x3c)
  t117 = (v13046 >> 0x20)
  t118 = (v13048 >> (zext<64>(extract<7:0>(v13039)) & 0x3f))
  t119 = (v13062 ^ v13015)
  t120 = (v13055 ^ v13033)
  t121 = (v13071 * v13022)
  t122 = (v13078 ^ v13011)
  t123 = (v13089 ^ v13082)
  t124 = (v13091 | v13064)
  t125 = (v13107 ^ v13105)
  t126 = (v13109 * v13105)
  t127 = (v13120 >> 0x3c)
  t128 = (v13129 >> 0x20)
  t129 = (v13131 >> (zext<64>(extract<7:0>(v13122)) & 0x3f))
  t130 = (v13138 ^ v13116)
  t131 = (v13145 * v13105)
  t132 = (v13152 ^ v13011)
  t133 = (v13163 ^ v13156)
  t134 = (v13165 | v13098)
  t135 = concat(0x0, ((v13271 == 1) ? 0x1 : 0x0))
  t136 = (v13277 ^ v13275)
  t137 = (v13279 * v13275)
  t138 = (v13290 >> 0x3c)
  t139 = (v13299 >> 0x20)
  t140 = (v13301 >> (zext<64>(extract<7:0>(v13292)) & 0x3f))
  t141 = (v13308 ^ v13286)
  t142 = (v13335 * v13275)
  t143 = (v13342 ^ v13011)
  t144 = (v13387 + v13379)
  t145 = (v13567 - v13544)
  t146 = (v13613 + v13544)
  t147 = (v13716 - v13710)
  t148 = (v13732 + v13710)
  t149 = (v13763 - v13765)
  t150 = (v13767 - v13669)
  t151 = (v13785 + v13783)
  t152 = (v13805 + v13813)
  t153 = (v13836 - v13838)
  t154 = (v13848 + v13838)
  t155 = (v14048 + v14040)
  t156 = (v14651 + v14868)
  t157 = (v14906 - v14570)
  t158 = (v15035 - v14570)
  t159 = (v15048 + v15028)
  t160 = (v15056 - v15064)
  t161 = (v15076 + v15068)
  t162 = (v15064 + v14570)
  t163 = (v15294 - v15296)
  t164 = (v15306 + v15298)
  t165 = (v15308 - v15287)
  t166 = (v15298 + v15456)
  t167 = (v15458 - v15287)
  t168 = (v15466 - v15452)
  t169 = (v15287 + v15296)
  t170 = (v15482 + v15452)
  t171 = (v15490 + v15498)
  t172 = (v15883 & v15881)
  t173 = (0x10 + v14649)
  t174 = (v15892 & v15881)
  t175 = (v14649 >> 0x2a)
  t176 = zext<?>(v15916)
  t177 = (v15917 << 0x2a)
  t178 = (v15925 | v15894)
  t179 = (v16157 - v15932)
  t180 = (v16275 + v15932)
  t181 = (v16283 + v16291)
  t182 = (v16295 - v15864)
  t183 = (v16319 + v16329)
  t184 = (v17935 ^ v17931)
  t185 = (v17937 * v17931)
  t186 = (v17948 >> 0x3c)
  t187 = (v17957 >> 0x20)
  t188 = (v17959 >> (zext<64>(extract<7:0>(v17950)) & 0x3f))
  t189 = (v17975 ^ v17973)
  t190 = (v17977 * v17973)
  t191 = (v17988 >> 0x3c)
  t192 = (v17997 >> 0x20)
  t193 = (v17999 >> (zext<64>(extract<7:0>(v17990)) & 0x3f))
  t194 = (v17966 ^ v17944)
  t195 = (v18013 * v17931)
  t196 = (v18006 ^ v17984)
  t197 = (v18024 * v17973)
  t198 = (v18020 ^ v18031)
  t199 = (v18042 ^ v18035)
  t200 = (v18053 ^ v18051)
  t201 = (v18055 * v18051)
  t202 = (v18066 >> 0x3c)
  t203 = (v18075 >> 0x20)
  t204 = (v18077 >> (zext<64>(extract<7:0>(v18068)) & 0x3f))
  t205 = (v18084 ^ v18062)
  t206 = (v18091 * v18051)
  t207 = (v18098 ^ v18031)
  t208 = (v18109 ^ v18102)
  t209 = (v18120 ^ v18118)
  t210 = (v18122 * v18118)
  t211 = (v18133 >> 0x3c)
  t212 = (v18142 >> 0x20)
  t213 = (v18144 >> (zext<64>(extract<7:0>(v18135)) & 0x3f))
  t214 = (v18111 | v18044)
  t215 = (v18151 ^ v18129)
  t216 = (v18165 * v18118)
  t217 = (v18172 ^ v18031)
  t218 = (v18183 ^ v18176)
  t219 = (v18185 | v18158)
  t220 = concat(0x0, ((v18294 == 1) ? 0x1 : 0x0))
  t221 = (v18319 ^ v18317)
  t222 = (v18321 * v18317)
  t223 = (v18332 >> 0x3c)
  t224 = (v18341 >> 0x20)
  t225 = (v18343 >> (zext<64>(extract<7:0>(v18334)) & 0x3f))
  t226 = zext<?>(v18357)
  t227 = (v18350 ^ v18328)
  t228 = (v18365 * v18317)
  t229 = (v18372 ^ v18031)
  t230 = (v17743 + v18376)
  t231 = (v18428 + v18420)
  t232 = (v18430 * v18358)
  t233 = (v18480 + v18499)
  t234 = (v18560 | v18358)
  t235 = (v18562 | v18542)
  t236 = (v18609 - v18296)
  t237 = (v18611 - v18534)
  t238 = (v18619 * v18600)
  t239 = (v18669 + v14466)
  t240 = (v18671 - v18683)
  t241 = (v18702 - v18683)
  t242 = (v18704 - v18698)
  t243 = (v18724 + v18698)
  t244 = (v18740 + v18732)
  t245 = (v18720 * v18600)
  t246 = (v18758 ^ v18756)
  t247 = (v18760 * v18756)
  t248 = (v18771 >> 0x3c)
  t249 = (v18780 >> 0x20)
  t250 = (v18782 >> (zext<64>(extract<7:0>(v18773)) & 0x3f))
  t251 = (v18750 + v18752)
  t252 = (v18789 ^ v18767)
  t253 = (v18815 * v18756)
  t254 = (v18828 ^ v18826)
  t255 = (v18832 * v18826)
  t256 = (v18843 >> 0x3c)
  t257 = (v18852 >> 0x20)
  t258 = (v18854 >> (zext<64>(extract<7:0>(v18845)) & 0x3f))
  t259 = (v18861 ^ v18839)
  t260 = (v18868 * v18826)
  t261 = (v18875 ^ v18822)
  t262 = (v18886 ^ v18879)
  t263 = (v18897 ^ v18895)
  t264 = (v18899 * v18895)
  t265 = (v18910 >> 0x3c)
  t266 = (v18919 >> 0x20)
  t267 = (v18921 >> (zext<64>(extract<7:0>(v18912)) & 0x3f))
  t268 = (v18928 ^ v18906)
  t269 = (v18935 * v18895)
  t270 = (v18942 ^ v18822)
  t271 = (v18953 ^ v18946)
  t272 = (v18964 ^ v18962)
  t273 = (v18966 * v18962)
  t274 = (v18977 >> 0x3c)
  t275 = (v18973 >> 0x20)
  t276 = (v18988 >> (zext<64>(extract<7:0>(v18981)) & 0x3f))
  t277 = (v18955 | v18888)
  t278 = (v18995 ^ v18979)
  t279 = (v19009 * v18962)
  t280 = (v19016 ^ v18822)
  t281 = (v19027 ^ v19020)
  t282 = (v19036 - v19038)
  t283 = (v19029 | v19002)
  t284 = concat(0x0, ((v19064 == 0) ? 0x1 : 0x0))
  t285 = (v19203 - v19117)
  t286 = (v19205 - v19141)
  t287 = (v19213 - v19169)
  t288 = (v19295 * v19311)
  t289 = (v19336 - v19329)
  t290 = (v19338 + v19346)
  t291 = (v19356 + v19329)
  t292 = (v19370 - v19360)
  t293 = (v19385 + v19377)
  t294 = (v19403 - v19360)
  t295 = (v19410 - v19397)
  t296 = (v19426 + v19418)
  t297 = (v19387 - v19397)
  t298 = (v19460 - v19360)
  t299 = (v19462 - v19397)
  t300 = (v19478 - v19456)
  t301 = (v19486 + v19346)
  t302 = (v19397 + v19360)
  t303 = (v19510 + v19456)
  t304 = (v19526 + v19518)
  t305 = (v19494 * v19311)
  t306 = (v19528 + v19536)
  t307 = (v20221 - v19886)
  t308 = (v20223 - v20217)
  t309 = (v20231 * v20239)
  t310 = (v20241 + v20217)
  t311 = (v20245 + v19886)
  t312 = (v20429 * v20284)
  t313 = (v20442 + v20436)
  t314 = (v20480 | v18580)
  t315 = (v20487 * v19040)
  t316 = (v20494 + v16987)
  t317 = (v20556 * v18562)
  t318 = (v20564 + v20548)
  t319 = (v20589 + v18376)
  t320 = (v20702 * v18358)
  t321 = (v20740 + v20710)
  t322 = (v20756 + v20748)
  t323 = (v20758 + v20346)
  t324 = (v20964 * v20962)
  t325 = (v20970 >> 0x20)
  t326 = (v20979 >> 0x3c)
  t327 = (v20972 >> (zext<64>(extract<7:0>(v20981)) & 0x3f))
  t328 = (v20988 ^ v20966)
  t329 = (v20995 * v20962)
  t330 = (v21002 ^ v20960)
  t331 = (v21013 * v21006)
  t332 = -(v21015)
  t333 = (v21031 * v21006)
  t334 = -(v21033)
  t335 = (v21049 * v21006)
  t336 = -(v21051)
  t337 = (v21067 * v21006)
  t338 = -(v21069)
  t339 = (v21085 * v21006)
  t340 = (v21091 ^ v20960)
  t341 = (v21093 ^ v21087)
  t342 = (v21107 * v21006)
  t343 = (v21113 - v21109)
  t344 = extract<63:56>(v2059)
  t345 = extract<55:48>(v2059)
  t346 = extract<47:40>(v2059)
  t347 = extract<39:32>(v2059)
  t348 = extract<31:24>(v2059)
  t349 = extract<23:16>(v2059)
  t350 = extract<15:8>(v2059)
  t351 = extract<63:56>(v2050)
  t352 = extract<55:48>(v2050)
  t353 = extract<47:40>(v2050)
  t354 = extract<39:32>(v2050)
  t355 = extract<31:24>(v2050)
  t356 = extract<23:16>(v2050)
  t357 = extract<15:8>(v2050)
  t358 = extract<63:56>(v2056)
  t359 = extract<55:48>(v2056)
  t360 = extract<47:40>(v2056)
  t361 = extract<39:32>(v2056)
  t362 = extract<31:24>(v2056)
  t363 = extract<23:16>(v2056)
  t364 = extract<15:8>(v2056)
  t365 = extract<63:56>(v2048)
  t366 = extract<55:48>(v2048)
  t367 = extract<47:40>(v2048)
  t368 = extract<39:32>(v2048)
  t369 = extract<31:24>(v2048)
  t370 = extract<23:16>(v2048)
  t371 = extract<15:8>(v2048)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<63:56>(v2055)
  t380 = extract<55:48>(v2055)
  t381 = extract<47:40>(v2055)
  t382 = extract<39:32>(v2055)
  t383 = extract<31:24>(v2055)
  t384 = extract<23:16>(v2055)
  t385 = extract<15:8>(v2055)
  t386 = extract<63:56>(v2054)
  t387 = extract<55:48>(v2054)
  t388 = extract<47:40>(v2054)
  t389 = extract<39:32>(v2054)
  t390 = extract<31:24>(v2054)
  t391 = extract<23:16>(v2054)
  t392 = extract<15:8>(v2054)
  t393 = extract<63:56>(v2051)
  t394 = extract<55:48>(v2051)
  t395 = extract<47:40>(v2051)
  t396 = extract<39:32>(v2051)
  t397 = extract<31:24>(v2051)
  t398 = extract<23:16>(v2051)
  t399 = extract<15:8>(v2051)
  t400 = extract<63:56>(v2247)
  t401 = extract<55:48>(v2247)
  t402 = extract<47:40>(v2247)
  t403 = extract<39:32>(v2247)
  t404 = extract<31:24>(v2247)
  t405 = extract<23:16>(v2247)
  t406 = extract<15:8>(v2247)
  t407 = extract<63:56>(v2058)
  t408 = extract<55:48>(v2058)
  t409 = extract<47:40>(v2058)
  t410 = extract<39:32>(v2058)
  t411 = extract<31:24>(v2058)
  t412 = extract<23:16>(v2058)
  t413 = extract<15:8>(v2058)
  t414 = extract<63:56>(v2053)
  t415 = extract<55:48>(v2053)
  t416 = extract<47:40>(v2053)
  t417 = extract<39:32>(v2053)
  t418 = extract<31:24>(v2053)
  t419 = extract<23:16>(v2053)
  t420 = extract<15:8>(v2053)
  t421 = extract<63:56>(v2057)
  t422 = extract<55:48>(v2057)
  t423 = extract<47:40>(v2057)
  t424 = extract<39:32>(v2057)
  t425 = extract<31:24>(v2057)
  t426 = extract<23:16>(v2057)
  t427 = extract<15:8>(v2057)
  t428 = extract<63:56>(v2792)
  t429 = extract<55:48>(v2792)
  t430 = extract<47:40>(v2792)
  t431 = extract<39:32>(v2792)
  t432 = extract<31:24>(v2792)
  t433 = extract<23:16>(v2792)
  t434 = extract<15:8>(v2792)
  t435 = extract<63:56>(v2818)
  t436 = extract<55:48>(v2818)
  t437 = extract<47:40>(v2818)
  t438 = extract<39:32>(v2818)
  t439 = extract<31:24>(v2818)
  t440 = extract<23:16>(v2818)
  t441 = extract<15:8>(v2818)
  t442 = extract<31:0>((0x40 + v2831))
  t443 = (v2972 & 0x7fffffff)
  t444 = (v2977 - 0x40)
  t445 = (extract<31:0>(v2989) + extract<31:0>(v3011))
  t446 = (v3013 & 0x7fffffff)
  t447 = extract<63:56>(v3093)
  t448 = extract<55:48>(v3093)
  t449 = extract<47:40>(v3093)
  t450 = extract<39:32>(v3093)
  t451 = extract<31:24>(v3093)
  t452 = extract<23:16>(v3093)
  t453 = extract<15:8>(v3093)
  t454 = extract<63:56>(v3106)
  t455 = extract<55:48>(v3106)
  t456 = extract<47:40>(v3106)
  t457 = extract<39:32>(v3106)
  t458 = extract<31:24>(v3106)
  t459 = extract<23:16>(v3106)
  t460 = extract<15:8>(v3106)
  t461 = extract<63:56>(v3119)
  t462 = extract<55:48>(v3119)
  t463 = extract<47:40>(v3119)
  t464 = extract<39:32>(v3119)
  t465 = extract<31:24>(v3119)
  t466 = extract<23:16>(v3119)
  t467 = extract<15:8>(v3119)
  t468 = extract<63:56>(v3145)
  t469 = extract<55:48>(v3145)
  t470 = extract<47:40>(v3145)
  t471 = extract<39:32>(v3145)
  t472 = extract<31:24>(v3145)
  t473 = extract<23:16>(v3145)
  t474 = extract<15:8>(v3145)
  t475 = extract<63:56>(v3171)
  t476 = extract<55:48>(v3171)
  t477 = extract<47:40>(v3171)
  t478 = extract<39:32>(v3171)
  t479 = extract<31:24>(v3171)
  t480 = extract<23:16>(v3171)
  t481 = extract<15:8>(v3171)
  t482 = ((((v3005 == 1) ? 0x1 : 0x0) & ((v3050 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3038))
  t483 = zext<?>(v3212)
  t484 = extract<63:56>(v7109)
  t485 = extract<55:48>(v7109)
  t486 = extract<47:40>(v7109)
  t487 = extract<39:32>(v7109)
  t488 = extract<31:24>(v7109)
  t489 = extract<23:16>(v7109)
  t490 = extract<15:8>(v7109)
  t491 = extract<63:56>(v7514)
  t492 = extract<55:48>(v7514)
  t493 = extract<47:40>(v7514)
  t494 = extract<39:32>(v7514)
  t495 = extract<31:24>(v7514)
  t496 = extract<23:16>(v7514)
  t497 = extract<15:8>(v7514)
  t498 = extract<63:56>(v7783)
  t499 = extract<55:48>(v7783)
  t500 = extract<47:40>(v7783)
  t501 = extract<39:32>(v7783)
  t502 = extract<31:24>(v7783)
  t503 = extract<23:16>(v7783)
  t504 = extract<15:8>(v7783)
  t505 = extract<63:56>(v7856)
  t506 = extract<55:48>(v7856)
  t507 = extract<47:40>(v7856)
  t508 = extract<39:32>(v7856)
  t509 = extract<31:24>(v7856)
  t510 = extract<23:16>(v7856)
  t511 = extract<15:8>(v7856)
  t512 = extract<63:56>(v8087)
  t513 = extract<55:48>(v8087)
  t514 = extract<47:40>(v8087)
  t515 = extract<39:32>(v8087)
  t516 = extract<31:24>(v8087)
  t517 = extract<23:16>(v8087)
  t518 = extract<15:8>(v8087)
  t519 = extract<63:56>(v8160)
  t520 = extract<55:48>(v8160)
  t521 = extract<47:40>(v8160)
  t522 = extract<39:32>(v8160)
  t523 = extract<31:24>(v8160)
  t524 = extract<23:16>(v8160)
  t525 = extract<15:8>(v8160)
  t526 = extract<63:56>(v8195)
  t527 = extract<55:48>(v8195)
  t528 = extract<47:40>(v8195)
  t529 = extract<39:32>(v8195)
  t530 = extract<31:24>(v8195)
  t531 = extract<23:16>(v8195)
  t532 = extract<15:8>(v8195)
  t533 = extract<63:56>(v8254)
  t534 = extract<55:48>(v8254)
  t535 = extract<47:40>(v8254)
  t536 = extract<39:32>(v8254)
  t537 = extract<31:24>(v8254)
  t538 = extract<23:16>(v8254)
  t539 = extract<15:8>(v8254)
  t540 = extract<63:56>(v8735)
  t541 = extract<55:48>(v8735)
  t542 = extract<47:40>(v8735)
  t543 = extract<39:32>(v8735)
  t544 = extract<31:24>(v8735)
  t545 = extract<23:16>(v8735)
  t546 = extract<15:8>(v8735)
  t547 = extract<63:56>(v9079)
  t548 = extract<55:48>(v9079)
  t549 = extract<47:40>(v9079)
  t550 = extract<39:32>(v9079)
  t551 = extract<31:24>(v9079)
  t552 = extract<23:16>(v9079)
  t553 = extract<15:8>(v9079)
  t554 = extract<63:56>(v9220)
  t555 = extract<55:48>(v9220)
  t556 = extract<47:40>(v9220)
  t557 = extract<39:32>(v9220)
  t558 = extract<31:24>(v9220)
  t559 = extract<23:16>(v9220)
  t560 = extract<15:8>(v9220)
  t561 = extract<63:56>(v9260)
  t562 = extract<55:48>(v9260)
  t563 = extract<47:40>(v9260)
  t564 = extract<39:32>(v9260)
  t565 = extract<31:24>(v9260)
  t566 = extract<23:16>(v9260)
  t567 = extract<15:8>(v9260)
  t568 = extract<63:56>(v9273)
  t569 = extract<55:48>(v9273)
  t570 = extract<47:40>(v9273)
  t571 = extract<39:32>(v9273)
  t572 = extract<31:24>(v9273)
  t573 = extract<23:16>(v9273)
  t574 = extract<15:8>(v9273)
  t575 = extract<63:56>(v9299)
  t576 = extract<55:48>(v9299)
  t577 = extract<47:40>(v9299)
  t578 = extract<39:32>(v9299)
  t579 = extract<31:24>(v9299)
  t580 = extract<23:16>(v9299)
  t581 = extract<15:8>(v9299)
  t582 = extract<63:56>(v9312)
  t583 = extract<55:48>(v9312)
  t584 = extract<47:40>(v9312)
  t585 = extract<39:32>(v9312)
  t586 = extract<31:24>(v9312)
  t587 = extract<23:16>(v9312)
  t588 = extract<15:8>(v9312)
  t589 = extract<63:56>(v9434)
  t590 = extract<55:48>(v9434)
  t591 = extract<47:40>(v9434)
  t592 = extract<39:32>(v9434)
  t593 = extract<31:24>(v9434)
  t594 = extract<23:16>(v9434)
  t595 = extract<15:8>(v9434)
  t596 = extract<31:0>(v2058)
  t597 = (v9502 - v9493)
  t598 = (extract<31:0>(v9509) + zext<?>(v9518))
  t599 = extract<63:56>(v13617)
  t600 = extract<55:48>(v13617)
  t601 = extract<47:40>(v13617)
  t602 = extract<39:32>(v13617)
  t603 = extract<31:24>(v13617)
  t604 = extract<23:16>(v13617)
  t605 = extract<15:8>(v13617)
  t606 = extract<63:56>(v13744)
  t607 = extract<55:48>(v13744)
  t608 = extract<47:40>(v13744)
  t609 = extract<39:32>(v13744)
  t610 = extract<31:24>(v13744)
  t611 = extract<23:16>(v13744)
  t612 = extract<15:8>(v13744)
  t613 = extract<63:56>(v13817)
  t614 = extract<55:48>(v13817)
  t615 = extract<47:40>(v13817)
  t616 = extract<39:32>(v13817)
  t617 = extract<31:24>(v13817)
  t618 = extract<23:16>(v13817)
  t619 = extract<15:8>(v13817)
  t620 = extract<63:56>(v13852)
  t621 = extract<55:48>(v13852)
  t622 = extract<47:40>(v13852)
  t623 = extract<39:32>(v13852)
  t624 = extract<31:24>(v13852)
  t625 = extract<23:16>(v13852)
  t626 = extract<15:8>(v13852)
  t627 = extract<63:56>(v14385)
  t628 = extract<55:48>(v14385)
  t629 = extract<47:40>(v14385)
  t630 = extract<39:32>(v14385)
  t631 = extract<31:24>(v14385)
  t632 = extract<23:16>(v14385)
  t633 = extract<15:8>(v14385)
  t634 = extract<63:56>(v14425)
  t635 = extract<55:48>(v14425)
  t636 = extract<47:40>(v14425)
  t637 = extract<39:32>(v14425)
  t638 = extract<31:24>(v14425)
  t639 = extract<23:16>(v14425)
  t640 = extract<15:8>(v14425)
  t641 = extract<63:56>(v14440)
  t642 = extract<55:48>(v14440)
  t643 = extract<47:40>(v14440)
  t644 = extract<39:32>(v14440)
  t645 = extract<31:24>(v14440)
  t646 = extract<23:16>(v14440)
  t647 = extract<15:8>(v14440)
  t648 = extract<63:56>(v14453)
  t649 = extract<55:48>(v14453)
  t650 = extract<47:40>(v14453)
  t651 = extract<39:32>(v14453)
  t652 = extract<31:24>(v14453)
  t653 = extract<23:16>(v14453)
  t654 = extract<15:8>(v14453)
  t655 = extract<63:56>(v14466)
  t656 = extract<55:48>(v14466)
  t657 = extract<47:40>(v14466)
  t658 = extract<39:32>(v14466)
  t659 = extract<31:24>(v14466)
  t660 = extract<23:16>(v14466)
  t661 = extract<15:8>(v14466)
  t662 = extract<63:56>(v14597)
  t663 = extract<55:48>(v14597)
  t664 = extract<47:40>(v14597)
  t665 = extract<39:32>(v14597)
  t666 = extract<31:24>(v14597)
  t667 = extract<23:16>(v14597)
  t668 = extract<15:8>(v14597)
  t669 = extract<63:56>(v14623)
  t670 = extract<55:48>(v14623)
  t671 = extract<47:40>(v14623)
  t672 = extract<39:32>(v14623)
  t673 = extract<31:24>(v14623)
  t674 = extract<23:16>(v14623)
  t675 = extract<15:8>(v14623)
  t676 = extract<63:56>(v14887)
  t677 = extract<55:48>(v14887)
  t678 = extract<47:40>(v14887)
  t679 = extract<39:32>(v14887)
  t680 = extract<31:24>(v14887)
  t681 = extract<23:16>(v14887)
  t682 = extract<15:8>(v14887)
  t683 = extract<63:56>(v14570)
  t684 = extract<55:48>(v14570)
  t685 = extract<47:40>(v14570)
  t686 = extract<39:32>(v14570)
  t687 = extract<31:24>(v14570)
  t688 = extract<23:16>(v14570)
  t689 = extract<15:8>(v14570)
  t690 = (v15894 - v15885)
  t691 = (extract<31:0>(v15901) + zext<?>(v15910))
  t692 = (extract<31:0>(v18315) & 0x1)
  t693 = extract<63:56>(v18376)
  t694 = extract<55:48>(v18376)
  t695 = extract<47:40>(v18376)
  t696 = extract<39:32>(v18376)
  t697 = extract<31:24>(v18376)
  t698 = extract<23:16>(v18376)
  t699 = extract<15:8>(v18376)
  t700 = extract<63:56>(v18358)
  t701 = extract<55:48>(v18358)
  t702 = extract<47:40>(v18358)
  t703 = extract<39:32>(v18358)
  t704 = extract<31:24>(v18357)
  t705 = extract<23:16>(v18357)
  t706 = extract<15:8>(v18357)
  t707 = extract<63:56>(v18503)
  t708 = extract<55:48>(v18503)
  t709 = extract<47:40>(v18503)
  t710 = extract<39:32>(v18503)
  t711 = extract<31:24>(v18503)
  t712 = extract<23:16>(v18503)
  t713 = extract<15:8>(v18503)
  t714 = extract<63:56>(v18562)
  t715 = extract<55:48>(v18562)
  t716 = extract<47:40>(v18562)
  t717 = extract<39:32>(v18562)
  t718 = extract<31:24>(v18562)
  t719 = extract<23:16>(v18562)
  t720 = extract<15:8>(v18562)
  t721 = extract<63:56>(v18580)
  t722 = extract<55:48>(v18580)
  t723 = extract<47:40>(v18580)
  t724 = extract<39:32>(v18580)
  t725 = extract<31:24>(v18580)
  t726 = extract<23:16>(v18580)
  t727 = extract<15:8>(v18580)
  t728 = extract<63:56>(v18600)
  t729 = extract<55:48>(v18600)
  t730 = extract<47:40>(v18600)
  t731 = extract<39:32>(v18600)
  t732 = extract<31:24>(v18600)
  t733 = extract<23:16>(v18600)
  t734 = extract<15:8>(v18600)
  t735 = extract<63:56>(v18650)
  t736 = extract<55:48>(v18650)
  t737 = extract<47:40>(v18650)
  t738 = extract<39:32>(v18650)
  t739 = extract<31:24>(v18650)
  t740 = extract<23:16>(v18650)
  t741 = extract<15:8>(v18650)
  t742 = extract<63:56>(v18796)
  t743 = extract<55:48>(v18796)
  t744 = extract<47:40>(v18796)
  t745 = extract<39:32>(v18796)
  t746 = extract<31:24>(v18796)
  t747 = extract<23:16>(v18796)
  t748 = extract<15:8>(v18796)
  t749 = extract<63:56>(v19040)
  t750 = extract<55:48>(v19040)
  t751 = extract<47:40>(v19040)
  t752 = extract<39:32>(v19040)
  t753 = extract<31:24>(v19040)
  t754 = extract<23:16>(v19040)
  t755 = extract<15:8>(v19040)
  t756 = extract<63:56>(v20346)
  t757 = extract<55:48>(v20346)
  t758 = extract<47:40>(v20346)
  t759 = extract<39:32>(v20346)
  t760 = extract<31:24>(v20346)
  t761 = extract<23:16>(v20346)
  t762 = extract<15:8>(v20346)
  t763 = extract<63:56>(v20359)
  t764 = extract<55:48>(v20359)
  t765 = extract<47:40>(v20359)
  t766 = extract<39:32>(v20359)
  t767 = extract<31:24>(v20359)
  t768 = extract<23:16>(v20359)
  t769 = extract<15:8>(v20359)
  t770 = extract<63:56>(v20372)
  t771 = extract<55:48>(v20372)
  t772 = extract<47:40>(v20372)
  t773 = extract<39:32>(v20372)
  t774 = extract<31:24>(v20372)
  t775 = extract<23:16>(v20372)
  t776 = extract<15:8>(v20372)
  t777 = extract<63:56>(v19317)
  t778 = extract<55:48>(v19317)
  t779 = extract<47:40>(v19317)
  t780 = extract<39:32>(v19317)
  t781 = extract<31:24>(v19317)
  t782 = extract<23:16>(v19317)
  t783 = extract<15:8>(v19317)
  t784 = extract<63:56>(v19540)
  t785 = extract<55:48>(v19540)
  t786 = extract<47:40>(v19540)
  t787 = extract<39:32>(v19540)
  t788 = extract<31:24>(v19540)
  t789 = extract<23:16>(v19540)
  t790 = extract<15:8>(v19540)
  t791 = extract<63:56>(v20261)
  t792 = extract<55:48>(v20261)
  t793 = extract<47:40>(v20261)
  t794 = extract<39:32>(v20261)
  t795 = extract<31:24>(v20261)
  t796 = extract<23:16>(v20261)
  t797 = extract<15:8>(v20261)
  t798 = extract<63:56>(v20450)
  t799 = extract<55:48>(v20450)
  t800 = extract<47:40>(v20450)
  t801 = extract<39:32>(v20450)
  t802 = extract<31:24>(v20450)
  t803 = extract<23:16>(v20450)
  t804 = extract<15:8>(v20450)
  t805 = extract<63:56>(v20498)
  t806 = extract<55:48>(v20498)
  t807 = extract<47:40>(v20498)
  t808 = extract<39:32>(v20498)
  t809 = extract<31:24>(v20498)
  t810 = extract<23:16>(v20498)
  t811 = extract<15:8>(v20498)
  t812 = extract<63:56>(v20568)
  t813 = extract<55:48>(v20568)
  t814 = extract<47:40>(v20568)
  t815 = extract<39:32>(v20568)
  t816 = extract<31:24>(v20568)
  t817 = extract<23:16>(v20568)
  t818 = extract<15:8>(v20568)
  t819 = extract<63:56>(v20597)
  t820 = extract<55:48>(v20597)
  t821 = extract<47:40>(v20597)
  t822 = extract<39:32>(v20597)
  t823 = extract<31:24>(v20597)
  t824 = extract<23:16>(v20597)
  t825 = extract<15:8>(v20597)
  t826 = extract<63:56>(v20822)
  t827 = extract<55:48>(v20822)
  t828 = extract<47:40>(v20822)
  t829 = extract<39:32>(v20822)
  t830 = extract<31:24>(v20822)
  t831 = extract<23:16>(v20822)
  t832 = extract<15:8>(v20822)
  t833 = extract<63:56>(v20826)
  t834 = extract<55:48>(v20826)
  t835 = extract<47:40>(v20826)
  t836 = extract<39:32>(v20826)
  t837 = extract<31:24>(v20826)
  t838 = extract<23:16>(v20826)
  t839 = extract<15:8>(v20826)
  t840 = extract<63:56>(v20836)
  t841 = extract<55:48>(v20836)
  t842 = extract<47:40>(v20836)
  t843 = extract<39:32>(v20836)
  t844 = extract<31:24>(v20836)
  t845 = extract<23:16>(v20836)
  t846 = extract<15:8>(v20836)
  t847 = extract<63:56>(v20842)
  t848 = extract<55:48>(v20842)
  t849 = extract<47:40>(v20842)
  t850 = extract<39:32>(v20842)
  t851 = extract<31:24>(v20842)
  t852 = extract<23:16>(v20842)
  t853 = extract<15:8>(v20842)
  t854 = extract<63:56>(v20800)
  t855 = extract<55:48>(v20800)
  t856 = extract<47:40>(v20800)
  t857 = extract<39:32>(v20800)
  t858 = extract<31:24>(v20800)
  t859 = extract<23:16>(v20800)
  t860 = extract<15:8>(v20800)
  t861 = extract<63:56>(v20834)
  t862 = extract<55:48>(v20834)
  t863 = extract<47:40>(v20834)
  t864 = extract<39:32>(v20834)
  t865 = extract<31:24>(v20834)
  t866 = extract<23:16>(v20834)
  t867 = extract<15:8>(v20834)
  t868 = extract<7:0>(v21109)
  t869 = (0x2 * extract<7:0>(v21109))
  t870 = (0x3 * extract<7:0>(v21109))
  t871 = (0x4 * extract<7:0>(v21109))
  t872 = (0x5 * extract<7:0>(v21109))
  t873 = (0x6 * extract<7:0>(v21109))
  t874 = (0x7 * extract<7:0>(v21109))
  t875 = (0x8 * extract<7:0>(v21109))
  t876 = (0x9 * extract<7:0>(v21109))
  t877 = (0xa * extract<7:0>(v21109))
  t878 = (0xb * extract<7:0>(v21109))
  t879 = (0xc * extract<7:0>(v21109))
  t880 = (0xd * extract<7:0>(v21109))
  t881 = (0xe * extract<7:0>(v21109))
  t882 = (0xf * extract<7:0>(v21109))
  t883 = (0x10 * extract<7:0>(v21109))
  t884 = (0x11 * extract<7:0>(v21109))
  t885 = (0x12 * extract<7:0>(v21109))
  t886 = (0x13 * extract<7:0>(v21109))
  t887 = (0x14 * extract<7:0>(v21109))
  t888 = (0x15 * extract<7:0>(v21109))
  t889 = (0x16 * extract<7:0>(v21109))
  t890 = (0x17 * extract<7:0>(v21109))
  t891 = (0x18 * extract<7:0>(v21109))
  t892 = (0x19 * extract<7:0>(v21109))
  t893 = (0x1a * extract<7:0>(v21109))
  t894 = (0x1b * extract<7:0>(v21109))
  t895 = (0x1c * extract<7:0>(v21109))
  t896 = (0x1d * extract<7:0>(v21109))
  t897 = (0x1e * extract<7:0>(v21109))
  t898 = (0x1f * extract<7:0>(v21109))
  t899 = (0x20 * extract<7:0>(v21109))
  t900 = (0x21 * extract<7:0>(v21109))
  t901 = (0x22 * extract<7:0>(v21109))
  t902 = (0x23 * extract<7:0>(v21109))
  t903 = (0x24 * extract<7:0>(v21109))
  t904 = (0x25 * extract<7:0>(v21109))
  t905 = (0x26 * extract<7:0>(v21109))
  t906 = (0x27 * extract<7:0>(v21109))
  t907 = (0x28 * extract<7:0>(v21109))
  t908 = (0x29 * extract<7:0>(v21109))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c1ca46: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181402ea5: mov rbp, rsp
    rbp = v2770;

    // 0x181402eaf: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x181402ebb: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181402ec7: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181402ed6: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x181402ede: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x181402f11: mov r8, rdx
    r8 = v2833;

    // 0x181402f2a: imul rdx, r9
    rdx = t1;

    // 0x181402f38: imul rax, rsi
    rax = t2;

    // 0x181402f43: sub rdx, r11
    rdx = t3;

    // 0x181402f46: add rdx, rax
    rdx = t4;

    // 0x181402f71: lea eax, [rcx + 0x40]
    rax = t5;

    // 0x181402f79: and eax, edi
    rax = t6;

    // 0x181402f81: mov r8, rcx
    r8 = v2831;

    // 0x181402f84: shr r8, 0x1f
    r8 = t7;

    // 0x181402f8d: setb dil
    rdi = t8;

    // 0x181402f91: add r8d, edi
    r8 = t9;

    // 0x181402f94: mov r9, r8
    r9 = v3014;

    // 0x181402f97: shl r9, 0x1f
    r9 = t10;

    // 0x181402f9b: or rax, r9
    rax = t11;

    // 0x181402f9e: shr rcx, 0x3e
    rcx = t12;

    // 0x181402fa9: sete bl
    rbx = t13;

    // 0x181402fac: and dil, bl
    rdi = t14;

    // 0x181402faf: add dil, cl
    rdi = t15;

    // 0x181402fb9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181402fc4: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181402fd0: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181402fd9: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181402fe8: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x181402ff7: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181403015: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181403024: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181403042: movzx esi, dil
    rsi = t16;

    // 0x181403046: shl rsi, 0x3e
    rsi = t17;

    // 0x181403054: mov r8, r9
    r8 = v3210;

    // 0x181403057: xor r8, rdi
    r8 = v3223;

    // 0x18140305e: mov rcx, r8
    rcx = v3234;

    // 0x181403065: mov rdx, r8
    rdx = v3234;

    // 0x181403079: and rax, r10
    rax = t18;

    // 0x18140307c: or rax, rsi
    rax = t19;

    // 0x181403090: mov rdi, r9
    rdi = v3210;

    // 0x181403093: xor rdi, rsi
    rdi = v3290;

    // 0x18140309a: mov rcx, rdi
    rcx = v3301;

    // 0x1814030a1: mov r8, rdi
    r8 = v3301;

    // 0x1814030b5: mov rbx, r8
    rbx = v3337;

    // 0x1814030c2: mov rdi, r9
    rdi = v3210;

    // 0x1814030c9: xor rdi, rsi
    rdi = v3350;

    // 0x1814030d0: mov rcx, rdi
    rcx = v3372;

    // 0x1814030d7: mov r8, rdi
    r8 = v3372;

    // 0x18140310c: mov rdx, rax
    rdx = v3272;

    // 0x18140310f: sub rdx, r11
    rdx = t20;

    // 0x181403114: or rdi, rcx
    rdi = v3403;

    // 0x181403125: mov r8, r9
    r8 = v3210;

    // 0x181403128: xor r8, rdi
    r8 = v3474;

    // 0x18140312f: mov rcx, r8
    rcx = v3485;

    // 0x181403136: mov r9, r8
    r9 = v3485;

    // 0x181403169: mov rcx, rsi
    rcx = v3553;

    // 0x18140316c: mov r8, rsi
    r8 = v3553;

    // 0x18140316f: sub rcx, rax
    rcx = t21;

    // 0x181403172: imul rcx, rdi
    rcx = v3559;

    // 0x181403176: add rcx, rdx
    rcx = t22;

    // 0x181403181: mov rax, rdx
    rax = v3583;

    // 0x181403187: mov rcx, rsi
    rcx = v3553;

    // 0x18140318a: sub rcx, rdx
    rcx = v3595;

    // 0x18140318d: mov rbx, rdx
    rbx = v3583;

    // 0x181403190: imul rcx, rdi
    rcx = v3597;

    // 0x18140319f: mov rax, rsi
    rax = v3623;

    // 0x1814031a5: mov r9, r11
    r9 = v2911;

    // 0x1814031a8: mov rcx, r8
    rcx = v3557;

    // 0x1814031ab: sub rcx, rsi
    rcx = v3637;

    // 0x1814031ae: imul rcx, rdi
    rcx = v3639;

    // 0x1814031b2: mov r11, rdi
    r11 = v3546;

    // 0x1814031c9: mov rdx, rsi
    rdx = v3623;

    // 0x1814031cc: mov r8, rsi
    r8 = v3623;

    // 0x1814031e5: mov rdi, rdx
    rdi = v3724;

    // 0x1814031ec: or rax, rdi
    rax = v3678;

    // 0x1814031ef: mov rdi, r8
    rdi = v3687;

    // 0x181403210: or rax, rdx
    rax = v3790;

    // 0x181403217: mov r10, r9
    r10 = v3635;

    // 0x181403224: mov rsi, rcx
    rsi = v3804;

    // 0x181403227: mov r14, rcx
    r14 = v3804;

    // 0x18140322a: xor rsi, rdx
    rsi = v3808;

    // 0x181403231: mov rcx, rsi
    rcx = v3821;

    // 0x181403238: mov rdi, rsi
    rdi = v3821;

    // 0x181403245: mov r9, rdi
    r9 = v3850;

    // 0x181403252: mov r8, r14
    r8 = v3812;

    // 0x181403255: xor r8, rdi
    r8 = v3859;

    // 0x18140325c: mov rcx, r8
    rcx = v3870;

    // 0x181403263: mov rsi, r8
    rsi = v3870;

    // 0x181403285: mov rdi, r14
    rdi = v3812;

    // 0x18140328c: xor rdi, rdx
    rdi = v3921;

    // 0x181403293: mov rcx, rdi
    rcx = v3943;

    // 0x18140329a: mov r8, rdi
    r8 = v3943;

    // 0x1814032bb: mov r15, r9
    r15 = v3899;

    // 0x1814032cf: mov rdx, rax
    rdx = v3797;

    // 0x1814032d7: or rdi, rcx
    rdi = v3974;

    // 0x1814032e8: mov r8, r14
    r8 = v3812;

    // 0x1814032eb: xor r8, rdi
    r8 = v4047;

    // 0x1814032f2: mov rcx, r8
    rcx = v4058;

    // 0x1814032f9: mov r9, r8
    r9 = v4058;

    // 0x181403332: mov rcx, r10
    rcx = v4137;

    // 0x18140333b: imul rcx, r12
    rcx = v4141;

    // 0x18140334a: mov r14, rbx
    r14 = v3605;

    // 0x181403357: mov rdx, rbx
    rdx = v3605;

    // 0x181403369: mov r15, rdx
    r15 = v4198;

    // 0x181403373: mov rdx, rdi
    rdx = v4222;

    // 0x18140337a: or rsi, rdx
    rsi = v4189;

    // 0x18140337d: mov rdx, rbx
    rdx = v3605;

    // 0x1814033b4: mov r9, rcx
    r9 = v4291;

    // 0x1814033b7: mov r11, rcx
    r11 = v4291;

    // 0x1814033ba: xor r9, rdi
    r9 = v4310;

    // 0x1814033c1: mov rcx, r9
    rcx = v4323;

    // 0x1814033c8: mov r8, r9
    r8 = v4323;

    // 0x1814033df: or rsi, rax
    rsi = v4354;

    // 0x1814033f3: mov rdi, r11
    rdi = v4314;

    // 0x1814033f6: xor rdi, rax
    rdi = v4379;

    // 0x1814033fd: mov rcx, rdi
    rcx = v4390;

    // 0x181403404: mov r9, rdi
    r9 = v4390;

    // 0x18140340b: shr r9, cl
    r9 = v4405;

    // 0x181403415: mov rdi, r10
    rdi = v4137;

    // 0x181403421: mov rbx, r9
    rbx = v4426;

    // 0x18140344b: mov r9, r11
    r9 = v4314;

    // 0x181403452: xor r9, r8
    r9 = v4492;

    // 0x181403459: mov rcx, r9
    rcx = v4514;

    // 0x181403460: mov r10, r9
    r10 = v4514;

    // 0x1814034a1: mov r10, r11
    r10 = v4314;

    // 0x1814034a4: xor r10, r9
    r10 = v4607;

    // 0x1814034ab: mov rcx, r10
    rcx = v4618;

    // 0x1814034b2: mov r11, r10
    r11 = v4618;

    // 0x1814034e5: or r9, r8
    r9 = v4702;

    // 0x1814034e8: or rax, r12
    rax = v4490;

    // 0x1814034eb: or rax, r9
    rax = v4711;

    // 0x1814034ee: imul rdi, rax
    rdi = v4432;

    // 0x181403512: mov r8, rsi
    r8 = v4769;

    // 0x181403519: or r10, r8
    r10 = v4745;

    // 0x18140353d: or r10, rcx
    r10 = v4822;

    // 0x181403555: mov rsi, rcx
    rsi = v4838;

    // 0x181403558: mov rbx, rcx
    rbx = v4838;

    // 0x18140355b: xor rsi, rdx
    rsi = v4840;

    // 0x181403562: mov rcx, rsi
    rcx = v4853;

    // 0x181403569: mov rdi, rsi
    rdi = v4853;

    // 0x18140357d: mov r9, rbx
    r9 = v4844;

    // 0x181403580: xor r9, r8
    r9 = v4882;

    // 0x181403587: mov rcx, r9
    rcx = v4893;

    // 0x18140358e: mov r13, r9
    r13 = v4893;

    // 0x1814035ad: mov rdx, r14
    rdx = v4944;

    // 0x1814035d6: mov r8, rbx
    r8 = v4844;

    // 0x1814035dd: xor r8, rdi
    r8 = v4990;

    // 0x1814035e4: mov rcx, r8
    rcx = v5012;

    // 0x1814035eb: mov r9, r8
    r9 = v5012;

    // 0x18140361f: mov r8, rbx
    r8 = v4844;

    // 0x181403622: xor r8, rdi
    r8 = v5080;

    // 0x181403629: mov rcx, r8
    rcx = v5091;

    // 0x181403630: mov r9, r8
    r9 = v5091;

    // 0x18140366f: imul rax, rdx
    rax = v4948;

    // 0x18140367f: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4314;

    // 0x181403687: or rbx, rax
    rbx = v5203;

    // 0x181403698: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3132;

    // 0x18140369f: mov rax, r14
    rax = v4944;

    // 0x1814036b6: mov r10, rbx
    r10 = v5214;

    // 0x1814036b9: xor r10, rsi
    r10 = v5261;

    // 0x1814036c0: mov rcx, r10
    rcx = v5272;

    // 0x1814036c7: mov r14, r10
    r14 = v5272;

    // 0x1814036ef: mov r10, rbx
    r10 = v5214;

    // 0x1814036f2: xor r10, rax
    r10 = v5322;

    // 0x1814036f9: mov rcx, r10
    rcx = v5333;

    // 0x181403700: mov rsi, r10
    rsi = v5333;

    // 0x181403711: mov r10, rdi
    r10 = v5230;

    // 0x181403748: mov r11, rbx
    r11 = v5214;

    // 0x18140374b: xor r11, rax
    r11 = v5436;

    // 0x181403752: mov rcx, r11
    rcx = v5447;

    // 0x181403759: mov rsi, r11
    rsi = v5447;

    // 0x181403793: mov rdi, rbx
    rdi = v5214;

    // 0x181403796: xor rdi, rsi
    rdi = v5533;

    // 0x18140379d: mov rcx, rdi
    rcx = v5544;

    // 0x1814037a4: mov r11, rdi
    r11 = v5544;

    // 0x1814037d9: or rcx, rax
    rcx = v5619;

    // 0x1814037e3: or r12, r15
    r12 = v4149;

    // 0x1814037fc: imul r8, r12
    r8 = v5303;

    // 0x181403803: mov r11, rax
    r11 = v5682;

    // 0x181403814: mov rax, qword ptr [rbp - 0x80]
    rax = v5234;

    // 0x181403828: imul r8, r12
    r8 = v5713;

    // 0x181403839: mov r10, qword ptr [rbp - 0x90]
    r10 = v3184;

    // 0x181403840: mov rdi, r10
    rdi = v5735;

    // 0x181403843: xor rdi, rsi
    rdi = v5733;

    // 0x18140384a: mov rcx, rdi
    rcx = v5746;

    // 0x181403851: mov r9, rdi
    r9 = v5746;

    // 0x18140386b: mov r12, rax
    r12 = v5785;

    // 0x18140387f: mov rsi, r10
    rsi = v5735;

    // 0x181403882: mov r15, r10
    r15 = v5735;

    // 0x181403885: xor rsi, rdx
    rsi = v5806;

    // 0x18140388c: mov rcx, rsi
    rcx = v5819;

    // 0x181403893: mov rax, rsi
    rax = v5819;

    // 0x1814038a7: mov r8, r10
    r8 = v5735;

    // 0x1814038aa: xor r8, rdi
    r8 = v5848;

    // 0x1814038b1: mov rcx, r8
    rcx = v5859;

    // 0x1814038b8: mov r10, r8
    r10 = v5859;

    // 0x1814038ea: mov rdi, r15
    rdi = v5810;

    // 0x1814038ed: xor rdi, rdx
    rdi = v5926;

    // 0x1814038f4: mov rcx, rdi
    rcx = v5937;

    // 0x1814038fb: mov r8, rdi
    r8 = v5937;

    // 0x18140391c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2895;

    // 0x18140395e: mov rdi, r15
    rdi = v5810;

    // 0x181403961: xor rdi, rsi
    rdi = v6069;

    // 0x181403968: mov rcx, rdi
    rcx = v6080;

    // 0x18140396f: mov r10, rdi
    r10 = v6080;

    // 0x18140399b: mov rdi, rax
    rdi = v6141;

    // 0x1814039a5: mov rax, qword ptr [rbp - 8]
    rax = v5518;

    // 0x1814039b6: mov r12, rax
    r12 = v6179;

    // 0x1814039c7: xor rbx, rax
    rbx = v6199;

    // 0x1814039ce: mov rcx, rbx
    rcx = v6208;

    // 0x1814039d5: mov rsi, rbx
    rsi = v6208;

    // 0x1814039ed: mov r8, qword ptr [rbp - 0x20]
    r8 = v2833;

    // 0x1814039f4: mov rcx, rdx
    rcx = v5993;

    // 0x181403a07: sub rdx, r11
    rdx = v6283;

    // 0x181403a0e: add rdx, r11
    rdx = v6255;

    // 0x181403a11: sub rsi, rdx
    rsi = v6248;

    // 0x181403a37: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4689;

    // 0x181403a3f: mov rax, rcx
    rax = v6359;

    // 0x181403a50: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4844;

    // 0x181403a54: xor rdi, r10
    rdi = v6379;

    // 0x181403a5b: mov rcx, rdi
    rcx = v6390;

    // 0x181403a62: mov rsi, rdi
    rsi = v6390;

    // 0x181403a79: mov r9, qword ptr [rbp - 0x10]
    r9 = v4314;

    // 0x181403a7d: xor r9, rdi
    r9 = v6426;

    // 0x181403a84: mov rcx, r9
    rcx = v6437;

    // 0x181403a8b: mov rbx, r9
    rbx = v6437;

    // 0x181403ac1: mov rsi, rbx
    rsi = v6516;

    // 0x181403ac4: sub rsi, rdx
    rsi = v6539;

    // 0x181403ac7: sub rsi, r11
    rsi = v6541;

    // 0x181403ad4: mov r8, qword ptr [rbp - 0x78]
    r8 = v3812;

    // 0x181403ad8: xor r8, rdi
    r8 = v6557;

    // 0x181403adf: mov rcx, r8
    rcx = v6568;

    // 0x181403ae6: mov r9, r8
    r9 = v6568;

    // 0x181403b10: mov rcx, r9
    rcx = v6618;

    // 0x181403b13: sub rcx, rdx
    rcx = v6640;

    // 0x181403b16: sub rcx, r11
    rcx = v6642;

    // 0x181403b19: sub rcx, rbx
    rcx = v6650;

    // 0x181403b33: mov r13, qword ptr [rbp - 0x50]
    r13 = v3106;

    // 0x181403b37: mov r8, r13
    r8 = v6678;

    // 0x181403b3a: xor r8, rsi
    r8 = t23;

    // 0x181403b3d: imul r8, rsi
    r8 = t24;

    // 0x181403b41: mov rcx, r8
    rcx = v6689;

    // 0x181403b44: shr rcx, 0x3c
    rcx = t25;

    // 0x181403b48: mov rdi, r8
    rdi = v6689;

    // 0x181403b4b: shr rdi, 0x20
    rdi = t26;

    // 0x181403b4f: shr rdi, cl
    rdi = t27;

    // 0x181403b5c: mov r10, r13
    r10 = v6678;

    // 0x181403b5f: xor r10, r9
    r10 = t28;

    // 0x181403b62: imul r10, r9
    r10 = t29;

    // 0x181403b66: mov rcx, r10
    rcx = v6729;

    // 0x181403b69: shr rcx, 0x3c
    rcx = t30;

    // 0x181403b6d: mov r14, r10
    r14 = v6729;

    // 0x181403b70: shr r14, 0x20
    r14 = t31;

    // 0x181403b74: shr r14, cl
    r14 = t32;

    // 0x181403b77: xor rdi, r8
    rdi = t33;

    // 0x181403b7a: imul rdi, rsi
    rdi = t34;

    // 0x181403b7e: xor r14, r10
    r14 = t35;

    // 0x181403b81: imul r14, r9
    r14 = t36;

    // 0x181403b85: mov rax, qword ptr [rbp - 0x28]
    rax = v4119;

    // 0x181403b94: xor rdi, r14
    rdi = t37;

    // 0x181403ba3: xor rsi, rdi
    rsi = t38;

    // 0x181403bad: mov rax, qword ptr [rbp - 0xe0]
    rax = v5995;

    // 0x181403bbc: setne cl
    rcx = t39;

    // 0x181403bcd: mov r8, r13
    r8 = v6678;

    // 0x181403bd0: xor r8, rdi
    r8 = t40;

    // 0x181403bd3: imul r8, rdi
    r8 = t41;

    // 0x181403bd7: mov rcx, r8
    rcx = v6868;

    // 0x181403bda: shr rcx, 0x3c
    rcx = t42;

    // 0x181403bde: mov r9, r8
    r9 = v6868;

    // 0x181403be1: shr r9, 0x20
    r9 = t43;

    // 0x181403be5: shr r9, cl
    r9 = t44;

    // 0x181403be8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6010;

    // 0x181403bf3: xor r9, r8
    r9 = t45;

    // 0x181403bf6: imul r9, rdi
    r9 = t46;

    // 0x181403bfa: xor r9, r14
    r9 = t47;

    // 0x181403c09: xor rdi, r9
    rdi = t48;

    // 0x181403c0c: setne al
    rax = t49;

    // 0x181403c1d: mov rax, r13
    rax = v6678;

    // 0x181403c20: mov r9, r13
    r9 = v6678;

    // 0x181403c23: xor r9, r8
    r9 = t50;

    // 0x181403c26: imul r9, r8
    r9 = t51;

    // 0x181403c2a: mov rcx, r9
    rcx = v6970;

    // 0x181403c2d: shr rcx, 0x3c
    rcx = t52;

    // 0x181403c31: mov r10, r9
    r10 = v6970;

    // 0x181403c34: shr r10, 0x20
    r10 = t53;

    // 0x181403c38: shr r10, cl
    r10 = t54;

    // 0x181403c3b: xor r10, r9
    r10 = t55;

    // 0x181403c3e: imul r10, r8
    r10 = t56;

    // 0x181403c42: xor r10, r14
    r10 = t57;

    // 0x181403c52: xor rcx, r10
    rcx = t58;

    // 0x181403c55: setne r13b
    r13 = t59;

    // 0x181403c59: or rdi, rsi
    rdi = t60;

    // 0x181403c5f: or rdi, rcx
    rdi = t61;

    // 0x181403c62: sete r10b
    r10 = t62;

    // 0x181403c70: mov rdi, rax
    rdi = v6959;

    // 0x181403c73: xor rdi, rsi
    rdi = t63;

    // 0x181403c76: imul rdi, rsi
    rdi = t64;

    // 0x181403c7a: mov rcx, rdi
    rcx = v7069;

    // 0x181403c7d: shr rcx, 0x3c
    rcx = t65;

    // 0x181403c81: mov r8, rdi
    r8 = v7069;

    // 0x181403c84: shr r8, 0x20
    r8 = t66;

    // 0x181403c88: shr r8, cl
    r8 = t67;

    // 0x181403c8b: xor r8, rdi
    r8 = t68;

    // 0x181403c8e: imul r8, rsi
    r8 = t69;

    // 0x181403c92: xor r8, r14
    r8 = t70;

    // 0x181403c99: mov rcx, r8
    rcx = v7109;

    // 0x181403c9c: sub rcx, rdx
    rcx = v7127;

    // 0x181403c9f: sub rcx, r11
    rcx = v7129;

    // 0x181403ca2: sub rcx, rbx
    rcx = v7137;

    // 0x181403ca5: sub rcx, r12
    rcx = v7145;

    // 0x181403cb2: add rsi, rcx
    rsi = t71;

    // 0x181403cbf: mov r8, qword ptr [rbp - 0x30]
    r8 = v3210;

    // 0x181403cc3: xor r8, rdi
    r8 = v7171;

    // 0x181403cca: mov rcx, r8
    rcx = v7182;

    // 0x181403cd1: mov rax, r8
    rax = v7182;

    // 0x181403cdb: mov rcx, r10
    rcx = v7056;

    // 0x181403cde: mov r9, qword ptr [rbp - 0x18]
    r9 = v2895;

    // 0x181403ce5: mov r10, qword ptr [rbp - 0x98]
    r10 = v3546;

    // 0x181403d05: mov r14, rcx
    r14 = v7215;

    // 0x181403d0c: mov rcx, rax
    rcx = v7242;

    // 0x181403d0f: sub rcx, rdx
    rcx = v7277;

    // 0x181403d12: sub rcx, r11
    rcx = v7279;

    // 0x181403d15: sub rcx, rbx
    rcx = v7287;

    // 0x181403d18: sub rcx, r12
    rcx = v7295;

    // 0x181403d1b: sub rcx, rsi
    rcx = v7303;

    // 0x181403d2b: add rdx, qword ptr [rbp - 0xd0]
    rdx = v3080;

    // 0x181403d32: add rdx, r11
    rdx = v7329;

    // 0x181403d35: add rdx, rbx
    rdx = v7337;

    // 0x181403d38: add rdx, r12
    rdx = v7345;

    // 0x181403d3b: add rdx, rsi
    rdx = v7353;

    // 0x181403d4f: add r9, rdi
    r9 = v7371;

    // 0x181403d59: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6782;

    // 0x181403d5d: or rcx, qword ptr [rbp - 0x48]
    rcx = v6265;

    // 0x181403d65: mov rax, qword ptr [rbp - 0x40]
    rax = v6359;

    // 0x181403d69: or rax, rcx
    rax = v7404;

    // 0x181403d6c: or rax, qword ptr [rbp - 8]
    rax = v6179;

    // 0x181403d70: mov r8, qword ptr [rbp - 0x118]
    r8 = v2792;

    // 0x181403d97: add rax, r8
    rax = v7438;

    // 0x181403da4: imul rdx, r8
    rdx = t72;

    // 0x181403da8: imul r8, rsi
    r8 = t73;

    // 0x181403dac: add rdx, rcx
    rdx = v7466;

    // 0x181403daf: add r8, rcx
    r8 = v7470;

    // 0x181403db6: add rax, rdx
    rax = v7456;

    // 0x181403db9: sub r8, rdx
    r8 = v7482;

    // 0x181403dc0: add r8, rax
    r8 = v7494;

    // 0x181403dc8: mov r11, qword ptr [rbp - 0x108]
    r11 = v3605;

    // 0x181403dfd: mov rdi, rsi
    rdi = v7613;

    // 0x181403e04: or rax, rdi
    rax = v7623;

    // 0x181403e07: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4198;

    // 0x181403e15: mov r14, rbx
    r14 = v7639;

    // 0x181403e1f: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x181403e54: or rax, rcx
    rax = v7744;

    // 0x181403e57: or r13, qword ptr [rbp - 0x68]
    r13 = t74;

    // 0x181403e5b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6944;

    // 0x181403e5f: or rcx, r13
    rcx = t75;

    // 0x181403e62: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2852;

    // 0x181403e69: or rdx, r10
    rdx = v7774;

    // 0x181403e6c: or rcx, rdx
    rcx = t76;

    // 0x181403e73: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7215;

    // 0x181403e77: or rdx, rbx
    rdx = v7776;

    // 0x181403e7a: mov r14, qword ptr [rbp - 0x28]
    r14 = v6782;

    // 0x181403e7e: or rdx, r14
    rdx = v7803;

    // 0x181403e8f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3093;

    // 0x181403e96: sub rcx, rax
    rcx = v7833;

    // 0x181403e99: mov r9, qword ptr [rbp - 0x40]
    r9 = v6359;

    // 0x181403e9d: or rdx, r9
    rdx = v7826;

    // 0x181403ea0: imul rcx, rdx
    rcx = v7835;

    // 0x181403ea4: add rcx, rax
    rcx = v7852;

    // 0x181403eb6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2833;

    // 0x181403ebd: mov r8, r11
    r8 = v7524;

    // 0x181403ec0: mov rsi, r11
    rsi = v7524;

    // 0x181403ec3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3106;

    // 0x181403ec7: sub rsi, rdi
    rsi = t77;

    // 0x181403ed3: mov rcx, rsi
    rcx = v7892;

    // 0x181403ed6: mov r11, qword ptr [rbp - 0x48]
    r11 = v6265;

    // 0x181403ede: sub r8, rdi
    r8 = t77;

    // 0x181403ee1: add rdi, rcx
    rdi = v7890;

    // 0x181403ee4: sub r8, rcx
    r8 = v7930;

    // 0x181403ee7: mov r15, qword ptr [rbp - 8]
    r15 = v6179;

    // 0x181403eef: add rcx, r8
    rcx = v7956;

    // 0x181403ef2: add r8, rdi
    r8 = v7938;

    // 0x181403ef5: sub rsi, rcx
    rsi = v7892;

    // 0x181403ef8: mov rdi, r9
    rdi = v7843;

    // 0x181403eff: add rcx, rdi
    rcx = v7986;

    // 0x181403f02: sub rsi, rdi
    rsi = v7976;

    // 0x181403f05: add r8, rdi
    r8 = v7968;

    // 0x181403f0b: mov rdi, rcx
    rdi = v8014;

    // 0x181403f12: sub rsi, rdi
    rsi = v7998;

    // 0x181403f15: sub rcx, rdi
    rcx = v8014;

    // 0x181403f18: add r8, rdi
    r8 = v8006;

    // 0x181403f1f: sub rcx, rsi
    rcx = v8036;

    // 0x181403f22: add r8, rsi
    r8 = v8044;

    // 0x181403f30: add r8, rcx
    r8 = v8064;

    // 0x181403f38: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3132;

    // 0x181403f3f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3119;

    // 0x181403f46: sub rcx, rsi
    rcx = t78;

    // 0x181403f49: sub rcx, rax
    rcx = t79;

    // 0x181403f4c: mov r8, rcx
    r8 = v8118;

    // 0x181403f59: add rcx, r8
    rcx = t80;

    // 0x181403f6c: imul rcx, rdx
    rcx = v8130;

    // 0x181403f70: add rsi, rcx
    rsi = t81;

    // 0x181403f7b: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3197;

    // 0x181403f82: mov rax, qword ptr [rbp - 0x138]
    rax = v3145;

    // 0x181403f89: sub rax, rsi
    rax = v8181;

    // 0x181403f8c: imul rax, rdx
    rax = v8183;

    // 0x181403f90: add rax, rsi
    rax = v8191;

    // 0x181403f9b: or r10, rbx
    r10 = v7801;

    // 0x181403f9e: or r10, qword ptr [rbp - 0x60]
    r10 = v7404;

    // 0x181403fa2: or r10, r9
    r10 = v7843;

    // 0x181403fa5: or r10, r15
    r10 = v7954;

    // 0x181403fb2: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2818;

    // 0x181403fb9: imul rcx, rdx
    rcx = t82;

    // 0x181403fc1: add rcx, rdx
    rcx = v8244;

    // 0x181403fda: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3158;

    // 0x181403fe4: mov rax, r10
    rax = v8281;

    // 0x181403feb: mov r9, r11
    r9 = v7924;

    // 0x181403fee: add rdx, rax
    rdx = v8279;

    // 0x181403fff: mov rcx, rsi
    rcx = v8179;

    // 0x181404009: add rax, rcx
    rax = v8321;

    // 0x18140400c: sub r10, rax
    r10 = v8281;

    // 0x181404012: lea rax, [rdx + rcx]
    rax = v8297;

    // 0x18140401a: sub r13, rcx
    r13 = v8341;

    // 0x18140402b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6141;

    // 0x181404052: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3184;

    // 0x181404093: add rax, rcx
    rax = v8424;

    // 0x181404096: add r8, rax
    r8 = v8428;

    // 0x181404099: mov rdx, r8
    rdx = v8436;

    // 0x1814040a0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6831;

    // 0x1814040a4: add rsi, rax
    rsi = v8428;

    // 0x1814040a7: sub rsi, rdx
    rsi = v8452;

    // 0x1814040b2: sub r8, rdx
    r8 = v8436;

    // 0x1814040b5: sub r8, rsi
    r8 = v8483;

    // 0x1814040c2: sub rdi, r12
    rdi = v8499;

    // 0x1814040c9: mov rsi, r9
    rsi = v8295;

    // 0x1814040cc: add rdi, r12
    rdi = v8382;

    // 0x1814040cf: mov r15, qword ptr [rbp - 0x58]
    r15 = v6516;

    // 0x1814040d3: sub r15, rdi
    r15 = v8523;

    // 0x1814040ed: add r15, r14
    r15 = v8543;

    // 0x1814040f8: sub r14, r15
    r14 = v8394;

    // 0x181404105: add r12, r14
    r12 = v8576;

    // 0x18140410d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6359;

    // 0x181404115: or rsi, qword ptr [rbp - 0x28]
    rsi = v6782;

    // 0x18140411d: sub r14, r12
    r14 = v8568;

    // 0x18140412a: add r15, r14
    r15 = v8615;

    // 0x181404139: mov r15, qword ptr [rbp - 0x20]
    r15 = v8349;

    // 0x18140413d: add r15, rsi
    r15 = v8644;

    // 0x181404140: sub r13, rsi
    r13 = v8362;

    // 0x181404143: sub r10, rsi
    r10 = v8333;

    // 0x18140414b: add r15, r13
    r15 = v8646;

    // 0x18140414e: mov rsi, r15
    rsi = v8674;

    // 0x181404151: sub r10, r13
    r10 = v8662;

    // 0x181404154: mov r15, qword ptr [rbp - 0x98]
    r15 = v7224;

    // 0x18140415f: add r10, rsi
    r10 = v8682;

    // 0x181404162: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2673;

    // 0x18140417a: imul rsi, qword ptr [rbp - 0x38]
    rsi = t83;

    // 0x181404189: add r10, rsi
    r10 = t84;

    // 0x18140418c: imul r10, qword ptr [rbp - 0x158]
    r10 = t85;

    // 0x1814041a8: mov r10, qword ptr [rbp - 0x90]
    r10 = v3184;

    // 0x1814041b3: add r11, rsi
    r11 = v8761;

    // 0x1814041b6: add rax, qword ptr [rbp - 0xc8]
    rax = v3623;

    // 0x1814041cb: sub rcx, rdx
    rcx = v8424;

    // 0x1814041ce: add rcx, rsi
    rcx = v8783;

    // 0x1814041d1: sub rax, rdx
    rax = v8773;

    // 0x1814041d4: add rdx, r11
    rdx = v8765;

    // 0x1814041d7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8468;

    // 0x1814041db: sub rax, rsi
    rax = v8803;

    // 0x1814041de: sub rcx, rsi
    rcx = v8795;

    // 0x1814041e1: add rdx, rsi
    rdx = v8819;

    // 0x1814041e4: sub rax, r8
    rax = v8821;

    // 0x1814041e7: sub rcx, r8
    rcx = v8829;

    // 0x1814041ea: add rdx, r8
    rdx = v8603;

    // 0x1814041ed: mov r8, qword ptr [rbp - 0x30]
    r8 = v7215;

    // 0x1814041f5: sub rcx, rax
    rcx = v8853;

    // 0x1814041f8: add rdx, rax
    rdx = v8871;

    // 0x1814041ff: add rdx, rcx
    rdx = v8891;

    // 0x181404209: mov rax, qword ptr [rbp - 0x78]
    rax = v6618;

    // 0x18140420d: sub rax, rdi
    rax = v8914;

    // 0x181404210: sub rax, r9
    rax = v8916;

    // 0x181404213: mov rcx, rax
    rcx = v8924;

    // 0x181404228: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7242;

    // 0x18140422c: sub rdx, rdi
    rdx = v8948;

    // 0x18140422f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3080;

    // 0x181404236: lea rcx, [rdi + rsi]
    rcx = v8958;

    // 0x18140423a: add rcx, r9
    rcx = v8960;

    // 0x18140423d: sub rdx, r9
    rdx = v8950;

    // 0x181404240: add rcx, rax
    rcx = v8962;

    // 0x181404243: sub rdx, rax
    rdx = v8970;

    // 0x181404257: sub rdx, rax
    rdx = v8986;

    // 0x18140425a: mov rdi, rdx
    rdi = v9008;

    // 0x18140426a: add rax, rcx
    rax = v8978;

    // 0x18140427e: add rcx, rdx
    rcx = v9038;

    // 0x181404295: add rax, qword ptr [rbp - 0x70]
    rax = t86;

    // 0x1814042a0: mov rsi, qword ptr [rbp - 8]
    rsi = v8625;

    // 0x1814042a4: sub r14, rsi
    r14 = v8607;

    // 0x1814042b1: add rax, r14
    rax = v9108;

    // 0x1814042b8: sub r14, rax
    r14 = v9100;

    // 0x1814042c5: add r14, rdx
    r14 = v9130;

    // 0x1814042cc: add rbx, qword ptr [rbp - 0x160]
    rbx = v2805;

    // 0x1814042d3: add rbx, qword ptr [rbp - 0x50]
    rbx = v9144;

    // 0x1814042d7: add rbx, r12
    rbx = v9152;

    // 0x1814042da: add rbx, rsi
    rbx = v9160;

    // 0x1814042dd: add rbx, rax
    rbx = v9168;

    // 0x1814042e0: add rbx, r14
    rbx = v9176;

    // 0x1814042f7: mov r12, r13
    r12 = v8706;

    // 0x181404301: pop rbp
    rbp = v2057;

    // 0x180ccb23c: mov rbp, rsp
    rbp = v9225;

    // 0x180ccb246: mov rax, qword ptr [r12]
    rax = v7383;

    // 0x180ccb251: mov rax, qword ptr [r12 + 8]
    rax = v7514;

    // 0x180ccb25d: mov rax, qword ptr [r12 + 0x38]
    rax = v7856;

    // 0x180ccb269: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180ccb275: mov rax, qword ptr [r12 + 0x78]
    rax = v8087;

    // 0x180ccb281: mov rax, qword ptr [r12 + 0x80]
    rax = v8160;

    // 0x180ccb290: mov rsi, qword ptr [r12 + 0x198]
    rsi = v9050;

    // 0x180ccb2c4: mov rcx, rdx
    rcx = v9374;

    // 0x180ccb2c7: mov rbx, rdx
    rbx = v9374;

    // 0x180ccb2e1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180ccb2f1: add rdx, rax
    rdx = v9366;

    // 0x180ccb2f4: mov rax, qword ptr [r12 + 0xc8]
    rax = v8195;

    // 0x180ccb312: mov eax, dword ptr [r12 + 0x120]
    rax = t87;

    // 0x180ccb31d: mov rax, qword ptr [r12 + 0x170]
    rax = v8895;

    // 0x180ccb329: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180ccb349: mov rcx, rax
    rcx = v9483;

    // 0x180ccb34c: and rcx, r12
    rcx = t88;

    // 0x180ccb34f: lea rsi, [rax + 0x20]
    rsi = t89;

    // 0x180ccb353: and rsi, r12
    rsi = t90;

    // 0x180ccb356: shr rax, 0x24
    rax = t91;

    // 0x180ccb35d: adc eax, 0
    rax = t92;

    // 0x180ccb36a: mov r8, r9
    r8 = v9487;

    // 0x180ccb36d: xor r8, rdi
    r8 = v9533;

    // 0x180ccb374: mov rcx, r8
    rcx = v9544;

    // 0x180ccb37b: mov rdx, r8
    rdx = v9544;

    // 0x180ccb385: shl rax, 0x24
    rax = t93;

    // 0x180ccb389: or rax, rsi
    rax = t94;

    // 0x180ccb39d: mov rdi, r9
    rdi = v9487;

    // 0x180ccb3a0: xor rdi, rsi
    rdi = v9598;

    // 0x180ccb3a7: mov rcx, rdi
    rcx = v9609;

    // 0x180ccb3ae: mov r8, rdi
    r8 = v9609;

    // 0x180ccb3c2: mov r14, r8
    r14 = v9645;

    // 0x180ccb3cf: mov rdi, r9
    rdi = v9487;

    // 0x180ccb3d6: xor rdi, rsi
    rdi = v9658;

    // 0x180ccb3dd: mov rcx, rdi
    rcx = v9680;

    // 0x180ccb3e4: mov r8, rdi
    r8 = v9680;

    // 0x180ccb420: mov rdx, r11
    rdx = v9756;

    // 0x180ccb423: sub rdx, rax
    rdx = t95;

    // 0x180ccb428: or rdi, rcx
    rdi = v9711;

    // 0x180ccb439: mov r8, r9
    r8 = v9487;

    // 0x180ccb43c: xor r8, rdi
    r8 = v9784;

    // 0x180ccb443: mov rcx, r8
    rcx = v9795;

    // 0x180ccb44a: mov r9, r8
    r9 = v9795;

    // 0x180ccb475: imul rdx, rcx
    rdx = v9760;

    // 0x180ccb479: mov rsi, rcx
    rsi = v9856;

    // 0x180ccb47c: mov rcx, rbx
    rcx = v9378;

    // 0x180ccb47f: sub rcx, rax
    rcx = t96;

    // 0x180ccb482: add rax, rdx
    rax = t97;

    // 0x180ccb485: sub rcx, rdx
    rcx = t98;

    // 0x180ccb490: mov rax, r11
    rax = v9756;

    // 0x180ccb496: imul rax, rsi
    rax = v9903;

    // 0x180ccb49a: mov rcx, rbx
    rcx = v9378;

    // 0x180ccb4b5: mov rcx, r11
    rcx = v9756;

    // 0x180ccb4bb: imul rcx, rsi
    rcx = v9960;

    // 0x180ccb4bf: mov r10, rsi
    r10 = v9867;

    // 0x180ccb4c9: mov rdx, rbx
    rdx = v9378;

    // 0x180ccb4d9: mov rax, rdi
    rax = v9945;

    // 0x180ccb4f6: or rax, rsi
    rax = v10026;

    // 0x180ccb503: mov rdi, rcx
    rdi = v10049;

    // 0x180ccb506: mov r9, rcx
    r9 = v10049;

    // 0x180ccb510: mov rcx, rdi
    rcx = v10078;

    // 0x180ccb517: mov rdx, rdi
    rdx = v10078;

    // 0x180ccb52e: mov r8, r9
    r8 = v10069;

    // 0x180ccb531: mov r15, r9
    r15 = v10069;

    // 0x180ccb53b: mov rcx, r8
    rcx = v10127;

    // 0x180ccb542: mov r9, r8
    r9 = v10127;

    // 0x180ccb564: mov rdi, r15
    rdi = v10118;

    // 0x180ccb567: mov r12, r15
    r12 = v10118;

    // 0x180ccb575: mov rcx, rdi
    rcx = v10202;

    // 0x180ccb57c: mov r8, rdi
    r8 = v10202;

    // 0x180ccb59d: mov r15, r9
    r15 = v10167;

    // 0x180ccb5c7: mov r8, r12
    r8 = v10182;

    // 0x180ccb5d1: mov rcx, r8
    rcx = v10315;

    // 0x180ccb5d8: mov r9, r8
    r9 = v10315;

    // 0x180ccb60a: or rcx, r10
    rcx = v9972;

    // 0x180ccb60d: imul r11, rcx
    r11 = v10280;

    // 0x180ccb611: mov r15, rcx
    r15 = v10394;

    // 0x180ccb618: mov rcx, rbx
    rcx = v9378;

    // 0x180ccb62d: mov rdx, r14
    rdx = v9899;

    // 0x180ccb644: mov rax, r14
    rax = v9899;

    // 0x180ccb665: mov r9, r10
    r9 = v10448;

    // 0x180ccb66f: mov rcx, r9
    rcx = v10526;

    // 0x180ccb676: mov r11, r9
    r11 = v10526;

    // 0x180ccb680: or rdi, rsi
    rdi = v10463;

    // 0x180ccb694: mov r8, r10
    r8 = v10448;

    // 0x180ccb697: mov rbx, r10
    rbx = v10448;

    // 0x180ccb6a1: mov rcx, r8
    rcx = v10586;

    // 0x180ccb6a8: mov r10, r8
    r10 = v10586;

    // 0x180ccb6c6: mov r12, r11
    r12 = v10569;

    // 0x180ccb6eb: mov r10, rbx
    r10 = v10577;

    // 0x180ccb6f9: mov rcx, r10
    rcx = v10696;

    // 0x180ccb700: mov r11, r10
    r11 = v10696;

    // 0x180ccb72f: mov r11, rbx
    r11 = v10577;

    // 0x180ccb739: mov rcx, r11
    rcx = v10774;

    // 0x180ccb740: mov rbx, r11
    rbx = v10774;

    // 0x180ccb761: or r9, r15
    r9 = v10405;

    // 0x180ccb766: or rcx, r10
    rcx = v10756;

    // 0x180ccb771: or rsi, r9
    rsi = v10830;

    // 0x180ccb774: imul r8, rsi
    r8 = v10628;

    // 0x180ccb77c: mov rcx, rbx
    rcx = v10875;

    // 0x180ccb7b2: or rax, r8
    rax = v10922;

    // 0x180ccb7bf: mov r8, rcx
    r8 = v10945;

    // 0x180ccb7c2: mov r11, rcx
    r11 = v10945;

    // 0x180ccb7cc: mov rcx, r8
    rcx = v10974;

    // 0x180ccb7d3: mov rdi, r8
    rdi = v10974;

    // 0x180ccb7da: shr rdi, cl
    rdi = v10989;

    // 0x180ccb7ea: mov r8, r11
    r8 = v10965;

    // 0x180ccb7f4: mov rcx, r11
    rcx = v11021;

    // 0x180ccb7fb: mov r14, r11
    r14 = v11021;

    // 0x180ccb81d: mov r9, r8
    r9 = v11012;

    // 0x180ccb82b: mov rcx, r9
    rcx = v11094;

    // 0x180ccb832: mov r11, r9
    r11 = v11094;

    // 0x180ccb853: mov r12, r14
    r12 = v11061;

    // 0x180ccb871: mov rdx, r15
    rdx = v11172;

    // 0x180ccb88a: mov r11, r8
    r11 = v11012;

    // 0x180ccb894: mov rcx, r11
    rcx = v11211;

    // 0x180ccb89b: mov r14, r11
    r14 = v11211;

    // 0x180ccb8c9: or rsi, r12
    rsi = v10864;

    // 0x180ccb8d3: imul rsi, rdx
    rsi = v11176;

    // 0x180ccb8d7: mov rcx, rbx
    rcx = v10875;

    // 0x180ccb8ea: mov r11, qword ptr [rbp - 8]
    r11 = v10577;

    // 0x180ccb8ff: mov rdx, r11
    rdx = v11342;

    // 0x180ccb909: mov rcx, rdx
    rcx = v11360;

    // 0x180ccb910: mov rdi, rdx
    rdi = v11360;

    // 0x180ccb92b: mov rsi, r11
    rsi = v11342;

    // 0x180ccb935: mov rcx, rsi
    rcx = v11411;

    // 0x180ccb93c: mov r8, rsi
    r8 = v11411;

    // 0x180ccb95a: mov r14, r11
    r14 = v11342;

    // 0x180ccb964: mov rcx, r14
    rcx = v11469;

    // 0x180ccb96b: mov rdx, r14
    rdx = v11469;

    // 0x180ccb996: mov r9, r11
    r9 = v11342;

    // 0x180ccb9a0: mov rcx, r9
    rcx = v11536;

    // 0x180ccb9a7: mov r14, r9
    r14 = v11536;

    // 0x180ccb9cf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9325;

    // 0x180ccb9d6: mov r9, qword ptr [rbp - 0x80]
    r9 = v9409;

    // 0x180ccb9da: mov rbx, r15
    rbx = v11172;

    // 0x180ccba28: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10394;

    // 0x180ccba2c: or rsi, r12
    rsi = v11711;

    // 0x180ccba32: or rsi, rdx
    rsi = v11720;

    // 0x180ccba39: imul rax, rsi
    rax = v11734;

    // 0x180ccba4d: mov r10, r9
    r10 = v11596;

    // 0x180ccba53: mov r9, qword ptr [rbp - 0xc0]
    r9 = v9364;

    // 0x180ccba5e: add r13, rcx
    r13 = v11776;

    // 0x180ccba7e: imul rbx, rsi
    rbx = v11817;

    // 0x180ccba92: add r12, rax
    r12 = v11853;

    // 0x180ccba95: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9470;

    // 0x180ccbaa1: mov rdx, rcx
    rdx = v11873;

    // 0x180ccbaa4: mov rdi, rcx
    rdi = v11873;

    // 0x180ccbab5: mov rsi, rdx
    rsi = v11912;

    // 0x180ccbabc: or rsi, rax
    rsi = v11877;

    // 0x180ccbabf: mov rax, rdi
    rax = v11886;

    // 0x180ccbaee: mov rdi, rdx
    rdi = v11989;

    // 0x180ccbb02: mov rcx, r11
    rcx = v12008;

    // 0x180ccbb09: mov rsi, r11
    rsi = v12008;

    // 0x180ccbb13: add rdi, rax
    rdi = v11997;

    // 0x180ccbb2d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11649;

    // 0x180ccbb38: mov r14, rcx
    r14 = v12082;

    // 0x180ccbb43: mov r11, r9
    r11 = v11784;

    // 0x180ccbb48: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10844;

    // 0x180ccbb4c: or rcx, qword ptr [rbp - 0x40]
    rcx = v10654;

    // 0x180ccbb59: mov r8, rax
    r8 = v12123;

    // 0x180ccbb6a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11012;

    // 0x180ccbb75: mov rcx, rdx
    rcx = v12154;

    // 0x180ccbb7c: mov rax, rdx
    rax = v12154;

    // 0x180ccbb93: mov rdi, qword ptr [rbp - 8]
    rdi = v10577;

    // 0x180ccbb9e: mov rcx, rdi
    rcx = v12201;

    // 0x180ccbba5: mov r10, rdi
    r10 = v12201;

    // 0x180ccbbc5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9325;

    // 0x180ccbbdf: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10118;

    // 0x180ccbbea: mov rcx, rsi
    rcx = v12291;

    // 0x180ccbbf1: mov rdi, rsi
    rdi = v12291;

    // 0x180ccbc1a: mov r9, rdi
    r9 = v12360;

    // 0x180ccbc21: mov rax, rcx
    rax = v12330;

    // 0x180ccbc24: sub rax, r14
    rax = v12380;

    // 0x180ccbc35: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9899;

    // 0x180ccbc39: mov r8, rsi
    r8 = v12396;

    // 0x180ccbc43: mov rcx, r8
    rcx = v12407;

    // 0x180ccbc4a: mov rbx, r8
    rbx = v12407;

    // 0x180ccbc54: add rax, r14
    rax = v12086;

    // 0x180ccbc68: mov rdi, rsi
    rdi = v12396;

    // 0x180ccbc72: mov rcx, rdi
    rcx = v12466;

    // 0x180ccbc79: mov r8, rdi
    r8 = v12466;

    // 0x180ccbca4: mov r8, rsi
    r8 = v12396;

    // 0x180ccbcae: mov rcx, r8
    rcx = v12533;

    // 0x180ccbcb5: mov r10, r8
    r10 = v12533;

    // 0x180ccbcd6: mov r10, r9
    r10 = v12367;

    // 0x180ccbcd9: sub r10, rax
    r10 = v12589;

    // 0x180ccbd17: mov r8, rsi
    r8 = v12396;

    // 0x180ccbd1a: mov rdi, rsi
    rdi = v12396;

    // 0x180ccbd24: mov rcx, rdi
    rcx = v12657;

    // 0x180ccbd2b: mov r15, rdi
    r15 = v12657;

    // 0x180ccbd5f: mov rsi, rdx
    rsi = v12734;

    // 0x180ccbd6c: mov rdi, r8
    rdi = v12646;

    // 0x180ccbd76: mov rcx, rdi
    rcx = v12749;

    // 0x180ccbd7d: mov r8, rdi
    r8 = v12749;

    // 0x180ccbd9c: add r10, rax
    r10 = v12436;

    // 0x180ccbd9f: mov rax, r8
    rax = v12807;

    // 0x180ccbda2: sub rax, r10
    rax = v12833;

    // 0x180ccbdbc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9487;

    // 0x180ccbdc0: xor rdx, rax
    rdx = v12853;

    // 0x180ccbdc7: mov rcx, rdx
    rcx = v12864;

    // 0x180ccbdce: mov r8, rdx
    r8 = v12864;

    // 0x180ccbdf0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9260;

    // 0x180ccbdf7: mov rbx, rdx
    rbx = v12913;

    // 0x180ccbdfa: xor rbx, r14
    rbx = t99;

    // 0x180ccbdfd: imul rbx, r14
    rbx = t100;

    // 0x180ccbe01: mov rcx, rbx
    rcx = v12924;

    // 0x180ccbe04: shr rcx, 0x3c
    rcx = t101;

    // 0x180ccbe08: mov rax, rbx
    rax = v12924;

    // 0x180ccbe0b: shr rax, 0x20
    rax = t102;

    // 0x180ccbe0f: shr rax, cl
    rax = t103;

    // 0x180ccbe12: xor rax, rbx
    rax = t104;

    // 0x180ccbe1f: mov r12, rdx
    r12 = v12913;

    // 0x180ccbe22: xor r12, r15
    r12 = t105;

    // 0x180ccbe25: imul r12, r15
    r12 = t106;

    // 0x180ccbe29: mov rcx, r12
    rcx = v12971;

    // 0x180ccbe2c: shr rcx, 0x3c
    rcx = t107;

    // 0x180ccbe30: mov rbx, r12
    rbx = v12971;

    // 0x180ccbe33: shr rbx, 0x20
    rbx = t108;

    // 0x180ccbe37: shr rbx, cl
    rbx = t109;

    // 0x180ccbe3a: imul rax, r14
    rax = t110;

    // 0x180ccbe3e: xor rbx, r12
    rbx = t111;

    // 0x180ccbe41: imul rbx, r15
    rbx = t112;

    // 0x180ccbe45: xor rax, rbx
    rax = t113;

    // 0x180ccbe52: mov r15, rdx
    r15 = v12913;

    // 0x180ccbe55: xor r15, r14
    r15 = t114;

    // 0x180ccbe58: imul r15, r14
    r15 = t115;

    // 0x180ccbe5c: mov rcx, r15
    rcx = v13033;

    // 0x180ccbe5f: shr rcx, 0x3c
    rcx = t116;

    // 0x180ccbe63: mov r12, r15
    r12 = v13033;

    // 0x180ccbe66: shr r12, 0x20
    r12 = t117;

    // 0x180ccbe6a: shr r12, cl
    r12 = t118;

    // 0x180ccbe77: xor rcx, rax
    rcx = t119;

    // 0x180ccbe7a: xor r12, r15
    r12 = t120;

    // 0x180ccbe7d: imul r12, r14
    r12 = t121;

    // 0x180ccbe81: xor r12, rbx
    r12 = t122;

    // 0x180ccbe8e: xor r14, r12
    r14 = t123;

    // 0x180ccbe91: or r14, rcx
    r14 = t124;

    // 0x180ccbe9e: mov r15, rdx
    r15 = v12913;

    // 0x180ccbea1: xor r15, rax
    r15 = t125;

    // 0x180ccbea4: imul r15, rax
    r15 = t126;

    // 0x180ccbea8: mov rcx, r15
    rcx = v13116;

    // 0x180ccbeab: shr rcx, 0x3c
    rcx = t127;

    // 0x180ccbeaf: mov r12, r15
    r12 = v13116;

    // 0x180ccbeb2: shr r12, 0x20
    r12 = t128;

    // 0x180ccbeb6: shr r12, cl
    r12 = t129;

    // 0x180ccbeb9: xor r12, r15
    r12 = t130;

    // 0x180ccbebc: imul r12, rax
    r12 = t131;

    // 0x180ccbec0: xor r12, rbx
    r12 = t132;

    // 0x180ccbecd: xor rcx, r12
    rcx = t133;

    // 0x180ccbedc: mov r15, r8
    r15 = v12904;

    // 0x180ccbedf: sub r15, r13
    r15 = v13189;

    // 0x180ccbef7: mov rax, qword ptr [rbp - 0x18]
    rax = v9325;

    // 0x180ccbefd: mov rsi, r11
    rsi = v12103;

    // 0x180ccbf06: add r13, r15
    r13 = v13209;

    // 0x180ccbf13: sub rax, r13
    rax = v13245;

    // 0x180ccbf1d: or rcx, r14
    rcx = t134;

    // 0x180ccbf20: sete r12b
    r12 = t135;

    // 0x180ccbf2e: mov r14, rdx
    r14 = v12913;

    // 0x180ccbf31: xor r14, r9
    r14 = t136;

    // 0x180ccbf34: imul r14, r9
    r14 = t137;

    // 0x180ccbf38: mov rcx, r14
    rcx = v13286;

    // 0x180ccbf3b: shr rcx, 0x3c
    rcx = t138;

    // 0x180ccbf3f: mov rdx, r14
    rdx = v13286;

    // 0x180ccbf42: shr rdx, 0x20
    rdx = t139;

    // 0x180ccbf46: shr rdx, cl
    rdx = t140;

    // 0x180ccbf49: mov ecx, dword ptr [rbp - 0x60]
    rcx = t87;

    // 0x180ccbf50: mov r11, qword ptr [rbp - 0x38]
    r11 = v12088;

    // 0x180ccbf5b: xor rdx, r14
    rdx = t141;

    // 0x180ccbf5e: imul rdx, r9
    rdx = t142;

    // 0x180ccbf62: xor rdx, rbx
    rdx = t143;

    // 0x180ccbf65: mov rcx, rdx
    rcx = v13346;

    // 0x180ccbf68: sub rcx, r10
    rcx = v13353;

    // 0x180ccbf6b: sub rcx, qword ptr [rbp - 0x58]
    rcx = v13355;

    // 0x180ccbf6f: sub rcx, r15
    rcx = v13363;

    // 0x180ccbf72: sub rcx, rax
    rcx = v13371;

    // 0x180ccbf7f: add rsi, rcx
    rsi = t144;

    // 0x180ccbf82: add r13, qword ptr [rbp - 0xa0]
    r13 = v9247;

    // 0x180ccbf89: add r13, rax
    r13 = v13397;

    // 0x180ccbf9d: add rax, rsi
    rax = v13415;

    // 0x180ccbfa0: mov r11, rax
    r11 = v13427;

    // 0x180ccbfa7: mov r9, qword ptr [rbp - 0x70]
    r9 = v9899;

    // 0x180ccbfb3: mov rcx, rax
    rcx = v13450;

    // 0x180ccbfe9: or rcx, rdi
    rcx = v13530;

    // 0x180ccbfec: mov rbx, qword ptr [rbp - 8]
    rbx = v13219;

    // 0x180ccbff0: or rbx, qword ptr [rbp - 0x10]
    rbx = v12778;

    // 0x180ccbff4: or rbx, qword ptr [rbp - 0x78]
    rbx = v10394;

    // 0x180ccbff8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v9273;

    // 0x180ccbfff: sub rsi, rcx
    rsi = t145;

    // 0x180ccc002: or rbx, r12
    rbx = v13560;

    // 0x180ccc005: mov rax, rbx
    rax = v13577;

    // 0x180ccc008: mov r14, qword ptr [rbp - 0xc8]
    r14 = v11662;

    // 0x180ccc012: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v11696;

    // 0x180ccc01c: mov r13, qword ptr [rbp - 0x40]
    r13 = v12123;

    // 0x180ccc020: or rax, r13
    rax = v13597;

    // 0x180ccc023: imul rsi, rax
    rsi = v13569;

    // 0x180ccc027: add rsi, rcx
    rsi = t146;

    // 0x180ccc02a: mov r10, qword ptr [rbp - 0x98]
    r10 = v9210;

    // 0x180ccc038: mov r11, r10
    r11 = v13625;

    // 0x180ccc03b: or r14, r13
    r14 = v13586;

    // 0x180ccc04b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9325;

    // 0x180ccc058: mov r10, r9
    r10 = v13448;

    // 0x180ccc05b: mov rsi, r9
    rsi = v13448;

    // 0x180ccc061: sub r10, rsi
    r10 = v13691;

    // 0x180ccc064: imul r10, r14
    r10 = v13658;

    // 0x180ccc068: mov r15, qword ptr [rbp - 0x108]
    r15 = v9299;

    // 0x180ccc06f: sub r15, rsi
    r15 = v13714;

    // 0x180ccc072: sub r15, r10
    r15 = t147;

    // 0x180ccc075: imul r15, rbx
    r15 = v13724;

    // 0x180ccc079: add r15, r10
    r15 = t148;

    // 0x180ccc07c: add r15, rsi
    r15 = v13736;

    // 0x180ccc083: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9312;

    // 0x180ccc08a: mov r10, qword ptr [rbp - 0x80]
    r10 = v9409;

    // 0x180ccc08e: sub rcx, r10
    rcx = t149;

    // 0x180ccc091: sub rcx, rdi
    rcx = t150;

    // 0x180ccc094: mov rsi, rcx
    rsi = v13775;

    // 0x180ccc0a1: add rcx, rsi
    rcx = t151;

    // 0x180ccc0b4: imul rcx, rax
    rcx = v13787;

    // 0x180ccc0b8: add rsi, rcx
    rsi = t152;

    // 0x180ccc0c2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9434;

    // 0x180ccc0c9: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v9447;

    // 0x180ccc0d0: sub rcx, rsi
    rcx = t153;

    // 0x180ccc0d3: imul rcx, rax
    rcx = v13840;

    // 0x180ccc0d7: add rcx, rsi
    rcx = t154;

    // 0x180ccc0eb: imul rax, qword ptr [rbp - 0xe8]
    rax = v13871;

    // 0x180ccc0f3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12629;

    // 0x180ccc0fa: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10376;

    // 0x180ccc101: mov rdi, r14
    rdi = v13658;

    // 0x180ccc104: or rdi, rcx
    rdi = v13889;

    // 0x180ccc107: imul rax, rdi
    rax = v13879;

    // 0x180ccc10e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12330;

    // 0x180ccc116: mov r9, qword ptr [rbp - 0x48]
    r9 = v12360;

    // 0x180ccc11a: sub r9, rsi
    r9 = v13916;

    // 0x180ccc12e: add r9, rsi
    r9 = v13912;

    // 0x180ccc131: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12807;

    // 0x180ccc135: sub rsi, r9
    rsi = v13948;

    // 0x180ccc145: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12778;

    // 0x180ccc14d: add rcx, r9
    rcx = v13940;

    // 0x180ccc150: sub r8, rcx
    r8 = v12904;

    // 0x180ccc160: mov r14, qword ptr [rbp - 0x90]
    r14 = v9867;

    // 0x180ccc16b: sub rdx, rcx
    rdx = v13346;

    // 0x180ccc172: sub rdx, r8
    rdx = v14006;

    // 0x180ccc17f: sub rcx, r10
    rcx = v14024;

    // 0x180ccc182: mov r13, qword ptr [rbp - 8]
    r13 = v13219;

    // 0x180ccc18a: sub rdx, rcx
    rdx = v14016;

    // 0x180ccc197: add r8, rdx
    r8 = t155;

    // 0x180ccc1a4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9470;

    // 0x180ccc1bd: imul r15, rdi
    r15 = v14078;

    // 0x180ccc1e3: sub rbx, r9
    rbx = v14104;

    // 0x180ccc1e6: imul rbx, r14
    rbx = v14112;

    // 0x180ccc1f4: imul rdi, rsi
    rdi = v14124;

    // 0x180ccc1f8: sub r15, r11
    r15 = v14080;

    // 0x180ccc202: sub r15, rsi
    r15 = v14130;

    // 0x180ccc216: mov rdx, r13
    rdx = v14034;

    // 0x180ccc219: sub r15, r14
    r15 = v14150;

    // 0x180ccc231: or r12, rdx
    r12 = v14172;

    // 0x180ccc234: mov r15, qword ptr [rbp - 0x68]
    r15 = v9470;

    // 0x180ccc23b: sub r15, r9
    r15 = v14209;

    // 0x180ccc245: add r9, rax
    r9 = v13902;

    // 0x180ccc24b: add r9, r15
    r9 = v14233;

    // 0x180ccc24e: mov r12, qword ptr [rbp - 0x98]
    r12 = v9210;

    // 0x180ccc25d: add r10, qword ptr [rbp - 0xa0]
    r10 = v9247;

    // 0x180ccc264: add r10, rcx
    r10 = v14274;

    // 0x180ccc274: add rax, r8
    rax = v14292;

    // 0x180ccc286: add rdi, r11
    rdi = v14319;

    // 0x180ccc289: add rdi, rsi
    rdi = v14327;

    // 0x180ccc28c: add rdi, r14
    rdi = v14335;

    // 0x180ccc28f: add rdi, r13
    rdi = v14343;

    // 0x180ccc2aa: pop rbp
    rbp = v9220;

    // 0x1807f5d74: mov rbp, rsp
    rbp = v14390;

    // 0x1807f5d7e: mov rax, qword ptr [r12]
    rax = v13435;

    // 0x1807f5d89: mov rax, qword ptr [r12 + 8]
    rax = v7514;

    // 0x1807f5d92: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x1807f5d97: mov rax, qword ptr [r12 + 0x78]
    rax = v13744;

    // 0x1807f5da3: mov rax, qword ptr [r12 + 0x80]
    rax = v13817;

    // 0x1807f5db2: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1807f5dbe: mov rsi, qword ptr [r12 + 0x198]
    rsi = v14300;

    // 0x1807f5e0f: mov r13, qword ptr [r12 + 0xb8]
    r13 = v2054;

    // 0x1807f5e17: imul rsi, rdi
    rsi = v14562;

    // 0x1807f5e1e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1807f5e2a: mov rax, qword ptr [r12 + 0xc8]
    rax = v13852;

    // 0x1807f5e39: mov rax, qword ptr [r12 + 0xf8]
    rax = v8698;

    // 0x1807f5e48: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1807f5e57: mov rax, qword ptr [r12 + 0x170]
    rax = v14253;

    // 0x1807f5e66: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x1807f5e6e: mov rbx, qword ptr [r12 + 0x38]
    rbx = v13617;

    // 0x1807f5e7d: mov rax, qword ptr [rax + rsi]
    rax = v11272;

    // 0x1807f5e8b: mov r8, rax
    r8 = v14655;

    // 0x1807f5e8e: xor r8, rsi
    r8 = v14657;

    // 0x1807f5e95: mov rcx, r8
    rcx = v14668;

    // 0x1807f5e9c: mov rdi, r8
    rdi = v14668;

    // 0x1807f5eb7: mov r10, rax
    r10 = v14655;

    // 0x1807f5eba: xor r10, r8
    r10 = v14708;

    // 0x1807f5ec1: mov rcx, r10
    rcx = v14719;

    // 0x1807f5ec8: mov rsi, r10
    rsi = v14719;

    // 0x1807f5ee6: mov r10, rax
    r10 = v14655;

    // 0x1807f5ee9: xor r10, r8
    r10 = v14766;

    // 0x1807f5ef0: mov rcx, r10
    rcx = v14777;

    // 0x1807f5ef7: mov r11, r10
    r11 = v14777;

    // 0x1807f5f0e: mov r15, rcx
    r15 = v14808;

    // 0x1807f5f4a: add rbx, rdi
    rbx = t156;

    // 0x1807f5f58: sub rdi, r13
    rdi = t157;

    // 0x1807f5f5d: or rcx, r15
    rcx = v14815;

    // 0x1807f5f6d: xor rax, r8
    rax = v14932;

    // 0x1807f5f74: mov rcx, rax
    rcx = v14941;

    // 0x1807f5f7b: mov r10, rax
    r10 = v14941;

    // 0x1807f5fb4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v14479;

    // 0x1807f5fbb: mov rsi, r14
    rsi = v14438;

    // 0x1807f5fc5: sub rsi, r13
    rsi = t158;

    // 0x1807f5fc8: add rsi, rcx
    rsi = t159;

    // 0x1807f5fcb: imul rdi, rax
    rdi = v14908;

    // 0x1807f5fcf: sub rsi, rdi
    rsi = t160;

    // 0x1807f5fdc: add rcx, rsi
    rcx = t161;

    // 0x1807f5fdf: add rdi, r13
    rdi = t162;

    // 0x1807f5fe2: imul rcx, qword ptr [rbp - 0x18]
    rcx = v15078;

    // 0x1807f5ff5: mov r8, rdx
    r8 = v15098;

    // 0x1807f5ff8: xor r8, rdi
    r8 = v15100;

    // 0x1807f5fff: mov rcx, r8
    rcx = v15111;

    // 0x1807f6006: mov rsi, r8
    rsi = v15111;

    // 0x1807f601d: mov r11, rdx
    r11 = v15098;

    // 0x1807f6020: xor r11, r10
    r11 = v15147;

    // 0x1807f6027: mov rcx, r11
    rcx = v15158;

    // 0x1807f602e: mov r8, r11
    r8 = v15158;

    // 0x1807f6050: mov r10, rdx
    r10 = v15098;

    // 0x1807f6053: xor r10, rdi
    r10 = v15209;

    // 0x1807f605a: mov rcx, r10
    rcx = v15220;

    // 0x1807f6061: mov r11, r10
    r11 = v15220;

    // 0x1807f60a6: mov r13, qword ptr [rbp - 0x38]
    r13 = v14466;

    // 0x1807f60aa: sub r8, r13
    r8 = t163;

    // 0x1807f60b1: add r10, r8
    r10 = t164;

    // 0x1807f60b4: sub r10, rdi
    r10 = t165;

    // 0x1807f60b9: or r14, rcx
    r14 = v15251;

    // 0x1807f60d0: mov r14, rdx
    r14 = v15098;

    // 0x1807f60d3: xor r14, r11
    r14 = v15351;

    // 0x1807f60da: mov rcx, r14
    rcx = v15362;

    // 0x1807f60e1: mov r15, r14
    r15 = v15362;

    // 0x1807f6111: or rsi, rax
    rsi = v15438;

    // 0x1807f6114: imul r10, rsi
    r10 = v15316;

    // 0x1807f611f: add r8, rax
    r8 = t166;

    // 0x1807f6122: sub r8, rdi
    r8 = t167;

    // 0x1807f6125: sub r8, r10
    r8 = t168;

    // 0x1807f6128: add rdi, r13
    rdi = t169;

    // 0x1807f612b: add rdi, r10
    rdi = t170;

    // 0x1807f612e: imul r8, qword ptr [rbp - 0x18]
    r8 = v15474;

    // 0x1807f6133: add rdi, r8
    rdi = t171;

    // 0x1807f614e: mov r8, rdi
    r8 = v15512;

    // 0x1807f6151: xor r8, rax
    r8 = v15514;

    // 0x1807f6158: mov rcx, r8
    rcx = v15525;

    // 0x1807f615f: mov r11, r8
    r11 = v15525;

    // 0x1807f6173: mov rbx, rdi
    rbx = v15512;

    // 0x1807f6176: xor rbx, r10
    rbx = v15554;

    // 0x1807f617d: mov rcx, rbx
    rcx = v15565;

    // 0x1807f6184: mov r14, rbx
    r14 = v15565;

    // 0x1807f61b6: mov r8, rdi
    r8 = v15512;

    // 0x1807f61b9: xor r8, rax
    r8 = v15632;

    // 0x1807f61c0: mov rcx, r8
    rcx = v15643;

    // 0x1807f61c7: mov r10, r8
    r10 = v15643;

    // 0x1807f61fa: mov r8, r13
    r8 = v15708;

    // 0x1807f6215: or rcx, rbx
    rcx = v15625;

    // 0x1807f622d: xor rdi, rbx
    rdi = v15768;

    // 0x1807f6234: mov rcx, rdi
    rcx = v15777;

    // 0x1807f623b: mov r15, rdi
    r15 = v15777;

    // 0x1807f6242: shr r15, cl
    r15 = v15792;

    // 0x1807f6275: imul rsi, rcx
    rsi = v15862;

    // 0x1807f6279: mov r8, rcx
    r8 = v15855;

    // 0x1807f628a: mov rcx, r9
    rcx = v14649;

    // 0x1807f628d: and rcx, r11
    rcx = t172;

    // 0x1807f6290: lea rdi, [r9 + 0x10]
    rdi = t173;

    // 0x1807f6294: and rdi, r11
    rdi = t174;

    // 0x1807f6297: shr r9, 0x2a
    r9 = t175;

    // 0x1807f629e: adc r9d, 0
    r9 = t176;

    // 0x1807f62a2: shl r9, 0x2a
    r9 = t177;

    // 0x1807f62a6: or r9, rdi
    r9 = t178;

    // 0x1807f62b3: mov rbx, rdx
    rbx = v15098;

    // 0x1807f62b6: xor rbx, rdi
    rbx = v15939;

    // 0x1807f62bd: mov rcx, rbx
    rcx = v15950;

    // 0x1807f62cb: mov r11, rbx
    r11 = v15950;

    // 0x1807f62e2: mov r15, rdx
    r15 = v15098;

    // 0x1807f62e5: xor r15, r14
    r15 = v15997;

    // 0x1807f62ec: mov rcx, r15
    rcx = v16008;

    // 0x1807f62f3: mov rbx, r15
    rbx = v16008;

    // 0x1807f6315: mov r14, rdx
    r14 = v15098;

    // 0x1807f631c: xor r14, rdi
    r14 = v16059;

    // 0x1807f6323: mov rcx, r14
    rcx = v16081;

    // 0x1807f632a: mov r15, r14
    r15 = v16081;

    // 0x1807f635c: mov rdi, r13
    rdi = v15708;

    // 0x1807f635f: mov r12, r13
    r12 = v15708;

    // 0x1807f6362: sub rdi, r9
    rdi = t179;

    // 0x1807f6367: or r14, rcx
    r14 = v16112;

    // 0x1807f6377: xor rdx, r14
    rdx = v16185;

    // 0x1807f637e: mov rcx, rdx
    rcx = v16194;

    // 0x1807f6385: mov r13, rdx
    r13 = v16194;

    // 0x1807f63b4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v14584;

    // 0x1807f63bb: add r10, r9
    r10 = t180;

    // 0x1807f63be: imul rdi, rcx
    rdi = v16161;

    // 0x1807f63c2: add r10, rdi
    r10 = t181;

    // 0x1807f63c5: sub r10, rsi
    r10 = t182;

    // 0x1807f63ce: mov r11, qword ptr [rbp - 0x18]
    r11 = v14518;

    // 0x1807f63d2: imul r10, r11
    r10 = v16303;

    // 0x1807f63d6: add rax, r10
    rax = t183;

    // 0x1807f63e3: mov r13, qword ptr [rcx + rax]
    r13 = v12807;

    // 0x1807f63f1: mov rdi, r13
    rdi = v16343;

    // 0x1807f63fb: mov rcx, rdi
    rcx = v16356;

    // 0x1807f6402: mov rax, rdi
    rax = v16356;

    // 0x1807f6416: mov r10, r13
    r10 = v16343;

    // 0x1807f6420: mov rcx, r10
    rcx = v16396;

    // 0x1807f6427: mov rbx, r10
    rbx = v16396;

    // 0x1807f6459: mov r9, r13
    r9 = v16343;

    // 0x1807f6463: mov rcx, r9
    rcx = v16474;

    // 0x1807f646a: mov r10, r9
    r10 = v16474;

    // 0x1807f6495: mov r10, r13
    r10 = v16343;

    // 0x1807f649f: mov rcx, r10
    rcx = v16541;

    // 0x1807f64a6: mov rbx, r10
    rbx = v16541;

    // 0x1807f64eb: mov rdi, r13
    rdi = v16343;

    // 0x1807f64f2: mov r9, r13
    r9 = v16343;

    // 0x1807f6558: mov rdi, r13
    rdi = v16343;

    // 0x1807f6580: or rsi, r8
    rsi = v15868;

    // 0x1807f6583: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15712;

    // 0x1807f658b: imul rsi, rdi
    rsi = v16897;

    // 0x1807f658f: mov r15, r12
    r15 = v16159;

    // 0x1807f6592: mov rdi, r12
    rdi = v16159;

    // 0x1807f6598: mov r8, qword ptr [rbp - 8]
    r8 = v16255;

    // 0x1807f659c: imul rdi, r8
    rdi = v16907;

    // 0x1807f65a0: mov r12, qword ptr [rbp - 0x50]
    r12 = v14584;

    // 0x1807f65b6: mov r14, r11
    r14 = v16327;

    // 0x1807f65bd: add rax, rcx
    rax = v16963;

    // 0x1807f65ca: mov rdx, qword ptr [rcx + rax]
    rdx = v12807;

    // 0x1807f65ce: mov rax, r13
    rax = v16343;

    // 0x1807f65d8: mov rcx, r13
    rcx = v16343;

    // 0x1807f6607: mov r10, rdx
    r10 = v16987;

    // 0x1807f6611: mov rcx, r10
    rcx = v17063;

    // 0x1807f6618: mov r9, r10
    r9 = v17063;

    // 0x1807f6636: mov rdi, rdx
    rdi = v16987;

    // 0x1807f6640: mov rcx, rdi
    rcx = v17121;

    // 0x1807f6647: mov r11, rdi
    r11 = v17121;

    // 0x1807f6672: mov rdi, rdx
    rdi = v16987;

    // 0x1807f6675: mov rbx, rdx
    rbx = v16987;

    // 0x1807f6686: mov rcx, rdi
    rcx = v17201;

    // 0x1807f668d: mov r11, rdi
    r11 = v17201;

    // 0x1807f6694: shr r11, cl
    r11 = v17216;

    // 0x1807f66ae: mov rsi, r15
    rsi = v16903;

    // 0x1807f66d1: mov r11, rbx
    r11 = v17181;

    // 0x1807f66db: mov rcx, r11
    rcx = v17304;

    // 0x1807f66e2: mov rbx, r11
    rbx = v17304;

    // 0x1807f6717: imul rsi, r10
    rsi = v17259;

    // 0x1807f6728: mov r15, qword ptr [rbp - 0x20]
    r15 = v14479;

    // 0x1807f672f: mov r8, qword ptr [rbp - 0x10]
    r8 = v15712;

    // 0x1807f6733: mov rcx, r8
    rcx = v17413;

    // 0x1807f6746: mov rbx, rdi
    rbx = v17427;

    // 0x1807f6766: imul rsi, r14
    rsi = v17394;

    // 0x1807f677a: or rdx, r10
    rdx = v17476;

    // 0x1807f677d: mov r8, qword ptr [rbp - 0x40]
    r8 = v15855;

    // 0x1807f6781: imul rbx, r8
    rbx = v17435;

    // 0x1807f6789: mov rsi, r12
    rsi = v16921;

    // 0x1807f678c: mov r10, r12
    r10 = v16921;

    // 0x1807f67ac: imul rcx, rdx
    rcx = v17456;

    // 0x1807f67d1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v16987;

    // 0x1807f67df: mov rcx, rbx
    rcx = v17607;

    // 0x1807f67e6: mov rax, rbx
    rax = v17607;

    // 0x1807f67fd: imul r11, rdx
    r11 = v17638;

    // 0x1807f680b: mov rdi, r14
    rdi = v16971;

    // 0x1807f681d: mov r14, r8
    r14 = v17490;

    // 0x1807f6820: imul r14, rsi
    r14 = v17679;

    // 0x1807f6838: imul rsi, rcx
    rsi = v17689;

    // 0x1807f6861: sub rax, rcx
    rax = v17765;

    // 0x1807f6864: mov r8, rcx
    r8 = v17761;

    // 0x1807f6875: mov rsi, qword ptr [rbp - 0x28]
    rsi = v15098;

    // 0x1807f6879: xor rsi, rdx
    rsi = v17794;

    // 0x1807f6880: mov rcx, rsi
    rcx = v17805;

    // 0x1807f6887: mov r9, rsi
    r9 = v17805;

    // 0x1807f68a9: mov rax, qword ptr [rbp - 0x48]
    rax = v17365;

    // 0x1807f68ba: sub r9, r8
    r9 = v17886;

    // 0x1807f68bd: sub r9, r13
    r9 = v17894;

    // 0x1807f68db: mov r15, qword ptr [rbp - 0xa0]
    r15 = v14453;

    // 0x1807f68e2: mov r10, r15
    r10 = v17933;

    // 0x1807f68e5: xor r10, rbx
    r10 = t184;

    // 0x1807f68e8: imul r10, rbx
    r10 = t185;

    // 0x1807f68ec: mov rcx, r10
    rcx = v17944;

    // 0x1807f68ef: shr rcx, 0x3c
    rcx = t186;

    // 0x1807f68f3: mov r9, r10
    r9 = v17944;

    // 0x1807f68f6: shr r9, 0x20
    r9 = t187;

    // 0x1807f68fa: shr r9, cl
    r9 = t188;

    // 0x1807f6907: mov rdx, r15
    rdx = v17933;

    // 0x1807f690a: xor rdx, rax
    rdx = t189;

    // 0x1807f690d: imul rdx, rax
    rdx = t190;

    // 0x1807f6911: mov rcx, rdx
    rcx = v17984;

    // 0x1807f6914: shr rcx, 0x3c
    rcx = t191;

    // 0x1807f6918: mov r8, rdx
    r8 = v17984;

    // 0x1807f691b: shr r8, 0x20
    r8 = t192;

    // 0x1807f691f: shr r8, cl
    r8 = t193;

    // 0x1807f6922: xor r9, r10
    r9 = t194;

    // 0x1807f6925: imul r9, rbx
    r9 = t195;

    // 0x1807f6929: xor r8, rdx
    r8 = t196;

    // 0x1807f692c: imul r8, rax
    r8 = t197;

    // 0x1807f6930: xor r9, r8
    r9 = t198;

    // 0x1807f693d: xor rax, r9
    rax = t199;

    // 0x1807f694a: mov r9, r15
    r9 = v17933;

    // 0x1807f694d: xor r9, rdx
    r9 = t200;

    // 0x1807f6950: imul r9, rdx
    r9 = t201;

    // 0x1807f6954: mov rcx, r9
    rcx = v18062;

    // 0x1807f6957: shr rcx, 0x3c
    rcx = t202;

    // 0x1807f695b: mov r10, r9
    r10 = v18062;

    // 0x1807f695e: shr r10, 0x20
    r10 = t203;

    // 0x1807f6962: shr r10, cl
    r10 = t204;

    // 0x1807f6965: xor r10, r9
    r10 = t205;

    // 0x1807f6968: imul r10, rdx
    r10 = t206;

    // 0x1807f696c: xor r10, r8
    r10 = t207;

    // 0x1807f6979: xor r9, r10
    r9 = t208;

    // 0x1807f6986: mov r10, r15
    r10 = v17933;

    // 0x1807f6989: xor r10, rdx
    r10 = t209;

    // 0x1807f698c: imul r10, rdx
    r10 = t210;

    // 0x1807f6990: mov rcx, r10
    rcx = v18129;

    // 0x1807f6993: shr rcx, 0x3c
    rcx = t211;

    // 0x1807f6997: mov rbx, r10
    rbx = v18129;

    // 0x1807f699a: shr rbx, 0x20
    rbx = t212;

    // 0x1807f699e: shr rbx, cl
    rbx = t213;

    // 0x1807f69a1: or r9, rax
    r9 = t214;

    // 0x1807f69a4: xor rbx, r10
    rbx = t215;

    // 0x1807f69a7: imul rbx, rdx
    rbx = t216;

    // 0x1807f69ab: xor rbx, r8
    rbx = t217;

    // 0x1807f69b8: xor rcx, rbx
    rcx = t218;

    // 0x1807f69bb: mov r10, rdi
    r10 = v17668;

    // 0x1807f69be: mov rdi, qword ptr [rbp - 0x58]
    rdi = v17559;

    // 0x1807f69c6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v17492;

    // 0x1807f69d4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v15855;

    // 0x1807f69d8: imul r12, rdx
    r12 = v18212;

    // 0x1807f69df: imul r11, r10
    r11 = v18226;

    // 0x1807f69f5: imul rax, rdx
    rax = v18242;

    // 0x1807f69f9: mov rdx, qword ptr [rbp - 8]
    rdx = v16255;

    // 0x1807f6a04: mov rbx, r10
    rbx = v18192;

    // 0x1807f6a07: mov r10, qword ptr [rbp - 0x28]
    r10 = v17912;

    // 0x1807f6a11: or rcx, r9
    rcx = t219;

    // 0x1807f6a14: mov r9, qword ptr [rdi + rsi]
    r9 = v12807;

    // 0x1807f6a2b: sete dl
    rdx = t220;

    // 0x1807f6a38: mov rdi, r15
    rdi = v17933;

    // 0x1807f6a3b: xor rdi, rsi
    rdi = t221;

    // 0x1807f6a3e: imul rdi, rsi
    rdi = t222;

    // 0x1807f6a42: mov rcx, rdi
    rcx = v18328;

    // 0x1807f6a45: shr rcx, 0x3c
    rcx = t223;

    // 0x1807f6a49: mov r15, rdi
    r15 = v18328;

    // 0x1807f6a4c: shr r15, 0x20
    r15 = t224;

    // 0x1807f6a50: shr r15, cl
    r15 = t225;

    // 0x1807f6a53: and edx, ebx
    rdx = t226;

    // 0x1807f6a55: xor r15, rdi
    r15 = t227;

    // 0x1807f6a58: imul r15, rsi
    r15 = t228;

    // 0x1807f6a5c: xor r15, r8
    r15 = t229;

    // 0x1807f6a63: add r14, r15
    r14 = t230;

    // 0x1807f6a66: mov rsi, qword ptr [rbp - 0x60]
    rsi = v17761;

    // 0x1807f6a6a: sub r14, rsi
    r14 = v18394;

    // 0x1807f6a6d: sub r14, r13
    r14 = v18404;

    // 0x1807f6a70: sub r14, r10
    r14 = v18412;

    // 0x1807f6a7d: add rcx, r14
    rcx = t231;

    // 0x1807f6a8b: add rax, rsi
    rax = v18446;

    // 0x1807f6a8e: add rax, r13
    rax = v18454;

    // 0x1807f6a91: add rax, r10
    rax = v18462;

    // 0x1807f6aa5: imul rcx, rdx
    rcx = t232;

    // 0x1807f6aa9: add rsi, rcx
    rsi = t233;

    // 0x1807f6ab0: mov rax, r11
    rax = v18302;

    // 0x1807f6ab6: mov r13, qword ptr [rbp - 0x40]
    r13 = v15855;

    // 0x1807f6aba: imul rax, r13
    rax = v18524;

    // 0x1807f6abe: mov r15, qword ptr [rbp - 0x98]
    r15 = v17725;

    // 0x1807f6ac5: mov rdi, r15
    rdi = v18538;

    // 0x1807f6ac8: or rdi, qword ptr [rbp - 0x10]
    rdi = v17697;

    // 0x1807f6ad0: mov rsi, qword ptr [rbp - 8]
    rsi = v18256;

    // 0x1807f6ad4: or rsi, rdx
    rsi = t234;

    // 0x1807f6adb: or rsi, rdi
    rsi = t235;

    // 0x1807f6ae2: mov r12, qword ptr [rbp - 0x48]
    r12 = v17864;

    // 0x1807f6ae6: or rsi, r12
    rsi = v18580;

    // 0x1807f6ae9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v14425;

    // 0x1807f6aed: mov rdx, rdi
    rdx = v18607;

    // 0x1807f6af0: sub rdx, r9
    rdx = t236;

    // 0x1807f6af3: sub rdx, rax
    rdx = t237;

    // 0x1807f6af9: imul rdx, rsi
    rdx = t238;

    // 0x1807f6b04: add rdx, rax
    rdx = v18635;

    // 0x1807f6b0b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v14868;

    // 0x1807f6b12: add rdx, qword ptr [rbp - 0x38]
    rdx = t239;

    // 0x1807f6b20: mov r14, qword ptr [rbp - 0x20]
    r14 = v14479;

    // 0x1807f6b27: sub rdx, rax
    rdx = t240;

    // 0x1807f6b2a: imul rdx, r13
    rdx = v18690;

    // 0x1807f6b2e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v14887;

    // 0x1807f6b35: sub rcx, rax
    rcx = t241;

    // 0x1807f6b38: sub rcx, rdx
    rcx = t242;

    // 0x1807f6b3b: mov r8, rcx
    r8 = v18712;

    // 0x1807f6b3e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v14584;

    // 0x1807f6b45: add rax, rdx
    rax = t243;

    // 0x1807f6b52: add rcx, rax
    rcx = t244;

    // 0x1807f6b55: mov r11, rcx
    r11 = v18742;

    // 0x1807f6b58: imul r8, rsi
    r8 = t245;

    // 0x1807f6b66: mov rsi, rdi
    rsi = v18607;

    // 0x1807f6b69: xor rsi, rdx
    rsi = t246;

    // 0x1807f6b6c: imul rsi, rdx
    rsi = t247;

    // 0x1807f6b70: mov rcx, rsi
    rcx = v18767;

    // 0x1807f6b73: shr rcx, 0x3c
    rcx = t248;

    // 0x1807f6b77: mov rax, rsi
    rax = v18767;

    // 0x1807f6b7a: shr rax, 0x20
    rax = t249;

    // 0x1807f6b7e: shr rax, cl
    rax = t250;

    // 0x1807f6b81: add r11, r8
    r11 = t251;

    // 0x1807f6b88: xor rax, rsi
    rax = t252;

    // 0x1807f6b8b: imul rax, rdx
    rax = t253;

    // 0x1807f6b99: mov rsi, rdi
    rsi = v18607;

    // 0x1807f6b9c: mov r11, rdi
    r11 = v18607;

    // 0x1807f6b9f: xor rsi, rdx
    rsi = t254;

    // 0x1807f6ba2: imul rsi, rdx
    rsi = t255;

    // 0x1807f6ba6: mov rcx, rsi
    rcx = v18839;

    // 0x1807f6ba9: shr rcx, 0x3c
    rcx = t256;

    // 0x1807f6bad: mov rdi, rsi
    rdi = v18839;

    // 0x1807f6bb0: shr rdi, 0x20
    rdi = t257;

    // 0x1807f6bb4: shr rdi, cl
    rdi = t258;

    // 0x1807f6bb7: xor rdi, rsi
    rdi = t259;

    // 0x1807f6bba: imul rdi, rdx
    rdi = t260;

    // 0x1807f6bbe: xor rdi, rax
    rdi = t261;

    // 0x1807f6bcb: xor rdx, rdi
    rdx = t262;

    // 0x1807f6bd8: mov rdi, r11
    rdi = v18830;

    // 0x1807f6bdb: xor rdi, rsi
    rdi = t263;

    // 0x1807f6bde: imul rdi, rsi
    rdi = t264;

    // 0x1807f6be2: mov rcx, rdi
    rcx = v18906;

    // 0x1807f6be5: shr rcx, 0x3c
    rcx = t265;

    // 0x1807f6be9: mov r8, rdi
    r8 = v18906;

    // 0x1807f6bec: shr r8, 0x20
    r8 = t266;

    // 0x1807f6bf0: shr r8, cl
    r8 = t267;

    // 0x1807f6bf3: xor r8, rdi
    r8 = t268;

    // 0x1807f6bf6: imul r8, rsi
    r8 = t269;

    // 0x1807f6bfa: xor r8, rax
    r8 = t270;

    // 0x1807f6c07: xor rsi, r8
    rsi = t271;

    // 0x1807f6c14: mov r8, r11
    r8 = v18830;

    // 0x1807f6c17: xor r8, rdi
    r8 = t272;

    // 0x1807f6c1a: imul r8, rdi
    r8 = t273;

    // 0x1807f6c1e: mov rcx, r8
    rcx = v18973;

    // 0x1807f6c21: mov r11, r8
    r11 = v18973;

    // 0x1807f6c24: shr rcx, 0x3c
    rcx = t274;

    // 0x1807f6c28: shr r8, 0x20
    r8 = t275;

    // 0x1807f6c2c: shr r8, cl
    r8 = t276;

    // 0x1807f6c2f: or rsi, rdx
    rsi = t277;

    // 0x1807f6c32: xor r8, r11
    r8 = t278;

    // 0x1807f6c35: imul r8, rdi
    r8 = t279;

    // 0x1807f6c39: xor r8, rax
    r8 = t280;

    // 0x1807f6c46: xor rax, r8
    rax = t281;

    // 0x1807f6c49: mov rcx, qword ptr [rbp - 0x90]
    rcx = v14623;

    // 0x1807f6c50: mov rdx, qword ptr [rbp - 0x88]
    rdx = v16987;

    // 0x1807f6c57: sub rcx, rdx
    rcx = t282;

    // 0x1807f6c61: or rax, rsi
    rax = t283;

    // 0x1807f6c69: setne al
    rax = t284;

    // 0x1807f6c72: mov rsi, rax
    rsi = v19070;

    // 0x1807f6c83: mov r11, r14
    r11 = v18681;

    // 0x1807f6c96: mov rax, rsi
    rax = v19077;

    // 0x1807f6c9d: add rax, rdx
    rax = v19038;

    // 0x1807f6ca6: imul r8, r13
    r8 = v19133;

    // 0x1807f6caa: mov r10, qword ptr [rbp - 0xb8]
    r10 = v18302;

    // 0x1807f6cb1: mov rdx, r10
    rdx = v19145;

    // 0x1807f6cba: mov rcx, rdx
    rcx = v19157;

    // 0x1807f6cbd: mov r14, qword ptr [rbp - 0x10]
    r14 = v17697;

    // 0x1807f6cc1: imul rcx, r14
    rcx = v19165;

    // 0x1807f6cc5: mov rsi, r9
    rsi = v18296;

    // 0x1807f6cd5: mov rdi, qword ptr [rbp - 0x108]
    rdi = v14440;

    // 0x1807f6cdc: sub rdi, rax
    rdi = t285;

    // 0x1807f6cdf: sub rdi, r8
    rdi = t286;

    // 0x1807f6ce2: sub rdi, rcx
    rdi = t287;

    // 0x1807f6ce5: add rcx, rsi
    rcx = v19169;

    // 0x1807f6ce8: sub rdi, rsi
    rdi = v19221;

    // 0x1807f6cf4: mov rax, qword ptr [rbp - 8]
    rax = v18256;

    // 0x1807f6cf8: or rax, r12
    rax = v19269;

    // 0x1807f6cff: mov rbx, rax
    rbx = v19271;

    // 0x1807f6d06: sub rdi, rdx
    rdi = v19237;

    // 0x1807f6d09: add r8, rdx
    r8 = v19278;

    // 0x1807f6d0c: mov r12, qword ptr [rbp - 0x18]
    r12 = v18358;

    // 0x1807f6d10: imul rdi, r12
    rdi = t288;

    // 0x1807f6d14: add r8, rdi
    r8 = v19313;

    // 0x1807f6d21: mov rdi, r11
    rdi = v19092;

    // 0x1807f6d27: mov r11, qword ptr [rbp - 0xe8]
    r11 = v14570;

    // 0x1807f6d2e: sub r11, rcx
    r11 = t289;

    // 0x1807f6d3b: add r11, rax
    r11 = t290;

    // 0x1807f6d3e: imul r11, r13
    r11 = v19348;

    // 0x1807f6d42: add r11, rcx
    r11 = t291;

    // 0x1807f6d52: sub rcx, r11
    rcx = t292;

    // 0x1807f6d5f: add rdx, rcx
    rdx = t293;

    // 0x1807f6d62: mov rsi, rdx
    rsi = v19387;

    // 0x1807f6d65: imul rsi, r14
    rsi = v19395;

    // 0x1807f6d76: sub rcx, r11
    rcx = t294;

    // 0x1807f6d79: sub rcx, rsi
    rcx = t295;

    // 0x1807f6d86: add rdi, rcx
    rdi = t296;

    // 0x1807f6d8d: sub rdx, rsi
    rdx = t297;

    // 0x1807f6d90: sub rdx, rdi
    rdx = v19440;

    // 0x1807f6d93: imul rdx, rbx
    rdx = v19448;

    // 0x1807f6d97: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v14453;

    // 0x1807f6d9e: sub rcx, r11
    rcx = t298;

    // 0x1807f6da1: sub rcx, rsi
    rcx = t299;

    // 0x1807f6da4: sub rcx, rdi
    rcx = v19470;

    // 0x1807f6da7: sub rcx, rdx
    rcx = t300;

    // 0x1807f6daa: add rcx, rax
    rcx = t301;

    // 0x1807f6dad: add rsi, r11
    rsi = t302;

    // 0x1807f6db0: add rsi, rdi
    rsi = v19502;

    // 0x1807f6db3: add rsi, rdx
    rsi = t303;

    // 0x1807f6dc0: add r14, rsi
    r14 = t304;

    // 0x1807f6dc3: imul rcx, r12
    rcx = t305;

    // 0x1807f6dc7: add r14, rcx
    r14 = t306;

    // 0x1807f6dee: mov r13, r9
    r13 = v18296;

    // 0x1807f6df5: mov r15, r9
    r15 = v18296;

    // 0x1807f6e40: mov rsi, r9
    rsi = v18296;

    // 0x1807f6ecb: mov rsi, r10
    rsi = v19145;

    // 0x1807f6ed2: mov r15, r10
    r15 = v19145;

    // 0x1807f6f15: mov r9, r10
    r9 = v19145;

    // 0x1807f6f66: mov r10, qword ptr [rbp - 0x40]
    r10 = v15855;

    // 0x1807f6f6a: imul r11, r10
    r11 = v20207;

    // 0x1807f6f6e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v14597;

    // 0x1807f6f75: sub rdx, rcx
    rdx = t307;

    // 0x1807f6f78: sub rdx, r11
    rdx = t308;

    // 0x1807f6f7b: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v18600;

    // 0x1807f6f82: imul rdx, rbx
    rdx = t309;

    // 0x1807f6f86: add rdx, r11
    rdx = t310;

    // 0x1807f6f89: add rdx, rcx
    rdx = t311;

    // 0x1807f6f8c: mov rdi, rdx
    rdi = v20253;

    // 0x1807f6f9d: mov rdx, qword ptr [rbp - 0x148]
    rdx = v14610;

    // 0x1807f6fb4: mov rdx, qword ptr [rbp - 0x110]
    rdx = v15418;

    // 0x1807f6fbb: or rdx, qword ptr [rbp - 0x118]
    rdx = v15331;

    // 0x1807f6fc5: mov rsi, qword ptr [rbp - 0x120]
    rsi = v14997;

    // 0x1807f6fcc: or rsi, qword ptr [rbp - 0x128]
    rsi = v14808;

    // 0x1807f6fd3: or rsi, qword ptr [rbp - 0x130]
    rsi = v14848;

    // 0x1807f6fe3: mov r9, qword ptr [rbp - 0xf8]
    r9 = v15826;

    // 0x1807f6fea: or r9, qword ptr [rbp - 0x100]
    r9 = v15748;

    // 0x1807f6ff1: mov r12, qword ptr [rbp - 0xf0]
    r12 = v14261;

    // 0x1807f6ff8: mov r9, qword ptr [rbp - 0x60]
    r9 = v18503;

    // 0x1807f7000: mov r11, qword ptr [rbp - 0x58]
    r11 = v18650;

    // 0x1807f7009: mov r11, qword ptr [rbp - 0x38]
    r11 = v18796;

    // 0x1807f7030: or rsi, rbx
    rsi = v20239;

    // 0x1807f7033: imul rsi, rcx
    rsi = t312;

    // 0x1807f7044: add rcx, rsi
    rcx = t313;

    // 0x1807f704f: mov rax, r10
    rax = v20215;

    // 0x1807f7052: mov rcx, qword ptr [rbp - 0x48]
    rcx = v17864;

    // 0x1807f7056: or rax, rcx
    rax = v20469;

    // 0x1807f7059: or rax, qword ptr [rbp - 0x80]
    rax = v20473;

    // 0x1807f705d: or rax, qword ptr [rbp - 0x68]
    rax = t314;

    // 0x1807f7061: imul rax, qword ptr [rbp - 0x90]
    rax = t315;

    // 0x1807f7069: add rax, qword ptr [rbp - 0x88]
    rax = t316;

    // 0x1807f7078: mov rdx, qword ptr [rbp - 0x70]
    rdx = v18542;

    // 0x1807f707c: or rdx, rcx
    rdx = v20517;

    // 0x1807f707f: mov rcx, qword ptr [rbp - 0x150]
    rcx = v14636;

    // 0x1807f7086: mov rax, qword ptr [rbp - 0xd0]
    rax = v16343;

    // 0x1807f708d: sub rax, rcx
    rax = v20528;

    // 0x1807f7090: imul rdx, rax
    rdx = v20530;

    // 0x1807f70a2: add rcx, rdx
    rcx = v20538;

    // 0x1807f70a8: imul rax, qword ptr [rbp - 0x78]
    rax = t317;

    // 0x1807f70ad: add rax, rcx
    rax = t318;

    // 0x1807f70c9: add rax, qword ptr [rbp - 0x28]
    rax = t319;

    // 0x1807f70e7: mov rax, r10
    rax = v20215;

    // 0x1807f70ea: imul r8, r10
    r8 = v20620;

    // 0x1807f70f8: imul rax, rcx
    rax = v20634;

    // 0x1807f70fc: mov rdi, rax
    rdi = v20636;

    // 0x1807f710d: imul rcx, qword ptr [rbp - 0x10]
    rcx = v20644;

    // 0x1807f712a: sub rdi, rdx
    rdi = v20650;

    // 0x1807f7135: sub rdi, rax
    rdi = v20672;

    // 0x1807f7145: imul rsi, qword ptr [rbp - 0x18]
    rsi = t320;

    // 0x1807f714a: mov rdi, r8
    rdi = v20630;

    // 0x1807f7157: add rdi, rdx
    rdi = v20724;

    // 0x1807f715a: add rdi, rax
    rdi = v20732;

    // 0x1807f715d: add rdi, rsi
    rdi = t321;

    // 0x1807f716a: add rax, rdi
    rax = t322;

    // 0x1807f716d: add rax, r9
    rax = t323;

    // 0x1807f7177: pop rbp
    rbp = v14385;

    // 0x1803fb269: mov rsp, r12
    rsp = v20344;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v20359;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v20372;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19317;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v19540;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v20261;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8254;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v20450;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v20498;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8735;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v20568;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v20816;

    // 0x180185aa0: mov rbx, rcx
    rbx = v20814;

    // 0x180185aad: mov rdx, rcx
    rdx = v20814;

    // 0x180185ab0: imul rdx, rax
    rdx = t324;

    // 0x180185ab4: mov r15, rdx
    r15 = v20966;

    // 0x180185ab7: shr r15, 0x20
    r15 = t325;

    // 0x180185abb: mov rcx, rdx
    rcx = v20966;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t326;

    // 0x180185ac2: shr r15, cl
    r15 = t327;

    // 0x180185ac5: xor r15, rdx
    r15 = t328;

    // 0x180185ac8: imul r15, rax
    r15 = t329;

    // 0x180185acc: xor r15, rbx
    r15 = t330;

    // 0x180185ad9: imul rax, r15
    rax = t331;

    // 0x180185ae4: neg rax
    rax = t332;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t333;

    // 0x180185b00: neg rax
    rax = t334;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t335;

    // 0x180185b1c: neg rax
    rax = t336;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t337;

    // 0x180185b38: neg rax
    rax = t338;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t339;

    // 0x180185b57: xor r8, rbx
    r8 = t340;

    // 0x180185b5a: xor r8, rax
    r8 = t341;

    // 0x180185b67: imul rax, r15
    rax = t342;

    // 0x180185b72: sub r9, rax
    r9 = t343;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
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
    *(uint8_t*)0x7fff001fee7f = t351;
    *(uint8_t*)0x7fff001fee7e = t352;
    *(uint8_t*)0x7fff001fee7d = t353;
    *(uint8_t*)0x7fff001fee7c = t354;
    *(uint8_t*)0x7fff001fee7b = t355;
    *(uint8_t*)0x7fff001fee7a = t356;
    *(uint8_t*)0x7fff001fee79 = t357;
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
    *(uint8_t*)0x7fff001fee27 = t358;
    *(uint8_t*)0x7fff001fee26 = t359;
    *(uint8_t*)0x7fff001fee25 = t360;
    *(uint8_t*)0x7fff001fee24 = t361;
    *(uint8_t*)0x7fff001fee23 = t362;
    *(uint8_t*)0x7fff001fee22 = t363;
    *(uint8_t*)0x7fff001fee21 = t364;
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
    *(uint8_t*)0x7fff001feebf = t365;
    *(uint8_t*)0x7fff001feebe = t366;
    *(uint8_t*)0x7fff001feebd = t367;
    *(uint8_t*)0x7fff001feebc = t368;
    *(uint8_t*)0x7fff001feebb = t369;
    *(uint8_t*)0x7fff001feeba = t370;
    *(uint8_t*)0x7fff001feeb9 = t371;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t372;
    *(uint8_t*)0x7fff001feec6 = t373;
    *(uint8_t*)0x7fff001feec5 = t374;
    *(uint8_t*)0x7fff001feec4 = t375;
    *(uint8_t*)0x7fff001feec3 = t376;
    *(uint8_t*)0x7fff001feec2 = t377;
    *(uint8_t*)0x7fff001feec1 = t378;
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
    *(uint8_t*)0x7fff001feee7 = t379;
    *(uint8_t*)0x7fff001feee6 = t380;
    *(uint8_t*)0x7fff001feee5 = t381;
    *(uint8_t*)0x7fff001feee4 = t382;
    *(uint8_t*)0x7fff001feee3 = t383;
    *(uint8_t*)0x7fff001feee2 = t384;
    *(uint8_t*)0x7fff001feee1 = t385;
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
    *(uint8_t*)0x7fff001feeff = t386;
    *(uint8_t*)0x7fff001feefe = t387;
    *(uint8_t*)0x7fff001feefd = t388;
    *(uint8_t*)0x7fff001feefc = t389;
    *(uint8_t*)0x7fff001feefb = t390;
    *(uint8_t*)0x7fff001feefa = t391;
    *(uint8_t*)0x7fff001feef9 = t392;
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
    *(uint8_t*)0x7fff001fef0f = t393;
    *(uint8_t*)0x7fff001fef0e = t394;
    *(uint8_t*)0x7fff001fef0d = t395;
    *(uint8_t*)0x7fff001fef0c = t396;
    *(uint8_t*)0x7fff001fef0b = t397;
    *(uint8_t*)0x7fff001fef0a = t398;
    *(uint8_t*)0x7fff001fef09 = t399;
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
    *(uint8_t*)0x7fff001fef37 = t400;
    *(uint8_t*)0x7fff001fef36 = t401;
    *(uint8_t*)0x7fff001fef35 = t402;
    *(uint8_t*)0x7fff001fef34 = t403;
    *(uint8_t*)0x7fff001fef33 = t404;
    *(uint8_t*)0x7fff001fef32 = t405;
    *(uint8_t*)0x7fff001fef31 = t406;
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
    *(uint8_t*)0x7fff001fef67 = t407;
    *(uint8_t*)0x7fff001fef66 = t408;
    *(uint8_t*)0x7fff001fef65 = t409;
    *(uint8_t*)0x7fff001fef64 = t410;
    *(uint8_t*)0x7fff001fef63 = t411;
    *(uint8_t*)0x7fff001fef62 = t412;
    *(uint8_t*)0x7fff001fef61 = t413;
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
    *(uint8_t*)0x7fff001fef7f = t414;
    *(uint8_t*)0x7fff001fef7e = t415;
    *(uint8_t*)0x7fff001fef7d = t416;
    *(uint8_t*)0x7fff001fef7c = t417;
    *(uint8_t*)0x7fff001fef7b = t418;
    *(uint8_t*)0x7fff001fef7a = t419;
    *(uint8_t*)0x7fff001fef79 = t420;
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
    *(uint8_t*)0x7fff001fefbf = t421;
    *(uint8_t*)0x7fff001fefbe = t422;
    *(uint8_t*)0x7fff001fefbd = t423;
    *(uint8_t*)0x7fff001fefbc = t424;
    *(uint8_t*)0x7fff001fefbb = t425;
    *(uint8_t*)0x7fff001fefba = t426;
    *(uint8_t*)0x7fff001fefb9 = t427;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180392be9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c1ca57: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c1ca68: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181402ea4: push rbp
    *(uint8_t*)0x7fff001fee37 = t421;
    *(uint8_t*)0x7fff001fee36 = t422;
    *(uint8_t*)0x7fff001fee35 = t423;
    *(uint8_t*)0x7fff001fee34 = t424;
    *(uint8_t*)0x7fff001fee33 = t425;
    *(uint8_t*)0x7fff001fee32 = t426;
    *(uint8_t*)0x7fff001fee31 = t427;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181402eb4: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t428;
    *(uint8_t*)0x7fff001fed1e = t429;
    *(uint8_t*)0x7fff001fed1d = t430;
    *(uint8_t*)0x7fff001fed1c = t431;
    *(uint8_t*)0x7fff001fed1b = t432;
    *(uint8_t*)0x7fff001fed1a = t433;
    *(uint8_t*)0x7fff001fed19 = t434;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x181402ec0: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v2805;

    // 0x181402ecf: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t435;
    *(uint8_t*)0x7fff001fece6 = t436;
    *(uint8_t*)0x7fff001fece5 = t437;
    *(uint8_t*)0x7fff001fece4 = t438;
    *(uint8_t*)0x7fff001fece3 = t439;
    *(uint8_t*)0x7fff001fece2 = t440;
    *(uint8_t*)0x7fff001fece1 = t441;
    *(uint64_t*)0x7fff001fece0 = v2818;

    // 0x181402ef3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe33e800e8e6735bd;

    // 0x181402efa: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v2852;

    // 0x181402f0e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe33e800e8e6735be;

    // 0x181402f14: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x181402f71: lea eax, [rcx + 0x40]
    *(bytes<0>*)<sym> = t442;

    // 0x181402f79: and eax, edi
    *(bytes<0>*)<sym> = t443;

    // 0x181402f8a: cmp eax, 0x40
    *(bytes<0>*)<sym> = t444;

    // 0x181402f91: add r8d, edi
    *(bytes<0>*)<sym> = t445;

    // 0x181402fa2: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t446;

    // 0x181402fb2: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x181402fbd: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3080;

    // 0x181402fc9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t447;
    *(uint8_t*)0x7fff001fed16 = t448;
    *(uint8_t*)0x7fff001fed15 = t449;
    *(uint8_t*)0x7fff001fed14 = t450;
    *(uint8_t*)0x7fff001fed13 = t451;
    *(uint8_t*)0x7fff001fed12 = t452;
    *(uint8_t*)0x7fff001fed11 = t453;
    *(uint64_t*)0x7fff001fed10 = v3093;

    // 0x181402fd5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t454;
    *(uint8_t*)0x7fff001fede6 = t455;
    *(uint8_t*)0x7fff001fede5 = t456;
    *(uint8_t*)0x7fff001fede4 = t457;
    *(uint8_t*)0x7fff001fede3 = t458;
    *(uint8_t*)0x7fff001fede2 = t459;
    *(uint8_t*)0x7fff001fede1 = t460;
    *(uint64_t*)0x7fff001fede0 = v3106;

    // 0x181402fe1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t461;
    *(uint8_t*)0x7fff001fed0e = t462;
    *(uint8_t*)0x7fff001fed0d = t463;
    *(uint8_t*)0x7fff001fed0c = t464;
    *(uint8_t*)0x7fff001fed0b = t465;
    *(uint8_t*)0x7fff001fed0a = t466;
    *(uint8_t*)0x7fff001fed09 = t467;
    *(uint64_t*)0x7fff001fed08 = v3119;

    // 0x181402ff0: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3132;

    // 0x181402fff: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t468;
    *(uint8_t*)0x7fff001fecfe = t469;
    *(uint8_t*)0x7fff001fecfd = t470;
    *(uint8_t*)0x7fff001fecfc = t471;
    *(uint8_t*)0x7fff001fecfb = t472;
    *(uint8_t*)0x7fff001fecfa = t473;
    *(uint8_t*)0x7fff001fecf9 = t474;
    *(uint64_t*)0x7fff001fecf8 = v3145;

    // 0x18140300e: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3158;

    // 0x18140301d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t475;
    *(uint8_t*)0x7fff001fecde = t476;
    *(uint8_t*)0x7fff001fecdd = t477;
    *(uint8_t*)0x7fff001fecdc = t478;
    *(uint8_t*)0x7fff001fecdb = t479;
    *(uint8_t*)0x7fff001fecda = t480;
    *(uint8_t*)0x7fff001fecd9 = t481;
    *(uint64_t*)0x7fff001fecd8 = v3171;

    // 0x18140302c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3184;

    // 0x181403037: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3197;

    // 0x181403042: movzx esi, dil
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x1814030c5: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3210;

    // 0x1814030f8: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3348;

    // 0x181403154: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814031b5: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3546;

    // 0x1814031cf: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3623;

    // 0x1814031dc: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814031f6: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181403288: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3812;

    // 0x1814032be: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3899;

    // 0x181403317: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181403327: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v4119;

    // 0x181403346: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2895;

    // 0x181403360: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18140336c: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v4198;

    // 0x181403380: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v3605;

    // 0x18140338b: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181403433: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe4c57422be4d9aa2;

    // 0x18140343a: mov dword ptr [rbp - 0x68], r9d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18140344e: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4314;

    // 0x181403474: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4455;

    // 0x181403488: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7a065b50d27aecf1;

    // 0x1814034d6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5200b89967dda925;

    // 0x1814034dd: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4689;

    // 0x181403507: cmp r10d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18140351c: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814035c5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814035d9: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4844;

    // 0x18140360b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18140363d: mov dword ptr [rbp - 0xac], r15d
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x181403658: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181403663: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1814036a5: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5234;

    // 0x181403729: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd38cb332ba8d3851;

    // 0x181403730: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x181403737: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v5423;

    // 0x18140377b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x74d9aa645e068531;

    // 0x181403782: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5518;

    // 0x1814037c4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf84bbba4433e8f03;

    // 0x1814037cb: mov dword ptr [rbp - 0xa4], esi
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1814037dc: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5621;

    // 0x181403924: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v5995;

    // 0x18140392f: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v6010;

    // 0x181403939: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6025;

    // 0x18140398d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x119184f6fb42d7b7;

    // 0x18140399e: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v6141;

    // 0x1814039b9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6179;

    // 0x1814039f9: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6265;

    // 0x181403a42: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6359;

    // 0x181403ab9: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v6516;

    // 0x181403b08: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6618;

    // 0x181403b8c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6782;

    // 0x181403bb8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6831;

    // 0x181403bbf: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6844;

    // 0x181403bef: mov qword ptr [rcx + r10], rax
    *(uint64_t*)0x7fff001fed90 = v6831;

    // 0x181403c0f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6944;

    // 0x181403c95: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t484;
    *(uint8_t*)0x7fff001fedc6 = t485;
    *(uint8_t*)0x7fff001fedc5 = t486;
    *(uint8_t*)0x7fff001fedc4 = t487;
    *(uint8_t*)0x7fff001fedc3 = t488;
    *(uint8_t*)0x7fff001fedc2 = t489;
    *(uint8_t*)0x7fff001fedc1 = t490;
    *(uint64_t*)0x7fff001fedc0 = v7109;

    // 0x181403cfd: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7242;

    // 0x181403d08: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7215;

    // 0x181403d52: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v7383;

    // 0x181403d61: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7404;

    // 0x181403ded: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181403df4: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x181403e1d: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181403e26: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v7383;

    // 0x181403e2a: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
    *(uint64_t*)0x7fff001fee48 = v7514;

    // 0x181403e6f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t498;
    *(uint8_t*)0x7fff001fedfe = t499;
    *(uint8_t*)0x7fff001fedfd = t500;
    *(uint8_t*)0x7fff001fedfc = t501;
    *(uint8_t*)0x7fff001fedfb = t502;
    *(uint8_t*)0x7fff001fedfa = t503;
    *(uint8_t*)0x7fff001fedf9 = t504;
    *(uint64_t*)0x7fff001fedf8 = v7783;

    // 0x181403ea7: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t505;
    *(uint8_t*)0x7fff001fee7e = t506;
    *(uint8_t*)0x7fff001fee7d = t507;
    *(uint8_t*)0x7fff001fee7c = t508;
    *(uint8_t*)0x7fff001fee7b = t509;
    *(uint8_t*)0x7fff001fee7a = t510;
    *(uint8_t*)0x7fff001fee79 = t511;
    *(uint64_t*)0x7fff001fee78 = v7856;

    // 0x181403f25: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v7224;

    // 0x181403f33: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t512;
    *(uint8_t*)0x7fff001feebe = t513;
    *(uint8_t*)0x7fff001feebd = t514;
    *(uint8_t*)0x7fff001feebc = t515;
    *(uint8_t*)0x7fff001feebb = t516;
    *(uint8_t*)0x7fff001feeba = t517;
    *(uint8_t*)0x7fff001feeb9 = t518;
    *(uint64_t*)0x7fff001feeb8 = v8087;

    // 0x181403f73: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t519;
    *(uint8_t*)0x7fff001feec6 = t520;
    *(uint8_t*)0x7fff001feec5 = t521;
    *(uint8_t*)0x7fff001feec4 = t522;
    *(uint8_t*)0x7fff001feec3 = t523;
    *(uint8_t*)0x7fff001feec2 = t524;
    *(uint8_t*)0x7fff001feec1 = t525;
    *(uint64_t*)0x7fff001feec0 = v8160;

    // 0x181403f93: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t526;
    *(uint8_t*)0x7fff001fef0e = t527;
    *(uint8_t*)0x7fff001fef0d = t528;
    *(uint8_t*)0x7fff001fef0c = t529;
    *(uint8_t*)0x7fff001fef0b = t530;
    *(uint8_t*)0x7fff001fef0a = t531;
    *(uint8_t*)0x7fff001fef09 = t532;
    *(uint64_t*)0x7fff001fef08 = v8195;

    // 0x181403fc4: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t533;
    *(uint8_t*)0x7fff001fef36 = t534;
    *(uint8_t*)0x7fff001fef35 = t535;
    *(uint8_t*)0x7fff001fef34 = t536;
    *(uint8_t*)0x7fff001fef33 = t537;
    *(uint8_t*)0x7fff001fef32 = t538;
    *(uint8_t*)0x7fff001fef31 = t539;
    *(uint64_t*)0x7fff001fef30 = v8254;

    // 0x181404016: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8349;

    // 0x1814040ae: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8468;

    // 0x1814040f4: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v8553;

    // 0x181404131: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v8625;

    // 0x181404169: mov qword ptr [r13 + 0xf8], r10
    *(uint64_t*)0x7fff001fef38 = v8698;

    // 0x181404194: mov qword ptr [r13 + 0x138], r10
    *(uint8_t*)0x7fff001fef7f = t540;
    *(uint8_t*)0x7fff001fef7e = t541;
    *(uint8_t*)0x7fff001fef7d = t542;
    *(uint8_t*)0x7fff001fef7c = t543;
    *(uint8_t*)0x7fff001fef7b = t544;
    *(uint8_t*)0x7fff001fef7a = t545;
    *(uint8_t*)0x7fff001fef79 = t546;
    *(uint64_t*)0x7fff001fef78 = v8735;

    // 0x181404202: mov qword ptr [r13 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8895;

    // 0x181404281: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9050;

    // 0x181404299: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t547;
    *(uint8_t*)0x7fff001fefe6 = t548;
    *(uint8_t*)0x7fff001fefe5 = t549;
    *(uint8_t*)0x7fff001fefe4 = t550;
    *(uint8_t*)0x7fff001fefe3 = t551;
    *(uint8_t*)0x7fff001fefe2 = t552;
    *(uint8_t*)0x7fff001fefe1 = t553;
    *(uint64_t*)0x7fff001fefe0 = v9079;

    // 0x180ccb23b: push rbp
    *(uint8_t*)0x7fff001fee37 = t554;
    *(uint8_t*)0x7fff001fee36 = t555;
    *(uint8_t*)0x7fff001fee35 = t556;
    *(uint8_t*)0x7fff001fee34 = t557;
    *(uint8_t*)0x7fff001fee33 = t558;
    *(uint8_t*)0x7fff001fee32 = t559;
    *(uint8_t*)0x7fff001fee31 = t560;
    *(uint64_t*)0x7fff001fee30 = v9220;

    // 0x180ccb24a: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9247;

    // 0x180ccb256: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t561;
    *(uint8_t*)0x7fff001fed56 = t562;
    *(uint8_t*)0x7fff001fed55 = t563;
    *(uint8_t*)0x7fff001fed54 = t564;
    *(uint8_t*)0x7fff001fed53 = t565;
    *(uint8_t*)0x7fff001fed52 = t566;
    *(uint8_t*)0x7fff001fed51 = t567;
    *(uint64_t*)0x7fff001fed50 = v9260;

    // 0x180ccb262: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t568;
    *(uint8_t*)0x7fff001fed46 = t569;
    *(uint8_t*)0x7fff001fed45 = t570;
    *(uint8_t*)0x7fff001fed44 = t571;
    *(uint8_t*)0x7fff001fed43 = t572;
    *(uint8_t*)0x7fff001fed42 = t573;
    *(uint8_t*)0x7fff001fed41 = t574;
    *(uint64_t*)0x7fff001fed40 = v9273;

    // 0x180ccb26e: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v9286;

    // 0x180ccb27a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t575;
    *(uint8_t*)0x7fff001fed2e = t576;
    *(uint8_t*)0x7fff001fed2d = t577;
    *(uint8_t*)0x7fff001fed2c = t578;
    *(uint8_t*)0x7fff001fed2b = t579;
    *(uint8_t*)0x7fff001fed2a = t580;
    *(uint8_t*)0x7fff001fed29 = t581;
    *(uint64_t*)0x7fff001fed28 = v9299;

    // 0x180ccb289: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t582;
    *(uint8_t*)0x7fff001fed26 = t583;
    *(uint8_t*)0x7fff001fed25 = t584;
    *(uint8_t*)0x7fff001fed24 = t585;
    *(uint8_t*)0x7fff001fed23 = t586;
    *(uint8_t*)0x7fff001fed22 = t587;
    *(uint8_t*)0x7fff001fed21 = t588;
    *(uint64_t*)0x7fff001fed20 = v9312;

    // 0x180ccb298: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9325;

    // 0x180ccb2b6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb63916dd38130e22;

    // 0x180ccb2da: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v9210;

    // 0x180ccb2e9: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v9409;

    // 0x180ccb2fc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t589;
    *(uint8_t*)0x7fff001fed36 = t590;
    *(uint8_t*)0x7fff001fed35 = t591;
    *(uint8_t*)0x7fff001fed34 = t592;
    *(uint8_t*)0x7fff001fed33 = t593;
    *(uint8_t*)0x7fff001fed32 = t594;
    *(uint8_t*)0x7fff001fed31 = t595;
    *(uint64_t*)0x7fff001fed30 = v9434;

    // 0x180ccb30b: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v9447;

    // 0x180ccb312: mov eax, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t596;

    // 0x180ccb31a: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t411;
    *(uint8_t*)0x7fff001fedd2 = t412;
    *(uint8_t*)0x7fff001fedd1 = t413;
    *(uint32_t*)0x7fff001fedd0 = v9460;

    // 0x180ccb325: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9470;

    // 0x180ccb35a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t597;

    // 0x180ccb35d: adc eax, 0
    *(bytes<0>*)<sym> = t598;

    // 0x180ccb3d2: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v9487;

    // 0x180ccb405: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v9656;

    // 0x180ccb468: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ccb4ae: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v9945;

    // 0x180ccb4c2: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v9867;

    // 0x180ccb4e7: cmp rsi, 8
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ccb56a: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v10118;

    // 0x180ccb5a0: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v10167;

    // 0x180ccb5f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x91cbabdd2f1598c6;

    // 0x180ccb603: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10376;

    // 0x180ccb614: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v10394;

    // 0x180ccb647: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v9899;

    // 0x180ccb64f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180ccb6d9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10654;

    // 0x180ccb6ee: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v10577;

    // 0x180ccb714: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v10643;

    // 0x180ccb769: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10844;

    // 0x180ccb788: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v9364;

    // 0x180ccb7a4: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x18;

    // 0x180ccb820: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v11012;

    // 0x180ccb856: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v11061;

    // 0x180ccb8b9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x14c6a9dca27f8600;

    // 0x180ccb8cc: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11272;

    // 0x180ccb9fe: cmp r14, r15
    *(bytes<0>*)<sym> = 0x4748e37ffd073af7;

    // 0x180ccba04: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v11649;

    // 0x180ccba0b: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v11662;

    // 0x180ccba1d: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v11696;

    // 0x180ccbaad: cmp eax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ccbac6: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ccbb3f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v12088;

    // 0x180ccbb5c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12123;

    // 0x180ccbc0b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v12330;

    // 0x180ccbc1d: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v12360;

    // 0x180ccbd05: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v12629;

    // 0x180ccbd3f: mov qword ptr [rcx + r12], r9
    *(uint64_t*)0x7fff001fed88 = v12629;

    // 0x180ccbd59: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x71539bd65fb08d8e;

    // 0x180ccbd8a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v12778;

    // 0x180ccbd98: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x6b;
    *(uint8_t*)0x7fff001fee06 = 0x82;
    *(uint8_t*)0x7fff001fee05 = 0x5;
    *(uint8_t*)0x7fff001fee04 = 0x8;
    *(uint8_t*)0x7fff001fee03 = 0x22;
    *(uint8_t*)0x7fff001fee02 = 0xdc;
    *(uint8_t*)0x7fff001fee01 = 0x55;
    *(uint64_t*)0x7fff001fee00 = v12807;

    // 0x180ccbed4: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v13172;

    // 0x180ccbf02: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v13219;

    // 0x180ccbf54: mov dword ptr [r11 + rdi], ecx
    *(uint8_t*)0x7fff001fee13 = t411;
    *(uint8_t*)0x7fff001fee12 = t412;
    *(uint8_t*)0x7fff001fee11 = t413;
    *(uint32_t*)0x7fff001fee10 = v9460;

    // 0x180ccbfa3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v13427;

    // 0x180ccbfc1: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffe0001;

    // 0x180ccbfd2: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x180ccc031: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fee40 = v13435;

    // 0x180ccc034: mov qword ptr [r10 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t599;
    *(uint8_t*)0x7fff001fee7e = t600;
    *(uint8_t*)0x7fff001fee7d = t601;
    *(uint8_t*)0x7fff001fee7c = t602;
    *(uint8_t*)0x7fff001fee7b = t603;
    *(uint8_t*)0x7fff001fee7a = t604;
    *(uint8_t*)0x7fff001fee79 = t605;
    *(uint64_t*)0x7fff001fee78 = v13617;

    // 0x180ccc07f: mov qword ptr [r11 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t606;
    *(uint8_t*)0x7fff001feebe = t607;
    *(uint8_t*)0x7fff001feebd = t608;
    *(uint8_t*)0x7fff001feebc = t609;
    *(uint8_t*)0x7fff001feebb = t610;
    *(uint8_t*)0x7fff001feeba = t611;
    *(uint8_t*)0x7fff001feeb9 = t612;
    *(uint64_t*)0x7fff001feeb8 = v13744;

    // 0x180ccc0bb: mov qword ptr [r11 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t613;
    *(uint8_t*)0x7fff001feec6 = t614;
    *(uint8_t*)0x7fff001feec5 = t615;
    *(uint8_t*)0x7fff001feec4 = t616;
    *(uint8_t*)0x7fff001feec3 = t617;
    *(uint8_t*)0x7fff001feec2 = t618;
    *(uint8_t*)0x7fff001feec1 = t619;
    *(uint64_t*)0x7fff001feec0 = v13817;

    // 0x180ccc0da: mov qword ptr [r11 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t620;
    *(uint8_t*)0x7fff001fef0e = t621;
    *(uint8_t*)0x7fff001fef0d = t622;
    *(uint8_t*)0x7fff001fef0c = t623;
    *(uint8_t*)0x7fff001fef0b = t624;
    *(uint8_t*)0x7fff001fef0a = t625;
    *(uint8_t*)0x7fff001fef09 = t626;
    *(uint64_t*)0x7fff001fef08 = v13852;

    // 0x180ccc255: mov qword ptr [r12 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v14253;

    // 0x180ccc277: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14300;

    // 0x1807f5d73: push rbp
    *(uint8_t*)0x7fff001fee37 = t627;
    *(uint8_t*)0x7fff001fee36 = t628;
    *(uint8_t*)0x7fff001fee35 = t629;
    *(uint8_t*)0x7fff001fee34 = t630;
    *(uint8_t*)0x7fff001fee33 = t631;
    *(uint8_t*)0x7fff001fee32 = t632;
    *(uint8_t*)0x7fff001fee31 = t633;
    *(uint64_t*)0x7fff001fee30 = v14385;

    // 0x1807f5d82: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x10;
    *(uint8_t*)0x7fff001fed8e = 0x61;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x8f;
    *(uint8_t*)0x7fff001fed8b = 0x71;
    *(uint8_t*)0x7fff001fed8a = 0xd;
    *(uint8_t*)0x7fff001fed89 = 0x1b;
    *(uint64_t*)0x7fff001fed88 = v14412;

    // 0x1807f5d8e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t634;
    *(uint8_t*)0x7fff001fedb6 = t635;
    *(uint8_t*)0x7fff001fedb5 = t636;
    *(uint8_t*)0x7fff001fedb4 = t637;
    *(uint8_t*)0x7fff001fedb3 = t638;
    *(uint8_t*)0x7fff001fedb2 = t639;
    *(uint8_t*)0x7fff001fedb1 = t640;
    *(uint64_t*)0x7fff001fedb0 = v14425;

    // 0x1807f5d9c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t641;
    *(uint8_t*)0x7fff001fed2e = t642;
    *(uint8_t*)0x7fff001fed2d = t643;
    *(uint8_t*)0x7fff001fed2c = t644;
    *(uint8_t*)0x7fff001fed2b = t645;
    *(uint8_t*)0x7fff001fed2a = t646;
    *(uint8_t*)0x7fff001fed29 = t647;
    *(uint64_t*)0x7fff001fed28 = v14440;

    // 0x1807f5dab: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t648;
    *(uint8_t*)0x7fff001fed96 = t649;
    *(uint8_t*)0x7fff001fed95 = t650;
    *(uint8_t*)0x7fff001fed94 = t651;
    *(uint8_t*)0x7fff001fed93 = t652;
    *(uint8_t*)0x7fff001fed92 = t653;
    *(uint8_t*)0x7fff001fed91 = t654;
    *(uint64_t*)0x7fff001fed90 = v14453;

    // 0x1807f5dba: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t655;
    *(uint8_t*)0x7fff001fedfe = t656;
    *(uint8_t*)0x7fff001fedfd = t657;
    *(uint8_t*)0x7fff001fedfc = t658;
    *(uint8_t*)0x7fff001fedfb = t659;
    *(uint8_t*)0x7fff001fedfa = t660;
    *(uint8_t*)0x7fff001fedf9 = t661;
    *(uint64_t*)0x7fff001fedf8 = v14466;

    // 0x1807f5dc6: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xc0;
    *(uint8_t*)0x7fff001fee16 = 0x4e;
    *(uint8_t*)0x7fff001fee15 = 0xe6;
    *(uint8_t*)0x7fff001fee14 = 0xcb;
    *(uint8_t*)0x7fff001fee13 = 0x98;
    *(uint8_t*)0x7fff001fee12 = 0x11;
    *(uint8_t*)0x7fff001fee11 = 0x88;
    *(uint64_t*)0x7fff001fee10 = v14479;

    // 0x1807f5de3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x380ec224af33f0b0;

    // 0x1807f5dea: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v14518;

    // 0x1807f5df1: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v14438;

    // 0x1807f5e26: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v14584;

    // 0x1807f5e32: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t662;
    *(uint8_t*)0x7fff001fecf6 = t663;
    *(uint8_t*)0x7fff001fecf5 = t664;
    *(uint8_t*)0x7fff001fecf4 = t665;
    *(uint8_t*)0x7fff001fecf3 = t666;
    *(uint8_t*)0x7fff001fecf2 = t667;
    *(uint8_t*)0x7fff001fecf1 = t668;
    *(uint64_t*)0x7fff001fecf0 = v14597;

    // 0x1807f5e41: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v14610;

    // 0x1807f5e50: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t669;
    *(uint8_t*)0x7fff001feda6 = t670;
    *(uint8_t*)0x7fff001feda5 = t671;
    *(uint8_t*)0x7fff001feda4 = t672;
    *(uint8_t*)0x7fff001feda3 = t673;
    *(uint8_t*)0x7fff001feda2 = t674;
    *(uint8_t*)0x7fff001feda1 = t675;
    *(uint64_t*)0x7fff001feda0 = v14623;

    // 0x1807f5e5f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v14636;

    // 0x1807f5f11: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v14808;

    // 0x1807f5f2f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v14848;

    // 0x1807f5f43: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x31;
    *(uint8_t*)0x7fff001fed5e = 0xa8;
    *(uint8_t*)0x7fff001fed5d = 0x68;
    *(uint8_t*)0x7fff001fed5c = 0x30;
    *(uint8_t*)0x7fff001fed5b = 0xb3;
    *(uint8_t*)0x7fff001fed5a = 0x65;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v14868;

    // 0x1807f5f4d: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t676;
    *(uint8_t*)0x7fff001fed56 = t677;
    *(uint8_t*)0x7fff001fed55 = t678;
    *(uint8_t*)0x7fff001fed54 = t679;
    *(uint8_t*)0x7fff001fed53 = t680;
    *(uint8_t*)0x7fff001fed52 = t681;
    *(uint8_t*)0x7fff001fed51 = t682;
    *(uint64_t*)0x7fff001fed50 = v14887;

    // 0x1807f5f9e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14997;

    // 0x1807f5fbe: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t683;
    *(uint8_t*)0x7fff001fed4e = t684;
    *(uint8_t*)0x7fff001fed4d = t685;
    *(uint8_t*)0x7fff001fed4c = t686;
    *(uint8_t*)0x7fff001fed4b = t687;
    *(uint8_t*)0x7fff001fed4a = t688;
    *(uint8_t*)0x7fff001fed49 = t689;
    *(uint64_t*)0x7fff001fed48 = v14570;

    // 0x1807f60bc: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15331;

    // 0x1807f6104: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15418;

    // 0x1807f6201: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v15712;

    // 0x1807f6218: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v15748;

    // 0x1807f625c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v15826;

    // 0x1807f627c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15855;

    // 0x1807f629b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t690;

    // 0x1807f629e: adc r9d, 0
    *(bytes<0>*)<sym> = t691;

    // 0x1807f62c4: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v14261;

    // 0x1807f6318: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v15098;

    // 0x1807f634b: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v16037;

    // 0x1807f63a3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f63b0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v16255;

    // 0x1807f6525: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1807f6532: test r14d, r14d
    *(bytes<0>*)<sym> = 0x11f7ebdf;

    // 0x1807f6546: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6579: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v16875;

    // 0x1807f65d1: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x6b;
    *(uint8_t*)0x7fff001fed66 = 0x82;
    *(uint8_t*)0x7fff001fed65 = 0x5;
    *(uint8_t*)0x7fff001fed64 = 0x8;
    *(uint8_t*)0x7fff001fed63 = 0x22;
    *(uint8_t*)0x7fff001fed62 = 0xdc;
    *(uint8_t*)0x7fff001fed61 = 0x55;
    *(uint64_t*)0x7fff001fed60 = v16343;

    // 0x1807f65f3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1807f6678: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x6b;
    *(uint8_t*)0x7fff001fedae = 0x82;
    *(uint8_t*)0x7fff001fedad = 0x5;
    *(uint8_t*)0x7fff001fedac = 0x8;
    *(uint8_t*)0x7fff001fedab = 0x22;
    *(uint8_t*)0x7fff001fedaa = 0xdc;
    *(uint8_t*)0x7fff001feda9 = 0x55;
    *(uint64_t*)0x7fff001feda8 = v16987;

    // 0x1807f6700: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4db8ede2599a8aef;

    // 0x1807f6710: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v17365;

    // 0x1807f6785: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v17492;

    // 0x1807f67b3: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v17559;

    // 0x1807f6834: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17697;

    // 0x1807f683c: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v17710;

    // 0x1807f6843: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v17725;

    // 0x1807f6867: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v17761;

    // 0x1807f68af: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17864;

    // 0x1807f68cd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v17912;

    // 0x1807f6a00: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v18256;

    // 0x1807f6a24: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v18302;

    // 0x1807f6a53: and edx, ebx
    *(bytes<0>*)<sym> = t692;

    // 0x1807f6a5f: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t693;
    *(uint8_t*)0x7fff001fee0e = t694;
    *(uint8_t*)0x7fff001fee0d = t695;
    *(uint8_t*)0x7fff001fee0c = t696;
    *(uint8_t*)0x7fff001fee0b = t697;
    *(uint8_t*)0x7fff001fee0a = t698;
    *(uint8_t*)0x7fff001fee09 = t699;
    *(uint64_t*)0x7fff001fee08 = v18376;

    // 0x1807f6aa1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t700;
    *(uint8_t*)0x7fff001fee1e = t701;
    *(uint8_t*)0x7fff001fee1d = t702;
    *(uint8_t*)0x7fff001fee1c = t703;
    *(uint8_t*)0x7fff001fee1b = t704;
    *(uint8_t*)0x7fff001fee1a = t705;
    *(uint8_t*)0x7fff001fee19 = t706;
    *(uint64_t*)0x7fff001fee18 = v18358;

    // 0x1807f6aac: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t707;
    *(uint8_t*)0x7fff001fedd6 = t708;
    *(uint8_t*)0x7fff001fedd5 = t709;
    *(uint8_t*)0x7fff001fedd4 = t710;
    *(uint8_t*)0x7fff001fedd3 = t711;
    *(uint8_t*)0x7fff001fedd2 = t712;
    *(uint8_t*)0x7fff001fedd1 = t713;
    *(uint64_t*)0x7fff001fedd0 = v18503;

    // 0x1807f6acc: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18542;

    // 0x1807f6ad7: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t714;
    *(uint8_t*)0x7fff001fedbe = t715;
    *(uint8_t*)0x7fff001fedbd = t716;
    *(uint8_t*)0x7fff001fedbc = t717;
    *(uint8_t*)0x7fff001fedbb = t718;
    *(uint8_t*)0x7fff001fedba = t719;
    *(uint8_t*)0x7fff001fedb9 = t720;
    *(uint64_t*)0x7fff001fedb8 = v18562;

    // 0x1807f6ade: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t721;
    *(uint8_t*)0x7fff001fedce = t722;
    *(uint8_t*)0x7fff001fedcd = t723;
    *(uint8_t*)0x7fff001fedcc = t724;
    *(uint8_t*)0x7fff001fedcb = t725;
    *(uint8_t*)0x7fff001fedca = t726;
    *(uint8_t*)0x7fff001fedc9 = t727;
    *(uint64_t*)0x7fff001fedc8 = v18580;

    // 0x1807f6afd: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t728;
    *(uint8_t*)0x7fff001fed76 = t729;
    *(uint8_t*)0x7fff001fed75 = t730;
    *(uint8_t*)0x7fff001fed74 = t731;
    *(uint8_t*)0x7fff001fed73 = t732;
    *(uint8_t*)0x7fff001fed72 = t733;
    *(uint8_t*)0x7fff001fed71 = t734;
    *(uint64_t*)0x7fff001fed70 = v18600;

    // 0x1807f6b07: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t735;
    *(uint8_t*)0x7fff001fedde = t736;
    *(uint8_t*)0x7fff001feddd = t737;
    *(uint8_t*)0x7fff001feddc = t738;
    *(uint8_t*)0x7fff001feddb = t739;
    *(uint8_t*)0x7fff001fedda = t740;
    *(uint8_t*)0x7fff001fedd9 = t741;
    *(uint64_t*)0x7fff001fedd8 = v18650;

    // 0x1807f6b84: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t742;
    *(uint8_t*)0x7fff001fedfe = t743;
    *(uint8_t*)0x7fff001fedfd = t744;
    *(uint8_t*)0x7fff001fedfc = t745;
    *(uint8_t*)0x7fff001fedfb = t746;
    *(uint8_t*)0x7fff001fedfa = t747;
    *(uint8_t*)0x7fff001fedf9 = t748;
    *(uint64_t*)0x7fff001fedf8 = v18796;

    // 0x1807f6c5a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t749;
    *(uint8_t*)0x7fff001feda6 = t750;
    *(uint8_t*)0x7fff001feda5 = t751;
    *(uint8_t*)0x7fff001feda4 = t752;
    *(uint8_t*)0x7fff001feda3 = t753;
    *(uint8_t*)0x7fff001feda2 = t754;
    *(uint8_t*)0x7fff001feda1 = t755;
    *(uint64_t*)0x7fff001feda0 = v19040;

    // 0x1807f6c75: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19070;

    // 0x1807f6d02: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19271;

    // 0x1807f6e06: cmp edx, eax
    *(bytes<0>*)<sym> = 0x22dc5542;

    // 0x1807f6e0e: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xfbdf5580;

    // 0x1807f6e4f: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2e081420;

    // 0x1807f6e5d: cmp eax, edx
    *(bytes<0>*)<sym> = 0xee081420;

    // 0x1807f6e65: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xf3fff7c0;

    // 0x1807f6e71: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x33fff7c0;

    // 0x1807f6ee3: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6eed: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6f24: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6f31: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6f43: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f6ffc: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t756;
    *(uint8_t*)0x7fff001fee46 = t757;
    *(uint8_t*)0x7fff001fee45 = t758;
    *(uint8_t*)0x7fff001fee44 = t759;
    *(uint8_t*)0x7fff001fee43 = t760;
    *(uint8_t*)0x7fff001fee42 = t761;
    *(uint8_t*)0x7fff001fee41 = t762;
    *(uint64_t*)0x7fff001fee40 = v20346;

    // 0x1807f7004: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t763;
    *(uint8_t*)0x7fff001fee4e = t764;
    *(uint8_t*)0x7fff001fee4d = t765;
    *(uint8_t*)0x7fff001fee4c = t766;
    *(uint8_t*)0x7fff001fee4b = t767;
    *(uint8_t*)0x7fff001fee4a = t768;
    *(uint8_t*)0x7fff001fee49 = t769;
    *(uint64_t*)0x7fff001fee48 = v20359;

    // 0x1807f700d: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t770;
    *(uint8_t*)0x7fff001fee7e = t771;
    *(uint8_t*)0x7fff001fee7d = t772;
    *(uint8_t*)0x7fff001fee7c = t773;
    *(uint8_t*)0x7fff001fee7b = t774;
    *(uint8_t*)0x7fff001fee7a = t775;
    *(uint8_t*)0x7fff001fee79 = t776;
    *(uint64_t*)0x7fff001fee78 = v20372;

    // 0x1807f7012: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t777;
    *(uint8_t*)0x7fff001feebe = t778;
    *(uint8_t*)0x7fff001feebd = t779;
    *(uint8_t*)0x7fff001feebc = t780;
    *(uint8_t*)0x7fff001feebb = t781;
    *(uint8_t*)0x7fff001feeba = t782;
    *(uint8_t*)0x7fff001feeb9 = t783;
    *(uint64_t*)0x7fff001feeb8 = v19317;

    // 0x1807f7017: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t784;
    *(uint8_t*)0x7fff001feec6 = t785;
    *(uint8_t*)0x7fff001feec5 = t786;
    *(uint8_t*)0x7fff001feec4 = t787;
    *(uint8_t*)0x7fff001feec3 = t788;
    *(uint8_t*)0x7fff001feec2 = t789;
    *(uint8_t*)0x7fff001feec1 = t790;
    *(uint64_t*)0x7fff001feec0 = v19540;

    // 0x1807f701f: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t791;
    *(uint8_t*)0x7fff001fef0e = t792;
    *(uint8_t*)0x7fff001fef0d = t793;
    *(uint8_t*)0x7fff001fef0c = t794;
    *(uint8_t*)0x7fff001fef0b = t795;
    *(uint8_t*)0x7fff001fef0a = t796;
    *(uint8_t*)0x7fff001fef09 = t797;
    *(uint64_t*)0x7fff001fef08 = v20261;

    // 0x1807f7047: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t798;
    *(uint8_t*)0x7fff001fef3e = t799;
    *(uint8_t*)0x7fff001fef3d = t800;
    *(uint8_t*)0x7fff001fef3c = t801;
    *(uint8_t*)0x7fff001fef3b = t802;
    *(uint8_t*)0x7fff001fef3a = t803;
    *(uint8_t*)0x7fff001fef39 = t804;
    *(uint64_t*)0x7fff001fef38 = v20450;

    // 0x1807f7070: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t805;
    *(uint8_t*)0x7fff001fef66 = t806;
    *(uint8_t*)0x7fff001fef65 = t807;
    *(uint8_t*)0x7fff001fef64 = t808;
    *(uint8_t*)0x7fff001fef63 = t809;
    *(uint8_t*)0x7fff001fef62 = t810;
    *(uint8_t*)0x7fff001fef61 = t811;
    *(uint64_t*)0x7fff001fef60 = v20498;

    // 0x1807f70b0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t812;
    *(uint8_t*)0x7fff001fefb6 = t813;
    *(uint8_t*)0x7fff001fefb5 = t814;
    *(uint8_t*)0x7fff001fefb4 = t815;
    *(uint8_t*)0x7fff001fefb3 = t816;
    *(uint8_t*)0x7fff001fefb2 = t817;
    *(uint8_t*)0x7fff001fefb1 = t818;
    *(uint64_t*)0x7fff001fefb0 = v20568;

    // 0x1807f70cd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t819;
    *(uint8_t*)0x7fff001fefde = t820;
    *(uint8_t*)0x7fff001fefdd = t821;
    *(uint8_t*)0x7fff001fefdc = t822;
    *(uint8_t*)0x7fff001fefdb = t823;
    *(uint8_t*)0x7fff001fefda = t824;
    *(uint8_t*)0x7fff001fefd9 = t825;
    *(uint64_t*)0x7fff001fefd8 = v20597;

    // 0x1803fb26c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x1803fb271;

    // 0x1803fb279: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x1803fb27e;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t826;
    *(uint8_t*)0x7fff001feff6 = t827;
    *(uint8_t*)0x7fff001feff5 = t828;
    *(uint8_t*)0x7fff001feff4 = t829;
    *(uint8_t*)0x7fff001feff3 = t830;
    *(uint8_t*)0x7fff001feff2 = t831;
    *(uint8_t*)0x7fff001feff1 = t832;
    *(uint64_t*)0x7fff001feff0 = v20822;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t833;
    *(uint8_t*)0x7fff001fefee = t834;
    *(uint8_t*)0x7fff001fefed = t835;
    *(uint8_t*)0x7fff001fefec = t836;
    *(uint8_t*)0x7fff001fefeb = t837;
    *(uint8_t*)0x7fff001fefea = t838;
    *(uint8_t*)0x7fff001fefe9 = t839;
    *(uint64_t*)0x7fff001fefe8 = v20826;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = t840;
    *(uint8_t*)0x7fff001fefe6 = t841;
    *(uint8_t*)0x7fff001fefe5 = t842;
    *(uint8_t*)0x7fff001fefe4 = t843;
    *(uint8_t*)0x7fff001fefe3 = t844;
    *(uint8_t*)0x7fff001fefe2 = t845;
    *(uint8_t*)0x7fff001fefe1 = t846;
    *(uint64_t*)0x7fff001fefe0 = v20836;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t847;
    *(uint8_t*)0x7fff001fefde = t848;
    *(uint8_t*)0x7fff001fefdd = t849;
    *(uint8_t*)0x7fff001fefdc = t850;
    *(uint8_t*)0x7fff001fefdb = t851;
    *(uint8_t*)0x7fff001fefda = t852;
    *(uint8_t*)0x7fff001fefd9 = t853;
    *(uint64_t*)0x7fff001fefd8 = v20842;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t854;
    *(uint8_t*)0x7fff001fefd6 = t855;
    *(uint8_t*)0x7fff001fefd5 = t856;
    *(uint8_t*)0x7fff001fefd4 = t857;
    *(uint8_t*)0x7fff001fefd3 = t858;
    *(uint8_t*)0x7fff001fefd2 = t859;
    *(uint8_t*)0x7fff001fefd1 = t860;
    *(uint64_t*)0x7fff001fefd0 = v20800;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t861;
    *(uint8_t*)0x7fff001fefce = t862;
    *(uint8_t*)0x7fff001fefcd = t863;
    *(uint8_t*)0x7fff001fefcc = t864;
    *(uint8_t*)0x7fff001fefcb = t865;
    *(uint8_t*)0x7fff001fefca = t866;
    *(uint8_t*)0x7fff001fefc9 = t867;
    *(uint64_t*)0x7fff001fefc8 = v20834;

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
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;
```
