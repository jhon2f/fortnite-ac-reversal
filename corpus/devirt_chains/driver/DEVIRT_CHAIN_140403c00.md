# Devirtualized pseudocode — chain driver_140403c00

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140403c00` |
| seed | `0xa785b60b83581be2` |
| insns_emulated | `1421` |
| expected_insns | `1360` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14043088d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1238 |
| raw mem_writes | 1666 |
| stmts after lifting | 2904 |
| constant-only writes before fold | 1810 |
| constant-only writes after fold  | 1810 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1230 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3218 - v2996)
    t2 = (v3231 + v3211)
    t3 = (v3247 + v3239)
    t4 = (v2883 - v2996)
    t5 = (v3795 ^ v3791)
    t6 = (v3797 * v3791)
    t7 = (v3808 >> 0x3c)
    t8 = (v3817 >> 0x20)
    t9 = (v3819 >> (zext<64>(extract<7:0>(v3810)) & 0x3f))
   t10 = (v3826 ^ v3804)
   t11 = (v3842 ^ v3840)
   t12 = (v3844 * v3840)
   t13 = (v3855 >> 0x3c)
   t14 = (v3864 >> 0x20)
   t15 = (v3866 >> (zext<64>(extract<7:0>(v3857)) & 0x3f))
   t16 = (v3833 * v3791)
   t17 = (v3873 ^ v3851)
   t18 = (v3884 * v3840)
   t19 = (v3891 ^ v3880)
   t20 = (v3904 ^ v3902)
   t21 = (v3906 * v3902)
   t22 = (v3917 >> 0x3c)
   t23 = (v3926 >> 0x20)
   t24 = (v3928 >> (zext<64>(extract<7:0>(v3919)) & 0x3f))
   t25 = (v3942 ^ v3895)
   t26 = (v3935 ^ v3913)
   t27 = (v3951 * v3902)
   t28 = (v3958 ^ v3880)
   t29 = (v3969 ^ v3962)
   t30 = (v3971 | v3944)
   t31 = concat(extract<63:8>(v4033), ((v4038 == 1) ? 0x1 : 0x0))
   t32 = (v4044 ^ v4042)
   t33 = (v4048 * v4042)
   t34 = (v4059 >> 0x3c)
   t35 = (v4068 >> 0x20)
   t36 = (v4070 >> (zext<64>(extract<7:0>(v4061)) & 0x3f))
   t37 = (v4077 ^ v4055)
   t38 = (v4084 * v4042)
   t39 = (v4091 ^ v3880)
   t40 = concat(0x0, ((v4117 == 1) ? 0x1 : 0x0))
   t41 = (v4147 ^ v4145)
   t42 = (v4149 * v4145)
   t43 = (v4160 >> 0x3c)
   t44 = (v4169 >> 0x20)
   t45 = (v4171 >> (zext<64>(extract<7:0>(v4162)) & 0x3f))
   t46 = (v4178 ^ v4156)
   t47 = (v4185 * v4145)
   t48 = (v4192 ^ v3880)
   t49 = (v4219 + v4211)
   t50 = (v4709 ^ v4705)
   t51 = (v4711 * v4705)
   t52 = (v4722 >> 0x3c)
   t53 = (v4731 >> 0x20)
   t54 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
   t55 = (v4740 ^ v4718)
   t56 = (v4747 * v4705)
   t57 = (v4760 ^ v4758)
   t58 = (v4762 * v4758)
   t59 = (v4773 >> 0x3c)
   t60 = (v4782 >> 0x20)
   t61 = (v4784 >> (zext<64>(extract<7:0>(v4775)) & 0x3f))
   t62 = (v4791 ^ v4769)
   t63 = (v4798 * v4758)
   t64 = (v4754 ^ v4805)
   t65 = (v4818 ^ v4816)
   t66 = (v4820 * v4816)
   t67 = (v4831 >> 0x3c)
   t68 = (v4840 >> 0x20)
   t69 = (v4842 >> (zext<64>(extract<7:0>(v4833)) & 0x3f))
   t70 = (v4856 ^ v4809)
   t71 = (v4849 ^ v4827)
   t72 = (v4865 * v4816)
   t73 = (v4872 ^ v4805)
   t74 = (v4883 ^ v4876)
   t75 = (v4885 | v4858)
   t76 = concat(extract<63:8>(v4938), ((v4943 == 1) ? 0x1 : 0x0))
   t77 = (v4949 ^ v4947)
   t78 = (v4951 * v4947)
   t79 = (v4962 >> 0x3c)
   t80 = (v4971 >> 0x20)
   t81 = (v4973 >> (zext<64>(extract<7:0>(v4964)) & 0x3f))
   t82 = (v4980 ^ v4958)
   t83 = (v4987 * v4947)
   t84 = (v4994 ^ v4805)
   t85 = concat(0x0, ((v5027 == 1) ? 0x1 : 0x0))
   t86 = (v4707 ^ v5035)
   t87 = (v5037 * v5035)
   t88 = (v5048 >> 0x3c)
   t89 = (v5057 >> 0x20)
   t90 = (v5059 >> (zext<64>(extract<7:0>(v5050)) & 0x3f))
   t91 = (v5066 ^ v5044)
   t92 = (v5091 * v5035)
   t93 = (v5098 ^ v4805)
   t94 = (v5170 + v5102)
   t95 = (v5228 + v5220)
   t96 = (v5268 - v3071)
   t97 = (v5270 + v5278)
   t98 = (v5384 + v5376)
   t99 = (v5436 - v5432)
  t100 = (v5280 - v5432)
  t101 = (v5432 + v3104)
  t102 = (v5603 - v5301)
  t103 = (v5613 + v5605)
  t104 = (v5629 + v5623)
  t105 = zext<?>(v5954)
  t106 = zext<?>(v6015)
  t107 = zext<?>(v6106)
  t108 = zext<?>(v6167)
  t109 = zext<?>(v6198)
  t110 = zext<?>(v6229)
  t111 = zext<?>(v6410)
  t112 = zext<?>(v6501)
  t113 = zext<?>(v6562)
  t114 = zext<?>(v6653)
  t115 = (v7203 - v6981)
  t116 = (v7216 + v7196)
  t117 = (v7232 + v7224)
  t118 = (v6868 - v6981)
  t119 = (v7323 - v7308)
  t120 = (v7308 + v6981)
  t121 = (v7780 ^ v7776)
  t122 = (v7782 * v7776)
  t123 = (v7793 >> 0x3c)
  t124 = (v7802 >> 0x20)
  t125 = (v7804 >> (zext<64>(extract<7:0>(v7795)) & 0x3f))
  t126 = (v7811 ^ v7789)
  t127 = (v7827 ^ v7825)
  t128 = (v7829 * v7825)
  t129 = (v7840 >> 0x3c)
  t130 = (v7849 >> 0x20)
  t131 = (v7851 >> (zext<64>(extract<7:0>(v7842)) & 0x3f))
  t132 = (v7818 * v7776)
  t133 = (v7858 ^ v7836)
  t134 = (v7869 * v7825)
  t135 = (v7876 ^ v7865)
  t136 = (v7889 ^ v7887)
  t137 = (v7891 * v7887)
  t138 = (v7902 >> 0x3c)
  t139 = (v7911 >> 0x20)
  t140 = (v7913 >> (zext<64>(extract<7:0>(v7904)) & 0x3f))
  t141 = (v7927 ^ v7880)
  t142 = (v7920 ^ v7898)
  t143 = (v7936 * v7887)
  t144 = (v7943 ^ v7865)
  t145 = (v7954 ^ v7947)
  t146 = (v7956 | v7929)
  t147 = concat(extract<63:8>(v8018), ((v8023 == 1) ? 0x1 : 0x0))
  t148 = (v8029 ^ v8027)
  t149 = (v8033 * v8027)
  t150 = (v8044 >> 0x3c)
  t151 = (v8053 >> 0x20)
  t152 = (v8055 >> (zext<64>(extract<7:0>(v8046)) & 0x3f))
  t153 = (v8062 ^ v8040)
  t154 = (v8069 * v8027)
  t155 = concat(0x0, (0x1 & ((v8023 == 1) ? 0x1 : 0x0)))
  t156 = (v8076 ^ v7865)
  t157 = concat(0x0, ((v8102 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v8109)
  t159 = zext<?>(v8112)
  t160 = (v8135 ^ v8133)
  t161 = (v8137 * v8133)
  t162 = (v8148 >> 0x3c)
  t163 = (v8157 >> 0x20)
  t164 = (v8159 >> (zext<64>(extract<7:0>(v8150)) & 0x3f))
  t165 = (v8166 ^ v8144)
  t166 = (v8173 * v8133)
  t167 = (v8180 ^ v7865)
  t168 = (v8184 - v8191)
  t169 = (v8207 + v8199)
  t170 = (v8209 * v8120)
  t171 = (v8217 + v8191)
  t172 = (v8427 - v8221)
  t173 = (v8626 - v8221)
  t174 = (v8633 - v8450)
  t175 = (v8649 + v8641)
  t176 = (v8697 ^ v8693)
  t177 = (v8699 * v8693)
  t178 = (v8710 >> 0x3c)
  t179 = (v8719 >> 0x20)
  t180 = (v8721 >> (zext<64>(extract<7:0>(v8712)) & 0x3f))
  t181 = (v8728 ^ v8706)
  t182 = (v8735 * v8693)
  t183 = (v8748 ^ v8746)
  t184 = (v8750 * v8746)
  t185 = (v8761 >> 0x3c)
  t186 = (v8770 >> 0x20)
  t187 = (v8772 >> (zext<64>(extract<7:0>(v8763)) & 0x3f))
  t188 = (v8779 ^ v8757)
  t189 = (v8786 * v8746)
  t190 = (v8742 ^ v8793)
  t191 = (v8806 ^ v8804)
  t192 = (v8808 * v8804)
  t193 = (v8819 >> 0x3c)
  t194 = (v8828 >> 0x20)
  t195 = (v8830 >> (zext<64>(extract<7:0>(v8821)) & 0x3f))
  t196 = (v8844 ^ v8797)
  t197 = (v8837 ^ v8815)
  t198 = (v8853 * v8804)
  t199 = (v8860 ^ v8793)
  t200 = (v8871 ^ v8864)
  t201 = (v8902 + v8221)
  t202 = (v8912 - v8904)
  t203 = (v8873 | v8846)
  t204 = concat(extract<63:8>(v8926), ((v8931 == 1) ? 0x1 : 0x0))
  t205 = (v8937 ^ v8935)
  t206 = (v8939 * v8935)
  t207 = (v8950 >> 0x3c)
  t208 = (v8959 >> 0x20)
  t209 = (v8961 >> (zext<64>(extract<7:0>(v8952)) & 0x3f))
  t210 = (v8968 ^ v8946)
  t211 = (v8975 * v8935)
  t212 = (v8982 ^ v8793)
  t213 = concat(0x0, ((v9015 == 1) ? 0x1 : 0x0))
  t214 = (v8695 ^ v9023)
  t215 = (v9025 * v9023)
  t216 = (v9036 >> 0x3c)
  t217 = (v9045 >> 0x20)
  t218 = (v9047 >> (zext<64>(extract<7:0>(v9038)) & 0x3f))
  t219 = (v9054 ^ v9032)
  t220 = (v9079 * v9023)
  t221 = (v9086 ^ v8793)
  t222 = (v8904 + v9097)
  t223 = (v9158 + v9090)
  t224 = (v9090 - v8221)
  t225 = (v9184 - v8450)
  t226 = (v9216 + v9208)
  t227 = (v9234 + v9226)
  t228 = (v9256 - v7056)
  t229 = (v9258 + v9266)
  t230 = (v9372 + v9364)
  t231 = (v9413 * v9268)
  t232 = (v9424 - v9420)
  t233 = (v9268 - v9420)
  t234 = (v9420 + v7089)
  t235 = (v9434 - v9450)
  t236 = (v9442 + v9450)
  t237 = (v9536 | v9393)
  t238 = (v9528 * v9543)
  t239 = (v9560 + v9568)
  t240 = (v9591 - v9289)
  t241 = (v9601 + v9593)
  t242 = (v9603 * v9543)
  t243 = (v9617 + v9611)
  t244 = (v9411 | v7965)
  t245 = (v9752 * v9745)
  t246 = (v9745 * v9758)
  t247 = (v9764 + v9760)
  t248 = (v9760 - v9774)
  t249 = (v9786 + v9778)
  t250 = (v9754 + v6983)
  t251 = (v9800 + v9774)
  t252 = (v9824 + v9816)
  t253 = (v9826 + v9248)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2403)
  t318 = extract<55:48>(v2403)
  t319 = extract<47:40>(v2403)
  t320 = extract<39:32>(v2403)
  t321 = extract<31:24>(v2403)
  t322 = extract<23:16>(v2403)
  t323 = extract<15:8>(v2403)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = extract<63:56>(v3000)
  t339 = extract<55:48>(v3000)
  t340 = extract<47:40>(v3000)
  t341 = extract<39:32>(v3000)
  t342 = extract<31:24>(v3000)
  t343 = extract<23:16>(v3000)
  t344 = extract<15:8>(v3000)
  t345 = extract<63:56>(v3026)
  t346 = extract<55:48>(v3026)
  t347 = extract<47:40>(v3026)
  t348 = extract<39:32>(v3026)
  t349 = extract<31:24>(v3026)
  t350 = extract<23:16>(v3026)
  t351 = extract<15:8>(v3026)
  t352 = extract<63:56>(v2996)
  t353 = extract<55:48>(v2996)
  t354 = extract<47:40>(v2996)
  t355 = extract<39:32>(v2996)
  t356 = extract<31:24>(v2996)
  t357 = extract<23:16>(v2996)
  t358 = extract<15:8>(v2996)
  t359 = (v4102 - v4109)
  t360 = (v5005 - v5012)
  t361 = extract<63:56>(v5486)
  t362 = extract<55:48>(v5486)
  t363 = extract<47:40>(v5486)
  t364 = extract<39:32>(v5486)
  t365 = extract<31:24>(v5486)
  t366 = extract<23:16>(v5486)
  t367 = extract<15:8>(v5486)
  t368 = extract<63:56>(v5637)
  t369 = extract<55:48>(v5637)
  t370 = extract<47:40>(v5637)
  t371 = extract<39:32>(v5637)
  t372 = extract<31:24>(v5637)
  t373 = extract<23:16>(v5637)
  t374 = extract<15:8>(v5637)
  t375 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5646, v5647, v5648, v5649, v5650, v5651, v5652, v5653)
  t376 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t377 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t378 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t379 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5593, v5594, v5595, v5596, v5597, v5598, v5599, v5600)
  t380 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t381 = concat(v5508, v5509, v5510, v5511, v5512, v5513, v5514, v5515, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t382 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t383 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t384 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5497, v5498, v5499, v5500, v5501, v5502, v5503, v5504)
  t385 = extract<63:56>(v5864)
  t386 = extract<55:48>(v5864)
  t387 = extract<47:40>(v5864)
  t388 = extract<39:32>(v5864)
  t389 = extract<31:24>(v5864)
  t390 = extract<23:16>(v5864)
  t391 = extract<15:8>(v5864)
  t392 = extract<63:56>(v6985)
  t393 = extract<55:48>(v6985)
  t394 = extract<47:40>(v6985)
  t395 = extract<39:32>(v6985)
  t396 = extract<31:24>(v6985)
  t397 = extract<23:16>(v6985)
  t398 = extract<15:8>(v6985)
  t399 = extract<63:56>(v7011)
  t400 = extract<55:48>(v7011)
  t401 = extract<47:40>(v7011)
  t402 = extract<39:32>(v7011)
  t403 = extract<31:24>(v7011)
  t404 = extract<23:16>(v7011)
  t405 = extract<15:8>(v7011)
  t406 = extract<63:56>(v6981)
  t407 = extract<55:48>(v6981)
  t408 = extract<47:40>(v6981)
  t409 = extract<39:32>(v6981)
  t410 = extract<31:24>(v6981)
  t411 = extract<23:16>(v6981)
  t412 = extract<15:8>(v6981)
  t413 = (v8087 - v8094)
  t414 = (0x1 & ((v8023 == 1) ? 0x1 : 0x0))
  t415 = zext<?>(v8108)
  t416 = (extract<31:0>(v8106) & v8109)
  t417 = extract<63:56>(v8113)
  t418 = extract<55:48>(v8113)
  t419 = extract<47:40>(v8113)
  t420 = extract<39:32>(v8113)
  t421 = extract<31:24>(v8112)
  t422 = extract<23:16>(v8112)
  t423 = extract<15:8>(v8112)
  t424 = (v8993 - v9000)
  t425 = extract<63:56>(v9248)
  t426 = extract<55:48>(v9248)
  t427 = extract<47:40>(v9248)
  t428 = extract<39:32>(v9248)
  t429 = extract<31:24>(v9248)
  t430 = extract<23:16>(v9248)
  t431 = extract<15:8>(v9248)
  t432 = extract<63:56>(v9474)
  t433 = extract<55:48>(v9474)
  t434 = extract<47:40>(v9474)
  t435 = extract<39:32>(v9474)
  t436 = extract<31:24>(v9474)
  t437 = extract<23:16>(v9474)
  t438 = extract<15:8>(v9474)
  t439 = extract<63:56>(v9572)
  t440 = extract<55:48>(v9572)
  t441 = extract<47:40>(v9572)
  t442 = extract<39:32>(v9572)
  t443 = extract<31:24>(v9572)
  t444 = extract<23:16>(v9572)
  t445 = extract<15:8>(v9572)
  t446 = extract<63:56>(v9625)
  t447 = extract<55:48>(v9625)
  t448 = extract<47:40>(v9625)
  t449 = extract<39:32>(v9625)
  t450 = extract<31:24>(v9625)
  t451 = extract<23:16>(v9625)
  t452 = extract<15:8>(v9625)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ab6004: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142375969: mov rbp, rsp
    rbp = v2783;

    // 0x142375973: mov r13, r12
    r13 = v2673;

    // 0x142375976: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14237597e: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x1423759d9: mov rcx, rdx
    rcx = v2883;

    // 0x1423759df: mov r8, rcx
    r8 = v2887;

    // 0x1423759f2: imul r10, rsi
    r10 = v2907;

    // 0x142375a16: mov r10, r8
    r10 = v2946;

    // 0x142375a2a: mov r9, qword ptr [r13]
    r9 = v2710;

    // 0x142375a32: mov r9, qword ptr [r13 + 0x88]
    r9 = v2058;

    // 0x142375a39: mov r11, qword ptr [r13 + 0xc0]
    r11 = v2390;

    // 0x142375a40: mov r10, qword ptr [r13 + 0xe8]
    r10 = v2051;

    // 0x142375a4b: mov r10, qword ptr [r13 + 0xf0]
    r10 = v2406;

    // 0x142375a56: mov r10, qword ptr [r13 + 0x170]
    r10 = v2049;

    // 0x142375a96: imul r8, rsi
    r8 = v3090;

    // 0x142375aab: mov rax, rdi
    rax = v3104;

    // 0x142375ac9: mov r8, rdx
    r8 = v2883;

    // 0x142375adc: imul r10, rsi
    r10 = v3176;

    // 0x142375afe: mov rdi, r15
    rdi = v2807;

    // 0x142375b08: sub rdi, r9
    rdi = t1;

    // 0x142375b0b: add rdi, rsi
    rdi = t2;

    // 0x142375b18: add rsi, rdi
    rsi = t3;

    // 0x142375b59: add r8, r10
    r8 = v3311;

    // 0x142375b67: sub rdx, r9
    rdx = t4;

    // 0x142375b6a: sub rdx, rsi
    rdx = v3338;

    // 0x142375b6d: add rsi, r9
    rsi = v2996;

    // 0x142375b9c: add rdx, rsi
    rdx = v3408;

    // 0x142375bb7: mov rdi, rax
    rdi = v3426;

    // 0x142375bba: xor rdi, rsi
    rdi = v3428;

    // 0x142375bc1: mov rcx, rdi
    rcx = v3439;

    // 0x142375bc8: mov rdx, rdi
    rdx = v3439;

    // 0x142375bdc: mov r10, rax
    r10 = v3426;

    // 0x142375bdf: xor r10, r8
    r10 = v3468;

    // 0x142375be6: mov rcx, r10
    rcx = v3479;

    // 0x142375bed: mov r11, r10
    r11 = v3479;

    // 0x142375c1f: mov r8, rax
    r8 = v3426;

    // 0x142375c22: xor r8, rdi
    r8 = v3547;

    // 0x142375c29: mov rcx, r8
    rcx = v3558;

    // 0x142375c30: mov r10, r8
    r10 = v3558;

    // 0x142375c5b: mov r10, rax
    r10 = v3426;

    // 0x142375c62: xor r10, rdi
    r10 = v3614;

    // 0x142375c69: mov rcx, r10
    rcx = v3636;

    // 0x142375c70: mov r11, r10
    r11 = v3636;

    // 0x142375ca4: mov r10, rax
    r10 = v3426;

    // 0x142375ca7: xor r10, r8
    r10 = v3708;

    // 0x142375cae: mov rcx, r10
    rcx = v3719;

    // 0x142375cb5: mov r11, r10
    r11 = v3719;

    // 0x142375cee: mov r11, qword ptr [rbp - 0x28]
    r11 = v3026;

    // 0x142375cf2: mov rdi, r11
    rdi = v3793;

    // 0x142375cf5: xor rdi, rsi
    rdi = t5;

    // 0x142375cf8: imul rdi, rsi
    rdi = t6;

    // 0x142375cfc: mov rcx, rdi
    rcx = v3804;

    // 0x142375cff: shr rcx, 0x3c
    rcx = t7;

    // 0x142375d03: mov rdx, rdi
    rdx = v3804;

    // 0x142375d06: shr rdx, 0x20
    rdx = t8;

    // 0x142375d0a: shr rdx, cl
    rdx = t9;

    // 0x142375d0d: xor rdx, rdi
    rdx = t10;

    // 0x142375d1a: mov r10, r11
    r10 = v3793;

    // 0x142375d1d: xor r10, r8
    r10 = t11;

    // 0x142375d20: imul r10, r8
    r10 = t12;

    // 0x142375d24: mov rcx, r10
    rcx = v3851;

    // 0x142375d27: shr rcx, 0x3c
    rcx = t13;

    // 0x142375d2b: mov rdi, r10
    rdi = v3851;

    // 0x142375d2e: shr rdi, 0x20
    rdi = t14;

    // 0x142375d32: shr rdi, cl
    rdi = t15;

    // 0x142375d35: imul rdx, rsi
    rdx = t16;

    // 0x142375d39: xor rdi, r10
    rdi = t17;

    // 0x142375d3c: imul rdi, r8
    rdi = t18;

    // 0x142375d40: xor rdi, rdx
    rdi = t19;

    // 0x142375d4d: mov r8, r11
    r8 = v3793;

    // 0x142375d50: xor r8, rsi
    r8 = t20;

    // 0x142375d53: imul r8, rsi
    r8 = t21;

    // 0x142375d57: mov rcx, r8
    rcx = v3913;

    // 0x142375d5a: shr rcx, 0x3c
    rcx = t22;

    // 0x142375d5e: mov r10, r8
    r10 = v3913;

    // 0x142375d61: shr r10, 0x20
    r10 = t23;

    // 0x142375d65: shr r10, cl
    r10 = t24;

    // 0x142375d72: xor rcx, rdi
    rcx = t25;

    // 0x142375d75: xor r10, r8
    r10 = t26;

    // 0x142375d78: imul r10, rsi
    r10 = t27;

    // 0x142375d7c: xor r10, rdx
    r10 = t28;

    // 0x142375d89: xor rdi, r10
    rdi = t29;

    // 0x142375da0: sub rsi, rax
    rsi = v3998;

    // 0x142375da3: mov r9, rax
    r9 = v3787;

    // 0x142375db5: or rdi, rcx
    rdi = t30;

    // 0x142375db8: sete dil
    rdi = t31;

    // 0x142375dc6: mov r10, r11
    r10 = v3793;

    // 0x142375dc9: mov r15, r11
    r15 = v3793;

    // 0x142375dcc: xor r10, r8
    r10 = t32;

    // 0x142375dcf: imul r10, r8
    r10 = t33;

    // 0x142375dd3: mov rcx, r10
    rcx = v4055;

    // 0x142375dd6: shr rcx, 0x3c
    rcx = t34;

    // 0x142375dda: mov r11, r10
    r11 = v4055;

    // 0x142375ddd: shr r11, 0x20
    r11 = t35;

    // 0x142375de1: shr r11, cl
    r11 = t36;

    // 0x142375de4: xor r11, r10
    r11 = t37;

    // 0x142375de7: imul r11, r8
    r11 = t38;

    // 0x142375dee: xor r11, rdx
    r11 = t39;

    // 0x142375e03: sete cl
    rcx = t40;

    // 0x142375e0b: mov r10, rcx
    r10 = v4125;

    // 0x142375e1c: mov rdi, r15
    rdi = v4046;

    // 0x142375e1f: xor rdi, rax
    rdi = t41;

    // 0x142375e22: imul rdi, rax
    rdi = t42;

    // 0x142375e26: mov rcx, rdi
    rcx = v4156;

    // 0x142375e29: shr rcx, 0x3c
    rcx = t43;

    // 0x142375e2d: mov r8, rdi
    r8 = v4156;

    // 0x142375e30: shr r8, 0x20
    r8 = t44;

    // 0x142375e34: shr r8, cl
    r8 = t45;

    // 0x142375e37: xor r8, rdi
    r8 = t46;

    // 0x142375e3a: imul r8, rax
    r8 = t47;

    // 0x142375e3e: xor r8, rdx
    r8 = t48;

    // 0x142375e41: add rsi, r9
    rsi = v4008;

    // 0x142375e44: sub r8, rsi
    r8 = v4196;

    // 0x142375e51: add rbx, r8
    rbx = t49;

    // 0x142375e58: add rbx, rsi
    rbx = v4203;

    // 0x142375e65: mov rax, qword ptr [rbp - 0x20]
    rax = v3013;

    // 0x142375e69: mov rdi, rax
    rdi = v4243;

    // 0x142375e6c: xor rdi, rsi
    rdi = v4241;

    // 0x142375e73: mov rcx, rdi
    rcx = v4254;

    // 0x142375e7a: mov rdx, rdi
    rdx = v4254;

    // 0x142375e8e: mov r10, rax
    r10 = v4243;

    // 0x142375e91: mov r9, rax
    r9 = v4243;

    // 0x142375e94: xor r10, r8
    r10 = v4283;

    // 0x142375e9b: mov rcx, r10
    rcx = v4296;

    // 0x142375ea2: mov rax, r10
    rax = v4296;

    // 0x142375ed4: mov rdi, r9
    rdi = v4287;

    // 0x142375ed7: xor rdi, rdx
    rdi = v4363;

    // 0x142375ede: mov rcx, rdi
    rcx = v4374;

    // 0x142375ee5: mov r8, rdi
    r8 = v4374;

    // 0x142375f16: sub r15, rbx
    r15 = v4439;

    // 0x142375f34: mov rdi, r9
    rdi = v4287;

    // 0x142375f37: xor rdi, rsi
    rdi = v4475;

    // 0x142375f3e: mov rcx, rdi
    rcx = v4486;

    // 0x142375f45: mov r8, rdi
    r8 = v4486;

    // 0x142375f7b: mov r8, rsi
    r8 = v4567;

    // 0x142375f8c: mov rsi, r9
    rsi = v4287;

    // 0x142375f8f: xor rsi, rdx
    rsi = v4587;

    // 0x142375f96: mov rcx, rsi
    rcx = v4598;

    // 0x142375f9d: mov rdi, rsi
    rdi = v4598;

    // 0x142375fb1: sub rdi, rbx
    rdi = v4638;

    // 0x142375fb4: sub rdi, r15
    rdi = v4645;

    // 0x142375fea: mov r11, qword ptr [rbp - 8]
    r11 = v3000;

    // 0x142375fee: mov rsi, r11
    rsi = v4707;

    // 0x142375ff1: xor rsi, rax
    rsi = t50;

    // 0x142375ff4: imul rsi, rax
    rsi = t51;

    // 0x142375ff8: mov rcx, rsi
    rcx = v4718;

    // 0x142375ffb: shr rcx, 0x3c
    rcx = t52;

    // 0x142375fff: mov rdx, rsi
    rdx = v4718;

    // 0x142376002: shr rdx, 0x20
    rdx = t53;

    // 0x142376006: shr rdx, cl
    rdx = t54;

    // 0x142376009: xor rdx, rsi
    rdx = t55;

    // 0x14237600c: imul rdx, rax
    rdx = t56;

    // 0x14237601a: mov rdi, r11
    rdi = v4707;

    // 0x14237601d: xor rdi, rsi
    rdi = t57;

    // 0x142376020: imul rdi, rsi
    rdi = t58;

    // 0x142376024: mov rcx, rdi
    rcx = v4769;

    // 0x142376027: shr rcx, 0x3c
    rcx = t59;

    // 0x14237602b: mov r10, rdi
    r10 = v4769;

    // 0x14237602e: shr r10, 0x20
    r10 = t60;

    // 0x142376032: shr r10, cl
    r10 = t61;

    // 0x142376035: xor r10, rdi
    r10 = t62;

    // 0x142376038: imul r10, rsi
    r10 = t63;

    // 0x14237603c: xor rdx, r10
    rdx = t64;

    // 0x142376049: mov rdi, r11
    rdi = v4707;

    // 0x14237604c: xor rdi, rsi
    rdi = t65;

    // 0x14237604f: imul rdi, rsi
    rdi = t66;

    // 0x142376053: mov rcx, rdi
    rcx = v4827;

    // 0x142376056: shr rcx, 0x3c
    rcx = t67;

    // 0x14237605a: mov r8, rdi
    r8 = v4827;

    // 0x14237605d: shr r8, 0x20
    r8 = t68;

    // 0x142376061: shr r8, cl
    r8 = t69;

    // 0x14237606e: xor rcx, rdx
    rcx = t70;

    // 0x142376071: xor r8, rdi
    r8 = t71;

    // 0x142376074: imul r8, rsi
    r8 = t72;

    // 0x142376078: xor r8, r10
    r8 = t73;

    // 0x142376085: xor rdx, r8
    rdx = t74;

    // 0x14237609a: add r8, rbx
    r8 = v4233;

    // 0x1423760a7: sub r12, r8
    r12 = v4924;

    // 0x1423760ae: or rdx, rcx
    rdx = t75;

    // 0x1423760b1: sete dl
    rdx = t76;

    // 0x1423760be: mov rax, r11
    rax = v4707;

    // 0x1423760c1: xor rax, rdi
    rax = t77;

    // 0x1423760c4: imul rax, rdi
    rax = t78;

    // 0x1423760c8: mov rcx, rax
    rcx = v4958;

    // 0x1423760cb: shr rcx, 0x3c
    rcx = t79;

    // 0x1423760cf: mov r9, rax
    r9 = v4958;

    // 0x1423760d2: shr r9, 0x20
    r9 = t80;

    // 0x1423760d6: shr r9, cl
    r9 = t81;

    // 0x1423760d9: xor r9, rax
    r9 = t82;

    // 0x1423760dc: imul r9, rdi
    r9 = t83;

    // 0x1423760e3: xor r9, r10
    r9 = t84;

    // 0x1423760f5: sete cl
    rcx = t85;

    // 0x1423760f8: mov rsi, rcx
    rsi = v5029;

    // 0x142376109: xor r11, rdi
    r11 = t86;

    // 0x14237610c: imul r11, rdi
    r11 = t87;

    // 0x142376110: mov rcx, r11
    rcx = v5044;

    // 0x142376113: shr rcx, 0x3c
    rcx = t88;

    // 0x142376117: mov r13, r11
    r13 = v5044;

    // 0x14237611a: shr r13, 0x20
    r13 = t89;

    // 0x14237611e: shr r13, cl
    r13 = t90;

    // 0x142376127: xor r13, r11
    r13 = t91;

    // 0x14237612a: imul r13, rdi
    r13 = t92;

    // 0x14237612e: xor r13, r10
    r13 = t93;

    // 0x142376131: mov rax, qword ptr [rbp - 0x10]
    rax = v2983;

    // 0x142376135: add r8, rax
    r8 = v5109;

    // 0x142376142: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2809;

    // 0x142376172: add rax, r13
    rax = t94;

    // 0x142376175: sub r13, rbx
    r13 = v5102;

    // 0x142376178: sub r13, r15
    r13 = v5196;

    // 0x14237617b: sub r13, r14
    r13 = v5204;

    // 0x14237617e: sub r13, r12
    r13 = v5212;

    // 0x14237618b: add r10, r13
    r10 = t95;

    // 0x14237618e: add r8, r12
    r8 = v5111;

    // 0x1423761a2: add r12, r10
    r12 = v5248;

    // 0x1423761a5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2996;

    // 0x1423761ac: sub rcx, qword ptr [rbp - 0x98]
    rcx = t96;

    // 0x1423761bd: add rcx, r10
    rcx = t97;

    // 0x1423761ca: mov r10, rdi
    r10 = v5121;

    // 0x1423761fa: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4567;

    // 0x1423761fe: mov rsi, rdi
    rsi = v5337;

    // 0x142376201: mov r8, qword ptr [rbp - 0x60]
    r8 = v4449;

    // 0x142376205: or rsi, r8
    rsi = v5341;

    // 0x14237620c: mov r10, r13
    r10 = v5330;

    // 0x14237620f: or r13, r8
    r13 = v5330;

    // 0x142376212: mov r8, qword ptr [rbp - 0x48]
    r8 = v4901;

    // 0x14237621a: sub rax, rdx
    rax = v5188;

    // 0x142376227: add rbx, rax
    rbx = t98;

    // 0x14237622a: or r13, r8
    r13 = v5363;

    // 0x14237622d: mov rax, r8
    rax = v5370;

    // 0x142376230: mov r8, qword ptr [rbp - 0x38]
    r8 = v5073;

    // 0x142376234: or r13, r8
    r13 = v5394;

    // 0x14237623b: or r8, rax
    r8 = v5401;

    // 0x14237623e: mov r9, qword ptr [rbp - 0x68]
    r9 = v4125;

    // 0x142376242: or r10, r9
    r10 = v5361;

    // 0x142376245: imul r10, rcx
    r10 = v5280;

    // 0x142376249: mov rax, qword ptr [rbp - 0xa8]
    rax = v2964;

    // 0x142376250: sub rax, r10
    rax = t99;

    // 0x142376253: sub rcx, r10
    rcx = t100;

    // 0x142376256: add r10, qword ptr [rbp - 0xa0]
    r10 = t101;

    // 0x142376261: sub rcx, rax
    rcx = v5446;

    // 0x142376264: add r10, rax
    r10 = v5454;

    // 0x14237626b: add r10, rcx
    r10 = v5474;

    // 0x14237626e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2805;

    // 0x14237627c: mov r10, qword ptr [rbp - 0x90]
    r10 = v2807;

    // 0x142376283: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3013;

    // 0x14237629a: or rdi, r9
    rdi = v5423;

    // 0x14237629d: or rdi, r13
    rdi = v5405;

    // 0x1423762b0: imul rax, rdi
    rax = v5540;

    // 0x1423762be: mov r10, qword ptr [rbp - 0x28]
    r10 = v3026;

    // 0x1423762c2: sub r10, r14
    r10 = t102;

    // 0x1423762cf: add rax, r10
    rax = t103;

    // 0x1423762d2: imul rax, rdi
    rax = v5615;

    // 0x1423762e3: add r10, rax
    r10 = t104;

    // 0x1423762ed: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3426;

    // 0x1423762f1: sub r11, rcx
    r11 = v5310;

    // 0x142376305: add rax, rcx
    rax = v5656;

    // 0x14237630f: add rdx, qword ptr [rbp - 8]
    rdx = v5123;

    // 0x142376320: add rax, rbx
    rax = v5709;

    // 0x14237632a: mov rax, qword ptr [rbp - 0x10]
    rax = v5151;

    // 0x14237632e: add rax, qword ptr [rbp - 0x70]
    rax = v5736;

    // 0x142376339: or r9, qword ptr [rbp - 0x78]
    r9 = v3980;

    // 0x142376363: add rcx, r9
    rcx = v5776;

    // 0x14237636b: sub r9, rcx
    r9 = v5772;

    // 0x142376378: add rdi, r9
    rdi = v5798;

    // 0x14237637f: add rax, qword ptr [rbp - 0x30]
    rax = v2998;

    // 0x142376383: add rax, rcx
    rax = v5812;

    // 0x142376386: add rax, rdi
    rax = v5820;

    // 0x142376399: mov r12, rsi
    r12 = v5494;

    // 0x1423763a3: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5717;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5738;

    // 0x14038d65a: mov rsp, r12
    rsp = v5854;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t105;
    zmm0 = t106;
    zmm0 = t107;
    zmm0 = t108;
    zmm0 = t109;
    zmm0 = t110;
    zmm0 = t111;
    zmm0 = t112;
    zmm0 = t113;
    zmm0 = t114;

    // 0x14038d691: mov r12, rsp
    r12 = v6676;

    // 0x142375969: mov rbp, rsp
    rbp = v6768;

    // 0x142375973: mov r13, r12
    r13 = v6685;

    // 0x14237597e: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v6729;

    // 0x1423759d9: mov rcx, rdx
    rcx = v6868;

    // 0x1423759df: mov r8, rcx
    r8 = v6872;

    // 0x1423759f2: imul r10, rsi
    r10 = v6892;

    // 0x142375a16: mov r10, r8
    r10 = v6931;

    // 0x142375a1c: add r10, qword ptr [r13 + 0x198]
    r10 = v6941;

    // 0x142375a2a: mov r9, qword ptr [r13]
    r9 = v6708;

    // 0x142375a32: mov r9, qword ptr [r13 + 0x88]
    r9 = v5486;

    // 0x142375a40: mov r10, qword ptr [r13 + 0xe8]
    r10 = v2051;

    // 0x142375a56: mov r10, qword ptr [r13 + 0x170]
    r10 = v5637;

    // 0x142375a96: imul r8, rsi
    r8 = v7075;

    // 0x142375aab: mov rax, rdi
    rax = v7089;

    // 0x142375ac9: mov r8, rdx
    r8 = v6868;

    // 0x142375adc: imul r10, rsi
    r10 = v7161;

    // 0x142375afe: mov rdi, r15
    rdi = v6792;

    // 0x142375b08: sub rdi, r9
    rdi = t115;

    // 0x142375b0b: add rdi, rsi
    rdi = t116;

    // 0x142375b18: add rsi, rdi
    rsi = t117;

    // 0x142375b55: imul r10, rbx
    r10 = v7278;

    // 0x142375b5c: imul rsi, rbx
    rsi = v7234;

    // 0x142375b67: sub rdx, r9
    rdx = t118;

    // 0x142375b6a: sub rdx, rsi
    rdx = t119;

    // 0x142375b6d: add rsi, r9
    rsi = t120;

    // 0x142375b70: imul rdx, r14
    rdx = v7331;

    // 0x142375b95: imul rsi, rbx
    rsi = v7381;

    // 0x142375ba9: mov rax, qword ptr [rcx + rdx]
    rax = v7300;

    // 0x142375bb7: mov rdi, rax
    rdi = v7411;

    // 0x142375bc1: mov rcx, rdi
    rcx = v7424;

    // 0x142375bc8: mov rdx, rdi
    rdx = v7424;

    // 0x142375bdc: mov r10, rax
    r10 = v7411;

    // 0x142375be6: mov rcx, r10
    rcx = v7464;

    // 0x142375bed: mov r11, r10
    r11 = v7464;

    // 0x142375c1f: mov r8, rax
    r8 = v7411;

    // 0x142375c29: mov rcx, r8
    rcx = v7543;

    // 0x142375c30: mov r10, r8
    r10 = v7543;

    // 0x142375c5b: mov r10, rax
    r10 = v7411;

    // 0x142375c69: mov rcx, r10
    rcx = v7621;

    // 0x142375c70: mov r11, r10
    r11 = v7621;

    // 0x142375ca4: mov r10, rax
    r10 = v7411;

    // 0x142375cae: mov rcx, r10
    rcx = v7704;

    // 0x142375cb5: mov r11, r10
    r11 = v7704;

    // 0x142375cee: mov r11, qword ptr [rbp - 0x28]
    r11 = v7011;

    // 0x142375cf2: mov rdi, r11
    rdi = v7778;

    // 0x142375cf5: xor rdi, rsi
    rdi = t121;

    // 0x142375cf8: imul rdi, rsi
    rdi = t122;

    // 0x142375cfc: mov rcx, rdi
    rcx = v7789;

    // 0x142375cff: shr rcx, 0x3c
    rcx = t123;

    // 0x142375d03: mov rdx, rdi
    rdx = v7789;

    // 0x142375d06: shr rdx, 0x20
    rdx = t124;

    // 0x142375d0a: shr rdx, cl
    rdx = t125;

    // 0x142375d0d: xor rdx, rdi
    rdx = t126;

    // 0x142375d1a: mov r10, r11
    r10 = v7778;

    // 0x142375d1d: xor r10, r8
    r10 = t127;

    // 0x142375d20: imul r10, r8
    r10 = t128;

    // 0x142375d24: mov rcx, r10
    rcx = v7836;

    // 0x142375d27: shr rcx, 0x3c
    rcx = t129;

    // 0x142375d2b: mov rdi, r10
    rdi = v7836;

    // 0x142375d2e: shr rdi, 0x20
    rdi = t130;

    // 0x142375d32: shr rdi, cl
    rdi = t131;

    // 0x142375d35: imul rdx, rsi
    rdx = t132;

    // 0x142375d39: xor rdi, r10
    rdi = t133;

    // 0x142375d3c: imul rdi, r8
    rdi = t134;

    // 0x142375d40: xor rdi, rdx
    rdi = t135;

    // 0x142375d4d: mov r8, r11
    r8 = v7778;

    // 0x142375d50: xor r8, rsi
    r8 = t136;

    // 0x142375d53: imul r8, rsi
    r8 = t137;

    // 0x142375d57: mov rcx, r8
    rcx = v7898;

    // 0x142375d5a: shr rcx, 0x3c
    rcx = t138;

    // 0x142375d5e: mov r10, r8
    r10 = v7898;

    // 0x142375d61: shr r10, 0x20
    r10 = t139;

    // 0x142375d65: shr r10, cl
    r10 = t140;

    // 0x142375d72: xor rcx, rdi
    rcx = t141;

    // 0x142375d75: xor r10, r8
    r10 = t142;

    // 0x142375d78: imul r10, rsi
    r10 = t143;

    // 0x142375d7c: xor r10, rdx
    r10 = t144;

    // 0x142375d89: xor rdi, r10
    rdi = t145;

    // 0x142375da0: sub rsi, rax
    rsi = v7983;

    // 0x142375da3: mov r9, rax
    r9 = v7772;

    // 0x142375db1: imul rsi, r8
    rsi = v8006;

    // 0x142375db5: or rdi, rcx
    rdi = t146;

    // 0x142375db8: sete dil
    rdi = t147;

    // 0x142375dc6: mov r10, r11
    r10 = v7778;

    // 0x142375dc9: mov r15, r11
    r15 = v7778;

    // 0x142375dcc: xor r10, r8
    r10 = t148;

    // 0x142375dcf: imul r10, r8
    r10 = t149;

    // 0x142375dd3: mov rcx, r10
    rcx = v8040;

    // 0x142375dd6: shr rcx, 0x3c
    rcx = t150;

    // 0x142375dda: mov r11, r10
    r11 = v8040;

    // 0x142375ddd: shr r11, 0x20
    r11 = t151;

    // 0x142375de1: shr r11, cl
    r11 = t152;

    // 0x142375de4: xor r11, r10
    r11 = t153;

    // 0x142375de7: imul r11, r8
    r11 = t154;

    // 0x142375deb: and bl, dil
    rbx = t155;

    // 0x142375dee: xor r11, rdx
    r11 = t156;

    // 0x142375e03: sete cl
    rcx = t157;

    // 0x142375e06: movzx eax, bl
    rax = t158;

    // 0x142375e09: and ecx, eax
    rcx = t159;

    // 0x142375e0b: mov r10, rcx
    r10 = v8113;

    // 0x142375e1c: mov rdi, r15
    rdi = v8031;

    // 0x142375e1f: xor rdi, rax
    rdi = t160;

    // 0x142375e22: imul rdi, rax
    rdi = t161;

    // 0x142375e26: mov rcx, rdi
    rcx = v8144;

    // 0x142375e29: shr rcx, 0x3c
    rcx = t162;

    // 0x142375e2d: mov r8, rdi
    r8 = v8144;

    // 0x142375e30: shr r8, 0x20
    r8 = t163;

    // 0x142375e34: shr r8, cl
    r8 = t164;

    // 0x142375e37: xor r8, rdi
    r8 = t165;

    // 0x142375e3a: imul r8, rax
    r8 = t166;

    // 0x142375e3e: xor r8, rdx
    r8 = t167;

    // 0x142375e41: add rsi, r9
    rsi = v8014;

    // 0x142375e44: sub r8, rsi
    r8 = t168;

    // 0x142375e51: add rbx, r8
    rbx = t169;

    // 0x142375e54: imul rbx, r10
    rbx = t170;

    // 0x142375e58: add rbx, rsi
    rbx = t171;

    // 0x142375e65: mov rax, qword ptr [rbp - 0x20]
    rax = v6998;

    // 0x142375e69: mov rdi, rax
    rdi = v8231;

    // 0x142375e6c: xor rdi, rsi
    rdi = v8229;

    // 0x142375e73: mov rcx, rdi
    rcx = v8242;

    // 0x142375e7a: mov rdx, rdi
    rdx = v8242;

    // 0x142375e8e: mov r10, rax
    r10 = v8231;

    // 0x142375e91: mov r9, rax
    r9 = v8231;

    // 0x142375e94: xor r10, r8
    r10 = v8271;

    // 0x142375e9b: mov rcx, r10
    rcx = v8284;

    // 0x142375ea2: mov rax, r10
    rax = v8284;

    // 0x142375ed4: mov rdi, r9
    rdi = v8275;

    // 0x142375ed7: xor rdi, rdx
    rdi = v8351;

    // 0x142375ede: mov rcx, rdi
    rcx = v8362;

    // 0x142375ee5: mov r8, rdi
    r8 = v8362;

    // 0x142375f16: sub r15, rbx
    r15 = t172;

    // 0x142375f20: imul r15, rdx
    r15 = v8429;

    // 0x142375f34: mov rdi, r9
    rdi = v8275;

    // 0x142375f37: xor rdi, rsi
    rdi = v8463;

    // 0x142375f3e: mov rcx, rdi
    rcx = v8474;

    // 0x142375f45: mov r8, rdi
    r8 = v8474;

    // 0x142375f7b: mov r8, rsi
    r8 = v8555;

    // 0x142375f8c: mov rsi, r9
    rsi = v8275;

    // 0x142375f8f: xor rsi, rdx
    rsi = v8575;

    // 0x142375f96: mov rcx, rsi
    rcx = v8586;

    // 0x142375f9d: mov rdi, rsi
    rdi = v8586;

    // 0x142375fb1: sub rdi, rbx
    rdi = t173;

    // 0x142375fb4: sub rdi, r15
    rdi = t174;

    // 0x142375fc1: add r14, rdi
    r14 = t175;

    // 0x142375fea: mov r11, qword ptr [rbp - 8]
    r11 = v6985;

    // 0x142375fee: mov rsi, r11
    rsi = v8695;

    // 0x142375ff1: xor rsi, rax
    rsi = t176;

    // 0x142375ff4: imul rsi, rax
    rsi = t177;

    // 0x142375ff8: mov rcx, rsi
    rcx = v8706;

    // 0x142375ffb: shr rcx, 0x3c
    rcx = t178;

    // 0x142375fff: mov rdx, rsi
    rdx = v8706;

    // 0x142376002: shr rdx, 0x20
    rdx = t179;

    // 0x142376006: shr rdx, cl
    rdx = t180;

    // 0x142376009: xor rdx, rsi
    rdx = t181;

    // 0x14237600c: imul rdx, rax
    rdx = t182;

    // 0x14237601a: mov rdi, r11
    rdi = v8695;

    // 0x14237601d: xor rdi, rsi
    rdi = t183;

    // 0x142376020: imul rdi, rsi
    rdi = t184;

    // 0x142376024: mov rcx, rdi
    rcx = v8757;

    // 0x142376027: shr rcx, 0x3c
    rcx = t185;

    // 0x14237602b: mov r10, rdi
    r10 = v8757;

    // 0x14237602e: shr r10, 0x20
    r10 = t186;

    // 0x142376032: shr r10, cl
    r10 = t187;

    // 0x142376035: xor r10, rdi
    r10 = t188;

    // 0x142376038: imul r10, rsi
    r10 = t189;

    // 0x14237603c: xor rdx, r10
    rdx = t190;

    // 0x142376049: mov rdi, r11
    rdi = v8695;

    // 0x14237604c: xor rdi, rsi
    rdi = t191;

    // 0x14237604f: imul rdi, rsi
    rdi = t192;

    // 0x142376053: mov rcx, rdi
    rcx = v8815;

    // 0x142376056: shr rcx, 0x3c
    rcx = t193;

    // 0x14237605a: mov r8, rdi
    r8 = v8815;

    // 0x14237605d: shr r8, 0x20
    r8 = t194;

    // 0x142376061: shr r8, cl
    r8 = t195;

    // 0x14237606e: xor rcx, rdx
    rcx = t196;

    // 0x142376071: xor r8, rdi
    r8 = t197;

    // 0x142376074: imul r8, rsi
    r8 = t198;

    // 0x142376078: xor r8, r10
    r8 = t199;

    // 0x142376085: xor rdx, r8
    rdx = t200;

    // 0x142376096: lea r8, [r15 + r14]
    r8 = v8450;

    // 0x14237609a: add r8, rbx
    r8 = t201;

    // 0x1423760a7: sub r12, r8
    r12 = t202;

    // 0x1423760ae: or rdx, rcx
    rdx = t203;

    // 0x1423760b1: sete dl
    rdx = t204;

    // 0x1423760be: mov rax, r11
    rax = v8695;

    // 0x1423760c1: xor rax, rdi
    rax = t205;

    // 0x1423760c4: imul rax, rdi
    rax = t206;

    // 0x1423760c8: mov rcx, rax
    rcx = v8946;

    // 0x1423760cb: shr rcx, 0x3c
    rcx = t207;

    // 0x1423760cf: mov r9, rax
    r9 = v8946;

    // 0x1423760d2: shr r9, 0x20
    r9 = t208;

    // 0x1423760d6: shr r9, cl
    r9 = t209;

    // 0x1423760d9: xor r9, rax
    r9 = t210;

    // 0x1423760dc: imul r9, rdi
    r9 = t211;

    // 0x1423760e3: xor r9, r10
    r9 = t212;

    // 0x1423760f5: sete cl
    rcx = t213;

    // 0x1423760f8: mov rsi, rcx
    rsi = v9017;

    // 0x142376109: xor r11, rdi
    r11 = t214;

    // 0x14237610c: imul r11, rdi
    r11 = t215;

    // 0x142376110: mov rcx, r11
    rcx = v9032;

    // 0x142376113: shr rcx, 0x3c
    rcx = t216;

    // 0x142376117: mov r13, r11
    r13 = v9032;

    // 0x14237611a: shr r13, 0x20
    r13 = t217;

    // 0x14237611e: shr r13, cl
    r13 = t218;

    // 0x142376127: xor r13, r11
    r13 = t219;

    // 0x14237612a: imul r13, rdi
    r13 = t220;

    // 0x14237612e: xor r13, r10
    r13 = t221;

    // 0x142376131: mov rax, qword ptr [rbp - 0x10]
    rax = v6968;

    // 0x142376135: add r8, rax
    r8 = t222;

    // 0x142376142: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6794;

    // 0x142376172: add rax, r13
    rax = t223;

    // 0x142376175: sub r13, rbx
    r13 = t224;

    // 0x142376178: sub r13, r15
    r13 = t225;

    // 0x14237617b: sub r13, r14
    r13 = v9192;

    // 0x14237617e: sub r13, r12
    r13 = v9200;

    // 0x14237618b: add r10, r13
    r10 = t226;

    // 0x14237618e: add r8, r12
    r8 = v9099;

    // 0x14237619b: add r12, r8
    r12 = t227;

    // 0x1423761a2: add r12, r10
    r12 = v9236;

    // 0x1423761a5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6981;

    // 0x1423761ac: sub rcx, qword ptr [rbp - 0x98]
    rcx = t228;

    // 0x1423761bd: add rcx, r10
    rcx = t229;

    // 0x1423761ca: mov r10, rdi
    r10 = v9109;

    // 0x1423761fa: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8555;

    // 0x1423761fe: mov rsi, rdi
    rsi = v9325;

    // 0x142376201: mov r8, qword ptr [rbp - 0x60]
    r8 = v8437;

    // 0x142376205: or rsi, r8
    rsi = v9329;

    // 0x14237620c: mov r10, r13
    r10 = v9318;

    // 0x14237620f: or r13, r8
    r13 = v9329;

    // 0x142376212: mov r8, qword ptr [rbp - 0x48]
    r8 = v8889;

    // 0x14237621a: sub rax, rdx
    rax = v9176;

    // 0x142376227: add rbx, rax
    rbx = t230;

    // 0x14237622a: or r13, r8
    r13 = v9351;

    // 0x14237622d: mov rax, r8
    rax = v9358;

    // 0x142376230: mov r8, qword ptr [rbp - 0x38]
    r8 = v9061;

    // 0x142376234: or r13, r8
    r13 = v9382;

    // 0x14237623b: or r8, rax
    r8 = v9389;

    // 0x14237623e: mov r9, qword ptr [rbp - 0x68]
    r9 = v8113;

    // 0x142376242: or r10, r9
    r10 = v9411;

    // 0x142376245: imul r10, rcx
    r10 = t231;

    // 0x142376249: mov rax, qword ptr [rbp - 0xa8]
    rax = v6949;

    // 0x142376250: sub rax, r10
    rax = t232;

    // 0x142376253: sub rcx, r10
    rcx = t233;

    // 0x142376256: add r10, qword ptr [rbp - 0xa0]
    r10 = t234;

    // 0x14237625d: imul rax, rsi
    rax = v9426;

    // 0x142376261: sub rcx, rax
    rcx = t235;

    // 0x142376264: add r10, rax
    r10 = t236;

    // 0x14237626b: add r10, rcx
    r10 = v9462;

    // 0x14237626e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6790;

    // 0x14237627c: mov r10, qword ptr [rbp - 0x90]
    r10 = v6792;

    // 0x142376283: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6998;

    // 0x14237629a: or rdi, r9
    rdi = v9411;

    // 0x14237629d: or rdi, r13
    rdi = t237;

    // 0x1423762b0: imul rax, rdi
    rax = t238;

    // 0x1423762b4: add r10, rax
    r10 = t239;

    // 0x1423762be: mov r10, qword ptr [rbp - 0x28]
    r10 = v7011;

    // 0x1423762c2: sub r10, r14
    r10 = t240;

    // 0x1423762cf: add rax, r10
    rax = t241;

    // 0x1423762d2: imul rax, rdi
    rax = t242;

    // 0x1423762e3: add r10, rax
    r10 = t243;

    // 0x1423762ed: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7411;

    // 0x142376305: add rax, rcx
    rax = v9644;

    // 0x14237630f: add rdx, qword ptr [rbp - 8]
    rdx = v9111;

    // 0x142376320: add rax, rbx
    rax = v9697;

    // 0x14237632a: mov rax, qword ptr [rbp - 0x10]
    rax = v9139;

    // 0x14237632e: add rax, qword ptr [rbp - 0x70]
    rax = v9724;

    // 0x142376339: or r9, qword ptr [rbp - 0x78]
    r9 = t244;

    // 0x142376347: imul rax, r9
    rax = t245;

    // 0x142376355: imul r9, rcx
    r9 = t246;

    // 0x142376363: add rcx, r9
    rcx = t247;

    // 0x142376366: imul rcx, qword ptr [rbp - 0x18]
    rcx = v9766;

    // 0x14237636b: sub r9, rcx
    r9 = t248;

    // 0x142376378: add rdi, r9
    rdi = t249;

    // 0x14237637f: add rax, qword ptr [rbp - 0x30]
    rax = t250;

    // 0x142376383: add rax, rcx
    rax = t251;

    // 0x142376386: add rax, rdi
    rax = v9808;

    // 0x142376393: add rcx, rax
    rcx = t252;

    // 0x142376396: add rcx, r12
    rcx = t253;

    // 0x142376399: mov r12, rsi
    r12 = v9482;

    // 0x1423763a3: pop rbp
    rbp = v5864;

    // 0x14043087d: mov rsp, r12
    rsp = v9842;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v2048;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v9474;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9572;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9625;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043088d: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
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
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t317;
    *(uint8_t*)0x7fff001fef96 = t318;
    *(uint8_t*)0x7fff001fef95 = t319;
    *(uint8_t*)0x7fff001fef94 = t320;
    *(uint8_t*)0x7fff001fef93 = t321;
    *(uint8_t*)0x7fff001fef92 = t322;
    *(uint8_t*)0x7fff001fef91 = t323;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t324;
    *(uint8_t*)0x7fff001fef9e = t325;
    *(uint8_t*)0x7fff001fef9d = t326;
    *(uint8_t*)0x7fff001fef9c = t327;
    *(uint8_t*)0x7fff001fef9b = t328;
    *(uint8_t*)0x7fff001fef9a = t329;
    *(uint8_t*)0x7fff001fef99 = t330;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140403c17: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ab6015: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ab6023: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141ab6038: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142375968: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423759a0: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8ea48ede5e871090;

    // 0x1423759b3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa3bbccd327b21f80;

    // 0x1423759c3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa3bbccd327b21f7f;

    // 0x142375a23: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x67;
    *(uint8_t*)0x7fff001fed8e = 0xe4;
    *(uint8_t*)0x7fff001fed8d = 0x3a;
    *(uint8_t*)0x7fff001fed8c = 0x49;
    *(uint8_t*)0x7fff001fed8b = 0x9f;
    *(uint8_t*)0x7fff001fed8a = 0x68;
    *(uint8_t*)0x7fff001fed89 = 0x91;
    *(uint64_t*)0x7fff001fed88 = v2964;

    // 0x142375a2e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2983;

    // 0x142375a47: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t338;
    *(uint8_t*)0x7fff001fee2e = t339;
    *(uint8_t*)0x7fff001fee2d = t340;
    *(uint8_t*)0x7fff001fee2c = t341;
    *(uint8_t*)0x7fff001fee2b = t342;
    *(uint8_t*)0x7fff001fee2a = t343;
    *(uint8_t*)0x7fff001fee29 = t344;
    *(uint64_t*)0x7fff001fee28 = v3000;

    // 0x142375a52: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3013;

    // 0x142375a5d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t345;
    *(uint8_t*)0x7fff001fee0e = t346;
    *(uint8_t*)0x7fff001fee0d = t347;
    *(uint8_t*)0x7fff001fee0c = t348;
    *(uint8_t*)0x7fff001fee0b = t349;
    *(uint8_t*)0x7fff001fee0a = t350;
    *(uint8_t*)0x7fff001fee09 = t351;
    *(uint64_t*)0x7fff001fee08 = v3026;

    // 0x142375a6b: mov qword ptr [r10 + rdi], r9
    *(uint8_t*)0x7fff001fed87 = t352;
    *(uint8_t*)0x7fff001fed86 = t353;
    *(uint8_t*)0x7fff001fed85 = t354;
    *(uint8_t*)0x7fff001fed84 = t355;
    *(uint8_t*)0x7fff001fed83 = t356;
    *(uint8_t*)0x7fff001fed82 = t357;
    *(uint8_t*)0x7fff001fed81 = t358;
    *(uint64_t*)0x7fff001fed80 = v2996;

    // 0x142375a8c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x11;
    *(uint8_t*)0x7fff001fed9e = 0x12;
    *(uint8_t*)0x7fff001fed9d = 0xa3;
    *(uint8_t*)0x7fff001fed9c = 0xa8;
    *(uint8_t*)0x7fff001fed9b = 0x60;
    *(uint8_t*)0x7fff001fed9a = 0x2f;
    *(uint8_t*)0x7fff001fed99 = 0x90;
    *(uint64_t*)0x7fff001fed98 = v3071;

    // 0x142375aa7: mov qword ptr [r8 + rdi], r10
    *(uint64_t*)0x7fff001fed80 = v3063;

    // 0x142375aae: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x9c;
    *(uint8_t*)0x7fff001fed96 = 0x7e;
    *(uint8_t*)0x7fff001fed95 = 0x75;
    *(uint8_t*)0x7fff001fed94 = 0x3b;
    *(uint8_t*)0x7fff001fed93 = 0xe2;
    *(uint8_t*)0x7fff001fed92 = 0xa8;
    *(uint8_t*)0x7fff001fed91 = 0x63;
    *(uint64_t*)0x7fff001fed90 = v3104;

    // 0x142375ac5: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2998;

    // 0x142375aed: mov qword ptr [rsi + r10], rax
    *(uint8_t*)0x7fff001fed87 = 0x9c;
    *(uint8_t*)0x7fff001fed86 = 0x7e;
    *(uint8_t*)0x7fff001fed85 = 0x75;
    *(uint8_t*)0x7fff001fed84 = 0x3b;
    *(uint8_t*)0x7fff001fed83 = 0xe2;
    *(uint8_t*)0x7fff001fed82 = 0xa8;
    *(uint8_t*)0x7fff001fed81 = 0x63;
    *(uint64_t*)0x7fff001fed80 = v3123;

    // 0x142375b01: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x142375b60: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t352;
    *(uint8_t*)0x7fff001fedae = t353;
    *(uint8_t*)0x7fff001fedad = t354;
    *(uint8_t*)0x7fff001fedac = t355;
    *(uint8_t*)0x7fff001fedab = t356;
    *(uint8_t*)0x7fff001fedaa = t357;
    *(uint8_t*)0x7fff001feda9 = t358;
    *(uint64_t*)0x7fff001feda8 = v2996;

    // 0x142375b74: mov qword ptr [rdx + rsi], r8
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3315;

    // 0x142375c5e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3426;

    // 0x142375cd3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x126a6f53a22a146b;

    // 0x142375d92: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3980;

    // 0x142375da6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3787;

    // 0x142375dfb: cmp r11, rcx
    *(bytes<0>*)<sym> = t359;

    // 0x142375e0e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4125;

    // 0x142375f1c: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4449;

    // 0x142375f66: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x142375f6a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x103f246111e58281;

    // 0x142375f7e: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4567;

    // 0x142375fd5: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4cb14d7d8d37cf36;

    // 0x142375fd8: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x142376092: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4901;

    // 0x1423760f2: cmp r9, rax
    *(bytes<0>*)<sym> = t360;

    // 0x142376123: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5073;

    // 0x142376149: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5123;

    // 0x14237615e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5151;

    // 0x142376208: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5343;

    // 0x142376272: mov qword ptr [rsi], r12
    *(uint64_t*)0x7fff001fee40 = v5260;

    // 0x142376275: mov qword ptr [rsi + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t361;
    *(uint8_t*)0x7fff001feece = t362;
    *(uint8_t*)0x7fff001feecd = t363;
    *(uint8_t*)0x7fff001feecc = t364;
    *(uint8_t*)0x7fff001feecb = t365;
    *(uint8_t*)0x7fff001feeca = t366;
    *(uint8_t*)0x7fff001feec9 = t367;
    *(uint64_t*)0x7fff001feec8 = v5486;

    // 0x1423762b7: mov qword ptr [rsi + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v5584;

    // 0x1423762e6: mov qword ptr [rsi + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t368;
    *(uint8_t*)0x7fff001fefb6 = t369;
    *(uint8_t*)0x7fff001fefb5 = t370;
    *(uint8_t*)0x7fff001fefb4 = t371;
    *(uint8_t*)0x7fff001fefb3 = t372;
    *(uint8_t*)0x7fff001fefb2 = t373;
    *(uint8_t*)0x7fff001fefb1 = t374;
    *(uint64_t*)0x7fff001fefb0 = v5637;

    // 0x142376308: mov qword ptr [rsi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5680;

    // 0x142376323: mov qword ptr [rsi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5717;

    // 0x142376332: mov qword ptr [rsi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v5738;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5868;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t375;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v5646;
    *(uint8_t*)0x7fff001ff00e = v5647;
    *(uint8_t*)0x7fff001ff00d = v5648;
    *(uint8_t*)0x7fff001ff00c = v5649;
    *(uint8_t*)0x7fff001ff00b = v5650;
    *(uint8_t*)0x7fff001ff00a = v5651;
    *(uint8_t*)0x7fff001ff009 = v5652;
    *(uint128_t*)0x7fff001ff008 = v5954;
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
    *(bytes<0>*)<sym> = t376;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v6015;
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
    *(bytes<0>*)<sym> = t377;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v6106;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t378;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6167;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t379;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5593;
    *(uint8_t*)0x7fff001fef8e = v5594;
    *(uint8_t*)0x7fff001fef8d = v5595;
    *(uint8_t*)0x7fff001fef8c = v5596;
    *(uint8_t*)0x7fff001fef8b = v5597;
    *(uint8_t*)0x7fff001fef8a = v5598;
    *(uint8_t*)0x7fff001fef89 = v5599;
    *(uint128_t*)0x7fff001fef88 = v6198;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t380;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6229;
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
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t381;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5508;
    *(uint8_t*)0x7fff001fef26 = v5509;
    *(uint8_t*)0x7fff001fef25 = v5510;
    *(uint8_t*)0x7fff001fef24 = v5511;
    *(uint8_t*)0x7fff001fef23 = v5512;
    *(uint8_t*)0x7fff001fef22 = v5513;
    *(uint8_t*)0x7fff001fef21 = v5514;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6410;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t382;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6501;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t383;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v6562;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t384;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v2075;
    *(uint8_t*)0x7fff001feea6 = v2076;
    *(uint8_t*)0x7fff001feea5 = v2077;
    *(uint8_t*)0x7fff001feea4 = v2078;
    *(uint8_t*)0x7fff001feea3 = v2079;
    *(uint8_t*)0x7fff001feea2 = v2080;
    *(uint8_t*)0x7fff001feea1 = v2081;
    *(uint8_t*)0x7fff001feea0 = v2082;
    *(uint8_t*)0x7fff001fee9f = v5497;
    *(uint8_t*)0x7fff001fee9e = v5498;
    *(uint8_t*)0x7fff001fee9d = v5499;
    *(uint8_t*)0x7fff001fee9c = v5500;
    *(uint8_t*)0x7fff001fee9b = v5501;
    *(uint8_t*)0x7fff001fee9a = v5502;
    *(uint8_t*)0x7fff001fee99 = v5503;
    *(uint128_t*)0x7fff001fee98 = v6653;

    // 0x141f7491b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee98 = v6708;

    // 0x141f7492c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff038 = v6729;

    // 0x142375968: push rbp
    *(uint8_t*)0x7fff001fee87 = t385;
    *(uint8_t*)0x7fff001fee86 = t386;
    *(uint8_t*)0x7fff001fee85 = t387;
    *(uint8_t*)0x7fff001fee84 = t388;
    *(uint8_t*)0x7fff001fee83 = t389;
    *(uint8_t*)0x7fff001fee82 = t390;
    *(uint8_t*)0x7fff001fee81 = t391;
    *(uint64_t*)0x7fff001fee80 = v5864;

    // 0x1423759a0: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3678890044cc858a;

    // 0x1423759b3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4b8fc6f50df7947a;

    // 0x1423759c3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4b8fc6f50df79479;

    // 0x142375a23: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001feddf = 0xaa;
    *(uint8_t*)0x7fff001fedde = 0xcd;
    *(uint8_t*)0x7fff001feddd = 0x75;
    *(uint8_t*)0x7fff001feddc = 0x22;
    *(uint8_t*)0x7fff001feddb = 0x6f;
    *(uint8_t*)0x7fff001fedda = 0x22;
    *(uint8_t*)0x7fff001fedd9 = 0x5;
    *(uint64_t*)0x7fff001fedd8 = v6949;

    // 0x142375a2e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee70 = v6968;

    // 0x142375a47: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee7f = t392;
    *(uint8_t*)0x7fff001fee7e = t393;
    *(uint8_t*)0x7fff001fee7d = t394;
    *(uint8_t*)0x7fff001fee7c = t395;
    *(uint8_t*)0x7fff001fee7b = t396;
    *(uint8_t*)0x7fff001fee7a = t397;
    *(uint8_t*)0x7fff001fee79 = t398;
    *(uint64_t*)0x7fff001fee78 = v6985;

    // 0x142375a52: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v6998;

    // 0x142375a5d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee5f = t399;
    *(uint8_t*)0x7fff001fee5e = t400;
    *(uint8_t*)0x7fff001fee5d = t401;
    *(uint8_t*)0x7fff001fee5c = t402;
    *(uint8_t*)0x7fff001fee5b = t403;
    *(uint8_t*)0x7fff001fee5a = t404;
    *(uint8_t*)0x7fff001fee59 = t405;
    *(uint64_t*)0x7fff001fee58 = v7011;

    // 0x142375a6b: mov qword ptr [r10 + rdi], r9
    *(uint8_t*)0x7fff001fedd7 = t406;
    *(uint8_t*)0x7fff001fedd6 = t407;
    *(uint8_t*)0x7fff001fedd5 = t408;
    *(uint8_t*)0x7fff001fedd4 = t409;
    *(uint8_t*)0x7fff001fedd3 = t410;
    *(uint8_t*)0x7fff001fedd2 = t411;
    *(uint8_t*)0x7fff001fedd1 = t412;
    *(uint64_t*)0x7fff001fedd0 = v6981;

    // 0x142375a8c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fedef = 0xc9;
    *(uint8_t*)0x7fff001fedee = 0xc6;
    *(uint8_t*)0x7fff001feded = 0xb9;
    *(uint8_t*)0x7fff001fedec = 0x4a;
    *(uint8_t*)0x7fff001fedeb = 0xe;
    *(uint8_t*)0x7fff001fedea = 0x65;
    *(uint8_t*)0x7fff001fede9 = 0x27;
    *(uint64_t*)0x7fff001fede8 = v7056;

    // 0x142375aa7: mov qword ptr [r8 + rdi], r10
    *(uint64_t*)0x7fff001fedd0 = v7048;

    // 0x142375aae: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fede7 = 0x55;
    *(uint8_t*)0x7fff001fede6 = 0x32;
    *(uint8_t*)0x7fff001fede5 = 0x8a;
    *(uint8_t*)0x7fff001fede4 = 0xdd;
    *(uint8_t*)0x7fff001fede3 = 0x90;
    *(uint8_t*)0x7fff001fede2 = 0xdd;
    *(uint8_t*)0x7fff001fede1 = 0xfa;
    *(uint64_t*)0x7fff001fede0 = v7089;

    // 0x142375ac5: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x1;
    *(uint8_t*)0x7fff001fee53 = 0x40;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x3d;
    *(uint64_t*)0x7fff001fee50 = v6983;

    // 0x142375aed: mov qword ptr [rsi + r10], rax
    *(uint64_t*)0x7fff001fedd0 = v7108;

    // 0x142375b01: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v6792;

    // 0x142375b60: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedff = t406;
    *(uint8_t*)0x7fff001fedfe = t407;
    *(uint8_t*)0x7fff001fedfd = t408;
    *(uint8_t*)0x7fff001fedfc = t409;
    *(uint8_t*)0x7fff001fedfb = t410;
    *(uint8_t*)0x7fff001fedfa = t411;
    *(uint8_t*)0x7fff001fedf9 = t412;
    *(uint64_t*)0x7fff001fedf8 = v6981;

    // 0x142375b74: mov qword ptr [rdx + rsi], r8
    *(uint8_t*)0x7fff001fedd7 = 0xbc;
    *(uint8_t*)0x7fff001fedd6 = 0xb2;
    *(uint8_t*)0x7fff001fedd5 = 0x15;
    *(uint8_t*)0x7fff001fedd4 = 0x1b;
    *(uint8_t*)0x7fff001fedd3 = 0xce;
    *(uint8_t*)0x7fff001fedd2 = 0xd6;
    *(uint8_t*)0x7fff001fedd1 = 0x8f;
    *(uint64_t*)0x7fff001fedd0 = v7300;

    // 0x142375c5e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee07 = 0xbc;
    *(uint8_t*)0x7fff001fee06 = 0xb2;
    *(uint8_t*)0x7fff001fee05 = 0x15;
    *(uint8_t*)0x7fff001fee04 = 0x1b;
    *(uint8_t*)0x7fff001fee03 = 0xce;
    *(uint8_t*)0x7fff001fee02 = 0xd6;
    *(uint8_t*)0x7fff001fee01 = 0x8f;
    *(uint64_t*)0x7fff001fee00 = v7411;

    // 0x142375cd3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb60eca8d18a00cc2;

    // 0x142375d92: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7965;

    // 0x142375da6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7772;

    // 0x142375dfb: cmp r11, rcx
    *(bytes<0>*)<sym> = t413;

    // 0x142375e06: movzx eax, bl
    *(bytes<0>*)<sym> = t414;
    *(bytes<0>*)<sym> = t415;

    // 0x142375e09: and ecx, eax
    *(bytes<0>*)<sym> = t416;

    // 0x142375e0e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee1f = t417;
    *(uint8_t*)0x7fff001fee1e = t418;
    *(uint8_t*)0x7fff001fee1d = t419;
    *(uint8_t*)0x7fff001fee1c = t420;
    *(uint8_t*)0x7fff001fee1b = t421;
    *(uint8_t*)0x7fff001fee1a = t422;
    *(uint8_t*)0x7fff001fee19 = t423;
    *(uint64_t*)0x7fff001fee18 = v8113;

    // 0x142375f1c: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8437;

    // 0x142375f66: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xee;
    *(uint64_t*)0x7fff001fee28 = v6790;

    // 0x142375f6a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x103f246111e58281;

    // 0x142375f7e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v8555;

    // 0x142375fd5: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf485479f737d4430;

    // 0x142375fd8: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fee47 = 0xc6;
    *(uint8_t*)0x7fff001fee46 = 0x7f;
    *(uint8_t*)0x7fff001fee45 = 0x2a;
    *(uint8_t*)0x7fff001fee44 = 0x9a;
    *(uint8_t*)0x7fff001fee43 = 0xba;
    *(uint8_t*)0x7fff001fee42 = 0x48;
    *(uint8_t*)0x7fff001fee41 = 0x6e;
    *(uint64_t*)0x7fff001fee40 = v6794;

    // 0x142376092: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v8889;

    // 0x1423760f2: cmp r9, rax
    *(bytes<0>*)<sym> = t424;

    // 0x142376123: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9061;

    // 0x142376149: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee7f = 0x4b;
    *(uint8_t*)0x7fff001fee7e = 0x4a;
    *(uint8_t*)0x7fff001fee7d = 0x22;
    *(uint8_t*)0x7fff001fee7c = 0x71;
    *(uint8_t*)0x7fff001fee7b = 0x22;
    *(uint8_t*)0x7fff001fee7a = 0xa7;
    *(uint8_t*)0x7fff001fee79 = 0x9c;
    *(uint64_t*)0x7fff001fee78 = v9111;

    // 0x14237615e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x44;
    *(uint8_t*)0x7fff001fee71 = 0xa4;
    *(uint64_t*)0x7fff001fee70 = v9139;

    // 0x142376208: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v9331;

    // 0x142376272: mov qword ptr [rsi], r12
    *(uint8_t*)0x7fff001fee9f = t425;
    *(uint8_t*)0x7fff001fee9e = t426;
    *(uint8_t*)0x7fff001fee9d = t427;
    *(uint8_t*)0x7fff001fee9c = t428;
    *(uint8_t*)0x7fff001fee9b = t429;
    *(uint8_t*)0x7fff001fee9a = t430;
    *(uint8_t*)0x7fff001fee99 = t431;
    *(uint64_t*)0x7fff001fee98 = v9248;

    // 0x142376275: mov qword ptr [rsi + 0x88], r10
    *(uint8_t*)0x7fff001fef27 = t432;
    *(uint8_t*)0x7fff001fef26 = t433;
    *(uint8_t*)0x7fff001fef25 = t434;
    *(uint8_t*)0x7fff001fef24 = t435;
    *(uint8_t*)0x7fff001fef23 = t436;
    *(uint8_t*)0x7fff001fef22 = t437;
    *(uint8_t*)0x7fff001fef21 = t438;
    *(uint64_t*)0x7fff001fef20 = v9474;

    // 0x1423762b7: mov qword ptr [rsi + 0xf0], r10
    *(uint8_t*)0x7fff001fef8f = t439;
    *(uint8_t*)0x7fff001fef8e = t440;
    *(uint8_t*)0x7fff001fef8d = t441;
    *(uint8_t*)0x7fff001fef8c = t442;
    *(uint8_t*)0x7fff001fef8b = t443;
    *(uint8_t*)0x7fff001fef8a = t444;
    *(uint8_t*)0x7fff001fef89 = t445;
    *(uint64_t*)0x7fff001fef88 = v9572;

    // 0x1423762e6: mov qword ptr [rsi + 0x170], r10
    *(uint8_t*)0x7fff001ff00f = t446;
    *(uint8_t*)0x7fff001ff00e = t447;
    *(uint8_t*)0x7fff001ff00d = t448;
    *(uint8_t*)0x7fff001ff00c = t449;
    *(uint8_t*)0x7fff001ff00b = t450;
    *(uint8_t*)0x7fff001ff00a = t451;
    *(uint8_t*)0x7fff001ff009 = t452;
    *(uint64_t*)0x7fff001ff008 = v9625;

    // 0x142376308: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001ff037 = 0xbc;
    *(uint8_t*)0x7fff001ff036 = 0xb2;
    *(uint8_t*)0x7fff001ff035 = 0x15;
    *(uint8_t*)0x7fff001ff034 = 0x1b;
    *(uint8_t*)0x7fff001ff033 = 0xce;
    *(uint8_t*)0x7fff001ff032 = 0xd6;
    *(uint8_t*)0x7fff001ff031 = 0x8f;
    *(uint64_t*)0x7fff001ff030 = v9668;

    // 0x142376323: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001ff03f = 0xb7;
    *(uint8_t*)0x7fff001ff03e = 0xab;
    *(uint8_t*)0x7fff001ff03d = 0xe9;
    *(uint8_t*)0x7fff001ff03c = 0xdd;
    *(uint8_t*)0x7fff001ff03b = 0xd5;
    *(uint8_t*)0x7fff001ff03a = 0xba;
    *(uint8_t*)0x7fff001ff039 = 0x91;
    *(uint64_t*)0x7fff001ff038 = v9705;

    // 0x142376332: mov qword ptr [rsi + 0x1a8], rax
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x1;
    *(uint8_t*)0x7fff001ff043 = 0x40;
    *(uint8_t*)0x7fff001ff042 = 0x44;
    *(uint8_t*)0x7fff001ff041 = 0xa4;
    *(uint64_t*)0x7fff001ff040 = v9726;

    // 0x140430880: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x43;
    *(uint8_t*)0x7fff001fee91 = 0x8;
    *(uint64_t*)0x7fff001fee90 = 0x140430885;
```
